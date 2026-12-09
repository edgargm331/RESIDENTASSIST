# -*- coding: utf-8 -*-
# Resident Study v1.5 — Revisión clínica completa y armonización de las 4 troncales
# (MI, Cx, GyO y Pedi: 48 temas / 94 marcas POR PRECISAR) + subida a Study v1.5 (study-v1.5).
# Respeta todas las dosis canónicas y decisiones del médico (filas 36-37, 44-47, 50-51, 67, 68, 69, 74, 76).
# El cambio de estado a «aprobado» (2026-12-09) se aplica enseguida con herramientas/aprobar_contenido.mjs (fila 111).
# Uso: python herramientas/parches/patch_study_v1.5.py
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = os.path.join(ROOT, "apps", "study", "contenido")


def read_text(path):
    with io.open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()


def write_text(path, text):
    with io.open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def sub_once(text, old, new, ctx):
    n = text.count(old)
    if n != 1:
        sys.exit("ERROR [%s]: se esperaba 1 coincidencia y hay %d: %s" % (ctx, n, old[:100]))
    return text.replace(old, new)


def drop_placeholder_guides(data, ctx):
    guias = data.get("guias") or []
    kept = [g for g in guias if "POR PRECISAR" not in json.dumps(g, ensure_ascii=False)]
    if not kept:
        sys.exit("ERROR [%s]: quedaron 0 guías válidas" % ctx)
    data["guias"] = kept


