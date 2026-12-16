"""Generador de Medicina Interna R1 Bloque 6: Nefrología, Infectología y Hematología Básica.
Produce apps/study/galeria/mi-r1-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r1-b6-svg-lra",
        "Lesión renal aguda (LRA): KDIGO, abordaje etiológico y criterios AEIOU",
        "Estadios KDIGO · Prerrenal vs Intrínseca vs Posrenal · FENa/FEUrea y sedimento · Diálisis urgente",
        [
            (
                "Criterios KDIGO",
                "Estadio 1: Cr +0.3 mg/dL en 48 h o 1.5–1.9x basal en 7 d · Estadio 2: 2.0–2.9x · Estadio 3: >=3.0x, Cr >=4.0 o TRR",
                "Criterio urinario: <0.5 mL/kg/h por 6–12 h (E1), >=12 h (E2), o <0.3 mL/kg/h >=24 h / anuria >=12 h (E3).",
            ),
            (
                "Prerrenal vs NTA",
                "Prerrenal: FENa <1 %, FEUrea <35 %, cilindros hialinos · NTA isquémica/tóxica: FENa >2 %, FEUrea >50 %, cilindros pardos",
                "Si el paciente recibe diuréticos de asa o tiazidas, FENa pierde especificidad: utiliza FEUrea (<35 % prerrenal vs >50 % NTA).",
            ),
            (
                "Otras Intrínsecas",
                "Glomerulonefritis: hematuria dismórfica y cilindros eritrocitarios · NIA: piuria estéril, cilindros leucocitarios y fármacos",
                "Descarta SIEMPRE causa posrenal mediante ultrasonido renal/vesical (hidronefrosis y residuo posmiccional) y suspende el 'Triple Whammy'.",
            ),
            (
                "TRR Urgente (AEIOU)",
                "Acidosis metabólica refractaria (pH <7.1) · Electrolitos (K+ refractario) · Intoxicaciones dializables · Overload · Uremia",
                "Uremia sintomática incluye pericarditis o derrame pericárdico urémico, encefalopatía/convulsiones y diátesis hemorrágica grave.",
            ),
        ],
        nota="Toda LRA hospitalaria exige tres acciones en la primera hora: descartar obstrucción con ultrasonido, revisar fármacos nefrotóxicos y vigilar potasio, pH y estado de volumen.",
    )
    write_clinical_svg(
        "mi-r1-b6-svg-erc",
        "Enfermedad renal crónica (ERC): KDIGO 2024, nefroprotección y complicaciones",
        "Estadificación G1–G5 x A1–A3 · Pilares nefroprotectores · Anemia renal · ERC-TMO · Referencia oportuna",
        [
            (
                "Definición KDIGO",
                "Anomalía estructural o funcional >=3 meses con impacto en salud: TFGe <60 mL/min/1.73 m² (CKD-EPI 2021 sin raza) o RAC >=30 mg/g",
                "Clasificación bidimensional obligatoria: categoría G (G1 >=90, G2 60–89, G3a 45–59, G3b 30–44, G4 15–29, G5 <15) + A1 (<30), A2 (30–300), A3 (>300).",
            ),
            (
                "Nefroprotección",
                "Control de TA (<120–130/80 mmHg) + IECA o ARA-II a dosis máxima tolerada + iSGLT2 (iniciar si TFGe >=20 mL/min) + estatina",
                "En nefropatía diabética con albuminuria persistente y K+ normal, añade finerenona; acepta caída inicial <=30 % de TFGe tras IECA/ARA o iSGLT2.",
            ),
            (
                "Anemia y ERC-TMO",
                "Anemia renal: descartar primero ferropenia (ferritina/TSAT) y reponer hierro; AEE solo con Hb <10 g/dL, meta 10–11.5 (nunca >13 g/dL)",
                "ERC-TMO: restringir fósforo dietético y quelantes si hiperfosfatemia, vigilar calcio, vitamina D (25-OH) y tendencia seriada de PTH intacta.",
            ),
            (
                "Referencia G4–G5",
                "Referir a Nefrología si TFGe <30 mL/min/1.73 m², RAC >=300 mg/g, caída rápida >=5 mL/min/año o riesgo KFRE a 5 años >=3–5 %",
                "Proteger venas de antebrazo no dominante para futura fístula arteriovenosa, vacunar contra VHB y educar en hemodiálisis, DP y trasplante.",
            ),
        ],
        nota="La creatinina aislada engaña: estadifica toda ERC con TFGe CKD-EPI 2021 y relación albúmina/creatinina urinaria (RAC) para frenar progresión y riesgo cardiovascular.",
    )
    write_clinical_svg(
        "mi-r1-b6-svg-sepsis",
        "Sepsis, choque séptico y uso racional de antimicrobianos (SSC 2021)",
        "Criterios Sepsis-3 · Paquete de la primera hora · Soporte vasopresor · Control de foco y PROA",
        [
            (
                "Sepsis-3 y Choque",
                "Sepsis = infección + disfunción orgánica potencialmente mortal (incremento agudo SOFA >=2 puntos; mortalidad intrahospitalaria >10 %)",
                "Choque séptico = sepsis + vasopresores para sostener PAM >=65 mmHg + lactato sérico >2 mmol/L pese a reanimación hídrica adecuada.",
            ),
            (
                "Paquete Hora 1",
                "1) Medir lactato (repetir si >2) · 2) >=2 sets de hemocultivos ANTES de antibióticos sin retrasarlos · 3) Antibióticos IV amplio espectro",
                "4) Cristaloides balanceados 30 mL/kg iniciales en hipotensión o lactato >=4 mmol/L guiados por respuesta dinámica a volumen · 5) Vasopresores si PAM <65.",
            ),
            (
                "Vasopresores / Esteroides",
                "Norepinefrina es 1.ª línea (iniciar periférico temporal si no hay CVC para PAM >=65) · Vasopresina 0.03 U/min como 2.ª línea",
                "Añadir hidrocortisona IV 200 mg/día (50 mg c/6 h o infusión) en choque séptico refractario con requerimiento sostenido de norepinefrina.",
            ),
            (
                "Control de Foco / PROA",
                "Drenaje de abscesos, desobstrucción urinaria/biliar o retiro de catéter infectado en <6–12 h; sin control de foco el antibiótico fracasa",
                "Reevaluar a las 48–72 h con cultivos: desescalar espectro, cambiar a vía oral cuando estabilice y acortar duración basada en evidencia.",
            ),
        ],
        nota="En choque séptico cada hora de retraso antibiótico incrementa la mortalidad; en sepsis sin choque con baja certeza diagnóstica puedes investigar hasta 3 horas antes de iniciar.",
    )
    write_clinical_svg(
        "mi-r1-b6-svg-infecciones",
        "Infecciones prevalentes en hospitalización: IVU, tejidos blandos, BRC y VIH",
        "IVU complicada/pielonefritis · Celulitis vs fascitis necrosante · Bacteriemia por catéter · VIH inicial",
        [
            (
                "IVU / Pielonefritis",
                "NO tratar bacteriuria asintomática salvo embarazo o procedimiento urológico con sangrado mucoso · Tomar urocultivo previo en IVU complicada",
                "Ajustar esquema empírico según riesgo de enterobacterias BLEE y solicitar ultrasonido/TC si fiebre >48–72 h, sepsis o sospecha de obstrucción.",
            ),
            (
                "Tejidos Blandos",
                "Celulitis no purulenta -> estreptococo beta-hemolítico (betalactámico) · Absceso/infección purulenta -> drenaje + cobertura SARM",
                "Alertas de fascitis necrosante: dolor desproporcionado, bulas hemorrágicas, crepitación, necrosis o choque -> cirugía urgente + vancomicina + piperacilina/meropenem + clindamicina.",
            ),
            (
                "Bacteriemia Catéter",
                "Diagnóstico: hemocultivo pareado (catéter + periférico) con tiempo diferencial de positividad (DTP) >=2 horas o cultivo cuantitativo >=3:1",
                "Retiro OBLIGATORIO del CVC en S. aureus, Candida spp., Pseudomonas aeruginosa, bacilos resistentes, choque séptico, tunelitis o tromboflebitis.",
            ),
            (
                "VIH Hospitalizado",
                "Prueba combinada 4.ª generación (Ag p24 + Ac VIH-1/2) -> confirmar y pedir CD4, carga viral, VHB/VHC, sífilis, IGRA/PPD y BH/PFH/Cr",
                "Profilaxis según CD4: <200 cel/uL -> TMP-SMX contra P. jirovecii; <100 + IgG Toxoplasma+ -> TMP-SMX; tamizar Ag criptocócico sérico si CD4 <100.",
            ),
        ],
        nota="Distingue siempre colonización de infección verdadera, drena o retira el foco mecánico antes de escalar antibióticos y nunca omitas el tamizaje de VIH en hospitalización.",
    )
    write_clinical_svg(
        "mi-r1-b6-svg-anemias-hemostasia",
        "Anemias y trastornos de la hemostasia básicos en Medicina Interna",
        "Algoritmo por VCM y reticulocitos · Trombocitopenia y HIT · TP/TTPa y mezclas 1:1 · Transfusión segura",
        [
            (
                "Algoritmo por VCM",
                "Microcítica (<80 fL): ferropenia (ferritina <30 ng/mL), enfermedad crónica o talasemia (Mentzer <13) · Normocítica (80–100 fL): reticulocitos",
                "Macrocítica (>100 fL): B12 (síntomas neurológicos) vs folato -> NUNCA dar solo ácido fólico sin descartar déficit de vitamina B12.",
            ),
            (
                "Reticulocitos / Hemólisis",
                "Índice reticulocitario >=2 % sugiere respuesta medular (hemorragia aguda o hemólisis); <2 % indica hipoproliferación (ERC, médula, déficit)",
                "Perfil de hemólisis: DHL alta, bilirrubina indirecta alta, haptoglobina indetectable y prueba de Coombs directa (autoinmune vs microangiopatía).",
            ),
            (
                "Trombocitopenia",
                "Paso 1 SIEMPRE: revisar frotis de sangre periférica para descartar pseudotrombocitopenia por EDTA (cúmulos plaquetarios) y esquistocitos",
                "Diferenciar consumo (CID, PTT/SHU con esquistocitos), inmune (PTI), secuestro esplénico e inducida por heparina (HIT: puntaje 4Ts >=4 -> suspender toda heparina).",
            ),
            (
                "Coagulación / Transfusión",
                "TP/INR evalúa vía extrínseca (factor VII) · TTPa evalúa vía intrínseca (VIII, IX, XI, XII) · Mezcla 1:1: corrige = déficit; no corrige = inhibidor",
                "Umbrales seguros: CE si Hb <7 g/dL (<8 en SCA o cirugía cardiaca/ortopédica); plaquetas <10,000 profilaxis, <50,000 sangrado activo/cirugía.",
            ),
        ],
        nota="El frotis de sangre periférica y el índice de reticulocitos corregido resuelven más diagnósticos hematológicos que baterías costosas solicitadas sin orientación.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b6-lesion-renal-aguda",
            "numero": 1,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Lesión renal aguda (LRA)",
            "subtitulo": "Definición KDIGO, abordaje prerrenal/intrínseco/posrenal, índices urinarios, nefrotoxicidad y criterios urgentes de diálisis",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estadios KDIGO de LRA, fisiopatología prerrenal/NTA/NIA/posrenal, FENa vs FEUrea, sedimento urinario y mnemotecnia AEIOU",
            "preguntaInicial": "Un varón de 68 años hospitalizado por celulitis con enalapril, hidroclorotiazida y ketorolaco eleva creatinina de 1.0 a 2.6 mg/dL en 48 h con diuresis de 25 mL/h: ¿qué estadio KDIGO cumple, cómo distingues prerrenal de necrosis tubular aguda si recibió furosemida y qué hallazgo obliga a terapia de reemplazo renal urgente?",
            "resumen": {
                "intro": "La lesión renal aguda (LRA) complica entre el diez y el veinte por ciento de las hospitalizaciones médicas y supera el cincuenta por ciento en unidades de cuidados intensivos, multiplicando la mortalidad intrahospitalaria, la estancia y el riesgo futuro de enfermedad renal crónica. Para el residente de primer año de Medicina Interna, identificar precozmente una elevación discreta de creatinina o una caída sostenida de la diuresis, clasificar la causa en prerrenal, intrínseca o posrenal, retirar nefrotóxicos sin demora y reconocer cuándo existe indicación urgente de terapia de reemplazo renal constituye una competencia clínica esencial de cada guardia.",
                "secciones": [
                    {
                        "titulo": "Definición operativa y estadificación KDIGO de la lesión renal aguda",
                        "rotulos": [
                            "Criterios diagnósticos KDIGO",
                            "Estadios 1, 2 y 3 por creatinina y diuresis",
                            "Limitaciones de la creatinina sérica",
                            "Importancia de conocer la creatinina basal",
                            "Oliguria real vs retención urinaria",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-lra",
                            "Criterios KDIGO de lesión renal aguda, diferenciación etiológica con índices urinarios y criterios AEIOU para diálisis urgente.",
                        ),
                        "puntos": [
                            "La guía KDIGO define lesión renal aguda por cualquiera de tres criterios: aumento de creatinina sérica >=0.3 mg/dL en 48 horas, incremento >=1.5 veces la basal en los últimos siete días, o diuresis <0.5 mL/kg/hora durante al menos seis horas.",
                            "La gravedad se clasifica tomando el peor criterio entre creatinina y diuresis: Estadio 1 equivale a creatinina 1.5–1.9x basal (o +0.3 mg/dL) o diuresis <0.5 mL/kg/h por 6–12 h; Estadio 2 a 2.0–2.9x basal o <0.5 mL/kg/h por >=12 h; Estadio 3 a >=3.0x basal, creatinina >=4.0 mg/dL, inicio de TRR, diuresis <0.3 mL/kg/h por >=24 h o anuria >=12 h.",
                            "La creatinina es un marcador tardío: exige perder cerca de la mitad de la filtración para elevarse, tarda 24–48 horas en reflejar una caída abrupta y subestima el daño en ancianos sarcopénicos, cirróticos, desnutridos o sobrecargados de volumen.",
                            "Confirmar la creatinina basal revisando laboratorios de los últimos 3 a 12 meses distingue una LRA de novo, una LRA sobre ERC previa o una ERC avanzada no diagnosticada; sin basal previa, apóyate en la evolución diaria y el tamaño renal ecográfico.",
                            "Ante cualquier reporte de oliguria en piso, antes de indicar bolos de líquidos o diuréticos, descarta globo vesical, sonda Foley obstruida o acodada y calcula el gasto urinario real por peso ideal en kilogramos.",
                        ],
                    },
                    {
                        "titulo": "Abordaje sistemático: diferenciación prerrenal, intrínseca y posrenal",
                        "rotulos": [
                            "Fisiopatología y causas prerrenales",
                            "Descarte obligatorio de causa posrenal",
                            "Necrosis tubular aguda (NTA) isquémica y tóxica",
                            "Nefritis intersticial aguda (NIA)",
                            "Glomerulonefritis y microangiopatía trombótica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-nefrona-lra-erc",
                            "Anatomía funcional de la nefrona ilustrando los sitios de daño prerrenal, tubular, intersticial, glomerular y obstructivo.",
                        ),
                        "puntos": [
                            "La LRA prerrenal responde a hipoperfusión con parénquima intacto: ocurre por hipovolemia verdadera (diarrea, hemorragia, diuréticos), bajo volumen circulante efectivo (insuficiencia cardiaca, cirrosis, sepsis) o alteración de la autorregulación arteriolar por AINE, IECA, ARA-II o inhibidores de calcineurina.",
                            "La LRA posrenal obedece a obstrucción uretral/vesical (hiperplasia prostática, coágulos, vejiga neurogénica) o ureteral bilateral (o en riñón único por litiasis, fibrosis retroperitoneal o tumores pélvicos); exige ultrasonido renal y vesical temprano para descartar hidronefrosis y medir residuo posmiccional.",
                            "La necrosis tubular aguda (NTA) domina en hospitalización y resulta de isquemia prolongada (choque séptico o prerrenal sostenido) o nefrotoxinas endógenas (mioglobina, hemoglobina, cadenas ligeras de mieloma, ácido úrico) y exógenas (aminoglucósidos, vancomicina, cisplatino, anfotericina B, contraste yodado).",
                            "La nefritis intersticial aguda (NIA) suele ser inmunoalérgica por fármacos (betalactámicos, IBP, AINE, sulfonamidas, rifampicina, inhibidores de punto de control); la tríada clásica de fiebre, exantema y eosinofilia ocurre en <15 %, por lo que debe sospecharse ante deterioro subagudo tras un fármaco nuevo.",
                            "Las glomerulonefritis agudas y microangiopatías trombóticas (PTT, SHU, crisis hipertensiva maligna) exigen valoración urgente por Nefrología: sospecha glomerulonefritis ante hipertensión de novo, edema, hematuria glomerular y proteinuria, y microangiopatía ante trombocitopenia, esquistocitos y DHL elevada.",
                        ],
                    },
                    {
                        "titulo": "Interpretación clínica de FENa, FEUrea y sedimento urinario",
                        "rotulos": [
                            "Cuándo y cómo interpretar la FENa",
                            "Utilidad decisiva de la FEUrea con diuréticos",
                            "Sedimento urinario en prerrenal vs NTA",
                            "Hallazgos del sedimento en GN y NIA",
                            "Cristaluria, mioglobinuria y discrepancia tira-microscopía",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-lra",
                            "Comparativa práctica de índices urinarios (FENa y FEUrea) y hallazgos microscópicos clave en el sedimento urinario.",
                        ),
                        "puntos": [
                            "La fracción excretada de sodio (FENa = [NaU x CrS] / [NaS x CrU] x 100) evalúa la avidez tubular por sodio en oliguria sin diuréticos: FENa <1 % (y NaU <20 mEq/L) orienta a LRA prerrenal con túbulos intactos, mientras FENa >2 % (NaU >40 mEq/L) sugiere pérdida reabsortiva por NTA.",
                            "Los diuréticos elevan falsamente la FENa simulando NTA, mientras el contraste, la rabdomiólisis, la sepsis temprana y las glomerulonefritis pueden dar FENa <1 % pese a daño intrínseco; en usuarios de diuréticos utiliza la fracción excretada de urea (FEUrea), independiente de asa y tiazidas (<35 % prerrenal vs >50 % NTA).",
                            "El sedimento urinario fresco aporta mayor certeza diagnóstica: un sedimento blando con cilindros hialinos apoya LRA prerrenal o posrenal, mientras que abundantes cilindros granulosos pardos ('lodosos') y células epiteliales tubulares confirman prácticamente necrosis tubular aguda.",
                            "Los eritrocitos dismórficos (acantocitos) y cilindros eritrocitarios indican lesión glomerular (solicitando C3/C4, ANCA y anti-MBG); la piuria estéril con cilindros leucocitarios y eosinofiluria ocasional orienta a nefritis intersticial aguda, aunque la eosinofiluria aislada tiene bajo rendimiento diagnóstico.",
                            "Vigila la disociación tira reactiva-microscopía: sangre positiva intensa sin eritrocitos en el microscopio delata mioglobinuria (rabdomiólisis con CPK alta) o hemoglobinuria; asimismo, cristales de ácido úrico, oxalato de calcio (etilenglicol) o aciclovir/metotrexato orientan directamente a la etiología.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 72 años con insuficiencia cardiaca congestiva recibe furosemida IV y presenta elevación de creatinina de 1.1 a 2.3 mg/dL. Su FENa resulta en 2.8 %, su FEUrea en 24 % y el sedimento muestra solo cilindros hialinos. ¿Qué mecanismo explica mejor su LRA?",
                            "respuesta": "LRA prerrenal por hipoperfusión o sobredepleción diurética: la furosemida elevó falsamente la FENa al bloquear la reabsorción tubular de sodio, mientras que la FEUrea <35 % y el sedimento blando con cilindros hialinos confirman integridad tubular.",
                        },
                    },
                    {
                        "titulo": "Prevención de nefrotoxicidad, manejo de fluidos y ajuste farmacológico",
                        "rotulos": [
                            "Suspensión del 'Triple Whammy' y nefrotóxicos",
                            "Prevención de lesión renal asociada a contraste IV",
                            "Elección y dosificación segura de cristaloides",
                            "Papel real de la furosemida y la dopamina",
                            "Ajuste dinámico de fármacos durante la LRA",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-nefrona-lra-erc",
                            "Autorregulación arteriolar aferente y eferente en el glomérulo: efecto hemodinámico del Triple Whammy (AINE + IECA/ARA + diurético).",
                        ),
                        "puntos": [
                            "Interrumpe de inmediato el 'Triple Whammy' (AINE que vasoconstrictan la arteriola aferente + IECA/ARA-II que vasodilatan la eferente + diurético que depleta volumen), además de suspender o sustituir aminoglucósidos, ketorolaco, metformina (acidosis láctica) e iSGLT2 durante episodios agudos de hipoperfusión o sepsis.",
                            "Para prevenir lesión renal por contraste IV en alto riesgo (TFGe <30 o LRA activa), la medida probada es hidratación con cristaloides isotónicos (1 mL/kg/h desde 3–6 h antes hasta 6–12 h después) con el menor volumen de contraste iso-/hipoosmolar, sin retrasar estudios vitales; el ensayo PRESERVE descartó ventaja de N-acetilcisteína y bicarbonato.",
                            "Guía la reposición hídrica con evaluación hemodinámica dinámica: los cristaloides balanceados (Ringer lactato o Plasma-Lyte) disminuyen la acidosis hiperclorémica frente a grandes volúmenes de salina al 0.9 %, mientras los hidroxietilalmidones están contraindicados por elevar diálisis y mortalidad.",
                            "La furosemida NO previene la LRA, NO acelera la recuperación tubular ni reduce mortalidad; solo trata sobrecarga hídrica sintomática o ayuda al manejo del potasio si persiste respuesta diurética. La 'dopamina a dosis renal' es obsoleta y arritmogénica.",
                            "Durante LRA activa las fórmulas de TFGe (CKD-EPI) no son válidas porque la creatinina no está en estado estable: si sube rápidamente o hay anuria, asume TFG <10–15 mL/min para ajustar betalactámicos, vancomicina (por niveles/AUC), aciclovir, anticoagulantes (preferir heparina no fraccionada) y evitar morfina/meperidina.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones metabólicas e indicaciones urgentes de terapia de reemplazo renal",
                        "rotulos": [
                            "Mnemotecnia AEIOU de diálisis urgente",
                            "Hiperkalemia grave y protección miocárdica inmediata",
                            "Sobrecarga hídrica y acidosis metabólica refractarias",
                            "Uremia sintomática e intoxicaciones dializables",
                            "Inicio temprano vs diferido de TRR sin urgencias",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-lra",
                            "Indicaciones absolutas urgentes de terapia de reemplazo renal (AEIOU) y secuencia de estabilización inicial antes de hemodiálisis.",
                        ),
                        "puntos": [
                            "Las indicaciones absolutas urgentes de terapia de reemplazo renal (TRR) se recuerdan con la mnemotecnia AEIOU: Acidosis metabólica grave refractaria (habitualmente pH <7.10–7.15 sin respuesta a manejo médico), Electrolitos con hiperkalemia severa refractaria o con cambios electrocardiográficos, Intoxicaciones por sustancias dializables, Overload (sobrecarga de volumen con edema pulmonar refractario a diuréticos) y Uremia sintomática manifiesta.",
                            "Ante hiperkalemia grave (>6.0–6.5 mEq/L o con ondas T picudas, prolongación PR o ensanchamiento QRS), estabiliza de inmediato la membrana cardiaca con gluconato de calcio al 10 % intravenoso (1–2 g en 2–5 minutos), redistribuye potasio hacia el espacio intracelular con insulina regular IV más dextrosa (vigilando hipoglucemia durante 4–6 horas) y salbutamol nebulizado, y promueve eliminación real mediante diuréticos de asa si hay diuresis, quelantes modernos (ciclosilicato de sodio y zirconio) o hemodiálisis urgente.",
                            "La sobrecarga hídrica con edema agudo pulmonar que no responde a una prueba adecuada de furosemida IV (p. ej. prueba de estrés con furosemida 1.0–1.5 mg/kg sin superar 200 mL de orina en 2 horas) exige ultrafiltración oportuna; en acidosis metabólica grave (pH <7.20 con bicarbonato bajo) asociada a LRA estadio 2–3, el ensayo BICAR-ICU mostró que el bicarbonato de sodio IV puede reducir la necesidad de TRR y mortalidad mientras se corrige la causa de fondo.",
                            "Las manifestaciones de uremia sintomática que exigen diálisis urgente son pericarditis o derrame pericárdico urémico (riesgo de taponamiento cardiaco, contraindicando anticoagulación sistémica en el circuito), encefalopatía urémica (asterixis, confusión progresiva, mioclonías o convulsiones) y sangrado clínicamente significativo por disfunción plaquetaria urémica; entre las intoxicaciones dializables destacan metanol, etilenglicol, litio, salicilatos, metformina con acidosis láctica grave y ácido valproico.",
                            "En ausencia de criterios AEIOU urgentes, grandes ensayos aleatorizados multicéntricos (AKIKI, IDEAL-ICU y STARRT-AKI) demostraron que una estrategia acelerada o sistemáticamente precoz de inicio de TRR NO disminuye la mortalidad a 90 días y sí incrementa los eventos adversos relacionados con el catéter, hipotensión intradiálisis y dependencia prolongada de diálisis, respaldando la vigilancia estrecha hasta confirmar necesidad real o ausencia de recuperación.",
                        ],
                    },
                    {
                        "titulo": "Seguimiento, recuperación renal y prevención de progresión a ERC",
                        "rotulos": [
                            "Monitorización diaria en el pase de visita",
                            "Prueba de estrés con furosemida (FST)",
                            "Manejo de la fase poliúrica posobstructiva",
                            "Reintroducción segura de fármacos cardioprotectores",
                            "Seguimiento post-alta a los 90 días",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-nefrona-lra-erc",
                            "Transición de lesión renal aguda a recuperación completa o enfermedad renal crónica según vigilancia y nefroprotección posalta.",
                        ),
                        "puntos": [
                            "En el pase de visita diario de todo paciente con LRA registra obligatoriamente balance hídrico estricto, peso diario, diuresis horaria o por turno, tendencia de creatinina, urea, potasio, bicarbonato y fósforo, además de una revisión activa de la hoja de medicamentos para verificar que no se hayan reinstalado AINE, aminoglucósidos o dosis plenas de fármacos de eliminación renal.",
                            "En pacientes euvolémicos con LRA estadio 1 o 2 en quienes dudas si progresarán a estadio 3 o requerirán diálisis, la prueba de estrés con furosemida (1.0 mg/kg IV en pacientes sin uso previo o 1.5 mg/kg IV en usuarios crónicos de diuréticos) posee alto valor predictivo: producir menos de 200 mL de orina en las siguientes dos horas identifica deterioro tubular severo y alta probabilidad de progresión.",
                            "Tras liberar una obstrucción urinaria bilateral o en riñón único mediante sonda vesical o nefrostomía, vigila estrechamente la diuresis posobstructiva (diuresis >200 mL/hora por dos horas consecutivas o >3 litros en 24 horas): aunque inicialmente suele ser fisiológica por eliminación de sobrecarga de volumen y urea, puede volverse patológica y provocar hipovolemia, hiponatremia, hipokalemia e hipomagnesemia graves que requieren reposición controlada con solución salina al 0.45 % y electrolitos.",
                            "Un error frecuente al egreso hospitalario es dejar suspendidos indefinidamente los fármacos modificadores de enfermedad como IECA, ARA-II, iSGLT2 o metformina después de una LRA resuelta: una vez que el paciente recupera estabilidad hemodinámica y la función renal retorna cerca de su basal, planifica la reintroducción escalonada con control de creatinina y potasio en una a dos semanas para no privarlo de protección cardiovascular y renal.",
                            "Todo sobreviviente de LRA estadio 2 o 3 (o cualquier episodio que requirió TRR) debe egresar con nota de alta que especifique el episodio de LRA, medidas para evitar AINE y automedicación, y cita de seguimiento ambulatorio con creatinina y relación albúmina/creatinina urinaria a los tres meses (90 días) para detectar precozmente enfermedad renal crónica de novo o progresiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 74 años con LRA posrenal por hiperplasia prostática es sondado y elimina 450 mL de orina por hora durante las primeras 4 horas, desarrollando mareo, hipotensión ortostática y potasio de 3.1 mEq/L. ¿Qué complicación ocurre y cuál es el manejo inmediato?",
                            "respuesta": "Diuresis posobstructiva patológica: requiere reposición intravenosa gradual equivalente al 50–75 % del gasto urinario horario (frecuentemente con NaCl al 0.45 % ajustado según sodio sérico), reposición de potasio y magnesio y vigilancia estricta de signos vitales y electrolitos cada 4–6 horas.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferenciación práctica de los tres grandes patrones de lesión renal aguda",
                    "columnas": ["Parámetro", "LRA Prerrenal", "NTA (Intrínseca)", "LRA Posrenal"],
                    "filas": [
                        ["FENa (sin diuréticos)", "<1 %", ">2 %", "Variable (<1 % inicial, luego >2 %)"],
                        ["FEUrea (útil con diuréticos)", "<35 %", ">50 %", "Variable"],
                        ["Na urinario (mEq/L)", "<20", ">40", "Variable"],
                        ["Sedimento urinario", "Blando, cilindros hialinos", "Cilindros granulosos pardos y células tubulares", "Blando o hematuria leve por sonda/lito"],
                        ["Acción inicial prioritaria", "Reanimación guiada y suspender nefrotóxicos", "Soporte hemodinámico, ajuste renal, vigilar AEIOU", "Ultrasonido renal/vesical y derivación urinaria"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar bolos repetidos de líquidos sin evaluar respuesta a volumen en un paciente con LRA anúrica o sobrecargado, precipitando edema agudo pulmonar.",
                    "Confiar en una FENa >2 % para diagnosticar necrosis tubular aguda en un paciente que recibió furosemida en las últimas 24 horas sin calcular la FEUrea.",
                    "Omitir el ultrasonido renal/vesical en un paciente mayor con LRA de causa poco clara y retrasar la descompresión de una obstrucción urinaria tratable.",
                    "Dejar metformina, AINE, dosis plenas de enoxaparina o morfina activos mientras la creatinina asciende rápidamente en piso.",
                ],
                "perlas": [
                    "Si el paciente recibió diuréticos, abandona la FENa y solicita FEUrea (<35 % sugiere prerrenal; >50 % sugiere necrosis tubular aguda).",
                    "Una tira reactiva muy positiva para sangre sin eritrocitos en el microscopio significa mioglobinuria o hemoglobinuria hasta demostrar lo contrario.",
                    "La furosemida NO cura ni previene la LRA; solo trata la sobrecarga de volumen sintomática y sirve como prueba pronóstica en pacientes euvolémicos.",
                    "Los ensayos STARRT-AKI y AKIKI demostraron que sin criterios AEIOU urgentes, iniciar diálisis de rutina en forma acelerada no reduce la mortalidad.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al primer tema del Bloque 6 de Medicina Interna R1: lesión renal aguda. En los próximos minutos revisaremos cómo diagnosticarla temprano con KDIGO, cómo distinguir sus mecanismos prerrenal, intrínseco y posrenal en la guardia y cuándo actuar de inmediato frente a complicaciones que exigen diálisis urgente.",
                "puentes": [
                    "Empecemos por la definición operativa y los tres estadios de gravedad KDIGO, así como las trampas de confiar en una creatinina aislada.",
                    "A continuación estructuraremos el diagnóstico diferencial entre causas prerrenales, posrenales e intrínsecas, desde la necrosis tubular aguda hasta la glomerulonefritis y la nefritis intersticial.",
                    "Ahora pasemos a la herramienta más rentable del piso: cómo interpretar correctamente FENa, FEUrea en presencia de diuréticos y el sedimento urinario al microscopio.",
                    "Revisemos enseguida la prevención de nefrotoxicidad, la suspensión del Triple Whammy, la profilaxis ante contraste intravenoso y el ajuste dinámico de medicamentos.",
                    "Después abordaremos las urgencias metabólicas y las indicaciones absolutas de terapia de reemplazo renal mediante la regla AEIOU.",
                    "Y cerraremos con el seguimiento diario en piso, la diuresis posobstructiva y la prevención de progresión a enfermedad renal crónica tras el alta.",
                ],
                "cierre": "Cada elevación de 0.3 mg/dL en la creatinina merece una evaluación ordenada: busca obstrucción con ultrasonido, revisa la hoja de medicamentos, interpreta el sedimento y protege al paciente de la hiperkalemia y la sobrecarga de volumen.",
            },
            "tarjetas": [
                card("¿Cuáles son los tres criterios KDIGO que definen lesión renal aguda (LRA)?", "Aumento de creatinina >=0.3 mg/dL en 48 horas, aumento >=1.5 veces la basal en 7 días, o diuresis <0.5 mL/kg/h durante >=6 horas."),
                card("¿Qué define una LRA KDIGO estadio 3?", "Creatinina >=3.0 veces la basal, creatinina >=4.0 mg/dL, inicio de TRR, diuresis <0.3 mL/kg/h durante >=24 horas o anuria >=12 horas."),
                card("¿Qué medicamentos componen el 'Triple Whammy' nefrotóxico?", "AINE (vasoconstricción aferente) + IECA o ARA-II (vasodilatación eferente) + diurético (depleción de volumen intravascular)."),
                card("¿Qué índice urinario debes usar en lugar de la FENa si el paciente recibió diuréticos de asa?", "La fracción excretada de urea (FEUrea): <35 % sugiere LRA prerrenal y >50 % orienta a necrosis tubular aguda."),
                card("¿Qué hallazgo del sedimento urinario es característico de la necrosis tubular aguda (NTA)?", "Cilindros granulosos pardos ('lodosos' o muddy brown casts) acompañados de células epiteliales tubulares renales."),
                card("¿Qué hallazgo microscópico urinario apunta de forma específica a glomerulonefritis aguda?", "Hematuria con eritrocitos dismórficos (acantocitos) y cilindros eritrocitarios."),
                card("¿Qué sugiere una tira reactiva positiva para sangre con ausencia de eritrocitos en el sedimento?", "Mioglobinuria (rabdomiólisis con elevación marcada de CPK) o hemoglobinuria por hemólisis intravascular."),
                card("¿Cuál es el estudio inicial indispensable para descartar LRA posrenal?", "Ultrasonido renal y vesical para identificar hidronefrosis bilateral (o en riñón único) y medir residuo posmiccional."),
                card("¿Cuál es la medida con mayor respaldo para prevenir nefropatía asociada a contraste IV en alto riesgo?", "Hidratación intravenosa con cristaloides isotónicos (salina 0.9 % o balanceada) y usar el mínimo volumen de contraste iso-/hipoosmolar."),
                card("¿Qué significan las letras AEIOU en las indicaciones urgentes de terapia de reemplazo renal?", "Acidosis refractaria, Electrolitos (hiperkalemia refractaria), Intoxicaciones dializables, Overload (sobrecarga refractaria) y Uremia sintomática."),
                card("¿Cuál es el primer fármaco IV que debes administrar ante hiperkalemia con cambios en el ECG?", "Gluconato de calcio al 10 % IV para estabilizar de inmediato la membrana miocárdica mientras se redistribuye y elimina el potasio."),
                card("¿Qué demostró la evidencia de STARRT-AKI y AKIKI sobre el momento de iniciar TRR sin criterios AEIOU?", "Que iniciar diálisis de forma rutinaria acelerada sin urgencias no reduce la mortalidad y aumenta hipotensión y dependencia de TRR."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 64 años con creatinina basal de 0.9 mg/dL hace dos meses ingresa por gastroenteritis grave; a las 36 horas su creatinina es 2.1 mg/dL y su diuresis de las últimas 10 horas ha sido 0.4 mL/kg/h. ¿Qué estadio KDIGO corresponde?",
                    [
                        "Estadio 1 porque la diuresis lleva menos de 12 horas",
                        "Estadio 2 porque su creatinina aumentó 2.3 veces la basal (rango 2.0–2.9 veces)",
                        "Estadio 3 porque duplicó la creatinina en menos de 48 horas",
                        "No cumple criterios de LRA porque la creatinina es menor a 4.0 mg/dL",
                    ],
                    1,
                    "Se clasifica según el peor criterio: 2.1 / 0.9 = 2.33 veces la basal, lo que corresponde a KDIGO estadio 2 (2.0–2.9x), aunque la diuresis esté en rango de estadio 1.",
                ),
                preg(
                    "Un paciente hospitalizado por insuficiencia cardiaca recibió 80 mg de furosemida IV hace 6 horas y presenta elevación aguda de creatinina. Su FENa es 3.1 %, la FEUrea es 26 % y el sedimento urinario solo muestra escasos cilindros hialinos. ¿Cuál es la interpretación más correcta?",
                    [
                        "Necrosis tubular aguda establecida confirmada por FENa >2 %",
                        "Nefritis intersticial aguda por furosemida",
                        "LRA prerrenal, pues la furosemida invalida la FENa mientras la FEUrea <35 % y el sedimento blando confirman túbulos intactos",
                        "Glomerulonefritis rápidamente progresiva",
                    ],
                    2,
                    "Los diuréticos de asa elevan artificialmente la FENa; la FEUrea (<35 %) permanece fiable y, junto a cilindros hialinos, respalda hipoperfusión prerrenal.",
                ),
                preg(
                    "Varón de 58 años que hace 10 días inició omeprazol y amoxicilina presenta creatinina en ascenso de 1.0 a 2.9 mg/dL, febrícula leve, piuria estéril con cilindros leucocitarios y urocultivo negativo. ¿Cuál es el diagnóstico más probable y la primera conducta?",
                    [
                        "Nefritis intersticial aguda inducida por fármacos; suspender de inmediato los medicamentos sospechosos",
                        "Pielonefritis aguda enfisematosa; iniciar meropenem",
                        "LRA prerrenal pura; administrar 3 litros de solución salina",
                        "Síndrome hepatorrenal; iniciar terlipresina",
                    ],
                    0,
                    "El antecedente farmacológico (betalactámico e IBP) con piuria estéril y cilindros leucocitarios orienta a NIA; la primera medida es retirar el fármaco causal.",
                ),
                preg(
                    "Paciente de 45 años rescatado tras aplastamiento prolongado presenta creatinina 3.4 mg/dL, potasio 5.9 mEq/L, CPK 48,000 U/L y EGO con tira reactiva 4+ para sangre pero solo 1 eritrocito por campo en el microscopio. ¿Cuál es el mecanismo predominante de su LRA?",
                    [
                        "Glomerulonefritis posestreptocócica",
                        "Obstrucción ureteral bilateral por coágulos",
                        "Necrosis tubular aguda tóxica por mioglobinuria secundaria a rabdomiólisis",
                        "Microangiopatía trombótica secundaria a hipertensión",
                    ],
                    2,
                    "La disociación tira positiva para sangre sin hematuria microscópica junto con CPK masiva define rabdomiólisis con daño tubular por mioglobina.",
                ),
                preg(
                    "Un paciente de 71 años con ERC G3b (TFGe 34 mL/min) requiere urgentemente una angio-TC pulmonar contrastada por alta sospecha de tromboembolia pulmonar submasiva. ¿Cuál es la conducta nefroprotectora basada en evidencia?",
                    [
                        "Administrar N-acetilcisteína oral y suspender el estudio por 72 horas",
                        "Indicar una sesión profiláctica de hemodiálisis inmediatamente después de la tomografía",
                        "Administrar manitol y dopamina a dosis renal antes del contraste",
                        "Realizar el estudio sin demora injustificada, prehidratando con cristaloides isotónicos si no hay congestión y usando el menor volumen de contraste iso- o hipoosmolar",
                    ],
                    3,
                    "Nunca debe retrasarse un estudio diagnóstico vital; la expansión controlada con cristaloides isotónicos es la única medida con respaldo sólido, mientras NAC y diálisis profiláctica no previenen LRA.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos constituye una indicación ABSOLUTA y URGENTE de terapia de reemplazo renal en un paciente con LRA estadio 3?",
                    [
                        "Creatinina sérica de 4.6 mg/dL en un paciente asintomático, euvolémico, con K+ 4.7 mEq/L y pH 7.36",
                        "FENa de 4.2 % con cilindros granulosos pardos en el sedimento",
                        "Diuresis de 35 mL/hora tras una dosis única de furosemida",
                        "Frote pericárdico nuevo con derrame pericárdico moderado atribuido a uremia",
                    ],
                    3,
                    "La pericarditis urémica forma parte de la 'U' de AEIOU y exige hemodiálisis urgente (idealmente sin heparina) por riesgo de taponamiento cardiaco.",
                ),
                preg(
                    "Varón de 67 años con LRA anúrica presenta potasio sérico de 6.9 mEq/L y electrocardiograma con ondas T picudas y QRS ensanchado a 135 ms. ¿Cuál es la primera medida terapéutica inmediata?",
                    [
                        "Gluconato de calcio al 10 % IV lento para estabilizar el miocardio, seguido de insulina regular + dextrosa y preparación para hemodiálisis urgente",
                        "Poliestireno sulfonato de sodio oral como única intervención y repetir potasio en 6 horas",
                        "Furosemida 20 mg vía oral y esperar diuresis",
                        "Bicarbonato de sodio oral sin monitoreo electrocardiográfico",
                    ],
                    0,
                    "Con alteraciones en el ECG, la prioridad absoluta es estabilizar la membrana miocárdica con calcio IV de efecto inmediato, redistribuir K+ con insulina/dextrosa y gestionar eliminación definitiva.",
                ),
                preg(
                    "Respecto al uso de furosemida en la lesión renal aguda hospitalaria, ¿cuál afirmación es correcta?",
                    [
                        "Acelera la regeneración del epitelio tubular y reduce la mortalidad a 28 días",
                        "Debe indicarse en todos los pacientes con creatinina >2.0 mg/dL para convertir LRA oligúrica en no oligúrica",
                        "No previene la LRA ni reduce la mortalidad, pero es útil para tratar la sobrecarga de volumen y como prueba de estrés pronóstica en pacientes euvolémicos",
                        "Está absolutamente contraindicada en cualquier paciente con edema pulmonar agudo y creatinina elevada",
                    ],
                    2,
                    "La furosemida no modifica el curso biológico de la LRA, pero controla la sobrecarga hídrica sintomática y ayuda a predecir progresión mediante la prueba de estrés con furosemida.",
                ),
            ],
            "caso": {
                "titulo": "Guardia en Medicina Interna: LRA multifactorial en adulto mayor hospitalizado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en piso a un varón de 70 años hipertenso y diabético hospitalizado hace 48 horas por celulitis en pierna izquierda, manejado con vancomicina, piperacilina-tazobactam y ketorolaco para dolor, manteniendo sus antihipertensivos habituales (losartán e hidroclorotiazida). Hoy enfermería reporta diuresis de 120 mL en las últimas 8 horas (peso 75 kg), presión arterial 96/58 mmHg y creatinina que subió de 1.1 mg/dL al ingreso a 2.5 mg/dL. ¿Cuál es tu acción inicial más completa?",
                        "opciones": [
                            {
                                "t": "Clasificarlo como LRA KDIGO estadio 2, suspender de inmediato ketorolaco, losartán e hidroclorotiazida ('Triple Whammy'), revisar posibilidad de sustituir vancomicina + piperacilina-tazobactam, solicitar ultrasonido vesical/renal, electrolitos, gasometría, EGO con sedimento y FEUrea, y administrar cristaloide balanceado guiado por respuesta hemodinámica",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Abordaje integral de primer nivel: retiraste los nefrotóxicos activos (incluida la sinergia nefrotóxica vancomicina + piperacilina-tazobactam), evaluaste obstrucción y solicitaste estudios precisos considerando el uso reciente de tiazida.",
                            },
                            {
                                "t": "Administrar un bolo de 80 mg de furosemida IV para forzar diuresis y continuar ketorolaco y losartán hasta que lo valore Nefrología mañana",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: dar furosemida a un paciente hipotenso y posiblemente deplecionado empeora la hipoperfusión renal, y mantener el Triple Whammy acelera el daño tubular.",
                            },
                            {
                                "t": "Colocar un catéter de hemodiálisis de inmediato sin tomar ultrasonido, electrolitos ni probar reanimación hemodinámica",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Prematuro e inseguro: aún no has descartado causa prerrenal reversible ni obstrucción, y tampoco has documentado ningún criterio AEIOU de diálisis urgente.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El ultrasonido descarta hidronefrosis y globo vesical. Tras 1,000 mL de Ringer lactato la presión arterial sube a 116/70 mmHg, pero la diuresis sigue baja (15 mL/h). Llegan los resultados: FEUrea 58 %, sedimento con abundantes cilindros granulosos pardos y células epiteliales tubulares, creatinina 2.9 mg/dL, potasio 5.3 mEq/L y bicarbonato 19 mEq/L. ¿Cómo interpretas el cuadro y qué ajustas ahora?",
                        "opciones": [
                            {
                                "t": "Confirmas necrosis tubular aguda establecida (FEUrea >50 % y cilindros granulosos pardos); evitas sobrecargar con más bolos de líquidos innecesarios, ajustas antimicrobianos a función renal (cambiando el esquema nefrotóxico), instauras balance hídrico estricto y monitorizas potasio, pH y volumen",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente lectura clínica: reconociste la transición a NTA y evitaste la trampa de inundar de volumen a un paciente con túbulos ya lesionados.",
                            },
                            {
                                "t": "Administrar 4 litros más de solución salina al 0.9 % en las próximas 6 horas porque la creatinina siguió subiendo",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Peligroso: con NTA confirmada y oliguria, los bolos masivos de solución salina inducen acidosis hiperclorémica y edema agudo pulmonar.",
                            },
                            {
                                "t": "Iniciar dopamina en infusión a dosis baja 'renal' y repetir ketorolaco solo si hay dolor intenso",
                                "ok": False,
                                "ir": "n2",
                                "fb": "La dopamina a dosis renal está obsoleta y es arritmogénica; los AINE están estrictamente contraindicados en LRA activa.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente el paciente permanece anúrico, presenta disnea con estertores crepitantes bilaterales que no mejoran tras prueba con furosemida IV (diuresis 40 mL en 2 horas), potasio sérico de 6.7 mEq/L con ondas T picudas en el ECG y pH arterial de 7.18. ¿Qué secuencia ejecutas de inmediato?",
                        "opciones": [
                            {
                                "t": "Administrar gluconato de calcio al 10 % IV de inmediato para proteger el miocardio, iniciar insulina regular IV + dextrosa y salbutamol nebulizado, y activar hemodiálisis urgente por criterios AEIOU (hiperkalemia refractaria y sobrecarga pulmonar refractaria)",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Conducta salvadora impecable: estabilizaste primero el corazón y activaste terapia de reemplazo renal urgente por dos criterios AEIOU indiscutibles.",
                            },
                            {
                                "t": "Esperar 24 horas más porque los estudios STARRT-AKI y AKIKI sugieren diferir siempre la diálisis",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Interpretación errónea de la evidencia: esos ensayos excluyeron pacientes con indicaciones urgentes AEIOU; aquí existen hiperkalemia con cambios ECG y edema pulmonar refractario.",
                            },
                            {
                                "t": "Administrar únicamente insulina subcutánea y restringir agua oral, reevaluando electrolitos en la mañana",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Insuficiente y letal: ante ondas T picudas con K+ de 6.7 mEq/L existe riesgo inminente de fibrilación ventricular o asistolia.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia clínica. El paciente recibió hemodiálisis oportuna con resolución del edema pulmonar y normalización del potasio; recuperó diuresis al quinto día y egresó con plan de nefroprotección y cita de control renal a los 90 días.",
                    },
                },
            },
            "guias": [
                {"nombre": "KDIGO — Clinical Practice Guideline for Acute Kidney Injury", "anio": 2012, "url": "https://kdigo.org/guidelines/acute-kidney-injury/"},
                {"nombre": "NEJM — Timing of Initiation of Renal-Replacement Therapy in Acute Kidney Injury (STARRT-AKI Trial)", "anio": 2020, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2000741"},
                {"nombre": "NEJM — Outcomes after Angiography with Sodium Bicarbonate and Acetylcysteine (PRESERVE Trial)", "anio": 2018, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1710933"},
                {"nombre": "Lancet — Sodium Bicarbonate Therapy for Patients with Severe Metabolic Acidaemia in the ICU (BICAR-ICU)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29910040/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b6-enfermedad-renal-cronica",
            "numero": 2,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Enfermedad renal crónica (ERC)",
            "subtitulo": "Definición y estadificación KDIGO 2024, pilares de nefroprotección, anemia renal, trastornos minerales óseos y preparación para sustitución",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mapa de calor KDIGO 2024 (G1–G5 x A1–A3), nefroprotección con IECA/ARA + iSGLT2 + finerenona, anemia renal y ERC-TMO",
            "preguntaInicial": "Una paciente de 59 años con diabetes tipo 2 e hipertensión tiene TFGe CKD-EPI de 42 mL/min/1.73 m² y relación albúmina/creatinina urinaria de 420 mg/g desde hace 5 meses: ¿cómo la estadificas según KDIGO 2024, qué pilares nefroprotectores debes iniciar y cómo manejas su anemia renal y metabolismo mineral?",
            "resumen": {
                "intro": "La enfermedad renal crónica (ERC) constituye una epidemia silenciosa en México y el mundo, impulsada principalmente por la diabetes mellitus tipo 2 y la hipertensión arterial sistémica, y representa uno de los determinantes más potentes de mortalidad cardiovascular prematura. El residente de Medicina Interna no debe limitarse a esperar la fase terminal: diagnosticar temprano mediante tasa de filtrado glomerular estimada y albuminuria, instaurar los pilares modernos de nefroprotección basados en evidencia y controlar de forma ordenada la anemia renal y el trastorno mineral óseo retrasa años la necesidad de diálisis y salva vidas.",
                "secciones": [
                    {
                        "titulo": "Definición KDIGO 2024 y estadificación bidimensional G1–G5 y A1–A3",
                        "rotulos": [
                            "Definición de cronicidad >=3 meses",
                            "Ecuación CKD-EPI 2021 y papel de cistatina C",
                            "Categorías G1 a G5 de filtrado glomerular",
                            "Categorías A1 a A3 de albuminuria (RAC)",
                            "Estratificación pronóstica y riesgo cardiovascular",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-erc",
                            "Estadificación KDIGO 2024 de la enfermedad renal crónica (G1–G5 x A1–A3), pilares nefroprotectores y criterios de referencia.",
                        ),
                        "puntos": [
                            "KDIGO 2024 define enfermedad renal crónica por anomalías estructurales o funcionales renales presentes durante al menos tres meses con impacto en salud: TFGe <60 mL/min/1.73 m² o marcadores de daño como albuminuria (RAC >=30 mg/g), sedimento urinario alterado, trastornos tubulares, hallazgos histológicos o de imagen (riñones pequeños o poliquísticos) o antecedente de trasplante renal.",
                            "Para estimar la TFG en adultos se recomienda la ecuación CKD-EPI 2021 sin factor de corrección por raza basada en creatinina; en pacientes con extremos de masa muscular (sarcopenia grave, amputaciones, obesidad extrema), cirrosis o decisiones clínicas limítrofes (como confirmar ERC G3a sin albuminuria o dosificar quimioterapia), KDIGO 2024 recomienda la ecuación combinada de creatinina más cistatina C por su mayor exactitud.",
                            "La estadificación integral clasifica causa (C), categoría de filtrado glomerular (G) y categoría de albuminuria (A): G1 >=90, G2 60–89, G3a 45–59, G3b 30–44, G4 15–29 y G5 <15 mL/min/1.73 m² (falla renal); recuerda que G1 y G2 por sí solas NO constituyen ERC salvo que coexista albuminuria u otro marcador persistente de daño renal.",
                            "La relación albúmina/creatinina urinaria (RAC) en una muestra aislada de la primera orina de la mañana clasifica A1 (<30 mg/g, normal a levemente elevada), A2 (30–300 mg/g, moderadamente elevada) y A3 (>300 mg/g, gravemente elevada) sin requerir recolección de 24 horas; ante un primer resultado anormal repítelo para confirmar persistencia y descarta falsos positivos por fiebre, ejercicio vigoroso, infección urinaria o hiperglucemia aguda.",
                            "El mapa de calor bidimensional de KDIGO demuestra que TFGe y albuminuria predicen de forma independiente tanto la progresión a terapia de reemplazo renal como la mortalidad cardiovascular: un paciente G3a A3 conlleva un riesgo muy superior al de uno G3a A1, y la mayoría de los pacientes con ERC G3–G4 fallecen por causa cardiovascular si no reciben manejo integral temprano.",
                        ],
                    },
                    {
                        "titulo": "Pilares de nefroprotección basados en evidencia",
                        "rotulos": [
                            "Control de presión arterial y restricción de sodio",
                            "Bloqueo del SRAA con IECA o ARA-II titulados",
                            "Inhibidores SGLT2 como pilar transversal",
                            "Finerenona y agonistas GLP-1 en nefropatía diabética",
                            "Reducción del riesgo cardiovascular con estatinas",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-nefrona-lra-erc",
                            "Mecanismo complementario de IECA/ARA-II e iSGLT2 sobre la presión intraglomerular y la hiperfiltración en la nefrona crónica.",
                        ),
                        "puntos": [
                            "La modificación del estilo de vida sostiene toda nefroprotección: restringir sodio dietético a <2 g/día (<5 g de sal), suspender definitivamente el tabaquismo, mantener ingesta proteica moderada de 0.8 g/kg/día en ERC G3–G5 sin diálisis (evitando excesos >1.3 g/kg/día pero sin inducir desnutrición en frágiles), ejercicio regular (>=150 min/semana) y control de presión arterial hacia <120 mmHg sistólica estandarizada cuando se tolera (o <130/80 mmHg en pacientes frágiles).",
                            "En todo paciente con ERC y albuminuria A2 o A3 (con o sin diabetes), titula un IECA o un ARA-II hasta la dosis máxima aprobada y tolerada para vasodilatar la arteriola eferente, bajar la presión intraglomerular y reducir proteinuria; NUNCA combines IECA + ARA-II por riesgo de hiperkalemia y LRA, revisa creatinina y potasio en 2–4 semanas y tolera alzas iniciales de creatinina <=30 % sin suspender el fármaco.",
                            "Los iSGLT2 (dapagliflozina, empagliflozina) redujeron entre 30 y 40 % la progresión renal y muerte cardiovascular con y sin diabetes (DAPA-CKD, EMPA-KIDNEY): KDIGO 2024 recomienda iniciarlos desde TFGe >=20 mL/min/1.73 m² y mantenerlos incluso si luego desciende por debajo de 20 hasta el inicio de diálisis, aceptando su caída hemodinámica inicial reversible como señal de menor hiperfiltración.",
                            "En diabetes tipo 2 con albuminuria persistente (RAC >=30 mg/g) y potasio normal pese a dosis máxima de IECA/ARA-II e iSGLT2, añade finerenona (antagonista mineralocorticoide no esteroideo evaluado en FIDELIO-DKD y FIGARO-DKD) para protección cardiorrenal adicional; además, el ensayo FLOW confirmó reducción significativa de progresión renal y mortalidad con semaglutida en nefropatía diabética.",
                            "Por el alto riesgo aterosclerótico de la ERC, KDIGO recomienda iniciar terapia con estatina (o estatina más ezetimiba) en todos los adultos de 50 años o más con ERC G3a–G5 que no reciben diálisis crónica, así como en personas de 18 a 49 años con diabetes, enfermedad coronaria, EVC previo o riesgo cardiovascular estimado a 10 años mayor al 10 %.",
                        ],
                    },
                    {
                        "titulo": "Abordaje diagnóstico y manejo de la anemia asociada a ERC",
                        "rotulos": [
                            "Fisiopatología y estudio diagnóstico obligatorio",
                            "Evaluación del estado del hierro (ferritina y TSAT)",
                            "Reposición de hierro oral vs intravenoso",
                            "Uso seguro y metas de agentes estimulantes de eritropoyesis",
                            "Riesgos de sobrecorregir hemoglobina y papel transfusional",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-erc",
                            "Algoritmo escalonado de la anemia en ERC: exclusión de causas secundarias, reposición de hierro y metas seguras con AEE.",
                        ),
                        "puntos": [
                            "La anemia renal se vuelve prevalente desde G3b–G4 por producción insuficiente de eritropoyetina e inflamación crónica con elevación de hepcidina (que bloquea absorción y movilización del hierro); antes de atribuirla únicamente a la ERC, solicita biometría con índices, reticulocitos, ferritina, saturación de transferrina (TSAT), vitamina B12, folato y descarta sangrado digestivo oculto.",
                            "Porque la ferritina actúa como reactante inflamatorio, en la ERC los umbrales de ferropenia son mucho mayores que en población general: considera reposición de hierro cuando TSAT <=30 % y ferritina <=500 ng/mL (en ERC sin diálisis muchos protocolos priorizan TSAT <20–30 % y ferritina <100–300 ng/mL), lo cual con frecuencia corrige la hemoglobina sin requerir eritropoyetina.",
                            "En ERC sin diálisis puede ensayarse hierro oral durante 1 a 3 meses (preferentemente en días alternos para reducir hepcidina y mejorar tolerancia gastrointestinal), pero ante intolerancia, falta de respuesta o en pacientes en hemodiálisis crónica se prefiere hierro intravenoso (hierro sacarosa o carboximaltosa férrica), que logra mejor repleción medular y ahorra dosis de AEE.",
                            "Una vez corregida la ferropenia, inicia agentes estimulantes de la eritropoyesis (AEE: epoetina alfa o darbepoetina alfa) únicamente cuando la hemoglobina desciende por debajo de 10.0 g/dL, buscando una meta segura de 10.0 a 11.5 g/dL con presión arterial controlada y ascensos graduales <=1–2 g/dL por mes.",
                            "Jamás busques normalizar la hemoglobina por encima de 13.0 g/dL con AEE: los ensayos CHOIR y TREAT demostraron mayor incidencia de evento vascular cerebral, trombosis de accesos vasculares, hipertensión refractaria y progresión tumoral en cáncer activo; evita además transfusiones innecesarias en candidatos a trasplante renal para prevenir aloinmunización HLA.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 62 años con ERC G4 (TFGe 22 mL/min) consulta por fatiga; presenta Hb 9.4 g/dL, VCM 86 fL, ferritina 78 ng/mL y TSAT 16 %, con TA 128/76 mmHg. ¿Cuál es el primer paso terapéutico correcto antes de prescribir eritropoyetina?",
                            "respuesta": "Descartar pérdidas sanguíneas ocultas e iniciar reposición de hierro (oral en esquema tolerado o hierro intravenoso), ya que tiene ferropenia clara para ERC (ferritina <100 ng/mL y TSAT <20 %) y nunca deben iniciarse AEE sin corregir antes las reservas de hierro.",
                        },
                    },
                    {
                        "titulo": "Trastornos minerales y óseos asociados a la ERC (ERC-TMO)",
                        "rotulos": [
                            "Fisiopatología FGF-23, fósforo, calcitriol y PTH",
                            "Frecuencia de monitoreo de calcio, fósforo y PTH",
                            "Control de la hiperfosfatemia: dieta y quelantes",
                            "Manejo de vitamina D e hiperparatiroidismo secundario",
                            "Calcificación vascular y complicaciones óseas",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-nefrona-lra-erc",
                            "Eje riñón-paratiroides-hueso en la ERC-TMO: retención de fósforo, aumento de FGF-23, caída de calcitriol e hiperparatiroidismo secundario.",
                        ),
                        "puntos": [
                            "La ERC-TMO inicia desde el estadio G3: la retención de fósforo dispara FGF-23 óseo, que intenta elevar la fosfaturia pero inhibe la 1-alfa-hidroxilasa renal, reduciendo el calcitriol, bajando la absorción intestinal de calcio y estimulando persistentemente la PTH.",
                            "Desde G3a monitoriza calcio, fósforo, fosfatasa alcalina, PTH intacta y 25-OH vitamina D cada 6–12 meses en G3, cada 3–6 meses en G4 y cada 1–3 meses en G5, actuando sobre tendencias seriadas y no por un dato aislado.",
                            "Controla la hiperfosfatemia hacia el rango normal reduciendo fósforo inorgánico de ultraprocesados y refrescos (sin desnutrir al paciente) y prescribiendo quelantes junto con las comidas, prefiriendo quelantes no cálcicos (sevelámero) si hay hipercalcemia, PTH baja o calcificación vascular.",
                            "Corrige la deficiencia nutricional de 25-OH vitamina D con colecalciferol o ergocalciferol; reserva los análogos activos (calcitriol, paricalcitol) en ERC sin diálisis solo para hiperparatiroidismo secundario grave y progresivo por riesgo de hipercalcemia y hueso adinámico.",
                            "Más allá de las fracturas por osteodistrofia renal, la hiperfosfatemia, el exceso cálcico y el FGF-23 aceleran la calcificación vascular medial, la hipertrofia ventricular izquierda y la muerte cardiovascular súbita, hasta llegar a la calcifilaxis en casos extremos.",
                        ],
                    },
                    {
                        "titulo": "Acidosis metabólica, hiperkalemia crónica y seguridad farmacológica",
                        "rotulos": [
                            "Manejo de la acidosis metabólica crónica",
                            "Prevención y control de la hiperkalemia crónica",
                            "Seguridad de fármacos comunes en ERC avanzada",
                            "Protección ante estudios contrastados y nefrotóxicos",
                            "Vacunación obligatoria en el paciente con ERC",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-erc",
                            "Manejo ambulatorio integral de acidosis, potasio, ajuste farmacológico e inmunizaciones en la ERC G3–G5.",
                        ),
                        "puntos": [
                            "La acidosis metabólica crónica (bicarbonato sérico sostenido <18–22 mEq/L por pérdida de amoniogénesis renal) favorece el catabolismo muscular, la desmineralización ósea y la progresión de la ERC; suplementar bicarbonato de sodio oral o aumentar frutas y verduras en pacientes normokalémicos atenúa estas complicaciones vigilando presión arterial y sobrecarga de volumen.",
                            "Ante hiperkalemia leve a moderada (5.1–5.5 mEq/L) en un paciente que recibe IECA, ARA-II o finerenona, NO suspendas precipitadamente estos fármacos protectores: revisa primero medicamentos precipitantes (AINE, TMP-SMX, suplementos herbales o sustitutos de sal con potasio), corrige acidosis metabólica, optimiza un diurético de asa o tiazida y valora quelantes modernos de potasio (ciclosilicato de sodio y zirconio o patirómero) para sostener el bloqueo del SRAA.",
                            "La conciliación farmacológica continua previene intoxicaciones frecuentes en G4–G5: reduce la metformina al 50 % entre TFGe 30–45 mL/min y suspéndela obligatoriamente por debajo de 30 mL/min; proscribe glibenclamida (hipoglucemia prolongada) y AINE sistémicos; y ajusta estrictamente gabapentina y pregabalina para evitar somnolencia, mioclonías y delirium.",
                            "En resonancia magnética contrastada en ERC G4–G5 utiliza exclusivamente gadolinio macrocíclico del grupo II (gadobutrol o gadoterato) por su riesgo prácticamente nulo de fibrosis sistémica nefrogénica, y educa al paciente en 'reglas de días de enfermedad' (pausar temporalmente diuréticos, IECA/ARA-II, metformina e iSGLT2 durante episodios agudos de vómito o diarrea con deshidratación).",
                            "Actualiza de forma sistemática las inmunizaciones en consulta: vacuna anual contra influenza, vacuna antineumocócica conjugada, vacuna contra COVID-19 y, de manera prioritaria en ERC G4–G5 antes de requerir diálisis, esquema completo reforzado contra hepatitis B con medición de títulos anti-HBs, ya que la seroconversión cae marcadamente una vez iniciada la hemodiálisis crónica.",
                        ],
                    },
                    {
                        "titulo": "Referencia oportuna a Nefrología y preparación para sustitución renal",
                        "rotulos": [
                            "Criterios KDIGO de referencia a Nefrología",
                            "Ecuación de riesgo de falla renal (KFRE)",
                            "Preservación de venas y acceso vascular temprano",
                            "Educación en modalidades de TRR y trasplante",
                            "Manejo conservador integral cuando corresponde",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-nefrona-lra-erc",
                            "Ruta clínica de preparación oportuna en ERC G4–G5: preservación venosa, educación en diálisis peritoneal, hemodiálisis y trasplante anticipado.",
                        ),
                        "puntos": [
                            "KDIGO 2024 indica referir a Nefrología si TFGe <30 mL/min/1.73 m² (G4–G5), albuminuria RAC >=300 mg/g (A3), caída sostenida >5 mL/min/año, hematuria glomerular inexplicada, hipertensión resistente, nefrolitiasis recurrente o nefropatía hereditaria.",
                            "La ecuación de riesgo de falla renal (KFRE de 4 variables: edad, sexo, TFGe y RAC) cuantifica el riesgo de TRR: >=3–5 % a 5 años respalda referencia a Nefrología, >=10 % a 2 años indica educación en sustitución y >=40 % a 2 años señala planear acceso o trasplante.",
                            "En ERC G4–G5 aplica 'protección de venas' en el antebrazo no dominante: evita venopunciones en venas cefálica/basílica y prohíbe catéteres PICC o subclavios por riesgo de estenosis venosa central que arruina futuras fístulas arteriovenosas.",
                            "La educación temprana y compartida compara opciones sin urgencia: trasplante renal anticipado (mejor supervivencia), diálisis peritoneal (preserva función residual y autonomía domiciliaria, muy relevante en México) y hemodiálisis con fístula arteriovenosa madurada con meses de antelación.",
                            "El ensayo IDEAL probó que iniciar diálisis crónica por un umbral aislado de TFGe asintomático no mejora supervivencia: se inicia por síntomas urémicos, desnutrición o sobrecarga/electrolitos refractarios; en pacientes extremadamente frágiles, el manejo renal conservador integral es una opción ética válida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 66 años con ERC G4 (TFGe 21 mL/min/1.73 m² y RAC 650 mg/g) ingresa por neumonía adquirida en la comunidad que requiere 5 días de antibiótico IV. Enfermería solicita autorización para colocar un catéter PICC en el brazo izquierdo no dominante. ¿Cuál es tu indicación?",
                            "respuesta": "Rechazar la colocación del PICC: en ERC G4–G5 deben protegerse estrictamente las venas proximales y del brazo no dominante (evitando PICC y accesos subclavios) para prevenir estenosis venosa central y preservar la viabilidad de una futura fístula arteriovenosa; utilizar venas del dorso de la mano o un acceso periférico corto y pasar pronto a vía oral.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación KDIGO 2024 de ERC y pilares de intervención por estadio",
                    "columnas": ["Categoría", "Definición cuantitativa", "Acciones prioritarias en Medicina Interna"],
                    "filas": [
                        ["G1–G2 + A2/A3", "TFGe >=60 + RAC >=30 mg/g (>=3 meses)", "Control TA, IECA/ARA-II titulado, iSGLT2, estatina según edad/riesgo"],
                        ["G3a–G3b", "TFGe 45–59 (G3a) / 30–44 (G3b)", "Nefroprotección completa (añadir finerenona si DM2 + RAC >=30), vigilar Hb, P, Ca, PTH"],
                        ["G4", "TFGe 15–29 mL/min/1.73 m²", "Referencia obligada a Nefrología, proteger venas, vacunar VHB, ajustar metformina/fármacos"],
                        ["G5", "TFGe <15 mL/min/1.73 m²", "Preparación activa de acceso de DP/FAV o protocolo de trasplante, vigilar síntomas urémicos"],
                        ["A1 / A2 / A3", "RAC <30 / 30–300 / >300 mg/g", "Cuantifica riesgo cardiovascular y renal; A3 exige referencia a Nefrología"],
                    ],
                },
                "banderas_rojas": [
                    "Suspender definitivamente un IECA, ARA-II o iSGLT2 por una elevación discreta y esperada de creatinina (<30 %) tras su inicio sin hiperkalemia grave.",
                    "Indicar agentes estimulantes de eritropoyesis buscando normalizar la hemoglobina por encima de 13 g/dL o sin haber corregido antes la deficiencia de hierro.",
                    "Colocar catéteres PICC o accesos venosos subclavios en pacientes con ERC G4–G5, destruyendo el capital venoso para futura hemodiálisis.",
                    "Mantener metformina en un paciente con TFGe <30 mL/min/1.73 m² o glibenclamida y AINE en ERC moderada-avanzada.",
                ],
                "perlas": [
                    "Una caída inicial <=30 % en la TFGe tras iniciar IECA/ARA-II o iSGLT2 refleja reducción protectora de la hiperfiltración glomerular, no nefrotoxicidad.",
                    "Los iSGLT2 se inician con TFGe >=20 mL/min/1.73 m² y se mantienen incluso si la TFGe cae después por debajo de 20 hasta el inicio de diálisis.",
                    "En ERC el hierro se evalúa antes que la eritropoyetina: considera reposición si TSAT <=30 % y ferritina <=500 ng/mL, con meta de Hb 10–11.5 g/dL.",
                    "El ensayo IDEAL probó que la diálisis crónica se inicia por síntomas urémicos o sobrecarga refractaria, no por cruzar de forma asintomática un umbral aislado de TFGe.",
                ],
            },
            "guion": {
                "entrada": "Continuamos el Bloque 6 de Medicina Interna R1 con enfermedad renal crónica. Veremos cómo estadificarla con precisión según KDIGO 2024, cómo combinar los pilares modernos de nefroprotección que hoy cambian radicalmente su pronóstico y cómo manejar su anemia, el trastorno mineral óseo y la preparación oportuna para terapia de reemplazo renal.",
                "puentes": [
                    "Comencemos por la definición de cronicidad a tres meses y la estadificación bidimensional de KDIGO 2024 combinando CKD-EPI 2021 y albuminuria.",
                    "Pasemos ahora a los cuatro pilares de nefroprotección basados en evidencia: control tensional, bloqueo del SRAA, inhibidores SGLT2, finerenona y estatinas.",
                    "Enseguida revisaremos el abordaje escalonado de la anemia renal, empezando siempre por el perfil de hierro antes de usar eritropoyetina.",
                    "Abordemos ahora los trastornos minerales y óseos de la ERC, entendiendo el papel del fósforo, el FGF-23, la vitamina D y la PTH.",
                    "Revisemos también el control de la acidosis metabólica, la hiperkalemia crónica, el ajuste farmacológico y la vacunación contra hepatitis B.",
                    "Y cerraremos con los criterios de referencia a Nefrología, la protección de venas y la preparación compartida para diálisis o trasplante.",
                ],
                "cierre": "Cada consulta de Medicina Interna es una oportunidad para detener la progresión de la enfermedad renal crónica: mide RAC, titula tu bloqueo SRAA, agrega iSGLT2, protege sus venas en estadio G4 y refiere a tiempo.",
            },
            "tarjetas": [
                card("¿Qué requisito temporal exige KDIGO 2024 para confirmar enfermedad renal crónica (ERC)?", "Persistencia de anomalías estructurales o funcionales renales (TFGe <60 mL/min/1.73 m² o daño renal como RAC >=30 mg/g) durante >=3 meses."),
                card("¿Qué ecuación recomienda KDIGO 2024 para estimar la TFG en adultos?", "CKD-EPI 2021 sin factor de raza (basada en creatinina, o combinada con cistatina C en extremos de masa muscular o casos limítrofes)."),
                card("¿Cómo se clasifican las categorías de albuminuria A1, A2 y A3 según la relación albúmina/creatinina (RAC)?", "A1: <30 mg/g; A2: 30–300 mg/g; A3: >300 mg/g en muestra aislada preferentemente matutina."),
                card("¿Qué incremento inicial de creatinina es aceptable tras iniciar o titular un IECA o ARA-II en ERC?", "Hasta un 30 % en las primeras 2–4 semanas sin hiperkalemia grave; refleja reducción hemodinámica benéfica de la presión intraglomerular."),
                card("¿Hasta qué umbral de TFGe recomienda KDIGO 2024 iniciar un inhibidor SGLT2 en ERC?", "Iniciar con TFGe >=20 mL/min/1.73 m² (con o sin diabetes) y continuarlo incluso si posteriormente cae por debajo de 20 hasta iniciar diálisis."),
                card("¿Cuál es la indicación principal de la finerenona en el paciente con ERC?", "Nefropatía por diabetes tipo 2 con albuminuria persistente (RAC >=30 mg/g) y potasio normal pese a dosis máxima tolerada de IECA/ARA-II e iSGLT2."),
                card("¿Qué debe descartarse y corregirse SIEMPRE antes de iniciar agentes estimulantes de eritropoyesis en anemia renal?", "La deficiencia absoluta o funcional de hierro (evaluando ferritina y TSAT), así como déficit de B12/folato y pérdidas ocultas."),
                card("¿Cuál es la meta segura de hemoglobina con agentes estimulantes de eritropoyesis en ERC?", "Mantener Hb entre 10.0 y 11.5 g/dL, iniciando solo si Hb <10 g/dL y evitando estrictamente superar 13.0 g/dL por riesgo de EVC y trombosis."),
                card("¿Qué hormona ósea se eleva precozmente en la ERC-TMO inhibiendo la síntesis de calcitriol?", "El factor de crecimiento fibroblástico 23 (FGF-23), estimulado por la retención de fósforo desde el estadio G3."),
                card("¿Qué nivel de TFGe exige suspender definitivamente la metformina en ERC?", "TFGe <30 mL/min/1.73 m² por riesgo elevado de acidosis láctica asociada a metformina (reducir dosis entre 30 y 45 mL/min)."),
                card("¿Cuál es el umbral principal de TFGe y de albuminuria que indica referencia a Nefrología?", "TFGe <30 mL/min/1.73 m² (ERC G4–G5) o albuminuria severa persistente RAC >=300 mg/g (A3), además de caída rápida >=5 mL/min/año."),
                card("¿Qué accesos vasculares deben evitarse en ERC G4–G5 para preservar futuras fístulas arteriovenosas?", "Catéteres PICC, accesos subclavios y venopunciones innecesarias en las venas cefálica y basílica del antebrazo no dominante."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 61 años con hipertensión presenta hace 6 meses y hoy nuevamente una TFGe CKD-EPI 2021 de 38 mL/min/1.73 m² con relación albúmina/creatinina urinaria (RAC) de 360 mg/g. ¿Cómo se estadifica correctamente según KDIGO 2024?",
                    [
                        "ERC estadio G3a A2",
                        "ERC estadio G3b A3",
                        "ERC estadio G4 A3",
                        "Lesión renal aguda estadio 2",
                    ],
                    1,
                    "TFGe entre 30 y 44 mL/min/1.73 m² corresponde a G3b, y RAC >300 mg/g corresponde a A3; la persistencia >=3 meses confirma cronicidad.",
                ),
                preg(
                    "Una paciente con diabetes tipo 2 y ERC G3b A3 inicia enalapril y empagliflozina. A las 3 semanas su creatinina sube de 1.5 a 1.8 mg/dL (aumento de 20 %), su potasio es 4.8 mEq/L y está asintomática y normotensa. ¿Cuál es la conducta correcta?",
                    [
                        "Suspender de inmediato ambos fármacos por nefrotoxicidad aguda",
                        "Mantener enalapril y empagliflozina con seguimiento habitual, ya que un aumento de creatinina <=30 % es un efecto hemodinámico esperado y protector",
                        "Cambiar enalapril por combinación de enalapril + losartán",
                        "Hospitalizar para hemodiálisis preventiva",
                    ],
                    1,
                    "Tanto el bloqueo SRAA como los iSGLT2 reducen la hiperfiltración glomerular causando una caída inicial <=30 % en la TFGe que predice mayor preservación renal a largo plazo.",
                ),
                preg(
                    "Un paciente de 55 años con nefropatía IgA (NO diabético) tiene TFGe de 34 mL/min/1.73 m², RAC de 540 mg/g y ya recibe losartán 100 mg/día con TA 122/74 mmHg. ¿Qué fármaco ofrece la mayor evidencia para frenar la progresión renal adicional?",
                    [
                        "Agregar enalapril al losartán para doble bloqueo SRAA",
                        "Iniciar alopurinol de rutina aunque no tenga gota",
                        "Iniciar finerenona como primera elección en ERC no diabética",
                        "Iniciar un inhibidor SGLT2 (dapagliflozina o empagliflozina)",
                    ],
                    3,
                    "DAPA-CKD y EMPA-KIDNEY demostraron reducción marcada de progresión renal y muerte cardiovascular con iSGLT2 en ERC albuminúrica con y sin diabetes; el doble bloqueo IECA+ARA está contraindicado.",
                ),
                preg(
                    "Mujer de 68 años con ERC G4 (TFGe 24 mL/min) acude por astenia; tiene Hb 9.2 g/dL, ferritina 85 ng/mL, TSAT 15 % y sangre oculta en heces negativa. ¿Cuál es el manejo correcto de su anemia?",
                    [
                        "Iniciar epoetina alfa a dosis altas sin hierro para subir la Hb a 13.5 g/dL",
                        "Transfundir dos concentrados eritrocitarios de manera ambulatoria",
                        "Reponer hierro (oral o intravenoso) primero para corregir la ferropenia y reevaluar Hb antes de considerar AEE con meta de 10–11.5 g/dL",
                        "Administrar únicamente ácido fólico y vitamina B12 aunque sean normales",
                    ],
                    2,
                    "En ERC con TSAT <=30 % y ferritina <=500 ng/mL debe corregirse primero el déficit de hierro; los AEE nunca deben llevar la Hb por encima de 13 g/dL.",
                ),
                preg(
                    "¿Por qué las guías KDIGO desaconsejan estrictamente fijar metas de hemoglobina >13 g/dL mediante agentes estimulantes de eritropoyesis en pacientes con ERC?",
                    [
                        "Porque aumentan significativamente el riesgo de EVC, trombosis vascular, hipertensión refractaria y eventos cardiovasculares sin mejorar mortalidad",
                        "Porque causan insuficiencia hepática fulminante",
                        "Porque aceleran la eliminación urinaria de vitamina D",
                        "Porque inducen hipoglucemia refractaria",
                    ],
                    0,
                    "Ensayos como CHOIR y TREAT probaron mayor incidencia de eventos tromboembólicos, EVC y mortalidad cardiovascular con metas altas de Hb con AEE.",
                ),
                preg(
                    "En un paciente con ERC G4 que presenta fósforo sérico de 6.1 mg/dL, calcio de 9.8 mg/dL, PTH de 310 pg/mL y calcificación aórtica en radiografía, ¿cuál es la intervención inicial más apropiada para la hiperfosfatemia?",
                    [
                        "Dosis altas de carbonato de calcio en ayunas",
                        "Iniciar calcitriol a dosis altas sin corregir el fósforo",
                        "Restricción dietética de fósforo inorgánico/procesado y un quelante de fósforo no cálcico (como sevelámero) administrado junto con los alimentos",
                        "Restringir toda proteína dietética a menos de 0.2 g/kg/día",
                    ],
                    2,
                    "Con calcio normal-alto y calcificación vascular conviene evitar sobrecarga cálcica usando un quelante no cálcico tomado CON las comidas más reducción de fósforo inorgánico.",
                ),
                preg(
                    "Un paciente de 63 años con diabetes tipo 2 y ERC estable tiene TFGe de 26 mL/min/1.73 m², RAC de 210 mg/g y toma metformina 850 mg cada 12 horas, telmisartán 80 mg y dapagliflozina 10 mg. ¿Qué ajuste farmacológico es obligatorio hoy?",
                    [
                        "Suspender dapagliflozina y mantener metformina",
                        "Suspender telmisartán por tener TFGe <30 mL/min",
                        "Cambiar metformina por glibenclamida 10 mg cada 12 horas",
                        "Suspender metformina (contraindicada con TFGe <30 mL/min), mantener telmisartán y dapagliflozina, y referir a Nefrología",
                    ],
                    3,
                    "La metformina debe suspenderse con TFGe <30 mL/min; en cambio, el ARA-II y el iSGLT2 se mantienen (TFGe >=20 mL/min) y el estadio G4 exige referencia a Nefrología.",
                ),
                preg(
                    "¿Cuál de las siguientes inmunizaciones tiene prioridad especial en un paciente con ERC estadio G4 antes de que llegue a requerir hemodiálisis crónica?",
                    [
                        "Vacuna contra virus de la hepatitis B con vigilancia de títulos anti-HBs",
                        "Vacuna contra fiebre amarilla",
                        "Vacuna contra virus del papiloma humano únicamente",
                        "Ninguna vacuna está indicada en ERC por riesgo de rechazo",
                    ],
                    0,
                    "La vacunación temprana contra VHB en G4 logra tasas de seroconversión mucho más altas que una vez iniciada la hemodiálisis crónica, protegiendo frente a exposición nosocomial.",
                ),
            ],
            "caso": {
                "titulo": "Consulta externa de Medicina Interna: nefroprotección integral en ERC diabética",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras en consulta externa a un varón de 58 años con diabetes mellitus tipo 2 de 12 años de evolución e hipertensión arterial. Trae dos controles separados por 4 meses que muestran TFGe CKD-EPI 2021 de 37 mL/min/1.73 m² y relación albúmina/creatinina urinaria (RAC) de 480 mg/g. Su presión arterial estandarizada es 144/86 mmHg, HbA1c 7.6 %, potasio 4.4 mEq/L, LDL 118 mg/dL. Actualmente solo toma metformina 1 g cada 12 horas y amlodipino 5 mg/día. ¿Cuál es tu diagnóstico exacto y primer plan nefroprotector?",
                        "opciones": [
                            {
                                "t": "Estadificar como ERC G3b A3 (riesgo muy alto), ajustar metformina al 50 % (máx 1 g/día por TFGe 30–44), iniciar un IECA o ARA-II titulado a dosis máxima tolerada, agregar un inhibidor SGLT2 (dapagliflozina o empagliflozina) y una estatina, restringir sodio <2 g/d y controlar creatinina y potasio en 2–4 semanas",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Plan nefroprotector de libro según KDIGO 2024: cubriste estadificación exacta, ajuste seguro de metformina, doble pilar SRAA + iSGLT2 y reducción del riesgo cardiovascular.",
                            },
                            {
                                "t": "Indicar solamente amlodipino 10 mg y esperar a que la TFGe caiga por debajo de 15 mL/min para iniciar tratamiento renal",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inercia clínica grave: sin bloqueo SRAA ni iSGLT2 en ERC G3b A3 el paciente perderá función renal aceleradamente y tiene altísimo riesgo cardiovascular.",
                            },
                            {
                                "t": "Combinar enalapril 20 mg + losartán 100 mg diarios para eliminar la albuminuria rápidamente",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Contraindicado: el doble bloqueo IECA + ARA-II no aporta beneficio renal neto y eleva significativamente la hiperkalemia y la lesión renal aguda.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "A las 4 semanas la presión arterial bajó a 124/74 mmHg, el potasio es 4.7 mEq/L y la creatinina subió 18 % respecto a la basal (TFGe 31 mL/min). Sin embargo, el paciente refiere fatiga progresiva y sus laboratorios reportan Hb 9.5 g/dL, VCM 84 fL, ferritina 64 ng/mL, TSAT 14 %, fósforo 5.5 mg/dL, calcio 9.1 mg/dL, PTH 168 pg/mL y 25-OH vitamina D de 14 ng/mL. ¿Qué decides respecto a los nefroprotectores, la anemia y el perfil mineral?",
                        "opciones": [
                            {
                                "t": "Mantener el ARA-II y el iSGLT2 (aumento de creatinina <=30 % esperado), iniciar reposición de hierro (oral o IV) descartando sangrado oculto antes de considerar AEE, restringir fósforo inorgánico dietético, reponer colecalciferol (vitamina D nativa) y referir a Nefrología por albuminuria A3 y proximidad a G4",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente criterio clínico: no suspendiste los pilares nefroprotectores por la caída hemodinámica esperada, corregiste primero ferropenia y vitamina D nativa y activaste referencia oportuna.",
                            },
                            {
                                "t": "Suspender de inmediato ARA-II e iSGLT2 por el aumento del 18 % en creatinina e iniciar epoetina alfa buscando llevar Hb a 13.5 g/dL",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error crítico: un aumento <=30 % es esperado y benigno, y jamás debes usar AEE con ferropenia sin corregir ni con meta >13 g/dL.",
                            },
                            {
                                "t": "Iniciar calcitriol a dosis altas sin corregir el fósforo ni la deficiencia de vitamina D nativa y transfundir un paquete globular",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Riesgoso: el calcitriol con fósforo alto promueve calcificación vascular, y transfundir con Hb 9.5 g/dL estable es innecesario y sensibiliza al paciente.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Seis meses después la hemoglobina subió a 11.1 g/dL solo con reposición de hierro, pero la RAC permanece en 290 mg/g con TFGe de 29 mL/min/1.73 m² y potasio de 4.5 mEq/L. ¿Qué tres medidas complementan ahora su manejo en estadio G4?",
                        "opciones": [
                            {
                                "t": "Suspender metformina (TFGe <30 mL/min), valorar añadir finerenona para protección cardiorrenal adicional manteniendo iSGLT2 y ARA-II, aplicar vacuna contra hepatitis B y educar sobre protección estricta de venas del antebrazo no dominante",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Manejo sobresaliente de ERC G4: ajustaste hipoglucemiantes con seguridad, aprovechaste la terapia moderna basada en evidencia y protegiste su futuro acceso vascular y estado vacunal.",
                            },
                            {
                                "t": "Suspender el iSGLT2 porque la TFGe bajó de 30 mL/min y dejar metformina a dosis plena",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Al revés: la metformina se suspende bajo 30 mL/min, mientras que el iSGLT2 puede iniciarse hasta TFGe >=20 y continuarse incluso por debajo de 20 mL/min.",
                            },
                            {
                                "t": "Programar colocación de catéter temporal de hemodiálisis hoy mismo aunque está completamente asintomático",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Injustificado: con TFGe 29 mL/min asintomático el objetivo es nefroprotección, educación anticipada y seguimiento por Nefrología, nunca diálisis prematura.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Excelente conducción integral de la enfermedad renal crónica. Combinaste estadificación KDIGO 2024, nefroprotección farmacológica moderna, corrección segura de anemia y ERC-TMO y preparación oportuna de estadio G4.",
                    },
                },
            },
            "guias": [
                {"nombre": "KDIGO — 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney Disease", "anio": 2024, "url": "https://kdigo.org/guidelines/ckd-evaluation-and-management/"},
                {"nombre": "NEJM — Empagliflozin in Patients with Chronic Kidney Disease (EMPA-KIDNEY Trial)", "anio": 2023, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2204233"},
                {"nombre": "NEJM — Effect of Finerenone on Chronic Kidney Disease Outcomes in Type 2 Diabetes (FIDELIO-DKD)", "anio": 2020, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2025845"},
                {"nombre": "KDIGO — Clinical Practice Guideline for Anemia and CKD-MBD Updates", "anio": 2022, "url": "https://kdigo.org/guidelines/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b6-sepsis-choque-septico",
            "numero": 3,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Sepsis, choque séptico y uso racional de antimicrobianos",
            "subtitulo": "Criterios Sepsis-3, paquete de la primera hora (SSC 2021), reanimación dinámica, soporte vasopresor, control de foco y desescalamiento PROA",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Sepsis-3 (SOFA >=2), choque séptico (PAM <65 + lactato >2), paquete Hora 1, norepinefrina/vasopresina/hidrocortisona y desescalamiento PROA",
            "preguntaInicial": "Ingresa a urgencias una mujer de 67 años con fiebre de 39.2 °C, confusión, TA 78/46 mmHg, lactato de 4.6 mmol/L y sospecha de pielonefritis obstructiva: ¿qué acciones debes completar en la primera hora, cuándo y por qué vía inicias norepinefrina, y qué ocurre si no drenas el foco ni desescalas antibióticos a las 48–72 horas?",
            "resumen": {
                "intro": "La sepsis y el choque séptico figuran entre las emergencias médicas con mayor mortalidad intrahospitalaria en todo el mundo y exigen una respuesta rápida, ordenada y basada en fisiología por parte del residente de primer año. Lejos de ser una simple infección con fiebre, la sepsis representa una respuesta inmune y endotelial desregulada que lesiona órganos vitales en minutos u horas. Dominar los criterios Sepsis-3, ejecutar el paquete de la primera hora sin retrasar antimicrobianos ni inundar al paciente de líquidos, iniciar vasopresores a tiempo, controlar el foco infeccioso y desescalar antibióticos mediante principios PROA marca la diferencia entre la supervivencia y la falla orgánica múltiple.",
                "secciones": [
                    {
                        "titulo": "Definición Sepsis-3, fisiopatología endotelial y reconocimiento temprano",
                        "rotulos": [
                            "Definición Sepsis-3 y puntaje SOFA",
                            "Criterios operativos de choque séptico",
                            "Papel actual de qSOFA, NEWS y SIRS",
                            "Fisiopatología de vasodilatación y fuga capilar",
                            "Búsqueda dirigida de disfunción orgánica oculta",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-sepsis",
                            "Criterios Sepsis-3, paquete de la primera hora (SSC 2021), escalamiento vasopresor y estrategia de control de foco y PROA.",
                        ),
                        "puntos": [
                            "El consenso Sepsis-3 define sepsis como disfunción orgánica potencialmente mortal causada por una respuesta desregulada del huésped a la infección, identificada operativamente por un aumento agudo >=2 puntos en la escala SOFA (mortalidad intrahospitalaria >10 %).",
                            "El choque séptico (mortalidad >40 %) es un subconjunto con alteraciones circulatorias y metabólicas profundas: se diagnostica cuando, pese a reanimación hídrica adecuada, el paciente requiere vasopresores para mantener una PAM >=65 mmHg Y presenta lactato sérico >2 mmol/L.",
                            "La Surviving Sepsis Campaign (SSC) 2021 recomienda NO usar qSOFA como única herramienta de tamizaje por su baja sensibilidad temprana; en su lugar, integra escalas de alerta temprana (NEWS/MEWS), criterios SIRS, vigilancia de signos vitales y juicio clínico.",
                            "Fisiopatológicamente, las citocinas lesionan el glucocálix endotelial, provocan vasodilatación por óxido nítrico (choque distributivo), fuga capilar intersticial, microtrombosis y disfunción mitocondrial; por ello los líquidos excesivos empeoran el edema tisular y la vasoplejía requiere vasopresor temprano.",
                            "La escala SOFA evalúa seis sistemas clave desde el ingreso: respiratorio (PaO2/FiO2), coagulación (plaquetas <150,000/uL), hepático (bilirrubina >=1.2 mg/dL), cardiovascular (PAM <70 o vasopresores), SNC (Glasgow <15) y renal (creatinina >=1.2 mg/dL u oliguria); en adultos mayores suele debutar sin fiebre con delirium o hipotermia.",
                        ],
                    },
                    {
                        "titulo": "Paquete de la primera hora: lactato, hemocultivos y antimicrobianos oportunos",
                        "rotulos": [
                            "Medición inicial y aclaramiento de lactato",
                            "Toma correcta de >=2 sets de hemocultivos",
                            "Ventana temporal de antimicrobianos en choque vs sin choque",
                            "Selección del esquema empírico según foco y resistencia",
                            "Farmacocinética inicial y carga de betalactámicos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Cascada fisiopatológica de la sepsis en el lecho microvascular: activación endotelial, pérdida del glucocálix, fuga capilar y microtrombosis.",
                        ),
                        "puntos": [
                            "En la 'hora cero' del código sepsis mide de inmediato lactato sérico (arterial o venoso sin torniquete prolongado): un valor >2 mmol/L alerta hipoperfusión tisular y >=4 mmol/L exige reanimación inmediata; si resulta >2 mmol/L repítelo cada 2 a 4 horas buscando una tendencia descendente junto con normalización del tiempo de llenado capilar (ensayo ANDROMEDA-SHOCK).",
                            "Obtén al menos dos sets completos de hemocultivos (un frasco aerobio y uno anaerobio por venopunción periférica en dos sitios anatómicos distintos, con 20 mL de sangre por set y antisepsia rigurosa con clorhexidina alcohólica) ANTES de administrar antibióticos siempre que no los retrases más de 45 minutos, más cultivos del foco sospechado (urocultivo, esputo, líquido ascítico o pleural).",
                            "Según la SSC 2021, en choque séptico o sepsis clínicamente probable los antimicrobianos intravenosos de amplio espectro deben administrarse de inmediato y siempre dentro de la PRIMERA HORA; en cambio, en posible sepsis SIN choque y baja certeza diagnóstica dispones de hasta tres horas para realizar estudios rápidos que confirmen infección antes de iniciar antibióticos.",
                            "Selecciona el esquema empírico según foco anatómico (pulmón, abdomen, vía urinaria, piel/tejidos blandos o catéter), origen comunitario frente a nosocomial, exposición antibiótica en los últimos 90 días y epidemiología local de resistencia (BLEE, Pseudomonas o SARM): añade vancomicina o linezolid si hay riesgo de SARM, y doble cobertura antipseudomónica si hay choque con alto riesgo de multidrogorresistencia.",
                            "Debido al incremento brusco del volumen de distribución de los antimicrobianos hidrofílicos (betalactámicos, vancomicina, aminoglucósidos) por la fuga capilar y la fluidoterapia, administra SIEMPRE una dosis plena inicial de carga el primer día aunque exista lesión renal aguda, infunde primero el betalactámico de amplio espectro y considera infusiones prolongadas o continuas tras el bolo inicial.",
                        ],
                    },
                    {
                        "titulo": "Reanimación hídrica racional y evaluación dinámica de respuesta a volumen",
                        "rotulos": [
                            "Cristaloides balanceados vs solución salina 0.9 %",
                            "Volumen inicial sugerido de 30 mL/kg e individualización",
                            "Parámetros dinámicos de respuesta a volumen",
                            "Evaluación del tiempo de llenado capilar y POCUS",
                            "Prevención de la sobrecarga hídrica y estrategia conservadora",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Efecto de la reanimación excesiva frente a la reanimación guiada por respuesta dinámica sobre el edema intersticial y la perfusión tisular.",
                        ),
                        "puntos": [
                            "La SSC 2021 sugiere cristaloides balanceados (Ringer lactato o Plasma-Lyte) sobre solución salina al 0.9 %, porque el exceso de cloro induce acidosis hiperclorémica y vasoconstricción renal; los hidroxietilalmidones están contraindicados y la albúmina se reserva como adyuvante tras grandes volúmenes de cristaloides.",
                            "En hipoperfusión séptica (hipotensión o lactato >=4 mmol/L) se sugiere iniciar ~30 mL/kg de cristaloides en las primeras tres horas en bolos fraccionados reevaluados (250–500 mL), individualizando con cautela en insuficiencia cardiaca con FEVI reducida, ERC anúrica o SDRA grave.",
                            "Tras la carga inicial, guía el volumen adicional con parámetros dinámicos (nunca por PVC aislada): elevación pasiva de piernas (PLR), variación de presión de pulso (VPP) en ventilación controlada sin arritmia o respuesta real del gasto cardiaco a un minibolo.",
                            "El examen clínico y el ultrasonido POCUS guían el piso: el tiempo de llenado capilar (<3 s) igualó o superó a la reanimación guiada por lactato en ANDROMEDA-SHOCK, y la aparición de líneas B pulmonares difusas indica detener inmediatamente más líquidos.",
                            "El ensayo CLOVERS respaldó la seguridad de estrategias restrictivas con vasopresor temprano; respetar las fases de fluidoterapia (Rescate, Optimización, Estabilización y Evacuación) previene el balance hídrico positivo masivo que prolonga ventilación y eleva mortalidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años con choque séptico de foco abdominal ya recibió 2,400 mL (30 mL/kg) de Ringer lactato; su PAM persiste en 56 mmHg, su saturación cae a 91 % con estertores bibasales incipientes y la elevación pasiva de piernas no incrementa su presión de pulso. ¿Cuál es la conducta hemodinámica correcta?",
                            "respuesta": "Suspender los bolos adicionales de volumen porque el paciente ya no es respondedor a precarga y muestra signos tempranos de congestión pulmonar; iniciar de inmediato norepinefrina IV para alcanzar una PAM >=65 mmHg.",
                        },
                    },
                    {
                        "titulo": "Soporte vasopresor, inotrópico y esteroides en choque séptico refractario",
                        "rotulos": [
                            "Norepinefrina de primera línea y meta de PAM >=65 mmHg",
                            "Inicio seguro por vía venosa periférica temporal",
                            "Vasopresina como vasopresor de segunda línea",
                            "Hidrocortisona en choque séptico refractario",
                            "Papel de dobutamina, epinefrina y metas de oxígeno/hemoglobina",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-sepsis",
                            "Escalera hemodinámica en choque séptico: norepinefrina -> vasopresina -> hidrocortisona y vigilancia de perfusión distal.",
                        ),
                        "puntos": [
                            "La norepinefrina es el vasopresor de primera línea indiscutible en el choque séptico por su potente efecto alfa-1 vasoconstrictor con modesto soporte beta-1 que eleva la PAM con mucho menor riesgo de taquiarritmias y mortalidad que la dopamina; la meta inicial universal es mantener una PAM >=65 mmHg (sin beneficio demostrado al buscar rutinariamente metas >80–85 mmHg, que incrementan fibrilación auricular e isquemia digital).",
                            "La SSC 2021 respalda iniciar norepinefrina de manera temporal por un acceso venoso periférico bien canalizado y proximal (idealmente calibre 18–20 G en fosa antecubital, revisado con frecuencia para evitar extravasación) en lugar de tolerar hipotensión prolongada mientras se instala un catéter venoso central; una vez estabilizado o si requiere dosis crecientes y prolongadas, se traslada a un catéter venoso central y se monitoriza idealmente con línea arterial.",
                            "Cuando los requerimientos de norepinefrina alcanzan dosis moderadas (0.25 a 0.50 mcg/kg/min) sin lograr sostener adecuadamente la PAM >=65 mmHg, la SSC 2021 sugiere añadir vasopresina a dosis fija (0.03 unidades/minuto) como agente de segunda línea en lugar de seguir escalando indefinidamente la norepinefrina, logrando efecto ahorrador de catecolaminas y menor incidencia de fibrilación auricular; si persiste hipotensión grave puede agregarse epinefrina como tercera línea.",
                            "En pacientes con choque séptico refractario que mantienen necesidad sostenida de vasopresores (habitualmente norepinefrina >=0.25 mcg/kg/min durante al menos 4 horas tras reanimación), se sugiere administrar hidrocortisona intravenosa a dosis de 200 mg/día (50 mg cada 6 horas o en infusión continua) durante 5 a 7 días o hasta suspender vasopresores, pues ensayos como ADRENAL y APROCCHSS demostraron resolución más rápida del choque y menor duración de ventilación.",
                            "Si tras restaurar precarga y PAM >=65 mmHg persisten signos de hipoperfusión con disfunción miocárdica séptica documentada por ecocardiografía o saturación venosa central de oxígeno baja, añade dobutamina (o cambia a epinefrina) como soporte inotrópico; recuerda también que el umbral transfusional en choque séptico sigue siendo restrictivo (transfundir concentrado eritrocitario si Hb <7.0 g/dL, ensayo TRISS) salvo hemorragia activa o isquemia coronaria aguda.",
                        ],
                    },
                    {
                        "titulo": "Control temprano del foco infeccioso y medidas de soporte orgánico",
                        "rotulos": [
                            "Principio de control de foco en <6–12 horas",
                            "Ejemplos urgentes de drenaje y desobstrucción",
                            "Soporte respiratorio y prevención de complicaciones en UCI/piso",
                            "Control glucémico seguro y profilaxis de úlceras/TEV",
                            "Comunicación de gravedad y metas de cuidado",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Integración del soporte multiorgánico y control temprano del foco infeccioso para frenar la perpetuación de la cascada séptica.",
                        ),
                        "puntos": [
                            "Ningún antibiótico de amplio espectro logra erradicar por sí solo una infección encerrada en un espacio sin perfusión, un dispositivo colonizado o una víscera obstruida: la SSC 2021 exige identificar anatómicamente el foco y ejecutar su control mecánico tan pronto como sea médica y logísticamente posible, con un objetivo ideal menor a 6–12 horas mediante la intervención menos invasiva y más eficaz disponible.",
                            "Los escenarios clásicos donde el residente debe activar interconsulta urgente de control de foco incluyen: pielonefritis obstructiva con litiasis (descompresión urológica urgente con catéter doble J o nefrostomía percutánea), colangitis aguda (CPRE descompresiva), abscesos intraabdominales o hepáticos (drenaje percutáneo guiado por imagen), empiema pleural (sonda endopleural), fascitis necrosante o perforación visceral (cirugía de urgencia) y retiro inmediato de catéteres venosos infectados.",
                            "El soporte orgánico paralelo incluye oxigenoterapia titulada para SpO2 de 92 a 96 % (evitando hiperoxia innecesaria), estrategia de ventilación protectora con volumen corriente de 6 mL/kg de peso predicho si evoluciona a SDRA, vigilancia estrecha de la función renal y ajuste de medicamentos sin agregar nefrotóxicos evitables.",
                            "Respecto al soporte metabólico y preventivo, inicia protocolo de insulina intravenosa cuando dos glucemias consecutivas superen 180 mg/dL buscando una meta segura de 140 a 180 mg/dL (el control estricto 80–110 mg/dL del ensayo NICE-SUGAR aumentó hipoglucemia severa y mortalidad); administra tromboprofilaxis farmacológica con HBPM (o heparina no fraccionada en LRA grave) más compresión neumática si hay contraindicación, y profilaxis de úlcera por estrés solo si existen factores de riesgo (ventilación mecánica, coagulopatía o choque).",
                            "Desde las primeras horas en pacientes críticos o con comorbilidades terminales, documenta con claridad la gravedad pronóstica, conversa de forma empática y transparente con la familia sobre el plan terapéutico, las expectativas realistas y los objetivos de cuidado, e inicia nutrición enteral temprana una vez lograda la estabilidad hemodinámica.",
                        ],
                    },
                    {
                        "titulo": "Uso racional de antimicrobianos (PROA): desescalamiento y duración óptima",
                        "rotulos": [
                            "Revisión obligatoria a las 48–72 horas ('antibiotic time-out')",
                            "Desescalamiento dirigido y terapia secuencial oral",
                            "Acortamiento seguro de esquemas antimicrobianos",
                            "Papel de la procalcitonina para suspender antibióticos",
                            "Impacto del PROA en resistencia y Clostridioides difficile",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-sepsis",
                            "Ciclo del Programa de Optimización de Antimicrobianos (PROA): cobertura empírica inicial -> revisión 48–72 h -> desescalamiento y suspensión segura.",
                        ),
                        "puntos": [
                            "Iniciar amplio espectro en la primera hora exige realizar una pausa estructurada a las 48–72 horas ('antibiotic time-out') revisando hemocultivos, evolución clínica e imagen para desescalar, pasar a vía oral o suspender antibióticos si se confirmó una causa no infecciosa.",
                            "Desescalar implica cambiar carbapenémicos, piperacilina-tazobactam o vancomicina al agente más estrecho y eficaz (p. ej. cefazolina o dicloxacilina en S. aureus sensible a meticilina, superior a vancomicina), pasando a vía oral de alta biodisponibilidad en cuanto el paciente estabiliza.",
                            "Cursos cortos basados en evidencia igualan curación con menor toxicidad: 5 días en neumonía comunitaria con respuesta rápida, 4 días tras control de foco en infección intraabdominal (STOP-IT), 7 días en bacteriemia no complicada por gramnegativos y 5–7 días en celulitis simple.",
                            "La procalcitonina NO sirve para retrasar antibióticos ante sepsis probable; su papel validado es ayudar a SUSPENDER antimicrobianos cuando hay mejoría clínica y la PCT cae <0.5 ng/mL o >80 % de su valor pico.",
                            "Cada día superfluo de amplio espectro multiplica infecciones por Clostridioides difficile, candidemia, nefrotoxicidad y selección de bacterias BLEE o carbapenemasas; liderar el PROA en el pase de visita protege al paciente actual y a todo el hospital.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente ingresó con choque séptico urinario recibiendo meropenem y vancomicina empíricos. A las 48 horas está afebril, sin vasopresores, con tolerancia oral y los hemocultivos y urocultivo aíslan Escherichia coli multisensible (sensible a ampicilina-sulbactam, ceftriaxona y ciprofloxacino). ¿Qué conducta PROA corresponde?",
                            "respuesta": "Suspender de inmediato vancomicina y desescalar meropenem hacia un agente dirigido de espectro más estrecho (por ejemplo ceftriaxona IV o terapia secuencial oral con ciprofloxacino o TMP-SMX según susceptibilidad), completando un curso corto total de 7 días al tratarse de bacteriemia no complicada por gramnegativos con foco controlado.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo del paquete de la primera hora y soporte en choque séptico (SSC 2021)",
                    "columnas": ["Componente", "Meta u objetivo operativo", "Detalle clave para el residente R1"],
                    "filas": [
                        ["Lactato sérico", "Medir en <1 h y repetir si >2 mmol/L", "Combinar tendencia de lactato con tiempo de llenado capilar (<3 s)"],
                        ["Hemocultivos", ">=2 sets (aerobio + anaerobio) previos a antibiótico", "Nunca retrasar antimicrobianos >45 min por dificultad de toma"],
                        ["Antimicrobianos IV", "<1 h en choque séptico; <3 h si baja certeza sin choque", "Dosis plena inicial de carga y reevaluar para desescalar en 48–72 h"],
                        ["Cristaloides", "Balanceados, ~30 mL/kg iniciales si hipoperfusión", "Guiar bolos ulteriores con pruebas dinámicas (PLR/POCUS), evitar sobrecarga"],
                        ["Vasopresores / Esteroides", "PAM >=65 mmHg con norepinefrina -> vasopresina", "Se permite inicio periférico breve; hidrocortisona 200 mg/d si refractario"],
                    ],
                },
                "banderas_rojas": [
                    "Retrasar el inicio de antibióticos en un paciente en choque séptico esperando horas una tomografía o un acceso venoso central.",
                    "Confiar en un qSOFA negativo para descartar sepsis en un paciente febril con taquicardia, lactato elevado o caída incipiente de plaquetas.",
                    "Administrar litros repetidos de solución salina al 0.9 % sin evaluar respuesta dinámica a volumen ni líneas B pulmonares, provocando edema pulmonar y acidosis hiperclorémica.",
                    "Mantener carbapenémicos y vancomicina durante 14 días sin revisar cultivos a las 48–72 horas ni drenar un foco mecánico obstruido.",
                ],
                "perlas": [
                    "Choque séptico exige AMBOS criterios tras reanimación hídrica: vasopresor para sostener PAM >=65 mmHg Y lactato sérico >2 mmol/L.",
                    "Iniciar norepinefrina temporalmente por una vena periférica proximal segura es preferible a dejar al paciente hipotenso esperando un catéter venoso central.",
                    "La vancomicina es INFERIOR a cefazolina o dicloxacilina en bacteriemia por S. aureus sensible a meticilina: desescala siempre al recibir el antibiograma.",
                    "En pielonefritis obstructiva o colangitis con choque séptico, la descompresión urgente del foco salva tanto como el antibiótico de la primera hora.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al tercer tema del Bloque 6: sepsis, choque séptico y uso racional de antimicrobianos. En las guardias de Medicina Interna, los primeros sesenta minutos definen la mortalidad de estos pacientes. Revisaremos Sepsis-3, el paquete de la primera hora de la Surviving Sepsis Campaign 2021, el uso inteligente de líquidos y vasopresores, el control del foco y el desescalamiento antibiótico.",
                "puentes": [
                    "Arranquemos con las definiciones de Sepsis-3, el puntaje SOFA y por qué el qSOFA no debe usarse como único filtro de tamizaje.",
                    "Pasemos ahora a la ejecución impecable de la primera hora: lactato, hemocultivos pareados y tiempos exactos de inicio antimicrobiano.",
                    "A continuación veremos cómo reanimar con cristaloides balanceados guiándonos por respuesta dinámica a volumen y tiempo de llenado capilar para evitar sobrecarga.",
                    "Enseguida revisaremos la escalera hemodinámica: norepinefrina de primera línea incluso por vía periférica temporal, vasopresina e hidrocortisona en choque refractario.",
                    "Después enfatizaremos la importancia vital del control temprano del foco infeccioso y del soporte orgánico paralelo.",
                    "Y cerraremos con los principios PROA: la pausa de reevaluación a las 48–72 horas, el desescalamiento dirigido y los cursos cortos basados en evidencia.",
                ],
                "cierre": "En sepsis actúa rápido en la primera hora y piensa con rigor a las 48 horas: cultiva antes de tratar sin retrasar el antibiótico, protege los tejidos con reanimación guiada y vasopresor temprano, drena el foco y desescala con disciplina PROA.",
            },
            "tarjetas": [
                card("¿Cómo define Sepsis-3 a la sepsis operativamente?", "Infección sospechada o documentada acompañada de disfunción orgánica potencialmente mortal reflejada por un aumento agudo >=2 puntos en la escala SOFA."),
                card("¿Qué dos criterios clínicos definen choque séptico según Sepsis-3?", "Necesidad de vasopresores para sostener PAM >=65 mmHg Y lactato sérico >2 mmol/L pese a una reanimación hídrica adecuada."),
                card("¿Por qué la guía SSC 2021 desaconseja usar qSOFA como única herramienta de tamizaje de sepsis?", "Porque tiene baja sensibilidad para detección temprana de sepsis en comparación con NEWS, MEWS, SIRS y vigilancia clínica integral."),
                card("¿Cuál es la ventana máxima recomendada para iniciar antibióticos IV en choque séptico vs posible sepsis sin choque de baja certeza?", "Dentro de la primera hora (<1 h) en choque séptico o sepsis probable; hasta 3 horas de investigación rápida si no hay choque y la certeza es baja."),
                card("¿Cuántos hemocultivos deben obtenerse antes de iniciar antibióticos en sepsis?", "Al menos 2 sets completos (aerobio y anaerobio por sitio, de 2 venopunciones distintas), siempre sin retrasar el antibiótico más de 45 minutos."),
                card("¿Qué tipo de solución intravenosa sugiere SSC 2021 para la reanimación inicial en sepsis?", "Cristaloides balanceados (Ringer lactato o Plasma-Lyte) a ~30 mL/kg iniciales en hipoperfusión, evitando hidroxietilalmidones y excesos de salina 0.9 %."),
                card("¿Qué parámetro clínico simple demostró eficacia comparable al lactato para guiar la reanimación en ANDROMEDA-SHOCK?", "El tiempo de llenado capilar (meta <3 segundos) evaluado de forma seriada."),
                card("¿Cuál es el vasopresor de primera línea en choque séptico y qué vía puede usarse si aún no hay CVC?", "Norepinefrina (meta PAM >=65 mmHg); puede iniciarse temporalmente por una vena periférica proximal segura para no retrasar la corrección de la hipotensión."),
                card("¿Cuál es el vasopresor de segunda línea sugerido cuando aumenta el requerimiento de norepinefrina en choque séptico?", "Vasopresina a dosis fija de 0.03 unidades/minuto añadida a norepinefrina (alrededor de 0.25–0.50 mcg/kg/min)."),
                card("¿Qué dosis y criterio definen el uso de esteroides en choque séptico refractario?", "Hidrocortisona IV 200 mg/día (50 mg cada 6 horas o infusión continua) en pacientes con requerimiento sostenido de vasopresores."),
                card("¿En qué plazo ideal debe ejecutarse el control del foco infeccioso en sepsis?", "Tan pronto como sea factible y preferentemente en <6–12 horas (drenaje de abscesos, desobstrucción urinaria/biliar, retiro de catéter infectado o desbridamiento)."),
                card("¿Qué utilidad validada tiene la procalcitonina en el manejo de la sepsis?", "Apoyar la decisión de SUSPENDER antibióticos cuando el paciente mejora y la PCT cae <0.5 ng/mL o >80 % de su pico (no sirve para retrasar el inicio en choque)."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 71 años ingresa por neumonía con fiebre, frecuencia cardiaca 118 lpm, TA 84/50 mmHg que responde parcialmente a 2 L de Ringer lactato pero exige iniciar norepinefrina para sostener PAM 66 mmHg, y lactato sérico de 3.4 mmol/L. ¿Cuál es su clasificación según Sepsis-3?",
                    [
                        "Síndrome de respuesta inflamatoria sistémica no complicado",
                        "Sepsis sin choque porque la PAM ya está en 66 mmHg",
                        "Choque séptico, al requerir vasopresores para PAM >=65 mmHg junto con lactato >2 mmol/L pese a reanimación hídrica",
                        "Sepsis grave estadio II",
                    ],
                    2,
                    "Cumple exactamente ambos criterios operativos de choque séptico Sepsis-3 (vasopresor para PAM >=65 mmHg + lactato >2 mmol/L tras fluidos).",
                ),
                preg(
                    "Un paciente con sospecha de choque séptico abdominal aún no cuenta con catéter venoso central y su PAM se mantiene en 54 mmHg tras el bolo inicial de cristaloides. ¿Cuál es la conducta correcta según SSC 2021?",
                    [
                        "Esperar 90 minutos a que el equipo de procedimientos instale un catéter central antes de iniciar cualquier vasopresor",
                        "Iniciar norepinefrina de inmediato a través de una vía venosa periférica proximal segura mientras se tramita un acceso venoso central",
                        "Iniciar dopamina periférica porque no produce extravasación",
                        "Administrar 4 litros más de hidroxietilalmidón hasta subir la presión",
                    ],
                    1,
                    "SSC 2021 recomienda iniciar norepinefrina periférica temporal en vena proximal bien vigilada antes que permitir hipotensión sostenida.",
                ),
                preg(
                    "¿Cuál de las siguientes combinaciones de acciones en la primera hora de choque séptico es la MÁS apegada a la Surviving Sepsis Campaign 2021?",
                    [
                        "Solicitar procalcitonina y esperar su resultado antes de prescribir antibióticos",
                        "Aplicar antibióticos primero y tomar hemocultivos 6 horas después solo si persiste fiebre",
                        "Guiar la reanimación exclusivamente buscando una presión venosa central (PVC) de 14–16 mmHg",
                        "Tomar 2 sets de hemocultivos antes de antibióticos sin retrasarlos, medir lactato, iniciar antibiótico IV amplio espectro en <1 h y cristaloides balanceados guiados dinámicamente",
                    ],
                    3,
                    "El paquete de la primera hora integra lactato, >=2 sets de hemocultivos previos sin demora, antibióticos IV en <1 h y cristaloides balanceados con evaluación dinámica (no PVC estática).",
                ),
                preg(
                    "Un paciente en choque séptico recibe norepinefrina a 0.35 mcg/kg/min y su PAM oscila en 59 mmHg tras adecuada optimización de precarga. ¿Cuál es el segundo agente vasopresor recomendado por SSC 2021?",
                    [
                        "Dopamina en infusión continua",
                        "Fenilefrina a dosis máxima",
                        "Vasopresina a dosis fija de 0.03 unidades/minuto añadida a norepinefrina",
                        "Dobutamina como monoterapia vasopresora",
                    ],
                    2,
                    "La vasopresina a 0.03 U/min es el agente de segunda línea sugerido para reducir la carga adrenérgica y alcanzar PAM >=65 mmHg con menor riesgo de arritmias.",
                ),
                preg(
                    "En un paciente en choque séptico que continúa requiriendo dosis moderadas-altas de norepinefrina (>=0.25 mcg/kg/min) más vasopresina durante más de 4 horas, ¿qué terapia adyuvante sugiere SSC 2021?",
                    [
                        "Hidrocortisona intravenosa 200 mg/día (50 mg cada 6 horas o en infusión continua)",
                        "Dexametasona 40 mg en bolo único cada 24 horas",
                        "Bicarbonato de sodio en infusión continua aunque el pH sea 7.30",
                        "Transfusión profiláctica de eritrocitos hasta Hb >=10 g/dL",
                    ],
                    0,
                    "La hidrocortisona IV 200 mg/día acelera la reversión del choque séptico refractario; los umbrales de transfusión se mantienen en Hb <7 g/dL.",
                ),
                preg(
                    "Un varón de 60 años con fiebre de 38.6 °C y dolor en flanco derecho ingresa en choque séptico; el ultrasonido renal revela hidronefrosis derecha moderada con un lito impactado en uréter proximal. Ya inició meropenem y norepinefrina. ¿Cuál es la intervención que define su supervivencia inmediata?",
                    [
                        "Duplicar la dosis de meropenem y observar 48 horas",
                        "Agregar antifúngico empírico por 14 días",
                        "Administrar furosemida IV para intentar expulsar el lito",
                        "Descompresión urinaria urgente en <6–12 horas mediante catéter doble J o nefrostomía percutánea (control del foco)",
                    ],
                    3,
                    "La pielonefritis obstructiva con sepsis es una urgencia urológica absoluta: sin drenaje mecánico del tracto obstruido el antibiótico no controla el choque.",
                ),
                preg(
                    "A las 48 horas de ingreso por choque séptico por infección de tejidos blandos, el paciente mejora clínicamente y los hemocultivos reportan Staphylococcus aureus sensible a meticilina (SAMS). Actualmente recibe vancomicina + piperacilina-tazobactam. ¿Cuál es la conducta PROA correcta?",
                    [
                        "Suspender piperacilina-tazobactam y cambiar vancomicina por cefazolina o dicloxacilina IV (betalactámico antiestafilocócico dirigido)",
                        "Mantener vancomicina y piperacilina-tazobactam durante 14 días porque 'ya está mejorando'",
                        "Cambiar vancomicina por linezolid oral y agregar meropenem",
                        "Suspender todos los antibióticos a las 48 horas porque ya no tiene fiebre",
                    ],
                    0,
                    "En bacteriemia por SAMS los betalactámicos antiestafilocócicos (cefazolina/oxacilina/dicloxacilina) son bactericidas superiores a vancomicina y reducen mortalidad y nefrotoxicidad.",
                ),
                preg(
                    "¿Cuál es la meta glucémica segura recomendada en un paciente hospitalizado con sepsis que requiere protocolo de insulina intravenosa?",
                    [
                        "80 a 110 mg/dL estrictos para disminuir la inflamación",
                        "140 a 180 mg/dL, iniciando insulina tras dos mediciones consecutivas >180 mg/dL",
                        "200 a 260 mg/dL para proteger el cerebro",
                        "No se debe administrar insulina en sepsis por riesgo de acidosis láctica",
                    ],
                    1,
                    "El ensayo NICE-SUGAR demostró que el control estricto (80–110 mg/dL) incrementa la hipoglucemia grave y la mortalidad frente al rango seguro de 140–180 mg/dL.",
                ),
            ],
            "caso": {
                "titulo": "Código Sepsis en urgencias: manejo integral de choque séptico biliar",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 23:00 h valoras en urgencias a una mujer de 69 años con antecedente de colelitiasis que acude por fiebre de 39.4 °C, ictericia, dolor en cuadrante superior derecho y somnolencia de 8 horas de evolución. Sus signos vitales son TA 76/44 mmHg (PAM 55), FC 124 lpm, FR 28 rpm, SpO2 93 % al aire ambiente y llenado capilar de 5 segundos. ¿Qué conjunto de acciones ejecutas en los primeros 60 minutos?",
                        "opciones": [
                            {
                                "t": "Activar protocolo de choque séptico: canalizar dos accesos periféricos, tomar laboratorios completos con lactato y >=2 sets de hemocultivos antes de antibióticos sin retrasarlos, iniciar antibiótico IV de amplio espectro biliar (p. ej. piperacilina-tazobactam o cefepime + metronidazol) en <1 hora, administrar cristaloides balanceados (~30 mL/kg en bolos reevaluados) y solicitar ultrasonido biliar urgente",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Ejecución ejemplar del paquete de la primera hora: cubriste cultivos, lactato, antibiótico empírico de foco biliar sin demora, cristaloides balanceados y diagnóstico anatómico del foco.",
                            },
                            {
                                "t": "Solicitar primero tomografía abdominal contrastada y esperar resultados de biometría, bilirrubinas y procalcitonina antes de decidir si inicias antibióticos",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Retraso potencialmente fatal: la tríada de Charcot más hipotensión y alteración mental (péntada de Reynolds) indica colangitis aguda con choque séptico, donde cada hora sin antibiótico eleva la mortalidad.",
                            },
                            {
                                "t": "Administrar 4 litros de solución salina al 0.9 % en carga rápida y diferir hemocultivos hasta que ingrese a piso mañana",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error doble: las cargas masivas no monitorizadas de salina inducen acidosis hiperclorémica y edema pulmonar, y los hemocultivos pierden sensibilidad si se toman después del antibiótico.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Llegan resultados: lactato 4.8 mmol/L, bilirrubina total 5.4 mg/dL, plaquetas 108,000/uL, creatinina 1.9 mg/dL y el ultrasonido muestra dilatación del colédoco de 13 mm con lito impactado distal. Tras 2,000 mL de Ringer lactato la PAM sigue en 58 mmHg, la elevación pasiva de piernas ya no mejora la presión de pulso y el llenado capilar sigue en 4.5 segundos. Aún no tiene catéter venoso central. ¿Cuál es tu decisión inmediata?",
                        "opciones": [
                            {
                                "t": "Iniciar norepinefrina IV por vía periférica proximal segura para alcanzar PAM >=65 mmHg mientras se programa acceso central, evitar más bolos innecesarios de volumen y coordinar CPRE descompresiva de urgencia (<6–12 h) para control definitivo del foco biliar",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Brillante integración fisiológica y clínica: evitaste la sobrecarga hídrica, iniciaste norepinefrina sin demora y activaste el control endoscópico urgente del foco.",
                            },
                            {
                                "t": "Pasar otros 2 litros de solución salina y esperar a colocar catéter central antes de iniciar cualquier vasopresor",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Riesgoso: la prueba dinámica mostró ausencia de respuesta a precarga y postergar la norepinefrina prolonga la hipoperfusión coronaria, cerebral y renal.",
                            },
                            {
                                "t": "Iniciar dopamina IV y diferir la CPRE 5 días hasta que se normalicen las bilirrubinas solo con antibióticos",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: la dopamina es inferior a la norepinefrina y una colangitis aguda con choque séptico no responde sin descompresión biliar temprana.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Se realiza CPRE exitosa con extracción del cálculo y drenaje purulento franco. Cuarenta y ocho horas después la paciente está afebril, despierta, sin vasopresores, tolerando dieta blanda, con lactato de 1.1 mmol/L. Los dos hemocultivos aíslan Klebsiella pneumoniae multisensible (sensible a ceftriaxona, ampicilina-sulbactam y ciprofloxacino). Actualmente sigue con meropenem (se escaló en UCI). ¿Qué decisión PROA tomas en el pase de visita?",
                        "opciones": [
                            {
                                "t": "Desescalar meropenem a un antibiótico dirigido de espectro más estrecho (p. ej. terapia secuencial oral con ciprofloxacino o amoxicilina-clavulanato según antibiograma) y completar un curso corto total de 4–7 días tras el control exitoso del foco",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente aplicación de PROA: protegiste a la paciente contra C. difficile, toxicidad y selección de bacterias resistentes tras lograr control de foco y estabilidad clínica.",
                            },
                            {
                                "t": "Mantener meropenem intravenoso durante 21 días completos por haber estado inicialmente en choque séptico",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Sobretratamiento innecesario: mantener un carbapenémico frente a un germen multisensible tras controlar el foco solo eleva costos, estancia y resistencia bacteriana.",
                            },
                            {
                                "t": "Añadir vancomicina y fluconazol profilácticos para prevenir recaídas",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Injustificado y perjudicial: agregar antibióticos sin evidencia microbiológica multiplica toxicidad renal y disbiosis.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manejo sobresaliente de principio a fin. Dominaste el paquete de la primera hora, el soporte hemodinámico sin sobrecarga, el control urgente del foco biliar y el desescalamiento antibiótico responsable.",
                    },
                },
            },
            "guias": [
                {"nombre": "Surviving Sepsis Campaign — International Guidelines for Management of Sepsis and Septic Shock 2021", "anio": 2021, "url": "https://www.sccm.org/Clinical-Resources/Guidelines/Guidelines/Surviving-Sepsis-Guidelines-2021"},
                {"nombre": "JAMA — The Third International Consensus Definitions for Sepsis and Septic Shock (Sepsis-3)", "anio": 2016, "url": "https://jamanetwork.com/journals/jama/fullarticle/2492881"},
                {"nombre": "JAMA — Effect of a Resuscitation Strategy Targeting Peripheral Perfusion Status vs Serum Lactate Levels (ANDROMEDA-SHOCK)", "anio": 2019, "url": "https://jamanetwork.com/journals/jama/fullarticle/2724361"},
                {"nombre": "NEJM — Early Restrictive or Liberal Fluid Management for Sepsis-Induced Hypotension (CLOVERS Trial)", "anio": 2023, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2212663"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b6-infecciones-hospitalarias",
            "numero": 4,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Infecciones prevalentes en hospitalización",
            "subtitulo": "IVU complicada y pielonefritis, infecciones de piel y tejidos blandos, bacteriemia asociada a catéter y abordaje inicial del paciente con VIH",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Bacteriuria asintomática vs pielonefritis, celulitis vs absceso/fascitis necrosante, DTP en bacteriemia por CVC y abordaje inicial de VIH",
            "preguntaInicial": "En un solo pase de visita ves a una anciana con sonda y urocultivo positivo asintomática, a un diabético con celulitis de pierna y dolor desproporcionado, a un paciente febril con catéter central y a un joven con candidiasis oral sin diagnóstico previo: ¿cuál NO requiere antibióticos, cuál exige quirófano inmediato, cuándo retiras el catéter y qué estudios solicitas al confirmar VIH?",
            "resumen": {
                "intro": "Gran parte del trabajo cotidiano del residente de primer año en pisos de Medicina Interna gira alrededor de cuatro grandes escenarios infecciosos: infecciones de vías urinarias complicadas, infecciones de piel y tejidos blandos, bacteriemias asociadas a catéteres vasculares y el diagnóstico y estabilización inicial del paciente hospitalizado con infección por VIH. En cada uno de ellos la excelencia clínica exige distinguir colonización de infección real, reconocer signos tempranos de gravedad que requieren cirugía o retiro de dispositivos, y solicitar las pruebas diagnósticas y profilaxis exactas sin sobretratar ni omitir riesgos vitales.",
                "secciones": [
                    {
                        "titulo": "Infección de vías urinarias complicada, pielonefritis y bacteriuria asintomática",
                        "rotulos": [
                            "Regla de oro contra tratar bacteriuria asintomática",
                            "Diagnóstico de pielonefritis e IVU complicada",
                            "Esquemas empíricos según riesgo de BLEE",
                            "Cuándo solicitar imagen renal urgente",
                            "Duración de tratamiento e IVU asociada a sonda",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-infecciones",
                            "Mapa diagnóstico y terapéutico de las cuatro infecciones prevalentes en piso de Medicina Interna: IVU, tejidos blandos, CVC y VIH.",
                        ),
                        "puntos": [
                            "El error más frecuente en piso es tratar la bacteriuria asintomática (urocultivo positivo con o sin piuria sin síntomas urinarios ni fiebre sin otro foco): IDSA indica NO tamizar ni tratar en ancianos institucionalizados, diabéticos ni usuarios de sonda vesical, porque solo selecciona resistencia y C. difficile; las únicas dos excepciones claras son el embarazo y procedimientos urológicos con riesgo de sangrado mucoso.",
                            "La pielonefritis aguda y la IVU complicada (varones, embarazo, obstrucción, litiasis, catéteres, trasplante o fiebre con dolor lumbar y puñopercusión positiva) exigen tomar SIEMPRE urocultivo antes del antibiótico (más hemocultivos si requiere hospitalización o sepsis) para dirigir la terapia.",
                            "En pielonefritis hospitalizada sin choque ni factores de resistencia, ceftriaxona IV es una opción empírica estándar; ante riesgo de enterobacterias BLEE (hospitalización o antibióticos <90 días, aislamiento previo por BLEE, sonda crónica o choque), inicia ertapenem (o meropenem si hay riesgo de Pseudomonas/choque) y desescala con el cultivo.",
                            "Solicita ultrasonido o tomografía renal urgente si la pielonefritis cursa con sepsis/choque, sospecha de obstrucción o litiasis, elevación de creatinina, diabetes descontrolada (descartar pielonefritis enfisematosa o absceso renal) o fiebre persistente tras 48–72 horas de antibiótico adecuado.",
                            "En IVU asociada a sonda vesical (CAUTI), retira la sonda si ya no es indispensable o cámbiala antes de tomar el urocultivo cuando lleve >2 semanas instalada (para evitar cultivar la biopelícula); al estabilizar, completa 7 días por vía oral según antibiograma.",
                        ],
                    },
                    {
                        "titulo": "Infecciones de piel y tejidos blandos: celulitis, abscesos y fascitis necrosante",
                        "rotulos": [
                            "Diferenciación purulenta (SARM) vs no purulenta (estreptococo)",
                            "Manejo de abscesos cutáneos y celulitis típica",
                            "Imitadores frecuentes de celulitis en piso",
                            "Señales de alarma de fascitis necrosante",
                            "Manejo quirúrgico y antibiótico urgente de infección necrosante",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Planos anatómicos de las infecciones de piel y tejidos blandos (erisipela, celulitis, absceso y fascitis necrosante) y focos profundos.",
                        ),
                        "puntos": [
                            "IDSA clasifica las infecciones de piel y tejidos blandos en dos ramas: la celulitis o erisipela NO purulenta (eritema, calor y dolor sin pus) se debe sobre todo a estreptococos beta-hemolíticos, mientras las infecciones purulentas (abscesos, forúnculos con exudado) se deben a Staphylococcus aureus, incluido SARM.",
                            "Todo absceso cutáneo exige incisión y drenaje completos, añadiendo antibiótico anti-SARM (TMP-SMX, doxiciclina o clindamicina) si hay fiebre, inmunosupresión o celulitis extensa. En celulitis no purulenta basta un betalactámico (cefazolina o ceftriaxona), sumando vancomicina/linezolid solo si hay trauma penetrante, SARM previo, drogas IV o choque.",
                            "Hasta un tercio de las 'celulitis bilaterales' no son infecciones: piensa en dermatitis por estasis venosa (bilateral, crónica, pruriginosa, afebril), TVP, gota o lipodermatoesclerosis; delimita el borde con marcador al ingreso y eleva la extremidad para medir evolución real.",
                            "Sospecha fascitis necrosante ante dolor desproporcionado a los hallazgos cutáneos, rápida progresión en horas, edema leñoso más allá del eritema, bulas hemorrágicas, equimosis/necrosis, anestesia local, crepitación o choque; un puntaje LRINEC bajo NUNCA descarta la enfermedad ante sospecha clínica.",
                            "Ante sospecha de fascitis necrosante la prioridad absoluta es cirugía y desbridamiento inmediato (sin retrasar por resonancia ni TC), más cobertura IV triple: vancomicina o linezolid (SARM) + piperacilina-tazobactam o meropenem (polimicrobiana) + clindamicina (o linezolid) para bloquear exotoxinas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente de 54 años con diabetes mal controlada acude por fiebre, TA 86/52 mmHg y dolor lacerante extremo en la pierna derecha; la piel apenas muestra eritema difuso con dos bulas violáceas y edema muy tenso. ¿Por qué no debes esperar una resonancia magnética ni tratarlo solo con cefazolina?",
                            "respuesta": "Porque el dolor desproporcionado, las bulas hemorrágicas y la hipotensión son señales cardinales de fascitis necrosante; exige desbridamiento quirúrgico emergente inmediato y cobertura empírica de amplio espectro más inhibidor de toxinas (vancomicina + piperacilina-tazobactam o meropenem + clindamicina, o linezolid + carbapenémico).",
                        },
                    },
                    {
                        "titulo": "Bacteriemia asociada a catéter venoso central (BRC): diagnóstico y retiro",
                        "rotulos": [
                            "Sospecha clínica y hemocultivos pareados",
                            "Interpretación del tiempo diferencial de positividad (DTP)",
                            "Indicaciones absolutas de retiro inmediato del catéter",
                            "Esquema empírico inicial y duración según germen",
                            "Prevención en piso: paquetes de inserción y retiro temprano",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Mecanismos de colonización extraluminal e intraluminal del catéter venoso central y fundamento del tiempo diferencial de positividad.",
                        ),
                        "puntos": [
                            "Sospecha bacteriemia asociada a catéter (BRC) ante fiebre, escalofríos al manipular el CVC, hipotensión o eritema local sin otro foco; toma simultáneamente e igual volumen de sangre un set del catéter y uno periférico rotulando hora exacta y sitio.",
                            "El Tiempo Diferencial de Positividad (DTP) confirma BRC cuando el mismo patógeno crece >=2 horas (120 min) ANTES en el frasco del catéter que en el periférico, reflejando mayor inóculo en la biopelícula; también la confirma una punta de catéter >=15 UFC con el mismo germen en sangre.",
                            "Retira el CVC de forma obligatoria e inmediata en choque séptico, tunelitis, tromboflebitis supurativa, endocarditis, bacteriemia >72 h o aislamiento de S. aureus, Candida spp., Pseudomonas aeruginosa, gramnegativos resistentes o micobacterias; solo en estafilococos coagulasa negativos estables puede valorarse sellado antibiótico.",
                            "Inicia cobertura empírica con vancomicina más cobertura antipseudomónica (cefepime, piperacilina-tazobactam o meropenem) si hay sepsis, neutropenia o catéter femoral, sumando equinocandina si existe alto riesgo de candidemia (NPT, antibióticos prolongados); ante S. aureus o Candida repite hemocultivos a las 48–72 h y solicita ecocardiograma (y fondo de ojo en candidemia).",
                            "La prevención en piso exige clorhexidina alcohólica y barrera estéril máxima, evitar accesos femorales cuando sea posible y auditar a diario en la entrega de guardia si el catéter sigue teniendo indicación real para retirarlo oportunamente.",
                        ],
                    },
                    {
                        "titulo": "Abordaje inicial del paciente con VIH en hospitalización",
                        "rotulos": [
                            "Tamizaje universal con pruebas de 4.ª generación",
                            "Evaluación basal indispensable tras confirmar VIH",
                            "Interpretación práctica del conteo de linfocitos CD4",
                            "Principios del inicio oportuno de terapia antirretroviral",
                            "Confidencialidad, consejería y enlace a atención ambulatoria",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-infecciones",
                            "Ruta hospitalaria ante diagnóstico nuevo o conocido de VIH: prueba 4.ª generación, panel basal, perfil por CD4 y profilaxis oportunista.",
                        ),
                        "puntos": [
                            "Ofrece tamizaje de VIH (con consentimiento informado y confidencialidad conforme a NOM-010-SSA2) ante neumonía recurrente, tuberculosis, candidiasis oral, herpes zóster extenso, citopenias o pérdida de peso; las pruebas de cuarta generación detectan antígeno p24 y anticuerpos VIH-1/2 acortando la ventana a 2–3 semanas.",
                            "Al confirmar VIH mediante algoritmo suplementario (diferenciadora VIH-1/2 o carga viral en infección aguda), solicita panel basal: conteo de CD4+, carga viral ARN VIH-1, BH, química sanguínea/PFH, EGO, VHB (HBsAg/anti-HBs/anti-HBc), VHC, sífilis (VDRL + treponémica) y tamizaje de tuberculosis.",
                            "Los CD4 estratifican el riesgo oportunista inmediato: tuberculosis y neumococo ocurren a cualquier nivel; <200 cel/uL aparecen P. jirovecii y candidiasis esofágica; <100 cel/uL surgen toxoplasmosis cerebral, criptococosis e histoplasmosis; y <50 cel/uL complejo Mycobacterium avium (MAC) y CMV.",
                            "Se recomienda iniciar terapia antirretroviral (TAR) en TODA persona con VIH sin importar los CD4 (habitualmente inhibidor de integrasa como bictegravir o dolutegravir + dos nucleósidos); tras infecciones oportunistas se inicia en <=2 semanas, EXCEPTO en meningitis criptocócica (diferir 4–6 semanas) y meningitis tuberculosa para evitar SIRI intracraneal fatal.",
                            "Entrega el diagnóstico en privado y sin estigma, explicando que el TAR moderno permite expectativa de vida cercana a la normal y el principio 'Indetectable = Intransmisible' (I = I), garantizando vinculación efectiva a su clínica de VIH (CAPASITS/SAIH).",
                        ],
                    },
                    {
                        "titulo": "Tamizaje de infecciones oportunistas y profilaxis primaria en VIH avanzado",
                        "rotulos": [
                            "Profilaxis contra Pneumocystis jirovecii (<200 CD4)",
                            "Tamizaje y profilaxis de Toxoplasma gondii (<100 CD4)",
                            "Tamizaje obligatorio de antígeno criptocócico (<100 CD4)",
                            "Tamizaje de tuberculosis e infecciones fúngicas endémicas",
                            "Cuándo NO indicar profilaxis de rutina para MAC",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-infecciones-foco",
                            "Correlación clínica entre el umbral de linfocitos CD4+, las infecciones oportunistas clave y la profilaxis primaria en pacientes hospitalizados.",
                        ),
                        "puntos": [
                            "Todo paciente con conteo de CD4 menor a 200 cel/uL (o con antecedente de candidiasis orofaríngea) debe recibir profilaxis primaria contra Pneumocystis jirovecii: el fármaco de elección es trimetoprim-sulfametoxazol (TMP-SMX, habitualmente una tableta de doble concentración 160/800 mg diaria o tres veces por semana), que además protege contra infecciones bacterianas y toxoplasmosis; en alergia leve puede intentarse desensibilización y, si es intolerante, usar dapsona (descartando deficiencia de G6PD) o atovacuona.",
                            "En pacientes con CD4 menor a 100 cel/uL debes solicitar IgG sérica para Toxoplasma gondii: si resulta positiva, el paciente requiere profilaxis primaria contra encefalitis por Toxoplasma, la cual queda cubierta con TMP-SMX de doble concentración una tableta diaria; si la IgG es negativa, se orienta sobre medidas higiénicas (evitar carne mal cocida y contacto directo con heces de gato).",
                            "Una intervención sencilla y salvavidas recomendada en todo paciente con CD4 menor a 100 cel/uL (incluso sin cefalea evidente) es solicitar antígeno criptocócico sérico (CrAg por flujo lateral): un resultado positivo obliga a descartar meningitis criptocócica mediante punción lumbar (midiendo presión de apertura y CrAg en LCR) y administrar tratamiento antifúngico preemptivo con fluconazol o inducción con anfotericina B liposomal + flucitosina según el compromiso meníngeo.",
                            "La tuberculosis puede presentarse en cualquier nivel de CD4 y con patrones radiográficos atípicos (infiltrados basales, linfadenopatía mediastinal o radiografía normal) cuando los CD4 son bajos: ante tos, fiebre o pérdida de peso solicita baciloscopía y prueba molecular rápida (GeneXpert MTB/RIF) en esputo y considera LAM urinario en pacientes con enfermedad avanzada grave; en regiones endémicas de México ten también presente la histoplasmosis diseminada en pacientes con fiebre, pancitopenia, LDH muy alta y lesiones cutáneas o hepatosplenomegalia.",
                            "A diferencia de recomendaciones antiguas, las guías vigentes ya NO recomiendan profilaxis primaria de rutina contra complejo Mycobacterium avium (azitromicina semanal) en pacientes con CD4 <50 cel/uL cuando se va a iniciar terapia antirretroviral de inmediato, reservándola únicamente para quienes no puedan recibir TAR o permanezcan persistentemente virémicos pese a terapia, previa exclusión de infección diseminada activa.",
                        ],
                    },
                    {
                        "titulo": "Prevención de infecciones asociadas a la atención de la salud (IAAS) en piso",
                        "rotulos": [
                            "Higiene de manos y precauciones de aislamiento",
                            "Prevención de CAUTI y retiro diario de sondas",
                            "Prevención de neumonía hospitalaria y aspiración",
                            "Diagnóstico racional y aislamiento de Clostridioides difficile",
                            "Conciliación antimicrobiana diaria del R1",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-infecciones",
                            "Medidas diarias del residente R1 para prevenir infecciones nosocomiales, reducir dispositivos invasivos y evitar brotes hospitalarios.",
                        ),
                        "puntos": [
                            "Las infecciones asociadas a la atención de la salud (IAAS) prolongan la estancia, disparan costos y elevan la mortalidad prevenible: el cumplimiento riguroso de los cinco momentos de higiene de manos (con alcohol-gel para la mayoría de patógenos y estrictamente agua y jabón ante esporas de Clostridioides difficile o norovirus) junto con precauciones oportunas de contacto, gotas o aerosoles es el pilar más efectivo del hospital.",
                            "La mejor forma de prevenir la infección urinaria asociada a sonda es evitar colocarla por conveniencia (como incontinencia o cuantificación rutinaria de orina en pacientes continentes que pueden usar cómodo o pañal pesado) y evaluar cada mañana si persiste una indicación médica real (retención urinaria aguda, monitoreo estricto en choque/UCI, cirugía urológica o úlceras sacras grado III–IV en incontinentes).",
                            "En el paciente encamado en piso de Medicina Interna, mantener la cabecera elevada a 30–45 grados, realizar higiene bucal diaria, evaluar disfagia antes de reanudar vía oral tras un evento neurológico y movilizar tempranamente reducen significativamente la neumonía nosocomial y por broncoaspiración.",
                            "Ante diarrea acuosa de nueva aparición en un paciente hospitalizado con exposición previa a antibióticos (>=3 evacuaciones líquidas en 24 horas), solicita pruebas para C. difficile únicamente en heces diarreicas sin laxantes recientes (nunca en heces formadas ni como 'prueba de curación'), instaura aislamiento de contacto con lavado de manos con agua y jabón, suspende el antibiótico precipitante si es posible e inicia vancomicina oral (125 mg cada 6 horas) o fidaxomicina.",
                            "Como rutina final de cada pase de visita, documenta siempre en tu nota de evolución el 'día de antibiótico' (por ejemplo día 3 de 7), la indicación clínica exacta, la revisión de cultivos pendientes y los días de permanencia de cada catéter central o sonda vesical: esa simple disciplina sistemática reduce drásticamente las infecciones nosocomiales y el sobretratamiento en Medicina Interna.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 31 años recién diagnosticado con VIH ingresa por meningitis criptocócica confirmada con CD4 de 42 cel/uL y está recibiendo anfotericina B liposomal más flucitosina. El residente de guardia propone iniciar terapia antirretroviral esa misma noche para subir rápido sus CD4. ¿Qué le respondes?",
                            "respuesta": "Que debe DIFERIRSE el inicio de la terapia antirretroviral entre 4 y 6 semanas tras iniciar el tratamiento antifúngico efectivo (ensayo COAT), porque iniciar TAR de inmediato en meningitis criptocócica aumenta significativamente la mortalidad por síndrome inflamatorio de reconstitución inmune (SIRI) intracraneal e hipertensión intracraneal.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Decisiones rápidas ante las cuatro infecciones hospitalarias clave",
                    "columnas": ["Escenario", "Error más frecuente", "Conducta basada en evidencia"],
                    "filas": [
                        ["Bacteriuria asintomática", "Dar antibiótico solo por EGO/urocultivo positivo", "NO tratar salvo embarazo o procedimiento urológico con sangrado"],
                        ["Piel y tejidos blandos", "Tratar absceso solo con betalactámico o retrasar fascitis", "Drenaje + SARM si purulenta; cirugía inmediata + triple esquema si fascitis"],
                        ["Bacteriemia por CVC", "Dejar el catéter infectado por S. aureus o Candida", "Hemocultivo pareado (DTP >=2 h) y retiro inmediato en S. aureus, Candida, Pseudomonas o choque"],
                        ["VIH hospitalizado", "Iniciar TAR el día 1 en meningitis criptocócica", "CD4 + CV + CrAg (<100) + TMP-SMX (<200); diferir TAR 4–6 sem en criptococosis meníngea"],
                        ["Sonda vesical / CVC", "Mantener dispositivos por inercia sin indicación", "Auditar necesidad a diario y retirar tan pronto deje de ser indispensable"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir antibióticos para bacteriuria asintomática en un adulto mayor con sonda vesical o delirium sin foco urinario real, precipitando infección por C. difficile.",
                    "Confiar en un puntaje LRINEC bajo o esperar una resonancia magnética para descartar fascitis necrosante ante dolor desproporcionado, bulas hemorrágicas o choque.",
                    "Intentar 'salvar' un catéter venoso central colonizado por Staphylococcus aureus, Candida spp. o Pseudomonas aeruginosa, disparando endocarditis y mortalidad.",
                    "Omitir el tamizaje de antígeno criptocócico sérico en un paciente con VIH y CD4 <100 cel/uL o iniciar TAR el primer día de una meningitis criptocócica.",
                ],
                "perlas": [
                    "Solo dos grupos requieren tratamiento de bacteriuria asintomática: mujeres embarazadas y pacientes sometidos a procedimientos urológicos con sangrado mucoso.",
                    "Celulitis no purulenta = estreptococo beta-hemolítico (betalactámico); absceso purulento = drenaje + cobertura anti-SARM; dolor desproporcionado + toxicidad = quirófano urgente.",
                    "Un tiempo diferencial de positividad (DTP) >=2 horas entre el hemocultivo del catéter y el periférico confirma bacteriemia asociada a catéter.",
                    "En VIH con CD4 <200 cel/uL indica TMP-SMX contra P. jirovecii; si CD4 <100 cel/uL solicita además antígeno criptocócico sérico e IgG para Toxoplasma.",
                ],
            },
            "guion": {
                "entrada": "En el cuarto tema del Bloque 6 revisaremos las infecciones que verás prácticamente todas las semanas en pisos de Medicina Interna: infecciones urinarias complicadas y pielonefritis, infecciones de piel y tejidos blandos, bacteriemias asociadas a catéter venoso central y el abordaje inicial del paciente hospitalizado con VIH.",
                "puentes": [
                    "Empecemos por las infecciones urinarias en hospitalización: cuándo tratar una pielonefritis con cobertura para BLEE y por qué la bacteriuria asintomática casi nunca debe recibir antibióticos.",
                    "Pasemos ahora a piel y tejidos blandos, separando la celulitis estreptocócica de los abscesos por SARM y aprendiendo a detectar en minutos una fascitis necrosante.",
                    "A continuación abordaremos la bacteriemia asociada a catéter venoso central: cómo tomar hemocultivos pareados, interpretar el tiempo diferencial de positividad y cuándo retirar el catéter sin dudar.",
                    "Enseguida revisaremos el abordaje inicial del paciente con VIH en piso, desde la prueba de cuarta generación hasta el mapa pronóstico de los linfocitos CD4 y el momento seguro de iniciar terapia antirretroviral.",
                    "Profundicemos también en las profilaxis primarias y el tamizaje de infecciones oportunistas críticas como Pneumocystis, Toxoplasma y criptococosis.",
                    "Y cerraremos con las medidas diarias de prevención de infecciones asociadas a la atención de la salud que todo R1 debe liderar en su servicio.",
                ],
                "cierre": "El manejo inteligente de las infecciones hospitalarias se resume en tres verbos: diferenciar colonización de enfermedad real, controlar o retirar el foco mecánico a tiempo y proteger a los pacientes vulnerables con diagnósticos y profilaxis oportunos.",
            },
            "tarjetas": [
                card("¿Cuáles son las únicas dos indicaciones claras para tratar bacteriuria asintomática según IDSA?", "Embarazo y antes de procedimientos urológicos invasivos con riesgo previsto de sangrado de la mucosa."),
                card("¿Qué patógeno predomina en la celulitis no purulenta frente a un absceso cutáneo purulento?", "Estreptococos beta-hemolíticos en celulitis no purulenta (betalactámico); Staphylococcus aureus incluido SARM en infecciones purulentas (drenaje + cobertura anti-SARM)."),
                card("¿Qué hallazgos clínicos obligan a sospechar fascitis necrosante?", "Dolor desproporcionado a los hallazgos cutáneos, rápida progresión en horas, bulas hemorrágicas, equimosis/necrosis, crepitación subcutánea, anestesia local y toxicidad sistémica o choque."),
                card("¿Cuál es la intervención prioritaria e insustituible ante sospecha clínica de fascitis necrosante?", "Exploración y desbridamiento quirúrgico emergente inmediato, junto con antibióticos IV de amplio espectro + clindamicina (o linezolid) para inhibir toxinas."),
                card("¿Cómo se interpreta el Tiempo Diferencial de Positividad (DTP) en sospecha de bacteriemia por catéter?", "El crecimiento del mismo microorganismo >=2 horas (120 min) ANTES en el hemocultivo tomado del catéter que en el hemocultivo periférico simultáneo confirma BRC."),
                card("¿Qué cuatro microorganismos obligan SIEMPRE a retirar un catéter venoso central en bacteriemia asociada a catéter?", "Staphylococcus aureus, Candida spp., Pseudomonas aeruginosa y bacilos gramnegativos multidrogorresistentes (además de choque séptico, tunelitis o tromboflebitis)."),
                card("¿Qué estudios complementarios obligatorios requiere una bacteriemia por S. aureus o una candidemia?", "Hemocultivos de control a las 48–72 h para documentar depuración, ecocardiograma en S. aureus y examen de fondo de ojo en candidemia."),
                card("¿Qué detectan las pruebas de tamizaje de VIH de cuarta generación y cuál es su periodo de ventana?", "Detectan simultáneamente antígeno p24 y anticuerpos anti-VIH-1/2, acortando el periodo de ventana a aproximadamente 2–3 semanas."),
                card("¿A partir de qué conteo de linfocitos CD4 se indica profilaxis primaria contra Pneumocystis jirovecii y con qué fármaco?", "CD4 <200 cel/uL (o candidiasis orofaríngea), con trimetoprim-sulfametoxazol (TMP-SMX) como primera elección."),
                card("¿Qué prueba sanguínea obligatoria de tamizaje oportunista debe solicitarse en todo paciente con VIH y CD4 <100 cel/uL?", "Antígeno criptocócico sérico (CrAg) para detectar infección temprana y descartar meningitis criptocócica, además de IgG para Toxoplasma gondii."),
                card("¿En qué infección oportunista grave del SNC debe DIFERIRSE el inicio de TAR 4–6 semanas tras iniciar tratamiento dirigido?", "En la meningitis criptocócica, para evitar un síndrome inflamatorio de reconstitución inmune (SIRI) intracraneal potencialmente fatal."),
                card("¿Qué medida de higiene de manos es obligatoria tras atender a un paciente con infección por Clostridioides difficile?", "Lavado de manos con agua y jabón (y precauciones de contacto), pues el alcohol-gel no elimina las esporas de C. difficile."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 82 años con demencia avanzada y sonda Foley crónica por incontinencia ingresa por fractura de cadera; está afebril, normotensa y sin síntomas urinarios, pero un EGO de rutina muestra leucocituria y el urocultivo reporta >100,000 UFC/mL de E. coli BLEE. ¿Cuál es la conducta correcta?",
                    [
                        "Iniciar ertapenem IV durante 7 días para erradicar la bacteria BLEE antes de quirófano",
                        "No administrar antibióticos (bacteriuria asintomática) y evaluar el retiro de la sonda Foley si no tiene indicación médica estricta",
                        "Iniciar ciprofloxacino oral por 14 días",
                        "Repetir el urocultivo cada 48 horas hasta que salga negativo",
                    ],
                    1,
                    "La bacteriuria asintomática en usuarios de sonda y ancianos NO se trata (ni siquiera ante germen BLEE) salvo embarazo o cirugía urológica con sangrado mucoso.",
                ),
                preg(
                    "Varón de 56 años diabético ingresa por fiebre de 39 °C, escalofríos y dolor intenso en fosa lumbar derecha; hace 3 semanas recibió ciprofloxacino por prostatitis y tuvo un urocultivo previo con E. coli BLEE. Su TA es 104/64 mmHg. ¿Qué estrategia empírica es la más adecuada?",
                    [
                        "Ciprofloxacino oral por 5 días de forma ambulatoria",
                        "Nitrofurantoína oral cada 6 horas",
                        "Tomar urocultivo y hemocultivos, iniciar un carbapenémico IV (p. ej. ertapenem si no hay riesgo de Pseudomonas) y realizar ultrasonido renal para descartar obstrucción o absceso",
                        "Cefalexina oral y vigilancia en domicilio",
                    ],
                    2,
                    "Tiene pielonefritis aguda con alto riesgo de BLEE (aislamiento previo y antibiótico reciente); nitrofurantoína no alcanza concentraciones parenquimatosas renales y fluoroquinolona previa contraindica repetirla empíricamente.",
                ),
                preg(
                    "Un paciente de 48 años presenta un absceso fluctuante de 4 cm en el muslo con drenaje purulento espontáneo, eritema perilesional y fiebre de 38.3 °C. ¿Cuál es el manejo de primera elección?",
                    [
                        "Cefalexina oral sola sin drenar el absceso",
                        "Incisión y drenaje quirúrgico completo del absceso más antibiótico con cobertura anti-SARM (como TMP-SMX o doxiciclina)",
                        "Observación con compresas frías sin drenaje ni antibióticos",
                        "Penicilina benzatínica intramuscular dosis única",
                    ],
                    1,
                    "El drenaje mecánico es indispensable en todo absceso; ante signos sistémicos y tamaño significativo se suma cobertura empírica anti-SARM.",
                ),
                preg(
                    "Una mujer de 61 años con diabetes tipo 2 consulta por dolor insoportable en pierna izquierda iniciado hace 6 horas, TA 82/48 mmHg, FC 128 lpm, piel pálida-violácea con edema tenso y dos bulas hemorrágicas pequeñas. ¿Cuál es la primera prioridad clínica?",
                    [
                        "Activar valoración quirúrgica urgente para desbridamiento inmediato e iniciar cobertura IV empírica (vancomicina + piperacilina-tazobactam o meropenem + clindamicina)",
                        "Solicitar resonancia magnética contrastada para confirmar afectación fascial antes de avisar a cirugía",
                        "Iniciar cefazolina IV sola y reevaluar en 24 horas",
                        "Calcular la escala LRINEC y, si es menor a 6, egresarla con antibiótico oral",
                    ],
                    0,
                    "La fascitis necrosante es un diagnóstico clínico-quirúrgico de emergencia; retrasar el quirófano por imagen o confiar en un LRINEC bajo incrementa dramáticamente la mortalidad.",
                ),
                preg(
                    "Un paciente con catéter venoso central subclavio por nutrición parenteral desarrolla fiebre y escalofríos. Se toman hemocultivos pareados simultáneos: el frasco del catéter positiviza a las 8 horas y el periférico a las 12 horas, ambos con Staphylococcus aureus resistente a meticilina (SARM). ¿Qué conducta es obligatoria?",
                    [
                        "Mantener el catéter aplicando sellado con vancomicina por 7 días",
                        "Retirar el catéter y no dar antibióticos porque la fuente ya se eliminó",
                        "Cambiar el catéter sobre guía metálica en el mismo sitio y administrar cefazolina",
                        "Confirmar bacteriemia asociada a catéter (DTP = 4 h >=2 h), retirar el catéter de inmediato, tratar con vancomicina o daptomicina IV, repetir hemocultivos a las 48–72 h y realizar ecocardiograma",
                    ],
                    3,
                    "En BRC por S. aureus (y más aún SARM) el retiro inmediato del catéter es mandatorio, nunca sobre guía metálica, junto con terapia IV dirigida y búsqueda de endocarditis.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en un paciente con infección por VIH recién diagnosticada exige solicitar antígeno criptocócico sérico (CrAg) y evaluar profilaxis primaria contra Toxoplasma gondii además de P. jirovecii?",
                    [
                        "Conteo de linfocitos CD4 de 480 cel/uL con carga viral de 12,000 copias/mL",
                        "Conteo de linfocitos CD4 de 290 cel/uL sin síntomas",
                        "Conteo de linfocitos CD4 de 68 cel/uL",
                        "Prueba de 4.ª generación negativa repetida",
                    ],
                    2,
                    "Un conteo de CD4 <100 cel/uL es el umbral que dispara el tamizaje obligatorio de antígeno criptocócico sérico y la evaluación de IgG para Toxoplasma (sumado a TMP-SMX por estar <200 cel/uL).",
                ),
                preg(
                    "Un varón de 35 años con VIH recién diagnosticado y CD4 de 135 cel/uL ingresa por neumonía por Pneumocystis jirovecii confirmada, con PaO2 arterial de 58 mmHg al aire ambiente. Además de TMP-SMX a dosis terapéuticas, ¿qué medicamento reduce la mortalidad en este escenario?",
                    [
                        "Prednisona oral (o metilprednisolona IV) iniciada tempranamente junto con el tratamiento anti-Pneumocystis",
                        "Azitromicina semanal profiláctica",
                        "Fluconazol IV profiláctico",
                        "Suspender todo antibiótico y dar solo oxígeno",
                    ],
                    0,
                    "En neumonía por P. jirovecii moderada a grave (PaO2 <70 mmHg o gradiente A-a >=35 mmHg), los corticosteroides sistémicos tempranos reducen significativamente la falla respiratoria y mortalidad.",
                ),
                preg(
                    "Un paciente hospitalizado que recibió ceftriaxona durante 6 días desarrolla 6 evacuaciones líquidas en 24 horas y fiebre leve. Se confirma infección por Clostridioides difficile no fulminante. ¿Qué tratamiento y medida de control de infecciones indicas?",
                    [
                        "Metronidazol IV monoterapia y gel hidroalcohólico",
                        "Loperamida a dosis altas y mantener ceftriaxona",
                        "Vancomicina intravenosa 1 g cada 12 horas",
                        "Vancomicina oral 125 mg cada 6 horas (o fidaxomicina) por 10 días, aislamiento de contacto y lavado de manos estricto con agua y jabón",
                    ],
                    3,
                    "La vancomicina IV no alcanza la luz colónica; la primera línea es vancomicina oral o fidaxomicina, acompañada de aislamiento de contacto y lavado con agua y jabón contra esporas.",
                ),
            ],
            "caso": {
                "titulo": "Piso de Medicina Interna: fiebre intrahospitalaria en paciente con múltiples dispositivos",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en piso a un varón de 63 años hospitalizado hace 9 días por pancreatitis biliar moderada, portador de un catéter venoso central yugular derecho desde el día 2 y una sonda Foley desde su ingreso. Hoy inicia súbitamente fiebre de 39.1 °C, escalofríos intensos durante la infusión por el CVC y TA de 92/56 mmHg. El abdomen está blando y sin dolor nuevo, la radiografía de tórax es normal y el sitio de inserción del CVC muestra discreto eritema. ¿Cuál es tu abordaje diagnóstico y terapéutico inicial?",
                        "opciones": [
                            {
                                "t": "Sospechar bacteriemia asociada a catéter venoso central: tomar hemocultivos pareados simultáneos (uno del CVC y uno periférico del mismo volumen marcando hora exacta), revisar necesidad de retirar la sonda Foley e iniciar cobertura empírica IV con vancomicina más cobertura para bacilos gramnegativos (p. ej. cefepime o piperacilina-tazobactam)",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Conducta impecable: aplicaste el protocolo exacto de hemocultivos pareados para tiempo diferencial de positividad y cubriste empíricamente SARM/estafilococos coagulasa negativos y bacilos nosocomiales.",
                            },
                            {
                                "t": "Solicitar únicamente un EGO y urocultivo tomado de la bolsa recolectora de la sonda Foley e iniciar nitrofurantoína oral",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error triple: nunca se cultiva la bolsa recolectora, la nitrofurantoína no trata bacteriemia ni infecciones sistémicas, y omitiste el foco más probable (el CVC).",
                            },
                            {
                                "t": "Administrar paracetamol y observar 24 horas sin tomar hemocultivos porque el paciente ya recibió antibióticos la semana pasada",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Peligroso: el paciente presenta fiebre, escalofríos relacionados con el catéter e hipotensión incipiente; esperar 24 horas puede precipitar choque séptico franco.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "A las 16 horas el laboratorio de microbiología avisa que el hemocultivo tomado del CVC marcó positivo a las 9 horas y el periférico a las 13 horas (DTP = 4 horas), identificándose levaduras compatibles con Candida albicans (con paciente recibiendo nutrición parenteral total). ¿Cuál es la conducta inmediata obligatoria?",
                        "opciones": [
                            {
                                "t": "Retirar el catéter venoso central de inmediato, iniciar una equinocandina IV (caspofungina o anidulafungina) como primera línea de candidemia, solicitar hemocultivos de control cada 48 horas hasta depuración y pedir valoración oftalmológica (fondo de ojo) para descartar endoftalmitis",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo de libro de candidemia asociada a catéter: el retiro temprano del CVC y la equinocandina de primera línea reducen marcadamente la mortalidad.",
                            },
                            {
                                "t": "Conservar el catéter para no perder la vía de nutrición parenteral e iniciar fluconazol oral 100 mg cada 24 horas",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Inaceptable: Candida forma biopelículas densas que hacen fracasar el tratamiento si no se retira el catéter, y la primera línea en candidemia hospitalaria es una equinocandina IV.",
                            },
                            {
                                "t": "Retirar el catéter sin dar ningún antifúngico porque la candidemia por catéter se resuelve sola al quitarlo",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error mortal: toda candidemia exige tratamiento antifúngico sistémico durante al menos 14 días después del primer hemocultivo negativo y resolución de síntomas.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Mientras el paciente se recupera de la candidemia, en el mismo turno notas candidiasis orofaríngea extensa y pérdida de 10 kg en los últimos 4 meses, por lo que ofreces tamizaje de VIH con consentimiento informado. La prueba de 4.ª generación resulta reactiva y se confirma VIH-1 con conteo de CD4 de 78 cel/uL. ¿Qué estudios y profilaxis son prioritarios ahora antes de iniciar TAR?",
                        "opciones": [
                            {
                                "t": "Solicitar carga viral de VIH, serologías de VHB/VHC/sífilis, tamizaje de tuberculosis, IgG para Toxoplasma y antígeno criptocócico sérico (CrAg por CD4 <100), e iniciar profilaxis primaria con TMP-SMX (cubre P. jirovecii y Toxoplasma si IgG+) asegurando enlace estrecho para inicio oportuno de TAR",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente integración clínica: realizaste el panel basal completo, protegiste contra las dos infecciones oportunistas más frecuentes y aplicaste el tamizaje obligatorio de criptococosis antes del TAR.",
                            },
                            {
                                "t": "Esperar 6 meses a que se recupere de la hospitalización antes de solicitar CD4, carga viral o profilaxis",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Peligroso: con CD4 de 78 cel/uL el paciente tiene riesgo inminente de neumocistosis, toxoplasmosis cerebral y meningitis criptocócica.",
                            },
                            {
                                "t": "Iniciar azitromicina profiláctica como única medida y no solicitar antígeno criptocócico porque no tiene cefalea",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: hoy la prioridad con CD4 <100 es TMP-SMX y tamizaje de CrAg sérico (la antigenemia criptocócica puede preceder semanas a la cefalea), mientras la profilaxis de MAC ya no es de rutina si iniciará TAR.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Excelente resolución clínica multidisciplinaria. Diagnosticaste y manejaste con precisión una candidemia asociada a catéter y realizaste un abordaje basal completo y seguro de un paciente recién diagnosticado con VIH avanzado.",
                    },
                },
            },
            "guias": [
                {"nombre": "IDSA — Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria", "anio": 2019, "url": "https://www.idsociety.org/practice-guideline/asymptomatic-bacteriuria/"},
                {"nombre": "IDSA — Practice Guidelines for the Diagnosis and Management of Skin and Soft Tissue Infections", "anio": 2014, "url": "https://www.idsociety.org/practice-guideline/skin-and-soft-tissue-infections/"},
                {"nombre": "IDSA — Clinical Practice Guidelines for the Diagnosis and Management of Intravascular Catheter-Related Infection", "anio": 2009, "url": "https://www.idsociety.org/practice-guideline/intravascular-catheter-related-infection/"},
                {"nombre": "NIH / DHHS — Guidelines for the Prevention and Treatment of Opportunistic Infections in Adults and Adolescents with HIV", "anio": 2024, "url": "https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-opportunistic-infections/whats-new"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b6-anemias-hemostasia",
            "numero": 5,
            "anio": "R1",
            "bloque": 6,
            "titulo": "Anemias y trastornos de la hemostasia básicos",
            "subtitulo": "Abordaje de anemias por VCM y reticulocitos, estudio ordenado de trombocitopenia (EDTA, PTI, CID, PTT, HIT), tiempos de coagulación y umbrales transfusionales",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo VCM (<80 / 80–100 / >100 fL) y reticulocitos, frotis en trombocitopenia y HIT (4Ts), TP/TTPa/mezclas 1:1 y umbrales transfusionales AABB",
            "preguntaInicial": "Un paciente de 68 años presenta Hb 7.8 g/dL con VCM 112 fL, parestesias distales y plaquetas de 52,000/uL que cayeron 55 % siete días después de iniciar heparina no fraccionada: ¿por qué es peligroso darle solo ácido fólico, qué debes mirar primero en el frotis y cómo interpretas un TTPa prolongado que no corrige en la prueba de mezclas 1:1?",
            "resumen": {
                "intro": "Las alteraciones de la biometría hemática y de los tiempos de coagulación aparecen en casi todos los expedientes de Medicina Interna y suelen desencadenar dos errores opuestos igual de dañinos: solicitar baterías costosas de laboratorio sin algoritmo previo o transfundir hemocomponentes innecesarios que exponen al paciente a sobrecarga circulatoria y reacciones inmunes. Para el residente de primer año, dominar el abordaje estructurado de las anemias mediante el volumen corpuscular medio (VCM) y el índice de reticulocitos, descartar sistemáticamente pseudotrombocitopenia y emergencias trombocitopénicas como la PTT y la HIT, interpretar TP/TTPa con pruebas de mezclas y aplicar umbrales transfusionales restrictivos basados en evidencia es fundamental en la práctica diaria.",
                "secciones": [
                    {
                        "titulo": "Abordaje estructurado de la anemia por VCM e índice de reticulocitos",
                        "rotulos": [
                            "Definición de anemia y lectura inicial de la biometría",
                            "Cálculo e interpretación del índice reticulocitario",
                            "Anemia microcítica (<80 fL): ferropenia como causa principal",
                            "Anemia de enfermedad crónica vs rasgo talasémico (Mentzer)",
                            "Búsqueda obligatoria de la etiología de toda ferropenia",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-anemias-hemostasia",
                            "Algoritmo clínico de anemias por VCM y reticulocitos, abordaje de trombocitopenia, tiempos de coagulación y umbrales transfusionales.",
                        ),
                        "puntos": [
                            "La OMS define anemia como hemoglobina <13.0 g/dL en varones adultos y <12.0 g/dL en mujeres no embarazadas (<11.0 en embarazo). El abordaje sistemático combina siempre dos ejes: morfología por VCM (microcítica <80 fL, normocítica 80–100 fL y macrocítica >100 fL) y respuesta medular mediante reticulocitos, apoyados por el frotis de sangre periférica.",
                            "El porcentaje crudo de reticulocitos sobreestima la respuesta medular en anemia grave; calcula el índice de producción reticulocitaria (IPR) o conteo absoluto (>100,000/uL): un IPR >=2 % señala médula regenerativa (hemorragia aguda o hemólisis), mientras IPR <2 % indica hipoproliferación (carencia nutricional, ERC, inflamación o falla medular).",
                            "En anemia microcítica (<80 fL), la ferropenia es la causa principal y se confirma con ferritina <30 ng/mL (especificidad ~98 %), hierro sérico bajo, CTFH elevada, TSAT <15–20 % y RDW elevado por anisocitosis.",
                            "Para distinguirla de anemia de enfermedad crónica y talasemia compara hierro e índices: en enfermedad crónica (hepcidina alta) la CTFH es baja/normal y la ferritina suele superar 100 ng/mL; en rasgo talasémico los eritrocitos son altos con RDW normal e índice de Mentzer (VCM / eritrocitos en millones) <13 (vs >13 en ferropenia).",
                            "La ferropenia NO es un diagnóstico final sino un síntoma: en todo varón adulto y mujer posmenopáusica descarta pérdidas ocultas gastrointestinales con endoscopia alta y colonoscopia (además de celiaquía o H. pylori), y repone hierro oral preferentemente en días alternos o hierro IV si hay intolerancia o malabsorción.",
                        ],
                    },
                    {
                        "titulo": "Anemias normocíticas (hemólisis vs hipoproliferativas) y macrocíticas (B12 vs folato)",
                        "rotulos": [
                            "Diferenciación de anemias normocíticas por reticulocitos",
                            "Perfil bioquímico de hemólisis y prueba de Coombs",
                            "Hemólisis autoinmune vs microangiopatía trombótica",
                            "Anemia macrocítica megaloblástica: B12 vs ácido fólico",
                            "Regla crítica de seguridad: nunca dar solo ácido fólico",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Maduración hematopoyética medular, morfología eritrocitaria por VCM y vías de destrucción hemolítica y hemostasia.",
                        ),
                        "puntos": [
                            "En anemias normocíticas (80–100 fL) con IPR <2 % (hipoproliferativas) investiga enfermedad crónica temprana, ERC, hipotiroidismo, carencia mixta hierro + B12/folato (RDW alto) o patología primaria de médula ósea (mieloma, mielodisplasia o infiltración, especialmente con bicitopenia/pancitopenia).",
                            "Si la anemia normocítica tiene IPR >=2 % sin hemorragia aguda evidente, solicita el perfil de hemólisis: deshidrogenasa láctica (DHL) alta, bilirrubina indirecta elevada, haptoglobina sérica baja o indetectable (gran especificidad diagnóstica) y frotis de sangre periférica.",
                            "Confirmada la hemólisis, la prueba de Coombs directa separa hemólisis inmune (positiva: anticuerpos calientes IgG con esferocitos o crioaglutininas IgM) de no inmune (negativa), donde esquistocitos (>1 %) + trombocitopenia delatan microangiopatía trombótica (PTT, SHU o CID) y células mordidas sugieren déficit de G6PD.",
                            "En anemias macrocíticas (>100 fL), distingue causas no megaloblásticas (alcohol, hepatopatía, hipotiroidismo, reticulocitosis, fármacos, mielodisplasia) de megaloblásticas (VCM frecuentemente >110 fL con neutrófilos hipersegmentados) por déficit de vitamina B12 (anemia perniciosa, metformina, gastrectomía, dieta vegana) o de ácido fólico.",
                            "Solo el déficit de vitamina B12 produce degeneración combinada subaguda medular (parestesias, pérdida vibratoria/propioceptiva, ataxia) y eleva el ácido metilmalónico además de la homocisteína; por eso NUNCA administres solo ácido fólico sin descartar déficit de B12, pues enmascara la anemia mientras agrava irreversiblemente el daño neurológico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 66 años diabética que toma metformina desde hace 12 años acude por fatiga y parestesias en ambos pies con pérdida de la sensibilidad vibratoria; presenta Hb 8.4 g/dL, VCM 114 fL, neutrófilos hipersegmentados y vitamina B12 sérica en zona limítrofe (220 pg/mL). ¿Qué prueba bioquímica aclara el déficit tisular de B12 y qué error terapéutico debes evitar?",
                            "respuesta": "Solicitar ácido metilmalónico (AMM) y homocisteína séricos (el AMM elevado confirma específicamente deficiencia funcional de vitamina B12) e iniciar reposición de vitamina B12 parenteral u oral a dosis altas; NUNCA administrar ácido fólico solo sin corregir antes la vitamina B12 por riesgo de precipitar o agravar lesión neurológica irreversible.",
                        },
                    },
                    {
                        "titulo": "Abordaje diagnóstico ordenado de la trombocitopenia en hospitalización",
                        "rotulos": [
                            "Paso 1 obligatorio: descartar pseudotrombocitopenia por EDTA",
                            "Clasificación por mecanismo: producción, secuestro y destrucción",
                            "Trombocitopenia inmune primaria (PTI) y secundaria",
                            "Emergencias por consumo: CID y púrpura trombocitopénica trombótica (PTT)",
                            "Trombocitopenia inducida por heparina (HIT) y puntaje 4Ts",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-anemias-hemostasia",
                            "Ruta de decisiones frente a trombocitopenia en piso: frotis periférico (EDTA y esquistocitos), PTI, CID, PTT y regla 4Ts de HIT.",
                        ),
                        "puntos": [
                            "El primer paso innegociable ante cualquier trombocitopenia inesperada (<150,000/uL) en un paciente sin sangrado es revisar el frotis de sangre periférica para descartar pseudotrombocitopenia dependiente de EDTA (aglutinación in vitro en cúmulos plaquetarios); si se observan cúmulos, repite la biometría en tubo con citrato de sodio (tubo azul) evitando estudios invasivos y suspensiones injustificadas de anticoagulantes.",
                            "Confirmada una trombocitopenia verdadera, clasifica su mecanismo revisando medicamentos, esplenomegalia, función hepática y frotis: menor producción medular (alcohol, déficit de B12/folato, sepsis, fármacos mielosupresores, leucemias o síndromes mielodisplásicos), secuestro esplénico por cirrosis e hipertensión portal (plaquetas habitualmente estables entre 50,000 y 100,000/uL) y destrucción periférica inmune o por consumo.",
                            "La trombocitopenia inmune (PTI) es un diagnóstico de exclusión (trombocitopenia aislada con resto de líneas normales y sin esplenomegalia tras descartar VIH, VHC, H. pylori, fármacos y lupus): en adultos asintomáticos sin sangrado con plaquetas >=30,000/uL suele bastar observación, mientras con <20,000–30,000/uL o sangrado mucocutáneo se inicia corticosteroide (dexametasona 40 mg/d x 4 d o prednisona), reservando inmunoglobulina IV para hemorragia mayor.",
                            "Distingue en minutos las dos grandes emergencias por consumo mediante frotis y coagulación: la CID (secundaria a sepsis, cáncer, trauma u obstetricia) prolonga TP y TTPa, consume fibrinógeno y eleva dímero D con esquistocitos; en cambio, la PTT (por déficit grave de ADAMTS13) combina anemia hemolítica microangiopática con esquistocitos y trombocitopenia profunda con TP/TTPa NORMALES, exigiendo recambio plasmático urgente sin transfundir plaquetas profilácticas.",
                            "Sospecha trombocitopenia inducida por heparina (HIT) ante caída plaquetaria >50 % típicamente entre los días 5 y 10 de exposición a heparina (o en <24 h si hubo exposición previa en los últimos 30–100 días) con o sin trombosis nueva; calcula de inmediato el puntaje 4Ts (Trombocitopenia, Tiempo, Trombosis y oTras causas): con puntaje >=4 SUSPENDE toda heparina (incluidas HBPM y lavados de catéter), NO transfundas plaquetas, solicita anticuerpos anti-FP4 e inicia de inmediato un anticoagulante alternativo no heparínico (fondaparinux, argatrobán o ACOD según estabilidad).",
                        ],
                    },
                    {
                        "titulo": "Interpretación práctica de TP/INR, TTPa, fibrinógeno y prueba de mezclas 1:1",
                        "rotulos": [
                            "Hemostasia primaria vs secundaria en la clínica",
                            "Qué evalúan el TP/INR y el TTPa",
                            "Interpretación de TP aislado, TTPa aislado o ambos prolongados",
                            "Fundamento y lectura de la prueba de mezclas 1:1",
                            "Fibrinógeno, dímero D y efecto de anticoagulantes modernos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Cascada operativa de la coagulación: vía extrínseca (TP/factor VII), vía intrínseca (TTPa/VIII-IX-XI-XII), vía común y lectura de mezclas 1:1.",
                        ),
                        "puntos": [
                            "El patrón clínico de sangrado orienta desde la historia clínica qué brazo de la hemostasia falla: los defectos de la hemostasia primaria (plaquetas y enfermedad de von Willebrand) producen sangrado inmediato mucocutáneo con petequias, equimosis superficiales, epistaxis y gingivorragia, mientras que los defectos de la hemostasia secundaria (factores de coagulación) producen sangrado tardío profundo con hemartrosis y hematomas musculares extensos.",
                            "El tiempo de protrombina (TP/INR) explora la vía extrínseca (factor VII, de vida media más corta y primero en descender en warfarina, déficit de vitamina K o hepatopatía) y la vía común (factores X, V, II y fibrinógeno); el TTPa explora la vía intrínseca (factores XII, XI, IX y VIII) y la vía común, siendo muy sensible a la heparina no fraccionada.",
                            "Un TP aislado prolongado sugiere warfarina, déficit temprano de vitamina K o hepatopatía inicial; un TTPa aislado sugiere efecto de heparina, hemofilia A (FVIII) o B (FIX), enfermedad de von Willebrand severa, déficit de factor XI o XII (el déficit de XII prolonga mucho el TTPa pero NO sangra) o inhibidores; si AMBOS se prolongan sospecha hepatopatía avanzada, déficit grave de vitamina K, CID o sobredosis anticoagulante.",
                            "Ante un TTPa (o TP) prolongado inexplicado sin exposición a heparina, la prueba de mezclas 1:1 con plasma normal agrupado distingue la etiología: si CORRIGE al rango normal demuestra deficiencia de factor (como hemofilia o falta de vitamina K); si NO CORRIGE (de inmediato o tras incubación de 1–2 horas a 37 °C) demuestra un inhibidor (anticoagulante lúpico, paradójicamente protrombótico sin sangrado, o un inhibidor adquirido anti-FVIII con hemorragias graves).",
                            "Recuerda que el INR fue diseñado únicamente para monitorear antagonistas de vitamina K y NO predice con fiabilidad el sangrado en pacientes con cirrosis hepática (donde existe hemostasia rebalanceada por descenso simultáneo de factores procoagulantes y anticoagulantes naturales); además, los anticoagulantes orales directos (apixabán, rivaroxabán, dabigatrán) alteran TP y TTPa de manera variable, sin que tiempos normales descarten su efecto clínico.",
                        ],
                    },
                    {
                        "titulo": "Umbrales transfusionales seguros y medicina basada en evidencia (PBM)",
                        "rotulos": [
                            "Estrategia restrictiva en concentrados eritrocitarios (AABB 2023)",
                            "Excepciones clínicas donde se eleva el umbral de Hb",
                            "Umbrales seguros para transfusión de plaquetas",
                            "Uso racional del plasma fresco congelado y crioprecipitado",
                            "Principio de una unidad a la vez y manejo de sangre del paciente",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b6-svg-anemias-hemostasia",
                            "Guía rápida de umbrales transfusionales restrictivos (AABB) para eritrocitos, plaquetas, plasma fresco congelado y crioprecipitado.",
                        ),
                        "puntos": [
                            "La guía AABB 2023 respalda una estrategia restrictiva para concentrados eritrocitarios en adultos hospitalizados estables: transfundir cuando la hemoglobina es <7.0 g/dL (probado en sepsis, hemorragia digestiva controlada y UCI con menos complicaciones que umbrales de 9–10 g/dL).",
                            "Se acepta un umbral mayor de 7.5–8.0 g/dL en cirugía cardiaca u ortopédica mayor y enfermedad cardiovascular preexistente; en síndrome coronario agudo activo (ensayo MINT) o hemorragia aguda masiva, guía la transfusión por clínica y estabilidad hemodinámica.",
                            "Los umbrales plaquetarios en adultos son: <10,000/uL profilaxis hipoproliferativa estable; <20,000/uL antes de catéter venoso central o fiebre/sepsis de alto riesgo; <50,000/uL en sangrado activo, cirugía mayor o punción lumbar (<100,000/uL en neurocirugía/SNC); evita plaquetas profilácticas en PTT y HIT.",
                            "NO uses plasma fresco congelado para corregir un INR <=1.5–1.8 sin sangrado ni en cirrosis estable; resérvalo para sangrado grave con TP/TTPa >1.5x control, transfusión masiva o recambio en PTT, y utiliza crioprecipitado (o fibrinógeno) ante fibrinógeno <100–150 mg/dL con sangrado activo.",
                            "Aplica siempre el principio 'UNA unidad a la vez y reevalúa' (cada concentrado eritrocitario eleva Hb ~1 g/dL), corrige carencias específicas con hierro o vitamina B12 y reduce flebotomías innecesarias como pilares de Patient Blood Management.",
                        ],
                    },
                    {
                        "titulo": "Reconocimiento y manejo inmediato de reacciones transfusionales agudas",
                        "rotulos": [
                            "Protocolo inmediato universal ante cualquier reacción transfusional",
                            "TACO vs TRALI: diferenciación clínica crítica",
                            "Reacción hemolítica aguda por incompatibilidad ABO",
                            "Reacciones febriles no hemolíticas y alérgicas/anafilácticas",
                            "Prevención y verificación doble a la cabecera del paciente",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Reconocimiento diferencial y conducta inmediata ante reacciones transfusionales agudas (TACO, TRALI, hemólisis ABO y anafilaxia).",
                        ),
                        "puntos": [
                            "Ante cualquier síntoma nuevo durante una transfusión (fiebre, escalofríos, disnea, hipotensión, dolor lumbar, urticaria extensa o hemoglobinuria), la acción inicial obligatoria es DETENER de inmediato la transfusión, mantener vía permeable con solución salina al 0.9 %, verificar identidad/etiquetas, estabilizar y avisar al banco de sangre.",
                            "Diferencia las dos grandes causas de hipoxemia aguda (<6 h): TACO (sobrecarga circulatoria) cursa con hipertensión, ingurgitación yugular, BNP alto y rápida respuesta a furosemida IV; TRALI (lesión pulmonar aguda) causa edema pulmonar no cardiogénico con hipotensión/normotensión, BNP bajo/normal y nula respuesta a diuréticos.",
                            "La reacción hemolítica aguda (casi siempre por error de identificación ABO) inicia en minutos con fiebre, dolor lumbar, hipotensión, hemoglobinuria, CID y LRA: requiere suspensión inmediata, hidratación intensa para diuresis >100 mL/h, soporte hemodinámico y pruebas de hemólisis con Coombs directo.",
                            "La reacción febril no hemolítica (alza >=1 °C por citocinas) obliga primero a descartar hemólisis y contaminación bacteriana (sobre todo en plaquetas) y se reduce con leucorreducción; la urticaria leve responde a antihistamínicos, mientras la anafilaxia (clásica en déficit de IgA) exige epinefrina intramuscular inmediata.",
                            "La doble verificación de identidad al pie de la cama y la infusión lenta (3–4 horas) de una sola unidad a la vez en adultos mayores, cardiópatas o nefrópatas previenen casi por completo las reacciones hemolíticas fatales y el TACO.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 76 años con insuficiencia cardiaca diastólica recibe dos concentrados eritrocitarios rápidos en 2 horas por Hb de 6.8 g/dL; al terminar la segunda bolsa desarrolla disnea súbita, SpO2 84 %, TA 168/94 mmHg, ingurgitación yugular y estertores crepitantes bilaterales. ¿Cuál es el diagnóstico y manejo inmediato?",
                            "respuesta": "Sobrecarga circulatoria asociada a transfusión (TACO): suspender/no pasar más hemocomponentes, sentar a la paciente, administrar oxígeno suplementario y furosemida IV (más nitroglicerina si persiste hipertensión y edema pulmonar), previniendo recurrencias futuras transfundiendo una sola unidad lenta en 3–4 horas.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía operativa de anemias, trombocitopenia, coagulación y umbrales transfusionales",
                    "columnas": ["Escenario clínico", "Hallazgo laboratorio clave", "Conducta inmediata de Medicina Interna"],
                    "filas": [
                        ["Anemia microcítica (<80 fL)", "Ferritina <30 ng/mL, CTFH alta, RDW alto", "Confirmar ferropenia, investigar sangrado GI en adultos/posmenopáusicas y reponer hierro"],
                        ["Anemia macrocítica (>100 fL)", "VCM >110, neutrófilos hipersegmentados, AMM alto", "Medir B12 antes de dar folato; reponer B12 (evita daño neurológico irreversible)"],
                        ["Trombocitopenia nueva", "Frotis con cúmulos (EDTA) vs esquistocitos (PTT/CID)", "Repetir en tubo azul si cúmulos; si HIT (4Ts >=4) suspender toda heparina y cambiar anticoagulante"],
                        ["TTPa prolongado aislado", "Mezcla 1:1 corrige vs no corrige", "Corrige = déficit factor (VIII/IX/XI); no corrige = inhibidor (lúpico o anti-FVIII)"],
                        ["Transfusión segura (AABB)", "CE <7 g/dL (<8 SCA/cardio-orto); Plaq <10k/<50k", "Transfundir 1 unidad a la vez y reevaluar; NO usar PFC para INR <=1.8 sin sangrado"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir ácido fólico aislado a un paciente con anemia macrocítica sin descartar deficiencia de vitamina B12, enmascarando la anemia mientras progresa el daño medular irreversible.",
                    "Iniciar tratamiento o transfundir plaquetas por una trombocitopenia asintomática sin haber revisado antes un frotis de sangre periférica para descartar pseudotrombocitopenia por EDTA.",
                    "Mantener lavados de heparina o cambiar heparina no fraccionada por enoxaparina ante sospecha de HIT (puntaje 4Ts >=4), precipitando trombosis catastróficas.",
                    "Transfundir plasma fresco congelado profiláctico a un paciente con cirrosis estable e INR de 1.7 antes de una paracentesis, o indicar dos concentrados eritrocitarios rápidos en un anciano cardiópata.",
                ],
                "perlas": [
                    "Ante trombocitopenia inesperada sin sangrado, mira SIEMPRE el frotis antes de actuar: los cúmulos plaquetarios revelan pseudotrombocitopenia por EDTA y los esquistocitos delatan PTT o CID.",
                    "El ácido metilmalónico solo se eleva en déficit de vitamina B12 (mientras la homocisteína sube tanto en déficit de B12 como de folato).",
                    "Un TTPa prolongado que CORRIGE en la prueba de mezclas 1:1 indica deficiencia de factor; si NO CORRIGE indica un inhibidor (anticoagulante lúpico o inhibidor adquirido de factor).",
                    "TACO = hipertensión + ingurgitación yugular + BNP alto + responde a furosemida; TRALI = hipotensión/normotensión + BNP normal + edema pulmonar no cardiogénico que no responde a diuréticos.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 6 de Medicina Interna R1 con anemias y trastornos básicos de la hemostasia. Veremos cómo descifrar cualquier biometría hemática sin pedir estudios a ciegas, cómo reconocer las urgencias de la trombocitopenia y de los tiempos de coagulación, y cómo transfundir con precisión y seguridad siguiendo la evidencia actual.",
                "puentes": [
                    "Comencemos por el algoritmo diagnóstico de la anemia combinando VCM e índice de reticulocitos, con énfasis en ferropenia, enfermedad crónica y talasemia.",
                    "Pasemos ahora a las anemias normocíticas —donde la clave es el perfil de hemólisis y la prueba de Coombs— y a las macrocíticas, recordando la regla sagrada de la vitamina B12 frente al ácido fólico.",
                    "A continuación estructuraremos el abordaje de la trombocitopenia en piso: desde descartar pseudotrombocitopenia por EDTA hasta identificar PTI, CID, PTT y HIT con la escala 4Ts.",
                    "Enseguida revisaremos la interpretación práctica de TP, TTPa y la prueba de mezclas uno a uno para distinguir deficiencia de factores frente a inhibidores.",
                    "Después repasaremos los umbrales transfusionales restrictivos vigentes para eritrocitos, plaquetas, plasma fresco congelado y crioprecipitado.",
                    "Y cerraremos con el manejo inmediato de las reacciones transfusionales agudas, en especial la diferenciación vital entre TACO, TRALI y reacción hemolítica aguda.",
                ],
                "cierre": "Un buen internista lee la biometría con fisiología, mira siempre el frotis de sangre periférica antes de alarmarse o transfundir, aplica umbrales restrictivos de una unidad a la vez y respeta la hemostasia como un equilibrio delicado.",
            },
            "tarjetas": [
                card("¿Qué diferencia un índice de producción reticulocitaria (IPR) >=2 % de un IPR <2 %?", "IPR >=2 % indica médula regenerativa respondiendo a hemorragia aguda o hemólisis; IPR <2 % indica anemia hipoproliferativa (carencial, ERC, inflamación o falla medular)."),
                card("¿Qué valor de ferritina sérica confirma con mayor especificidad anemia ferropénica en ausencia de inflamación grave?", "Ferritina sérica <30 ng/mL (acompañada de hierro bajo, CTFH alta, TSAT <15–20 % y RDW elevado)."),
                card("¿Cómo orienta el índice de Mentzer (VCM / eritrocitos en millones) en anemia microcítica?", "Índice de Mentzer <13 orienta a rasgo talasémico (eritrocitos altos con microcitosis marcada y RDW normal); >13 orienta a anemia ferropénica."),
                card("¿Qué cuatro datos conforman el perfil bioquímico clásico de hemólisis?", "Reticulocitos elevados (IPR >=2 %), DHL elevada, bilirrubina indirecta elevada y haptoglobina baja o indetectable."),
                card("¿Por qué está prohibido tratar una anemia macrocítica únicamente con ácido fólico sin descartar déficit de vitamina B12?", "Porque el ácido fólico puede corregir parcialmente la anemia megaloblástica mientras enmascara y permite que progrese de forma irreversible el daño neurológico de cordones posteriores por déficit de B12."),
                card("¿Qué prueba bioquímica diferencia funcionalmente deficiencia de vitamina B12 frente a deficiencia de ácido fólico?", "El ácido metilmalónico (AMM) se eleva SOLO en deficiencia de vitamina B12, mientras que la homocisteína se eleva en ambas deficiencias."),
                card("¿Cuál es el primer paso obligatorio ante un reporte inesperado de trombocitopenia en un paciente sin sangrado?", "Revisar el frotis de sangre periférica para descartar pseudotrombocitopenia por aglutinación en EDTA (y repetir en tubo con citrato azul si hay cúmulos)."),
                card("¿Qué distingue en el laboratorio básico a la PTT frente a la CID?", "Ambas presentan trombocitopenia y esquistocitos, pero la PTT cursa con tiempos de coagulación (TP/TTPa) y fibrinógeno NORMALES, mientras la CID prolonga TP/TTPa y consume fibrinógeno."),
                card("¿Qué conducta es obligatoria ante sospecha de trombocitopenia inducida por heparina (HIT) con puntaje 4Ts >=4?", "Suspender de inmediato TODA forma de heparina (incluida HBPM y lavados), no transfundir plaquetas, solicitar anti-FP4 e iniciar un anticoagulante no heparínico."),
                card("¿Cómo se interpreta una prueba de mezclas 1:1 ante un TTPa prolongado aislado?", "Si el TTPa corrige al rango normal indica deficiencia de un factor de coagulación; si NO corrige demuestra presencia de un inhibidor (anticoagulante lúpico o inhibidor adquirido de factor)."),
                card("¿Cuál es el umbral general restrictivo de hemoglobina para transfundir concentrado eritrocitario en adultos hospitalizados estables (AABB 2023)?", "Hb <7.0 g/dL (7.5–8.0 g/dL en cirugía cardiaca/ortopédica o enfermedad cardiovascular preexistente), transfundiendo una unidad a la vez."),
                card("¿Cómo diferencias rápidamente TACO de TRALI tras una transfusión con disnea aguda?", "TACO cursa con sobrecarga hídrica, hipertensión, ingurgitación yugular, BNP alto y mejora con furosemida; TRALI cursa con edema pulmonar no cardiogénico, hipotensión/normotensión, BNP bajo/normal y no responde a diuréticos."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 64 años consulta por fatiga progresiva; su BH muestra Hb 9.1 g/dL, VCM 71 fL, RDW 19 %, ferritina 14 ng/mL, hierro sérico bajo y CTFH elevada. No refiere sangrado visible. ¿Cuál es la conducta clínica completa más adecuada?",
                    [
                        "Confirmar anemia ferropénica, solicitar estudios endoscópicos digestivos (endoscopia alta y colonoscopia) para descartar neoplasia o sangrado oculto e iniciar reposición de hierro",
                        "Iniciar hierro oral y dar de alta sin más estudios porque es muy común a su edad",
                        "Solicitar electroforesis de hemoglobina como único estudio porque sospechas talasemia",
                        "Transfundir de inmediato dos concentrados eritrocitarios por tener Hb <10 g/dL",
                    ],
                    0,
                    "En todo varón adulto o mujer posmenopáusica con anemia ferropénica es mandatorio investigar sangrado digestivo oculto y neoplasia gastrointestinal además de reponer hierro; Hb 9.1 estable no requiere transfusión.",
                ),
                preg(
                    "Una paciente de 34 años ingresa por ictericia y fatiga con Hb 7.9 g/dL, VCM 94 fL, IPR 4.2 %, DHL 920 U/L, bilirrubina indirecta 3.8 mg/dL, haptoglobina indetectable y prueba de Coombs directa intensamente positiva para IgG. ¿Qué diagnóstico confirmas?",
                    [
                        "Anemia de enfermedad crónica por inflamación",
                        "Anemia hemolítica autoinmune por anticuerpos calientes",
                        "Púrpura trombocitopénica trombótica (PTT)",
                        "Anemia ferropénica grave",
                    ],
                    1,
                    "Reticulocitosis, DHL alta, bilirrubina indirecta alta y haptoglobina indetectable confirman hemólisis, y el Coombs directo positivo para IgG define anemia hemolítica autoinmune por anticuerpos calientes.",
                ),
                preg(
                    "Un varón de 70 años con resección ileal previa presenta parestesias en guante y calcetín, ataxia de la marcha, Hb 8.2 g/dL, VCM 116 fL y neutrófilos hipersegmentados. ¿Cuál es el error terapéutico más peligroso en este paciente?",
                    [
                        "Administrar vitamina B12 intramuscular de inmediato",
                        "Solicitar ácido metilmalónico y niveles de vitamina B12",
                        "Evitar transfusión si está hemodinámicamente estable",
                        "Administrar únicamente ácido fólico oral sin reponer vitamina B12",
                    ],
                    3,
                    "Administrar solo ácido fólico puede corregir la anemia megaloblástica pero enmascara y empeora la degeneración combinada subaguda de la médula espinal por déficit de vitamina B12.",
                ),
                preg(
                    "En un paciente hospitalizado asintomático sin petequias ni sangrado, la biometría de control reporta plaquetas de 28,000/uL (ayer tenía 240,000/uL). ¿Cuál es el primer paso diagnóstico inmediato?",
                    [
                        "Transfundir una aféresis plaquetaria de urgencia",
                        "Iniciar dexametasona 40 mg IV por sospecha de PTI",
                        "Revisar el frotis de sangre periférica para descartar pseudotrombocitopenia por cúmulos en EDTA y repetir la muestra en tubo con citrato azul",
                        "Realizar aspirado de médula ósea hoy mismo",
                    ],
                    2,
                    "Una caída abrupta en un paciente asintomático sin clínica hemorrágica exige siempre descartar primero pseudotrombocitopenia dependiente de EDTA en el frotis.",
                ),
                preg(
                    "Un paciente de 62 años hospitalizado por reemplazo de cadera recibe heparina no fraccionada desde hace 7 días; hoy sus plaquetas caen de 280,000 a 95,000/uL (>50 % de descenso) y desarrolla edema doloroso con TVP proximal nueva en la pierna izquierda (puntaje 4Ts = 7 puntos). ¿Cuál es la conducta inmediata correcta?",
                    [
                        "Suspender toda forma de heparina (incluida HBPM y lavados), evitar transfusión plaquetaria, solicitar anticuerpos anti-FP4 e iniciar de inmediato un anticoagulante alternativo no heparínico",
                        "Cambiar heparina no fraccionada por enoxaparina a dosis terapéutica y transfundir plaquetas",
                        "Suspender toda anticoagulación y dejar al paciente sin tratamiento hasta recibir el resultado de anti-FP4 en 5 días",
                        "Mantener la heparina no fraccionada porque ya hizo trombosis",
                    ],
                    0,
                    "Con 4Ts de alto riesgo (>=6), la HIT es altamente protrombótica: se suspende toda heparina (la HBPM reacciona en forma cruzada) y se inicia de inmediato anticoagulación alternativa sin esperar serología.",
                ),
                preg(
                    "Una mujer de 42 años ingresa con fiebre, confusión, petequias, Hb 7.6 g/dL, plaquetas 14,000/uL, creatinina 1.8 mg/dL, DHL 1,600 U/L, numerosos esquistocitos en el frotis y TP, TTPa y fibrinógeno completamente NORMALES. ¿Cuál es el diagnóstico prioritario y la medida que salva su vida?",
                    [
                        "Coagulación intravascular diseminada; transfundir plaquetas y plasma fresco",
                        "Trombocitopenia inmune primaria; solo observación",
                        "Hemofilia adquirida; administrar factor VIII",
                        "Púrpura trombocitopénica trombótica (PTT); iniciar recambio plasmático urgente (y esteroides) evitando transfusión profiláctica de plaquetas",
                    ],
                    3,
                    "Anemia hemolítica microangiopática con esquistocitos, trombocitopenia profunda y tiempos de coagulación normales definen PTT hasta demostrar lo contrario; exige plasmaféresis urgente.",
                ),
                preg(
                    "Un paciente de 55 años presenta equimosis extensas espontáneas en muslos y hematuria con TP normal (11.5 s) y TTPa prolongado (74 s) sin recibir heparina. Se realiza prueba de mezclas 1:1 con plasma normal y tras incubación el TTPa persiste prolongado en 68 segundos (NO corrige). ¿Qué indica este resultado?",
                    [
                        "Deficiencia congénita simple de factor VIII (hemofilia A leve)",
                        "Presencia de un inhibidor de la coagulación (en un paciente con sangrado activo, altamente sugestivo de inhibidor adquirido del factor VIII)",
                        "Deficiencia nutricional de vitamina K",
                        "Contaminación del tubo con citrato únicamente",
                    ],
                    1,
                    "Cuando una prueba de mezclas 1:1 NO corrige (y más aún tras incubación), confirma un inhibidor; si además existe sangrado clínico, obliga a descartar hemofilia A adquirida (inhibidor anti-FVIII) frente a anticoagulante lúpico.",
                ),
                preg(
                    "Un paciente de 59 años con cirrosis compensada Child B estable sin sangrado activo requiere una paracentesis diagnóstica; su Hb es 8.1 g/dL, sus plaquetas son 62,000/uL y su INR es 1.8. ¿Qué hemocomponentes debes transfundir antes del procedimiento?",
                    [
                        "Dos unidades de plasma fresco congelado para bajar el INR a <1.4",
                        "Un concentrado eritrocitario y una aféresis plaquetaria",
                        "Ningún hemocomponente: la paracentesis es un procedimiento de bajo riesgo y el INR elevado en cirrosis no predice sangrado ni justifica PFC profiláctico",
                        "Crioprecipitado y vitamina K intravenosa a dosis máxima",
                    ],
                    2,
                    "En cirrosis existe hemostasia rebalanceada; transfundir PFC para un INR de 1.8 antes de paracentesis no reduce sangrado, no corrige la hemostasia y aumenta riesgo de sobrecarga y sangrado variceal.",
                ),
            ],
            "caso": {
                "titulo": "Pase de visita en Medicina Interna: citopenias, coagulación y transfusión segura",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 67 años hospitalizado hace 8 días por insuficiencia cardiaca descompensada (FEVI 35 %), recibiendo tromboprofilaxis con heparina no fraccionada subcutánea. Esta mañana sus laboratorios reportan: Hb 6.8 g/dL (VCM 73 fL, ferritina 18 ng/mL, sangre oculta en heces positiva), plaquetas que descendieron de 250,000/uL al ingreso a 78,000/uL (caída del 69 %) y dolor nuevo con edema asimétrico en la pantorrilla derecha. ¿Cuál es tu prioridad diagnóstica y terapéutica inmediata respecto a la trombocitopenia y la heparina?",
                        "opciones": [
                            {
                                "t": "Revisar frotis para descartar pseudotrombocitopenia y esquistocitos, confirmar alta sospecha de HIT (puntaje 4Ts >=6 por caída >50 %, día 8 y probable trombosis nueva), suspender de inmediato TODA heparina (incluidos lavados), solicitar ultrasonido Doppler venoso y anticuerpos anti-FP4 e iniciar anticoagulación alternativa no heparínica valorando el balance con su anemia",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Razonamiento hematológico brillante: identificaste una HIT clásica de alto riesgo (4Ts >=6), descartaste errores de tubo con el frotis y suspendiste toda exposición a heparina.",
                            },
                            {
                                "t": "Cambiar heparina no fraccionada por enoxaparina terapéutica para tratar la sospecha de TVP y transfundir plaquetas profilácticas",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error peligroso: la enoxaparina presenta altísima reactividad cruzada con los anticuerpos de HIT y las transfusiones de plaquetas en HIT pueden detonar trombosis arteriales catastróficas.",
                            },
                            {
                                "t": "Ignorar el descenso plaquetario porque 78,000/uL aún no produce sangrado espontáneo y continuar con heparina no fraccionada",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Peligroso: en la HIT el recuento plaquetario rara vez cae por debajo de 20,000/uL y el peligro principal es la trombosis venosa o arterial mortal, no el sangrado.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El frotis descarta cúmulos plaquetarios y esquistocitos, el Doppler confirma TVP poplítea y ya suspendiste toda heparina iniciando anticoagulación no heparínica bajo vigilancia estrecha. Ahora decides manejar su anemia ferropénica con Hb de 6.8 g/dL (paciente estable sin hemorragia masiva, con antecedente de insuficiencia cardiaca FEVI 35 %). ¿Cómo indicas la transfusión y el estudio etiológico?",
                        "opciones": [
                            {
                                "t": "Indicar UNA sola unidad de concentrado eritrocitario (umbral <7.0 g/dL) infundida lentamente en 3–4 horas con vigilancia estrecha de sobrecarga hídrica (riesgo de TACO por FEVI 35 %), reevaluar hemoglobina y síntomas tras la unidad, planear reposición de hierro y programar estudio endoscópico digestivo al estabilizarlo",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Aplicación impecable de Patient Blood Management: respetaste el umbral restrictivo, la regla de una unidad lenta para evitar TACO y el estudio obligado de la ferropenia en un varón de 67 años.",
                            },
                            {
                                "t": "Transfundir tres concentrados eritrocitarios seguidos en 3 horas para llevar su hemoglobina rápidamente por encima de 10 g/dL",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Alto riesgo de TACO fatal: transfundir múltiples unidades rápidas a un paciente con FEVI de 35 % precipita edema agudo pulmonar cardiogénico.",
                            },
                            {
                                "t": "Prescribir únicamente ácido fólico oral sin estudiar la causa de su anemia microcítica ni tratar la ferropenia",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: tiene anemia microcítica ferropénica confirmada (VCM 73, ferritina 18) con sangre oculta positiva, lo que exige reponer hierro e investigar sangrado digestivo.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente, en la cama vecina, otro paciente de 58 años ingresado por hematuria y equimosis espontáneas sin recibir anticoagulantes presenta TP normal (12 s) y TTPa prolongado en 78 segundos. El laboratorio reporta una prueba de mezclas 1:1 que, tras incubación, sigue prolongada en 71 segundos (NO corrige). ¿Cómo interpretas este resultado y qué paso sigue?",
                        "opciones": [
                            {
                                "t": "Interpretar que la falta de corrección en la mezcla 1:1 demuestra un INHIBIDOR de la coagulación y, dado que presenta sangrado clínico activo (equimosis y hematuria), sospechar hemofilia adquirida (inhibidor anti-factor VIII), solicitar medición de factor VIII y título de inhibidor (Bethesda) e interconsultar urgentemente a Hematología",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente interpretación hemostática: diferenciaste inhibidor frente a deficiencia con la prueba de mezclas y correlacionaste el sangrado clínico con hemofilia adquirida (y no con anticoagulante lúpico asintomático).",
                            },
                            {
                                "t": "Concluir que es una deficiencia simple de vitamina K e indicar fitomenadiona oral y alta a domicilio",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: la deficiencia de vitamina K prolonga primero el TP y SÍ corrige en una prueba de mezclas 1:1.",
                            },
                            {
                                "t": "Diagnosticar síndrome antifosfolípido e iniciar anticoagulación plena de inmediato pese a la hematuria y equimosis activas",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Peligrosísimo: aunque el anticoagulante lúpico tampoco corrige en mezclas, es protrombótico y NO causa sangrado espontáneo; anticoagular a un paciente con inhibidor anti-factor VIII sería catastrófico.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Desempeño sobresaliente en hematología hospitalaria. Manejaste con precisión una HIT de alto riesgo, aplicaste medicina transfusional restrictiva sin precipitar TACO e interpretaste correctamente una prueba de mezclas 1:1 ante un inhibidor adquirido.",
                    },
                },
            },
            "guias": [
                {"nombre": "AABB — Red Blood Cell Transfusion: 2023 AABB International Guidelines", "anio": 2023, "url": "https://jamanetwork.com/journals/jama/fullarticle/2810755"},
                {"nombre": "ASH — American Society of Hematology 2018 Guidelines for Management of Venous Thromboembolism: Heparin-Induced Thrombocytopenia", "anio": 2018, "url": "https://ashpublications.org/bloodadvances/article/2/22/3360/16083/American-Society-of-Hematology-2018-guidelines-for"},
                {"nombre": "ASH — American Society of Hematology 2019 Guidelines for Immune Thrombocytopenia", "anio": 2019, "url": "https://ashpublications.org/bloodadvances/article/3/23/3829/429213/American-Society-of-Hematology-2019-guidelines-for"},
                {"nombre": "AGA — Clinical Practice Guidelines on the Gastrointestinal Evaluation of Iron Deficiency Anemia", "anio": 2020, "url": "https://www.gastrojournal.org/article/S0016-5085(20)34847-2/fulltext"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(6, build_lessons(), anio="R1")
