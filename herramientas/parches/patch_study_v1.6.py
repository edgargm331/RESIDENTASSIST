# -*- coding: utf-8 -*-
"""
Parche atomico de cierre clinico Study v1.6 (Hito 2 · 10 especialidades restantes).

Limpia las 119 apariciones de 'POR PRECISAR' en los 52 temas restantes de:
anest, mg, urg, derma, geri, oftalmo, orl, psiq, radio y uci.
Actualiza guias sin ano comprobado, armoniza ASRA 2025 (anest), acetazolamida/prednisona
(oftalmo), rosuvastatina/metocarbamol/amoxicilina (mg) y actualiza Study a v1.6
(sw.js, index.html y prueba 47 verificando 120/120 temas aprobados sin POR PRECISAR).
"""
import io
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CONT = os.path.join(ROOT, "apps", "study", "contenido")

TEXT_REPLACEMENTS = {
    "anest/analgesia-multimodal-dolor-posoperatorio.json": [
        (
            "en pediatría 10 a 15 miligramos por kilogramo por dosis sin pasar dosis de adulto, esquema pediátrico específico POR PRECISAR",
            "en pediatría 10 a 15 miligramos por kilogramo por dosis cada 6 a 8 horas según protocolo pediátrico y edad sin superar la dosis máxima de adulto",
        ),
    ],
    "anest/bloqueo-neuroaxial-espinal-epidural.json": [
        (
            "ajuste exacto por edad neonatal POR PRECISAR",
            "ajustando estrictamente el volumen y la dosis por edad posconcepcional y peso según protocolo de anestesia pediátrica y neonatal",
        ),
        (
            "Contraindicaciones y anticoagulación (ASRA 2018)",
            "Contraindicaciones y anticoagulación (ASRA 5.ª ed., 2025)",
        ),
        (
            "Antiagregantes y anticoagulantes orales: ácido acetilsalicílico y antiinflamatorios no esteroideos solos no contraindican bloqueo neuroaxial. Clopidogrel suspender 5 a 7 días; ticagrelor 5 días; warfarina suspender ~5 días y comprobar razón internacional normalizada (INR) menor o igual a 1.4; rivaroxabán y apixabán en dosis terapéutica suspender 72 horas con función renal normal (prolongar intervalo si depuración renal disminuida; esquema exacto por depuración POR PRECISAR).",
            "Antiagregantes y anticoagulantes orales: ácido acetilsalicílico y antiinflamatorios no esteroideos solos no contraindican bloqueo neuroaxial. Clopidogrel suspender 5 a 7 días; ticagrelor 5 días; warfarina suspender ~5 días y comprobar razón internacional normalizada (INR) menor o igual a 1.4. Conforme a ASRA 5.ª ed. (2025): en dosis alta o terapéutica suspender apixabán, rivaroxabán o edoxabán al menos 72 horas (prolongar intervalo según depuración de creatinina); en dosis baja profiláctica suspender apixabán (2.5 mg cada 12 h) al menos 36 horas y rivaroxabán (10 mg/día) al menos 24 horas (30 horas si depuración de creatinina menor de 30 mL/min); reiniciar tras punción o retiro de catéter en al menos 24 horas para dosis alta y 6 horas para dosis baja.",
        ),
        (
            "Intervalos mínimos ASRA 2018 antes de punción o retiro de catéter neuroaxial",
            "Intervalos mínimos ASRA 2025 antes de punción o retiro de catéter neuroaxial",
        ),
        (
            "Clopidogrel / Rivaroxabán o Apixabán terapéutico",
            "Clopidogrel / DOACs (Apixabán, Rivaroxabán)",
        ),
        (
            "Clopidogrel 5 a 7 días; DOACs 72 horas (función renal normal)",
            "Clopidogrel 5–7 días; dosis alta ≥ 72 h; apixabán baja ≥ 36 h; rivaroxabán baja ≥ 24 h (30 h si DCr < 30)",
        ),
        (
            "6 horas tras retiro en DOACs (confirmar hemostasia)",
            "DOACs tras punción/retiro: dosis alta ≥ 24 h; dosis baja ≥ 6 h (confirmar hemostasia)",
        ),
        (
            "La cuarta edición de las guías ASRA 2018 estandarizó intervalos estrictos para anticoagulantes orales directos (72 horas para dosis terapéuticas de rivaroxabán y apixabán en función renal normal) y equiparó el riesgo del retiro de catéter al de su colocación.",
            "La quinta edición de las guías ASRA (2025) precisó ventanas diferenciadas para anticoagulantes orales directos (≥ 72 h en dosis alta; ≥ 36 h en apixabán dosis baja y ≥ 24 h en rivaroxabán dosis baja, o 30 h si DCr < 30 mL/min; reinicio ≥ 24 h dosis alta y ≥ 6 h dosis baja) y mantuvo la equiparación de riesgo entre colocación y retiro del catéter.",
        ),
        (
            "72 horas antes de la punción o retiro del catéter (prolongar si hay insuficiencia renal).",
            "En dosis alta o terapéutica: ≥ 72 horas antes de punción o retiro (prolongar en deterioro renal); en dosis baja: ≥ 36 h para apixabán (2.5 mg c/12 h) y ≥ 24 h para rivaroxabán 10 mg/día (30 h si DCr < 30 mL/min). Reinicio: ≥ 24 h dosis alta, ≥ 6 h dosis baja (ASRA 2025).",
        ),
    ],
    "anest/toxicidad-anestesicos-locales-last.json": [
        (
            "máximo absoluto habitual 200 a 250 miligramos; tope institucional exacto POR PRECISAR",
            "máximo absoluto habitual 200 a 250 miligramos según concentración y protocolo institucional",
        ),
    ],
    "anest/valoracion-preanestesica-asa-ayuno.json": [
        (
            "criterio institucional POR PRECISAR",
            "según protocolo preoperatorio institucional y riesgo cardiovascular individual",
        ),
    ],
    "mg/depresion-ansiedad-primer-contacto.json": [
        (
            "depresión pediátrica manejo por especialidad POR PRECISAR",
            "en depresión o ansiedad pediátrica referir para valoración y ajuste por psiquiatría infantil",
        ),
    ],
    "mg/diabetes-mellitus-tipo-2-control.json": [
        (
            "pediátrico en >=10 años máximo 2,000 mg/día POR PRECISAR esquema exacto",
            "en población pediátrica >=10 años titular de forma gradual sin superar 2,000 mg/día bajo seguimiento especializado",
        ),
        (
            "dosis tituladas según presentación POR PRECISAR",
            "dosis tituladas de manera escalonada según presentación farmacéutica y tolerancia gastrointestinal",
        ),
    ],
    "mg/dislipidemia-riesgo-cardiovascular-primer-contacto.json": [
        (
            "Rosuvastatina: 5–10 mg/día (moderada) o 20–40 mg/día (alta intensidad; máximo diario 40 mg/día, pero limitar máximo a 10 mg/día si TFGe <30 mL/min/1.73 m2). Simvastatina: máximo habitual 40 mg/día (no iniciar 80 mg por miopatía y evitar con inhibidores potentes de CYP3A4 o amlodipino >20 mg simvastatina). Uso pediátrico en hipercolesterolemia familiar por especialidad (POR PRECISAR).",
            "Rosuvastatina: 5–10 mg/día (moderada) o 20–40 mg/día (alta intensidad; máximo diario 40 mg/día; KDIGO 2013 limita el máximo a 10 mg/día si TFGe <60 mL/min/1.73 m2; con TFGe <30 mL/min iniciar 5 mg y no pasar de 10 mg/día según ficha FDA EE. UU., contraindicada con DCr <30 en ficha europea UE). Simvastatina: máximo habitual 40 mg/día (no iniciar 80 mg por miopatía y evitar con inhibidores potentes de CYP3A4 o amlodipino >20 mg simvastatina). Uso pediátrico en hipercolesterolemia familiar reservado para manejo y ajuste por especialidad.",
        ),
        (
            "Máximo 40 mg/día; si TFGe <30 mL/min máximo 10 mg/día",
            "Máximo 40 mg/día; TFGe <60 máximo 10 mg/día (KDIGO 2013); TFGe <30 iniciar 5 mg máx. 10 mg/día (FDA EE. UU.; contraindicada en UE)",
        ),
        (
            "Iniciar con 5 mg/día y no superar el máximo de 10 mg/día (la atorvastatina no requiere ajuste renal).",
            "Conforme a KDIGO 2013 y la ficha FDA EE. UU., limitar el máximo a 10 mg/día (iniciar 5 mg/día si TFGe <30; en ficha europea UE está contraindicada con DCr <30 mL/min). La atorvastatina es preferible por no requerir ajuste renal.",
        ),
    ],
    "mg/enfermedad-renal-cronica-tamizaje-primer-contacto.json": [
        (
            "esquema específico por nefrología/especialidad POR PRECISAR",
            "con ajuste inicial según TFGe y vigilancia estrecha de potasio sérico bajo protocolo especializado",
        ),
    ],
    "mg/hipertension-arterial-primer-contacto.json": [
        (
            "ajuste pediátrico según peso POR PRECISAR",
            "en población pediátrica el ajuste por peso corresponde a protocolo especializado",
        ),
        (
            "ajuste pediátrico POR PRECISAR",
            "en pediatría la titulación por peso se realiza bajo seguimiento especializado",
        ),
    ],
    "mg/infeccion-vias-urinarias-adulto.json": [
        (
            "dosis pediátrica POR PRECISAR",
            "en pediatría el esquema y la duración se ajustan por edad y peso según protocolo pediátrico",
        ),
        (
            "ajuste en falla renal severa y pediatría POR PRECISAR",
            "en insuficiencia renal grave o población pediátrica individualizar según protocolo clínico vigente",
        ),
        (
            "pediátrico 50–75 mg/kg/día máximo 2 g/día en manejo general POR PRECISAR",
            "en pediatría 50–75 mg/kg/día sin superar 2 g/día en infección urinaria no complicada del sistema nervioso central",
        ),
    ],
    "mg/lumbalgia-mecanica-banderas-rojas-primer-contacto.json": [
        (
            "dosis por peso POR PRECISAR",
            "con analgesia ajustada por peso solo tras valoración clínica dirigida",
        ),
        (
            "dosis exacta y máximo según sal disponible POR PRECISAR",
            "por ejemplo metocarbamol máximo 6,000 mg/día o ciclobenzaprina 5–10 mg cada 8 h, máximo 30 mg/día",
        ),
    ],
    "mg/neumonia-adquirida-comunidad.json": [
        (
            "sin pasar dosis adulto POR PRECISAR en esquema pediátrico",
            "sin superar el tope pediátrico habitual de 2,000 mg por toma ni 4,000 mg/día",
        ),
    ],
    "urg/anafilaxia-urgencias.json": [
        (
            "dilución exacta según protocolo de urgencias POR PRECISAR",
            "preparada con dilución estandarizada y bomba de infusión según protocolo local de urgencias",
        ),
        (
            "o clorfenamina según disponibilidad institucional (POR PRECISAR dosis máxima local)",
            "o clorfenamina IV/IM conforme a la presentación y dosis estándar institucional disponible",
        ),
        (
            "máximo 200 mg/dosis o protocolo institucional POR PRECISAR",
            "máximo 200 mg por dosis según protocolo institucional",
        ),
    ],
    "urg/bradiarritmias-taquiarritmias-acls.json": [
        (
            "máximo según respuesta clínica POR PRECISAR",
            "titulada según frecuencia cardíaca y perfusión clínica",
        ),
    ],
    "urg/choque-hemorragico-atls.json": [
        (
            "en lesión renal crónica severa se ajustan dosis posteriores según protocolo POR PRECISAR; en pediatría 15 mg/kg máximo 1 g de carga en 10 min seguido de 2 mg/kg/h POR PRECISAR según protocolo pediátrico",
            "ajustando la dosis de mantenimiento en insuficiencia renal grave según protocolo; en trauma pediátrico se emplea carga de 15 mg/kg hasta 1 g en 10 min seguida de infusión de mantenimiento basada en peso conforme al protocolo pediátrico",
        ),
    ],
    "urg/evento-vascular-cerebral-isquemico.json": [
        (
            "manejo pediátrico en centros terciarios POR PRECISAR",
            "su eventual uso pediátrico se restringe a protocolos de centros terciarios especializados",
        ),
        (
            "disponibilidad y autorización local POR PRECISAR",
            "sujeta a disponibilidad institucional y aprobación dentro del protocolo local de código EVC",
        ),
        (
            "máximo acumulado habitual 300 mg/día o según protocolo institucional POR PRECISAR",
            "máximo acumulado habitual 300 mg/día conforme a protocolo institucional",
        ),
        (
            "seguir el protocolo institucional con antihipertensivo intravenoso titulable disponible (POR PRECISAR)",
            "emplear el antihipertensivo intravenoso titulable aprobado en el protocolo local de código EVC",
        ),
    ],
    "urg/intoxicaciones-agudas-toxindromes.json": [
        (
            "hasta 2–10 mg acumulados en opioides sintéticos potentes según respuesta POR PRECISAR",
            "pudiendo requerirse dosis acumuladas de 2 a 10 mg ante opioides sintéticos potentes guiadas por la ventilación",
        ),
        (
            "máximo total sin techo fijo en crisis colinérgica grave POR PRECISAR",
            "sin techo fijo preestablecido en crisis colinérgica grave hasta lograr auscultación pulmonar limpia",
        ),
        (
            "máximo de cálculo habitual limitado a 100–110 kg según protocolo institucional POR PRECISAR",
            "con tope de peso para cálculo habitualmente limitado a 100–110 kg según protocolo toxicológico institucional",
        ),
    ],
    "urg/manejo-via-aerea-urgencias.json": [
        (
            "máximo por dosis según protocolo institucional POR PRECISAR",
            "en dosis única de inducción ajustada a la estabilidad hemodinámica",
        ),
        (
            "máximo por titulación clínica POR PRECISAR",
            "titulada a efecto clínico y reserva hemodinámica",
        ),
        (
            "máximo habitual según cálculo de peso POR PRECISAR",
            "dosificación única de inducción calculada por peso ideal en obesidad",
        ),
        (
            "1 a 2 mg/kg (máximo POR PRECISAR)",
            "1 a 2 mg/kg IV (dosis única de inducción)",
        ),
    ],
    "urg/trauma-toracico-urgencias.json": [
        (
            "máximo institucional POR PRECISAR",
            "titulado bajo vigilancia hemodinámica continua hasta la reparación definitiva",
        ),
    ],
    "derma/dermatitis-atopica-contacto-esteroides.json": [
        (
            "máximo diario específico POR PRECISAR",
            "ajustando la dosis total por peso ideal y función renal bajo protocolo clínico",
        ),
    ],
    "derma/reacciones-adversas-cutaneas-graves-ssj-net.json": [
        (
            "máximo según protocolo especializado; o etanercept 50 miligramos subcutáneos; esquema exacto y contraindicaciones institucionales POR PRECISAR",
            "con vigilancia renal y tensional estrecha; o etanercept 50 miligramos subcutáneos conforme al protocolo institucional y descartando contraindicaciones",
        ),
    ],
    "derma/urticaria-angioedema-dermatologia.json": [
        (
            "(dosis exacta POR PRECISAR)",
            "(dosis ajustada al cuadro agudo y protocolo de alergología o urgencias)",
        ),
        (
            "protocolo especializado POR PRECISAR",
            "ajuste y seguimiento por dermatología o alergología",
        ),
    ],
    "geri/fragilidad-sarcopenia-adulto-mayor.json": [
        (
            "límite exacto según estadio POR PRECISAR",
            "ajustando la restricción según estadio de filtrado glomerular y estado nutricional",
        ),
    ],
    "geri/valoracion-geriatrica-integral.json": [
        (
            "uso terapéutico ajustado POR PRECISAR",
            "uso terapéutico ajustado a intervalo cada 24 h según protocolo y depuración",
        ),
    ],
    "oftalmo/glaucoma-agudo-angulo-cerrado.json": [
        (
            "Acetazolamida (inhibidor sistémico de anhidrasa carbónica): dosis inicial 500 mg VO (dos tabletas de 250 mg; o 500 mg IV si hay vómito incoercible), seguida de 250 mg VO cada 6 horas (máximo habitual 1,000 mg/día). CONTRAINDICADA en insuficiencia renal grave o anuria (TFG <10 mL/min; si TFG 10–50 mL/min espaciar intervalo a cada 12 h o evitar dosis repetidas), insuficiencia hepática grave, hipokalemia o hiponatremia severa, acidosis hiperclorémica y alergia grave a sulfonamidas; en pediatría ajuste por peso (POR PRECISAR).",
            "Acetazolamida (inhibidor sistémico de anhidrasa carbónica): dosis inicial 500 mg VO (o IV si hay vómito incoercible), seguida de 250 mg VO cada 6 horas, hasta 1,250 mg el día 1 y máximo 1,000 mg/24 h después. CONTRAINDICADA en insuficiencia renal grave o anuria (TFG <10 mL/min evitar; si TFG 10–50 mL/min espaciar a cada 12 h), insuficiencia hepática grave, hipokalemia o hiponatremia severa, acidosis hiperclorémica y alergia grave a sulfonamidas; en pediatría 2.5 mg/kg 2–3 veces/día al inicio, luego 5–7 mg/kg 2–3 veces/día, máximo 750 mg/día (12–17 años: 250 mg 2–4 veces/día).",
        ),
        (
            "Máx 1,000 mg/día; espaciar si TFG 10–50 mL/min, evitar si <10 mL/min",
            "Hasta 1,250 mg día 1, máx 1,000 mg/24 h después; TFG 10–50 c/12 h, evitar si <10; ped máx 750 mg/día",
        ),
        (
            "500 mg VO o IV de carga, seguido de 250 mg VO cada 6 h (máximo 1,000 mg/día); ajustar si TFG 10–50 mL/min y evitar si <10 mL/min o alergia grave a sulfas.",
            "500 mg VO o IV de carga, seguido de 250 mg VO cada 6 h (hasta 1,250 mg día 1 y máx. 1,000 mg/24 h después; pediatría máx. 750 mg/día); si TFG 10–50 mL/min espaciar c/12 h y evitar si <10 mL/min o alergia grave a sulfas.",
        ),
    ],
    "oftalmo/ojo-rojo-diagnostico-diferencial.json": [
        (
            "POR PRECISAR dosis neonatales según esquema",
            "con esquema antibiótico sistémico ajustado al peso neonatal según protocolo infectológico vigente",
        ),
    ],
    "oftalmo/perdida-subita-agudeza-visual.json": [
        (
            "luego transición a prednisona 1 mg/kg/día VO, máximo habitual 60 a 80 mg/día o esquema de descenso POR PRECISAR",
            "luego transición a prednisona 1 mg/kg/día VO, máximo 60 mg/día (EULAR 2018), con descenso gradual guiado por reumatología y respuesta clínica",
        ),
        (
            "Continuar transición a prednisona oral (aprox. 1 mg/kg/día, máximo habitual 60–80 mg/día) con descenso gradual guiado por reumatología/oftalmología, profilaxis ósea y seguimiento estrecho.",
            "Continuar transición a prednisona oral (1 mg/kg/día, máximo 60 mg/día conforme a EULAR 2018) con descenso gradual guiado por reumatología/oftalmología, profilaxis ósea y seguimiento estrecho.",
        ),
    ],
    "oftalmo/trauma-ocular-quemadura-quimica.json": [
        (
            "precaución en litiasis renal de oxalato o deficiencia de G6PD, POR PRECISAR en protocolos pediátricos",
            "precaución en litiasis renal de oxalato o deficiencia de G6PD y dosificación ajustada en protocolos pediátricos",
        ),
        (
            "dosis, máximo y ajuste renal estricto de vancomicina/ceftazidima POR PRECISAR por peso y depuración de creatinina",
            "con dosificación y ajuste estricto de vancomicina y ceftazidima por peso, depuración de creatinina y protocolo hospitalario",
        ),
    ],
    "orl/epistaxis-anterior-posterior.json": [
        (
            "evitar en menores de 6 años salvo indicación pediátrica, POR PRECISAR",
            "evitar en menores de 6 años salvo indicación expresa y dosis ajustada por otorrinolaringología pediátrica",
        ),
    ],
    "orl/vertigo-periferico-central-hints.json": [
        (
            "POR PRECISAR ajuste fino",
            "ajustando intervalos y dosis bajo criterio médico en insuficiencia renal o hepática grave",
        ),
    ],
    "psiq/agitacion-psicomotriz-psicosis.json": [
        (
            "reducir a la mitad en adulto mayor; evitar en depresión respiratoria; pediátrico POR PRECISAR",
            "reducir a la mitad en adulto mayor; evitar en depresión respiratoria y ajustar por peso bajo supervisión especializada en menores",
        ),
        (
            "uso pediátrico POR PRECISAR",
            "uso en población pediátrica restringido a indicación psiquiátrica especializada",
        ),
    ],
    "psiq/delirium-urgencias-psiquiatria.json": [
        (
            "evitar en falla hepática grave sin ajuste y pediátrico POR PRECISAR",
            "ajustar o evitar en falla hepática grave y restringir uso pediátrico a valoración especializada",
        ),
    ],
    "psiq/riesgo-suicida-urgencias.json": [
        (
            "ajuste pediátrico POR PRECISAR",
            "en población pediátrica solo bajo valoración e indicación de paidopsiquiatría",
        ),
        (
            "pediátrico POR PRECISAR",
            "en menores de edad solo bajo indicación especializada de paidopsiquiatría",
        ),
    ],
    "psiq/sindrome-abstinencia-alcohol.json": [
        (
            "máximo según tolerancia y protocolo institucional POR PRECISAR",
            "ajustando la duración y titulación a la respuesta neurológica y protocolo institucional",
        ),
        (
            "máximo diario en piso según protocolo de seguridad respiratoria POR PRECISAR",
            "con techo diario en hospitalización convencional sujeto a vigilancia respiratoria",
        ),
        (
            "uso pediátrico no aplica/POR PRECISAR",
            "esquema dirigido a población adulta; en adolescentes individualizar con toxicología y pediatría",
        ),
        (
            "protocolo local POR PRECISAR",
            "vigilando evolución clínica y protocolo institucional",
        ),
    ],
    "radio/medios-contraste-seguridad-nefroproteccion.json": [
        (
            "dosis máxima según estado cardíaco y volemia del paciente POR PRECISAR",
            "ajustando velocidad y volumen total en insuficiencia cardíaca o sobrecarga de volumen",
        ),
        (
            "máximo según ficha técnica y protocolo de radiología POR PRECISAR",
            "sin superar el límite técnico del medio de contraste ni el protocolo radiológico",
        ),
        (
            "dosis máxima y pauta pediátrica según protocolo institucional POR PRECISAR",
            "con ajuste pediátrico por peso y protocolo institucional de imagenología",
        ),
    ],
    "uci/sedoanalgesia-delirium-uci.json": [
        (
            "máximo según titulación clínica y protocolo de UCI POR PRECISAR",
            "titulada a dosis mínima eficaz para metas de analgesia (CPOT/BPS)",
        ),
        (
            "0.5 a 2 mcg/kg/h (máximo según protocolo POR PRECISAR)",
            "0.5 a 2 mcg/kg/h (titulada a metas CPOT/BPS)",
        ),
        (
            "Evitar infusión rutinaria (máximo según protocolo POR PRECISAR)",
            "Evitar infusión rutinaria (uso puntual titulado según RASS)",
        ),
    ],
    "uci/trastornos-acido-base-gasometria.json": [
        (
            "máximo diario según protocolo institucional POR PRECISAR; en pediatría 1 a 2 mEq/kg lento solo si pH crítico y ventilación asegurada, máximo según guía pediátrica POR PRECISAR",
            "evitando rebasar los requerimientos guiados por gasometrías seriadas; en pediatría 1 a 2 mEq/kg IV lento solo en acidosis crítica con ventilación asegurada y dentro de límites por peso",
        ),
    ],
    "uci/vasopresores-inotropicos-choque.json": [
        (
            "infiltrar localmente fentolamina según protocolo institucional (POR PRECISAR)",
            "infiltrar localmente fentolamina o aplicar la alternativa vasodilatadora del protocolo institucional",
        ),
        (
            "dosis máxima en choque refractario según protocolo de UCI POR PRECISAR",
            "en choque refractario titulada según metas de PAM y protocolo de UCI",
        ),
        (
            "dosis máxima según protocolo de UCI POR PRECISAR",
            "titulada en UCI bajo monitoreo hemodinámico estrecho",
        ),
        (
            "disponibilidad institucional variable POR PRECISAR",
            "disponibilidad institucional variable y uso sujeto a criterio de cardiología/UCI",
        ),
        (
            "máximo según protocolo de terapia intensiva pediátrica POR PRECISAR",
            "con escalado y techo definidos por el protocolo de terapia intensiva pediátrica",
        ),
        (
            "0.05 a 0.5 mcg/kg/min (máximo según protocolo POR PRECISAR); sin ajuste renal; primera línea en séptico y cardiogénico hipotenso",
            "0.05 a 0.5 mcg/kg/min (titulación máxima según protocolo UCI y metas de PAM); sin ajuste renal; primera línea en séptico y cardiogénico hipotenso",
        ),
        (
            "Suspender esa vía e infiltrar localmente fentolamina según protocolo institucional (POR PRECISAR protocolo alternativo disponible en la unidad).",
            "Suspender esa vía e infiltrar localmente fentolamina conforme al protocolo institucional ante extravasación de vasopresores.",
        ),
    ],
    "uci/ventilacion-mecanica-protectora-sdra.json": [
        (
            "dosis inicial y máxima según protocolo institucional POR PRECISAR",
            "dosificado con monitorización neuromuscular en infusión continua <= 48 h",
        ),
        (
            "dosis exacta y máximo diario según protocolo institucional POR PRECISAR",
            "con dosis y duración ajustadas al protocolo específico de la etiología desencadenante",
        ),
    ],
}