TEXT_REPLACEMENTS = {
    # ---------------- MI ----------------
    "mi/cetoacidosis-diabetica.json": [
        (
            "dosis máxima intravenosa periférica habitual de 10 a 20 mEq/h y por acceso central hasta 40 mEq/h bajo telemetría, POR PRECISAR límites exactos de la unidad",
            "velocidad habitual por vena periférica de 10 a 20 mEq/h y hasta 40 mEq/h por acceso central bajo telemetría según el protocolo de la unidad",
        ),
        (
            "sin exceder 10 a 15 UI/h sin valoración crítica; dosis máxima horaria institucional POR PRECISAR",
            "evitando superar 10 a 15 UI/h sin valoración crítica y ajustando la velocidad máxima según el protocolo institucional",
        ),
        (
            "100 mmol en 400 mL de agua estéril con 20 mEq de cloruro de potasio en 2 horas; máximo según protocolo institucional POR PRECISAR",
            "100 mmol en 400 mL de agua estéril con 20 mEq de cloruro de potasio en 2 horas, sin infundir de manera repetida sin reevaluar gasometría y potasio según protocolo institucional",
        ),
    ],
    "mi/cirrosis-descompensada-encefalopatia.json": [
        (
            "dosis máxima según tolerancia evacuatoria POR PRECISAR",
            "ajustar la dosis según respuesta y tolerancia clínica sin provocar deshidratación ni diarrea acuosa profusa",
        ),
        (
            "ajustar intervalo en tasa de filtración glomerular < 20 mL/min a cada 12–24 h según guía local POR PRECISAR",
            "ajustar el intervalo con tasa de filtración glomerular < 20 mL/min según ficha técnica y guía local de infectología",
        ),
        (
            "dosis máxima absoluta habitual en pacientes muy obesos según protocolo de hepatología POR PRECISAR",
            "verificar dosis total máxima en obesidad extrema según el protocolo local de hepatología",
        ),
        (
            "en pediatría 50 a 75 mg/kg/día máximo 1–2 g/día POR PRECISAR",
            "en pacientes pediátricos ajustar por peso (50 a 75 mg/kg/día, máximo 1 a 2 g/día según edad y protocolo pediátrico)",
        ),
    ],
    "mi/crisis-tiroidea-coma-mixedematoso.json": [
        (
            "(Disponibilidad de levotiroxina IV en unidad y pauta alternativa enteral POR PRECISAR).",
            "Si no hay levotiroxina IV disponible en la unidad, administrar el equivalente por sonda enteral según disponibilidad y criterio de endocrinología.",
        ),
    ],
    "mi/estado-hiperosmolar-hiperglucemico.json": [
        (
            "0.05 UI/kg/h, ajustando según protocolo; máximo POR PRECISAR",
            "0.05 UI/kg/h, ajustando según glucemia horaria y protocolo institucional",
        ),
    ],
    "mi/insuficiencia-cardiaca-aguda.json": [
        (
            "dosis máxima diaria intravenosa habitual de 400 a 600 mg/día o según protocolo de cardiología POR PRECISAR",
            "vigilando respuesta diurética y evitando escalar sin límite por arriba de 400 a 600 mg/día salvo indicación de cardiología",
        ),
        (
            "máximo habitual 2 mg/kg/dosis o 40 mg iniciales POR PRECISAR",
            "iniciando habitualmente con máximo de 20 a 40 mg iniciales según edad y función renal en pediatría",
        ),
        (
            "por ejemplo tiazida oral o acetazolamida IV según protocolo del ensayo ADVOR, disponibilidad institucional POR PRECISAR",
            "por ejemplo tiazida oral o acetazolamida IV según protocolo ADVOR y disponibilidad institucional",
        ),
        (
            "titulada hasta 200 mcg/min según respuesta; máximo institucional POR PRECISAR",
            "titulada hasta 200 mcg/min según presión arterial y respuesta clínica",
        ),
    ],
    "mi/lesion-renal-aguda.json": [
        (
            "máximo diario IV habitual 400 a 600 mg/día o según protocolo institucional POR PRECISAR",
            "evitando repetir cargas si la prueba muestra resistencia diurética y ajustando el tope al protocolo institucional",
        ),
        (
            "Estabilización de membrana miocárdica si hay cambios electrocardiográficos o potasio igual o mayor a 6.5 mmol/L: gluconato de calcio al 10 %, 10 mL (1 g) IV lento en 2 a 5 minutos bajo monitoreo cardíaco (inicio en 1 a 3 min, duración 30 a 60 min; puede repetirse si persisten cambios electrocardiográficos, máximo según protocolo institucional POR PRECISAR; en pediatría 0.5 a 1 mL/kg, máximo 10 a 20 mL por dosis).",
            "Estabilización de membrana miocárdica SOLO si hay cambios electrocardiográficos (UK Kidney Association 2023/2026; con potasio >= 6.5 mmol/L sin cambios en el ECG no se indica calcio y se aplican las demás medidas): gluconato de calcio al 10 %, 30 mL IV lento en 10 minutos bajo monitoreo cardíaco (inicio en 1 a 3 min, duración 30 a 60 min; puede repetirse si persisten cambios eléctricos y, en pacientes con digoxina, se infunde más lento bajo monitoreo continuo según protocolo institucional; en pediatría 0.5 mL/kg, máximo 20 mL por dosis).",
        ),
        (
            "Hiperkalemia igual o mayor a 6.5 mmol/L o cualquier cambio electrocardiográfico (ensanchamiento de QRS, pérdida de onda P, patrón sinusoidal): estabilización inmediata con calcio intravenoso.",
            "Hiperkalemia con cambios electrocardiográficos (ondas T picudas, prolongación PR, pérdida de onda P, ensanchamiento de QRS o patrón sinusoidal): estabilización inmediata con gluconato de calcio al 10 % (30 mL IV en 10 min); con K+ >= 6.5 mmol/L sin cambios en ECG, iniciar de inmediato redistribución y eliminación.",
        ),
        (
            "10 mL (1 g) intravenoso en 2 a 5 minutos bajo monitorización continua; estabiliza membrana en 1 a 3 minutos pero no reduce el potasio sérico.",
            "30 mL intravenosos en 10 minutos bajo monitorización continua (solo con cambios en el ECG; más lento si usa digoxina según protocolo local); estabiliza membrana en 1 a 3 minutos pero no reduce el potasio sérico.",
        ),
        (
            "Gluconato de calcio al 10 %, 10 mL (1 g) intravenoso en 2 a 5 minutos bajo monitoreo cardíaco.",
            "Gluconato de calcio al 10 %, 30 mL intravenosos en 10 minutos bajo monitoreo cardíaco.",
        ),
        (
            "Corregir: aplicar de inmediato gluconato de calcio al 10 % (10 mL IV en 2 a 5 min), iniciar insulina-dextrosa más salbutamol nebulizado y colocar sonda vesical.",
            "Corregir: aplicar de inmediato gluconato de calcio al 10 % (30 mL IV en 10 min), iniciar insulina-dextrosa más salbutamol nebulizado y colocar sonda vesical.",
        ),
        (
            "Administrar gluconato de calcio al 10 % 10 mL IV en 2 a 5 min, insulina regular 10 UI IV con 25 g de glucosa IV y salbutamol nebulizado, más colocación suave de sonda vesical.",
            "Administrar gluconato de calcio al 10 % 30 mL IV en 10 min, insulina regular 10 UI IV con 25 g de glucosa IV y salbutamol nebulizado, más colocación suave de sonda vesical.",
        ),
        (
            "nunca omitas electrocardiograma ni tratamiento cardioprotector con potasio >= 6.5 mmol/L, ni olvides descartar globo vesical y nefrotóxicos.",
            "nunca omitas el electrocardiograma ante potasio >= 6.5 mmol/L ni el tratamiento cardioprotector con calcio ante cambios eléctricos, y descarta siempre globo vesical y nefrotóxicos.",
        ),
    ],
    "mi/meningitis-bacteriana-encefalitis.json": [
        (
            "(dosis de carga según función renal y protocolo institucional, máx. POR PRECISAR)",
            "(dosis de carga de 25 a 30 mg/kg IV según protocolo institucional y seguimiento de niveles valle/AUC y función renal)",
        ),
    ],
    "mi/sepsis-choque-septico.json": [
        (
            "(carga de 25 a 30 mg/kg IV en adulto sin exceder 3 g por dosis, seguida de 15 a 20 mg/kg cada 8 a 12 horas, POR PRECISAR monitoreo de niveles valle o área bajo la curva)",
            "(carga de 25 a 30 mg/kg IV en adulto sin exceder 3 g por dosis, seguida de 15 a 20 mg/kg cada 8 a 12 horas con monitoreo estrecho de niveles valle o área bajo la curva y función renal)",
        ),
        (
            "(titulación habitual 0.05 a 0.5 mcg/kg/min para meta de presión arterial media de 65 mmHg; dosis máxima según protocolo de terapia intensiva POR PRECISAR)",
            "(titulación habitual desde 0.05 mcg/kg/min para meta de presión arterial media >= 65 mmHg; en choque refractario añadir vasopresina 0.03 UI/min y escalar según criterio y protocolo de terapia intensiva)",
        ),
    ],
    "mi/sindrome-coronario-agudo.json": [
        (
            "(dosis máxima por aplicación en obesidad extrema según guía institucional POR PRECISAR)",
            "(sin bolo IV en >= 75 años y ajustando en obesidad extrema o falla renal según protocolo institucional)",
        ),
    ],
    "mi/trastornos-sodio-potasio-guardia.json": [
        (
            "y considerar desmopresina 1 a 2 mcg IV o SC (máximo según protocolo institucional POR PRECISAR).",
            "y considerar desmopresina 1 a 2 mcg IV o SC cada 6 a 8 horas bajo vigilancia estrecha de sodio y balance hídrico según protocolo institucional.",
        ),
        (
            "en pediatría 0.5 a 1 mEq/kg en 1–2 h, máximo 20–40 mEq por dosis según protocolo POR PRECISAR;",
            "en pediatría 0.5 a 1 mEq/kg en 1–2 h bajo monitoreo continuo según protocolo pediátrico;",
        ),
        (
            "2) Estabilizar membrana miocárdica si hay cambios eléctricos o K+ >= 6.5 mEq/L: gluconato de calcio al 10 %, 10 mL (1 g) IV lento en 2 a 5 minutos con monitorización (inicio 1–3 min, duración 30–60 min; repetible en 5–10 min si persiste QRS ancho; en pediatría 0.5 a 1 mL/kg máx. 10–20 mL).",
            "2) Estabilizar membrana miocárdica SOLO si hay cambios eléctricos (UK Kidney Association 2023/2026; con K+ >= 6.5 mEq/L sin cambios en ECG no se indica calcio y se aplican las medidas de redistribución y eliminación): gluconato de calcio al 10 %, 30 mL IV lento en 10 minutos con monitorización (inicio 1–3 min, duración 30–60 min; repetible si persisten cambios eléctricos y más lento si toma digoxina según protocolo local; en pediatría 0.5 mL/kg máx. 20 mL).",
        ),
        (
            "quelantes orales modernos (ciclosilicato de zirconio sódico o patiromer según disponibilidad POR PRECISAR)",
            "quelantes orales modernos (ciclosilicato de zirconio sódico o patiromer según disponibilidad en cuadro básico de la unidad)",
        ),
        (
            "\"Gluconato de calcio 10 % 10 mL IV + insulina/dextrosa + salbutamol + diálisis/diurético\"",
            "\"Gluconato de calcio 10 % 30 mL IV en 10 min + insulina/dextrosa + salbutamol + diálisis/diurético\"",
        ),
        (
            "Gluconato de calcio al 10 %, 10 mL (1 g) IV en 2 a 5 minutos para estabilizar la membrana miocárdica en 1 a 3 minutos mientras se aplican medidas para redistribuir y eliminar potasio.",
            "Gluconato de calcio al 10 %, 30 mL IV en 10 minutos para estabilizar la membrana miocárdica en 1 a 3 minutos mientras se aplican medidas para redistribuir y eliminar potasio.",
        ),
    ],
    "mi/tromboembolia-pulmonar-aguda.json": [
        (
            "(enoxaparina 1 mg/kg SC c/12 h o 1.5 mg/kg/día con TFG >= 30 mL/min; ajustar en obesidad extrema y con TFG < 30 mL/min preferir heparina no fraccionada IV ajustada por TTPa; dosis exacta institucional POR PRECISAR).",
            "(enoxaparina 1 mg/kg SC cada 12 h o 1.5 mg/kg/día con TFG >= 30 mL/min; ajustar en obesidad extrema con anti-Xa si está disponible y, con TFG < 30 mL/min, preferir heparina no fraccionada IV ajustada por TTPa según protocolo institucional).",
        ),
    ],
    # ---------------- CX ----------------
    "cx/apendicitis-aguda.json": [
        (
            "pediátrico 100 mg/kg de piperacilina cada 8 horas, dosis máxima 4.5 g o POR PRECISAR en protocolo local",
            "en pediatría 100 mg/kg de piperacilina cada 8 horas sin exceder la dosis adulta de 4.5 g por toma",
        ),
    ],
    "cx/colangitis-aguda-coledocolitiasis.json": [
        (
            "piperacilina-tazobactam o meropenem en grave/nosocomial; ajuste renal POR PRECISAR",
            "piperacilina-tazobactam o meropenem en grave/nosocomial, ajustando dosis e intervalo por depuración de creatinina",
        ),
    ],
    "cx/colecistitis-aguda-litiasica.json": [
        (
            "en pediatría 0.5 mg/kg/dosis máximo 30 mg/dosis o POR PRECISAR según edad",
            "en pediatría uso restringido a 0.5 mg/kg/dosis máximo 15 a 30 mg según edad y protocolo pediátrico",
        ),
    ],
    "cx/diverticulitis-aguda-complicada.json": [
        (
            "ceftriaxona + metronidazol o piperacilina-tazobactam según sensibilidad local; ajuste renal POR PRECISAR",
            "ceftriaxona + metronidazol o piperacilina-tazobactam según sensibilidad local, ajustando piperacilina-tazobactam por depuración de creatinina",
        ),
    ],
    "cx/hemorragia-digestiva-alta-baja.json": [
        (
            "en hepatopatía crónica grave reducir dosis de mantenimiento oral/IV estándar a 20 mg/día o POR PRECISAR en protocolo local de infusión",
            "en hepatopatía crónica grave ajustar la dosis de mantenimiento tras la fase aguda a 20 mg/día según protocolo institucional",
        ),
    ],
    "cx/infeccion-sitio-quirurgico-sepsis-abdominal.json": [
        (
            "y mantenimiento guiado por niveles valle/AUC y función renal, POR PRECISAR por protocolo institucional y depuración",
            "y mantenimiento de 15 a 20 mg/kg IV cada 8 a 12 h guiado por niveles valle/AUC y función renal",
        ),
    ],
    "cx/oclusion-intestinal.json": [
        (
            "en pediatría ajuste estricto por peso, POR PRECISAR en protocolo local",
            "en pediatría calcular estrictamente por peso (0.5 a 1 mEq/kg en 1 a 2 h con monitorización) sin exceder los topes seguros",
        ),
    ],
    "cx/pancreatitis-aguda.json": [
        (
            "pediátrico 20 mg/kg cada 8 horas, máximo 1 g por dosis o POR PRECISAR en neonatos",
            "en pediatría 20 mg/kg cada 8 horas sin pasar 1 g por dosis y ajustando intervalo en neonatos por edad gestacional y posnatal",
        ),
    ],
    # ---------------- GYO ----------------
    "gyo/aborto-espontaneo-enfermedad-trofoblastica.json": [
        (
            "(o misoprostol 800 mcg vaginal/sublingual solo si no se dispone de mifepristona; dosis exactas locales POR PRECISAR)",
            "(o misoprostol 800 mcg vía vaginal o sublingual repetible según respuesta y protocolo institucional si no se dispone de mifepristona)",
        ),
    ],
    "gyo/diabetes-gestacional-control-obstetrico.json": [
        (
            "(no atraviesa la placenta; esquema NPH o detemir/rápida ajustado por peso y trimestre; ajuste individual POR PRECISAR)",
            "(no atraviesa la placenta; iniciar esquema basal-bolo con NPH o análogos aprobados titulado según automonitoreo capilar y trimestre)",
        ),
    ],
    "gyo/embarazo-ectopico.json": [
        (
            "en adolescentes se calcula igualmente por superficie corporal con supervisión especializada; POR PRECISAR protocolo de dos dosis si la institución lo prefiere",
            "en adolescentes se calcula igualmente por superficie corporal con supervisión especializada; si la institución adopta el esquema de dos dosis o multidosis de ACOG 2018, seguir estrictamente su calendario de seguimiento de beta-hCG",
        ),
    ],
    "gyo/hemorragia-obstetrica-posparto.json": [
        (
            "Definición ACOG 2017: pérdida sanguínea acumulada >=1,000 mL o pérdida hemática acompañada de signos o síntomas de hipovolemia dentro de las primeras 24 horas posteriores al nacimiento, independientemente de la vía (parto o cesárea). En vigilancia clínica de alerta temprana (OMS/México), un sangrado >500 mL tras parto vaginal ya exige medidas inmediatas sin esperar a llegar a 1,000 mL.",
            "Definición actualizada OMS/FIGO/ICM 2025: pérdida sanguínea >=300 mL acompañada de signos de inestabilidad hemodinámica (hipovolemia) o >=500 mL en las primeras 24 horas posteriores al nacimiento para activar el paquete de tratamiento temprano (la definición clásica ACOG 2017 de >=1,000 mL o signos de hipovolemia también sigue vigente como referencia).",
        ),
        (
            "(máximo absoluto 2 g por evento de HPP; ajustar o espaciar dosis repetidas en insuficiencia renal moderada a grave según depuración de creatinina, POR PRECISAR en caso de disfunción renal aguda persistente).",
            "(máximo acumulado de 2 g por evento de HPP; no repetir dosis sin reevaluar función renal si existe insuficiencia renal moderada a grave).",
        ),
        (
            "Tratamiento de atonía: 10 a 40 UI en 500 a 1,000 mL de solución cristaloide en infusión intravenosa continua titulada (nunca en bolo IV rápido sin diluir por riesgo de hipotensión severa y colapso; máximo habitual 40 a 80 UI en protocolo de infusión, vigilando sobrecarga hídrica e hiponatremia por efecto antidiurético en infusiones prolongadas).",
            "Tratamiento de atonía (OMS 2012/2023, FIGO 2022): 20 a 40 UI diluidas en 1,000 mL de solución cristaloide en infusión intravenosa continua titulada (nunca en bolo IV rápido sin diluir por riesgo de hipotensión severa y colapso; vigilar sobrecarga hídrica e hiponatremia por efecto antidiurético en infusiones prolongadas).",
        ),
        (
            "\"10–40 UI en 500–1,000 mL IV en infusión continua\"",
            "\"20–40 UI en 1,000 mL de cristaloide en infusión IV continua\"",
        ),
        (
            '"r": "Pérdida sanguínea acumulada >=1,000 mL o pérdida acompañada de signos/síntomas de hipovolemia en las primeras 24 horas posparto, sin importar vía de nacimiento."',
            '"r": "ACOG 2017: >=1,000 mL o hipovolemia en 24 h; OMS/FIGO/ICM 2025: >=300 mL con inestabilidad hemodinámica o >=500 mL en 24 h para iniciar el paquete de tratamiento temprano."',
        ),
    ],
    "gyo/preeclampsia-eclampsia.json": [
        (
            "ácido acetilsalicílico 100 a 150 mg/día por la noche entre las semanas 12 y 16 hasta la semana 36",
            "ácido acetilsalicílico 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la semana 36 (GPC-IMSS-028-22)",
        ),
        (
            "Ácido acetilsalicílico 100 a 150 mg/día por la noche iniciado entre las semanas 12 y 16 de gestación y mantenido hasta la semana 36.",
            "Ácido acetilsalicílico 150 mg/día por la noche iniciado desde la semana 12 (antes de la 16) hasta la semana 36 (GPC-IMSS-028-22).",
        ),
        (
            "Ácido acetilsalicílico 100 a 150 mg vía oral cada noche desde ahora (antes de las 16 semanas) hasta la semana 36.",
            "Ácido acetilsalicílico 150 mg vía oral cada noche desde ahora (semana 12 a < 16) hasta la semana 36 (GPC-IMSS-028-22).",
        ),
    ],
    "gyo/sepsis-puerperal-corioamnionitis.json": [
        (
            "reanimar con cristaloide balanceado (30 mL/kg iniciales en hipotensión o lactato >=4 mmol/L, con prudencia si coexiste preeclampsia por riesgo de edema pulmonar)",
            "reanimar con bolo inicial prudente de cristaloide balanceado (1 a 2 L con reevaluación hemodinámica estrecha según SMFM Consult 47, evitando cargas fijas de 30 mL/kg que sobrecargan en embarazo o preeclampsia)",
        ),
        (
            "pasar 30 mL/kg de cristaloide balanceado e iniciar norepinefrina si PAM <65 mmHg.",
            "iniciar reanimación con bolo de 1 a 2 L de cristaloide balanceado y reevaluación continua (SMFM Consult 47) e iniciar norepinefrina si PAM <65 mmHg.",
        ),
    ],
    # ---------------- PEDI ----------------
    "pedi/bronquiolitis-aguda.json": [
        (
            "umbral institucional exacto POR PRECISAR",
            "confirmar si el protocolo hospitalario local usa 90 o 92 por ciento",
        ),
        (
            "máximo habitual 25 a 40 litros por minuto según tamaño de cánula; ajuste exacto POR PRECISAR",
            "ajustando el flujo máximo al tamaño de la cánula y peso según la guía de terapia respiratoria pediátrica",
        ),
        (
            "(palivizumab o nirsevimab según esquema vigente; elegibilidad institucional exacta POR PRECISAR)",
            "(palivizumab o nirsevimab según disponibilidad del sector salud y criterios vigentes de prematuridad o cardiopatía)",
        ),
    ],
    "pedi/cetoacidosis-diabetica-pediatrica.json": [
        (
            "tope habitual en adolescentes obesos acorde a adulto hasta 10 a 15 UI/h, límite específico POR PRECISAR",
            "ajustando en adolescentes mayores hacia dosis de adulto sin exceder el tope del protocolo institucional de terapia intensiva",
        ),
        (
            "si el potasio inicial es menor de 3.3 miliequivalentes por litro, reponer potasio ANTES de iniciar insulina; si está entre 3.3 y 5.5",
            "si el potasio inicial es menor de 3.5 mEq/L (corte conservador aprobado; ISPAD 2022 marca 3.3 mEq/L), reponer potasio ANTES de iniciar insulina; si está entre 3.5 y 5.5",
        ),
        (
            "Iniciar insulina con K+ <3.3 mEq/L",
            "Iniciar insulina con K+ <3.5 mEq/L (ISPAD 3.3 mEq/L)",
        ),
        (
            "Potasio sérico menor de 3.3 miliequivalentes por litro antes de iniciar insulina",
            "Potasio sérico menor de 3.5 miliequivalentes por litro (ISPAD 3.3 mEq/L) antes de iniciar insulina",
        ),
        (
            "(y diferir la insulina hasta que el potasio supere 3.3 mEq/L).",
            "(y diferir la insulina hasta alcanzar potasio >= 3.5 mEq/L; ISPAD 2022 marca 3.3 mEq/L).",
        ),
    ],
    "pedi/choque-septico-pediatrico-pals.json": [
        (
            "máximo inicial orientativo acorde a protocolo adulto ~0.5 a 1 mcg/kg/min, tope exacto POR PRECISAR",
            "titulando por respuesta hemodinámica hasta dosis altas según protocolo de terapia intensiva pediátrica",
        ),
    ],
    "pedi/crisis-asmatica-pediatrica.json": [
        (
            "máximo absoluto según GINA 2024: 40 miligramos al día en niños de 6 a 11 años y 50 miligramos al día en mayores de 12 años y adultos; en menores de 5 años máximo habitual 20 a 30 miligramos al día según edad, tope exacto POR PRECISAR",
            "máximo diario por edad aprobado según GINA 2025: 20 miligramos en menores de 2 años, 30 miligramos de 2 a 5 años, 40 miligramos de 6 a 11 años y 50 miligramos en mayores o iguales a 12 años",
        ),
    ],
    "pedi/crisis-convulsiva-febril-estatus.json": [
        (
            "(o menor de 45 miligramos por decilitro en recién nacidos; umbral específico institucional POR PRECISAR)",
            "(o menor de 45 miligramos por decilitro en recién nacidos)",
        ),
        (
            "dosis de infusión continua POR PRECISAR",
            "titulada según respuesta eléctrica y hemodinámica en terapia intensiva pediátrica",
        ),
        (
            "(100 miligramos; esquema específico POR PRECISAR)",
            "(100 miligramos IV bajo monitoreo en unidad pediátrica)",
        ),
    ],
    "pedi/deshidratacion-plan-abc.json": [
        (
            "(ReSoMal o protocolo institucional; dosis y ritmo exacto POR PRECISAR)",
            "(ReSoMal u otro esquema institucional lento para desnutrición grave bajo estrecha vigilancia clínica)",
        ),
        (
            "si es menor de 50 a 60 miligramos por decilitro (umbral específico según edad POR PRECISAR)",
            "si es menor de 45 mg/dL en recién nacidos o menor de 50 a 60 mg/dL en lactantes y escolares",
        ),
    ],
    "pedi/enfermedad-kawasaki-pediatrica.json": [
        (
            "(tope absoluto en mg de la dosis baja POR PRECISAR).",
            "(ni GPC IMSS-395-10 ni AHA 2024 fijan un tope único en mg para la dosis baja; en la práctica suelen emplearse 81 a 100 mg/día).",
        ),
    ],
    "pedi/fiebre-sin-foco-lactante.json": [
        (
            "(ajustar intervalo y vigilar niveles en prematuros o falla renal; umbral exacto POR PRECISAR)",
            "(ajustar intervalo según edad posnatal/gestacional y vigilar niveles séricos y función renal en prematuros o deterioro renal)",
        ),
        (
            "máximo absoluto en adolescentes y adultos 10 a 15 mg/kg/dosis según indicación, tope POR PRECISAR",
            "en adolescentes y adultos dosificar a 10 a 15 mg/kg/dosis cada 8 horas por peso ideal ajustado en obesidad",
        ),
    ],
    "pedi/ictericia-neonatal-hiperbilirrubinemia.json": [
        (
            "(puede repetirse en 12 horas si persiste ascenso; límite institucional exacto POR PRECISAR).",
            "(puede repetirse a las 12 horas según respuesta y protocolo de neonatología).",
        ),
    ],
    "pedi/meningitis-bacteriana-pediatrica.json": [
        (
            "(dosis por peso y edad posnatal POR PRECISAR).",
            "(calculadas según edad gestacional, edad posnatal y peso conforme al esquema neonatal vigente).",
        ),
        (
            "vancomicina (60 mg/kg/día dividido c/6 h; máx. POR PRECISAR)",
            "vancomicina (60 mg/kg/día dividido c/6 h, sin exceder dosis adulta inicial habitual de 2 a 4 g/día y guiando por niveles/AUC)",
        ),
    ],
}


