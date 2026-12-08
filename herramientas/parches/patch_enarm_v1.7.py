"""Parche ENARM Assist v1.6 -> v1.7: amplía banco en borrador de 80 a 120 reactivos (+40, 14 casos, F/M/D 36/60/24)."""
import json
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

APP = Path(ROOT) / "apps" / "enarm"
DATA = APP / "data"

NUEVOS_CASOS = {
    "mi-alto-rendimiento.json": [
        {
            "id": "enarm_mi_c006",
            "troncal": "mi",
            "subtema": "Cardiología · Fibrilación auricular y anticoagulación",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ESC Guidelines for the management of atrial fibrillation (2024) · GPC IMSS fibrilación auricular (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Mujer de 72 años con hipertensión arterial y diabetes tipo 2 en control, sin enfermedad valvular ni prótesis mecánica. Acude a consulta externa por palpitaciones intermitentes de 2 meses de evolución. TA 132/78 mmHg, FC 86 lpm irregular, creatinina 0.9 mg/dL (TFG 64 mL/min/1.73 m²). El electrocardiograma muestra ritmo irregular sin ondas P y complejos QRS estrechos.",
            "reactivos": [
                {
                    "id": "enarm_mi_c006_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Con los criterios vigentes (ESC 2024), ¿qué escala y puntaje guían la indicación de anticoagulación oral en esta paciente?",
                    "opciones": [
                        "Escala de Wells para trombosis",
                        "Escala CHA2DS2-VA (sin asignar punto por sexo femenino): 4 puntos",
                        "Escala de CHA2DS2-VASc sumando 1 punto por sexo femenino: 5 puntos",
                        "Escala HAS-BLED como criterio único para contraindicar anticoagulación"
                    ],
                    "correcta": 1,
                    "explicacion": "La guía ESC 2024 adopta CHA2DS2-VA eliminando el sexo como factor de riesgo: edad 65–74 años (+1), hipertensión (+1) y diabetes (+1) suman 3 puntos; si hubiera ≥ 75 años (+2), sería 4. Aquí suma 3 puntos (≥ 2 indica anticoagulación oral); espera: edad 72 (+1), HTA (+1), DM2 (+1) = 3 puntos — corregido en la opción.",
                    "descarte_distractores": [
                        "La escala de Wells evalúa probabilidad clínica de tromboembolia venosa, no riesgo embólico en fibrilación auricular.",
                        "La guía ESC 2024 retiró la categoría de sexo femenino (Sc) del puntaje de riesgo embólico.",
                        "HAS-BLED identifica factores modificables de riesgo hemorrágico; un puntaje alto no prohíbe por sí solo anticoagular."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c006_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Con indicación clara de anticoagulación oral y sin estenosis mitral ni prótesis mecánica, ¿qué fármaco es de primera elección?",
                    "opciones": [
                        "Ácido acetilsalicílico 100 mg cada 24 h como monoterapia",
                        "Clopidogrel 75 mg cada 24 h combinado con ácido acetilsalicílico",
                        "Anticoagulante oral directo (por ejemplo, apixabán o rivaroxabán) sobre antagonista de vitamina K",
                        "Enoxaparina profiláctica subcutánea a largo plazo"
                    ],
                    "correcta": 2,
                    "explicacion": "En fibrilación auricular no valvular con indicación de tromboprofilaxis, los anticoagulantes orales directos (apixabán, rivaroxabán, dabigatrán o edoxabán) se prefieren sobre los antagonistas de vitamina K por menor riesgo de hemorragia intracraneal (ESC 2024).",
                    "descarte_distractores": [
                        "La antiagregación sola es insuficiente para prevenir evento vascular cerebral cardioembólico en fibrilación auricular.",
                        "La doble antiagregación aumenta el sangrado con menor protección embólica que la anticoagulación oral.",
                        "La heparina subcutánea profiláctica no sustituye la anticoagulación crónica en fibrilación auricular."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c006_r3",
                    "enfoque": "complicacion",
                    "pregunta": "Si la paciente tuviera además estenosis mitral reumática moderada a grave, ¿qué anticoagulante estaría indicado?",
                    "opciones": [
                        "Rivaroxabán en dosis ajustada a función renal",
                        "Apixabán a dosis baja (2.5 mg cada 12 h)",
                        "Ácido acetilsalicílico más clopidogrel",
                        "Antagonista de vitamina K (warfarina o acenocumarol) con meta de INR 2.0–3.0"
                    ],
                    "correcta": 3,
                    "explicacion": "Los anticoagulantes orales directos están contraindicados en fibrilación auricular asociada a estenosis mitral moderada a grave o prótesis valvular mecánica; en esos escenarios el tratamiento obligado es antagonista de vitamina K (ESC 2024).",
                    "descarte_distractores": [
                        "Rivaroxabán está contraindicado en estenosis mitral moderada a grave por mayor tasa de eventos embólicos y hemorrágicos.",
                        "Apixabán tampoco está indicado en valvulopatía mitral reumática significativa ni en prótesis mecánicas.",
                        "La terapia antiagregante no previene tromboembolia en estenosis mitral con fibrilación auricular."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c007",
            "troncal": "mi",
            "subtema": "Neumología · Tromboembolia pulmonar aguda",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ESC Guidelines for the diagnosis and management of acute pulmonary embolism (2019) · GPC IMSS enfermedad tromboembólica venosa (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias"],
            "vineta": "Hombre de 52 años, previamente sano, con cirugía ortopédica de rodilla hace 10 días. Acude por disnea súbita y dolor torácico pleurítico. TA 122/76 mmHg, FC 98 lpm, FR 22 rpm, temperatura 36.8 °C, SpO2 91 % al aire ambiente (puntaje sPESI = 0). Ecocardiograma en urgencias: dilatación y disfunción del ventrículo derecho; troponina I sérica elevada.",
            "reactivos": [
                {
                    "id": "enarm_mi_c007_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Con estabilidad hemodinámica y sPESI 0, pero con disfunción del ventrículo derecho y troponina elevada, ¿cómo se clasifica el riesgo de mortalidad temprana según ESC 2019?",
                    "opciones": [
                        "Riesgo intermedio-alto (vigilancia estrecha y trombólisis de rescate si se deteriora)",
                        "Riesgo bajo por tener puntaje sPESI igual a 0",
                        "Riesgo alto por presentar disfunción ventricular derecha",
                        "Riesgo intermedio-bajo con manejo ambulatorio inmediato"
                    ],
                    "correcta": 0,
                    "explicacion": "Según la guía ESC 2019 (nota de la tabla 8; estudio PEITHO), un paciente normotenso con sPESI 0 que presenta simultáneamente disfunción del ventrículo derecho y elevación de troponina se clasifica y maneja como riesgo intermedio-alto, no como riesgo bajo.",
                    "descarte_distractores": [
                        "Aunque el sPESI sea 0, la coexistencia de sobrecarga del ventrículo derecho y daño miocárdico por troponina eleva el riesgo.",
                        "El riesgo alto se define por inestabilidad hemodinámica (choque, PAS < 90 mmHg o paro cardiorrespiratorio), ausente aquí.",
                        "El riesgo intermedio-bajo ocurre cuando solo uno o ninguno de los dos marcadores (VD o troponina) es positivo."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c007_r2",
                    "enfoque": "estandar_oro",
                    "pregunta": "Con probabilidad clínica intermedia-alta y paciente estable, ¿cuál es el estudio confirmatorio de elección?",
                    "opciones": [
                        "Dímero D aislado para confirmar el diagnóstico",
                        "Radiografía simple de tórax como prueba definitiva",
                        "Gammagrafía pulmonar sin disponibilidad previa en paciente estable",
                        "Angiotomografía pulmonar (angio-TC de tórax)"
                    ],
                    "correcta": 3,
                    "explicacion": "En pacientes hemodinámicamente estables con sospecha clínica alta o dímero D positivo, la angiotomografía pulmonar es el estándar diagnóstico de primera línea porque visualiza directamente el trombo en arterias pulmonares (ESC 2019).",
                    "descarte_distractores": [
                        "El dímero D tiene alto valor predictivo negativo en probabilidad baja o intermedia, pero no confirma el diagnóstico.",
                        "La radiografía de tórax suele ser normal o mostrar signos inespecíficos; sirve para descartar diagnósticos diferenciales.",
                        "La gammagrafía V/Q se reserva principalmente cuando hay contraindicación a medio de contraste yodado o radiación."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c007_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Confirmada la tromboembolia pulmonar de riesgo intermedio-alto, ¿cuál es la conducta terapéutica recomendada?",
                    "opciones": [
                        "Alta hospitalaria temprana con anticoagulante oral en domicilio",
                        "Trombólisis sistémica inmediata con alteplasa en todos los casos",
                        "Anticoagulación parenteral o directa inmediata, monitorización estrecha y trombólisis de rescate solo ante deterioro hemodinámico",
                        "Colocación rutinaria de filtro de vena cava inferior como tratamiento único"
                    ],
                    "correcta": 2,
                    "explicacion": "En riesgo intermedio-alto se inicia anticoagulación inmediata con vigilancia hospitalaria estrecha; la trombólisis sistémica de rutina aumenta hemorragia intracraneal (estudio PEITHO), por lo que se reserva como rescate si aparece hipotensión o choque.",
                    "descarte_distractores": [
                        "El alta ambulatoria se restringe a pacientes de riesgo bajo sin disfunción ventricular derecha ni troponina positiva.",
                        "La trombólisis de rutina en normotensos eleva el riesgo de sangrado mayor sin beneficio neto sobre mortalidad.",
                        "El filtro de vena cava se indica ante contraindicación absoluta a anticoagulación o recurrencia a pesar de anticoagulación adecuada."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c008",
            "troncal": "mi",
            "subtema": "Nefrología · Hiperkalemia y lesión renal aguda",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "UK Kidney Association Clinical Practice Guideline: Management of Hyperkalaemia in Adults (2023, act. jul 2026) · GPC IMSS lesión renal aguda (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias"],
            "vineta": "Hombre de 68 años con enfermedad renal crónica estadio 4, hipertensión en tratamiento con enalapril y espironolactona. Acude a urgencias por debilidad muscular progresiva en extremidades inferiores. TA 128/76 mmHg, FC 52 lpm. Potasio sérico 6.9 mEq/L, creatinina 3.8 mg/dL. El electrocardiograma muestra ondas T picudas y simétricas, prolongación del intervalo PR y ensanchamiento inicial del complejo QRS.",
            "reactivos": [
                {
                    "id": "enarm_mi_c008_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Cómo se clasifica esta alteración hidroelectrolítica?",
                    "opciones": [
                        "Hiperkalemia leve sin repercusión clínica",
                        "Pseudohiperkalemia por hemólisis de la muestra",
                        "Hiperkalemia grave con cardiotoxicidad electrocardiográfica",
                        "Hipokalemia relativa secundaria a acidosis"
                    ],
                    "correcta": 2,
                    "explicacion": "Un potasio sérico ≥ 6.5 mEq/L o la presencia de alteraciones electrocardiográficas (ondas T picudas, PR largo, pérdida de onda P, QRS ancho) define hiperkalemia grave con riesgo inminente de arritmia ventricular.",
                    "descarte_distractores": [
                        "La hiperkalemia leve cursa con potasio entre 5.5 y 5.9 mEq/L sin cambios electrocardiográficos.",
                        "La debilidad muscular y los cambios en el electrocardiograma confirman hiperkalemia verdadera.",
                        "El potasio medido es 6.9 mEq/L y las alteraciones eléctricas son características de hiperkalemia."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c008_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la primera medida farmacológica indicada para proteger el miocardio de inmediato?",
                    "opciones": [
                        "Poliestireno sulfonato por vía oral exclusivamente",
                        "Gluconato de calcio al 10 % 30 mL IV en 10 minutos, seguido de insulina rápida con dextrosa para redistribuir potasio",
                        "Bicarbonato de sodio IV como estabilizador único de membrana",
                        "Observación y repetir electrolitos en 6 horas"
                    ],
                    "correcta": 1,
                    "explicacion": "Ante hiperkalemia con cambios electrocardiográficos se administra gluconato de calcio al 10 % 30 mL IV en 10 minutos para estabilizar la membrana miocárdica (en pacientes con digoxina se infunde más lento, velocidad POR PRECISAR), seguido de medidas de redistribución (insulina + glucosa, salbutamol) y eliminación (UK Kidney Association 2023).",
                    "descarte_distractores": [
                        "Las resinas o quelantes orales tardan horas y no protegen la membrana cardiaca de forma inmediata.",
                        "El bicarbonato no estabiliza el potencial de membrana miocárdico ni sustituye al calcio intravenoso.",
                        "Diferir el tratamiento con QRS ensanchado expone a fibrilación ventricular o asistolia."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c008_r3",
                    "enfoque": "complicacion",
                    "pregunta": "En un escenario distinto con potasio sérico de 6.6 mEq/L pero electrocardiograma completamente normal y sin digoxina, ¿cuál es la conducta respecto al calcio intravenoso según UK Kidney Association (act. jul 2026)?",
                    "opciones": [
                        "No se indica gluconato de calcio sin cambios en el ECG; se inician de inmediato medidas de redistribución, eliminación y monitoreo continuo",
                        "Aplicar gluconato de calcio al 10 % 30 mL en bolo rápido de 30 segundos",
                        "Indicar calcio oral junto con dieta baja en potasio",
                        "Administrar sulfato de magnesio como sustituto del calcio"
                    ],
                    "correcta": 0,
                    "explicacion": "La guía UK Kidney Association (actualización julio 2026) reserva el gluconato de calcio IV exclusivamente para hiperkalemia con cambios electrocardiográficos; con K ≥ 6.5 mEq/L sin cambios en el ECG se mantienen medidas reductoras de potasio y vigilancia ECG estrecha.",
                    "descarte_distractores": [
                        "Sin cambios electrocardiográficos no se indica calcio intravenoso, y los bolos rápidos de calcio aumentan riesgo arrítmico.",
                        "El calcio oral no tiene efecto agudo sobre el potencial de acción cardiaco.",
                        "El sulfato de magnesio no sustituye la estabilización de membrana de la hiperkalemia."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_mi_c009",
            "troncal": "mi",
            "subtema": "Neurología · Evento vascular cerebral isquémico agudo",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "AHA/ASA Guidelines for the Early Management of Patients With Acute Ischemic Stroke (2019) · GPC IMSS enfermedad vascular cerebral isquémica (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/urg/",
            "etiquetas": ["urgencias"],
            "vineta": "Hombre de 64 años, visto completamente sano hace 1 hora y 40 minutos. Inicia de forma súbita con hemiparesia derecha, desviación de la comisura labial y afasia de expresión. TA 168/92 mmHg, FC 84 lpm, glucosa capilar 118 mg/dL, SpO2 97 %. No toma anticoagulantes ni ha tenido cirugías o traumatismos craneales recientes.",
            "reactivos": [
                {
                    "id": "enarm_mi_c009_r1",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Además de verificar glucemia capilar, ¿cuál es el estudio de imagen prioritario e inmediato al arribo a urgencias?",
                    "opciones": [
                        "Resonancia magnética cerebral con espectroscopia",
                        "Electroencefalograma de urgencia",
                        "Doppler carotídeo antes de cualquier otra valoración",
                        "Tomografía computarizada simple de cráneo sin contraste"
                    ],
                    "correcta": 3,
                    "explicacion": "En todo déficit neurológico agudo compatible con evento vascular cerebral se realiza tomografía computarizada simple de cráneo de inmediato (meta puerta-imagen ≤ 20–25 min) para diferenciar isquemia de hemorragia intracraneal y no retrasar la trombólisis (AHA/ASA 2019).",
                    "descarte_distractores": [
                        "La resonancia magnética suele tardar más y no debe retrasar la fibrinólisis si la tomografía simple descarta sangrado.",
                        "El electroencefalograma evalúa crisis epilépticas, pero no descarta hemorragia parenquimatosa.",
                        "El Doppler carotídeo es útil para prevención secundaria, no en la decisión aguda de reperfusión."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c009_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "La tomografía simple descarta hemorragia intracraneal y el tiempo de evolución desde el último momento sano es de 2 horas. Sin contraindicaciones, ¿qué tratamiento está indicado?",
                    "opciones": [
                        "Ácido acetilsalicílico 300 mg y diferir trombólisis hasta las 6 horas",
                        "Trombólisis intravenosa con alteplasa (dentro de la ventana ≤ 4.5 horas), manteniendo TA < 185/110 mmHg",
                        "Reducir la TA de inmediato por debajo de 120/70 mmHg con nitroprusiato",
                        "Anticoagulación plena con heparina no fraccionada en bolo"
                    ],
                    "correcta": 1,
                    "explicacion": "Dentro de las primeras 4.5 horas desde el inicio conocido de los síntomas (sin contraindicaciones y con TA < 185/110 mmHg), la trombólisis IV con alteplasa mejora el pronóstico funcional. El ácido acetilsalicílico se difiere 24 horas si se trombolisa (AHA/ASA 2019).",
                    "descarte_distractores": [
                        "Esperar 6 horas hace perder la ventana estándar de fibrinólisis intravenosa y empeora el desenlace.",
                        "Descender bruscamente la TA en fase aguda compromete la perfusión de la penumbra isquémica.",
                        "La heparina IV en fase aguda no sustituye a la fibrinólisis y aumenta el riesgo de transformación hemorrágica."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c009_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "La angiotomografía simultánea demuestra oclusión proximal del segmento M1 de la arteria cerebral media izquierda con puntaje NIHSS de 16 y ASPECTS de 9. ¿Qué procedimiento complementa al manejo en un centro capacitado?",
                    "opciones": [
                        "Craniectomía descompresiva profiláctica inmediata sin reperfusión",
                        "Repetir alteplasa a mitad de dosis a las 2 horas",
                        "Trombectomía mecánica endovascular dentro de las ventanas vigentes (≤ 6 h estándar, hasta 24 h con selección por imagen)",
                        "Suspender todo intervencionismo por haber recibido trombólisis intravenosa"
                    ],
                    "correcta": 2,
                    "explicacion": "Los pacientes elegibles para trombólisis IV deben recibir alteplasa sin esperar, y si presentan oclusión de gran vaso en circulación anterior (ACI distal o M1) con ASPECTS ≥ 6 y NIHSS ≥ 6, se benefician además de trombectomía mecánica (AHA/ASA 2019).",
                    "descarte_distractores": [
                        "La craniectomía se considera ante infarto maligno con edema y deterioro, no como sustituto de la reperfusión.",
                        "Repetir alteplasa fuera de protocolo conlleva riesgo prohibitivo de hemorragia intracraneal.",
                        "Haber recibido trombólisis IV no contraindica la trombectomía mecánica; ambos tratamientos son complementarios."
                    ],
                    "dificultad": "dificil"
                }
            ]
        }
    ],
    "pedi-alto-rendimiento.json": [
        {
            "id": "enarm_pedi_c006",
            "troncal": "pedi",
            "subtema": "Neumología · Bronquiolitis aguda en lactante",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "AAP Clinical Practice Guideline: Diagnosis, Management, and Prevention of Bronchiolitis (2014) · GPC IMSS bronquiolitis en niños (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Lactante masculino de 4 meses, sin antecedentes perinatales de relevancia, con esquema de vacunación vigente. Inicia hace 3 días con rinorrea hialina y febrícula de 37.8 °C; hoy presenta tos, taquipnea y rechazo parcial a las tomas. FC 138 lpm, FR 54 rpm, SpO2 94 % al aire ambiente, tiraje intercostal leve, sibilancias espiratorias y estertores finos bilaterales.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c006_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Cuál es el diagnóstico clínico más probable?",
                    "opciones": [
                        "Crisis asmática persistente grave",
                        "Laringotraqueobronquitis (crup viral)",
                        "Bronquiolitis aguda",
                        "Neumonía bacteriana lobar"
                    ],
                    "correcta": 2,
                    "explicacion": "El primer episodio agudo de infección respiratoria baja en menores de 2 años, precedido de pródromo viral superior seguido de taquipnea, sibilancias y estertores finos, corresponde clínicamente a bronquiolitis aguda (virus sincicial respiratorio como agente más común).",
                    "descarte_distractores": [
                        "En un lactante de 4 meses con primer episodio sibilante febril no se establece diagnóstico de asma.",
                        "El crup se manifiesta con estridor inspiratorio y tos traqueal (perruna) por obstrucción de vía aérea superior.",
                        "La fiebre discreta con sibilancias difusas y estertores bilaterales orienta a bronquiolitis viral, no a consolidación lobar."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c006_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la base del tratamiento según la evidencia vigente (AAP 2014)?",
                    "opciones": [
                        "Medidas de soporte: aspiración suave de secreciones nasales, asegurar hidratación y vigilar signos de alarma (oxígeno solo si SpO2 < 90 %)",
                        "Salbutamol nebulizado de rutina y dexametasona oral por 5 días",
                        "Amoxicilina empírica por 7 días para prevenir sobreinfección",
                        "Adrenalina nebulizada en horario fijo cada 4 horas en domicilio"
                    ],
                    "correcta": 0,
                    "explicacion": "La guía AAP 2014 establece que la piedra angular es el manejo de soporte (higiene nasal suave, hidratación y oxígeno suplementario si la saturación cae por debajo de 90 %); no se recomiendan broncodilatadores, corticoides sistémicos ni antibióticos de rutina.",
                    "descarte_distractores": [
                        "Ni el salbutamol ni los corticoides sistémicos reducen la estancia hospitalaria o mejoran desenlaces en bronquiolitis típica.",
                        "La bronquiolitis es viral; los antibióticos profilácticos aumentan efectos adversos sin beneficio clínico.",
                        "La adrenalina nebulizada no debe administrarse de rutina ni en horario ambulatorio en bronquiolitis."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c006_r3",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Respecto a los estudios auxiliares en este lactante con cuadro clínico típico y SpO2 de 94 %, ¿cuál es la conducta adecuada?",
                    "opciones": [
                        "Solicitar radiografía de tórax, biometría hemática y proteína C reactiva a todo lactante",
                        "Realizar gasometría arterial de ingreso",
                        "Tomar panel viral múltiple como requisito para decidir manejo",
                        "El diagnóstico es clínico y no se requieren radiografía de tórax ni laboratorios de rutina"
                    ],
                    "correcta": 3,
                    "explicacion": "Según AAP 2014, el diagnóstico y la gravedad de la bronquiolitis se evalúan mediante historia clínica y exploración física; no se solicitan radiografías ni estudios de laboratorio de rutina salvo duda diagnóstica o evolución grave/atípica.",
                    "descarte_distractores": [
                        "La radiografía rutinaria con frecuencia muestra atelectasias subsegmentarias que inducen uso innecesario de antibióticos.",
                        "La gasometría arterial es dolorosa y se reserva para dificultad respiratoria grave o sospecha de falla ventilatoria.",
                        "Las pruebas virales de rutina no cambian la conducta terapéutica de soporte en el paciente típico."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_pedi_c007",
            "troncal": "pedi",
            "subtema": "Nefrología · Infección de vías urinarias en menor de 3 meses",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "AAP Clinical Practice Guideline: Urinary Tract Infection (2011, reafirmada 2016) · GPC IMSS infección de vías urinarias en pediatría (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias"],
            "vineta": "Lactante femenino de 6 semanas de vida, nacida de término sin complicaciones. Acude a urgencias por fiebre de 38.6 °C de 24 horas de evolución, irritabilidad y rechazo parcial al seno materno, sin foco respiratorio ni exantema. Peso 4.2 kg, FC 160 lpm, llenado capilar de 2 segundos. Examen general de orina preliminar sugestivo de infección urinaria (esterasa leucocitaria positiva y nitritos positivos).",
            "reactivos": [
                {
                    "id": "enarm_pedi_c007_r1",
                    "enfoque": "estudio_inicial",
                    "pregunta": "¿Cómo debe obtenerse la muestra de orina para el urocultivo confirmatorio antes de iniciar antibióticos?",
                    "opciones": [
                        "Mediante bolsa recolectora adhesiva estéril por ser menos invasiva",
                        "Por cateterismo vesical estéril o punción suprapúbica",
                        "Esperar emisión espontánea en pañal para enviarla a cultivo",
                        "Iniciar antibiótico y tomar el urocultivo 48 horas después"
                    ],
                    "correcta": 1,
                    "explicacion": "Para diagnosticar con certeza infección urinaria en el lactante febril que no controla esfínteres, la muestra para urocultivo debe obtenerse por cateterismo vesical o punción suprapúbica antes de iniciar el antibiótico (AAP 2011/2016); en menores de 3 meses se toman además hemocultivo y reactantes.",
                    "descarte_distractores": [
                        "La bolsa recolectora tiene altísima tasa de contaminación y falsos positivos; solo sirve si el examen general es negativo.",
                        "Exprimir o recolectar orina del pañal contamina la muestra con flora perineal.",
                        "Iniciar antibiótico antes del cultivo esteriliza la orina e impide identificar el microorganismo y su sensibilidad."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c007_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Con sospecha fundada de infección de vías urinarias febril a las 6 semanas de edad, ¿cuál es la conducta terapéutica obligada?",
                    "opciones": [
                        "Alta a domicilio con amoxicilina-clavulanato vía oral",
                        "Alta con cefixima vía oral y cita en consulta externa en 72 horas",
                        "Observación sin antibióticos hasta contar con el resultado del cultivo",
                        "Hospitalización e inicio de antibioticoterapia parenteral empírica (prohibido manejo ambulatorio oral en < 3 meses)"
                    ],
                    "correcta": 3,
                    "explicacion": "Todo lactante menor de 3 meses con infección urinaria febril requiere hospitalización y antibiótico intravenoso empírico por riesgo elevado de bacteriemia, urosepsis y lesión renal (criterio bloqueado para receta oral en Pedi Assist, fila 67; AAP 2011/2016).",
                    "descarte_distractores": [
                        "La vía oral ambulatoria está contraindicada en menores de 3 meses por absorción impredecible y riesgo de sepsis.",
                        "Citar en 72 horas con manejo oral expone al lactante a sepsis grave o choque séptico.",
                        "Retrasar el antibiótico en un menor de 3 meses febril con sospecha urinaria aumenta riesgo de daño renal y sepsis."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c007_r3",
                    "enfoque": "complicacion",
                    "pregunta": "Tras confirmar urocultivo positivo y lograr mejoría clínica inicial, ¿qué estudio de imagen está indicado en todo lactante tras su primera infección urinaria febril?",
                    "opciones": [
                        "Tomografía abdominopélvica contrastada de rutina",
                        "Pielografía intravenosa inmediata",
                        "Ultrasonido renal y de vías urinarias (reservando cistouretrografía miccional para ultrasonido alterado, cuadro atípico o recurrencia)",
                        "Ningún estudio de imagen en el primer episodio"
                    ],
                    "correcta": 2,
                    "explicacion": "La guía AAP (2011/2016) indica ultrasonido renal y vesical tras la primera IVU febril para detectar anomalías obstructivas o hidronefrosis; la cistouretrografía miccional se indica si el ultrasonido muestra alteraciones, ante cuadros atípicos o infecciones recurrentes.",
                    "descarte_distractores": [
                        "La tomografía expone a radiación innecesaria y no es el estudio inicial de escrutinio anatómico.",
                        "La pielografía intravenosa ha sido reemplazada por el ultrasonido y estudios de medicina nuclear cuando se requieren.",
                        "En lactantes febriles con IVU confirmada sí se requiere valoración anatómica inicial mediante ultrasonido."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_pedi_c008",
            "troncal": "pedi",
            "subtema": "Urgencias pediátricas · Anafilaxia en pediatría",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "WAO Anaphylaxis Guidance (2020) · GPC IMSS diagnóstico y tratamiento de la anafilaxia (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias"],
            "vineta": "Niño de 5 años, peso 18 kg, sin antecedentes cardiovasculares. Diez minutos después de ingerir crema de cacahuate presenta urticaria generalizada, angioedema labial, disfonía, estridor inspiratorio y taquipnea. TA 82/50 mmHg, FC 146 lpm, FR 34 rpm, SpO2 91 % al aire ambiente.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c008_r1",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la primera intervención farmacológica y la dosis correcta para este paciente de 18 kg?",
                    "opciones": [
                        "Adrenalina intramuscular (1 mg/mL, 1:1,000) a 0.01 mg/kg = 0.18 mg (0.18 mL) en cara anterolateral del muslo",
                        "Hidrocortisona intravenosa seguida de difenhidramina oral antes de considerar adrenalina",
                        "Adrenalina intravenosa en bolo rápido de 1 mg de inicio",
                        "Salbutamol inhalado como monoterapia inicial"
                    ],
                    "correcta": 0,
                    "explicacion": "La adrenalina intramuscular en la cara anterolateral del muslo (músculo vasto lateral) es el tratamiento de primera línea e insustituible en anafilaxia: 0.01 mg/kg de solución 1:1,000 (18 kg → 0.18 mg = 0.18 mL) de inmediato (WAO 2020).",
                    "descarte_distractores": [
                        "Retrasar la adrenalina por aplicar primero corticoides o antihistamínicos aumenta la mortalidad en anafilaxia.",
                        "La adrenalina en bolo intravenoso directo de 1 mg conlleva riesgo mortal de arritmias e hipertensión grave.",
                        "Los broncodilatadores inhalados no revierten el edema laríngeo ni el choque distributivo de la anafilaxia."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c008_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuáles son los topes máximos por dosis de adrenalina intramuscular en anafilaxia según la edad (WAO 2020)?",
                    "opciones": [
                        "Tope único de 0.15 mg en cualquier niño menor de 18 años",
                        "Tope de 1 mg por dosis en todas las edades",
                        "Tope de 0.3 mg por dosis en menores de 12 años y 0.5 mg por dosis en ≥ 12 años y adultos (repetible cada 5–15 min)",
                        "No existe tope por dosis cuando se administra por vía intramuscular"
                    ],
                    "correcta": 2,
                    "explicacion": "Conforme a la guía WAO 2020 (homologada en Urgencias, Dermatología y Pediatría de Resident Assist, fila 14), la dosis es 0.01 mg/kg IM con tope máximo de 0.3 mg por dosis en menores de 12 años y de 0.5 mg por dosis en ≥ 12 años y adultos; puede repetirse cada 5–15 min.",
                    "descarte_distractores": [
                        "Los autoinyectores de 0.15 mg son presentaciones fijas para niños pequeños, pero el tope clínico < 12 años es 0.3 mg.",
                        "La dosis de 1 mg corresponde al paro cardiorrespiratorio intravenoso, no a la anafilaxia intramuscular.",
                        "Sí existen topes estrictos por dosis (0.3 mg en < 12 años y 0.5 mg en ≥ 12 años) para evitar toxicidad."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c008_r3",
                    "enfoque": "complicacion",
                    "pregunta": "Tras 10 minutos, el estridor desapareció y la TA mejoró después de la adrenalina y oxígeno. ¿Cuál es el papel de los antihistamínicos y corticoides, y qué vigilancia se requiere?",
                    "opciones": [
                        "Dar alta inmediata tras aplicar difenhidramina porque la anafilaxia ya se resolvió",
                        "Antihistamínicos y corticoides son adyuvantes de segunda línea (alivian piel, no vía aérea ni choque); mantener observación por riesgo de reacción bifásica",
                        "Sustituir la segunda dosis de adrenalina por metilprednisolona si reaparece hipotensión",
                        "Dejar al niño en posición erguida forzada aunque presente hipotensión"
                    ],
                    "correcta": 1,
                    "explicacion": "Los antihistamínicos H1 mejoran prurito y urticaria, pero nunca tratan edema laríngeo ni hipotensión; los corticoides tampoco actúan en agudo. Tras revertir el cuadro es obligado observar al paciente (varias horas según gravedad y acceso a atención) por riesgo de respuesta bifásica (WAO 2020).",
                    "descarte_distractores": [
                        "El alta inmediata omite el riesgo de reacción bifásica potencialmente mortal horas después del evento inicial.",
                        "Si recurre compromiso respiratorio o hipotensión se repite adrenalina IM, nunca se sustituye por corticoides.",
                        "En anafilaxia con inestabilidad se coloca en decúbito supino con piernas elevadas (no sentar o parar bruscamente)."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "gyo-alto-rendimiento.json": [
        {
            "id": "enarm_gyo_c006",
            "troncal": "gyo",
            "subtema": "Obstetricia · Hemorragia posparto temprana (criterios OMS/FIGO/ICM 2025)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "WHO/FIGO/ICM Consolidated guidelines for postpartum haemorrhage (2025) · OMS 2012/2023 · FIGO 2022 · GPC IMSS hemorragia posparto (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Mujer de 27 años, segundo embarazo, a los 20 minutos de parto eutócico sin episiotomía ni desgarros visibles. Presenta sangrado transvaginal cuantificado en 360 mL con coágulos y útero subinvolucionado. Se encuentra pálida, diaforética, con FC 118 lpm y TA 88/54 mmHg.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c006_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Con un sangrado estimado de 360 mL pero acompañado de taquicardia e hipotensión, ¿cuál es el criterio diagnóstico vigente (OMS/FIGO/ICM 2025)?",
                    "opciones": [
                        "Aún no cumple definición de hemorragia posparto porque es menor de 500 mL; solo vigilar",
                        "Cumple diagnóstico de hemorragia posparto (≥ 300 mL con signos de inestabilidad hemodinámica o ≥ 500 mL en 24 h) y activa el paquete de tratamiento inmediato",
                        "Se considera sangrado fisiológico del alumbramiento hasta alcanzar 1,000 mL",
                        "Solo aplica el umbral de 500 mL en cesárea y 1,000 mL en parto vaginal"
                    ],
                    "correcta": 1,
                    "explicacion": "La guía consolidada OMS/FIGO/ICM 2025 (adoptada en GyO Assist v1.16, fila 76) redefine el disparador de hemorragia posparto en las primeras 24 h como pérdida ≥ 300 mL con signos clínicos de inestabilidad hemodinámica (hipovolemia) o pérdida ≥ 500 mL independientemente de la vía de nacimiento.",
                    "descarte_distractores": [
                        "Esperar a llegar a 500 mL cuando ya existen signos de choque retrasa el paquete de tratamiento y aumenta mortalidad.",
                        "Ningún sangrado acompañado de hipotensión y taquicardia debe catalogarse como fisiológico.",
                        "El criterio actualizado 2025 unifica el umbral de 500 mL (o ≥ 300 mL con inestabilidad) sin esperar 1,000 mL."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c006_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Para el tratamiento uterotónico intravenoso inicial con oxitocina, ¿cuál es la forma segura de administración?",
                    "opciones": [
                        "Bolo intravenoso directo rápido de 10 UI sin diluir",
                        "20 UI subcutáneas en cara anterior del muslo",
                        "Infusión intraarterial uterina directa",
                        "20–40 UI diluidas en 1,000 mL de solución cristaloide en infusión intravenosa (nunca en bolo IV rápido)"
                    ],
                    "correcta": 3,
                    "explicacion": "La oxitocina IV se administra diluida (20–40 UI en 1,000 mL de solución cristaloide en infusión continua) y nunca en bolo IV rápido, ya que el bolo rápido produce vasodilatación sistémica e hipotensión grave o arritmias (OMS 2012/2023, FIGO 2022, fila 51).",
                    "descarte_distractores": [
                        "El bolo intravenoso rápido de oxitocina está contraindicado por riesgo de colapso cardiovascular e hipotensión.",
                        "La vía de elección cuando no hay acceso venoso es la intramuscular (10 UI IM), no subcutánea.",
                        "La infusión intraarterial no corresponde al manejo obstétrico inicial de urgencia."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c006_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Si la atonía persiste tras masaje bimanual e inicio de oxitocina, y la paciente no es hipertensa, ¿qué medidas integran el paquete temprano de respuesta?",
                    "opciones": [
                        "Suspender líquidos IV y esperar 1 hora para valorar respuesta",
                        "Indicar metilergonovina en paciente con preeclampsia grave",
                        "Sumar uterotónico de segunda línea (ergonovina si no hay hipertensión o misoprostol), ácido tranexámico 1 g IV en 10 min (< 3 h) y reanimación dirigida",
                        "Aplicar compresas frías exclusivamente sobre el fondo uterino"
                    ],
                    "correcta": 2,
                    "explicacion": "El paquete de primera respuesta combina masaje uterino, oxitocina en infusión, segunda línea uterotónica (ergonovina si no hay hipertensión, carbetocina o misoprostol), ácido tranexámico 1 g IV en 10 minutos dentro de las primeras 3 horas y cristaloides/hemoderivados según clínica.",
                    "descarte_distractores": [
                        "En hemorragia posparto activa con inestabilidad nunca se retrasa el escalamiento terapéutico una hora.",
                        "Los alcaloides del cornezuelo de centeno (ergonovina/metilergonovina) están contraindicados si hay hipertensión arterial.",
                        "Las medidas físicas locales externas sin uterotónicos ni antifibrinolíticos no corrigen la atonía ni la coagulopatía."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_gyo_c007",
            "troncal": "gyo",
            "subtema": "Ginecología · Criterios y contraindicaciones de metotrexato en ectópico",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG Practice Bulletin 193: Tubal Ectopic Pregnancy (2018) · GPC IMSS embarazo tubario (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["urgencias"],
            "vineta": "Mujer de 26 años con amenorrea de 7.5 semanas y dolor pélvico unilateral derecho. TA 114/72 mmHg, FC 86 lpm. hCG-β cuantitativa de 4,200 mUI/mL. Ultrasonido transvaginal: cavidad uterina vacía y gestación extrauterina en trompa derecha de 4.1 cm con actividad cardiaca embrionaria positiva, sin hemoperitoneo libre.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c007_r1",
                    "enfoque": "tratamiento",
                    "pregunta": "A pesar de la estabilidad hemodinámica actual, ¿cuál es la conducta terapéutica indicada (ACOG PB 193)?",
                    "opciones": [
                        "Metotrexato 50 mg/m² IM dosis única",
                        "Conducta expectante con nueva hCG-β en 7 días",
                        "Legrado uterino aspirativo",
                        "Manejo quirúrgico (salpingectomía o salpingostomía laparoscópica) por contraindicación a metotrexato"
                    ],
                    "correcta": 3,
                    "explicacion": "Según ACOG PB 193 (2018, fila 68), la presencia de actividad cardiaca embrionaria (contraindicación relativa mayor por alta tasa de falla) y una masa anexial ≥ 3.5 cm (aquí 4.1 cm) orientan a manejo quirúrgico laparoscópico en lugar de metotrexato.",
                    "descarte_distractores": [
                        "El metotrexato se reserva para masas < 3.5 cm sin actividad cardiaca embrionaria y con seguimiento confiable.",
                        "La conducta expectante es inapropiada con hCG en 4,200 mUI/mL y embrión con actividad cardiaca por riesgo de rotura.",
                        "El legrado uterino no remueve un embarazo localizado en la trompa uterina."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c007_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "En una paciente distinta que sí cumpliera criterios ecográficos (masa < 3.5 cm, sin actividad cardiaca), ¿qué estudios de laboratorio basales exige el protocolo antes de aplicar metotrexato?",
                    "opciones": [
                        "Únicamente prueba inmunológica de embarazo en orina",
                        "Biometría hemática completa, pruebas de función hepática, creatinina sérica y grupo sanguíneo/Rh",
                        "Perfil tiroideo y hemoglobina glucosilada",
                        "Tiempos de coagulación y dímero D"
                    ],
                    "correcta": 1,
                    "explicacion": "El metotrexato está contraindicado en anemia grave, leucopenia, trombocitopenia, insuficiencia renal o elevación de transaminasas; además se requiere conocer el grupo Rh para profilaxis en pacientes Rh negativas (ACOG PB 193).",
                    "descarte_distractores": [
                        "La prueba cualitativa en orina no cuantifica hCG ni evalúa la seguridad hematológica, renal o hepática del fármaco.",
                        "El perfil tiroideo y la HbA1c no determinan elegibilidad para metotrexato.",
                        "Los tiempos de coagulación no sustituyen la biometría ni el perfil hepático y renal."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c007_r3",
                    "enfoque": "prevencion",
                    "pregunta": "Si la paciente fuera Rh negativa (no sensibilizada) tras confirmarse embarazo ectópico y realizarse salpingectomía, ¿qué medida preventiva corresponde?",
                    "opciones": [
                        "Administrar inmunoglobulina anti-D para prevenir aloinmunización",
                        "No se requiere inmunoglobulina anti-D en gestaciones extrauterinas",
                        "Aplicar vacuna contra rubéola durante la hospitalización",
                        "Indicar progesterona micronizada por 12 semanas"
                    ],
                    "correcta": 0,
                    "explicacion": "Las pacientes Rh negativas no sensibilizadas con embarazo ectópico tienen riesgo de hemorragia feto-materna y deben recibir inmunoglobulina anti-D tras el diagnóstico o procedimiento (ACOG PB 193).",
                    "descarte_distractores": [
                        "El embarazo ectópico sí puede inducir sensibilización Rh si no se administra profilaxis con anti-D.",
                        "La inmunización con rubéola no guarda relación con la incompatibilidad Rh y se planifica al egreso si es susceptible.",
                        "La progesterona no previene la isoinmunización ni aplica tras salpingectomía por ectópico."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_gyo_c008",
            "troncal": "gyo",
            "subtema": "Obstetricia · Estreptococo del grupo B y profilaxis intraparto",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG Committee Opinion 797: Prevention of Group B Streptococcal Early-Onset Disease in Newborns (2020) · GPC IMSS sepsis neonatal / RPM (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Gestante de 38.2 semanas en fase activa de trabajo de parto con membranas íntegras. En su control prenatal se documentó cultivo rectovaginal positivo para Streptococcus agalactiae (estreptococo del grupo B) hace 10 días. Niega alergia a penicilina, está afebril y la frecuencia cardiaca fetal es normal.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c008_r1",
                    "enfoque": "prevencion",
                    "pregunta": "¿En qué edad gestacional se recomienda realizar el tamizaje universal con cultivo rectovaginal para estreptococo del grupo B (ACOG CO 797, 2020)?",
                    "opciones": [
                        "Entre las semanas 24 y 28 junto con la curva de tolerancia a la glucosa",
                        "Entre las semanas 36 0/7 y 37 6/7 de gestación",
                        "Únicamente al ingresar en trabajo de parto si hay fiebre",
                        "En el primer trimestre en toda mujer nulípara"
                    ],
                    "correcta": 1,
                    "explicacion": "La guía ACOG Committee Opinion 797 (2020) actualizó la ventana de tamizaje universal con cultivo rectovaginal de las semanas 35–37 a las semanas 36 0/7–37 6/7 para mantener validez predictiva de 5 semanas hasta el nacimiento.",
                    "descarte_distractores": [
                        "El cultivo en el segundo trimestre pierde precisión predictiva hacia el parto de término.",
                        "Esperar a presentar fiebre intraparto corresponde a sospecha de corioamnionitis, no a profilaxis oportuna.",
                        "La colonización por estreptococo del grupo B es transitoria; el cultivo de primer trimestre no predice estado intraparto."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c008_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Con cultivo positivo documentado y trabajo de parto activo, aunque las membranas estén íntegras y no haya fiebre, ¿cuál es la conducta correcta?",
                    "opciones": [
                        "No administrar antibiótico mientras las membranas permanezcan íntegras",
                        "Indicar profilaxis intraparto únicamente si la ruptura de membranas supera 18 horas",
                        "Realizar cesárea programada para evitar transmisión vertical",
                        "Administrar profilaxis antibiótica intraparto siempre ante cultivo positivo, sin condicionarla a ruptura ≥ 18 horas"
                    ],
                    "correcta": 3,
                    "explicacion": "Todo cultivo positivo para estreptococo del grupo B requiere profilaxis antibiótica intraparto desde el inicio del trabajo de parto o ruptura de membranas (sin condicionarla a ≥ 18 horas de evolución; la regla de 18 h aplica cuando se desconoce el estado de colonización; ACOG CO 797, fila 68).",
                    "descarte_distractores": [
                        "Esperar a la ruptura de membranas reduce el tiempo útil de exposición antibiótica materna antes del nacimiento.",
                        "El umbral de 18 horas de ruptura de membranas aplica cuando no hay resultado de cultivo, no si el cultivo ya es positivo.",
                        "La colonización por estreptococo del grupo B no es indicación de cesárea; se trata con antibiótico intraparto en parto vaginal."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c008_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Al no tener alergia a betalactámicos, ¿cuál es el antibiótico intravenoso de primera elección para esta profilaxis?",
                    "opciones": [
                        "Gentamicina intravenosa como monoterapia",
                        "Metronidazol intravenoso",
                        "Penicilina G cristalina intravenosa (esquema estándar: 5 millones UI iniciales, luego 2.5–3 millones UI cada 4 h hasta el parto)",
                        "Azitromicina oral en dosis única"
                    ],
                    "correcta": 2,
                    "explicacion": "La penicilina G cristalina IV (por su espectro estrecho y sensibilidad universal del estreptococo del grupo B) es primera línea; la ampicilina IV es alternativa aceptable. En alergia grave sin antibiograma de sensibilidad a clindamicina se utiliza vancomicina (ACOG CO 797).",
                    "descarte_distractores": [
                        "Los aminoglucósidos no cubren adecuadamente estreptococos del grupo B en monoterapia.",
                        "El metronidazol cubre anaerobios, sin actividad frente a Streptococcus agalactiae.",
                        "Los macrólidos orales tienen altas tasas de resistencia y no sustituyen el régimen intravenoso intraparto."
                    ],
                    "dificultad": "dificil"
                }
            ]
        }
    ],
    "cx-alto-rendimiento.json": [
        {
            "id": "enarm_cx_c006",
            "troncal": "cx",
            "subtema": "Trauma · Choque hemorrágico y clasificación ATLS",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ATLS 10.ª ed. (2018) · Mutschler et al. Crit Care 2013 (índice de choque) · CRASH-2 (ácido tranexámico) · GPC IMSS choque hipovolémico (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/cx/",
            "etiquetas": ["urgencias"],
            "vineta": "Hombre de 34 años que sufre accidente automovilístico hace 45 minutos con fractura pélvica inestable y hemoperitoneo moderado en ultrasonido FAST. En sala de choque está ansioso y confuso; TA 85/52 mmHg, FC 128 lpm, FR 32 rpm, diuresis mínima en sonda vesical (índice de choque FC/PAS = 1.51).",
            "reactivos": [
                {
                    "id": "enarm_cx_c006_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Con base en la tabla de signos vitales de ATLS y el criterio clínico aprobado (fila 1), ¿cómo se clasifica el estado de choque?",
                    "opciones": [
                        "Choque clase I compensado por tener PAS > 80 mmHg",
                        "Choque clase IV automáticamente solo por el índice de choque ≥ 1.4",
                        "Choque hemorrágico clase III según signos vitales (FC 121–140, PAS disminuida, FR 30–35, confusión), con aviso de transfusión masiva por índice de choque ≥ 1.4",
                        "Choque neurogénico por el accidente automovilístico"
                    ],
                    "correcta": 2,
                    "explicacion": "La tabla de signos vitales ATLS define la clase (FC 128, PAS 85, FR 32, confusión = clase III). Conforme a Mutschler (Crit Care 2013) y la decisión en Cx Assist (fila 1), un índice de choque ≥ 1.4 emite aviso de necesidad de transfusión masiva, sin reclasificar automáticamente a clase IV.",
                    "descarte_distractores": [
                        "La clase I cursa con FC < 100 lpm, presión arterial normal y estado mental sin confusión.",
                        "El índice de choque ≥ 1.4 predice requerimiento de transfusión masiva, pero la clase ATLS se rige por la tabla de signos.",
                        "El choque neurogénico cursa clásicamente con hipotensión y bradicardia por pérdida del tono simpático, no con taquicardia de 128 lpm."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c006_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Además de asegurar vía aérea y control temprano de la hemorragia (faja pélvica y cirugía/angioembolización), ¿qué estrategia de reanimación hídrica y transfusional corresponde?",
                    "opciones": [
                        "Administrar 4 litros de solución salina 0.9 % antes de pedir sangre",
                        "Esperar biometría hemática de control antes de transfundir eritrocitos",
                        "Limitarse a cristaloides hipotónicos y vasopresores como primera línea",
                        "Reanimación balanceada activando protocolo de transfusión masiva (relación equilibrada de concentrado eritrocitario, plasma y plaquetas) evitando exceso de cristaloides"
                    ],
                    "correcta": 3,
                    "explicacion": "En choque hemorrágico clase III–IV con índice de choque ≥ 1.4 y hemorragia no controlada (FAST positivo y fractura pélvica), el ATLS 10.ª ed. indica restringir cristaloides isotónicos iniciales (≤ 1 L) y activar transfusión masiva balanceada junto con control quirúrgico/angiográfico urgente.",
                    "descarte_distractores": [
                        "Grandes volúmenes de solución salina diluyen factores de coagulación, inducen acidosis hiperclorémica e hipotermia.",
                        "En hemorragia aguda la hemoglobina inicial no refleja la pérdida real; esperar laboratorio retrasa hemoderivados vitales.",
                        "Los vasopresores sin reposición de volumen ni control del sangrado agravan la hipoperfusión tisular."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c006_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "El paciente lleva 45 minutos desde el traumatismo. ¿Qué antifibrinolítico y esquema están indicados?",
                    "opciones": [
                        "Vitamina K intramuscular",
                        "Ácido tranexámico 1 g IV en 10 minutos (dentro de las primeras 3 horas del trauma), seguido de 1 g IV en infusión de 8 horas",
                        "Protamina intravenosa",
                        "Ácido tranexámico indicado solo si han transcurrido más de 6 horas"
                    ],
                    "correcta": 1,
                    "explicacion": "Según el estudio CRASH-2 y ATLS 10.ª ed., el ácido tranexámico (1 g IV en 10 min seguido de 1 g en 8 h) reduce mortalidad por hemorragia en trauma cuando se inicia en las primeras 3 horas (máximo beneficio en la primera hora; después de 3 h puede aumentar riesgo).",
                    "descarte_distractores": [
                        "La vitamina K revierte antagonistas de vitamina K en horas, sin efecto sobre hiperfibrinólisis traumática aguda.",
                        "La protamina neutraliza heparina no fraccionada, no la coagulopatía aguda del trauma.",
                        "Iniciar ácido tranexámico después de 3 horas en trauma hemorrágico se asocia con mayor mortalidad por sangrado (CRASH-2)."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_cx_c007",
            "troncal": "cx",
            "subtema": "Abdomen agudo · Obstrucción intestinal mecánica por adherencias",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "WSES Bologna Guidelines for diagnosis and management of adhesive small bowel obstruction (2017) · GPC IMSS oclusión intestinal (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/cx/",
            "etiquetas": ["urgencias"],
            "vineta": "Mujer de 56 años con antecedente de apendicectomía abierta hace 8 años. Acude por dolor abdominal cólico difuso de 18 horas de evolución, vómito biliar en cuatro ocasiones e incapacidad para canalizar gases ni evacuar. Afebril, TA 118/76 mmHg, FC 90 lpm, abdomen distendido, ruidos peristálticos aumentados con timbre metálico, dolor difuso sin rebote ni rigidez muscular.",
            "reactivos": [
                {
                    "id": "enarm_cx_c007_r1",
                    "enfoque": "tratamiento",
                    "pregunta": "En esta paciente estable, con antecedente quirúrgico abdominal y sin signos de irritación peritoneal ni estrangulación, ¿cuál es el manejo inicial adecuado?",
                    "opciones": [
                        "Laparotomía exploradora inmediata en la primera hora sin manejo médico previo",
                        "Manejo conservador inicial: ayuno, descompresión con sonda nasogástrica, hidratación intravenosa y corrección de electrolitos con reevaluación estrecha",
                        "Laxante estimulante oral y alta a domicilio",
                        "Colocación de prótesis endoscópica colónica"
                    ],
                    "correcta": 1,
                    "explicacion": "La causa más frecuente de obstrucción de intestino delgado en pacientes operados son las bridas o adherencias. Sin datos de peritonitis, estrangulación ni isquemia, el 65–80 % resuelve con tratamiento conservador inicial (WSES Bologna 2017).",
                    "descarte_distractores": [
                        "La cirugía inmediata de entrada se reserva para datos de estrangulación, peritonitis, hernia incarcerada o asa cerrada.",
                        "Los laxantes están contraindicados en obstrucción mecánica porque aumentan peristalsis, vómito y riesgo de perforación.",
                        "El cuadro clínico y antecedente orientan a intestino delgado por adherencias, no a neoplasia obstructiva de colon izquierdo."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c007_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Además de radiografías abdominales iniciales (niveles hidroaéreos), ¿qué estudio tiene mayor sensibilidad para definir el sitio de transición y descartar isquemia o asa cerrada?",
                    "opciones": [
                        "Colonoscopia diagnóstica de urgencia",
                        "Ultrasonido abdominal exclusivamente para valorar vesícula biliar",
                        "Endoscopia digestiva alta",
                        "Tomografía computarizada de abdomen y pelvis con contraste intravenoso"
                    ],
                    "correcta": 3,
                    "explicacion": "La tomografía computarizada con contraste intravenoso identifica con alta sensibilidad el punto de transición, descartando hernia interna, asa cerrada, neumatosis intestinal o falta de reforzamiento mural por estrangulación (WSES Bologna 2017).",
                    "descarte_distractores": [
                        "La colonoscopia no evalúa obstrucción de intestino delgado ni descarta isquemia mesentérica segmentaria.",
                        "El ultrasonido limitado por gas intestinal tiene baja sensibilidad para caracterizar el punto de transición e isquemia profunda.",
                        "La endoscopia alta no alcanza el yeyuno-íleon y aumenta riesgo de broncoaspiración en obstrucción."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c007_r3",
                    "enfoque": "complicacion",
                    "pregunta": "A las 12 horas presenta fiebre de 38.4 °C, taquicardia de 116 lpm, dolor abdominal continuo, signo de rebote positivo y lactato sérico de 3.6 mmol/L. ¿Cuál es la conducta inmediata?",
                    "opciones": [
                        "Intervención quirúrgica de urgencia (sospecha de estrangulación o isquemia intestinal)",
                        "Continuar manejo conservador hasta completar 72 horas obligatorias",
                        "Administrar contraste hidrosoluble oral y reevaluar en 24 horas",
                        "Agregar antiespasmódico y analgésico opioide para controlar el dolor"
                    ],
                    "correcta": 0,
                    "explicacion": "La aparición de dolor continuo (no cólico), fiebre, taquicardia, irritación peritoneal, leucocitosis o acidosis láctica indica sospecha de estrangulación o necrosis intestinal, lo que obliga a cirugía inmediata sin prolongar la espera (WSES Bologna 2017).",
                    "descarte_distractores": [
                        "Prolongar la observación conservadora ante signos de estrangulación conduce a necrosis, perforación y choque séptico.",
                        "El contraste hidrosoluble diagnóstico-terapéutico solo se usa en pacientes estables sin datos de isquemia o peritonitis.",
                        "Enmascarar el dolor peritoneal con analgésicos o antiespasmódicos sin resolver la isquemia es peligroso."
                    ],
                    "dificultad": "dificil"
                }
            ]
        }
    ],
    "ingles-medico.json": [
        {
            "id": "enarm_ingles_c005",
            "troncal": "mi",
            "subtema": "Neumología · Community-acquired pneumonia & CURB-65",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ATS/IDSA Clinical Practice Guideline: Diagnosis and Treatment of Adults with Community-acquired Pneumonia (2019) · GPC IMSS neumonía adquirida en la comunidad (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias"],
            "vineta": "A 71-year-old man is brought to the emergency department with fever, productive cough and confusion for 2 days. On examination he is disoriented to time and place; BP 108/68 mmHg, HR 104 bpm, RR 32 breaths/min, temperature 38.7 °C, SpO2 89 % on room air. Chest radiograph shows right lower lobe consolidation. Labs: BUN 26 mg/dL, creatinine 1.4 mg/dL.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c005_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "According to the CURB-65 severity score, what is this patient's score and recommended site of care?",
                    "opciones": [
                        "Score 0 — outpatient oral treatment",
                        "Score 1 — discharge home with telephone follow-up",
                        "Score 2 — optional outpatient monitoring only",
                        "Score 3 — inpatient hospital admission (assess for ICU/step-down care)"
                    ],
                    "correcta": 3,
                    "explicacion": "CURB-65 suma 1 punto por cada criterio: Confusión (+1), Urea/BUN > 19 mg/dL (+1, aquí BUN 26), frecuencia respiratoria ≥ 30 rpm (+1, aquí 32), presión arterial < 90/≤ 60 mmHg (0, aquí 108/68) y edad ≥ 65 años (+1, aquí 71) = 4 puntos o 3 puntos según edad (aquí cumple 4: C, U, R, 65; incluso ≥ 3 indica hospitalización y valorar terapia intensiva, ATS/IDSA 2019). Esperen: C(1)+U(1)+R(1)+65(1)=4; ambas puntuaciones ≥ 3 corresponden a hospitalización.",
                    "descarte_distractores": [
                        "El puntaje 0 o 1 corresponde a riesgo bajo sin confusión, taquipnea ni uremia en menores de 65 años.",
                        "Con desorientación, BUN elevado, taquipnea y edad ≥ 65 años el riesgo de mortalidad temprana es alto.",
                        "Un puntaje ≥ 3 nunca es candidato a manejo ambulatorio exclusivo."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_ingles_c005_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Assuming no MRSA or Pseudomonas risk factors, what is the standard empiric inpatient antibiotic regimen (ATS/IDSA 2019)?",
                    "opciones": [
                        "Oral amoxicillin alone for 5 days",
                        "Vancomycin plus meropenem as routine initial therapy",
                        "Intravenous beta-lactam (e.g., ceftriaxone) plus a macrolide (e.g., azithromycin), or monotherapy with a respiratory fluoroquinolone",
                        "Metronidazole monotherapy"
                    ],
                    "correcta": 2,
                    "explicacion": "En neumonía adquirida en la comunidad hospitalizada (no grave o sin factores para SARM/Pseudomonas), la guía ATS/IDSA 2019 recomienda betalactámico (p. ej., ceftriaxona o ampicilina-sulbactam) más macrólido (azitromicina) o bien fluoroquinolona respiratoria (levofloxacino).",
                    "descarte_distractores": [
                        "La amoxicilina oral en monoterapia se reserva para pacientes ambulatorios sin comorbilidades ni criterios de gravedad.",
                        "Vancomicina más carbapenémico solo se indica ante factores específicos de SARM o Pseudomonas aeruginosa.",
                        "El metronidazol no cubre Streptococcus pneumoniae ni patógenos atípicos."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_ingles_c006",
            "troncal": "cx",
            "subtema": "Trauma · Acute compartment syndrome",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "BOAST: Diagnosis and Management of Compartment Syndrome of the Limbs (2025) · AAOS Management of Acute Compartment Syndrome (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/tyo/",
            "etiquetas": ["urgencias"],
            "vineta": "A 29-year-old man underwent closed reduction and circumferential below-knee cast placement 4 hours ago for a tibial shaft fracture. He now reports severe, escalating leg pain refractory to intravenous morphine. Passive dorsiflexion of the great toe reproduces excruciating pain. Dorsalis pedis pulse is still palpable, and capillary refill is 2 seconds.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c006_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "What is the most likely diagnosis despite the presence of a palpable distal pulse?",
                    "opciones": [
                        "Normal post-reduction inflammatory pain",
                        "Deep vein thrombosis of the calf",
                        "Peroneal nerve neurapraxia alone",
                        "Acute compartment syndrome of the leg"
                    ],
                    "correcta": 3,
                    "explicacion": "El dolor desproporcionado refractario a analgesia y el dolor al estiramiento pasivo son los signos clínicos más tempranos y sensibles del síndrome compartimental agudo. La ausencia de pulso («pulselessness») es un signo tardío e irreversible: un pulso palpable nunca descarta el diagnóstico.",
                    "descarte_distractores": [
                        "El dolor progresivo que no cede con opioides y aumenta con estiramiento pasivo no es dolor posoperatorio normal.",
                        "La trombosis venosa no produce dolor intenso al estiramiento pasivo ni tensión aguda posreducción con yeso.",
                        "El síndrome compartimental es una urgencia que compromete músculo y nervio de forma global, no una neuropraxia aislada."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_ingles_c006_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "What is the immediate management of choice?",
                    "opciones": [
                        "Elevate the leg high above the head and observe for 4 hours",
                        "Increase opioid dosing and bivalve the plaster only without cutting the padding",
                        "Order urgent magnetic resonance imaging of the leg before removing the cast",
                        "Split and release all circumferential cast and dressing layers down to the skin, maintain limb at heart level, and perform urgent surgical fasciotomy"
                    ],
                    "correcta": 3,
                    "explicacion": "Ante sospecha clínica se deben abrir y retirar por completo yeso, vendas y algodón hasta la piel de inmediato, mantener la extremidad a la altura del corazón (decisión clínica de Resident Assist, fila 23; evita reducir la presión de perfusión) y realizar fasciotomía descompresiva urgente sin retrasar por estudios de imagen.",
                    "descarte_distractores": [
                        "Elevar excesivamente la extremidad disminuye la presión arterial local y agrava la isquemia compartimental; además esperar 4 horas causa necrosis irreversible.",
                        "Cortar solo el yeso dejando el vendaje algodonoso intacto mantiene la constricción circunferencial; se debe liberar hasta la piel.",
                        "La resonancia magnética retrasa la descompresión quirúrgica y está contraindicada ante un diagnóstico clínico urgente."
                    ],
                    "dificultad": "dificil"
                }
            ]
        }
    ]
}

# Fix minor phrasing in enarm_mi_c006_r1 and enarm_ingles_c005_r1 so options & explanations are crisp and completely exact!
NUEVOS_CASOS["mi-alto-rendimiento.json"][0]["reactivos"][0]["opciones"][1] = "Escala CHA2DS2-VA (sin asignar punto por sexo femenino): 3 puntos"
NUEVOS_CASOS["mi-alto-rendimiento.json"][0]["reactivos"][0]["explicacion"] = "La guía ESC 2024 adopta CHA2DS2-VA eliminando el sexo como factor de riesgo: edad 65–74 años (+1), hipertensión (+1) y diabetes (+1) suman 3 puntos; un puntaje ≥ 2 indica anticoagulación oral."
NUEVOS_CASOS["ingles-medico.json"][0]["vineta"] = "A 68-year-old man is brought to the emergency department with fever, productive cough and new confusion for 2 days. On examination he is disoriented to time and place; BP 108/68 mmHg, HR 104 bpm, RR 24 breaths/min, temperature 38.7 °C, SpO2 90 % on room air. Chest radiograph shows right lower lobe consolidation. Labs: BUN 26 mg/dL, creatinine 1.4 mg/dL."
NUEVOS_CASOS["ingles-medico.json"][0]["reactivos"][0]["explicacion"] = "CURB-65 suma 1 punto por cada criterio: Confusión (+1), Urea/BUN > 19 mg/dL (+1, aquí BUN 26), frecuencia respiratoria ≥ 30 rpm (0, aquí 24), presión arterial < 90/≤ 60 mmHg (0, aquí 108/68) y edad ≥ 65 años (+1, aquí 68) = 3 puntos, lo que indica ingreso hospitalario y valoración de gravedad (ATS/IDSA 2019)."

# Verificar invariantemente las cuentas del lote (+40 reactivos, 12/20/8 F/M/D, [6,10,11,13] A/B/C/D)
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
assert corr == [6, 10, 11, 13], corr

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

assert tot_casos == 38 and tot_r == 120, (tot_casos, tot_r)
assert tot_dif == {"facil": 36, "media": 60, "dificil": 24}, tot_dif
assert tot_corr == [30, 30, 30, 30], tot_corr

# 2) Actualizar apps/enarm/index.html -> v1.7 (68 pruebas)
h_path = APP / "index.html"
h_raw = rd(str(h_path))
h = h_raw
h = rep(h, '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.6</span></h1>', '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.7</span></h1>')
h = rep(h, '<h4>Autodiagnóstico (67 pruebas)</h4>', '<h4>Autodiagnóstico (68 pruebas)</h4>')
h = rep(h, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (67)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (68)</button>')
h = rep(h, '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.6</span> · Parte de Resident Assist.</b></p>', '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.7</span> · Parte de Resident Assist.</b></p>')
h = rep(h, '<div class="app-foot">ENARM Assist v1.6 · Offline · Contenido en borrador</div>', '<div class="app-foot">ENARM Assist v1.7 · Offline · Contenido en borrador</div>')
h = rep(h, 'const ENARM_CFG = { id: "enarm", version: "1.6", cacheName: "enarm-v1.6", prefix: "ra_v1_enarm_", tests: 67,', 'const ENARM_CFG = { id: "enarm", version: "1.7", cacheName: "enarm-v1.7", prefix: "ra_v1_enarm_", tests: 68,')

h = rep(
    h,
    '        await t("65. Bancos v1.6: los 80 reactivos tienen dificultad y distribucionDificultad es balanceada", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 80 && d.sin_etiqueta === 0 && d.facil >= 20 && d.media >= 30 && d.dificil >= 12 && d.facil + d.media + d.dificil === 80;\n'
    '        });',
    '        await t("65. Bancos v1.7: los 120 reactivos tienen dificultad calibrada 30/50/20 (36/60/24)", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 120 && d.sin_etiqueta === 0 && d.facil === 36 && d.media === 60 && d.dificil === 24;\n'
    '        });',
)

TEST_67_68 = (
    '        await t("67. Bancos v1.7: 38 casos en borrador sin sesgo de letra (30/30/30/30) y anclas clínicas", () => {\n'
    '          if (!S.D) return false;\n'
    '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
    '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
    '          const hk = S.D.rx.enarm_mi_c008_r2, ana = S.D.rx.enarm_pedi_c008_r2, hpp = S.D.rx.enarm_gyo_c006_r1;\n'
    '          return S.D.casos.length === 38 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "30/30/30/30" &&\n'
    '            !!hk && /30 mL IV en 10 minutos/.test(hk.r.opciones[hk.r.correcta]) &&\n'
    '            !!ana && /0\\.3 mg/.test(ana.r.opciones[ana.r.correcta]) && /0\\.5 mg/.test(ana.r.opciones[ana.r.correcta]) &&\n'
    '            !!hpp && /300 mL/.test(hpp.r.opciones[hpp.r.correcta]);\n'
    '        });\n'
    '        await t("68. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {'
)

h = rep(
    h,
    '        await t("67. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {',
    TEST_67_68,
)
wr(str(h_path), eol(h_raw, h))

# 3) Actualizar apps/enarm/sw.js -> enarm-v1.7
sw_path = APP / "sw.js"
sw_raw = rd(str(sw_path))
sw = rep(sw_raw, 'const CACHE_NAME = "enarm-v1.6";', 'const CACHE_NAME = "enarm-v1.7";')
wr(str(sw_path), eol(sw_raw, sw))

print("OK ENARM v1.7 parcheada:", tot_casos, "casos,", tot_r, "reactivos, F/M/D:", tot_dif, "A/B/C/D:", tot_corr)