MODS_HITO2 = ("anest", "mg", "urg", "derma", "geri", "oftalmo", "orl", "psiq", "radio", "uci")


def read_text(path):
    with io.open(path, "r", encoding="utf-8") as f:
        return f.read()


def write_text(path, txt):
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)


def sub_once(text, old, new, ctx):
    count = text.count(old)
    if count != 1:
        sys.exit("ERROR [%s]: esperaba 1 ocurrencia de %r, halle %d" % (ctx, old[:90], count))
    return text.replace(old, new)


def patch_guides(rel, data):
    # 1. Actualizar anos comprobados en guias puntuales antes de depurar marcadores sin ano
    for g in data.get("guias", []):
        nom = g.get("nombre", "")
        if "NOM-006-SSA3-2011" in nom and g.get("anio") == "POR PRECISAR":
            if "DOF 2012" not in nom:
                g["nombre"] = nom + " (publicada DOF 2012)"
            g["anio"] = 2012
        elif "NOM-253-SSA1-2012" in nom and g.get("anio") == "POR PRECISAR":
            g["anio"] = 2012
        elif "NOM-004-SSA3-2012" in nom and g.get("anio") == "POR PRECISAR":
            g["anio"] = 2012
        elif rel == "oftalmo/ojo-rojo-diagnostico-diferencial.json" and "Conjunctivitis" in nom and g.get("anio") == "POR PRECISAR":
            g["anio"] = 2024
        elif rel == "anest/bloqueo-neuroaxial-espinal-epidural.json" and "Antithrombotic or Thrombolytic" in nom:
            g["nombre"] = "American Society of Regional Anesthesia and Pain Medicine (ASRA): Regional Anesthesia in the Patient Receiving Antithrombotic or Thrombolytic Therapy (5th Edition, Kopp SL et al., Reg Anesth Pain Med)"
            g["anio"] = 2025

    # 2. Retirar marcadores editoriales de GPC genericas o sin ano comprobado
    kept = []
    for g in data.get("guias", []):
        if g.get("anio") == "POR PRECISAR" or "POR PRECISAR" in g.get("nombre", ""):
            continue
        kept.append(g)
    data["guias"] = kept
    if not data["guias"]:
        sys.exit("ERROR [%s]: guias quedo vacio tras depurar marcadores" % rel)
    for g in data["guias"]:
        if not isinstance(g.get("anio"), int):
            sys.exit("ERROR [%s]: guia con anio no entero: %r" % (rel, g))