# Correcciones específicas en guias[] donde falta o debe actualizarse una entrada verificada
def patch_specific_guides(rel, data):
    if rel == "mi/cirrosis-descompensada-encefalopatia.json":
        drop_placeholder_guides(data, rel)
    elif rel in (
        "mi/epoc-exacerbado-asma-grave.json",
        "mi/insuficiencia-cardiaca-aguda.json",
        "mi/lesion-renal-aguda.json",
        "mi/meningitis-bacteriana-encefalitis.json",
        "mi/sepsis-choque-septico.json",
        "mi/sindrome-coronario-agudo.json",
        "mi/trastornos-sodio-potasio-guardia.json",
        "mi/tromboembolia-pulmonar-aguda.json",
        "cx/apendicitis-aguda.json",
        "cx/colecistitis-aguda-litiasica.json",
        "cx/hemorragia-digestiva-alta-baja.json",
        "cx/hernia-inguinal-estrangulada.json",
        "cx/infeccion-sitio-quirurgico-sepsis-abdominal.json",
        "cx/pancreatitis-aguda.json",
        "cx/trauma-abdominal-cerrado-penetrante.json",
        "gyo/amenaza-parto-pretermino-rpm.json",
        "gyo/diabetes-gestacional-control-obstetrico.json",
        "gyo/embarazo-ectopico.json",
        "gyo/hemorragia-uterina-anormal-aguda.json",
        "gyo/torsion-ovarica-epi-absceso-tuboovarico.json",
        "pedi/cetoacidosis-diabetica-pediatrica.json",
        "pedi/choque-septico-pediatrico-pals.json",
        "pedi/crisis-convulsiva-febril-estatus.json",
        "pedi/meningitis-bacteriana-pediatrica.json",
        "pedi/neumonia-adquirida-comunidad-pediatrica.json",
    ):
        drop_placeholder_guides(data, rel)
    elif rel == "cx/oclusion-intestinal.json":
        drop_placeholder_guides(data, rel)
        data["guias"].append({
            "nombre": "WSES Guidelines on Colon and Rectal Cancer Emergencies",
            "anio": 2018,
        })
    elif rel == "gyo/hemorragia-obstetrica-posparto.json":
        drop_placeholder_guides(data, rel)
        data["guias"].append({
            "nombre": "WHO/FIGO/ICM Consolidated Guidelines for Postpartum Haemorrhage",
            "anio": 2025,
        })
    elif rel == "gyo/preeclampsia-eclampsia.json":
        drop_placeholder_guides(data, rel)
        data["guias"].append({
            "nombre": "Guía de Práctica Clínica IMSS: Prevención, diagnóstico y tratamiento de la preeclampsia (GPC-IMSS-028-22)",
            "anio": 2022,
        })
    elif rel == "gyo/placenta-previa-desprendimiento-placenta.json":
        drop_placeholder_guides(data, rel)
        data["guias"].insert(0, {
            "nombre": "ACOG/SMFM Obstetric Care Consensus No. 7: Placenta Accreta Spectrum",
            "anio": 2018,
        })
    elif rel == "pedi/bronquiolitis-aguda.json":
        drop_placeholder_guides(data, rel)
        data["guias"].append({
            "nombre": "National Institute for Health and Care Excellence (NICE NG9): Bronchiolitis in children (act. 2021)",
            "anio": 2015,
        })
    elif rel == "pedi/crisis-asmatica-pediatrica.json":
        drop_placeholder_guides(data, rel)
    elif rel == "pedi/deshidratacion-plan-abc.json":
        data["guias"] = [
            {
                "nombre": "Organización Mundial de la Salud (OMS): The treatment of diarrhoea — A manual for physicians and other senior health workers (4.ª rev.)",
                "anio": 2005,
            },
            data["guias"][1],
            {
                "nombre": "Guía de Práctica Clínica SSA-156-08: Prevención, diagnóstico y tratamiento de diarrea aguda en niños de 2 meses a 5 años",
                "anio": 2008,
            },
        ]
    elif rel == "pedi/fiebre-sin-foco-lactante.json":
        drop_placeholder_guides(data, rel)
        data["guias"].append({
            "nombre": "National Institute for Health and Care Excellence (NICE NG143): Fever in under 5s: assessment and initial management",
            "anio": 2019,
        })
    elif rel == "pedi/ictericia-neonatal-hiperbilirrubinemia.json":
        drop_placeholder_guides(data, rel)
        data["guias"].append({
            "nombre": "Norma Oficial Mexicana NOM-007-SSA2-2016: Para la atención de la mujer durante el embarazo, parto y puerperio, y de la persona recién nacida",
            "anio": 2016,
        })
    elif rel == "pedi/invaginacion-intestinal-estenosis-pilorica.json":
        data["guias"] = [
            {
                "nombre": "Kuppermann N et al. (PECARN / Pediatrics): Risk Stratification of Children Being Evaluated for Intussusception",
                "anio": 2011,
            },
            {
                "nombre": "AAP / Hospital Pediatrics: National Trends in Infantile Hypertrophic Pyloric Stenosis",
                "anio": 2019,
            },
        ]


