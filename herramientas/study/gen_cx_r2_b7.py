"""Generador de Cirugía General R2 Bloque 7: Cuidados Críticos Quirúrgicos, Endoscopía e Investigación (Nivel R2).
Produce apps/study/galeria/cx-r2-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,870–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r2-b7-svg-uci-quirurgica",
        "Cuidados intensivos quirúrgicos básicos (R2)",
        "Choque séptico abdominal · Ventilación protectora · LRA KDIGO/AEIOU · ABCDEF",
        [
            ("Choque Séptico", "Reanimación dinámica y soporte vasopresor escalonado", "Paquete SSC 1 h, cristaloides balanceados guiados por PLR/VPP, norepinefrina 1.ª línea (PAM >=65 mmHg), vasopresina 2.ª línea e hidrocortisona en refractario."),
            ("Ventilación SDRA", "Estrategia protectora y destete estructurado", "VT 6 mL/kg de peso predicho, Pplat <30 cmH2O, presión de conducción <15 cmH2O, PEEP titulada y prueba de ventilación espontánea diaria."),
            ("Lesión Renal KDIGO", "Prevención de nefrotóxicos e indicaciones AEIOU", "Estadios KDIGO 1–3 por creatinina y diuresis; mantener PAM >=65 mmHg, suspender AINE/aminoglucósidos y TRR urgente ante acidosis, K+, sobrecarga o uremia."),
            ("Paquete ABCDEF", "Analgosedación ligera, delirium y profilaxis", "Analgesia primero, meta RASS 0 a -2 sin benzodiacepinas, tamizaje CAM-ICU, movilización temprana, tromboprofilaxis y protección gástrica selectiva."),
        ],
        nota="En el posoperatorio crítico, controlar el foco quirúrgico y titular volumen dinámicamente evita tanto la hipoperfusión orgánica como el edema pulmonar e intestinal.",
    )
    write_clinical_svg(
        "cx-r2-b7-svg-endoscopia-gi",
        "Endoscopía gastrointestinal para el cirujano",
        "Antitrombóticos ASGE/ESGE · Hemostasia dual · Colonoscopía · Perforación Stapfer",
        [
            ("Preparación y Riesgo", "Sedación segura y manejo de antitrombóticos", "Ayuno estándar o dosis dividida en colonoscopía; continuar aspirina en prevención secundaria y suspender P2Y12/DOAC según riesgo hemorrágico vs. trombótico."),
            ("Panendoscopía Alta", "Hemorragia variceal/no variceal y terapéutica", "Forrest Ia–IIa: terapia dual (adrenalina + clip/térmico). Várices: ligadura con bandas. Extracción de cuerpos extraños, dilatación, prótesis y PEG."),
            ("Colonoscopía", "Tamizaje, polipectomía, vólvulo y anastomosis", "Asa fría <=9 mm, descompresión urgente en vólvulo sigmoideo no estrangulado u Ogilvie refractario y evaluación directa de fugas o isquemia anastomótica."),
            ("Perforaciones", "Clasificación Stapfer I–IV y algoritmo de rescate", "Paciente estable sin peritonitis: cierre inmediato con clips TTS/OTSC o endo-esponja. Peritonitis difusa, inestabilidad o Stapfer I no sellable: cirugía urgente."),
        ],
        nota="El reconocimiento inmediato de una perforación endoscópica (<12–24 h) multiplica el éxito del cierre endoscópico y reduce drásticamente la mortalidad quirúrgica.",
    )
    write_clinical_svg(
        "cx-r2-b7-svg-infeccion-intraabdominal",
        "Infección intraabdominal complicada (cIAI)",
        "Peritonitis 1.ª/2.ª/3.ª · Control de foco <6–12 h · SIS/WSES · STOP-IT · Candida",
        [
            ("Clasificación", "Primaria, secundaria (comunidad vs. HA-IAI) y terciaria", "Primaria monomicrobiana sin perforación; secundaria polimicrobiana por fuga/perforación; terciaria persistente >48 h en críticos con flora multirresistente."),
            ("Control de Foco", "Intervención precoz y relaparotomía a demanda", "Ejecutar en <6–12 h (inmediato en choque séptico): cierre/resección, drenaje percutáneo de abscesos, desbridamiento y cultivos de líquido/tejido profundo."),
            ("Antimicrobianos", "Esquema dirigido, desescalada y curso STOP-IT", "Cubrir BGN y anaerobios; ampliar a BLEE/Pseudomonas/enterococo en HA-IAI o choque. Con control adecuado del foco, 4 días fijos (STOP-IT) bastan."),
            ("Candidiasis Invasiva", "Puntaje de Candida y equinocandinas empíricas", "Sospechar en perforación digestiva alta recurrente, fuga anastomótica, NPT o choque (puntaje >=3); iniciar equinocandina empírica y desescalar según cultivo."),
        ],
        nota="Si persiste fiebre o leucocitosis al día 4–5 tras antibióticos adecuados, prioriza descartar foco residual con tomografía antes de prolongar esquemas a ciegas.",
    )
    write_clinical_svg(
        "cx-r2-b7-svg-investigacion-tesis",
        "Metodología de investigación y protocolo de tesis",
        "PICO/FINER · Diseños e IDEAL · Clavien-Dindo/CCI · Bioestadística · STROBE/CONSORT",
        [
            ("Pregunta y Diseño", "Estructura PICO/FINER y marco IDEAL quirúrgico", "Elegir diseño según causalidad y frecuencia: transversal, casos-controles (OR), cohorte (RR/HR) o ECA quirúrgico controlando cegamiento y curva de aprendizaje."),
            ("Complicaciones", "Clavien-Dindo (I–V, sufijo d) y puntaje CCI", "Estandariza desenlaces desde desviación leve (I) hasta intervención (IIIa/IIIb), UCI (IVa/IVb) y muerte (V); el CCI (0–100) integra todas las complicaciones."),
            ("Bioestadística", "Pruebas según distribución, supervivencia y poder", "Normal: t/ANOVA; no paramétrica: Mann-Whitney/Kruskal; categórica: chi2/Fisher; tiempo: Kaplan-Meier y Cox. Calcular tamaño muestral controlando alfa y beta."),
            ("Protocolo y Ética", "Aprobación institucional y guías EQUATOR", "Presentar protocolo ante Comités de Investigación y Ética antes de recolectar datos; reportar con transparencia usando listas STROBE (observacionales) o CONSORT (ECA)."),
        ],
        nota="Una tesis quirúrgica rigurosa combina una pregunta PICO factible, desenlaces estandarizados con Clavien-Dindo/CCI y control explícito de sesgos y confusores.",
    )
    write_clinical_svg(
        "cx-r2-b7-svg-bioetica-seguridad",
        "Bioética quirúrgica y seguridad del paciente",
        "Lista OMS · Eventos centinela · Divulgación y M&M · Consentimiento y ONR",
        [
            ("Quirófano Seguro", "Lista OMS y prevención de eventos centinela", "Cumplir Sign In, Time Out y Sign Out; marcado del sitio despierto, conteo sistemático de gasas/instrumental y radiografía obligatoria ante cualquier discrepancia."),
            ("Error y Divulgación", "Transparencia, NOM-004 y apoyo a segunda víctima", "Comunicar errores con honestidad y empatía oportuna, documentar objetivamente en expediente NOM-004 y brindar soporte psicológico estructurado al equipo implicado."),
            ("Sesiones M&M", "Cultura justa y modelo del queso suizo de Reason", "Eliminar el enfoque punitivo; clasificar fallas técnicas, de juicio y sistémicas mediante análisis causa-raíz orientado a rediseñar barreras preventivas."),
            ("Consentimiento y LET", "Autonomía, urgencia vital y órdenes de no reanimar", "En urgencia vital sin representante prima beneficencia documentada; toda orden ONR previa exige reconsideración perioperatoria explícita con el paciente o familia."),
        ],
        nota="La seguridad quirúrgica depende de sistemas confiables y transparencia ética: ocultar un error daña al paciente, destruye la confianza e impide corregir la causa raíz.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b7-uci-quirurgica-basica",
            "numero": 1,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Cuidados intensivos quirúrgicos básicos",
            "subtitulo": "Choque séptico abdominal, reanimación dinámica y vasopresores, ventilación protectora en SDRA, lesión renal aguda KDIGO, analgosedación ABCDEF y profilaxis en UCI",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Choque séptico abdominal, reanimación guiada por PLR/VPP, ventilación protectora en SDRA, lesión renal KDIGO/AEIOU y paquete ABCDEF en UCI quirúrgica",
            "preguntaInicial": "Tras una laparotomía urgente por perforación colónica con peritonitis fecal, un paciente de 68 años ingresa a UCI quirúrgica intubado con PA 76/44 mmHg, lactato 4.8 mmol/L, PaO2/FiO2 140 y diuresis de 12 mL/h: ¿cómo integras reanimación hemodinámica dinámica, ventilación protectora, protección renal y paquete ABCDEF en las primeras 24 horas?",
            "resumen": {
                "intro": "En el segundo año de cirugía general, la supervivencia del paciente posoperado complejo depende tanto de la técnica operatoria como del soporte fisiológico en la unidad de cuidados intensivos (UCI). El choque séptico abdominal, el SDRA, la lesión renal aguda y el delirium determinan la mayor morbimortalidad. Dominar la reanimación guiada por variables dinámicas, los vasopresores escalonados, la ventilación mecánica protectora, los criterios KDIGO/AEIOU y el paquete ABCDEF permite tomar decisiones precisas y evitar lesiones iatrogénicas por sobrecarga hídrica o sobreventilación.",
                "secciones": [
                    {
                        "titulo": "Choque séptico abdominal y reanimación hemodinámica guiada por respuesta",
                        "rotulos": [
                            "Paquete Surviving Sepsis",
                            "Cristaloides balanceados",
                            "Pruebas dinámicas (PLR/VPP)",
                            "Metas de perfusión",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b7-svg-uci-quirurgica",
                            "Mapa integral de cuidados intensivos quirúrgicos: choque séptico, ventilación protectora, LRA y paquete ABCDEF.",
                        ),
                        "puntos": [
                            "El choque séptico combina sepsis con hipotensión que requiere vasopresores para sostener PAM >=65 mmHg y lactato sérico >2 mmol/L pese a reanimación inicial adecuada. El paquete de la primera hora de la Surviving Sepsis Campaign (SSC 2021) exige medir lactato basal, obtener hemocultivos sin demorar el manejo, administrar antibióticos de amplio espectro en <1 hora e iniciar cristaloides mientras se garantiza el control quirúrgico urgente del foco abdominal.",
                            "La carga inicial sugerida ante hipoperfusión inducida por sepsis es de hasta 30 mL/kg de cristaloides intravenosos en las primeras 3 horas, prefiriendo soluciones balanceadas (Ringer lactato o Plasma-Lyte) sobre solución salina al 0.9 % para reducir acidosis metabólica hiperclorémica y lesión renal aguda. En pacientes quirúrgicos frágiles o con falla cardiaca conviene fraccionarla en bolos de 250–500 mL reevaluando estrictamente la tolerancia clínica y pulmonar.",
                            "Tras la carga inicial, infundir líquido a ciegas produce edema intersticial, íleo posoperatorio prolongado, dehiscencia anastomótica y síndrome compartimental abdominal. Las guías SSC priorizan pruebas dinámicas de respuesta a precarga sobre variables estáticas como la PVC aislada: elevación pasiva de piernas (PLR con incremento >=10–15 % del volumen sistólico o VTI aórtico), variación de presión de pulso (VPP >=12–13 %) o variación de volumen sistólico en ventilación controlada sin arritmias ni hipertensión intraabdominal.",
                            "La reanimación debe titularse junto con marcadores objetivos de perfusión tisular periférica y metabólica: descenso seriado del lactato sérico cada 2 a 4 horas y normalización del tiempo de llenado capilar (<3 segundos, estrategia validada en el ensayo ANDROMEDA-SHOCK). Cuando el paciente deja de responder a volumen, insistir con cristaloides deteriora el intercambio gaseoso y aumenta la mortalidad sin incrementar el gasto cardiaco efectivo.",
                        ],
                    },
                    {
                        "titulo": "Soporte vasopresor escalonado, inotrópicos y esteroides en choque refractario",
                        "rotulos": [
                            "Norepinefrina 1.ª línea",
                            "Vasopresina 2.ª línea",
                            "Inotrópicos y epinefrina",
                            "Hidrocortisona refractaria",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Integración hemodinámica del choque distributivo, titulación de vasopresores y evaluación de respuesta a volumen.",
                        ),
                        "puntos": [
                            "La norepinefrina es el vasopresor de primera línea indiscutible en el choque séptico abdominal, titulada hacia una PAM objetivo inicial >=65 mmHg sin beneficio demostrado de metas más altas salvo casos seleccionados con hipertensión crónica severa. Puede iniciarse transitoriamente por acceso venoso periférico grueso proximal para evitar retrasos mientras se instalan un catéter venoso central y una línea arterial invasiva.",
                            "Cuando los requerimientos de norepinefrina alcanzan 0.25–0.5 µg/kg/min sin estabilizar la PAM, se añade vasopresina en dosis fija de 0.03 unidades/minuto como segunda línea en lugar de incrementar indefinidamente catecolaminas. Este abordaje corrige la deficiencia relativa endógena de vasopresina, ahorra carga adrenérgica y reduce la fibrilación auricular posoperatoria, manteniendo vigilancia estrecha de isquemia digital o esplácnica.",
                            "Ante hipotensión persistente pese a norepinefrina y vasopresina, la epinefrina constituye el tercer escalón vasopresor, considerando su efecto hiperlactatémico beta-2 que puede confundir el aclaramiento de lactato. Si la ecocardiografía a pie de cama documenta cardiomiopatía séptica con bajo gasto cardiaco e hipoperfusión persistente pese a volumen y PAM adecuados, está indicada la adición de dobutamina.",
                            "En el choque séptico refractario con necesidad continua de vasopresores (norepinefrina o epinefrina >=0.25 µg/kg/min por >=4 horas), la SSC 2021 sugiere administrar hidrocortisona intravenosa a 200 mg/día (50 mg cada 6 horas o en infusión continua). Este esquema acelera la reversión hemodinámica del choque y acorta la dependencia de vasopresores, vigilando hiperglucemia y riesgo de debilidad adquirida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 72 años operado de isquemia mesentérica perforada mantiene PAM de 57 mmHg pese a PLR negativa y norepinefrina a 0.35 µg/kg/min por 5 horas. ¿Qué dos fármacos IV añades prioritariamente?",
                            "respuesta": "Añade vasopresina a dosis fija de 0.03 U/min como segunda línea e inicia hidrocortisona IV 200 mg/día (50 mg c/6 h) por choque séptico refractario, vigilando perfusión esplácnica y descartando foco residual.",
                        },
                    },
                    {
                        "titulo": "Ventilación mecánica protectora posoperatoria y manejo del SDRA",
                        "rotulos": [
                            "Volumen tidal 6 mL/kg PBW",
                            "Meseta y driving pressure",
                            "PEEP titulada y prono",
                            "Criterios de extubación",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sdra-ventilacion-prono",
                            "Parámetros de ventilación mecánica protectora, limitación de presión meseta/conducción y decúbito prono en SDRA.",
                        ),
                        "puntos": [
                            "La sepsis abdominal, la transfusión masiva, la broncoaspiración y la pancreatitis grave precipitan SDRA posoperatorio. Para prevenir lesión pulmonar inducida por el ventilador (VILI) se programa un volumen tidal (VT) bajo de 6 mL/kg de peso corporal predicho (PBW calculado por talla y sexo, nunca peso real en pacientes obesos), ajustando la frecuencia respiratoria y tolerando hipercapnia permisiva mientras el pH permanezca >=7.20–7.25.",
                            "Durante pausa inspiratoria es obligatorio limitar la presión meseta (Pplat) a <30 cmH2O y sostener una presión de conducción o driving pressure (ΔP = Pplat − PEEP) <15 cmH2O, el parámetro mecánico más asociado a supervivencia en SDRA al reflejar la distensión cíclica del pulmón aireado. Asimismo, debe evitarse la hiperoxia tóxica apuntando a una saturación arterial objetivo de 92 a 96 %.",
                            "La PEEP debe titularse (mediante tablas ARDSNet o mejor distensibilidad sin compromiso hemodinámico) para reclutar unidades alveolares colapsadas y prevenir el atelectrauma. En SDRA moderado a grave con PaO2/FiO2 <150 mmHg, el decúbito prono temprano durante >=16 horas diarias disminuye significativamente la mortalidad, exigiendo protección meticulosa de heridas abdominales, estomas y drenajes quirúrgicos.",
                            "La preparación para extubación se evalúa diariamente mediante criterios objetivos: control de la causa quirúrgica, estabilidad hemodinámica sin vasopresores crecientes, FiO2 <=0.40, PEEP <=5–8 cmH2O, PaO2/FiO2 >150–200 y tos eficaz. Se realiza entonces prueba de ventilación espontánea (PVE) de 30–120 minutos con presión soporte baja (5–8 cmH2O) o tubo en T; un índice RSBI (FR/VT) <105 rpm/L y prueba de fuga del manguito positiva avalan una extubación segura.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 1.62 m y 102 kg (PBW 54 kg) desarrolla SDRA posoperatorio con PaO2/FiO2 de 130; actualmente ventila con VT 560 mL, PEEP 10 cmH2O y Pplat 32 cmH2O. ¿Qué ajustes mecánicos y posturales son prioritarios?",
                            "respuesta": "Reducir VT de inmediato a ~325 mL (6 mL/kg PBW, nunca peso real) para bajar Pplat <30 cmH2O y presión de conducción (actualmente 22 cmH2O) a <15 cmH2O, titular PEEP y considerar sesiones de decúbito prono >=16 h/día al persistir PaO2/FiO2 <150.",
                        },
                    },
                    {
                        "titulo": "Lesión renal aguda posoperatoria: estadificación KDIGO, prevención y TRR",
                        "rotulos": [
                            "Estadios KDIGO 1 a 3",
                            "Prevención nefrotóxicos",
                            "Diuréticos y perfusión",
                            "Indicaciones AEIOU de TRR",
                        ],
                        "puntos": [
                            "La lesión renal aguda (LRA) posoperatoria afecta entre 10 y 30 % de las cirugías abdominales mayores y multiplica la mortalidad hospitalaria. Los criterios KDIGO estratifican su gravedad por creatinina sérica o gasto urinario: Estadio 1 (aumento >=0.3 mg/dL en 48 horas o 1.5–1.9 veces el basal, o diuresis <0.5 mL/kg/h por 6–12 horas), Estadio 2 (2.0–2.9 veces el basal o diuresis <0.5 mL/kg/h por >=12 horas) y Estadio 3 (>=3.0 veces el basal, >=4.0 mg/dL, inicio de TRR, diuresis <0.3 mL/kg/h por >=24 horas o anuria >=12 horas).",
                            "El abordaje inicial exige descartar obstrucción posrenal reversible (sonda Foley obstruida, hematoma retroperitoneal o lesión ureteral) mediante ultrasonido y corregir hipoperfusión prerrenal o hipertensión intraabdominal midiendo presión vesical si hay abdomen tenso. La nefroprotección activa implica sostener PAM >=65 mmHg, preferir cristaloides balanceados, ajustar dosis de antibióticos según depuración y suspender nefrotóxicos evitables: AINE, aminoglucósidos, inhibidores del SRAA en fase hipotensiva y combinaciones de alto riesgo como vancomicina más piperacilina-tazobactam.",
                            "Prescribir furosemida o dopamina en dosis renal para 'prevenir' o convertir una LRA oligúrica en no oligúrica carece de beneficio sobre diálisis o supervivencia y agrava la isquemia tubular aguda en pacientes hipovolémicos. Los diuréticos de asa se reservan exclusivamente para tratar sobrecarga de volumen sintomática o realizar prueba de estrés con furosemida en pacientes euvolémicos.",
                            "La terapia de reemplazo renal (TRR intermitente en pacientes estables o TRR continua en inestabilidad hemodinámica) no mejora la supervivencia cuando se inicia profilácticamente sin urgencia, pero resulta mandataria ante las indicaciones AEIOU refractarias al manejo médico: Acidosis metabólica grave (pH <7.15–7.20), Electrolitos (hiperkalemia >6.5 mEq/L o con cambios ECG), Intoxicaciones dializables, Overload (sobrecarga hídrica refractaria con edema pulmonar) y Uremia sintomática (encefalopatía, pericarditis o sangrado urémico).",
                        ],
                        "ejercicio": {
                            "pregunta": "En el día 2 posoperatorio de duodenopancreatectomía, un paciente (creatinina basal 0.9 mg/dL) eleva creatinina a 2.1 mg/dL, orina 0.35 mL/kg/h por 14 h, tiene K+ 5.2 mEq/L y pH 7.34 sin edema pulmonar. ¿Estadio KDIGO y requiere TRR urgente?",
                            "respuesta": "Presenta LRA KDIGO 2 (creatinina 2.3× basal y oliguria >=12 h). No cumple criterios AEIOU para TRR urgente; prioriza optimizar PAM/volemia, revisar permeabilidad de sonda, descartar sepsis y suspender nefrotóxicos.",
                        },
                    },
                    {
                        "titulo": "Analgesia, sedación ligera, prevención de delirium y paquete ABCDEF",
                        "rotulos": [
                            "Analgesia primero",
                            "Meta RASS 0 a -2",
                            "Delirium y CAM-ICU",
                            "Paquete ABCDEF integral",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Aplicación clínica del paquete ABCDEF en UCI: analgosedación ligera, destete diario, prevención de delirium y movilización.",
                        ),
                        "puntos": [
                            "Las guías PADIS establecen el principio de 'analgesia primero' (analgosedación): en el posoperado intubado, el dolor incisional o de drenajes suele expresarse como agitación y asincronía ventilatoria. Evaluarlo con escalas validadas (CPOT o BPS) y aplicar analgesia multimodal —paracetamol IV, bloqueos regionales y opioides titulados— minimiza la exposición a sedantes.",
                            "Salvo SDRA grave con bloqueo neuromuscular o hipertensión intracraneal, se mantiene sedación ligera con meta RASS de 0 a −2 e interrupción diaria (SAT) coordinada con la prueba ventilatoria (SBT). Se prefieren propofol o dexmedetomidina (sin depresión respiratoria en destete), evitando benzodiacepinas por su fuerte asociación con delirium y ventilación prolongada.",
                            "El delirium posoperatorio en UCI —sobre todo el fenotipo hipoactivo— incrementa mortalidad y deterioro cognitivo. El tamizaje por turno con CAM-ICU obliga a corregir causas reversibles (hipoxemia, sepsis, hipoglucemia, retención urinaria, abstinencia) y priorizar medidas no farmacológicas (reorientación, sueño nocturno, retiro de catéteres), reservando antipsicóticos solo para agitación peligrosa.",
                            "El paquete integrado ABCDEF (Assess/manage pain; Both SAT and SBT; Choice of analgesia/sedation; Delirium assess/prevent/manage; Early mobility; Family engagement) muestra una relación dosis-respuesta directa con menor mortalidad hospitalaria, menos días de ventilación mecánica, menor delirium y reducción de la debilidad neuromuscular adquirida en UCI.",
                        ],
                    },
                    {
                        "titulo": "Profilaxis de tromboembolia, úlcera de estrés y soporte nutricional en UCI",
                        "rotulos": [
                            "Profilaxis de TVP/TEP",
                            "Úlcera de estrés selectiva",
                            "Nutrición enteral trófica",
                            "Control glucémico seguro",
                        ],
                        "puntos": [
                            "El paciente quirúrgico en UCI posee riesgo tromboembólico alto. La profilaxis farmacológica con HBPM (ajustada si depuración <30 mL/min) o heparina no fraccionada inicia en 12–24 horas tras asegurar hemostasia; mientras persista sangrado activo o plaquetas <50,000/µL, la compresión neumática intermitente es obligatoria desde el ingreso y se combina con fármacos en muy alto riesgo.",
                            "La profilaxis de úlcera de estrés con IBP es selectiva para pacientes con factores mayores: ventilación mecánica >48 horas, coagulopatía (plaquetas <50,000/µL, INR >1.5 o TTPa >2×), choque con vasopresores, LRA, hepatopatía grave o antecedente de hemorragia digestiva. Debe suspenderse al resolver estos factores o tolerar nutrición enteral para reducir neumonía e infección por C. difficile.",
                            "Una vez estable con vasopresores fijos o decrecientes y sin isquemia intestinal, la nutrición enteral temprana (24–48 h) supera a la parenteral al preservar la barrera mucosa y reducir infecciones. En choque compensado se inicia a dosis trófica (10–20 mL/h) vigilando estrictamente intolerancia o distensión abdominal.",
                            "El control glucémico en UCI sigue la evidencia de NICE-SUGAR: iniciar insulina intravenosa cuando dos glucemias consecutivas superen 180 mg/dL, manteniendo un rango seguro de 140 a 180 mg/dL. Las metas estrictas (<110 mg/dL) elevan la hipoglucemia grave y la mortalidad, por lo que evitar extremos metabólicos y retirar catéteres innecesarios completa la calidad en UCI quirúrgica.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Metas operativas clave en el paciente quirúrgico en UCI",
                    "columnas": ["Dominio crítico", "Parámetro / intervención prioritaria", "Meta numérica o criterio", "Error frecuente a evitar"],
                    "filas": [
                        ["Hemodinamia (sepsis)", "Cristaloides balanceados + NE 1.ª línea + PLR/VPP", "PAM >=65 mmHg; lactato en descenso; llenado <3 s", "Infusión ciega guiada solo por PVC aislada"],
                        ["Choque refractario", "Vasopresina 2.ª línea + hidrocortisona IV", "Vasopresina 0.03 U/min; hidrocortisona 200 mg/d", "Escalar NE indefinidamente sin descartar foco"],
                        ["Ventilación SDRA", "Volumen tidal bajo (PBW), Pplat, ΔP y prono", "VT 6 mL/kg PBW; Pplat <30; ΔP <15 cmH2O", "Calcular VT con peso real en obesidad"],
                        ["Riñón (KDIGO/TRR)", "Nefroprotección, evitar nefrotóxicos y AEIOU", "PAM >=65 mmHg; TRR solo si AEIOU refractario", "Dar furosemida o dopamina para prevenir LRA"],
                        ["ABCDEF y profilaxis", "Analgosedación sin BZD, TVP y úlcera selectiva", "RASS 0 a -2; CAM-ICU; glucemia 140–180 mg/dL", "Mantener sedación profunda o IBP sin indicación"],
                    ],
                },
                "banderas_rojas": [
                    "Escalar dosis de vasopresores en el posoperatorio abdominal sin reevaluar activamente una fuga anastomótica, isquemia intestinal o colección no drenada.",
                    "Continuar administrando bolos de cristaloides a un paciente no respondedor a precarga guiado únicamente por presión venosa central baja.",
                    "Programar el volumen tidal con el peso corporal real en vez del peso corporal predicho por talla y sexo, generando volutrauma y presión de conducción >15 cmH2O.",
                    "Prescribir furosemida en bolo ante oliguria temprana de un paciente hipovolémico o en choque, agravando la necrosis tubular aguda.",
                    "Mantener infusiones continuas de benzodiacepinas (midazolam/lorazepam) como sedación rutinaria, disparando delirium prolongado y días de ventilación.",
                    "Prolongar inhibidores de bomba de protones profilácticos tras la extubación y tolerancia enteral sin factores de riesgo activos.",
                ],
                "perlas": [
                    "La norepinefrina es el vasopresor de primera línea en choque séptico abdominal y puede iniciarse temporalmente por vía periférica proximal para no retrasar la PAM >=65 mmHg.",
                    "Añadir vasopresina en dosis fija de 0.03 U/min cuando la norepinefrina supera 0.25–0.5 µg/kg/min reduce arritmias y sobrecarga adrenérgica.",
                    "En SDRA posoperatorio, vigilar que la presión de conducción (Pplat − PEEP) permanezca <15 cmH2O es tan decisivo como limitar VT a 6 mL/kg de peso predicho.",
                    "La elevación pasiva de piernas (PLR) evalúa respuesta a volumen incluso en pacientes con arritmias o ventilación con volumen tidal bajo donde la VPP pierde precisión.",
                    "Ante LRA posoperatoria, las únicas urgencias absolutas de diálisis siguen la regla AEIOU refractaria; la diálisis profiláctica ultratemprana no mejora supervivencia.",
                    "El cumplimiento integral del paquete ABCDEF con analgosedación ligera (RASS 0 a −2) reduce mortalidad, delirium y debilidad adquirida en UCI.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el Bloque 7 de Cirugía General R2 entrando directamente a la unidad de cuidados intensivos quirúrgicos. Aquí aprenderás a reanimar el choque séptico abdominal con pruebas dinámicas, proteger el pulmón en SDRA, preservar la función renal con KDIGO y aplicar el paquete ABCDEF sin caer en sobrecarga hídrica ni sobremedicación.",
                "puentes": [
                    "Primero revisemos cómo ejecutar el paquete Surviving Sepsis y guiar el volumen mediante elevación pasiva de piernas y variación de presión de pulso.",
                    "Ahora escalemos el soporte hemodinámico con precisión: cuándo iniciar norepinefrina, vasopresina en dosis fija e hidrocortisona en choque refractario.",
                    "Pasemos al ventilador mecánico para dominar el volumen tidal por peso predicho, presión meseta, presión de conducción y criterios seguros de extubación.",
                    "En el cuarto bloque abordaremos la lesión renal aguda posoperatoria con estadios KDIGO, nefroprotección activa y las indicaciones urgentes AEIOU de diálisis.",
                    "A continuación integraremos la analgosedación ligera, la prevención del delirium hipoactivo y cada componente del paquete ABCDEF.",
                    "Cerraremos consolidando las profilaxis esenciales en UCI quirúrgica: tromboembolia venosa, úlcera de estrés selectiva, nutrición trófica y control glucémico.",
                ],
                "cierre": "El cirujano R2 que domina la fisiología crítica en UCI protege sus anastomosis, previene el daño pulmonar y renal iatrogénico y reconoce a tiempo cuándo el problema no necesita más fármacos sino regresar al quirófano.",
            },
            "tarjetas": [
                card("En el choque séptico abdominal en UCI quirúrgica, ¿qué ventaja ofrecen los cristaloides balanceados sobre la solución salina 0.9 %?", "Menor incidencia de acidosis metabólica hiperclorémica, menor vasoconstricción renal y reducción en el riesgo de lesión renal aguda y eventos renales adversos mayores."),
                card("En un paciente quirúrgico en UCI con fibrilación auricular o VT de 6 mL/kg, ¿qué prueba dinámica predice mejor la respuesta a volumen?", "La elevación pasiva de piernas (PLR) midiendo el cambio en volumen sistólico o VTI (>=10–15 %), porque la VPP pierde validez con arritmias, esfuerzo espontáneo o hipertensión intraabdominal."),
                card("¿Cuándo se añade vasopresina en choque séptico abdominal y cuál es su dosis estándar en UCI?", "Como vasopresor de segunda línea cuando la norepinefrina alcanza 0.25–0.5 µg/kg/min sin lograr PAM >=65 mmHg, en infusión fija de 0.03 unidades/minuto."),
                card("¿Cuál es la indicación y dosis de hidrocortisona en choque séptico posoperatorio refractario según SSC 2021?", "Choque séptico con requerimiento persistente de vasopresores (>=0.25 µg/kg/min de NE por >=4 h); dosis de 200 mg/día IV (50 mg cada 6 horas o infusión continua)."),
                card("¿Cómo se calcula la presión de conducción (driving pressure) en ventilación mecánica protectora y cuál es su límite seguro?", "Presión meseta menos PEEP (ΔP = Pplat − PEEP); debe mantenerse idealmente por debajo de 15 cmH2O junto con Pplat <30 cmH2O y VT de 6 mL/kg de peso corporal predicho."),
                card("En SDRA posoperatorio moderado a grave, ¿qué umbral de PaO2/FiO2 indica considerar ventilación en decúbito prono?", "PaO2/FiO2 <150 mmHg pese a ventilación protectora y PEEP optimizada, manteniendo sesiones de al menos 16 horas diarias si no existe contraindicación quirúrgica absoluta."),
                card("¿Qué parámetros definen una prueba de ventilación espontánea (PVE) favorable para extubación en UCI quirúrgica?", "Tolerancia de 30–120 min con presión soporte baja (5–8 cmH2O) o tubo en T, estabilidad hemodinámica/gasométrica, tos eficaz y un índice RSBI (FR/VT) <105 rpm/L."),
                card("¿Qué criterios definen la lesión renal aguda estadio KDIGO 3 en el posoperatorio?", "Creatinina >=3 veces el basal o >=4.0 mg/dL, inicio de terapia de reemplazo renal, diuresis <0.3 mL/kg/h durante >=24 horas o anuria por >=12 horas."),
                card("¿Qué significa la nemotecnia AEIOU para indicaciones urgentes de terapia de reemplazo renal en UCI quirúrgica?", "Acidosis metabólica refractaria, Electrolitos (hiperkalemia grave refractaria), Intoxicaciones dializables, Overload (sobrecarga hídrica refractaria) y Uremia sintomática."),
                card("¿Por qué las guías PADIS desaconsejan las benzodiacepinas como sedación rutinaria en el paciente quirúrgico intubado?", "Porque incrementan de forma independiente la incidencia y duración del delirium, prolongan la ventilación mecánica y alargan la estancia en UCI frente a propofol o dexmedetomidina."),
                card("¿Qué significan las seis letras del paquete ABCDEF en cuidados intensivos quirúrgicos?", "Assess/manage pain, Both SAT and SBT, Choice of analgesia/sedation, Delirium assess/prevent/manage, Early mobility y Family engagement."),
                card("¿En qué pacientes quirúrgicos de UCI está realmente indicada la profilaxis farmacológica de úlcera de estrés?", "En quienes tienen ventilación mecánica >48 h, coagulopatía, choque, LRA, hepatopatía grave o antecedente reciente de hemorragia GI; debe suspenderse al resolver estos factores."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 66 años posoperado de peritonitis por diverticulitis perforada desarrolla choque séptico en UCI. Ya recibió 30 mL/kg de Ringer lactato, tiene PAM 58 mmHg con norepinefrina a 0.15 µg/kg/min, PVC de 7 mmHg y una elevación pasiva de piernas (PLR) aumenta su VTI aórtico en 3 %. ¿Cuál es la conducta hemodinámica más adecuada?",
                    [
                        "Administrar 2 litros adicionales de solución salina 0.9 % hasta elevar la PVC a 14 mmHg",
                        "No administrar más bolos de cristaloides porque no es respondedor a precarga y titular norepinefrina hacia PAM >=65 mmHg",
                        "Suspender la norepinefrina e iniciar dopamina en dosis renal",
                        "Administrar un bolo de 80 mg de furosemida intravenosa para aumentar la presión arterial",
                    ],
                    1,
                    "Un incremento <10 % del VTI con PLR indica ausencia de respuesta a precarga; insistir con volumen solo induce edema intersticial y empeora el intercambio gaseoso, por lo que debe titularse la norepinefrina.",
                ),
                preg(
                    "Un paciente séptico posoperado mantiene PAM de 59 mmHg con norepinefrina a 0.40 µg/kg/min tras optimizar volumen y asegurar control inicial del foco. ¿Cuál es el vasopresor de segunda línea recomendado por las guías Surviving Sepsis 2021?",
                    [
                        "Vasopresina en infusión fija de 0.03 unidades/minuto",
                        "Fenilefrina en bolo repetido cada 10 minutos",
                        "Dopamina a 15 µg/kg/min como monoterapia",
                        "Isoproterenol intravenoso continuo",
                    ],
                    0,
                    "Las guías SSC 2021 recomiendan añadir vasopresina (0.03 U/min) sobre norepinefrina cuando la dosis alcanza 0.25–0.5 µg/kg/min en lugar de seguir escalando catecolaminas de forma aislada.",
                ),
                preg(
                    "Un varón de 1.75 m de estatura que pesa 118 kg (peso corporal predicho = 70 kg) desarrolla SDRA tras pancreatitis necrotizante infectada y está en ventilación controlada por volumen. ¿Qué volumen tidal inicial corresponde a ventilación protectora?",
                    [
                        "940 mL (8 mL/kg de peso real)",
                        "710 mL (6 mL/kg de peso real)",
                        "420 mL (6 mL/kg de peso corporal predicho)",
                        "250 mL (3.5 mL/kg de peso corporal predicho)",
                    ],
                    2,
                    "El volumen tidal protector de 6 mL/kg se calcula estrictamente con el peso corporal predicho (PBW = 70 kg -> 420 mL), nunca con el peso real del paciente con obesidad.",
                ),
                preg(
                    "Durante la revisión del ventilador de una paciente con SDRA posoperatorio observas VT 380 mL, PEEP 12 cmH2O y presión meseta de 31 cmH2O. ¿Cuál es su presión de conducción (ΔP) y qué ajuste inicial es más apropiado?",
                    [
                        "ΔP = 43 cmH2O; aumentar el volumen tidal a 8 mL/kg",
                        "ΔP = 12 cmH2O; mantener parámetros sin cambios",
                        "ΔP = 19 cmH2O; elevar la PEEP a 20 cmH2O sin reducir volumen tidal",
                        "ΔP = 19 cmH2O; reducir VT hacia 4–5 mL/kg PBW y reevaluar PEEP para lograr Pplat <30 y ΔP <15 cmH2O",
                    ],
                    3,
                    "ΔP = Pplat (31) − PEEP (12) = 19 cmH2O (por encima del límite de 15 cmH2O) y Pplat excede 30 cmH2O; reducir VT de manera escalonada y optimizar PEEP protege contra VILI.",
                ),
                preg(
                    "Una paciente de 59 años posoperada de colectomía presenta en el día 3 creatinina de 3.2 mg/dL (basal 1.0 mg/dL), K+ 6.9 mEq/L con ondas T picudas refractario a calcio, insulina/dextrosa y bicarbonato, pH 7.14 y anuria de 16 horas. ¿Cuál es la indicación prioritaria?",
                    [
                        "Iniciar terapia de reemplazo renal urgente por criterios AEIOU (hiperkalemia y acidosis refractarias)",
                        "Administrar dopamina a 2 µg/kg/min y repetir creatinina en 24 horas",
                        "Indicar carga de 2 litros de solución salina 0.9 % con furosemida 120 mg IV",
                        "Mantener conducta expectante porque la urea aún no supera 200 mg/dL",
                    ],
                    0,
                    "La paciente cumple criterios KDIGO 3 y dos indicaciones urgentes AEIOU refractarias (hiperkalemia con cambios ECG y acidosis grave), exigiendo TRR inmediata.",
                ),
                preg(
                    "¿Cuál de las siguientes intervenciones reduce de manera comprobada la incidencia de delirium y la duración de ventilación mecánica en pacientes quirúrgicos críticos?",
                    [
                        "Mantener sedación profunda RASS −4 con midazolam hasta el día del egreso",
                        "Aplicar el paquete ABCDEF con analgosedación ligera (RASS 0 a −2), pruebas SAT/SBT diarias y evitar benzodiacepinas",
                        "Indicar haloperidol profiláctico intravenoso a todos los pacientes intubados desde el día 1",
                        "Prolongar la inmovilización en cama y mantener catéteres hasta el alta de hospitalización",
                    ],
                    1,
                    "El paquete ABCDEF con analgesia primero, sedación ligera no benzodiacepínica, pruebas coordinadas SAT/SBT y movilización temprana disminuye delirium y mortalidad.",
                ),
                preg(
                    "Un paciente posoperado de resección hepática mayor permanece en UCI ventilado mecánicamente con coagulopatía leve (INR 1.7) y sangrado mínimo controlado en el drenaje a las 18 horas. ¿Qué estrategia profiláctica es la más correcta en este momento?",
                    [
                        "Omitir toda profilaxis trombótica y gástrica hasta que egrese a piso",
                        "Iniciar enoxaparina terapéutica a dosis plena y suspender la vigilancia del drenaje",
                        "Instaurar compresión neumática intermitente de inmediato y profilaxis de úlcera de estrés con IBP por factores de riesgo activos",
                        "Administrar ácido acetilsalicílico oral como única profilaxis venosa",
                    ],
                    2,
                    "Mientras exista riesgo hemorrágico posoperatorio inmediato se usa profilaxis mecánica (CNI) hasta asegurar hemostasia para añadir heparina; la ventilación y coagulopatía sí justifican IBP selectivo.",
                ),
                preg(
                    "¿Cuál es la meta de glucemia sérica recomendada en un paciente quirúrgico crítico en UCI para minimizar infecciones sin elevar la mortalidad por hipoglucemia?",
                    [
                        "80 a 110 mg/dL mediante infusión intensiva estricta",
                        "220 a 260 mg/dL para evitar cualquier episodio de hipoglucemia",
                        "Menos de 90 mg/dL en ayuno absoluto",
                        "140 a 180 mg/dL iniciando insulina IV si dos mediciones consecutivas superan 180 mg/dL",
                    ],
                    3,
                    "Con base en NICE-SUGAR y SSC, el rango objetivo de 140–180 mg/dL evita tanto las infecciones asociadas a hiperglucemia >200 mg/dL como la mortalidad atribuible a hipoglucemia grave.",
                ),
            ],
            "caso": {
                "titulo": "Guardia en UCI quirúrgica: choque séptico abdominal, SDRA y destete",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en UCI a un varón de 67 años tras laparotomía con lavado y colostomía de Hartmann por diverticulitis Hinchey IV. Pesa 96 kg (PBW 68 kg). Tiene PA 78/44 mmHg (PAM 55), FC 118 lpm, lactato 4.6 mmol/L y ya recibió 2,500 mL de Ringer lactato en quirófano. La elevación pasiva de piernas (PLR) aumenta el VTI aórtico en 16 %. ¿Qué conducta tomas primero?",
                        "opciones": [
                            {"t": "Administrar un bolo dirigido de 500 mL de cristaloide balanceado e iniciar norepinefrina para llevar PAM >=65 mmHg mientras vigilas lactato y llenado capilar", "ok": True, "ir": "n2", "fb": "Correcto: el paciente aún responde a precarga (PLR +16 %), pero su hipotensión grave exige iniciar norepinefrina de inmediato sin esperar a completar cargas."},
                            {"t": "Administrar 4 litros rápidos de NaCl 0.9 % antes de considerar cualquier vasopresor", "ok": False, "ir": "n1", "fb": "Peligroso: retrasar la norepinefrina prolonga la hipoperfusión orgánica y la carga masiva de salina 0.9 % produce acidosis hiperclorémica y edema pulmonar."},
                            {"t": "Iniciar dobutamina en monoterapia sin volumen ni vasopresor", "ok": False, "ir": "n1", "fb": "Incorrecto: la dobutamina vasodilata y empeorará la hipotensión en el choque distributivo no reanimado."},
                        ],
                    },
                    "n2": {
                        "texto": "Seis horas después la PLR ya es negativa (+2 %), pero requiere norepinefrina a 0.42 µg/kg/min para sostener PAM de 62 mmHg. Además, su oxigenación empeora con PaO2/FiO2 de 135 y en el ventilador ves VT 620 mL (calculado con peso real), PEEP 8 cmH2O y Pplat 33 cmH2O. ¿Cuál es el conjunto de ajustes correcto?",
                        "opciones": [
                            {"t": "Añadir más cristaloides y subir VT a 700 mL para mejorar la oxigenación", "ok": False, "ir": "n2", "fb": "Doble error: la PLR negativa descarta beneficio de volumen y subir VT agrava el volutrauma en SDRA."},
                            {"t": "Añadir vasopresina 0.03 U/min e hidrocortisona 200 mg/día IV; ajustar VT a ~410 mL (6 mL/kg PBW), titular PEEP para lograr Pplat <30 y ΔP <15 cmH2O y valorar prono", "ok": True, "ir": "n3", "fb": "Manejo de nivel experto: escalaste soporte en choque refractario y corregiste de inmediato la ventilación protectora por peso predicho."},
                            {"t": "Mantener VT de 620 mL y añadir dopamina más sedación profunda con midazolam", "ok": False, "ir": "n2", "fb": "Incorrecto: mantienes barotrauma/volutrauma, eliges un vasopresor arritmogénico y elevas el riesgo de delirium."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día 3, el choque cedió (sin vasopresores), la creatinina subió transitoriamente a 1.6 mg/dL (KDIGO 1) pero ya desciende con diuresis de 0.8 mL/kg/h, PaO2/FiO2 es 240 con FiO2 0.35 y PEEP 6 cmH2O. Está sedado con propofol en RASS −3. ¿Cuál es el paso siguiente bajo el paquete ABCDEF?",
                        "opciones": [
                            {"t": "Mantener propofol profundo 72 horas más hasta que la creatinina regrese a 0.8 mg/dL", "ok": False, "ir": "n3", "fb": "Retrasa innecesariamente la extubación y aumenta neumonía asociada a ventilador y delirium."},
                            {"t": "Iniciar hemodiálisis profiláctica por el antecedente de KDIGO 1 antes de despertar al paciente", "ok": False, "ir": "n3", "fb": "Sin criterios AEIOU y con función renal en franca recuperación, la TRR está contraindicada."},
                            {"t": "Realizar prueba de despertar espontáneo (SAT) con analgesia asegurada, pasar a prueba de ventilación espontánea (SBT), evaluar CAM-ICU y extubar si RSBI <105 con tos eficaz", "ok": True, "ir": "fin", "fb": "Excelente aplicación del paquete ABCDEF: coordinaste SAT/SBT, protegiste la vía aérea y redujiste días de ventilación."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con criterio sólido de UCI quirúrgica: integraste reanimación dinámica, soporte vasopresor escalonado, ventilación protectora por peso predicho y destete bajo ABCDEF.",
                    },
                },
            },
            "guias": [
                {"nombre": "Surviving Sepsis Campaign — International Guidelines for Management of Sepsis and Septic Shock 2021 (Evans L et al., Intensive Care Med)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34599691/"},
                {"nombre": "ESICM — Guidelines on Acute Respiratory Distress Syndrome: Definition, Phenotyping and Respiratory Support Strategies (Grasselli G et al.)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37326646/"},
                {"nombre": "KDIGO — Clinical Practice Guideline for Acute Kidney Injury", "anio": 2012, "url": "https://kdigo.org/guidelines/acute-kidney-injury/"},
                {"nombre": "SCCM — Clinical Practice Guidelines for the Prevention and Management of Pain, Agitation/Sedation, Delirium, Immobility, and Sleep Disruption (PADIS, Devlin JW et al.)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/30113379/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b7-endoscopia-gi-cirujano",
            "numero": 2,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Fundamentos de endoscopía gastrointestinal para el cirujano",
            "subtitulo": "Preparación, sedación y antitrombóticos ASGE/ESGE, panendoscopía alta y colonoscopía terapéuticas, y algoritmo de perforaciones iatrogénicas (Stapfer I–IV)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Preparación y antitrombóticos ASGE/ESGE, hemostasia dual en sangrado GI, colonoscopía descompresiva y manejo de perforaciones Stapfer I–IV",
            "preguntaInicial": "Un paciente de 71 años anticoagulado con apixabán requiere colonoscopía por tumor estenosante y sangrado; durante una CPRE o polipectomía posterior se produce neumoperitoneo o retroneumoperitoneo: ¿cómo estratificas los antitrombóticos antes del estudio, qué terapias endoscópicas resuelven urgencias quirúrgicas y cuándo decides entre cierre con clips/OTSC o laparotomía inmediata?",
            "resumen": {
                "intro": "La endoscopía gastrointestinal es indispensable en la práctica quirúrgica moderna para controlar hemorragias, descomprimir urgencias colónicas, evaluar anastomosis y colocar accesos nutricionales. Dominar la preparación, la sedación, el manejo periendoscópico de antitrombóticos según guías ASGE/ESGE y el reconocimiento temprano con manejo escalonado de perforaciones esofágicas, duodenales (clasificación de Stapfer) y colónicas evita operaciones innecesarias en pacientes estables y salva vidas cuando la cirugía urgente es ineludible.",
                "secciones": [
                    {
                        "titulo": "Preparación, sedación segura y manejo de antitrombóticos (ASGE/ESGE)",
                        "rotulos": [
                            "Preparación intestinal",
                            "Sedación y monitoreo",
                            "Riesgo hemorrágico/trombótico",
                            "Pauta práctica ASGE/ESGE",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b7-svg-endoscopia-gi",
                            "Algoritmo quirúrgico integral de endoscopía GI: antitrombóticos, terapéutica alta/baja y perforaciones.",
                        ),
                        "puntos": [
                            "La panendoscopía electiva requiere ayuno de 6 a 8 horas para sólidos y 2 horas para líquidos claros; en hemorragia digestiva aguda con sangre retenida, administrar eritromicina 250 mg IV 30–60 minutos antes acelera el vaciamiento gástrico y mejora sustancialmente la visibilidad. En colonoscopía electiva, la preparación en dosis dividida (split-dose) con polietilenglicol y dieta baja en residuo el día previo logra óptima limpieza en colon derecho y aumenta la detección de adenomas.",
                            "La valoración presedación clasifica el estado físico ASA, evalúa vía aérea (Mallampati, obesidad, apnea obstructiva) y garantiza monitoreo continuo con oximetría de pulso, presión arterial no invasiva, electrocardiografía y capnografía en sedación profunda. La sedación moderada emplea midazolam y fentanilo titulados, mientras que el propofol (supervisado por anestesiología en ASA >=III o intervenciones complejas) agiliza la recuperación, exigiendo intubación endotraqueal profiláctica en hematemesis masiva o encefalopatía hepática.",
                            "Las guías ASGE y ESGE/BSG estratifican simultáneamente el riesgo hemorrágico del procedimiento frente al riesgo tromboembólico del paciente. Los procedimientos diagnósticos con biopsias mucosas convencionales son de bajo riesgo y NO requieren suspender antiagregantes ni anticoagulantes (confirmando únicamente INR en rango terapéutico). Por el contrario, polipectomía >1 cm, resección mucosa endoscópica (EMR), esfinterotomía biliar, dilatación neumática, prótesis y gastrostomía percutánea (PEG) son procedimientos de alto riesgo hemorrágico.",
                            "En procedimientos de alto riesgo: se continúa la aspirina en prevención secundaria; los inhibidores P2Y12 (clopidogrel, ticagrelor, prasugrel) se suspenden 5 a 7 días si el riesgo trombótico es bajo o se difiere el estudio ante stent coronario reciente. Los anticoagulantes orales directos (apixabán, rivaroxabán, dabigatrán) se suspenden 48–72 horas según función renal sin terapia puente con heparina; la warfarina se suspende 5 días reservando puente con HBPM únicamente a alto riesgo trombótico (válvula mecánica mitral, tromboembolia reciente o CHA2DS2-VASc alto).",
                        ],
                    },
                    {
                        "titulo": "Panendoscopía alta en hemorragia digestiva no variceal y variceal",
                        "rotulos": [
                            "Forrest y terapia dual",
                            "Rescate hemostático",
                            "Hemorragia variceal",
                            "Puentes en sangrado refractario",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-hemorragia-gi",
                            "Abordaje endoscópico y hemostasia combinada de hemorragia digestiva alta no variceal y variceal.",
                        ),
                        "puntos": [
                            "En hemorragia digestiva alta no variceal (úlcera péptica, lesión de Dieulafoy, Mallory-Weiss), la panendoscopía dentro de las primeras 24 horas tras reanimación clasifica el riesgo de resangrado mediante Forrest. Los estigmas de alto riesgo —Forrest Ia (sangrado arterial pulsátil), Ib (babeo activo) y IIa (vaso visible no sangrante)— exigen hemostasia endoscópica obligatoria; en IIb (coágulo adherido) se irriga suavemente y se trata la lesión subyacente, mientras que IIc y III requieren solo manejo médico.",
                            "La regla de oro es la terapia hemostática dual: la inyección submucosa de adrenalina diluida (1:10,000) NUNCA debe emplearse como monoterapia por su elevada tasa de resangrado temprano, sino combinada con hemoclips mecánicos o coagulación térmica bipolar. En úlceras fibrosas gigantes o sangrado persistente, los clips sobre el endoscopio (OTSC) y los polvos hemostáticos tópicos (TC-325) ofrecen rescate eficaz junto con IBP IV, reservando embolización angiográfica o cirugía si fracasa el segundo intento endoscópico.",
                            "Ante sospecha de hemorragia variceal en pacientes cirróticos, antes de la endoscopía (que debe realizarse en <12 horas) se instituyen transfusión restrictiva con meta de Hb 7–8 g/dL, fármaco vasoactivo esplácnico inmediato (terlipresina u octreótido) y profilaxis antibiótica intravenosa (ceftriaxona 1 g/día) para disminuir infecciones y mortalidad. El tratamiento endoscópico de elección en várices esofágicas es la ligadura con bandas elásticas, y en várices gástricas fúndicas la inyección de cianoacrilato.",
                            "Cuando el sangrado variceal resulta refractario al manejo endoscópico inicial, las medidas puente salvadoras son la prótesis esofágica metálica totalmente cubierta (tipo Danis, retirable en 7–14 días) o el taponamiento temporal con sonda balón de Sengstaken-Blakemore (máximo 24 horas con vía aérea protegida mediante intubación), mientras se coordina un cortocircuito portosistémico intrahepático transyugular (TIPS) de rescate o temprano (<72 h en Child-Pugh B con sangrado activo o Child C <=13).",
                        ],
                        "ejercicio": {
                            "pregunta": "En panendoscopía urgente por hematemesis, una úlcera bulbar Forrest Ia deja de sangrar tras infiltrar 8 mL de adrenalina 1:10,000. ¿Basta concluir allí el procedimiento?",
                            "respuesta": "No. La adrenalina sola produce hemostasia transitoria con alto riesgo de resangrado. Debe completarse terapia dual aplicando un método mecánico (hemoclips o OTSC) o térmico bipolar, más IBP intravenoso.",
                        },
                    },
                    {
                        "titulo": "Endoscopía alta intervencionista: cuerpos extraños, dilatación, prótesis y PEG",
                        "rotulos": [
                            "Cuerpos extraños urgentes",
                            "Dilatación de estenosis",
                            "Prótesis autoexpandibles",
                            "Gastrostomía (PEG)",
                        ],
                        "puntos": [
                            "Requieren extracción endoscópica emergente (<2–6 horas) las pilas de botón alojadas en el esófago (causan necrosis cáustica y fístula en pocas horas), los objetos punzocortantes esofágicos y la impactación alimentaria con obstrucción esofágica completa e imposibilidad de deglutir saliva. Los punzocortantes, imanes múltiples o cuerpos mayores de 6 cm en estómago ameritan extracción urgente (<24 horas) usando capuchón protector o sobretubo para proteger la mucosa faringoesofágica.",
                            "Las estenosis benignas esofágicas (pépticas, anastomóticas, posradioterapia) o pilóricas se tratan con dilatación mediante bujías guiadas por alambre (Savary-Gilliard) o balones hidrostáticos a través del canal de trabajo (TTS). Para minimizar el riesgo de perforación en estenosis fibrosas se respeta clásicamente la 'regla de los tres': no incrementar más de tres diámetros consecutivos (3 mm) por sesión desde la primera resistencia, programando sesiones seriadas espaciadas cada 1 a 2 semanas.",
                            "Las prótesis metálicas autoexpandibles (SEMS) desempeñan funciones clave en cirugía digestiva: prótesis no cubiertas o parcialmente cubiertas para paliación de disfagia u obstrucción maligna pilórica, y prótesis totalmente cubiertas retirables (4–6 semanas) para sellar fugas anastomóticas esofágicas o fístulas tras cirugía bariátrica, controlando siempre la migración protésica y el drenaje externo simultáneo de las colecciones perianastomóticas.",
                            "La gastrostomía endoscópica percutánea (PEG, técnica pull de Ponsky-Gauderer) se indica cuando se anticipa soporte enteral >4 semanas con tracto gastrointestinal funcional, exigiendo profilaxis antibiótica de dosis única (cefazolina IV 30–60 min antes), transiluminación abdominal nítida e indentación digital clara. Sus contraindicaciones absolutas incluyen obstrucción faringoesofágica infranqueable, coagulopatía grave no corregida, ascitis tensa masiva, sepsis abdominal activa e interposición colónica o hepática.",
                        ],
                    },
                    {
                        "titulo": "Colonoscopía diagnóstica y terapéutica en la práctica quirúrgica",
                        "rotulos": [
                            "Tamizaje y calidad",
                            "Polipectomía segura",
                            "Vólvulo y síndrome Ogilvie",
                            "Anastomosis y fugas",
                        ],
                        "puntos": [
                            "El tamizaje de cáncer colorrectal (desde los 45 años en población de riesgo promedio) se audita con indicadores objetivos de calidad: intubación cecal >=90–95 %, tiempo de retirada mucosa >=6 minutos, preparación adecuada (escala de Boston >=6) y tasa de detección de adenomas (ADR >=25–30 %). Antes de resecar un cáncer colorrectal electivo se requiere colonoscopía completa para descartar lesiones sincrónicas (3–5 %) y tatuaje con tinta china distal para su localización laparoscópica.",
                            "La técnica de polipectomía se elige según tamaño y morfología (clasificación de París): los pólipos diminutos y pequeños (<=9 mm) deben resecarse con asa fría (cold snare), eliminando perforación térmica, síndrome pospolipectomía y hemorragia diferida. Los pólipos sésiles de 10–20 mm requieren EMR con elevación submucosa y corriente controlada, mientras que los pediculados de tallo grueso (>=10 mm) se benefician de clip o endoloop profiláctico.",
                            "La colonoscopía descompresiva es el tratamiento inicial de elección en el vólvulo de sigmoides sin datos de estrangulación, necrosis mucosa ni peritonitis: permite detorsión bajo visión directa, evaluación de viabilidad y colocación de sonda rectal para programar sigmoidectomía electiva en el mismo internamiento (recurrencia >40–60 %). En el síndrome de Ogilvie refractario a medidas conservadoras y neostigmina con diámetro cecal >10–12 cm, la descompresión con mínima insuflación de CO2 previene la perforación isquémica cecal.",
                            "En cirugía colorrectal moderna, la endoscopía flexible con insuflación de CO2 verifica la hermeticidad anastomótica mediante prueba hidroneumática intraoperatoria y, en el posoperatorio temprano, evalúa directamente isquemia o dehiscencia circunferencial en anastomosis bajas para aplicar terapias preservadoras de órgano como terapia de vacío endoluminal (endo-esponja/EndoVAC) o cierre con clips.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 76 años con vólvulo de sigmoides en radiografía se encuentra normotenso, afebril y sin irritación peritoneal; la colonoscopía descompresiva logra detorsión exitosa con mucosa rosada viable. ¿Basta darle alta definitiva tras retirar la sonda rectal?",
                            "respuesta": "No. La detorsión endoscópica resuelve la urgencia y reduce mortalidad frente a cirugía emergente, pero la recurrencia supera 40–60 %; debe dejarse sonda rectal descompresiva temporal y programar sigmoidectomía electiva (idealmente en el mismo internamiento).",
                        },
                    },
                    {
                        "titulo": "Perforaciones iatrogénicas esofágicas y duodenales: clasificación de Stapfer",
                        "rotulos": [
                            "Reconocimiento temprano",
                            "Perforación esofágica",
                            "Stapfer tipos I a IV",
                            "Manejo en CPRE",
                        ],
                        "puntos": [
                            "El reconocimiento precoz (<12–24 horas) define el pronóstico de toda perforación endoscópica. Sospechar ante dolor desproporcionado, enfisema subcutáneo, taquicardia, fiebre o visión directa de grasa/mesenterio; ante duda clínica, la TC con contraste hidrosoluble supera ampliamente a la radiografía simple para confirmar fuga o aire extraluminal.",
                            "En perforaciones esofágicas iatrogénicas detectadas en <24 horas sin sepsis pleural ni inestabilidad, el cierre endoscópico con clips TTS (<1 cm), clips OTSC (1–2 cm), prótesis cubierta o vacío endoluminal supera 80 % de éxito junto a ayuno, antibióticos IV y drenaje pleural; inestabilidad o mediastinitis avanzada requieren reparación quirúrgica urgente.",
                            "En CPRE, la clasificación de Stapfer divide las perforaciones en cuatro tipos: Tipo I (pared lateral/medial libre duodenal por el endoscopio con fuga intraperitoneal), Tipo II (periampular por esfinterotomía, la más común), Tipo III (vía biliar/pancreática por guía o canastilla) y Tipo IV (retroneumoperitoneo aislado sin fuga real).",
                            "Stapfer tipo I exige cirugía urgente (o cierre OTSC inmediato solo en detección en vivo sin contaminación). Stapfer tipo II en paciente estable sin peritonitis inicia con manejo conservador, prótesis biliar metálica cubierta (FCSEMS), SNG, antibióticos y vigilancia tomográfica, operando ante deterioro séptico. Los tipos III (stent y antibióticos) y IV (observación) rara vez ameritan cirugía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tres horas tras una CPRE con esfinterotomía, una mujer de 62 años presenta dolor dorsal moderado, FC 104 lpm y abdomen blando; la TC muestra retroneumoperitoneo periduodenal sin líquido libre intraperitoneal. ¿Tipo probable de Stapfer y manejo inicial?",
                            "respuesta": "Perforación periampular Stapfer tipo II (o IV si no hay extravasación). Al estar estable sin peritonitis ni colección creciente, corresponde manejo conservador vigilado (ayuno, SNG, antibióticos IV, valorar stent biliar cubierto y TC evolutiva), operando solo ante falla o deterioro séptico.",
                        },
                    },
                    {
                        "titulo": "Algoritmo de manejo en perforación colónica y coordinación endoscopía-cirugía",
                        "rotulos": [
                            "Mecanismos colónicos",
                            "Cierre TTS, OTSC y vacío",
                            "Criterios de cirugía urgente",
                            "Técnica operatoria",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Toma de decisiones según estabilidad hemodinámica y peritonitis: rescate endoscópico frente a laparotomía urgente.",
                        ),
                        "puntos": [
                            "La perforación colónica ocurre en ~0.05 % de colonoscopías diagnósticas (desgarro mecánico antimesentérico en sigmoides fijado) y en 0.1–1 % de terapéuticas (polipectomía, EMR o barotrauma cecal). Emplear CO2 en vez de aire ambiente disminuye dolor y riesgo de neumoperitoneo a tensión por su rápida absorción.",
                            "Las guías ESGE 2020 y WSES respaldan el cierre endoscópico inmediato cuando la perforación se detecta precozmente en colon preparado, paciente estable y sin peritonitis difusa: clips TTS para defectos <10 mm y clips OTSC transmurales para 10–20 mm, seguidos de ayuno, antibióticos IV (BGN + anaerobios), observación intrahospitalaria y notificación inmediata a cirugía.",
                            "En perforaciones rectales extraperitoneales o fugas anastomóticas bajas contenidas, la endo-esponja (EndoVAC) drena la cavidad presacra y evita colostomías definitivas. Por el contrario, peritonitis difusa, inestabilidad hemodinámica, colon no preparado con contaminación fecal, desgarro >2–3 cm no cerrable, neoplasia resecable o deterioro clínico obligan a cirugía urgente.",
                            "En cirugía de rescate, la laparoscopía es preferible en pacientes estables con diagnóstico precoz (<24 h). La técnica se adapta a contaminación y viabilidad: sutura primaria o resección en cuña con engrapadora en desgarros limpios, resección con anastomosis primaria (con o sin ileostomía protectora) en colon enfermo estable, o procedimiento de Hartmann en peritonitis fecal severa o inestabilidad.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación de Stapfer (perforaciones en CPRE) y algoritmo terapéutico",
                    "columnas": ["Tipo Stapfer", "Localización anatómica y mecanismo", "Presentación habitual", "Manejo de elección"],
                    "filas": [
                        ["Tipo I", "Pared lateral o medial libre del duodeno por el duodenoscopio", "Fuga libre intraperitoneal, dolor intenso y peritonitis temprana", "Cirugía urgente (o OTSC inmediato solo si detección en vivo sin contaminación)"],
                        ["Tipo II", "Región periampular por esfinterotomía o precorte", "Retroneumoperitoneo periduodenal; clínica variable", "Estable sin peritonitis: conservador + stent biliar cubierto; operar si falla/sepsis"],
                        ["Tipo III", "Vía biliar distal o conducto pancreático por guía/canastilla", "Pequeña fuga retroperitoneal localizada", "Stent biliar/pancreático + antibióticos IV; rara vez requiere cirugía"],
                        ["Tipo IV", "Retroneumoperitoneo aislado sin lesión parietal verdadera", "Asintomático o molestia leve; sin extravasación en TC", "Observación clínica conservadora breve; no requiere cirugía"],
                    ],
                },
                "banderas_rojas": [
                    "Aplicar adrenalina diluida en monoterapia sobre una úlcera Forrest Ia–IIa sin añadir hemoclip o método térmico definitivo.",
                    "Retrasar la cirugía urgente ante una perforación Stapfer tipo I o perforación colónica con peritonitis difusa, colon sucio o inestabilidad hemodinámica.",
                    "Intentar descompresión colonoscópica en un vólvulo de sigmoides que ya presenta signos peritoneales, choque o acidosis láctica (sospecha de gangrena colónica).",
                    "Suspender de forma indiscriminada la aspirina de prevención secundaria o puentear rutinariamente DOAC con heparina en endoscopías de bajo riesgo.",
                    "Realizar una colonoscopía tras perforación sospechada o posoperatoria usando aire ambiente en vez de CO2, agravando el neumoperitoneo a tensión.",
                    "Omitir la profilaxis antibiótica de dosis única antes de colocar una PEG o antes de la endoscopía en un paciente cirrótico con hemorragia variceal.",
                ],
                "perlas": [
                    "En hemorragia digestiva alta no variceal Forrest Ia–IIa, la terapia dual (adrenalina + hemoclip o térmico) es el estándar; la adrenalina sola nunca es suficiente.",
                    "La aspirina en prevención secundaria se mantiene en casi todas las endoscopías, mientras que los DOAC se suspenden 48–72 horas antes de procedimientos de alto riesgo sin terapia puente.",
                    "En vólvulo de sigmoides no estrangulado, la descompresión endoscópica resuelve la urgencia pero no es definitiva: programa sigmoidectomía electiva por recurrencia >40–60 %.",
                    "Los clips TTS sellan perforaciones endoscópicas limpias <10 mm y los clips OTSC abarcan espesor total en defectos de 10–20 mm, siempre en pacientes estables sin peritonitis.",
                    "Recuerda Stapfer: tipo I (pared libre duodenal) suele ser quirúrgica, tipo II (periampular) inicia conservadora con drenaje biliar si estable, y tipo IV es aire retroperitoneal aislado.",
                    "La insuflación con CO2 en endoscopía terapéutica y evaluación de anastomosis disminuye el dolor, la distensión y el riesgo de neumoperitoneo a tensión.",
                ],
            },
            "guion": {
                "entrada": "Todo cirujano general convive a diario con la sala de endoscopía: desde detener una úlcera sangrante o descomprimir un vólvulo hasta rescatar una perforación iatrogénica a las tres de la mañana. En esta clase dominarás la preparación y antitrombóticos ASGE/ESGE, las indicaciones terapéuticas altas y bajas y el algoritmo exacto de perforaciones.",
                "puentes": [
                    "Comencemos por la seguridad previa al estudio: preparación intestinal óptima, monitoreo de sedación y manejo racional de antiagregantes y anticoagulantes.",
                    "Ahora entremos a la panendoscopía de urgencia para dominar la terapia dual en hemorragia no variceal y el paquete integral en hemorragia variceal.",
                    "Revisemos las cuatro intervenciones altas clave para el cirujano: extracción de cuerpos extraños, dilataciones seguras, prótesis autoexpandibles y PEG.",
                    "Pasemos a la colonoscopía quirúrgica: calidad en tamizaje, polipectomía con asa fría, descompresión de vólvulo/Ogilvie y vigilancia de anastomosis.",
                    "Abordemos ahora las perforaciones esofágicas y duodenales durante CPRE aplicando la clasificación de Stapfer I a IV sin titubeos.",
                    "Cerraremos con el algoritmo práctico de perforación colónica: cuándo sellar con clips TTS/OTSC o endo-esponja y cuándo llevar de inmediato al quirófano.",
                ],
                "cierre": "Cuando el cirujano y el endoscopista hablan el mismo idioma clínico, el manejo de hemorragias, obstrucciones y perforaciones se vuelve más seguro, oportuno y preservador de órganos.",
            },
            "tarjetas": [
                card("En una colonoscopía diagnóstica con toma de biopsias en un paciente con fibrilación auricular anticoagulado con apixabán, ¿debe suspenderse el anticoagulante según ASGE/ESGE?", "No; la colonoscopía diagnóstica con biopsias convencionales es un procedimiento de bajo riesgo hemorrágico y puede realizarse sin suspender antitrombóticos (evitando supraterapéutica)."),
                card("Según guías ASGE/ESGE, ¿cuánto tiempo antes de una polipectomía >1 cm o PEG debe suspenderse un DOAC (apixabán/rivaroxabán) con función renal normal?", "48 horas antes del procedimiento de alto riesgo hemorrágico (hasta 72 h o más en dabigatrán si TFG <50 mL/min), sin necesidad de terapia puente con heparina."),
                card("¿Qué estigmas de la clasificación de Forrest indican hemostasia endoscópica obligatoria en úlcera péptica sangrante?", "Forrest Ia (sangrado arterial pulsátil), Forrest Ib (babeo activo) y Forrest IIa (vaso visible no sangrante); en IIb (coágulo adherido) se irriga y se trata si hay lesión subyacente."),
                card("¿Por qué está proscrita la inyección de adrenalina como monoterapia en la hemorragia digestiva alta no variceal?", "Porque solo produce vasoconstricción temporal y taponamiento breve con elevada tasa de resangrado; debe combinarse siempre con hemoclip mecánico o terapia térmica (terapia dual)."),
                card("¿Cuáles son los tres pilares médicos y endoscópicos inmediatos ante sospecha de hemorragia digestiva variceal en un cirrótico?", "Fármaco vasoactivo esplácnico (terlipresina u octreótido), antibiótico profiláctico IV (ceftriaxona) y ligadura endoscópica con bandas elásticas dentro de las primeras 12 horas."),
                card("¿Qué cuerpos extraños ingeridos exigen extracción endoscópica emergente en menos de 2 a 6 horas?", "Pilas de botón alojadas en el esófago, objetos punzocortantes en el esófago y cualquier cuerpo extraño o bolo alimenticio con obstrucción esofágica completa."),
                card("¿Qué técnica de polipectomía es de elección para pólipos colónicos diminutos y pequeños (<=9 mm) y por qué?", "Resección con asa fría (cold snare), ya que logra resección completa con menor riesgo de perforación térmica, síndrome pospolipectomía y hemorragia diferida."),
                card("¿Qué conducta sigue a una descompresión colonoscópica exitosa de un vólvulo de sigmoides sin signos de necrosis?", "Dejar una sonda rectal descompresiva temporal, corregir electrolitos y programar sigmoidectomía electiva (idealmente en el mismo internamiento) por recurrencia >40–60 %."),
                card("¿Cuál es la diferencia esencial entre una perforación duodenal por CPRE Stapfer tipo I y tipo II?", "Stapfer tipo I afecta la pared duodenal libre por el endoscopio con fuga intraperitoneal (manejo habitualmente quirúrgico); tipo II es periampular por esfinterotomía (inicio conservador + stent si estable)."),
                card("¿Qué caracteriza a una perforación de CPRE clasificada como Stapfer tipo IV y cuál es su tratamiento?", "Presencia aislada de retroneumoperitoneo por insuflación sin fuga real de contraste ni lesión transmural; se maneja con observación conservadora breve sin cirugía."),
                card("En una perforación colónica iatrogénica limpia detectada de inmediato en paciente estable sin peritonitis, ¿cómo eliges entre clip TTS y clip OTSC?", "Clips a través del endoscopio (TTS) para defectos pequeños <10 mm, y clips sobre el endoscopio (OTSC) de cierre transmural para defectos de 10 a 20 mm."),
                card("¿Qué cuatro escenarios clínicos obligan a cirugía urgente tras una perforación colónica endoscópica?", "Peritonitis difusa, inestabilidad hemodinámica, colon mal preparado con contaminación fecal libre o defecto mecánico amplio (>2–3 cm) no cerrable endoscópicamente."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 69 años con antecedente de infarto agudo de miocardio hace 3 años en monoterapia con aspirina 100 mg/día requiere colonoscopía con probable polipectomía de un pólipo de 15 mm. Según guías ASGE/ESGE, ¿cuál es el manejo correcto de la aspirina?",
                    [
                        "Suspender la aspirina 10 días antes y administrar enoxaparina puente",
                        "Continuar la aspirina sin interrupción porque el riesgo trombótico supera el ligero riesgo hemorrágico en polipectomía estándar",
                        "Suspender la aspirina 7 días antes y cambiarla a clopidogrel",
                        "Rechazar la polipectomía y realizar colectomía laparoscópica directa",
                    ],
                    1,
                    "Las guías ASGE y ESGE/BSG recomiendan continuar la aspirina de prevención secundaria en prácticamente todos los procedimientos endoscópicos, incluida la polipectomía estándar.",
                ),
                preg(
                    "Una paciente de 64 años con cirrosis Child-Pugh B ingresa por hematemesis franca con PA 98/62 mmHg y Hb 7.6 g/dL. Además de asegurar vía aérea y accesos venosos, ¿qué esquema farmacológico e intervención endoscópica están indicados?",
                    [
                        "Transfundir hasta Hb >11 g/dL, indicar aspirina y programar endoscopía en 72 horas",
                        "Administrar únicamente IBP oral y diferir la endoscopía hasta que cese el sangrado por completo",
                        "Iniciar terlipresina u octreótido, ceftriaxona IV, estrategia transfusional restrictiva (Hb 7–8 g/dL) y ligadura endoscópica con bandas en <12 horas",
                        "Realizar escleroterapia urgente con adrenalina sola sin antibióticos ni vasoactivos",
                    ],
                    2,
                    "El manejo estándar de la hemorragia variceal combina transfusión restrictiva, vasoactivo esplácnico, antibiótico profiláctico (ceftriaxona) y ligadura con bandas en <12 horas.",
                ),
                preg(
                    "Un niño de 4 años acude a urgencias 90 minutos después de ingerir una pila de botón de litio; la radiografía muestra el objeto en el tercio medio del esófago con signo del doble halo. ¿Cuál es la ventana de tiempo correcta para la panendoscopía de extracción?",
                    [
                        "Extracción endoscópica emergente inmediata (<2 horas) por alto riesgo de necrosis cáustica y fístula traqueoesofágica o aortoesofágica",
                        "Observación domiciliaria con radiografías semanales hasta que pase al estómago",
                        "Endoscopía electiva en 48 horas tras administrar laxantes osmóticos",
                        "Inducción farmacológica del vómito en urgencias",
                    ],
                    0,
                    "Las pilas de botón enclavadas en el esófago generan lesión eléctrica y necrosis alcalina transmural en menos de 2–4 horas, constituyendo una emergencia endoscópica absoluta.",
                ),
                preg(
                    "Varón de 74 años institucionalizado acude por distensión abdominal masiva y constipación; la radiografía y TC muestran signo del grano de café compatible con vólvulo de sigmoides. Está normotenso, afebril, lactato 1.1 mmol/L y abdomen timpanizado sin irritación peritoneal. ¿Cuál es el manejo de elección?",
                    [
                        "Laparotomía inmediata con colostomía de Hartmann sin intentar descompresión previa",
                        "Administración de neostigmina IV como única medida definitiva",
                        "Enema baritado a alta presión en sala de rayos X",
                        "Colonoscopía descompresiva urgente para detorsión y evaluación mucosa, colocación de sonda rectal y sigmoidectomía electiva posterior",
                    ],
                    3,
                    "Sin signos de estrangulación ni peritonitis, la detorsión endoscópica convierte la urgencia en cirugía electiva segura, reduciendo la mortalidad frente a la cirugía emergente.",
                ),
                preg(
                    "Durante una CPRE por ictericia obstructiva, al maniobrar el duodenoscopio en un duodeno estenosado se visualiza una laceración de 2 cm en la pared lateral duodenal con salida libre hacia cavidad peritoneal. ¿Qué clasificación de Stapfer corresponde y cuál es la conducta prioritaria?",
                    [
                        "Stapfer tipo I; requiere aviso quirúrgico inmediato para reparación operatoria urgente (salvo cierre OTSC inmediato en centro experto sin contaminación)",
                        "Stapfer tipo IV; basta observación domiciliaria de 12 horas sin antibióticos",
                        "Stapfer tipo III; únicamente colocar sonda nasogástrica y dar de alta al día siguiente",
                        "Stapfer tipo II; contraindicación absoluta de cualquier valoración quirúrgica",
                    ],
                    0,
                    "Las lesiones de la pared duodenal libre producidas por el endoscopio son Stapfer tipo I y conllevan fuga intraperitoneal masiva, por lo que exigen reparación urgente.",
                ),
                preg(
                    "Durante una colonoscopía electiva con excelente preparación (Boston 9/9) e insuflación con CO2, tras la resección mucosa de un pólipo sésil de 14 mm en colon ascendente se observa inmediatamente una perforación puntiforme de 6 mm sin contaminación fecal. La paciente está estable y asintomática. ¿Cuál es la mejor conducta inmediata?",
                    [
                        "Retirar el colonoscopio sin intervenir y esperar 48 horas para ver si desarrolla peritonitis",
                        "Cerrar de inmediato el defecto con clips endoscópicos TTS, indicar ayuno, antibióticos IV, hospitalización para vigilancia estrecha y notificación inmediata a cirugía",
                        "Insuflar aire ambiente a alta presión para comprobar si el defecto se agranda",
                        "Convertir obligatoriamente a hemicolectomía derecha abierta de urgencia en todos los casos",
                    ],
                    1,
                    "Un defecto limpio <10 mm reconocido en tiempo real en colon bien preparado y paciente estable tiene >85–90 % de éxito mediante cierre inmediato con clips TTS y vigilancia quirúrgica estrecha.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones representa una contraindicación absoluta para la colocación de una gastrostomía endoscópica percutánea (PEG) convencional?",
                    [
                        "Antecedente de evento vascular cerebral con disfagia severa >6 semanas",
                        "Cáncer de orofaringe permeable al paso del endoscopio que recibirá quimiorradioterapia",
                        "Obstrucción faringoesofágica infranqueable, ascitis tensa masiva o interposición colónica sin ventana de transiluminación",
                        "Necesidad anticipada de soporte enteral durante 3 meses con tracto distal sano",
                    ],
                    2,
                    "La imposibilidad de pasar el endoscopio, la ascitis masiva (riesgo de fuga/peritonitis) y la ausencia de ventana segura por interposición colónica contraindican la PEG clásica.",
                ),
                preg(
                    "En el posoperatorio temprano de una resección anterior baja de recto con anastomosis colorrectal, un paciente estable sin peritonitis difusa presenta una fuga anastomótica posterior contenida con cavidad presacra de 4 cm. ¿Qué recurso endoscópico preservador de órgano puede utilizarse?",
                    [
                        "Inyección de adrenalina diluida en los bordes anastomóticos",
                        "Dilatación neumática repetida de la zona de fuga",
                        "Extracción endoscópica de las grapas metálicas sin drenaje",
                        "Terapia de vacío endoluminal (endo-esponja/EndoVAC) con recambios periódicos para drenaje continuo y granulación",
                    ],
                    3,
                    "La endo-esponja (EndoVAC) ofrece drenaje continuo intraluminal, controla la sepsis presacra y logra altas tasas de cierre en fugas rectales contenidas de pacientes estables.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta quirúrgica en sala de endoscopía: hemorragia y perforación",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te solicitan valorar a un varón de 67 años con fibrilación auricular (CHA2DS2-VASc 4, TFG 78 mL/min) que toma apixabán 5 mg cada 12 h y requiere resección endoscópica de un pólipo sésil colónico de 18 mm. ¿Cómo coordinas el manejo del anticoagulante según guías ASGE/ESGE?",
                        "opciones": [
                            {"t": "Suspender apixabán 48 horas antes del procedimiento sin terapia puente con heparina y reiniciarlo 24–48 horas después tras confirmar hemostasia", "ok": True, "ir": "n2", "fb": "Correcto: una EMR de 18 mm es procedimiento de alto riesgo; con función renal normal bastan 48 h de suspensión de apixabán y NO se requiere puente con HBPM."},
                            {"t": "Mantener apixabán el mismo día de la resección mucosa para evitar trombosis", "ok": False, "ir": "n1", "fb": "Alto riesgo de hemorragia grave pospolipectomía en un procedimiento clasificado como de alto riesgo hemorrágico."},
                            {"t": "Suspender apixabán 10 días antes e iniciar heparina no fraccionada en infusión intravenosa", "ok": False, "ir": "n1", "fb": "Innecesario y riesgoso: el puente con heparina en usuarios de DOAC triplica las hemorragias sin reducir eventos embólicos."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la colonoscopía (preparación excelente Boston 9/9, insuflación con CO2), tras completar la EMR en colon transverso se observa una perforación limpia de 12 mm (signo de la diana) sin contaminación fecal. El paciente permanece hemodinámicamente estable. ¿Qué estrategia acuerdas con el endoscopista?",
                        "opciones": [
                            {"t": "Abortar sin cerrar y observar en casa con antibióticos orales", "ok": False, "ir": "n2", "fb": "Dejar abierta una perforación de 12 mm conduce casi invariablemente a peritonitis fecal tardía y cirugía de alta morbilidad."},
                            {"t": "Cierre endoscópico inmediato de espesor total con clip OTSC, ayuno, antibióticos IV (BGN + anaerobios) y vigilancia intrahospitalaria estrecha por cirugía", "ok": True, "ir": "n3", "fb": "Decisión excelente según guías ESGE/WSES: defecto de 10–20 mm limpio y reconocido en vivo en paciente estable es candidato ideal a clip OTSC."},
                            {"t": "Llevar directamente a colectomía subtotal abierta con ileostomía terminal sin intentar cierre", "ok": False, "ir": "n2", "fb": "Sobretratamiento en un paciente estable con colon perfectamente preparado y defecto cerrable en tiempo real."},
                        ],
                    },
                    "n3": {
                        "texto": "Dieciocho horas después, pese al intento de cierre y antibióticos IV, el paciente desarrolla fiebre de 38.7 °C, taquicardia de 122 lpm, PA 92/58 mmHg y abdomen en madera con rebote difuso. La TC muestra abundante líquido libre y neumoperitoneo creciente. ¿Cuál es tu decisión inmediata?",
                        "opciones": [
                            {"t": "Repetir colonoscopía con aire ambiente para colocar más clips sobre el colon inflamado", "ok": False, "ir": "n3", "fb": "Contraindicado: la peritonitis difusa y el choque descartan rescate endoscópico y el aire agravaría la inestabilidad."},
                            {"t": "Cambiar únicamente el antibiótico a carbapenémico y revalorar en 24 horas", "ok": False, "ir": "n3", "fb": "Retrasar el control quirúrgico del foco ante peritonitis difusa e inestabilidad dispara la mortalidad."},
                            {"t": "Reanimación inmediata y cirugía urgente (laparoscopía o laparotomía según estabilidad) para lavado peritoneal y cierre primario o resección segmentaria según viabilidad tisular", "ok": True, "ir": "fin", "fb": "Manejo impecable: reconociste a tiempo la falla del cierre endoscópico y activaste control quirúrgico urgente del foco."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso concluido con criterio quirúrgico-endoscópico integral: aplicaste guías ASGE/ESGE de antitrombóticos, seleccionaste rescate OTSC inicial y convertiste a cirugía urgente en el momento exacto del fracaso.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESGE / BSG — Endoscopy in Patients on Antiplatelet or Anticoagulant Therapy: 2021 Update (Veitch AM et al., Endoscopy)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34359080/"},
                {"nombre": "ESGE — Endoscopic Diagnosis and Management of Nonvariceal Upper Gastrointestinal Hemorrhage: 2021 Update (Gralnek IM et al.)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33567467/"},
                {"nombre": "ESGE — Position Statement: Diagnosis and Management of Iatrogenic Endoscopic Perforations: 2020 Update (Paspatis GA et al.)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32781470/"},
                {"nombre": "WSES — Guidelines for the Management of Iatrogenic Colonoscopy Perforation (de'Angelis N et al., World J Emerg Surg)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29416554/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b7-infeccion-intraabdominal-complicada",
            "numero": 3,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Infección intraabdominal complicada",
            "subtitulo": "Peritonitis primaria, secundaria y terciaria, control de foco oportuno, esquemas empíricos SIS/WSES, duración STOP-IT y candidiasis intraabdominal invasiva",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Clasificación de peritonitis, control de foco <6-12 h, antibióticos SIS/WSES, curso corto STOP-IT de 4 días y candidiasis invasiva",
            "preguntaInicial": "Un paciente de 65 años en su sexto día posoperatorio de gastrectomía presenta fuga anastomótica con choque séptico abdominal tras haber recibido piperacilina-tazobactam: ¿cómo clasificas esta infección intraabdominal, en qué ventana ejecutas el control de foco, qué esquema antibacteriano y antifúngico empírico eliges y cuánto tiempo lo mantienes tras controlar el foco?",
            "resumen": {
                "intro": "La infección intraabdominal complicada (cIAI) —aquella que rebasa la víscera hueca generando absceso o peritonitis difusa— es la segunda causa de sepsis en UCI y exige liderazgo quirúrgico decisivo. Su supervivencia depende de cuatro pilares secuenciales: clasificar la peritonitis, ejecutar control anatómico oportuno del foco, seleccionar antimicrobianos empíricos (y antifúngicos si corresponde) con cultivos profundos y desescalada, y aplicar cursos cortos basados en evidencia como el estudio STOP-IT.",
                "secciones": [
                    {
                        "titulo": "Clasificación de la peritonitis: primaria, secundaria y terciaria",
                        "rotulos": [
                            "Peritonitis primaria",
                            "Secundaria comunitaria",
                            "Asociada a cuidados salud",
                            "Peritonitis terciaria",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b7-svg-infeccion-intraabdominal",
                            "Esquema operativo de infección intraabdominal complicada: clasificación, control de foco, STOP-IT y Candida.",
                        ),
                        "puntos": [
                            "La peritonitis primaria (o espontánea) ocurre sin pérdida de integridad visceral en cirrosis con ascitis o diálisis peritoneal. Es característicamente monomicrobiana (Escherichia coli, Klebsiella o Streptococcus pneumoniae en ascitis; Staphylococcus en catéter de diálisis), se diagnostica con >=250 polimorfonucleares/µL en líquido ascítico y su tratamiento es médico (cefotaxima o ceftriaxona más albúmina IV), evitando laparotomías perjudiciales en el paciente cirrótico.",
                            "La peritonitis secundaria representa más del 80 % de las cIAI quirúrgicas y deriva de perforación visceral, isquemia mesentérica, dehiscencia anastomótica o trauma; es polimicrobiana (bacilos Gram negativos entéricos y anaerobios estrictos como Bacteroides fragilis). La variante adquirida en la comunidad afecta a pacientes sin hospitalización ni antibióticos recientes, permitiendo esquemas antimicrobianos de espectro más acotado cuando la gravedad es leve a moderada.",
                            "La peritonitis secundaria asociada a cuidados de la salud (HA-IAI) aparece en pacientes posoperados (fugas anastomóticas), hospitalizados >=48 horas, institucionalizados o expuestos previamente a antibióticos de amplio espectro o inmunosupresión. Presenta una ecología microbiológica agresiva con elevada prevalencia de enterobacterias productoras de betalactamasas de espectro extendido (BLEE), Pseudomonas aeruginosa, Enterococcus spp., MRSA y especies de Candida, exigiendo cobertura inicial ampliada y cultivos profundos.",
                            "La peritonitis terciaria se define como infección intraabdominal persistente o recurrente más de 48 horas tras un control quirúrgico inicial aparentemente adecuado de una peritonitis secundaria, afectando sobre todo a pacientes críticos inmunoparalizados en UCI. Conlleva mortalidad superior al 40–60 % y flora oportunista multirresistente (Enterococcus, estafilococo coagulasa negativo, Pseudomonas, Acinetobacter y Candida), requiriendo búsqueda exhaustiva de focos ocultos y terapia dirigida.",
                        ],
                    },
                    {
                        "titulo": "Control de foco oportuno: tiempos críticos, técnicas y relaparotomía",
                        "rotulos": [
                            "Ventana <6–12 horas",
                            "Resección vs. cierre",
                            "Drenaje percutáneo",
                            "Relaparotomía a demanda",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Impacto del retraso en el control del foco sobre el daño endotelial, la cascada séptica y la disfunción orgánica.",
                        ),
                        "puntos": [
                            "Ningún antibiótico de amplio espectro sustituye al control mecánico del foco infeccioso: cada hora de retraso incrementa linealmente la mortalidad hospitalaria. Las guías Surviving Sepsis, SIS y WSES recomiendan ejecutar control del foco de inmediato tras estabilización inicial (<6 horas) en choque séptico y en menos de 6 a 12 horas en sepsis sin choque, sin retrasar el quirófano esperando normalizar el lactato antes de eliminar la fuga contaminante.",
                            "Las maniobras operatorias de control de foco detienen la contaminación continua (cierre con parche de epiplón en úlcera perforada, resección del segmento perforado/necrótico con anastomosis primaria en pacientes estables o derivación/procedimiento de Hartmann en inestables), evacuan el inóculo purulento mediante desbridamiento y lavado dirigido sin traumatizar serosas, y aplican cirugía de control de daños ante tríada letal.",
                            "En colecciones o abscesos intraabdominales bien delimitados (>=3–4 cm), con ventana segura y sin peritonitis difusa ni choque séptico refractario, el drenaje percutáneo guiado por tomografía o ultrasonido constituye la primera línea porque logra >80 % de éxito con mucho menor trauma fisiológico que una reexploración quirúrgica; los abscesos pequeños (<3 cm) suelen resolverse con antibióticos y estrecha vigilancia imagenológica.",
                            "Tras una laparotomía por peritonitis secundaria grave, el ensayo aleatorizado RELAP demostró que la estrategia de relaparotomía 'a demanda' (reintervenir únicamente ante deterioro clínico, ausencia de mejoría a las 48 horas o hallazgo en TC) supera a la relaparotomía programada rutinaria al reducir reoperaciones negativas, días de UCI y costos sin elevar mortalidad. El abdomen abierto con presión negativa se reserva a control de daños o síndrome compartimental.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 70 años presenta peritonitis fecal por diverticulitis perforada, PA 78/46 mmHg con norepinefrina creciente y lactato 5.4 mmol/L. Se sugiere esperar 12 h en UCI para normalizar el lactato antes de operar. ¿Qué decides?",
                            "respuesta": "Rechaza la demora: en choque séptico abdominal el lactato no bajará mientras exista fuga fecal activa. Inicia reanimación y antibióticos en la primera hora y realiza control quirúrgico inmediato (<6 h) con resección y Hartmann o control de daños.",
                        },
                    },
                    {
                        "titulo": "Selección de esquemas antimicrobianos empíricos según guías SIS y WSES",
                        "rotulos": [
                            "Comunitaria leve-moderada",
                            "Alto riesgo y HA-IAI",
                            "Cobertura BLEE/Pseudomonas",
                            "Enterococo y MRSA",
                        ],
                        "puntos": [
                            "Toda infección intraabdominal complicada exige cobertura frente a bacilos Gram negativos entéricos y anaerobios obligados (especialmente Bacteroides fragilis). En cIAI adquirida en la comunidad de gravedad leve a moderada sin riesgo de resistencia, las guías SIS/WSES recomiendan ceftriaxona o cefotaxima más metronidazol, o ertapenem en monoterapia; se desaconsejan ampicilina-sulbactam y fluoroquinolonas donde la resistencia local de E. coli supere el 10–20 %.",
                            "Se estratifican como pacientes de alto riesgo aquellos con choque séptico, edad avanzada, APACHE II >=10–15, desnutrición severa, inmunosupresión, control tardío del foco o cualquier infección asociada a cuidados de la salud (HA-IAI). En este grupo es obligatoria cobertura antipseudomónica empírica desde la primera dosis: piperacilina-tazobactam, cefepime más metronidazol o un carbapenémico antipseudomónico (meropenem o imipenem-cilastatina).",
                            "Cuando existe alto riesgo de enterobacterias productoras de BLEE (hospitalización previa, uso de cefalosporinas de tercera generación o fluoroquinolonas en los últimos 90 días, colonización conocida o alta prevalencia local), los carbapenémicos representan la opción más confiable en pacientes graves; ante sospecha o brote de carbapenemasas se utilizan combinaciones como ceftazidima-avibactam más metronidazol coordinadas con infectología.",
                            "La cobertura empírica anti-enterocócica no es rutinaria en cIAI comunitaria leve, pero sí obligada en choque séptico, HA-IAI/peritonitis posoperatoria, exposición previa a cefalosporinas, válvulas cardiacas protésicas o inmunocompromiso (piperacilina-tazobactam o imipenem cubren E. faecalis; añadir vancomicina o linezolid si existe sospecha de E. faecium resistente). La vancomicina anti-MRSA empírica se reserva a portadores conocidos o HA-IAI grave en áreas de alta incidencia.",
                        ],
                    },
                    {
                        "titulo": "Toma adecuada de cultivos intraoperatorios, farmacocinética y desescalada",
                        "rotulos": [
                            "Cuándo cultivar",
                            "Técnica de muestreo",
                            "Optimización PK/PD",
                            "Desescalada a 48–72 h",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Integración del manejo en sepsis intraabdominal: cultivos dirigidos, desescalada temprana y soporte orgánico.",
                        ),
                        "puntos": [
                            "Las guías SIS/WSES no recomiendan cultivos peritoneales rutinarios en apendicitis comunitaria no complicada de bajo riesgo porque rara vez cambian la terapéutica. En cambio, tomar cultivos profundos es estrictamente obligatorio en toda infección asociada a cuidados de la salud, peritonitis posoperatoria, choque séptico, pacientes inmunocomprometidos, falla terapéutica previa o sospecha de enterobacterias BLEE, Pseudomonas o levaduras.",
                            "La técnica microbiológica correcta consiste en aspirar al menos 1 a 2 mL de líquido purulento profundo o recolectar tejido/pared de absceso directamente en jeringa estéril sin aire (o inocular frascos de hemocultivo aerobio y anaerobio) para recuperar anaerobios fastidiosos. Nunca deben enviarse hisopos secos superficiales ni líquido estancado de bolsas o tubos de drenaje crónicos colonizados por flora cutánea.",
                            "En el paciente quirúrgico séptico con tercer espacio masivo, hipoalbuminemia o hiperfiltración renal (augmented renal clearance), optimizar la farmacocinética/farmacodinamia (PK/PD) exige administrar siempre dosis plenas de carga inicial (independiente de la función renal el primer día) y preferir infusiones prolongadas de betalactámicos (3–4 horas en meropenem o piperacilina-tazobactam) para maximizar fT>MIC.",
                            "Entre las 48 y 72 horas es responsabilidad activa del cirujano revisar cultivos, antibiograma y evolución clínica para ejecutar la desescalada antimicrobiana: suspender agentes empíricos no confirmados (vancomicina, carbapenémicos o antifúngicos innecesarios) y estrechar al espectro eficaz mínimo, reduciendo toxicidad renal, presión selectiva nosocomial e infección por Clostridioides difficile.",
                        ],
                    },
                    {
                        "titulo": "Duración acortada de antibióticos tras control de foco: estudio STOP-IT",
                        "rotulos": [
                            "Evidencia STOP-IT (4 días)",
                            "Escenario crítico (DURAPOP)",
                            "Cuándo NO prolongar",
                            "Falla terapéutica y TC",
                        ],
                        "puntos": [
                            "El ensayo clínico multicéntrico aleatorizado STOP-IT (Sawyer et al., NEJM 2015) transformó el manejo mundial al demostrar que un curso fijo de 4 días (4 ± 1 días) tras control adecuado del foco ofrece tasas idénticas de ISQ, recurrencia y mortalidad que prolongar antibióticos hasta 2 días después de normalizar fiebre y leucocitosis (mediana 8 días), reduciendo a la mitad la exposición antimicrobiana.",
                            "Cuando existe contaminación mínima sin infección establecida —perforación gástrica o yeyunal traumática reparada en <12 horas, apendicitis aguda no perforada o colecistitis no gangrenosa— bastan <=24 horas o solo profilaxis perioperatoria. Por su parte, en posoperados críticamente enfermos de UCI con peritonitis grave, el ensayo francés DURAPOP confirmó que 8 días son no inferiores a 15 días.",
                            "Aplicar STOP-IT exige dos condiciones: haber logrado un control anatómico efectivo del foco y evaluar críticamente la evolución clínica al cuarto día. Prolongar antibióticos por simple leucocitosis leve o febrícula residual en un paciente clínicamente recuperado no previene recurrencias y favorece candidiasis invasiva y selección de cepas multirresistentes.",
                            "En contraste, si al día 4–5 persisten fiebre sostenida, leucocitosis ascendente, íleo o disfunción orgánica, NO se deben extender ni rotar antibióticos a ciegas: debe sospecharse foco residual no controlado (absceso, fuga anastomótica, isquemia intestinal) o infección extraabdominal y solicitar de inmediato una tomografía computarizada abdominopélvica con contraste.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 46 años operada con cierre exitoso de úlcera duodenal perforada (18 h de evolución) completa el día 4 de ceftriaxona + metronidazol afebril y tolerando dieta, con leucocitos de 12,400/µL sin bandas. ¿Conducta según STOP-IT?",
                            "respuesta": "Suspender los antibióticos al completar 4 días fijos tras el control adecuado del foco. Una leucocitosis leve aislada con franca mejoría clínica no justifica prolongar la terapia; solo un deterioro clínico indicaría TC para buscar foco residual.",
                        },
                    },
                    {
                        "titulo": "Factores de riesgo y manejo de la candidiasis intraabdominal invasiva",
                        "rotulos": [
                            "Factores de alto riesgo",
                            "Puntaje de Candida",
                            "Equinocandinas empíricas",
                            "Desescalada y duración",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Decisiones urgentes en choque séptico abdominal refractario: control de foco y terapia antifúngica empírica con equinocandina.",
                        ),
                        "puntos": [
                            "La candidiasis intraabdominal invasiva conlleva una mortalidad cruda del 30 al 50 % en UCI. Sus principales factores quirúrgicos de riesgo son la perforación del tracto digestivo superior (esófago, estómago o duodeno) recurrente o >24 horas, la fuga anastomótica posoperatoria, la pancreatitis necrotizante infectada, el uso previo de antibióticos de amplio espectro, la nutrición parenteral total y el choque séptico.",
                            "Dado que los hemocultivos tienen sensibilidad inferior al 20 % en candidiasis peritoneal aislada, el puntaje de Candida de León et al. (sepsis grave/choque = 2 pts, cirugía = 1, NPT = 1, colonización multifocal = 1) permite estratificar riesgo temprano: un puntaje >=3 señala alto riesgo (y <3 aporta alto valor predictivo negativo). El (1,3)-beta-D-glucano sérico apoya el diagnóstico sin sustituir el cultivo profundo.",
                            "Las guías IDSA y WSES descartan antifúngicos empíricos en cIAI comunitaria leve, pero los indican de inmediato en choque séptico con alto riesgo fúngico (fuga anastomótica, perforación alta recurrente o puntaje >=3). La primera línea empírica es una equinocandina (caspofungina, micafungina o anidulafungina) por su potente actividad fungicida y cobertura frente a Candida glabrata y Candida krusei resistentes a azoles.",
                            "Con cultivos profundos intraoperatorios estériles (nunca de drenajes colocados >24–48 h antes), se desescala a fluconazol únicamente si se confirma Candida albicans sensible en un paciente hemodinámicamente estable. Si los cultivos y biomarcadores resultan negativos a los 4–5 días con buena evolución, se suspende el antifúngico empírico; en infección confirmada con foco controlado suele completarse un curso de 10 a 14 días.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente crítico en UCI con choque séptico por fuga gastroentérica tras gastrectomía recibe NPT y presenta colonización por Candida en orina y tráquea. ¿Cuál es su puntaje de Candida y qué antifúngico empírico eliges?",
                            "respuesta": "Suma 5/5 puntos en el puntaje de Candida (sepsis grave 2 + cirugía 1 + NPT 1 + colonización multifocal 1). Ante choque séptico y fuga digestiva alta, inicia una equinocandina IV empírica (micafungina, caspofungina o anidulafungina) y toma cultivo profundo en el control de foco.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de terapia empírica y duración en infección intraabdominal complicada",
                    "columnas": ["Escenario clínico (cIAI)", "Patógenos clave a cubrir", "Esquema empírico sugerido (SIS/WSES)", "Duración tras control de foco"],
                    "filas": [
                        ["Comunitaria leve-moderada", "Enterobacterias comunitarias + B. fragilis", "Ceftriaxona + metronidazol (o ertapenem)", "4 días fijos (STOP-IT)"],
                        ["Comunitaria grave / choque", "BGN, anaerobios, Pseudomonas y enterococo", "Piperacilina-tazobactam, cefepime + metro o meropenem", "4 días (hasta 8 d en UCI grave / DURAPOP)"],
                        ["Asociada a cuidados salud (HA-IAI)", "BLEE, Pseudomonas, enterococo, +/- MRSA", "Meropenem/imipenem (o pip-tazo) +/- vancomicina", "Desescalar 48–72 h; 4–8 d si foco controlado"],
                        ["Riesgo alto de Candida / fuga alta", "Candida albicans, C. glabrata, C. krusei", "Añadir equinocandina (mica/caspo/anidulafungina)", "Suspender si cultivo negativo; 10–14 d si positiva"],
                    ],
                },
                "banderas_rojas": [
                    "Diferir el control quirúrgico del foco en un paciente con choque séptico abdominal esperando normalizar completamente el lactato o la acidosis en UCI.",
                    "Enviar hisopos superficiales o líquido estancado de drenajes abdominales crónicos (>48 h) como cultivo diagnóstico de peritonitis o candidiasis.",
                    "Prolongar antibióticos de amplio espectro durante 14 días tras control adecuado del foco en lugar de aplicar el curso de 4 días de STOP-IT o investigar un foco residual.",
                    "Usar fluconazol empírico en lugar de una equinocandina en un paciente crítico con choque séptico y sospecha de candidiasis intraabdominal invasiva.",
                    "Omitir la cobertura frente a enterobacterias BLEE, Pseudomonas y enterococo en una peritonitis posoperatoria por fuga anastomótica tras exposición antibiótica previa.",
                    "Someter a laparotomía exploradora innecesaria a un paciente cirrótico con peritonitis bacteriana espontánea primaria sin perforación visceral.",
                ],
                "perlas": [
                    "En choque séptico abdominal, el control mecánico del foco en <6 horas es tan decisivo para la supervivencia como administrar el antibiótico correcto en la primera hora.",
                    "La estrategia de relaparotomía a demanda supera a la relaparotomía programada rutinaria al evitar operaciones innecesarias y disminuir estancia en UCI.",
                    "Según el ensayo STOP-IT, 4 días fijos de antibióticos tras un control adecuado del foco igualan la eficacia de cursos prolongados y reducen resistencias.",
                    "Para desescalar con seguridad a las 48–72 h, toma siempre >=1–2 mL de líquido purulento o tejido profundo en jeringa o frasco de hemocultivo en toda HA-IAI.",
                    "Un puntaje de Candida >=3 (sepsis grave 2 pts, cirugía 1, NPT 1, colonización multifocal 1) orienta el inicio empírico de equinocandina en el paciente quirúrgico crítico.",
                    "Si al día 4–5 persisten fiebre y leucocitosis pese a antibióticos adecuados, pide una TC abdominopélvica para buscar fuga o absceso no drenado en vez de prolongar antibióticos.",
                ],
            },
            "guion": {
                "entrada": "La infección intraabdominal complicada es el campo de batalla cotidiano del residente R2 de cirugía general. Hoy integrarás la clasificación de las peritonitis, la urgencia real del control de foco, los esquemas empíricos SIS/WSES, el cambio de paradigma del estudio STOP-IT y el manejo de la candidiasis intraabdominal invasiva.",
                "puentes": [
                    "Primero diferenciamos claramente la peritonitis primaria, la secundaria comunitaria o nosocomial y la temida peritonitis terciaria del paciente en UCI.",
                    "A continuación fijamos los tiempos y técnicas del control de foco: cuándo operar en menos de seis horas, cuándo drenar percutáneamente y por qué preferir relaparotomía a demanda.",
                    "Revisemos ahora la selección antimicrobiana empírica según riesgo de BLEE, Pseudomonas, enterococo y MRSA siguiendo guías SIS y WSES.",
                    "Pasemos a la técnica correcta de cultivos intraoperatorios, la optimización PK/PD en sepsis y la disciplina de desescalar entre 48 y 72 horas.",
                    "Analicemos la evidencia del estudio STOP-IT y DURAPOP para prescribir cursos cortos seguros y saber actuar cuando el paciente no mejora al cuarto día.",
                    "Cerraremos abordando la candidiasis intraabdominal invasiva: factores de riesgo quirúrgicos, puntaje de Candida y uso empírico de equinocandinas.",
                ],
                "cierre": "Controlar el foco a tiempo, cultivar bien, desescalar con criterio y suspender antibióticos al cuarto día cuando el foco está resuelto define a un cirujano R2 moderno y basado en evidencia.",
            },
            "tarjetas": [
                card("¿Qué hallazgo citológico y etiología definen a la peritonitis bacteriana espontánea (primaria) frente a la secundaria?", "Polimorfonucleares >=250/µL en líquido ascítico sin perforación visceral, típicamente monomicrobiana (E. coli, Klebsiella); se trata médicamente sin laparotomía."),
                card("¿Cómo se define la peritonitis terciaria y qué flora suele predominar en ella?", "Infección intraabdominal persistente o recurrente >48 h tras control quirúrgico aparentemente adecuado en críticos inmunoparalizados; predominan Enterococcus, Pseudomonas, estafilococo coagulasa negativo y Candida."),
                card("¿Cuál es la ventana temporal recomendada para lograr el control quirúrgico del foco en infección intraabdominal con choque séptico?", "Lo antes posible tras estabilización inicial e idealmente en menos de 6 horas (<6–12 horas en cIAI complicada con sepsis sin choque)."),
                card("Según el ensayo RELAP, ¿qué ventaja tiene la relaparotomía 'a demanda' frente a la relaparotomía programada rutinaria en peritonitis secundaria grave?", "Reduce significativamente reoperaciones innecesarias, días de ventilación mecánica, estancia en UCI y costos hospitalarios sin aumentar la mortalidad."),
                card("¿Qué esquema antibiótico empírico recomiendan SIS/WSES para una cIAI adquirida en la comunidad de gravedad leve a moderada?", "Ceftriaxona o cefotaxima más metronidazol (o ertapenem), evitando carbapenémicos antipseudomónicos innecesarios y fluoroquinolonas si resistencia local de E. coli >10–20 %."),
                card("¿En qué pacientes con infección intraabdominal complicada está indicada cobertura empírica frente a Enterococcus spp.?", "En choque séptico, infecciones posoperatorias o asociadas a cuidados de la salud (HA-IAI), exposición previa a cefalosporinas, válvulas protésicas o inmunosupresión."),
                card("¿Cuál es la técnica correcta para tomar cultivos intraoperatorios en una infección intraabdominal de alto riesgo?", "Aspirar >=1–2 mL de líquido purulento o enviar tejido profundo en jeringa estéril sin aire o frascos de hemocultivo aerobio/anaerobio; nunca hisopos secos ni líquido de drenajes crónicos."),
                card("¿Qué demostró el ensayo clínico STOP-IT respecto a la duración de antibióticos en infección intraabdominal complicada?", "Que un curso fijo de 4 días tras lograr control adecuado del foco tiene la misma tasa de ISQ, infección recurrente y mortalidad que prolongarlos hasta resolver fiebre y leucocitosis."),
                card("¿Cuál es la conducta correcta si un paciente con cIAI persiste con fiebre alta y leucocitosis al día 5 pese a antibióticos adecuados?", "NO prolongar antibióticos a ciegas; solicitar tomografía abdominopélvica con contraste para buscar foco residual no controlado (absceso o fuga) y descartar infecciones extraabdominales."),
                card("¿Qué variables integran el puntaje de Candida de León et al. y cuál es su punto de corte de alto riesgo?", "Sepsis grave/choque séptico (2 pts), cirugía (1 pt), nutrición parenteral total (1 pt) y colonización multifocal por Candida (1 pt); un puntaje >=3 indica alto riesgo."),
                card("¿Qué factores quirúrgicos elevan con mayor fuerza el riesgo de candidiasis intraabdominal invasiva?", "Perforación del tracto digestivo superior (esófago/estómago/duodeno) recurrente o tardía (>24 h), fuga anastomótica posoperatoria, pancreatitis necrotizante y choque séptico."),
                card("¿Cuál es el antifúngico empírico de primera línea en choque séptico abdominal con sospecha de candidiasis invasiva y por qué?", "Una equinocandina (caspofungina, micafungina o anidulafungina) por su acción fungicida rápida, seguridad en disfunción renal y actividad frente a C. glabrata y C. krusei resistentes a azoles."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 54 años con cirrosis alcohólica Child C y ascitis presenta fiebre de 38.4 °C y dolor abdominal difuso leve sin aire libre en TC; la paracentesis muestra 640 PMN/µL, proteínas 0.7 g/dL, glucosa 92 mg/dL y tinción de Gram con bacilos Gram negativos únicos. ¿Cuál es el diagnóstico y manejo correcto?",
                    [
                        "Peritonitis primaria (bacteriana espontánea); iniciar cefotaxima o ceftriaxona IV más albúmina sin laparotomía",
                        "Peritonitis secundaria perforativa; laparotomía exploradora inmediata con lavado y colostomía",
                        "Peritonitis terciaria fúngica; iniciar anfotericina B liposomal y abdomen abierto",
                        "Absceso hepático roto; drenaje quirúrgico abierto de urgencia",
                    ],
                    0,
                    "Ascitis con >=250 PMN/µL, flora monomicrobiana y ausencia de perforación definen peritonitis bacteriana espontánea (primaria), cuyo manejo es estrictamente médico.",
                ),
                preg(
                    "Una mujer de 34 años sin comorbilidades ingresa por apendicitis perforada con peritonitis localizada (adquirida en la comunidad, sin choque séptico ni antibióticos previos). Se realiza apendicectomía laparoscópica y lavado exitoso. ¿Cuál es el esquema empírico más racional según guías SIS/WSES?",
                    [
                        "Meropenem + vancomicina + micafungina por 14 días",
                        "Ceftriaxona + metronidazol durante 4 días fijos tras el control adecuado del foco",
                        "Ampicilina sola por 10 días vía oral",
                        "Linezolid + colistina por 7 días",
                    ],
                    1,
                    "En cIAI comunitaria leve-moderada sin riesgo de resistencia, ceftriaxona + metronidazol cubre BGN y anaerobios de forma óptima, y STOP-IT avala 4 días tras control del foco.",
                ),
                preg(
                    "Un varón de 68 años en su día 7 posoperatorio de hemicolectomía izquierda por cáncer (había recibido profilaxis y 3 días de cefotaxima por infección urinaria) presenta fuga anastomótica con choque séptico. ¿Qué esquema antimicrobiano empírico inicial es el más adecuado al activar la cirugía de control de foco?",
                    [
                        "Cefazolina en monoterapia",
                        "Ciprofloxacino oral más metronidazol oral",
                        "Meropenem (o piperacilina-tazobactam según epidemiología BLEE) + vancomicina si riesgo MRSA + valorar equinocandina si alto riesgo fúngico, con cultivos intraoperatorios profundos",
                        "Solo fluconazol intravenoso hasta esperar el reporte del cultivo en 72 horas",
                    ],
                    2,
                    "Es una infección asociada a cuidados de la salud (HA-IAI) en choque séptico tras exposición previa a cefalosporinas, exigiendo cobertura frente a BLEE, Pseudomonas y enterococo más cultivos profundos.",
                ),
                preg(
                    "Durante la reoperación de una peritonitis posoperatoria por fuga anastomótica, el cirujano solicita muestra microbiológica para guiar la desescalada. ¿Cuál es la técnica correcta de muestreo?",
                    [
                        "Pasar un hisopo seco sobre los bordes cutáneos de la herida abierta",
                        "Aspirar 5 mL de líquido acumulado en la bolsa externa de un drenaje Penrose colocado hace 6 días",
                        "Omitir cultivos porque las guías prohíben cultivar cualquier peritonitis secundaria",
                        "Aspirar >=1–2 mL de líquido purulento profundo o tejido del foco en jeringa estéril sin aire (o frascos de hemocultivo aerobio/anaerobio)",
                    ],
                    3,
                    "El aspirado directo de líquido profundo o tejido en frasco de hemocultivo/jeringa maximiza la recuperación real de patógenos y evita la flora contaminante de piel o drenajes crónicos.",
                ),
                preg(
                    "Un paciente de 57 años fue sometido a drenaje percutáneo guiado por TC con evacuación completa de un absceso diverticular de 6 cm (Hinchey II) y recibió 4 días de ceftriaxona + metronidazol. En el día 5 está afebril, sin dolor, tolerando dieta y con gasto mínimo seroso por el catéter. ¿Cuál es la conducta basada en STOP-IT?",
                    [
                        "Suspender la terapia antimicrobiana al haber completado 4 días tras un control adecuado del foco",
                        "Cambiar a antibiótico oral por 14 días adicionales hasta retirar completamente el catéter",
                        "Escalar a meropenem intravenoso durante 10 días para prevenir recurrencia",
                        "Añadir caspofungina profiláctica durante una semana",
                    ],
                    0,
                    "El ensayo STOP-IT incluyó tanto drenaje percutáneo como cirugía y demostró que 4 días fijos tras lograr control efectivo del foco son suficientes y seguros.",
                ),
                preg(
                    "Un varón de 63 años en su día 6 posoperatorio de reparación de úlcera gástrica perforada recibe piperacilina-tazobactam y nutrición parenteral total; reingresa a quirófano por dehiscencia del parche con choque séptico y tiene Candida aislada en orina y aspirado traqueal. Calcula su puntaje de Candida y elige el antifúngico empírico.",
                    [
                        "Puntaje 1; no requiere cobertura antifúngica",
                        "Puntaje 5 (sepsis grave 2 + cirugía 1 + NPT 1 + colonización multifocal 1); iniciar equinocandina empírica (micafungina, caspofungina o anidulafungina)",
                        "Puntaje 3; iniciar fluconazol oral 100 mg/día como única medida",
                        "Puntaje 2; esperar 7 días a que crezcan hemocultivos antes de iniciar antifúngico",
                    ],
                    1,
                    "Cumple todos los criterios del puntaje de Candida (5/5) sumados a perforación digestiva alta recurrente y choque séptico; la primera línea empírica es una equinocandina IV.",
                ),
                preg(
                    "En una paciente de 71 años operada de peritonitis fecal por diverticulitis perforada que evoluciona estable en UCI tras resección de Hartmann y lavado completo, ¿cuál es la estrategia de seguimiento quirúrgico respaldada por la evidencia (ensayo RELAP)?",
                    [
                        "Programar automáticamente reoperaciones cada 48 horas hasta completar tres lavados",
                        "Dejar obligatoriamente el abdomen abierto con bolsa de Bogotá durante dos semanas",
                        "Adoptar una estrategia de relaparotomía 'a demanda' basada en vigilancia clínica, marcadores y TC dirigida ante deterioro o falta de mejoría",
                        "Indicar una segunda laparotomía al día 4 aunque la paciente esté afebril y extubada",
                    ],
                    2,
                    "El ensayo RELAP demostró que la relaparotomía a demanda evita cirugías negativas, reduce estancia en UCI y mantiene igual supervivencia frente a la estrategia programada.",
                ),
                preg(
                    "Un paciente operado por fuga duodenal recibió meropenem y caspofungina empíricos por choque séptico. A las 72 horas está estable sin vasopresores y el cultivo intraoperatorio profundo reporta únicamente Escherichia coli multisensible y Candida albicans sensible a fluconazol. ¿Cuál es la conducta óptima?",
                    [
                        "Mantener meropenem y caspofungina durante 21 días porque el paciente respondió bien",
                        "Suspender todos los antimicrobianos el mismo día 3 sin completar terapia fúngica",
                        "Añadir vancomicina empírica por si aparece un estafilococo tardío",
                        "Desescalar antibiótico a espectro estrecho (ej. ceftriaxona + metronidazol) y cambiar la equinocandina a fluconazol completando curso dirigido",
                    ],
                    3,
                    "La desescalada dirigida a las 48–72 horas en un paciente estabilizado con cultivos profundos confiables reduce resistencia, toxicidad y costos manteniendo eficacia plena.",
                ),
            ],
            "caso": {
                "titulo": "Peritonitis posoperatoria, choque séptico y candidiasis invasiva",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 66 años en su día 6 posoperatorio de gastrectomía subtotal con reconstrucción en Y de Roux, quien recibía nutrición parenteral total y recibió ceftriaxona por 4 días. Súbitamente presenta dolor abdominal intenso, PA 76/48 mmHg, FC 124 lpm, lactato 4.5 mmol/L y salida de material bilioentérico por el drenaje. ¿Cómo clasificas el cuadro y en qué tiempo debes controlar el foco?",
                        "opciones": [
                            {"t": "Peritonitis secundaria asociada a cuidados de la salud (HA-IAI) en choque séptico; iniciar paquete sepsis y llevar a control quirúrgico del foco de inmediato (<6 h)", "ok": True, "ir": "n2", "fb": "Clasificación y priorización impecables: es una HA-IAI grave por fuga digestiva alta en choque séptico que exige control de foco inmediato."},
                            {"t": "Peritonitis primaria espontánea; manejar solo con antibióticos y albúmina sin cirugía", "ok": False, "ir": "n1", "fb": "Error crítico: la salida de material bilioentérico confirma fuga anastomótica (peritonitis secundaria quirúrgica)."},
                            {"t": "Peritonitis comunitaria leve; programar reexploración electiva en 48 horas", "ok": False, "ir": "n1", "fb": "Demorar 48 horas el control de foco en choque séptico multiplica drásticamente la mortalidad."},
                        ],
                    },
                    "n2": {
                        "texto": "Antes de pasar a quirófano ya tiene colonización previa por Candida en orina y esputo (puntaje de Candida = 5) y recibió cefalosporina de tercera generación. ¿Qué esquema antimicrobiano empírico intravenoso y qué acción microbiológica intraoperatoria indicas?",
                        "opciones": [
                            {"t": "Ceftriaxona + metronidazol solos y no tomar cultivos en quirófano", "ok": False, "ir": "n2", "fb": "Insuficiente: omite cobertura frente a BLEE/Pseudomonas/enterococo y frente a candidiasis invasiva de altísimo riesgo."},
                            {"t": "Meropenem (infusión prolongada) + cobertura anti-enterocócica/MRSA según riesgo local + equinocandina empírica (micafungina/caspofungina), tomando líquido purulento profundo en quirófano para cultivo", "ok": True, "ir": "n3", "fb": "Excelente cobertura PK/PD ajustada a HA-IAI grave con fuga alta y puntaje de Candida >=3, asegurando muestra profunda real para desescalar."},
                            {"t": "Fluconazol oral y cultivo tomado de la bolsa externa del drenaje", "ok": False, "ir": "n2", "fb": "Doble error: en choque séptico se usa equinocandina IV, y la bolsa del drenaje está colonizada por flora superficial."},
                        ],
                    },
                    "n3": {
                        "texto": "En quirófano se controla la fuga anastomótica con lavado, reparación/exclusión y drenaje amplio. Al día 4 posreoperación, la paciente salió de choque, el cultivo profundo reporta Klebsiella BLEE positiva y Candida albicans sensible a fluconazol. Sin embargo, al día 5 reaparece fiebre de 38.6 °C y leucocitos de 18,900/µL. ¿Cuál es tu decisión prioritaria?",
                        "opciones": [
                            {"t": "Prolongar meropenem por 21 días sin ningún estudio de imagen", "ok": False, "ir": "n3", "fb": "Extender antibióticos ante deterioro al día 5 sin descartar colección o refuga oculta falla en corregir la causa."},
                            {"t": "Suspender todos los antibióticos y antifúngicos por regla fija de 4 días pese a fiebre y leucocitosis crecientes", "ok": False, "ir": "n3", "fb": "STOP-IT aplica cuando el foco está adecuadamente controlado y el paciente evoluciona bien; el deterioro exige reevaluación anatómica."},
                            {"t": "Solicitar TC abdominopélvica con contraste para descartar absceso residual o refuga (drenaje percutáneo si colección), mantener cobertura dirigida a Klebsiella BLEE y desescalar antifúngico a fluconazol si está estable", "ok": True, "ir": "fin", "fb": "Criterio clínico sobresaliente: ante falla terapéutica al día 5 priorizaste diagnóstico anatómico del foco residual y terapia dirigida por cultivo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor quirúrgico: clasificaste la HA-IAI, ejecutaste control de foco oportuno, cubriste bacterias resistentes y Candida con equinocandina y actuaste ante sospecha de foco residual.",
                    },
                },
            },
            "guias": [
                {"nombre": "SIS — Revised Guidelines on the Management of Intra-Abdominal Infection (Mazuski JE et al., Surg Infect)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28085573/"},
                {"nombre": "WSES — Management of Intra-Abdominal Infections: Recommendations by the WSES 2016 Consensus Conference (Sartelli M et al.)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28702079/"},
                {"nombre": "PubMed — Trial of Short-Course Antimicrobial Therapy for Intraabdominal Infection (STOP-IT, Sawyer RG et al., NEJM)", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/25992746/"},
                {"nombre": "IDSA — Clinical Practice Guideline for the Management of Candidiasis: 2016 Update (Pappas PG et al., Clin Infect Dis)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26679628/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b7-metodologia-investigacion-tesis",
            "numero": 4,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Metodología de la investigación y protocolo de tesis",
            "subtitulo": "Pregunta PICO/FINER, diseños e IDEAL en cirugía, complicaciones Clavien-Dindo y CCI, bioestadística aplicada, protocolo institucional y guías STROBE/CONSORT",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Pregunta PICO/FINER, diseños quirúrgicos y marco IDEAL, escala Clavien-Dindo/CCI, selección de pruebas bioestadísticas y guías STROBE/CONSORT",
            "preguntaInicial": "Como R2 debes diseñar tu protocolo de tesis para comparar cierre fascial con técnica small bites frente a sutura convencional en laparotomías de urgencia: ¿cómo formulas la pregunta PICO/FINER, qué diseño y desenlaces Clavien-Dindo/CCI eliges, qué pruebas bioestadísticas y cálculo muestral aplicas y bajo qué guía EQUATOR y aval ético debes conducirlo?",
            "resumen": {
                "intro": "El segundo año de cirugía general es el momento ideal para construir el protocolo de tesis y consolidar la lectura crítica quirúrgica. La investigación operatoria enfrenta retos singulares —variabilidad técnica, curva de aprendizaje y dificultad de cegamiento— que exigen rigor metodológico propio. Dominar la pregunta PICO/FINER, los diseños y el marco IDEAL, la escala Clavien-Dindo y el Comprehensive Complication Index (CCI), la bioestadística aplicada y las guías éticas y EQUATOR (STROBE/CONSORT) permite generar evidencia sólida y defendible.",
                "secciones": [
                    {
                        "titulo": "Formulación de la pregunta clínica quirúrgica: criterios PICO y FINER",
                        "rotulos": [
                            "Estructura PICO/PICOT",
                            "Criterios FINER de calidad",
                            "Hipótesis nula y alterna",
                            "Desenlaces duros vs. subrogados",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b7-svg-investigacion-tesis",
                            "Ruta metodológica de una tesis quirúrgica: PICO/FINER, diseños IDEAL, Clavien-Dindo/CCI y bioestadística.",
                        ),
                        "puntos": [
                            "Todo proyecto de investigación riguroso nace de una pregunta clínica estructurada bajo el formato PICO (o PICOT cuando incorpora horizonte temporal): Paciente o población claramente delimitada (ej. adultos en laparotomía media de urgencia), Intervención de interés (cierre fascial small bites), Comparador estándar actual (large bites) y Outcome o desenlace primario medible (incidencia de hernia incisional o dehiscencia a 12 meses). Una PICO vaga inevitablemente genera variables confusas y protocolos rechazados por los comités.",
                            "Antes de invertir meses en recolección de datos, conviene auditar la pregunta mediante los criterios FINER de Hulley: Factible (¿dispones de suficientes pacientes en tu hospital, tiempo y recursos durante R2–R4?), Interesante para el investigador y asesores, Novedosa (confirmar, refutar o aportar evidencia local valiosa tras búsqueda sistemática en PubMed), Ética (segura y aprobable por comité institucional) y Relevante (capaz de orientar decisiones clínicas o futuras investigaciones).",
                            "De la pregunta PICO derivan un objetivo general preciso, objetivos específicos alineados con variables secundarias y el par de hipótesis estadísticas: la hipótesis nula (H0), que postula ausencia de diferencia entre intervenciones, y la hipótesis alterna (H1), que plantea la asociación o efecto esperado. Las pruebas inferenciales estiman la probabilidad de observar los datos asumiendo H0 verdadera, sin 'probar' jamás una certeza absoluta.",
                            "Seleccionar un único desenlace primario duro y clínicamente relevante (mortalidad a 30 días, fuga anastomótica, infección de sitio quirúrgico o hernia incisional) evita el error por comparaciones múltiples y permite calcular con exactitud el tamaño muestral. Los desenlaces subrogados (descenso leve de PCR o minutos operatorios) son útiles como objetivos secundarios, pero rara vez justifican modificar conductas quirúrgicas consolidadas.",
                        ],
                    },
                    {
                        "titulo": "Selección del diseño de estudio en cirugía y marco IDEAL",
                        "rotulos": [
                            "Transversal y casos-controles",
                            "Cohortes retro y prospectivas",
                            "ECA quirúrgico y retos",
                            "Marco IDEAL de innovación",
                        ],
                        "figura": fig_png(
                            "bioetica-nb3-piramide-mbe",
                            "Jerarquía de diseños de investigación clínica y ubicación de estudios observacionales frente a ensayos aleatorizados.",
                        ),
                        "puntos": [
                            "Los estudios transversales miden exposición y desenlace en un solo punto temporal: sirven para estimar prevalencia y generar hipótesis, pero no establecen secuencia causal. Los estudios de casos y controles parten del desenlace (ideales para complicaciones quirúrgicas muy raras como lesión de vía biliar) y buscan exposiciones previas frente a controles comparables; estiman Odds Ratio (OR), pero son vulnerables a sesgo de selección y recuerdo.",
                            "Los estudios de cohorte parten de la exposición o intervención (ej. colecistectomía temprana vs. diferida) y siguen ambos grupos en el tiempo para medir incidencia y calcular Riesgo Relativo (RR). Aunque una cohorte retrospectiva basada en expedientes es frecuente en tesis por factibilidad, depende de la calidad del registro; una cohorte prospectiva estandariza definiciones operacionales y controla mejor sesgos de medición y confusores.",
                            "El ensayo clínico aleatorizado (ECA) es el estándar de oro para causalidad porque balancea confusores medidos y no medidos, pero enfrenta obstáculos propios en cirugía: imposibilidad habitual de cegar al cirujano (compensada cegando al evaluador de desenlaces y al analista), variabilidad técnica entre operadores y sesgo por curva de aprendizaje cuando se compara una técnica nueva frente a una consolidada (mitigable mediante ECA basados en pericia/expertise-based).",
                            "El marco IDEAL guía éticamente la evaluación progresiva de cualquier innovación quirúrgica antes de un ensayo definitivo: Fase 1 (Idea, primer uso en humanos), Fase 2a (Development, refinamiento técnico en serie prospectiva), Fase 2b (Exploration multicéntrica midiendo curva de aprendizaje y desenlaces), Fase 3 (Assessment definitivo mediante ECA frente al estándar) y Fase 4 (Long-term study en registros para vigilancia de eventos raros y calidad sostenida).",
                        ],
                    },
                    {
                        "titulo": "Clasificación de complicaciones quirúrgicas: Clavien-Dindo y puntaje CCI",
                        "rotulos": [
                            "Grados Clavien-Dindo I–II",
                            "Grados IIIa, IIIb, IV y V",
                            "Sufijo 'd' de discapacidad",
                            "Comprehensive Complication Index",
                        ],
                        "puntos": [
                            "La clasificación de Clavien-Dindo (2004) estandariza las complicaciones quirúrgicas según la terapia requerida para corregirlas. El Grado I abarca cualquier desviación del curso posoperatorio normal sin intervención mayor ni fármacos fuera de antieméticos, antipiréticos, analgésicos, diuréticos, electrolitos, fisioterapia o apertura de herida superficial en cama. El Grado II incluye eventos que requieren otros fármacos (antibióticos IV), transfusión sanguínea o nutrición parenteral total.",
                            "El Grado III comprende complicaciones que requieren intervención quirúrgica, endoscópica o radiológica intervencionista: IIIa sin anestesia general (drenaje percutáneo guiado por TC o CPRE bajo sedación) y IIIb bajo anestesia general (relaparotomía por fuga o hemoperitoneo). El Grado IV define complicaciones amenazantes para la vida con manejo en UCI: IVa con disfunción de un órgano (incluida diálisis) y IVb con falla multiorgánica. El Grado V corresponde a la muerte.",
                            "Cuando un paciente egresa con una secuela o discapacidad persistente que requiere seguimiento ulterior (por ejemplo, lesión del nervio laríngeo recurrente, estoma no planificado o reconstrucción biliar compleja), se añade el sufijo 'd' (disability) al grado correspondiente (ej. IIIb-d). En la literatura quirúrgica suelen reportarse específicamente las complicaciones mayores (Clavien-Dindo >=IIIa) como indicador comparable de calidad.",
                            "Una limitación de Clavien-Dindo tradicional es reportar únicamente la complicación máxima por paciente, invisibilizando eventos múltiples simultáneos. El Comprehensive Complication Index (CCI, escala continua de 0 a 100) integra matemáticamente TODAS las complicaciones Clavien-Dindo ocurridas en un mismo paciente en un solo puntaje; su mayor sensibilidad estadística permite detectar diferencias reales con tamaños muestrales sustancialmente menores en ensayos quirúrgicos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras gastrectomía, un paciente sufre infección urinaria con antibiótico IV (día 3), drenaje percutáneo de colección bajo anestesia local (día 6) y reoperación con anestesia general por sangrado (día 9) con recuperación total. ¿Grado Clavien-Dindo máximo y valor del CCI?",
                            "respuesta": "El grado máximo es Clavien-Dindo IIIb (sin sufijo 'd' por recuperación completa). Sin embargo, reportar solo IIIb omite los eventos previos (II y IIIa); el CCI sintetiza las tres complicaciones en un puntaje continuo (0–100) que refleja la morbilidad acumulada real.",
                        },
                    },
                    {
                        "titulo": "Bioestadística aplicada: selección de pruebas, riesgo y supervivencia",
                        "rotulos": [
                            "Variables y normalidad",
                            "Pruebas paramétricas/no",
                            "Categóricas, RR y OR",
                            "Supervivencia y regresión",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b6-diseno-eca-no-inferioridad",
                            "Selección racional de diseños analíticos, medidas de asociación, poder estadístico e interpretación de intervalos de confianza.",
                        ),
                        "puntos": [
                            "Seleccionar la prueba bioestadística correcta exige verificar dos aspectos: el tipo de variable (cuantitativa continua vs. categórica nominal/ordinal) y, en continuas, si siguen distribución normal (mediante evaluación gráfica y prueba de Shapiro-Wilk en muestras pequeñas o Kolmogorov-Smirnov en grandes). Los datos normales se resumen con media y desviación estándar; los asimétricos (estancia hospitalaria, sangrado operatorio o PCR) con mediana y rango intercuartílico (RIC).",
                            "Para comparar variables cuantitativas normales se emplea t de Student independiente en dos grupos (t pareada en mediciones antes/después; ANOVA si existen >=3 grupos). Cuando la distribución es no paramétrica o la variable es ordinal (escala EVA de dolor o grados Clavien-Dindo), corresponden la prueba U de Mann-Whitney (dos grupos independientes), prueba de rangos con signo de Wilcoxon (datos pareados) y Kruskal-Wallis (>=3 grupos).",
                            "En variables categóricas 2×2 se utiliza chi cuadrada de Pearson cuando todas las frecuencias esperadas son >=5, prueba exacta de Fisher cuando alguna celda esperada es <5 y McNemar en proporciones pareadas. Respecto a medidas de asociación: el Riesgo Relativo (RR) aplica a cohortes y ECA; el Odds Ratio (OR) aplica a casos-controles y regresión logística, aproximándose al RR únicamente cuando el desenlace es raro (<10 %).",
                            "Cuando el desenlace incorpora tiempo hasta el evento con seguimientos variables o pacientes censurados (supervivencia global o libre de recurrencia oncológica), se construyen curvas de Kaplan-Meier comparadas con la prueba de log-rank. Para ajustar múltiples confusores simultáneamente se emplean modelos multivariados: regresión logística binaria en desenlaces dicotómicos (entrega OR ajustados) y regresión de riesgos proporcionales de Cox en tiempo al evento (entrega Hazard Ratios ajustados).",
                        ],
                        "ejercicio": {
                            "pregunta": "En tu tesis comparas estancia hospitalaria (días, distribución asimétrica) y tasa de fuga anastomótica (sí/no, una celda esperada de 3) entre cirugía laparoscópica y abierta. ¿Qué dos pruebas aplicas?",
                            "respuesta": "Usa U de Mann-Whitney (con mediana y RIC) para estancia hospitalaria asimétrica entre dos grupos independientes, y prueba exacta de Fisher para fuga anastomótica por existir una frecuencia esperada <5.",
                        },
                    },
                    {
                        "titulo": "Tamaño muestral, errores alfa y beta, significancia y control de sesgos",
                        "rotulos": [
                            "Error alfa y error beta",
                            "Cálculo de tamaño muestral",
                            "Significancia vs. relevancia",
                            "Sesgos y confusión",
                        ],
                        "puntos": [
                            "Toda prueba de hipótesis conlleva dos errores probabilísticos opuestos: el error tipo I (alfa, usualmente 0.05) consiste en un falso positivo al rechazar H0 cuando es cierta; el error tipo II (beta, usualmente 0.20 o 0.10) es un falso negativo al no detectar una diferencia verdadera. El poder estadístico equivale a 1 − beta (80 % o 90 %), indicando la probabilidad de detectar el efecto planeado.",
                            "Calcular el tamaño muestral a priori es un requisito ético y científico indispensable: un estudio subpotenciado puede obtener p >0.05 y declarar erróneamente equivalencia sin sustento ('ausencia de evidencia no es evidencia de ausencia'). El cálculo integra nivel alfa, poder estadístico, magnitud clínica mínima relevante, variabilidad o incidencia basal esperada y un margen adicional de 10–20 % por posibles pérdidas de seguimiento.",
                            "Un valor p <0.05 únicamente informa baja probabilidad de azar bajo H0, pero no mide magnitud ni relevancia clínica. Por ello todo resultado quirúrgico debe reportarse junto con el tamaño del efecto (RR, OR, diferencia de medias o número necesario a tratar NNT = 1 / reducción absoluta de riesgo) y su intervalo de confianza del 95 %, que expresa precisión y significancia estadística simultáneamente.",
                            "La validez interna exige controlar los tres errores sistemáticos mayores: sesgo de selección (grupos incomparables desde el inicio o pérdidas diferenciales), sesgo de información o medición (criterios variables o falta de cegamiento del evaluador) y confusión (una tercera variable ligada tanto a la exposición como al desenlace, como el puntaje ASA al comparar cirugía abierta vs. laparoscópica), controlable mediante aleatorización, restricción, pareamiento, puntaje de propensión o regresión multivariada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un estudio retrospectivo de 24 pacientes por grupo compara drenaje rutinario vs. no drenaje tras colectomía buscando reducir abscesos de 10 % a 4 % y obtiene p = 0.48, concluyendo 'equivalencia demostrada'. ¿Qué error metodológico identificas?",
                            "respuesta": "Error tipo II por muestra severamente subpotenciada: 24 pacientes por brazo carecen del poder necesario para detectar una diferencia de 6 puntos porcentuales, por lo que una p >0.05 no demuestra equivalencia ni no inferioridad.",
                        },
                    },
                    {
                        "titulo": "Estructura del protocolo de tesis institucional, ética y guías STROBE/CONSORT",
                        "rotulos": [
                            "Estructura del protocolo",
                            "Comités de ética e inv.",
                            "Regulación y consentimiento",
                            "Guías STROBE y CONSORT",
                        ],
                        "puntos": [
                            "Un protocolo institucional completo incluye título acotado, antecedentes, planteamiento del problema, justificación, pregunta PICO, hipótesis, objetivos, diseño, criterios de inclusión/exclusión/eliminación, operacionalización de variables, cálculo muestral, plan estadístico, consideraciones éticas, recursos, cronograma y bibliografía vigente.",
                            "Ninguna recolección de datos —ni siquiera revisión retrospectiva de expedientes— puede iniciar sin aprobación escrita previa de los Comités de Investigación y de Ética en Investigación. El proyecto sigue la Declaración de Helsinki y el Reglamento de la Ley General de Salud en Materia de Investigación (sin riesgo, riesgo mínimo o mayor al mínimo).",
                            "Toda base de datos debe anonimizarse mediante códigos disociados sin nombres ni afiliaciones en hojas compartidas. En estudios prospectivos se recaba consentimiento informado específico de investigación (independiente del consentimiento quirúrgico); en retrospectivos sin riesgo se solicita formalmente al comité la dispensa justificada.",
                            "Al redactar la tesis o artículo, las guías EQUATOR garantizan transparencia metodológica: STROBE para estudios observacionales (cohortes, casos-controles y transversales), CONSORT para ensayos clínicos aleatorizados (diagrama de flujo y análisis por intención de tratar), PRISMA para revisiones sistemáticas y SCARE para reportes de caso quirúrgicos.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de selección de pruebas bioestadísticas en cirugía",
                    "columnas": ["Tipo de variable y distribución", "2 grupos independientes", "2 mediciones pareadas", ">=3 grupos independientes"],
                    "filas": [
                        ["Cuantitativa continua normal (media ± DE)", "t de Student independiente", "t de Student pareada", "ANOVA de una vía"],
                        ["Cuantitativa no normal u ordinal (mediana, RIC)", "U de Mann-Whitney", "Rangos con signo de Wilcoxon", "Kruskal-Wallis"],
                        ["Categórica / proporciones (n, %)", "Chi cuadrada (Fisher si esp. <5)", "Prueba de McNemar", "Chi cuadrada (R × C)"],
                        ["Tiempo al evento con datos censurados", "Kaplan-Meier + log-rank", "Modelos estratificados / frailty", "Log-rank global + regresión de Cox"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar recolección de expedientes o pacientes para la tesis antes de contar con el dictamen aprobatorio del Comité de Ética y del Comité de Investigación.",
                    "Concluir 'equivalencia' entre dos técnicas quirúrgicas a partir de una p >0.05 obtenida en un estudio retrospectivo pequeño sin cálculo de tamaño muestral ni poder adecuado.",
                    "Aplicar t de Student con media y desviación estándar sobre variables altamente asimétricas (como días de estancia o sangrado) sin verificar normalidad.",
                    "Almacenar nombres completos, expedientes clínicos o teléfonos de pacientes en hojas de cálculo no anonimizadas violando la confidencialidad de investigación.",
                    "Reportar complicaciones quirúrgicas con adjetivos subjetivos ('menores/mayores') sin emplear la escala estandarizada de Clavien-Dindo o el puntaje CCI.",
                    "Ignorar el sesgo de confusión por indicación al comparar cirugía laparoscópica y abierta en cohortes observacionales sin ajuste multivariado.",
                ],
                "perlas": [
                    "Una pregunta PICO auditable con criterios FINER (factible, interesante, novedosa, ética, relevante) es el mejor seguro contra una tesis inconclusa en R4.",
                    "En cirugía, el marco IDEAL guía la evaluación progresiva de toda nueva técnica antes de pasar a un ensayo clínico aleatorizado definitivo.",
                    "Clavien-Dindo IIIa requiere intervención sin anestesia general y IIIb bajo anestesia general; añade el sufijo 'd' si existe discapacidad persistente al egreso.",
                    "El Comprehensive Complication Index (CCI, 0–100) resume todas las complicaciones de un paciente y reduce el tamaño muestral necesario frente a reportar solo el grado máximo.",
                    "El Odds Ratio solo aproxima numéricamente al Riesgo Relativo cuando la incidencia del desenlace es rara (<10 %); si el evento es frecuente, el OR sobrestima la magnitud.",
                    "Presenta siempre tus resultados con tamaño del efecto e intervalo de confianza del 95 % y estructura el manuscrito siguiendo STROBE (observacionales) o CONSORT (ECA).",
                ],
            },
            "guion": {
                "entrada": "La investigación quirúrgica no es un trámite burocrático para titularte: es la herramienta que te permite leer con ojo crítico cada artículo y generar evidencia confiable desde tu hospital. En esta clase aprenderás a construir un protocolo de tesis impecable desde la pregunta PICO hasta Clavien-Dindo, bioestadística y guías STROBE/CONSORT.",
                "puentes": [
                    "Empecemos diseñando una pregunta clínica quirúrgica enfocada con PICO y auditada con los cinco criterios FINER antes de recolectar un solo dato.",
                    "Ahora seleccionemos el diseño de estudio correcto —de casos y controles a cohorte y ECA quirúrgico— incorporando el marco IDEAL para innovación.",
                    "Estandaricemos cómo medir complicaciones quirúrgicas sin ambigüedades usando los grados de Clavien-Dindo, el sufijo d y el Comprehensive Complication Index.",
                    "Entremos a la bioestadística práctica: cómo elegir sin dudar entre t de Student, Mann-Whitney, chi cuadrada, Fisher, Kaplan-Meier y modelos de regresión.",
                    "A continuación dominaremos el cálculo de tamaño muestral, los errores alfa y beta, la interpretación del IC 95 % y el control de sesgos y confusores.",
                    "Cerraremos revisando la estructura oficial de un protocolo de tesis, la aprobación ética obligatoria y el uso de las listas EQUATOR STROBE y CONSORT.",
                ],
                "cierre": "Cuando combinas una pregunta PICO honesta, desenlaces estandarizados con Clavien-Dindo/CCI y análisis estadístico riguroso, tu tesis deja de ser un requisito y se convierte en ciencia útil para tus pacientes.",
            },
            "tarjetas": [
                card("¿Qué representan las siglas FINER al auditar la viabilidad de una pregunta de tesis quirúrgica?", "Factible, Interesante, Novedosa, Ética y Relevante; complementan a la estructura PICO para asegurar un protocolo ejecutable y con valor científico."),
                card("¿Por qué un estudio de casos y controles es especialmente útil para investigar lesiones iatrogénicas de vía biliar y qué medida de asociación calcula?", "Porque parte del desenlace raro (eficiente y rápido) y busca exposiciones previas; estima Odds Ratio (OR), no Riesgo Relativo directo."),
                card("¿Cuáles son los dos retos metodológicos más característicos de los ensayos clínicos aleatorizados (ECA) en cirugía?", "La dificultad o imposibilidad de cegar al cirujano (requiriendo cegar al evaluador de desenlaces) y el efecto de la curva de aprendizaje/variabilidad técnica entre operadores."),
                card("¿Qué significan las cinco etapas del marco IDEAL para la evaluación de innovaciones quirúrgicas?", "Idea (1), Development (2a), Exploration (2b), Assessment mediante ECA (3) y Long-term study mediante registros (4)."),
                card("En la clasificación de complicaciones de Clavien-Dindo, ¿qué distingue exactamente al grado IIIa del grado IIIb?", "Ambos requieren intervención quirúrgica, endoscópica o radiológica, pero el grado IIIa se realiza SIN anestesia general (ej. drenaje percutáneo) y el IIIb BAJO anestesia general."),
                card("En Clavien-Dindo, ¿qué significa añadir el sufijo 'd' y qué ventaja aporta el Comprehensive Complication Index (CCI)?", "El sufijo 'd' indica discapacidad persistente al egreso; el CCI (0–100) integra todas las complicaciones acumuladas de un mismo paciente en lugar de reportar solo la más grave."),
                card("¿Qué prueba estadística debe utilizarse para comparar una variable continua no normal (ej. días de estancia hospitalaria) entre dos grupos quirúrgicos independientes?", "La prueba no paramétrica U de Mann-Whitney, resumiendo los datos con mediana y rango intercuartílico (RIC) en lugar de media y desviación estándar."),
                card("¿Cuándo debe utilizarse la prueba exacta de Fisher en lugar de la prueba de chi cuadrada en una tabla 2×2 quirúrgica?", "Cuando alguna celda presenta una frecuencia esperada menor de 5 (habitualmente en muestras pequeñas o desenlaces infrecuentes)."),
                card("¿Cuándo el Odds Ratio (OR) aproxima adecuadamente al Riesgo Relativo (RR) y qué ocurre si el desenlace es frecuente?", "El OR aproxima al RR solo cuando el evento es raro (<10 %); cuando el desenlace es frecuente, el OR se aleja del 1 y sobrestima la magnitud del riesgo relativo."),
                card("¿Qué diferencia existe entre regresión logística binaria y regresión de riesgos proporcionales de Cox en investigación quirúrgica?", "La regresión logística modela un desenlace dicotómico entregando OR ajustados; la regresión de Cox modela tiempo hasta el evento con datos censurados entregando Hazard Ratios (HR) ajustados."),
                card("¿Qué son el error tipo I (alfa), el error tipo II (beta) y el poder estadístico (1 − beta) al calcular el tamaño muestral?", "Alfa es la probabilidad de falso positivo (rechazar H0 cierta, típico 0.05); beta es falso negativo (no detectar diferencia real, típico 0.20) y 1 − beta es el poder estadístico (80–90 %)."),
                card("¿Qué guías de reporte de la red EQUATOR corresponden respectivamente a estudios observacionales y ensayos clínicos aleatorizados?", "STROBE para estudios observacionales (cohortes, casos-controles y transversales) y CONSORT para ensayos clínicos aleatorizados."),
            ],
            "preguntas": [
                preg(
                    "Un residente R2 desea estudiar factores de riesgo asociados a una complicación muy infrecuente (0.3 % de incidencia): la lesión vascular mayor durante acceso laparoscópico con aguja de Veress. ¿Cuál es el diseño más eficiente y factible y qué medida de asociación entrega?",
                    [
                        "Estudio de casos y controles, calculando Odds Ratio (OR)",
                        "Estudio transversal simple, calculando tasa de incidencia acumulada",
                        "Ensayo clínico aleatorizado doble ciego de 40 pacientes, calculando Hazard Ratio",
                        "Serie de 5 casos descriptivos sin grupo comparador, calculando Riesgo Relativo",
                    ],
                    0,
                    "Para desenlaces muy raros (<1 %), el diseño de casos y controles es el más eficiente y estima Odds Ratio (que además aproxima muy bien al RR por la baja frecuencia del evento).",
                ),
                preg(
                    "Un paciente posoperado de hemicolectomía derecha presenta al día 6 un absceso pélvico de 5 cm resuelto mediante drenaje percutáneo guiado por TC con anestesia local y sedación leve, egresando posteriormente sin secuelas. ¿Cuál es su clasificación exacta de Clavien-Dindo?",
                    [
                        "Grado II",
                        "Grado IIIa",
                        "Grado IIIb-d",
                        "Grado IVa",
                    ],
                    1,
                    "El drenaje percutáneo guiado por imagen sin anestesia general corresponde exactamente a Clavien-Dindo grado IIIa (sin sufijo 'd' al no dejar discapacidad al egreso).",
                ),
                preg(
                    "En una tesis comparas la pérdida sanguínea intraoperatoria (en mililitros, con prueba de Shapiro-Wilk p = 0.002 indicando marcada asimetría) entre adrenalectomía laparoscópica (n=32) y abierta (n=28). ¿Cómo debes resumir y comparar estos datos?",
                    [
                        "Media ± desviación estándar y prueba t de Student pareada",
                        "Porcentajes acumulados y prueba exacta de Fisher",
                        "Mediana con rango intercuartílico (RIC) y prueba U de Mann-Whitney",
                        "Media geométrica y curva de Kaplan-Meier con prueba log-rank",
                    ],
                    2,
                    "Una prueba de Shapiro-Wilk con p <0.05 rechaza normalidad; los datos continuos asimétricos entre dos grupos independientes se resumen con mediana (RIC) y se comparan con U de Mann-Whitney.",
                ),
                preg(
                    "Un estudio prospectivo evalúa supervivencia libre de recurrencia a 5 años en pacientes operados de cáncer gástrico con linfadenectomía D2 vs. D1, existiendo pérdidas de seguimiento en distintos momentos (datos censurados) y necesidad de ajustar por estadio TNM y edad. ¿Qué métodos estadísticos corresponden?",
                    [
                        "Prueba de chi cuadrada y coeficiente de correlación de Pearson",
                        "Prueba de Wilcoxon pareada y prueba de McNemar",
                        "ANOVA de una vía y prueba post-hoc de Tukey",
                        "Curvas de Kaplan-Meier con prueba log-rank y modelo multivariado de regresión de riesgos proporcionales de Cox",
                    ],
                    3,
                    "Los desenlaces de tiempo al evento con censura requieren Kaplan-Meier/log-rank para el análisis univariado y regresión de Cox para obtener Hazard Ratios ajustados por confusores.",
                ),
                preg(
                    "Un ensayo clínico aleatorizado con solo 18 pacientes por brazo compara dos técnicas de anastomosis intestinal buscando una reducción de fuga del 10 % al 5 %. Obtiene p = 0.42 y concluye en el resumen que 'ambas técnicas son equivalentes'. ¿Qué error metodológico principal cometieron los autores?",
                    [
                        "Error tipo II (bajo poder estadístico por muestra insuficiente), confundiendo ausencia de significancia con equivalencia real",
                        "Error tipo I por haber usado un nivel alfa demasiado bajo",
                        "Sesgo de recuerdo de los pacientes al reportar la técnica quirúrgica",
                        "Uso indebido de aleatorización en un estudio experimental",
                    ],
                    0,
                    "Con solo 18 pacientes por brazo el poder estadístico es ínfimo (enorme riesgo de error tipo II / falso negativo); una p no significativa jamás demuestra equivalencia sin un diseño formal de no inferioridad/equivalencia potenciado.",
                ),
                preg(
                    "En una cohorte observacional que compara colecistectomía laparoscópica frente a abierta en colecistitis aguda, los pacientes operados por vía abierta eran mayores, tenían mayor puntaje ASA y más choque séptico, mostrando mayor mortalidad cruda. ¿Qué fenómeno metodológico amenaza la validez de comparar las tasas crudas?",
                    [
                        "Error aleatorio puro por muestra demasiado grande",
                        "Sesgo de confusión por indicación (confounding by indication), que exige ajuste multivariado o puntaje de propensión",
                        "Efecto Hawthorne en los pacientes del grupo laparoscópico",
                        "Censura informativa por seguimiento mayor a 20 años",
                    ],
                    1,
                    "La gravedad basal (edad, ASA, choque) determinó la selección del abordaje abierto y también la mortalidad: es el ejemplo clásico de confusión por indicación en cirugía observacional.",
                ),
                preg(
                    "¿Cuál es la ventaja estadística y clínica principal de utilizar el Comprehensive Complication Index (CCI) en lugar de reportar únicamente el grado máximo de Clavien-Dindo en un ensayo quirúrgico?",
                    [
                        "Elimina por completo la necesidad de seguimiento posoperatorio a 30 días",
                        "Reemplaza la aprobación del Comité de Ética en estudios experimentales",
                        "Integra todas las complicaciones de un mismo paciente en una escala continua 0–100, aumentando sensibilidad y reduciendo el tamaño muestral requerido",
                        "Permite ignorar las complicaciones grados I y II del posoperatorio",
                    ],
                    2,
                    "El CCI captura la carga total acumulada de complicaciones por paciente en una escala continua sensible, reduciendo significativamente el tamaño muestral necesario en ensayos clínicos.",
                ),
                preg(
                    "Un residente R2 planea una tesis observacional de cohorte retrospectiva revisando expedientes de los últimos 5 años sobre apendicitis complicada. ¿Qué requisitos éticos y de reporte debe cumplir obligatoriamente?",
                    [
                        "Recolectar primero los datos en una hoja compartida con nombres completos y pedir dictamen al Comité de Ética antes de graduarse",
                        "Publicar bajo la guía CONSORT sin necesidad de revisión por comités porque es un estudio retrospectivo",
                        "Recabar consentimiento quirúrgico estándar como sustituto del aval del Comité de Investigación",
                        "Obtener aprobación previa de Comités de Investigación y Ética (con solicitud de dispensa de consentimiento), anonimizar los datos y estructurar el reporte con la guía STROBE",
                    ],
                    3,
                    "Incluso los estudios retrospectivos sin riesgo exigen aprobación previa de Comités, anonimización estricta y adherencia a la guía STROBE para estudios observacionales.",
                ),
            ],
            "caso": {
                "titulo": "Diseño de protocolo de tesis R2: de la pregunta PICO al dictamen ético",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Inicias tu protocolo de tesis en R2 y quieres evaluar si el cierre fascial con técnica small bites reduce las hernias incisionales frente al cierre convencional en laparotomías medias de urgencia en tu hospital. ¿Cómo defines la estructura metodológica inicial?",
                        "opciones": [
                            {"t": "Formular pregunta PICO acotada, auditarla con FINER, definir hernia incisional a 12 meses (o dehiscencia + Clavien-Dindo/CCI) como desenlace primario y elegir cohorte prospectiva o ECA con evaluador cegado", "ok": True, "ir": "n2", "fb": "Inicio metodológico impecable: delimitaste población, intervención, comparador, desenlace duro y un diseño factible con control de sesgo de evaluación."},
                            {"t": "Revisar 20 expedientes esta tarde sin protocolo ni registro ético para ver 'qué sale estadísticamente significativo'", "ok": False, "ir": "n1", "fb": "Doble falta grave: recolectar datos sin aval ético vulnera la regulación y el 'data dredging' dispara falsos positivos (error alfa)."},
                            {"t": "Elegir un diseño transversal de un solo día para demostrar causalidad entre la sutura y la hernia incisional", "ok": False, "ir": "n1", "fb": "Un estudio transversal no establece temporalidad ni permite seguir el desarrollo de hernias incisionales tras la intervención."},
                        ],
                    },
                    "n2": {
                        "texto": "En tu plan estadístico incluirás tres análisis: (1) incidencia de dehiscencia fascial (sí/no) entre ambos grupos con muestras pequeñas esperadas (<5 en una celda), (2) comparación de puntaje CCI posoperatorio (distribución asimétrica), y (3) ajuste por IMC, diabetes y contaminación de herida. ¿Qué combinación estadística es correcta?",
                        "opciones": [
                            {"t": "Chi cuadrada para todo, t de Student para CCI y sin ajuste por confusores", "ok": False, "ir": "n2", "fb": "Tres errores: chi cuadrada falla con celda esperada <5, t de Student es inadecuada en distribución asimétrica y omitir ajuste deja confusión abierta."},
                            {"t": "Prueba exacta de Fisher para dehiscencia, U de Mann-Whitney para CCI y regresión logística multivariada para ajustar confusores", "ok": True, "ir": "n3", "fb": "Selección bioestadística exacta: respetaste frecuencias esperadas, distribución no paramétrica del CCI y control multivariado de confusores."},
                            {"t": "Prueba de McNemar para dehiscencia, ANOVA pareado para CCI y prueba t sin cálculo muestral", "ok": False, "ir": "n2", "fb": "McNemar y ANOVA pareado aplican a mediciones repetidas en los mismos individuos, no a grupos independientes."},
                        ],
                    },
                    "n3": {
                        "texto": "El Comité de Ética revisa tu protocolo de cohorte prospectiva antes de autorizar el inicio y te pregunta qué guía EQUATOR seguirás para redactar tu tesis y cómo protegerás la confidencialidad y el consentimiento. ¿Qué respondes?",
                        "opciones": [
                            {"t": "Usar la guía CONSORT aunque sea cohorte observacional y guardar los nombres completos en una carpeta pública del servicio", "ok": False, "ir": "n3", "fb": "CONSORT es para ECA (no observacionales) y almacenar datos identificables sin disociación viola confidencialidad."},
                            {"t": "No utilizar ninguna guía de reporte y omitir el consentimiento porque ya firmaron hoja de cirugía", "ok": False, "ir": "n3", "fb": "El consentimiento de cirugía NO sustituye al consentimiento informado específico de investigación en estudios prospectivos."},
                            {"t": "Seguir la guía STROBE para estudios de cohorte, recabar consentimiento informado específico de investigación y almacenar los datos en una base codificada anonimizada tras obtener aprobación del Comité", "ok": True, "ir": "fin", "fb": "Respuesta sobresaliente: cumples íntegramente con EQUATOR (STROBE), ética de investigación clínica y protección de datos."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Protocolo aprobado con excelencia metodológica. Dominaste PICO/FINER, Clavien-Dindo/CCI, bioestadística aplicada, control de sesgos y ética bajo STROBE/CONSORT.",
                    },
                },
            },
            "guias": [
                {"nombre": "EQUATOR Network — STROBE Statement: Strengthening the Reporting of Observational Studies in Epidemiology", "anio": 2007, "url": "https://www.equator-network.org/reporting-guidelines/strobe/"},
                {"nombre": "EQUATOR Network — CONSORT Statement: Consolidated Standards of Reporting Trials", "anio": 2010, "url": "https://www.equator-network.org/reporting-guidelines/consort/"},
                {"nombre": "PubMed — Classification of Surgical Complications: A New Proposal With Evaluation in a Cohort of 6336 Patients (Dindo D, Demartines N, Clavien PA, Ann Surg)", "anio": 2004, "url": "https://pubmed.ncbi.nlm.nih.gov/15273542/"},
                {"nombre": "PubMed — The Comprehensive Complication Index: A Novel Continuous Scale to Measure Surgical Morbidity (Slankamenac K et al., Ann Surg)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23728278/"},
                {"nombre": "PubMed — No Surgical Innovation Without Evaluation: The IDEAL Recommendations (McCulloch P et al., Lancet)", "anio": 2009, "url": "https://pubmed.ncbi.nlm.nih.gov/19782879/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b7-bioetica-seguridad-paciente",
            "numero": 5,
            "anio": "R2",
            "bloque": 7,
            "titulo": "Bioética quirúrgica y seguridad del paciente",
            "subtitulo": "Lista de cirugía segura OMS, prevención de eventos centinela, divulgación de errores y segunda víctima, sesiones M&M con modelo de Reason y consentimiento/ONR",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Lista de verificación OMS, prevención de sitio incorrecto y textilomas, divulgación ética NOM-004, sesiones M&M (Reason) y consentimiento/ONR perioperatorio",
            "preguntaInicial": "Al finalizar una laparotomía urgente por trauma, el conteo de enfermería reporta faltante de una compresa pese a revisión visual negativa; en otro caso, un paciente oncológico con orden previa de no reanimar (ONR) requiere cirugía paliativa por obstrucción intestinal: ¿cómo actúas con rigor técnico, seguridad sistémica y principios bioéticos en ambos escenarios?",
            "resumen": {
                "intro": "La excelencia quirúrgica une destreza técnica, cultura de seguridad y juicio bioético. En el quirófano, la fatiga, las jerarquías rígidas y la comunicación fragmentada pueden causar eventos centinela prevenibles como cirugía en sitio incorrecto o cuerpos extraños retenidos. Ante un evento adverso, la divulgación honesta, el registro objetivo bajo NOM-004, el apoyo a la segunda víctima, las sesiones de morbimortalidad no punitivas (modelo de Reason) y el respeto riguroso al consentimiento y las órdenes de no reanimar protegen la dignidad humana y transforman el sistema.",
                "secciones": [
                    {
                        "titulo": "Cultura de seguridad en quirófano y lista de verificación OMS",
                        "rotulos": [
                            "Tres pausas de la OMS",
                            "Evidencia de impacto",
                            "Seguridad psicológica",
                            "Prevención sitio incorrecto",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b7-svg-bioetica-seguridad",
                            "Pilares de seguridad y bioética quirúrgica: lista OMS, eventos centinela, M&M sin culpa y consentimiento/ONR.",
                        ),
                        "puntos": [
                            "La Lista de Verificación de Cirugía Segura de la OMS ordena la comunicación interprofesional en tres pausas críticas obligatorias: Entrada (Sign In, antes de la inducción anestésica: identidad, sitio marcado, consentimiento, alergias, vía aérea y riesgo hemorrágico >500 mL), Pausa Quirúrgica (Time Out, antes de la incisión: presentación de cada integrante, confirmación verbal de paciente/sitio/procedimiento, profilaxis <=60 min y pasos críticos) y Salida (Sign Out, antes de salir: procedimiento, conteo completo, rotulado de piezas y plan posoperatorio).",
                            "El estudio multicéntrico global de Haynes et al. (NEJM 2009) demostró que implementar activamente la lista de la OMS redujo la mortalidad perioperatoria de 1.5 % a 0.8 % y las complicaciones mayores de 11 % a 7 %. Sin embargo, este efecto protector desaparece cuando la lista se completa mecánicamente como un simple trámite burocrático sin pausar la actividad ni escuchar al equipo.",
                            "La cultura de seguridad exige seguridad psicológica: un entorno donde cualquier integrante —residente R1, enfermera circulante o anestesiólogo— pueda detener la incisión o advertir una discrepancia sin temor a represalias ni ridiculización. El liderazgo quirúrgico moderno sustituye el autoritarismo silencioso por comunicación en asa cerrada (read-back), briefings preoperatorios breves y debriefings al cierre.",
                            "La prevención de eventos centinela de lateralidad o sitio quirúrgico incorrecto (never events) sigue el Protocolo Universal: verificación documental preoperatoria, marcado indeleble del sitio anatómico realizado por el cirujano con el paciente despierto y participativo ANTES de la sedación (usando iniciales, nunca una 'X' ambigua) y confirmación visual conjunta durante el Time Out mirando el marcaje y las imágenes.",
                        ],
                    },
                    {
                        "titulo": "Prevención de cuerpos extraños retenidos y manejo de discrepancias en conteo",
                        "rotulos": [
                            "Factores de riesgo textiloma",
                            "Conteo sistemático",
                            "Algoritmo ante discrepancia",
                            "Cirugía de control de daños",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Barreras preventivas, análisis causa-raíz (ACR) y gestión de riesgos ante eventos centinela en quirófano.",
                        ),
                        "puntos": [
                            "La retención inadvertida de cuerpos extraños quirúrgicos (textiloma o gossipiboma: compresas, gasas, agujas o instrumental) constituye un evento centinela de alta morbilidad e impacto medicolegal. Los factores de riesgo más consistentes son cirugía de urgencia, cambio inesperado en el procedimiento operatorio, obesidad (IMC elevado), múltiples equipos quirúrgicos simultáneos, sangrado masivo y relevos de enfermería durante la operación.",
                            "La prevención exige emplear exclusivamente gasas y compresas con filamento radiopaco dentro de cavidades, evitando cortar gasas o introducir gasas pequeñas sueltas sin pinza en espacios profundos. El conteo manual audible y visual simultáneo entre instrumentista y circulante es obligatorio en cuatro momentos: basal, al cerrar cavidad profunda, al inicio del cierre fascial y al cierre cutáneo final (más cada cambio de turno).",
                            "Ante cualquier discrepancia en el conteo, la regla de seguridad es innegociable: notificar inmediatamente en voz alta al cirujano, suspender el cierre si el paciente está estable, explorar metódicamente los cuatro cuadrantes, campos estériles y cubetas y, si persiste el faltante, tomar obligatoriamente una radiografía intraoperatoria portátil que abarque toda la cavidad operatoria interpretada formalmente antes de abandonar el quirófano.",
                            "El empaquetamiento terapéutico intencional en cirugía de control de daños (p. ej., hemorragia hepática o pélvica exsanguinante) no debe confundirse con evento centinela si se anuncia explícitamente al equipo, se registra el número exacto de compresas en la nota posoperatoria, hoja de enfermería y tablero de UCI, y se confirma su retiro completo bajo conteo estricto en la reexploración planeada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Cerrando una laparotomía por oclusión en un paciente estable, enfermería reporta faltante de una compresa. Tras 3 minutos sin hallarla, se sugiere cerrar asumiendo error de conteo inicial. ¿Conducta obligatoria?",
                            "respuesta": "Suspender el cierre, repetir exploración sistemática de los recesos abdominales y cubetas, y obtener una radiografía intraoperatoria completa del abdomen (verificando filamento radiopaco) antes de cerrar y salir de quirófano.",
                        },
                    },
                    {
                        "titulo": "Manejo ético de errores quirúrgicos, divulgación, NOM-004 y segunda víctima",
                        "rotulos": [
                            "Divulgación honesta oportuna",
                            "Qué decir y qué evitar",
                            "Registro en NOM-004",
                            "Apoyo a segunda víctima",
                        ],
                        "puntos": [
                            "Cuando ocurre un error quirúrgico o evento adverso con daño al paciente, el deber ético de veracidad y respeto a la autonomía impone realizar una divulgación honesta, clara, empática y oportuna al paciente y su familia. La conversación debe liderarla el médico tratante en un entorno privado tan pronto como el paciente esté estabilizado, idealmente con apoyo institucional del comité de calidad en eventos mayores.",
                            "Una divulgación ética adecuada integra cuatro pilares: describir objetivamente los hechos verificados sin ocultamiento ni evasivas, expresar disculpa sincera por el sufrimiento ocasionado, explicar las medidas terapéuticas inmediatas de mitigación y comprometer investigación sistémica preventiva. Nunca debe especularse sin pruebas ni culpar defensivamente a colegas; la transparencia en programas de comunicación y resolución reduce demandas y fortalece la confianza.",
                            "La documentación en el expediente clínico conforme a la NOM-004-SSA3-2012 debe ser estrictamente objetiva, cronológica, veraz, legible, firmada y libre de tachaduras, alteraciones retrospectivas o juicios punitivos. Se registran hallazgos clínicos objetivos, medidas correctivas efectuadas y la comunicación sostenida con la familia; el análisis causa-raíz se resguarda en los formatos institucionales de calidad, nunca como acusaciones dentro de la nota médica.",
                            "Todo evento adverso grave produce no solo una 'primera víctima' (paciente y familia), sino con frecuencia una 'segunda víctima': el cirujano, residente o enfermero afectado con culpa intensa, insomnio, ansiedad, desgaste profesional o pérdida de confianza técnica. Los servicios quirúrgicos responsables establecen redes estructuradas de apoyo entre pares (peer support), acompañamiento no punitivo y soporte psicológico confidencial para proteger al residente y a futuros pacientes.",
                        ],
                    },
                    {
                        "titulo": "Sesiones de morbimortalidad (M&M) constructivas y modelo del queso suizo",
                        "rotulos": [
                            "De culpa a cultura justa",
                            "Modelo de James Reason",
                            "Taxonomía de errores",
                            "Cierre con plan de mejora",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b7-calidad-valor-bioetica",
                            "Integración entre calidad asistencial, bioética clínica y aprendizaje sistémico no punitivo en cirugía.",
                        ),
                        "puntos": [
                            "Las sesiones de morbimortalidad (M&M) tradicionales centradas en 'culpa y vergüenza' castigaban al residente expositor, fomentaban el subregistro de complicaciones y fracasaban en prevenir nuevos eventos. La M&M moderna adopta una Cultura Justa: distingue el error humano involuntario (que exige rediseño de procesos) y la conducta de riesgo (coaching) de la conducta temeraria consciente (única que amerita rendición de cuentas disciplinaria).",
                            "El modelo del queso suizo propuesto por James Reason explica cómo los accidentes quirúrgicos surgen cuando se alinean momentáneamente agujeros en múltiples capas defensivas: una falla activa en el punto de atención (un olvido o error técnico) coincide con condiciones latentes del sistema (fatiga extrema de guardia, entrega incompleta, protocolos ambiguos, insumos defectuosos o sobrecarga asistencial).",
                            "En cada sesión M&M conviene clasificar la complicación con Clavien-Dindo y aplicar una taxonomía estructurada y objetiva: errores de diagnóstico (retraso o lectura incorrecta de imagen), errores de juicio o toma de decisiones (demora en operar o convertir), errores técnicos intraoperatorios (lesión anatómica o anastomosis a tensión) y errores de comunicación o sistema (omisión de profilaxis o falta de seguimiento de cultivos).",
                            "Una M&M constructiva jamás concluye en reproches individuales ni en la recomendación débil de 'tener más cuidado la próxima vez'. Mediante análisis causa-raíz (ACR) define barreras sistémicas concretas y auditables —como listas de verificación, entregas estructuradas SBAR/I-PASS, alertas electrónicas o dobles chequeos— asignando responsables y fechas de verificación.",
                        ],
                    },
                    {
                        "titulo": "Consentimiento informado en cirugía electiva y de urgencia vital",
                        "rotulos": [
                            "Principios bioéticos clave",
                            "Consentimiento en electiva",
                            "Excepción de urgencia vital",
                            "Representante y capacidad",
                        ],
                        "puntos": [
                            "La ética quirúrgica descansa en los cuatro principios clásicos de Beauchamp y Childress: autonomía (autogobierno del paciente capaz), beneficencia (buscar el mayor bien clínico), no maleficencia (evitar daño fútil o desproporcionado) y justicia (uso equitativo de recursos). El consentimiento informado materializa la autonomía como un proceso continuo de diálogo, nunca una firma apresurada minutos antes de entrar a sala.",
                            "En cirugía electiva exige cuatro requisitos: capacidad de decisión del paciente, información comprensible y suficiente (diagnóstico, técnica propuesta, beneficios esperados, riesgos frecuentes y riesgos raros pero graves como estoma o lesión biliar, alternativas razonables incluida no operar y pronóstico), voluntariedad libre de coacción y registro formal firmado conforme a NOM-004.",
                            "En cirugía de urgencia vital con paciente inconsciente o incapaz y ausencia de representante legal localizable en tiempo útil (hemoperitoneo exsanguinante o rotura aneurismática), rige la excepción por urgencia vital (principio de beneficencia para preservar la vida u órgano). Se interviene sin demora, documentando exhaustivamente la emergencia (con firma de dos médicos cuando lo exige la norma) e informando apenas sea posible.",
                            "Si el paciente adulto carece de capacidad pero existe directriz anticipada válida o representante legal disponible, las decisiones respetan primero la voluntad previamente expresada (juicio sustituto) y, solo si se desconoce, el estándar del mejor interés clínico, evitando tanto el paternalismo autoritario como el abandono terapéutico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Ingresa un varón desconocido inconsciente tras herida penetrante abdominal con PA 68/40 mmHg y líquido libre masivo en eFAST, sin familiares ni documentos. ¿Esperas firma de familiar o Ministerio Público antes de operar?",
                            "respuesta": "No: procede cirugía inmediata bajo la excepción ética y legal de urgencia vital (preservación de la vida y beneficencia), documentando la condición crítica y ausencia de representante (avalada por dos médicos según norma) mientras trabajo social notifica en paralelo.",
                        },
                    },
                    {
                        "titulo": "Limitación del esfuerzo terapéutico y órdenes de no reanimar (ONR) en quirófano",
                        "rotulos": [
                            "LET y proporcionalidad",
                            "Mitos sobre LET vs. eutanasia",
                            "ONR en el perioperatorio",
                            "Reconsideración requerida",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-conamed-marco-legal",
                            "Marco normativo y bioético en México: expediente NOM-004, consentimiento informado, responsabilidad profesional y voluntad anticipada.",
                        ),
                        "puntos": [
                            "La limitación o adecuación del esfuerzo terapéutico (LET) consiste en acordar con el paciente o su familia y el equipo multidisciplinario no iniciar o retirar medidas de soporte vital extraordinarias (ventilación mecánica invasiva, vasopresores máximos, diálisis o cirugía agresiva) cuando resultan médicamente fútiles o desproporcionadas frente a un pronóstico irreversible. En cirugía, reconocer cuándo NO operar ante enfermedad terminal avanzada expresa madurez clínica y no maleficencia.",
                            "La LET o el rechazo informado de un tratamiento por un paciente capaz NO equivale a eutanasia ni a abandono médico: permite el curso natural de la enfermedad respetando la dignidad humana y mantiene en todo momento analgesia opioide adecuada, control de disnea, náusea o delirio, higiene, confort físico y acompañamiento paliativo integral para paciente y familia.",
                            "Cuando un paciente en cuidados paliativos con orden previa de no reanimar (ONR/DNR) requiere una cirugía sintomática para aliviar sufrimiento (derivación digestiva por obstrucción intestinal, colocación de PEG o fijación de fractura patológica), tanto el American College of Surgeons (ACS) como la American Society of Anesthesiologists (ASA) prohíben suspender automáticamente de forma unilateral la ONR al ingresar a quirófano por vulnerar su autonomía.",
                            "El estándar ético ACS/ASA es la 'reconsideración requerida' preoperatoria: cirujano, anestesiólogo y paciente o representante acuerdan y documentan explícitamente si la ONR tendrá suspensión temporal definida, modificación dirigida a procedimientos específicos (aceptando intervenciones reversibles inducidas por la anestesia pero rechazando compresiones torácicas o desfibrilación) o modificación dirigida a metas y valores del paciente, restableciéndola plenamente al egresar de recuperación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente oncológica en cuidados paliativos con orden ONR vigente requiere gastroyeyunoanastomosis paliativa por obstrucción maligna. ¿Puede el equipo suspender automáticamente su ONR al entrar a quirófano?",
                            "respuesta": "No. Según ACS y ASA la suspensión automática vulnera la autonomía; debe realizarse una reconsideración requerida preoperatoria con la paciente y anestesiología para documentar el alcance exacto (por metas o procedimientos) y reactivar la ONR al salir de recuperación.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de bioética y seguridad quirúrgica (R2)",
                    "columnas": ["Escenario ético / seguridad", "Estándar normativo o guía", "Acción obligatoria del cirujano", "Error crítico a evitar"],
                    "filas": [
                        ["Prevención sitio incorrecto", "Lista OMS + Protocolo Universal", "Marcado despierto con iniciales + Time Out activo", "Delegar marcaje o iniciar sin pausa real"],
                        ["Faltante en conteo gasas", "Seguridad quirúrgica / never events", "Detener cierre, reexplorar y Rx intraoperatoria completa", "Cerrar asumiendo 'error de conteo inicial'"],
                        ["Error quirúrgico con daño", "Veracidad + NOM-004 + segunda víctima", "Divulgación honesta oportuna, registro objetivo y soporte", "Ocultar hechos, alterar notas o culpar colegas"],
                        ["Sesión de morbimortalidad", "Cultura justa + modelo de Reason (ACR)", "Clasificar Clavien-Dindo y diseñar barreras sistémicas", "Juicio punitivo público sin acciones de mejora"],
                        ["Paciente con ONR a quirófano", "Declaraciones ACS / ASA", "Reconsideración requerida documentada (metas/alcance)", "Suspender la ONR de forma automática unilateral"],
                    ],
                },
                "banderas_rojas": [
                    "Cerrar la cavidad abdominal ante una discrepancia no resuelta en el conteo de gasas o compresas sin tomar una radiografía intraoperatoria completa.",
                    "Alterar, tachar o reescribir retrospectivamente notas del expediente clínico tras un evento adverso en lugar de redactar un registro objetivo conforme a NOM-004.",
                    "Ocultar un error quirúrgico al paciente/familia o culpar defensivamente a otros integrantes del equipo durante la comunicación del evento adverso.",
                    "Retrasar una laparotomía salvadora en un paciente inconsciente en choque hemorrágico esperando la firma de un familiar cuando aplica la excepción de urgencia vital.",
                    "Suspender unilateral y automáticamente una orden previa de no reanimar (ONR) al llevar a un paciente paliativo a quirófano sin reconsideración requerida previa.",
                    "Conducir sesiones de morbimortalidad con cultura punitiva de culpa y vergüenza que inhibe el reporte de complicaciones y oculta fallas latentes del sistema.",
                ],
                "perlas": [
                    "La Lista de Verificación de Cirugía Segura de la OMS solo reduce mortalidad cuando las tres pausas (Sign In, Time Out, Sign Out) se ejecutan con participación verbal activa.",
                    "Ante cualquier discrepancia en el conteo de compresas o agujas en un paciente estable, la radiografía intraoperatoria completa es obligatoria antes de salir de quirófano.",
                    "La divulgación honesta y empática de un error quirúrgico cumple el deber ético de veracidad, protege la relación médico-paciente y reduce la litigiosidad.",
                    "Según el modelo del queso suizo de Reason, las sesiones M&M deben identificar fallas latentes del sistema y crear barreras duraderas, no señalar culpables.",
                    "Apoyar sin estigma a la 'segunda víctima' tras un desenlace grave previene el agotamiento del residente y fortalece la seguridad de los pacientes futuros.",
                    "Toda orden de no reanimar (ONR) en un paciente que ingresa a cirugía paliativa exige una reconsideración requerida preoperatoria con metas explícitas y documentadas.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el temario de Cirugía General R2 con el bloque que sostiene toda tu carrera como cirujano: la bioética quirúrgica y la seguridad del paciente. Hoy recorrerás desde la lista de verificación de la OMS y el manejo de textilomas hasta la divulgación honesta de errores, sesiones M&M sin cultura punitiva y dilemas de consentimiento y ONR.",
                "puentes": [
                    "Empecemos dentro del quirófano revisando cómo las tres pausas de la OMS y el marcado preoperatorio previenen errores de sitio y salvan vidas.",
                    "A continuación dominaremos el protocolo innegociable ante discrepancias en el conteo de gasas e instrumental para erradicar cuerpos extraños retenidos.",
                    "Abordemos ahora uno de los momentos más difíciles de la práctica: cómo divulgar con veracidad un error quirúrgico, documentarlo bajo NOM-004 y acompañar a la segunda víctima.",
                    "Transformemos las sesiones de morbimortalidad aplicando la cultura justa, el modelo del queso suizo de Reason y una taxonomía objetiva orientada al análisis causa-raíz.",
                    "Revisemos los fundamentos éticos y legales del consentimiento informado en cirugía electiva frente a la excepción de urgencia vital en pacientes sin capacidad.",
                    "Cerraremos analizando la adecuación del esfuerzo terapéutico y el manejo ético de las órdenes de no reanimar en quirófano bajo el estándar de reconsideración requerida.",
                ],
                "cierre": "Un gran cirujano no es quien jamás enfrenta una complicación, sino quien construye sistemas seguros, actúa con transparencia ética ante el error y respeta siempre la autonomía y dignidad de cada paciente.",
            },
            "tarjetas": [
                card("¿Cuáles son las tres pausas obligatorias de la Lista de Verificación de Cirugía Segura de la OMS y en qué momento ocurre cada una?", "Sign In (antes de inducción anestésica), Time Out (antes de incisión cutánea) y Sign Out (antes de que el paciente abandone el quirófano)."),
                card("¿Qué regla práctica rige el marcado del sitio quirúrgico para prevenir cirugía en lado o sitio incorrecto?", "Debe hacerlo el cirujano con marcador indeleble (preferentemente sus iniciales, nunca una 'X') con el paciente despierto y participativo ANTES de la sedación."),
                card("Ante una discrepancia no resuelta en el conteo de gasas o compresas en un paciente estable, ¿cuál es la conducta obligatoria antes de salir del quirófano?", "Detener el cierre, reexplorar sistemáticamente la cavidad, campos y cubetas, y tomar una radiografía intraoperatoria completa que cubra toda el área operatoria."),
                card("¿Cómo se distingue el empaquetamiento de control de daños de un evento centinela por cuerpo extraño retenido?", "El empaquetamiento es intencional y terapéutico; exige anunciar y registrar el número exacto de compresas en nota posoperatoria, enfermería y UCI para su retiro verificado."),
                card("¿Qué cuatro elementos éticos deben incluirse en la divulgación oportuna de un error quirúrgico al paciente y su familia?", "Hechos objetivos verificados sin ocultamiento, empatía y disculpa sincera, plan terapéutico inmediato para mitigar daño y compromiso de análisis sistémico preventivo."),
                card("Conforme a la NOM-004-SSA3-2012, ¿cómo debe documentarse un evento adverso quirúrgico en el expediente clínico?", "De forma objetiva, cronológica, veraz, legible, sin tachaduras ni alteraciones retrospectivas y sin juicios punitivos; el análisis causa-raíz se registra en calidad institucional."),
                card("¿A quién se refiere el concepto de 'segunda víctima' tras un error quirúrgico grave y qué respuesta institucional requiere?", "Al profesional de la salud afectado emocionalmente por el evento adverso; requiere apoyo estructurado entre pares (peer support) no punitivo y acompañamiento psicológico."),
                card("¿Qué explica el modelo del queso suizo de James Reason en las sesiones de morbimortalidad (M&M)?", "Que los eventos adversos ocurren cuando se alinean fallas activas en la atención con condiciones latentes del sistema (fatiga, comunicación fragmentada, falta de barreras)."),
                card("¿En qué consiste la 'cultura justa' en seguridad quirúrgica?", "Distingue error humano involuntario (rediseño de sistema) y conducta de riesgo (coaching) de la conducta temeraria consciente (rendición de cuentas), eliminando el enfoque punitivo ciego."),
                card("¿Cuándo aplica la excepción por urgencia vital al consentimiento informado en cirugía de emergencia?", "En pacientes inconscientes o incapaces con riesgo inminente para la vida u órgano sin representante legal disponible; se opera por beneficencia y se documenta exhaustivamente."),
                card("¿Por qué la limitación del esfuerzo terapéutico (LET) no equivale a eutanasia ni a abandono médico?", "Porque suspende o no inicia intervenciones médicamente fútiles/desproporcionadas respetando el curso natural de la enfermedad, manteniendo siempre cuidados paliativos y analgesia."),
                card("Según las declaraciones de ACS y ASA, ¿qué conducta debe seguirse cuando un paciente con orden previa de no reanimar (ONR) requiere cirugía paliativa?", "Realizar una 'reconsideración requerida' preoperatoria con el paciente/representante para acordar y documentar el alcance exacto de la ONR (nunca suspenderla automáticamente)."),
            ],
            "preguntas": [
                preg(
                    "Antes de iniciar una hernioplastía inguinal derecha laparoscópica, el equipo se dispone a realizar la incisión cutánea sin haber confirmado verbalmente el lado marcado ni si se administró la profilaxis antibiótica. ¿Qué pausa de la Lista OMS se está omitiendo?",
                    [
                        "Sign In (Entrada)",
                        "Time Out (Pausa quirúrgica previa a la incisión)",
                        "Sign Out (Salida)",
                        "Debriefing posanestésico en sala de recuperación",
                    ],
                    1,
                    "La confirmación verbal por todo el equipo de identidad, sitio/lateralidad, procedimiento, profilaxis <=60 min y pasos críticos corresponde al Time Out antes de la incisión.",
                ),
                preg(
                    "Al cerrar una laparotomía urgente por hemoperitoneo en un paciente ya estabilizado, enfermería anuncia que falta una compresa. Tras 5 minutos de búsqueda manual el cirujano no la palpa y propone cerrar porque el conteo inicial pudo haberse equivocado. ¿Cuál es la conducta correcta basada en seguridad del paciente?",
                    [
                        "Suspender el cierre y tomar una radiografía intraoperatoria completa de abdomen/pelvis interpretada formalmente antes de sacar al paciente del quirófano",
                        "Cerrar la pared y solicitar un ultrasonido ambulatorio en 2 semanas",
                        "Anotar únicamente 'posible error de conteo inicial' sin realizar estudio de imagen",
                        "Administrar antibióticos por 14 días y observar evolución clínica",
                    ],
                    0,
                    "Toda discrepancia de conteo no resuelta en un paciente estable exige obligatoriamente radiografía intraoperatoria completa del campo antes de abandonar el quirófano.",
                ),
                preg(
                    "Durante una colecistectomía difícil ocurre una lesión parcial de la vía biliar principal que se repara adecuadamente en el mismo tiempo quirúrgico con especialista HPB. Al despertar la paciente, ¿cuál es la conducta ética y medicolegal apropiada?",
                    [
                        "Omitir mencionar la lesión para no preocupar a la familia porque ya quedó reparada",
                        "Culpar frente a la familia a la anatomía anómala y al residente ayudante",
                        "Realizar divulgación honesta, clara y empática explicando objetivamente la lesión, la reparación efectuada y el seguimiento, documentando verazmente conforme a NOM-004",
                        "Modificar la nota preoperatoria para añadir que ya existía lesión previa",
                    ],
                    2,
                    "La divulgación transparente y oportuna junto con el registro objetivo NOM-004 respeta la autonomía del paciente, permite vigilancia estrecha de estenosis tardía y reduce conflictos legales.",
                ),
                preg(
                    "Tras una complicación intraoperatoria grave que derivó en fallecimiento, un residente R2 involucrado presenta insomnio, culpa paralizante y temor a operar nuevamente. ¿Cómo se denomina este fenómeno y cuál es la respuesta institucional adecuada?",
                    [
                        "Negligencia inexcusable; suspenderlo sin diálogo y reprenderlo públicamente en M&M",
                        "Efecto Hawthorne; aumentarle guardias de castigo para que pierda el miedo",
                        "Falla latente irreversible; indicarle que abandone la especialidad quirúrgica",
                        "Fenómeno de la 'segunda víctima'; ofrecer apoyo estructurado entre pares no punitivo, análisis sistémico constructivo y acompañamiento psicológico",
                    ],
                    3,
                    "Reconocer y acompañar a la segunda víctima dentro de una cultura justa protege la salud mental del médico y mejora la cultura de seguridad del hospital.",
                ),
                preg(
                    "En una sesión de morbimortalidad (M&M) se analiza una dehiscencia anastomótica en un paciente que no recibió su dosis de profilaxis antibiótica antes de la incisión por un cambio de turno en quirófano y falta de Time Out efectivo. Bajo el modelo del queso suizo de Reason, ¿qué conclusión refleja un verdadero análisis causa-raíz?",
                    [
                        "Identificar las condiciones latentes (entrega de turno no estandarizada y omisión de pausa activa OMS) e implementar una barrera sistémica verificable con responsable y auditoría",
                        "Limitar la conclusión a reprender al residente de menor jerarquía y anotar 'tener más cuidado'",
                        "Declarar que fue mala suerte inevitable sin modificar ningún proceso hospitalario",
                        "Prohibir que el servicio vuelva a presentar complicaciones en sesiones futuras",
                    ],
                    0,
                    "El modelo de Reason y el ACR buscan corregir fallas latentes del sistema mediante barreras rediseñadas y auditables en vez de atribuir la causa únicamente a culpa individual.",
                ),
                preg(
                    "Un paciente de 78 años con cáncer pancreático metastásico en cuidados paliativos tiene una orden válida y vigente de no reanimar (ONR), pero desarrolla obstrucción duodenal sintomática y desea someterse a una gastroyeyunoanastomosis paliativa para poder beber líquidos y volver a casa. Según guías ACS/ASA, ¿cómo debe manejarse su ONR?",
                    [
                        "Suspender automáticamente la ONR al cruzar las puertas del quirófano sin avisar al paciente",
                        "Realizar una reconsideración requerida preoperatoria con el paciente y equipo para acordar y documentar el alcance exacto (por procedimiento o por metas) durante el perioperatorio",
                        "Negarle la cirugía paliativa a menos que renuncie definitivamente a su ONR para el resto de su vida",
                        "Dejar la decisión al criterio verbal del residente de anestesia si ocurre un paro en sala",
                    ],
                    1,
                    "ACS y ASA prohíben la suspensión automática de la ONR y exigen una reconsideración requerida dialogada y documentada antes de la cirugía.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones justifica éticamente intervenir quirúrgicamente sin consentimiento informado firmado previo bajo la excepción de urgencia vital?",
                    [
                        "Paciente consciente y orientado con apendicitis aguda que solicita 20 minutos para consultar a su esposa",
                        "Paciente adulto capaz testigo de Jehová que rechaza transfusión sanguínea en cirugía electiva",
                        "Paciente inconsciente en choque hemorrágico grado IV por rotura esplénica sin familiares ni representante legal localizable de inmediato",
                        "Paciente estable programado para colecistectomía electiva cuyo expediente perdió la hoja de consentimiento",
                    ],
                    2,
                    "Solo ante riesgo vital inmediato en un paciente sin capacidad de decidir y sin representante disponible aplica la excepción por urgencia vital, siempre documentada rigurosamente.",
                ),
                preg(
                    "En un paciente de 84 años con isquemia mesentérica total masiva irreversible, choque refractario con tres vasopresores y falla orgánica múltiple, el equipo quirúrgico y la familia acuerdan no realizar resección intestinal fútil e iniciar sedación y analgesia de confort. ¿Cómo se clasifica éticamente esta decisión?",
                    [
                        "Eutanasia activa directa prohibida por los códigos bioéticos",
                        "Abandono terapéutico por omitir medidas quirúrgicas extraordinarias",
                        "Violación del principio de beneficencia por no operar a cualquier costo",
                        "Limitación o adecuación del esfuerzo terapéutico (LET) proporcional, manteniendo siempre cuidados paliativos integrales",
                    ],
                    3,
                    "Abstenerse de una intervención quirúrgica fútil y desproporcionada asegurando analgesia y acompañamiento paliativo constituye adecuación/limitación del esfuerzo terapéutico éticamente sólida.",
                ),
            ],
            "caso": {
                "titulo": "Seguridad en quirófano, divulgación ética y ONR perioperatoria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Estás cerrando una laparotomía urgente por trauma abdominal cerrado (esplenectomía exitosa) en un paciente ya hemodinámicamente estable. Enfermería informa que falta una compresa en el conteo de cierre. Tras revisar visualmente el lecho esplénico durante dos minutos no la ves. ¿Cuál es tu decisión inmediata?",
                        "opciones": [
                            {"t": "Detener el cierre, realizar búsqueda sistemática de los cuatro cuadrantes y campos/cubetas, y solicitar radiografía intraoperatoria completa del abdomen antes de cerrar", "ok": True, "ir": "n2", "fb": "Adherencia total al protocolo de seguridad: ante cualquier discrepancia en paciente estable, la radiografía intraoperatoria es obligatoria."},
                            {"t": "Cerrar la pared abdominal confiando en que seguramente la compresa se cayó fuera del campo estéril", "ok": False, "ir": "n1", "fb": "Error centinela grave: asumir un error de conteo sin radiografía es la principal causa de textilomas retenidos."},
                            {"t": "Lavar el abdomen con 1 litro de solución salina y pedir una radiografía hasta la mañana siguiente en piso", "ok": False, "ir": "n1", "fb": "Inaceptable: si la compresa quedó dentro, someterías al paciente innecesariamente a una segunda anestesia y reoperación."},
                        ],
                    },
                    "n2": {
                        "texto": "La radiografía intraoperatoria localiza una compresa doblada detrás del ángulo esplénico del colon; la retiras de inmediato y el conteo final cierra exacto. Una semana después, en otro caso de tu servicio, ocurre una lesión iatrogénica menor de serosa duodenal que requirió reoperación al día 3 por fuga controlada. ¿Cómo deben manejar la comunicación con el paciente y la sesión M&M?",
                        "opciones": [
                            {"t": "Ocultar al paciente la relación con la primera cirugía y reprender públicamente al residente en M&M sin proponer cambios", "ok": False, "ir": "n2", "fb": "Doble falla ética y de seguridad: viola la veracidad y perpetúa una cultura punitiva que no corrige fallas del sistema."},
                            {"t": "Divulgar honestamente y con empatía lo sucedido, documentar objetivamente en expediente NOM-004, ofrecer apoyo de segunda víctima y realizar análisis causa-raíz en M&M (modelo de Reason) para mejorar barreras", "ok": True, "ir": "n3", "fb": "Respuesta ejemplar: combinas transparencia ética, registro legal riguroso, cuidado del equipo y aprendizaje sistémico real."},
                            {"t": "Borrar la nota operatoria original para evitar quejas y omitir el caso de la sesión de morbimortalidad", "ok": False, "ir": "n2", "fb": "Falta ética y legal gravísima: alterar el expediente vulnera la NOM-004 y destruye toda defensa profesional y confianza."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente valoras a una paciente de 75 años con cáncer ovárico avanzado y una orden vigente de no reanimar (ONR) que solicita cirugía paliativa para aliviar una obstrucción intestinal maligna dolorosa. ¿Cómo manejas su orden ONR antes de pasar a quirófano?",
                        "opciones": [
                            {"t": "Suspender automáticamente la ONR al entrar a quirófano porque 'nadie puede tener ONR en sala de operaciones'", "ok": False, "ir": "n3", "fb": "Contraindicado por ACS y ASA: la suspensión automática unilateral vulnera la autonomía de la paciente."},
                            {"t": "Rechazar operarla salvo que firme la revocación permanente de su ONR para todo el resto de su enfermedad", "ok": False, "ir": "n3", "fb": "Coercitivo y contrario a la bioética: el deseo de cirugía paliativa es plenamente compatible con mantener metas limitadas de reanimación."},
                            {"t": "Realizar una reconsideración requerida preoperatoria junto con anestesiología y la paciente, acordando y documentando claramente el alcance perioperatorio (por metas o procedimientos) y el restablecimiento de la ONR al egresar de recuperación", "ok": True, "ir": "fin", "fb": "Excelente juicio bioético: respetaste la autonomía de la paciente y cumpliste el estándar ACS/ASA de reconsideración requerida."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 7 de Cirugía General R2 completado con excelencia clínica, metodológica y bioética. Demostraste cultura de seguridad real, transparencia ante eventos adversos y respeto estricto a la autonomía del paciente.",
                    },
                },
            },
            "guias": [
                {"nombre": "WHO — Safe Surgery Saves Lives & Surgical Safety Checklist", "anio": 2009, "url": "https://www.who.int/teams/integrated-health-services/patient-safety/research/safe-surgery"},
                {"nombre": "PubMed — A Surgical Safety Checklist to Reduce Morbidity and Mortality in a Global Population (Haynes AB et al., NEJM)", "anio": 2009, "url": "https://pubmed.ncbi.nlm.nih.gov/19144931/"},
                {"nombre": "PubMed — Human Error: Models and Management (Reason J, BMJ)", "anio": 2000, "url": "https://pubmed.ncbi.nlm.nih.gov/10720363/"},
                {"nombre": "ACS — Statements on Principles & Advance Directives by Patients: Do Not Resuscitate in the Operating Room", "anio": 2014, "url": "https://www.facs.org/about-acs/statements/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(7, build_lessons(), anio="R2")