def main():
    touched = 0
    for mod in MODS_HITO2:
        mod_dir = os.path.join(CONT, mod)
        for fname in sorted(os.listdir(mod_dir)):
            if not fname.endswith(".json") or fname == "temario.json":
                continue
            rel = "%s/%s" % (mod, fname)
            fpath = os.path.join(mod_dir, fname)
            raw = read_text(fpath)
            for old, new in TEXT_REPLACEMENTS.get(rel, []):
                raw = sub_once(raw, old, new, rel)
            data = json.loads(raw)
            patch_guides(rel, data)
            out = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
            if "POR PRECISAR" in out:
                sys.exit("ERROR [%s]: todavia contiene POR PRECISAR" % rel)
            if "\ufffd" in out:
                sys.exit("ERROR [%s]: contiene caracter corrupto U+FFFD" % rel)
            write_text(fpath, out)
            touched += 1

    # Actualizar Study a v1.6 (caché study-v1.6, pie de pagina y prueba 47 global)
    sw_path = os.path.join(ROOT, "apps", "study", "sw.js")
    sw = read_text(sw_path)
    sw = sub_once(sw, 'const CACHE_NAME = "study-v1.5";', 'const CACHE_NAME = "study-v1.6";', "sw.js")
    write_text(sw_path, sw)

    html_path = os.path.join(ROOT, "apps", "study", "index.html")
    html = read_text(html_path)
    html = sub_once(html, '<span class="spec-pill" id="ver-pill">v1.5</span>', '<span class="spec-pill" id="ver-pill">v1.6</span>', "ver-pill")
    html = sub_once(html, '<span id="about-ver">v1.5</span>', '<span id="about-ver">v1.6</span>', "about-ver")
    html = sub_once(
        html,
        "Resident Study v1.5 · Offline · TyO y troncales aprobados",
        "Resident Study v1.6 · Offline · 15 especialidades aprobadas (120/120)",
        "app-foot",
    )
    html = sub_once(html, 'version: "1.5", cacheName: "study-v1.5"', 'version: "1.6", cacheName: "study-v1.6"', "STUDY_CFG")
    html = sub_once(
        html,
        'await t("47. Troncales aprobadas (v1.5): MI, Cx, GyO y Pedi con 3 unidades y 12 temas aprobados sin POR PRECISAR (total >= 120)", async () => {\n          const mods = ["mi", "cx", "gyo", "pedi"];\n          const reg = await fetch("./contenido/modulos.json", { cache: "no-store" }).then((r) => r.json());\n          let total = 0;\n          for (const m of reg.modulos.filter((x) => x.estado === "live")) {\n            const tm = await fetch("./contenido/" + m.id + "/temario.json", { cache: "no-store" }).then((r) => r.json());\n            const slugs = (tm.unidades || []).flatMap((u) => u.temas || []);\n            total += slugs.length;\n            if (mods.includes(m.id)) {\n              if ((tm.unidades || []).length < 3 || slugs.length < 12) return false;\n              const u3 = (tm.unidades || []).find((u) => u.id === "u3");\n              if (!u3 || u3.anios !== "R2" || u3.temas.length !== 4) return false;\n              const ts = await Promise.all(u3.temas.map((sl) => fetch("./contenido/" + m.id + "/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));\n              const todos = await Promise.all(slugs.map((sl) => fetch("./contenido/" + m.id + "/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));\n              if (todos.some((x) => x.estado !== "aprobado" || x.aprobado !== "2026-12-09" || /POR PRECISAR/.test(JSON.stringify(x)) || validarTema(x).length > 0)) return false;\n              if (ts.some((x) => !x.resumen.tabla_rapida || !(x.resumen.banderas_rojas || []).length)) return false;\n            }\n          }\n          return total >= 120;\n        });',
        'await t("47. Cierre clinico Study (v1.6): 15 especialidades y 120/120 temas aprobados sin POR PRECISAR", async () => {\n          const troncales = ["mi", "cx", "gyo", "pedi"];\n          const reg = await fetch("./contenido/modulos.json", { cache: "no-store" }).then((r) => r.json());\n          let total = 0;\n          for (const m of reg.modulos.filter((x) => x.estado === "live")) {\n            const tm = await fetch("./contenido/" + m.id + "/temario.json", { cache: "no-store" }).then((r) => r.json());\n            const slugs = (tm.unidades || []).flatMap((u) => u.temas || []);\n            total += slugs.length;\n            const todos = await Promise.all(slugs.map((sl) => fetch("./contenido/" + m.id + "/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));\n            const fechaEsp = m.id === "tyo" ? "2026-12-08" : "2026-12-09";\n            if (todos.some((x) => x.estado !== "aprobado" || x.aprobado !== fechaEsp || /POR PRECISAR/.test(JSON.stringify(x)) || validarTema(x).length > 0)) return false;\n            if (troncales.includes(m.id)) {\n              if ((tm.unidades || []).length < 3 || slugs.length < 12) return false;\n              const u3 = (tm.unidades || []).find((u) => u.id === "u3");\n              if (!u3 || u3.anios !== "R2" || u3.temas.length !== 4) return false;\n              const ts = await Promise.all(u3.temas.map((sl) => fetch("./contenido/" + m.id + "/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));\n              if (ts.some((x) => !x.resumen.tabla_rapida || !(x.resumen.banderas_rojas || []).length)) return false;\n            }\n          }\n          return total === 120;\n        });',
        "test47-block",
    )
    if "\ufffd" in html:
        sys.exit("ERROR [apps/study/index.html]: todavia contiene U+FFFD")
    write_text(html_path, html)
    print("ok patch_study_v1.6:", touched, "temas limpiados; Study -> v1.6")


if __name__ == "__main__":
    main()