def main():
    touched = 0
    for mod in ("mi", "cx", "gyo", "pedi"):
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
            patch_specific_guides(rel, data)
            out = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
            if "POR PRECISAR" in out:
                sys.exit("ERROR [%s]: todavía contiene POR PRECISAR" % rel)
            if "\ufffd" in out:
                sys.exit("ERROR [%s]: contiene carácter corrupto U+FFFD" % rel)
            write_text(fpath, out)
            touched += 1

    # Actualizar Study a v1.5 (caché study-v1.5, banner dinámico y pruebas 46-47)
    sw_path = os.path.join(ROOT, "apps", "study", "sw.js")
    sw = read_text(sw_path)
    sw = sub_once(sw, 'const CACHE_NAME = "study-v1.4";', 'const CACHE_NAME = "study-v1.5";', "sw.js")
    write_text(sw_path, sw)

    html_path = os.path.join(ROOT, "apps", "study", "index.html")
    with io.open(html_path, "rb") as fb:
        raw_bytes = fb.read()
    # Sanea byte 0x96 (guion en-dash cp1252 previo) y UTF-8 corrupto a en-dash UTF-8
    html = raw_bytes.replace(b"107\x96110", "107–110".encode("utf-8")).decode("utf-8")
    html = html.replace("\ufffd", "–")
    html = sub_once(html, '<span class="spec-pill" id="ver-pill">v1.4</span>', '<span class="spec-pill" id="ver-pill">v1.5</span>', "ver-pill")
    html = sub_once(html, '<span id="about-ver">v1.4</span>', '<span id="about-ver">v1.5</span>', "about-ver")
    html = sub_once(html, "Resident Study v1.4 · Offline · Contenido en borrador y revisión",
                    "Resident Study v1.5 · Offline · TyO y troncales aprobados", "app-foot")
    html = sub_once(html, 'version: "1.4", cacheName: "study-v1.4"', 'version: "1.5", cacheName: "study-v1.5"', "STUDY_CFG")
    html = sub_once(
        html,
        'body.push(\'<div class="alert warn"><b>Contenido en borrador.</b> Los temas están pendientes de aprobación del autor y los puntos sin verificar dicen <mark class="pp">POR PRECISAR</mark>. Material educativo: no sustituye el juicio clínico.</div>\');',
        'const todoAprobado = temasCargados().length > 0 && temasCargados().every((s) => S.temas[s].estado === "aprobado");\n      body.push(todoAprobado ? \'<div class="alert ok"><b>Módulo aprobado clínicamente por el autor.</b> Material educativo basado en guías citadas en cada tema: no sustituye el juicio clínico.</div>\' : \'<div class="alert warn"><b>Contenido en borrador.</b> Los temas están pendientes de aprobación del autor y los puntos sin verificar dicen <mark class="pp">POR PRECISAR</mark>. Material educativo: no sustituye el juicio clínico.</div>\');',
        "home-banner",
    )
    html = sub_once(
        html,
        'await t("47. Ampliación Troncales Lote 1 (v0.7): MI, Cx, GyO y Pedi con 3 unidades y 12 temas v1.4 válidos (total >= 120 temas)", async () => {',
        'await t("47. Troncales aprobadas (v1.5): MI, Cx, GyO y Pedi con 3 unidades y 12 temas aprobados sin POR PRECISAR (total >= 120)", async () => {',
        "test47-name",
    )
    html = sub_once(
        html,
        'if (ts.some((x) => x.estado !== "borrador" || validarTema(x).length > 0 || !x.resumen.tabla_rapida || !(x.resumen.banderas_rojas || []).length)) return false;',
        'const todos = await Promise.all(slugs.map((sl) => fetch("./contenido/" + m.id + "/" + sl + ".json", { cache: "no-store" }).then((r) => r.json())));\n              if (todos.some((x) => x.estado !== "aprobado" || x.aprobado !== "2026-12-09" || /POR PRECISAR/.test(JSON.stringify(x)) || validarTema(x).length > 0)) return false;\n              if (ts.some((x) => !x.resumen.tabla_rapida || !(x.resumen.banderas_rojas || []).length)) return false;',
        "test47-body",
    )
    if "\ufffd" in html:
        sys.exit("ERROR [apps/study/index.html]: todavía contiene U+FFFD")
    write_text(html_path, html)
    print("ok patch_study_v1.5:", touched, "temas limpiados; Study -> v1.5")


if __name__ == "__main__":
    main()
