"""Generador de Medicina Interna R2 Bloque 4: Nefrología Clínica Intermedia.
Produce apps/study/galeria/mi-r2-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r2-b4-svg-glomerulo-primarias",
        "Glomerulopatías primarias: nefrótico vs nefrítico y serología clave",
        "Síndrome nefrótico · Síndrome nefrítico · Complemento C3/C4 · Anti-PLA2R · Histología y manejo",
        [
            (
                "Síndrome Nefrótico",
                "Proteinuria >3.5 g/24 h (RAC >3.5 g/g) + hipoalbuminemia <3.0 g/dL + edema + dislipidemia",
                "Riesgo elevado de trombosis venosa (vena renal en membranosa) e infección por encapsulados; vigilar albúmina <2.5 g/dL.",
            ),
            (
                "Síndrome Nefrítico",
                "Hematuria dismórfica (acantocitos) y cilindros eritrocitarios + HTA + edema + caída de TFG",
                "Complemento bajo: GN postinfecciosa (C3 bajo transitorio, latencia 1–3 sem) vs normal: nefropatía por IgA (sinfaringítica 1–3 d).",
            ),
            (
                "ECM / GEFS / NM",
                "ECM: ME con fusión pedicelar, responde a esteroides (AINEs/Hodgkin) · GEFS: primaria vs secundaria (obesidad/VIH)",
                "Nefropatía membranosa: anti-PLA2R sérico positivo evita biopsia si TFG conservada; descartar tumor sólido y VHB.",
            ),
            (
                "IgA y Postinfecciosa",
                "IgA: depósito mesangial IgA; base IECA/ARA + iSGLT2, añadir budesonida dirigida o esteroides si alto riesgo",
                "GN postestreptocócica: 'jorobas' subepiteliales en ME, manejo de soporte (diuréticos/antihipertensivos); C3 normaliza en 8–12 sem.",
            ),
        ],
        nota="Antes de inmunosuprimir una glomerulopatía primaria, integra sedimento urinario, proteinuria de 24 h, complemento C3/C4, anti-PLA2R y serologías virales.",
    )
    write_clinical_svg(
        "mi-r2-b4-svg-glomerulo-secundarias",
        "Glomerulopatías secundarias: lupus, diabetes, ANCA, amiloidosis y crioglobulinas",
        "ISN/RPS I–VI · Banderas rojas en DM · Vasculitis pauciinmune · Rojo Congo · Crioglobulinemia VHC",
        [
            (
                "Nefritis Lúpica",
                "Biopsia obligatoria (ISN/RPS I–VI) · Clases III/IV: 'asas de alambre' y 'full-house' en IF",
                "Inducción III/IV: metilprednisolona + MMF o ciclofosfamida Euro-Lupus +/- belimumab/voclosporina; hidroxicloroquina en TODAS.",
            ),
            (
                "Nefropatía Diabética",
                "RAC >=30 mg/g, engrosamiento MBG y nódulos de Kimmelstiel-Wilson · Cuádruple protección renal",
                "IECA/ARA + iSGLT2 + finerenona + aGLP-1; biopsiar si falta retinopatía en DM1, cilindros hemáticos o caída abrupta de TFG.",
            ),
            (
                "Vasculitis ANCA",
                "GNRP con semilunas y patrón pauciinmune en IF · PR3/c-ANCA (GPA) vs MPO/p-ANCA (MPA)",
                "Inducción urgente: esteroides + rituximab o ciclofosfamida (+ avacopán para ahorrar esteroides); plasmaféresis si Cr alta o HAD.",
            ),
            (
                "Amiloidosis / Crio",
                "Amiloidosis: tinción rojo Congo con birrefringencia verde manzana (AL cadenas ligeras vs AA inflamatoria)",
                "Crioglobulinemia mixta: asociada a VHC, C4 marcadamente bajo, factor reumatoide positivo y patrón membranoproliferativo.",
            ),
        ],
        nota="Toda proteinuria o hematuria glomerular en enfermedad sistémica exige correlación serológica e histológica para distinguir actividad reversible de daño crónico.",
    )
    write_clinical_svg(
        "mi-r2-b4-svg-tubulo-litiasis",
        "Enfermedades tubulointersticiales, ATR, poliquistosis y nefrolitiasis",
        "Nefritis intersticial aguda · Acidosis tubulares 1, 2 y 4 · PQRAD (Pei-Ravine) · Prevención metabólica de litos",
        [
            (
                "NIA por Fármacos",
                "Betalactámicos, IBP, AINEs, rifampicina e ICI · Tríada fiebre/rash/eosinofilia solo en <15 %",
                "Piuria estéril y cilindros leucocitarios; suspender de inmediato el fármaco culpable y considerar esteroides si no mejora en 5–7 días.",
            ),
            (
                "ATR Tipos 1, 2 y 4",
                "Acidosis hiperclorémica con brecha aniónica sérica normal y brecha aniónica urinaria positiva",
                "Tipo 1 distal (pH U >5.5, hipoK+, nefrocalcinosis) · Tipo 2 proximal (Fanconi/mieloma) · Tipo 4 (DM/ERC con HIPERKALEMIA).",
            ),
            (
                "Poliquistosis (PQRAD)",
                "PKD1 (progresión rápida) y PKD2 · Criterios USG Pei-Ravine · Tamizar aneurismas si antecedente familiar",
                "Control estricto de TA (IECA/ARA), hidratación y tolvaptán en progresores rápidos (clases Mayo 1C–1E) vigilando hepatotoxicidad.",
            ),
            (
                "Litiasis Renal",
                "Oxalato de calcio (#1): tiazidas + baja sal SIN restringir calcio dietético · Hipocitraturia: citrato de potasio",
                "Ácido úrico (radiolúcidos): alcalinizar orina (pH 6.5–7.0) · Estruvita: erradicar Proteus/Ureaplasma productores de ureasa y retirar cálculo.",
            ),
        ],
        nota="El pH urinario, el potasio sérico y la brecha aniónica urinaria resuelven las ATR; en litiasis cálcica nunca restrinjas calcio dietético normal.",
    )
    write_clinical_svg(
        "mi-r2-b4-svg-trr-dialisis",
        "Principios de terapia de reemplazo renal: modalidades, accesos y peritonitis",
        "Hemodiálisis intermitente · Diálisis peritoneal · TRRC en UCI · Fístula primero · Protocolo ISPD de peritonitis",
        [
            (
                "Modalidades TRR",
                "HD intermitente: difusión + ultrafiltración · DP: membrana peritoneal + ósmosis (dextrosa/icodextrina)",
                "TRR continua (CVVH/CVVHDF) en paciente crítico inestable hemodinámicamente o con edema cerebral por menor recambio brusco.",
            ),
            (
                "Accesos Vasculares",
                "Jerarquía 'Fístula Primero': FAV nativa radio/braquiocefálica > injerto protésico > catéter tunelizado",
                "Proteger venas del brazo no dominante desde ERC G4–G5 (evitar punciones y catéteres PICC) por menor bacteriemia y mortalidad.",
            ),
            (
                "Complicaciones HD",
                "Hipotensión intradiálisis (UF excesiva) · Síndrome de desequilibrio dialítico en primeras sesiones",
                "Prevenir desequilibrio con sesiones cortas iniciales (2 h, flujo bajo); ante bacteriemia de catéter, cultivos y antibióticos IV + evaluación de retiro.",
            ),
            (
                "Peritonitis en DP",
                "Dolor abdominal + líquido turbio · Diagnóstico: >=100 leucocitos/uL con >50 % polimorfonucleares",
                "Antibióticos INTRAPERITONEALES empíricos (Gram+ y Gram-) de inmediato tras cultivo; retirar catéter si fúngica, refractaria (>5 d) o Pseudomonas.",
            ),
        ],
        nota="Planificar oportunamente el acceso vascular en ERC G4–G5 salva vidas; en DP, toda turbidez del efluente es peritonitis hasta demostrar lo contrario.",
    )
    write_clinical_svg(
        "mi-r2-b4-svg-hta-sec-trasplante",
        "Hipertensión arterial secundaria y seguimiento básico del trasplante renal",
        "Hiperaldosteronismo primario · Estenosis arteria renal · Feocromocitoma · Inmunosupresión y disfunción del injerto",
        [
            (
                "Sospecha HTA Sec.",
                "Inicio <30 años sin obesidad, HTA resistente (>=3 fármacos con diurético), hipokalemia espontánea",
                "También sospechar ante deterioro súbito del control tensional, crisis paroxísticas o ascenso de Cr >30 % tras iniciar IECA/ARA.",
            ),
            (
                "Aldosterona / Feo",
                "Hiperaldosteronismo: tamizaje ARR -> confirmación -> TC/muestreo venoso (cirugía unilateral vs ARM bilateral)",
                "Feocromocitoma: metanefrinas fraccionadas plasmáticas/urinarias; bloqueo ALFA SIEMPRE antes que betabloqueador.",
            ),
            (
                "Estenosis Renal",
                "Aterosclerótica (ancianos, factores CV): manejo médico óptimo intensivo como pilar inicial (CORAL/ASTRAL)",
                "Displasia fibromuscular (mujeres jóvenes, 'collar de perlas'): angioplastia con balón con alta tasa de curación.",
            ),
            (
                "Trasplante Renal",
                "Triple esquema base: tacrolimus + micofenolato + prednisona · Vigilar niveles valle e interacciones CYP3A4",
                "Elevación de Cr en injerto: diferenciar rechazo agudo, nefrotoxicidad por CNI y nefropatía por virus BK; profilaxis TMP-SMX/valganciclovir.",
            ),
        ],
        nota="Nunca inicies betabloqueadores sin bloqueo alfa previo en feocromocitoma, ni macrólidos o azoles en trasplantados sin ajustar tacrolimus.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b4-glomerulopatias-primarias",
            "numero": 1,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Síndrome nefrótico y nefrítico (glomerulopatías primarias)",
            "subtitulo": "Diferenciación sindromática, perfil serológico con complemento y anti-PLA2R, cambios mínimos, GEFS, membranosa, IgA y postinfecciosa",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Síndrome nefrótico vs nefrítico, algoritmo de complemento C3/C4 y anti-PLA2R, microscopía de ECM/GEFS/NM/IgA/postinfecciosa",
            "preguntaInicial": "Un varón de 54 años acude con anasarca, proteinuria de 7.8 g/24 h, albúmina sérica de 2.1 g/dL, colesterol LDL de 240 mg/dL, TFGe de 78 mL/min y anticuerpos anti-PLA2R fuertemente positivos: ¿necesita biopsia renal para diagnosticar nefropatía membranosa, qué complicaciones sistémicas debes vigilar y qué estudios obligatorios de descarte secundario solicitarías?",
            "resumen": {
                "intro": "El abordaje estructurado de las enfermedades glomerulares primarias representa un punto de inflexión en la formación del residente de segundo año de Medicina Interna. Reconocer en la cama del paciente la diferencia fisiopatológica entre un síndrome nefrótico puro y un síndrome nefrítico inflamatorio, integrar de manera dirigida el sedimento urinario, el complemento sérico y biomarcadores modernos como anti-PLA2R, y distinguir cuándo basta el soporte nefroprotector óptimo frente a cuándo urge inmunosupresión o biopsia renal evita iatrogenia grave y preserva nefronas a largo plazo.",
                "secciones": [
                    {
                        "titulo": "Diferenciación clínica y fisiopatológica: síndrome nefrótico frente a síndrome nefrítico",
                        "rotulos": [
                            "Definición y componentes del síndrome nefrótico",
                            "Complicaciones trombóticas e infecciosas nefróticas",
                            "Fenotipo clínico y sedimento del síndrome nefrítico",
                            "Superposición sindromática e indicación de biopsia",
                            "Medidas generales de soporte antiproteinúrico",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-glomerulo-nefritico-nefrotico",
                            "Arquitectura de la barrera de filtración glomerular contrastando daño podocitario nefrótico frente a inflamación endocapilar nefrítica.",
                        ),
                        "puntos": [
                            "El síndrome nefrótico traduce lesión podocitaria y pérdida de la selectividad de carga y tamaño de la barrera glomerular; se define por proteinuria superior a 3.5 g/24 horas (o relación proteína/creatinina urinaria >3.5 g/g), hipoalbuminemia menor de 3.0 g/dL, edema periférico o anasarca, hiperlipidemia reactiva hepática y lipiduria con cuerpos ovales grasos en el sedimento.",
                            "La pérdida urinaria de proteínas anticoagulantes naturales como antitrombina III, proteína S y plasminógeno, sumada a hiperreactividad plaquetaria y hemoconcentración, genera hipercoagulabilidad marcada con riesgo especial de trombosis de vena renal (dolor lumbar, hematuria macroscópica o caída aguda de TFG), TVP y TEP, sobre todo en nefropatía membranosa con albúmina <2.5 g/dL; asimismo, la pérdida de IgG y factor B predispone a infecciones graves por gérmenes encapsulados como Streptococcus pneumoniae.",
                            "El síndrome nefrítico refleja inflamación glomerular proliferativa con disrupción de la membrana basal; cursa con hematuria de origen glomerular (eritrocitos dismórficos, acantocitos y cilindros eritrocitarios en microscopía fresca), hipertensión arterial secundaria a retención primaria de sodio y expansión de volumen, edema moderado, proteinuria generalmente subnefrótica (<3.5 g/24 h) y caída aguda o subaguda de la tasa de filtración glomerular.",
                            "En la práctica clínica ambos síndromes pueden coexistir como síndrome nefrítico-nefrótico (típico de glomerulonefritis membranoproliferativa, formas agresivas de IgA o nefritis lúpica proliferativa); en adultos, la regla general es indicar biopsia renal percutánea para establecer diagnóstico histológico, actividad y cronicidad, salvo excepciones bien definidas como nefropatía membranosa anti-PLA2R positiva con función renal conservada o nefropatía diabética clásica.",
                            "Mientras se completa el estudio etiológico, todo paciente con proteinuria persistente sin contraindicación hemodinámica requiere restricción de sodio (<2 g/día), diuréticos de asa titulados en edema nefrótico, bloqueo del sistema renina-angiotensina con IECA o ARA-II a dosis máxima tolerada, adición de iSGLT2 si no hay inmunosupresión aguda con riesgo infeccioso alto, control lipídico con estatinas y evaluación de profilaxis anticoagulante según albúmina y riesgo hemorrágico.",
                        ],
                    },
                    {
                        "titulo": "Estudio serológico dirigido: complemento C3/C4, anti-PLA2R y panel secundario",
                        "rotulos": [
                            "Algoritmo diagnóstico según complemento C3 y C4",
                            "Valor diagnóstico y pronóstico de anti-PLA2R",
                            "Serologías virales e infecciosas obligatorias",
                            "Tamizaje autoinmune y de gammapatía monoclonal",
                            "Interpretación integrada del sedimento urinario",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-glomerulo-primarias",
                            "Algoritmo clínico de glomerulopatías primarias por síndrome, complemento sérico, anti-PLA2R y hallazgos histológicos.",
                        ),
                        "puntos": [
                            "Medir las fracciones C3 y C4 del complemento estrecha de inmediato el diagnóstico diferencial del síndrome nefrítico: un complemento normal orienta a nefropatía por IgA, vasculitis ANCA o enfermedad anti-MBG, mientras que un C3 aislado bajo sugiere glomerulonefritis postinfecciosa o glomerulopatía C3, y la disminución combinada de C3 y C4 apunta a nefritis lúpica, crioglobulinemia mixta o glomerulonefritis asociada a endocarditis.",
                            "El anticuerpo sérico contra el receptor de fosfolipasa A2 tipo M (anti-PLA2R) presenta especificidad cercana al 99 % para nefropatía membranosa primaria; según KDIGO 2021, un resultado positivo en un adulto con síndrome nefrótico, TFGe conservada (>60 mL/min) y ausencia de causas secundarias permite establecer el diagnóstico sin biopsia renal y monitorear la respuesta inmunológica antes de que descienda la proteinuria.",
                            "Todo abordaje glomerular exige descartar infecciones crónicas o subagudas antes de iniciar esteroides o inmunosupresores: solicita antígeno de superficie y anticuerpo core del virus de hepatitis B (VHB), serología para hepatitis C (VHC), prueba de cuarta generación para VIH, VDRL/RPR para sífilis y, ante síndrome nefrítico febril, hemocultivos y marcadores estreptocócicos como ASLO o anti-DNasa B.",
                            "Para no etiquetar erróneamente una glomerulopatía secundaria como primaria, complementa el perfil según edad y contexto con ANA, anti-dsDNA, ANCA (MPO y PR3), anti-MBG si existe deterioro rápido o hemoptisis, y en mayores de 50 años electroforesis de proteínas con inmunofijación sérica y urinaria más cadenas ligeras libres para descartar amiloidosis AL o glomerulopatía por inmunoglobulina monoclonal.",
                            "Revisa personalmente el examen general de orina con microscopía fresca: encontrar >5 % de acantocitos o un solo cilindro eritrocitario confirma origen glomerular y evita estudios urológicos innecesarios, mientras que un sedimento completamente blando con proteinuria masiva en rango nefrótico favorece enfermedad de cambios mínimos, GEFS o nefropatía membranosa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 32 años presenta hematuria macroscópica oscura 24 horas después de iniciar odinofagia y fiebre, con C3 y C4 séricos normales, creatinina 1.1 mg/dL y acantocitos en el sedimento. ¿Qué diferencia este cuadro de una glomerulonefritis postestreptocócica?",
                            "respuesta": "La latencia sinfaringítica de 1 a 3 días y el complemento C3 normal son característicos de nefropatía por IgA, mientras la glomerulonefritis postestreptocócica aparece tras una latencia de 1 a 3 semanas (o 3–6 semanas tras impétigo) y cursa con hipocomplementemia C3 transitoria.",
                        },
                    },
                    {
                        "titulo": "Enfermedad de cambios mínimos (ECM) y glomeruloesclerosis focal y segmentaria (GEFS)",
                        "rotulos": [
                            "Presentación e histología de cambios mínimos",
                            "Causas secundarias y respuesta a esteroides en ECM",
                            "Clasificación moderna de GEFS primaria vs secundaria",
                            "Asociaciones clásicas de GEFS: VIH, obesidad y APOL1",
                            "Manejo diferenciado de GEFS según mecanismo",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-glomerulo-nefritico-nefrotico",
                            "Comparativa ultraestructural de borramiento pedicelar difuso en ECM/GEFS primaria frente a daño adaptativo focal por hiperfiltración.",
                        ),
                        "puntos": [
                            "La enfermedad de cambios mínimos (ECM) causa la mayoría de los síndromes nefróticos infantiles y hasta 10–15 % en adultos; suele debutar de forma explosiva con anasarca e hipoalbuminemia profunda, mostrando glomérulos ópticamente normales en microscopía de luz, inmunofluorescencia negativa y borramiento difuso de los procesos pedicelares podocitarios como único hallazgo en microscopía electrónica.",
                            "Aunque la mayoría de los casos de ECM son idiopáticos (vinculados recientemente en una proporción significativa a autoanticuerpos anti-nefrina), en adultos siempre descarta desencadenantes secundarios como linfoma de Hodgkin, AINEs (que pueden coexistir con nefritis intersticial aguda) y litio; el tratamiento de primera línea es prednisona a dosis altas (1 mg/kg/día), logrando remisión completa en más del 80 %, aunque los adultos responden más lento (hasta 16 semanas) y pueden requerir ahorradores como tacrolimus o rituximab ante recaídas frecuentes.",
                            "La glomeruloesclerosis focal y segmentaria (GEFS) es un patrón histológico de cicatrización en parte de los glomérulos (focal) y parte del ovillo (segmentaria) que obliga a distinguir cuatro entidades según KDIGO: GEFS primaria (mediada por factor circulante con síndrome nefrótico florido y borramiento pedicelar difuso >80 % en ME), GEFS secundaria (adaptativa por hiperfiltración, viral o tóxica), GEFS genética y GEFS de causa indeterminada.",
                            "La GEFS secundaria adaptativa ocurre por reducción de masa nefronal o sobrecarga hemodinámica en obesidad mórbida, agenesia renal, nefrectomía o reflujo vesicoureteral, presentando habitualmente proteinuria en rango nefrótico SIN hipoalbuminemia ni edema marcado y borramiento pedicelar segmentario en ME; la variante colapsante agresiva se asocia clásicamente a infección por VIH no controlada (HIVAN), COVID-19, pamidronato, interferón y variantes de riesgo del gen APOL1 en ascendencia africana.",
                            "Esta distinción define el tratamiento: SOLO la GEFS primaria (síndrome nefrótico verdadero y borramiento pedicelar difuso) se trata con inmunosupresión (prednisona de primera línea o inhibidores de calcineurina como tacrolimus/ciclosporina si hay contraindicación o resistencia a esteroides); en la GEFS secundaria adaptativa los esteroides son dañinos y el manejo consiste en IECA/ARA-II, iSGLT2, control ponderal y tratamiento de la causa subyacente (como terapia antirretroviral en HIVAN).",
                        ],
                    },
                    {
                        "titulo": "Nefropatía membranosa: diagnóstico serológico, cribado oncológico y terapia dirigida",
                        "rotulos": [
                            "Fisiopatología e histología de la nefropatía membranosa",
                            "Autoanticuerpos anti-PLA2R y anti-THSD7A",
                            "Descarte obligatorio de malignidad y causas secundarias",
                            "Estratificación de riesgo y evolución natural",
                            "Esquemas inmunosupresores actuales y anticoagulación",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-glomerulo-primarias",
                            "Ruta diagnóstica y estratificación de riesgo en nefropatía membranosa primaria anti-PLA2R positiva frente a causas secundarias.",
                        ),
                        "puntos": [
                            "La nefropatía membranosa constituye una de las causas principales de síndrome nefrótico en adultos no diabéticos; histológicamente muestra engrosamiento difuso y uniforme de la membrana basal glomerular sin proliferación celular, formación de 'espículas' en tinción de plata, depósitos granulares subepiteliales de IgG (predominantemente IgG4 en formas primarias) y C3 en inmunofluorescencia, y depósitos electrondensos subepiteliales en microscopía electrónica.",
                            "Entre 70 y 80 % de las nefropatías membranosas primarias son mediadas por autoanticuerpos circulantes anti-PLA2R dirigidos contra antígenos podocitarios, mientras otro 3–5 % presenta anti-THSD7A (asociado con mayor frecuencia a neoplasias); la desaparición serológica de anti-PLA2R precede por meses a la remisión clínica de la proteinuria, permitiendo guiar la duración de la inmunosupresión.",
                            "Aproximadamente 20–25 % de los casos son secundarios y requieren tamizaje dirigido: neoplasias sólidas (pulmón, colon, próstata, mama, estómago) especialmente en mayores de 50 años o anti-PLA2R negativos, infecciones como hepatitis B (en especial zonas endémicas), hepatitis C o sífilis, enfermedades autoinmunes (nefritis lúpica clase V, con tinción 'full-house' y depósitos mesangiales) y fármacos como AINEs o sales de oro.",
                            "La evolución natural sigue aproximadamente la regla de los tercios (remisión espontánea, proteinuria persistente estable o progresión a ERC), por lo que KDIGO estratifica el riesgo antes de inmunosuprimir: en bajo riesgo (proteinuria <3.5 g/día y TFGe normal) basta soporte antiproteinúrico por 6 meses; en riesgo moderado-alto (proteinuria >4 g/día persistente, anti-PLA2R >50–150 RU/mL o caída de TFG) se inicia inmunosupresión.",
                            "Los esquemas inmunosupresores de elección en riesgo moderado-alto son rituximab (respaldado por el ensayo MENTOR por superioridad sostenida frente a ciclosporina), inhibidores de calcineurina (tacrolimus/ciclosporina) asociados o no a rituximab, o ciclofosfamida con esteroides (esquema Ponticelli modificado) reservada para riesgo muy alto con deterioro rápido de TFG; además, valora anticoagulación profiláctica si albúmina <2.5 g/dL y riesgo hemorrágico bajo.",
                        ],
                    },
                    {
                        "titulo": "Nefropatía por IgA y glomerulonefritis postinfecciosa",
                        "rotulos": [
                            "Presentación sinfaringítica y biopsia en nefropatía por IgA",
                            "Clasificación histológica de Oxford (MEST-C)",
                            "Soporte óptimo y nuevas terapias dirigidas en IgA",
                            "Fisiopatología y latencia en GN postinfecciosa",
                            "Criterios de biopsia y evolución en postinfecciosa",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-glomerulo-nefritico-nefrotico",
                            "Contrastación de depósitos mesangiales en nefropatía por IgA frente a jorobas subepiteliales en glomerulonefritis postinfecciosa.",
                        ),
                        "puntos": [
                            "La nefropatía por IgA (enfermedad de Berger) es la glomerulonefritis primaria más prevalente en el mundo; se caracteriza por hematuria macroscópica sinfaringítica que aparece 1 a 3 días después de una infección respiratoria alta o gastrointestinal, o por hematuria microscópica persistente con proteinuria variable y complemento sérico normal, confirmándose únicamente mediante biopsia con depósitos mesangiales dominantes o codominantes de IgA1 deficiente en galactosa.",
                            "Toda biopsia con nefropatía por IgA se reporta mediante el puntaje de Oxford MEST-C (hipercelularidad Mesangial, hipercelularidad Endocapilar, glomeruloesclerosis Segmentaria, atrofia Tubular/fibrosis intersticial y semilunas/Crescents), que junto con la TFGe, presión arterial y proteinuria alimenta la herramienta internacional de predicción de riesgo de progresión a 5 años.",
                            "El pilar terapéutico en nefropatía por IgA es el soporte nefroprotector optimizado por al menos 3 meses: control de TA (<120–130/80 mmHg), IECA o ARA-II a dosis máxima tolerada e iSGLT2 (demostrado en DAPA-CKD y EMPA-KIDNEY); si persiste proteinuria >0.75–1.0 g/día con alto riesgo de progresión, se consideran cursos reducidos de esteroides (ensayo TESTING con profilaxis contra P. jirovecii) o terapias dirigidas aprobadas como budesonida de liberación ileal dirigida (Nefecon) y antagonistas duales endotelina/angiotensina (sparsentán).",
                            "La glomerulonefritis postinfecciosa clásica sigue a infecciones por estreptococo beta-hemolítico del grupo A con una latencia característica de 1 a 3 semanas tras faringitis o 3 a 6 semanas tras impétigo; en adultos mayores y diabéticos predomina hoy la GN asociada a infección por Staphylococcus (frecuentemente activa al momento del diagnóstico y con tinción dominante para IgA y C3).",
                            "En la GN postestreptocócica típica el complemento C3 desciende marcadamente (con C4 habitualmente normal), la microscopía óptica muestra proliferación endocapilar exudativa con neutrófilos, la IF un patrón en 'cielo estrellado' de C3/IgG y la ME las clásicas 'jorobas' (humps) subepiteliales; el tratamiento es de soporte con control de volumen y TA (más erradicación de infección activa), requiriendo biopsia si el C3 no normaliza en 8 a 12 semanas o si hay deterioro rápidamente progresivo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 46 años con obesidad grado III (IMC 42 kg/m²) presenta proteinuria de 4.4 g/24 h, pero albúmina sérica de 4.1 g/dL, sin edema periférico y con biopsia que reporta GEFS con borramiento pedicelar focal (<40 %). ¿Debes iniciar prednisona a dosis altas?",
                            "respuesta": "No. La proteinuria nefrótica sin hipoalbuminemia ni edema y el borramiento pedicelar segmentario identifican una GEFS secundaria adaptativa por hiperfiltración asociada a obesidad; los esteroides no son eficaces y el manejo exige IECA/ARA-II, iSGLT2 y reducción ponderal sostenida.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Claves diagnósticas y terapéuticas de las glomerulopatías primarias",
                    "columnas": ["Entidad", "Síndrome / C3-C4", "Hallazgo clave (IF / ME)", "Manejo inicial de elección"],
                    "filas": [
                        ["Cambios mínimos (ECM)", "Nefrótico puro / Normal", "IF negativa; ME con fusión pedicelar difusa", "Prednisona 1 mg/kg/d; descartar AINEs/Hodgkin"],
                        ["GEFS", "Nefrótico (1.ª) o proteinuria (2.ª) / Normal", "Esclerosis focal y segmentaria; ME difusa en 1.ª", "1.ª: esteroides o ICN; 2.ª: IECA/ARA + iSGLT2"],
                        ["Nefropatía membranosa", "Nefrótico / Normal", "Depósitos subepiteliales IgG4/C3; anti-PLA2R+", "Soporte; si alto riesgo: rituximab o ICN; tamizar cáncer/VHB"],
                        ["Nefropatía por IgA", "Nefrítico sinfaringítico (1–3 d) / Normal", "Depósito mesangial dominante de IgA (MEST-C)", "IECA/ARA + iSGLT2; si alto riesgo: budesonida dirigida/esteroides"],
                        ["GN postinfecciosa", "Nefrítico (latencia 1–3 sem) / C3 bajo", "Proliferación endocapilar; 'jorobas' subepiteliales", "Soporte (diuréticos/HTA); biopsiar si C3 bajo >8–12 sem"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar esteroides a dosis altas en una GEFS secundaria adaptativa por obesidad o hiperfiltración (sin hipoalbuminemia ni edema), exponiendo al paciente a toxicidad sin beneficio.",
                    "Omitir el cribado de neoplasias sólidas y hepatitis B en un adulto mayor con nefropatía membranosa, especialmente cuando el anti-PLA2R es negativo.",
                    "Asumir que una GN postinfecciosa tiene curso benigno sin vigilar la normalización del C3 a las 8–12 semanas, dejando pasar una glomerulopatía C3 o nefritis lúpica.",
                    "Pasar por alto una trombosis de vena renal en un paciente con nefropatía membranosa e hipoalbuminemia grave (<2.5 g/dL) que presenta dolor lumbar súbito o deterioro brusco de creatinina.",
                ],
                "perlas": [
                    "Un anti-PLA2R sérico positivo en un adulto con síndrome nefrótico y TFGe conservada confirma nefropatía membranosa primaria sin necesidad de biopsia renal.",
                    "Latencia de 1–3 días con C3 normal apunta a nefropatía por IgA; latencia de 1–3 semanas con C3 bajo orienta a glomerulonefritis postestreptocócica.",
                    "La proteinuria >3.5 g/24 h con albúmina sérica normal (>3.8 g/dL) y sin edema casi siempre señala GEFS secundaria por hiperfiltración, no síndrome nefrótico primario.",
                    "En nefropatía por IgA la optimización previa de IECA/ARA-II más iSGLT2 y control estricto de presión arterial es obligatoria antes de considerar inmunosupresión.",
                    "La negativización serológica de anti-PLA2R precede en 3 a 9 meses a la remisión clínica de la proteinuria en nefropatía membranosa, evitando escalar inmunosupresión de manera prematura.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al primer tema del Bloque 4 de Medicina Interna R2: síndrome nefrótico y nefrítico en glomerulopatías primarias. Aprenderemos a separar ambos síndromes desde el sedimento y la serología para elegir con precisión cuándo basta soporte antiproteinúrico y cuándo se justifica biopsia o inmunosupresión.",
                "puentes": [
                    "Comenzaremos contrastando las manifestaciones, fisiopatología y complicaciones trombóticas e infecciosas del síndrome nefrótico frente al síndrome nefrítico.",
                    "A continuación ordenaremos el perfil serológico clave: cómo estrechar el diagnóstico con complemento C3/C4, anticuerpos anti-PLA2R y panel viral.",
                    "Después analizaremos las podocitopatías clásicas: enfermedad de cambios mínimos y la distinción crucial entre GEFS primaria y secundaria.",
                    "Pasaremos luego a la nefropatía membranosa, su diagnóstico no invasivo mediante anti-PLA2R, el descarte oncológico y la estratificación de riesgo.",
                    "Y cerraremos comparando la nefropatía por IgA sinfaringítica con la glomerulonefritis postinfecciosa y sus pilares actuales de tratamiento.",
                ],
                "cierre": "Dominar el sedimento urinario, el complemento C3/C4, el anti-PLA2R y la diferencia entre GEFS primaria y secundaria convierte el abordaje de las glomerulopatías primarias en un razonamiento ordenado, seguro y basado en evidencia.",
            },
            "tarjetas": [
                card("¿Qué criterios definen el síndrome nefrótico clásico?", "Proteinuria >3.5 g/24 h (o RAC/RPC >3.5 g/g), hipoalbuminemia <3.0 g/dL, edema periférico o anasarca, hiperlipidemia y lipiduria."),
                card("¿Qué glomerulopatía primaria conlleva el mayor riesgo de trombosis de vena renal y a qué umbral de albúmina se eleva marcadamente?", "La nefropatía membranosa, especialmente cuando la albúmina sérica cae por debajo de 2.5 g/dL."),
                card("¿Qué hallazgos del sedimento urinario definen de manera específica el origen glomerular de una hematuria?", "Eritrocitos dismórficos (en especial >5 % de acantocitos) y cilindros eritrocitarios."),
                card("¿Qué sugiere un síndrome nefrítico con C3 bajo aislado y C4 normal tras 2 semanas de una faringitis?", "Glomerulonefritis postestreptocócica; si el C3 no se normaliza en 8–12 semanas debe biopsiarse para descartar glomerulopatía C3."),
                card("¿Cuál es el hallazgo diagnóstico característico de la enfermedad de cambios mínimos en microscopía electrónica?", "Borramiento o fusión difusa de los procesos pedicelares de los podocitos, con microscopía de luz normal e inmunofluorescencia negativa."),
                card("¿Qué dos causas secundarias clásicas debes buscar en un adulto con enfermedad de cambios mínimos?", "Linfoma de Hodgkin (y otras neoplasias linfoproliferativas) y uso de AINEs (a veces asociado a nefritis intersticial aguda)."),
                card("¿Cómo distingues clínicamente una GEFS primaria de una GEFS secundaria adaptativa por hiperfiltración?", "La GEFS primaria cursa con síndrome nefrótico florido (hipoalbuminemia y edema) y fusión pedicelar difusa (>80 %); la secundaria suele tener proteinuria nefrótica sin hipoalbuminemia ni edema y fusión pedicelar focal."),
                card("¿Cuándo permite KDIGO diagnosticar nefropatía membranosa primaria sin realizar biopsia renal?", "Cuando existe síndrome nefrótico con anticuerpo sérico anti-PLA2R positivo, función renal conservada (TFGe >60 mL/min) y ausencia de causas secundarias o serología atípica."),
                card("¿Qué causas secundarias son obligatorias descartar ante una nefropatía membranosa, sobre todo si anti-PLA2R es negativo?", "Neoplasias sólidas ocultas (pulmón, colon, próstata, mama), infección por VHB/VHC/sífilis, lupus eritematoso sistémico (clase V) y fármacos como AINEs."),
                card("¿En qué se diferencia la presentación temporal de la nefropatía por IgA respecto a la GN postestreptocócica?", "La nefropatía por IgA es sinfaringítica (hematuria macroscópica a los 1–3 días de la infección, con C3 normal); la postestreptocócica tiene latencia de 1–3 semanas con C3 bajo."),
                card("¿Cuál es la terapia base obligatoria en toda nefropatía por IgA con proteinuria antes de considerar inmunosupresión?", "Soporte nefroprotector óptimo durante al menos 3 meses: control estricto de TA, IECA o ARA-II a dosis máxima tolerada e iSGLT2."),
                card("¿Qué hallazgo en microscopía electrónica es característico de la glomerulonefritis postinfecciosa aguda?", "Depósitos electrondensos subepiteliales prominentes con morfología de 'jorobas' (humps)."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 56 años presenta anasarca progresiva, proteinuria de 8.2 g/24 h, albúmina sérica de 1.9 g/dL, creatinina 0.9 mg/dL, sedimento blando con cuerpos ovales grasos, anti-PLA2R fuertemente positivo (180 RU/mL) y serologías virales y autoinmunes negativas. ¿Cuál es la afirmación más correcta?",
                    [
                        "Se confirma nefropatía membranosa primaria sin requerir biopsia renal inmediata, debiendo completar tamizaje apropiado para su edad y valorar profilaxis antitrombótica por albúmina <2.5 g/dL",
                        "El anti-PLA2R confirma enfermedad de cambios mínimos y exige prednisona sola por 4 semanas",
                        "Debe iniciarse ciclofosfamida IV urgente hoy mismo aunque la función renal sea normal",
                        "Un anti-PLA2R positivo descarta por completo el riesgo de trombosis venosa",
                    ],
                    0,
                    "En adultos con síndrome nefrótico, TFG normal y anti-PLA2R positivo, KDIGO avala diagnosticar nefropatía membranosa primaria sin biopsia; la albúmina <2.5 g/dL conlleva alto riesgo de trombosis venosa renal y sistémica.",
                ),
                preg(
                    "Una mujer de 26 años consulta por edema facial matutino y orina espumosa súbita dos semanas después de usar naproxeno diario por lumbalgia. Tiene proteinuria 6.5 g/24 h, albúmina 2.2 g/dL, creatinina 0.8 mg/dL, sedimento sin hematuria y biopsia con microscopía óptica normal, IF negativa y fusión pedicelar difusa en ME. ¿Cuál es el diagnóstico y manejo inicial?",
                    [
                        "GEFS adaptativa; iniciar solo losartán y evitar esteroides",
                        "Enfermedad de cambios mínimos; suspender naproxeno, descartar linfoma e iniciar prednisona a dosis altas",
                        "Nefropatía por IgA; iniciar budesonida de liberación ileal",
                        "Glomerulonefritis postinfecciosa; manejar solo con furosemida",
                    ],
                    1,
                    "La microscopía óptica normal, IF negativa y fusión pedicelar difusa definen enfermedad de cambios mínimos; los AINEs son un desencadenante clásico y los esteroides son el tratamiento de primera línea.",
                ),
                preg(
                    "Un varón de 49 años con IMC de 43 kg/m² e hipertensión tiene proteinuria de 4.6 g/24 h, albúmina sérica de 4.2 g/dL, sin edemas y TFGe de 68 mL/min. La biopsia reporta cicatrización segmentaria en 3 de 18 glomérulos con glomerulomegalia y borramiento pedicelar en solo 30 % de la superficie capilar. ¿Cuál es la conducta terapéutica correcta?",
                    [
                        "Iniciar prednisona 1 mg/kg/día por 16 semanas por tratarse de GEFS primaria",
                        "Iniciar ciclofosfamida oral más rituximab de inmediato",
                        "Manejar como GEFS secundaria adaptativa con IECA o ARA-II, iSGLT2, restricción de sodio y programa intensivo de pérdida ponderal, evitando inmunosupresión",
                        "Solicitar niveles de anti-PLA2R y anticoagular con warfarina",
                    ],
                    2,
                    "La ausencia de hipoalbuminemia y edema junto con glomerulomegalia y borramiento pedicelar focal (<50 %) caracteriza a la GEFS secundaria adaptativa por obesidad, donde la inmunosupresión es ineficaz y dañina.",
                ),
                preg(
                    "Un varón de 24 años nota orina color 'coca-cola' el segundo día de una faringitis viral; acude con TA 132/84 mmHg, creatinina 1.0 mg/dL, proteinuria 0.6 g/24 h, eritrocitos dismórficos y C3/C4 normales. Tres meses después persiste hematuria microscópica con proteinuria de 0.9 g/24 h y biopsia con depósitos mesangiales de IgA. ¿Cuál es la primera estrategia terapéutica?",
                    [
                        "Pulsos de metilprednisolona IV más ciclofosfamida mensual",
                        "Amigdalectomía urgente y suspensión de antihipertensivos",
                        "Rituximab semanal por 4 dosis como monoterapia",
                        "Optimizar soporte nefroprotector con IECA o ARA-II a dosis máxima tolerada, iSGLT2, control estricto de TA y restricción de sodio antes de valorar esteroides o budesonida dirigida",
                    ],
                    3,
                    "En nefropatía por IgA sin presentación rápidamente progresiva, el soporte óptimo (IECA/ARA-II + iSGLT2 + control tensional) durante al menos 3 meses es el pilar inicial; la inmunosupresión o budesonida dirigida se reserva para proteinuria persistente de alto riesgo.",
                ),
                preg(
                    "Un hombre de 38 años consulta dos semanas después de una celulitis estreptocócica tratada de manera incompleta por edema palpebral, TA 168/102 mmHg, oliguria leve, creatinina 2.1 mg/dL, cilindros eritrocitarios, ASLO elevado, C3 muy bajo y C4 normal. ¿Qué hallazgo esperarías en la microscopía electrónica y cuál es el seguimiento clave?",
                    [
                        "Depósitos subepiteliales en 'jorobas' (humps); manejo de soporte y verificar normalización del C3 en 8–12 semanas",
                        "Fusión pedicelar aislada sin depósitos; iniciar prednisona 60 mg/día",
                        "Fibrillas no ramificadas de 8–12 nm rojo Congo positivas; iniciar quimioterapia",
                        "Engrosamiento difuso con espículas y anti-PLA2R positivo; iniciar rituximab",
                    ],
                    0,
                    "La latencia de 2 semanas con C3 bajo aislado y síndrome nefrítico caracteriza a la GN postestreptocócica con 'jorobas' subepiteliales en ME; el tratamiento es de soporte y el C3 debe normalizarse en 8–12 semanas.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes con síndrome nefrótico tiene indicación más clara de búsqueda prioritaria de una neoplasia sólida oculta?",
                    [
                        "Joven de 19 años con cambios mínimos sensible a esteroides",
                        "Varón de 67 años fumador con nefropatía membranosa anti-PLA2R negativa",
                        "Varón de 31 años con VIH sin tratamiento y GEFS variante colapsante",
                        "Mujer de 28 años con nefropatía por IgA sinfaringítica",
                    ],
                    1,
                    "La nefropatía membranosa en adultos mayores —en particular cuando anti-PLA2R resulta negativo o anti-THSD7A es positivo— obliga a descartar neoplasias sólidas ocultas (pulmón, colon, próstata, entre otras).",
                ),
                preg(
                    "Un paciente de 58 años con nefropatía membranosa y albúmina sérica de 1.8 g/dL desarrolla súbitamente dolor intenso en flanco izquierdo, hematuria macroscópica de novo y ascenso de creatinina de 1.0 a 1.9 mg/dL. ¿Qué complicación debes descartar de inmediato?",
                    [
                        "Infección urinaria baja no complicada",
                        "Progresión habitual lenta de la membranosa",
                        "Trombosis aguda de la vena renal izquierda",
                        "Acidosis tubular renal proximal",
                    ],
                    2,
                    "El síndrome nefrótico grave (especialmente membranosa con albúmina <2.5 g/dL) predispone a trombosis aguda de la vena renal, manifestada por dolor en flanco, hematuria macroscópica y deterioro agudo de TFG.",
                ),
                preg(
                    "¿Qué patrón de complemento sérico diferencia clásicamente a una nefropatía por IgA de una glomerulonefritis postestreptocócica y de una nefritis lúpica activa?",
                    [
                        "C3 y C4 bajos en IgA; normales en postestreptocócica; C3 bajo aislado en lupus",
                        "C4 bajo aislado en IgA; C3 y C4 normales en postestreptocócica; C3 normal en lupus",
                        "C3 alto en postestreptocócica; C4 indetectable en IgA; C3 y C4 normales en lupus",
                        "C3 y C4 normales en IgA; C3 bajo con C4 normal en postestreptocócica; C3 y C4 ambos bajos en nefritis lúpica activa",
                    ],
                    3,
                    "IgA cursa con complemento normal; la GN postestreptocócica activa la vía alterna consumiendo C3 con C4 habitualmente normal; la nefritis lúpica activa consume la vía clásica reduciendo tanto C3 como C4.",
                ),
            ],
            "caso": {
                "titulo": "Consulta de Nefrología: Síndrome nefrótico de inicio adulto con edema progresivo",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras a un varón de 61 años, exfumador (30 paquetes-año), sin diabetes ni lupus, que consulta por edema progresivo en miembros inferiores de 6 semanas y orina espumosa. TA 146/88 mmHg, creatinina 1.0 mg/dL (TFGe 79 mL/min), albúmina sérica 2.1 g/dL, colesterol total 310 mg/dL, proteinuria en orina de 24 h de 6.8 g y sedimento con cilindros grasos sin acantocitos ni cilindros eritrocitarios. ¿Cuál es el abordaje diagnóstico inicial más preciso?",
                        "opciones": [
                            {
                                "t": "Confirmar síndrome nefrótico puro y solicitar panel serológico dirigido: anti-PLA2R, C3/C4, VHB, VHC, VIH, sífilis, ANA, electroforesis con inmunofijación/cadenas ligeras libres, iniciar soporte antiproteinúrico (IECA/ARA-II, diurético de asa, restricción de sodio, estatina) y evaluar cribado oncológico acorde a edad y tabaquismo",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente abordaje R2: reconociste un síndrome nefrótico puro en adulto mayor de 50 años, solicitaste anti-PLA2R y el descarte completo de causas virales, gammapatías y neoplasias mientras iniciabas soporte seguro.",
                            },
                            {
                                "t": "Iniciar prednisona 1 mg/kg/día de forma empírica hoy mismo asumiendo enfermedad de cambios mínimos sin solicitar serologías",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inseguro: a los 61 años la nefropatía membranosa y las causas secundarias (malignidad, amiloidosis, VHB) son mucho más frecuentes que cambios mínimos, y esteroides empíricos sin descartar infecciones o diagnóstico pueden ser perjudiciales.",
                            },
                            {
                                "t": "Indicar únicamente furosemida oral y citarlo en 6 meses porque la creatinina aún es normal",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error de manejo: una proteinuria de 6.8 g/día con albúmina de 2.1 g/dL conlleva alto riesgo trombótico, infeccioso y de progresión renal que exige diagnóstico etiológico temprano.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Llegan los resultados: anti-PLA2R sérico positivo en 210 RU/mL, C3 y C4 normales, VHB/VHC/VIH/sífilis negativos, ANA negativos e inmunofijación sin componente monoclonal. El paciente tiene riesgo hemorrágico bajo y su tamizaje oncológico básico acorde a edad y tabaquismo (incluyendo TC de tórax de baja dosis y colonoscopia) resulta negativo. Tras 3 meses de soporte máximo con telmisartán, dapagliflozina y furosemida, persiste con proteinuria de 6.2 g/24 h, albúmina de 2.0 g/dL y creatinina que subió de 1.0 a 1.35 mg/dL. ¿Cuál es la conducta indicada?",
                        "opciones": [
                            {
                                "t": "Diagnosticar nefropatía membranosa primaria de alto riesgo (anti-PLA2R muy elevado, proteinuria persistente >4 g/d y deterioro de TFG), iniciar inmunosupresión dirigida con rituximab (o inhibidor de calcineurina + rituximab) y establecer anticoagulación profiláctica por albúmina <2.5 g/dL con bajo riesgo de sangrado",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Decisión apegada a KDIGO: el anti-PLA2R positivo con función basal conservada permitió diagnóstico sin biopsia, y el perfil de alto riesgo sin remisión tras soporte justifica rituximab y tromboprofilaxis.",
                            },
                            {
                                "t": "Realizar obligatoriamente una biopsia renal antes de tratar porque el anti-PLA2R carece de especificidad diagnóstica",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: el anti-PLA2R posee especificidad ~99 % para nefropatía membranosa primaria; con serologías negativas y presentación clásica no se requiere biopsia salvo deterioro atípico o sospecha de otra patología.",
                            },
                            {
                                "t": "Suspender el telmisartán y observar 12 meses más sin inmunosupresión porque un tercio remite espontáneamente",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Riesgoso: títulos altos de anti-PLA2R (>150 RU/mL), albúmina de 2.0 g/dL y ascenso de creatinina predicen muy baja remisión espontánea y alta probabilidad de progresión y trombosis.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Cuatro meses después de completar la inducción con rituximab, el paciente se encuentra asintomático con edema mínimo; el anti-PLA2R descendió de 210 a <2 RU/mL (remisión inmunológica), aunque la proteinuria de 24 horas todavía se encuentra en 3.1 g/día y la albúmina subió a 3.1 g/dL. ¿Cómo interpretas esta evolución y qué decides?",
                        "opciones": [
                            {
                                "t": "Interpretas una respuesta inmunológica completa que precede habitualmente por meses a la remisión clínica de la proteinuria; mantienes soporte antiproteinúrico máximo y vigilancia periódica sin escalar prematuramente a ciclofosfamida, reevaluando suspender anticoagulación cuando la albúmina supere sostenidamente 3.0 g/dL",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Razonamiento experto: la depuración serológica de anti-PLA2R antecede en 3 a 9 meses a la reparación podocitaria y reducción completa de la proteinuria, evitando sobreinmunosupresión innecesaria.",
                            },
                            {
                                "t": "Consideras fracaso terapéutico total por persistir proteinuria >3 g/día y cambias hoy mismo a ciclofosfamida con esteroides a dosis altas",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error clásico: evaluar eficacia solo por proteinuria a los 4 meses sin valorar la negativización de anti-PLA2R y el ascenso de albúmina conduce a toxicidad innecesaria.",
                            },
                            {
                                "t": "Suspendes telmisartán y todas las citas porque el anti-PLA2R ya es negativo y está curado definitivamente",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Prematuro: aún existe proteinuria significativa que requiere nefroprotección sostenida y seguimiento clínico y serológico para detectar eventuales recaídas.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Excelente resolución de glomerulopatía primaria. Integraste diagnóstico no invasivo con anti-PLA2R, cribado secundario racional, estratificación de riesgo KDIGO, tromboprofilaxis en hipoalbuminemia severa e interpretación secuencial de la remisión inmunológica.",
                    },
                },
            },
            "guias": [
                {"nombre": "KDIGO 2021 Clinical Practice Guideline for the Management of Glomerular Diseases", "anio": 2021, "url": "https://kdigo.org/guidelines/gd/"},
                {"nombre": "KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney Disease", "anio": 2024, "url": "https://kdigo.org/guidelines/ckd-evaluation-and-management/"},
                {"nombre": "MENTOR Trial — Rituximab or Cyclosporine in the Treatment of Membranous Nephropathy (NEJM)", "anio": 2019, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1814427"},
                {"nombre": "NefIgArd Trial — Efficacy and Safety of Targeted-Release Budesonide in IgA Nephropathy (The Lancet)", "anio": 2023, "url": "https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(23)01554-4/fulltext"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b4-glomerulopatias-secundarias",
            "numero": 2,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Glomerulopatías secundarias",
            "subtitulo": "Nefritis lúpica (ISN/RPS I–VI), nefropatía diabética y cuádruple protección, vasculitis ANCA renales, amiloidosis y crioglobulinemia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Nefritis lúpica ISN/RPS y full-house, Kimmelstiel-Wilson y pilares en DM, GNRP ANCA pauciinmune, rojo Congo en amiloidosis y C4 bajo en VHC",
            "preguntaInicial": "Una mujer de 29 años con lupus eritematoso sistémico presenta ascenso de creatinina de 0.8 a 1.7 mg/dL, proteinuria de 2.9 g/24 h, cilindros eritrocitarios, anti-dsDNA elevado y C3/C4 consumidos: ¿por qué es obligatoria la biopsia renal antes de definir la terapia, qué hallazgos definen clase IV y qué esquema de inducción y mantenimiento actual respalda KDIGO 2024?",
            "resumen": {
                "intro": "En la práctica hospitalaria de Medicina Interna, una gran proporción de los síndromes glomerulares no son entidades renales aisladas sino manifestaciones órgano-amenazantes de enfermedades sistémicas como lupus eritematoso sistémico, diabetes mellitus, vasculitis asociadas a ANCA, discrasias de células plasmáticas o infección crónica por virus de hepatitis C. Para el residente de segundo año, reconocer cuándo una biopsia renal cambia drásticamente el pronóstico, cuándo aplicar nefroprotección cuádruple en diabetes y cuándo instaurar inmunosupresión urgente en glomerulonefritis rápidamente progresiva resulta decisivo para evitar diálisis permanente.",
                "secciones": [
                    {
                        "titulo": "Nefritis lúpica: biopsia ISN/RPS, hallazgos histológicos y esquema KDIGO 2024",
                        "rotulos": [
                            "Indicación obligatoria de biopsia y clasificación ISN/RPS",
                            "Hallazgos patognomónicos: asas de alambre y full-house",
                            "Inducción en clases proliferativas III y IV",
                            "Manejo específico de clase V y mantenimiento",
                            "Hidroxicloroquina y soporte universal en lupus renal",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-lupus-anca-renal",
                            "Contrastación histopatológica entre nefritis lúpica proliferativa con asas de alambre y full-house frente a vasculitis ANCA con semilunas pauciinmunes.",
                        ),
                        "puntos": [
                            "La nefritis lúpica afecta hasta al 40–50 % de los pacientes con LES y el cuadro clínico no predice con fiabilidad la clase histológica ni el grado de cronicidad; por ello, la biopsia renal es obligatoria ante proteinuria >=0.5 g/24 h (o RAC >=500 mg/g), sedimento activo con hematuria glomerular o caída inexplicable de la TFG, clasificando según ISN/RPS en clases I (mesangial mínima), II (proliferativa mesangial), III (proliferativa focal, <50 % glomérulos), IV (proliferativa difusa, >=50 %), V (membranosa) y VI (esclerosis avanzada >=90 %).",
                            "Las clases proliferativas III y IV presentan inflamación endocapilar intensa con engrosamiento rígido de las paredes capilares por depósitos subendoteliales masivos ('asas de alambre'), trombos hialinos, cuerpos hematoxilínicos e índices explícitos de actividad (potencialmente reversibles) frente a cronicidad (cicatriz); en inmunofluorescencia muestran el patrón 'full-house' con tinción positiva simultánea para IgG, IgA, IgM, C3 y C1q.",
                            "La inducción en nefritis lúpica activa clase III o IV (con o sin clase V) según KDIGO 2024 se basa en pulsos de metilprednisolona IV (250–500 mg/día por 1–3 días) seguidos de prednisona oral con descenso acelerado, combinados con micofenolato de mofetilo (MMF, preferido en fertilidad y ascendencia hispana/africana) o ciclofosfamida IV en dosis bajas (esquema Euro-Lupus: 500 mg cada 2 semanas por 6 dosis); actualmente puede integrarse terapia triple desde el inicio añadiendo belimumab o voclosporina (si TFGe >45 mL/min y proteinuria elevada) para aumentar remisiones renales.",
                            "La clase V pura (membranosa lúpica) cursa con síndrome nefrótico y menor consumo de complemento; si la proteinuria es subnefrótica se trata con bloqueo del SRAA e hidroxicloroquina, pero ante síndrome nefrótico o proteinuria persistente >1 g/día se añade inmunosupresión con esteroides más MMF, inhibidor de calcineurina (tacrolimus/voclosporina) o ciclofosfamida. Tras la inducción de clases III/IV, el mantenimiento se sostiene al menos 3 años con MMF (primera línea) o azatioprina (segura en embarazo).",
                            "Salvo contraindicación oftalmológica documentada, TODOS los pacientes con nefritis lúpica de cualquier clase (I a VI) deben recibir hidroxicloroquina base (<=5 mg/kg peso real/día con tamizaje retiniano), pues reduce brotes renales, trombosis, daño acumulado y mortalidad; complementa con IECA/ARA-II, control tensional (<120–130/80 mmHg), vacunación no viva, fotoprotección y profilaxis contra Pneumocystis jirovecii durante inmunosupresión intensa.",
                        ],
                    },
                    {
                        "titulo": "Nefropatía diabética: historia natural, banderas rojas de biopsia y cuádruple protección",
                        "rotulos": [
                            "Evolución natural, albuminuria y lesión histológica",
                            "Banderas rojas para sospechar causa NO diabética",
                            "Pilares 1 y 2: IECA/ARA-II e inhibidores SGLT2",
                            "Pilares 3 y 4: finerenona y agonistas del receptor GLP-1",
                            "Metas metabólicas y vigilancia de potasio/creatinina",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-glomerulo-secundarias",
                            "Resumen operativo de nefritis lúpica, banderas rojas y pilares terapéuticos en nefropatía diabética, vasculitis ANCA, amiloidosis y crioglobulinemia.",
                        ),
                        "puntos": [
                            "La nefropatía diabética es la primera causa mundial de enfermedad renal terminal; se tamiza anualmente mediante TFGe y relación albúmina/creatinina urinaria (RAC >=30 mg/g confirmada en 2 de 3 muestras en 3–6 meses), e histológicamente evoluciona desde engrosamiento de la membrana basal glomerular y expansión mesangial hasta los clásicos nódulos acelulares de glomeruloesclerosis nodular de Kimmelstiel-Wilson con hialinosis arteriolar aferente y eferente.",
                            "El diagnóstico suele ser clínico sin biopsia cuando existe evolución compatible, pero obliga a biopsiar para descartar nefropatía NO diabética (membranosa, IgA, amiloidosis o ANCA) ante banderas rojas: ausencia de retinopatía diabética en DM tipo 1 (correlación >90 %), duración corta (<5 años en DM1), sedimento urinario activo con eritrocitos dismórficos o cilindros hemáticos, aparición explosiva de síndrome nefrótico, descenso acelerado de TFGe (>5–10 mL/min/año) o datos de enfermedad sistémica.",
                            "La nefroprotección contemporánea en DM2 con ERC se estructura sobre cuatro pilares modificadores de enfermedad: primero, bloqueo del SRAA con IECA o ARA-II titulado a dosis máxima tolerada cuando existe albuminuria o hipertensión (nunca combinados entre sí); segundo, inhibidores SGLT2 (empagliflozina, dapagliflozina o canagliflozina) iniciados desde TFGe >=20 mL/min/1.73 m² y mantenidos hasta inicio de diálisis por su potente reducción hemodinámica de la hiperfiltración glomerular y progresión renal.",
                            "El tercer pilar es finerenona, antagonista no esteroideo selectivo del receptor de mineralocorticoides que en FIDELIO-DKD y FIGARO-DKD redujo progresión renal y eventos cardiovasculares en DM2 con RAC >=30 mg/g, TFGe >=25 mL/min y potasio sérico <=4.8–5.0 mEq/L; el cuarto pilar consolidado tras el ensayo FLOW son los agonistas del receptor GLP-1 (semaglutida), que reducen eventos renales mayores, albuminuria y mortalidad cardiovascular.",
                            "Al iniciar IECA/ARA-II o iSGLT2 es fisiológico observar un descenso hemodinámico inicial de hasta 25–30 % en la TFGe por reducción de presión intraglomerular, lo cual NO obliga a suspender el fármaco si estabiliza y no hay hiperkalemia refractaria; acompaña estos pilares con estatina, meta individualizada de HbA1c (<6.5–7.5 % sin hipoglucemia) y control tensional (<130/80 mmHg).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 59 años con DM2 de 9 años, retinopatía no proliferativa, TFGe de 44 mL/min, RAC de 480 mg/g y potasio de 4.3 mEq/L toma metformina, losartán 100 mg/día y empagliflozina 10 mg/día con TA de 124/76 mmHg y HbA1c de 7.4 %. ¿Qué adiciones terapéuticas basadas en evidencia reducen aún más su progresión renal?",
                            "respuesta": "Añadir finerenona (cumple RAC >=30 mg/g, TFGe >=25 mL/min y K+ normal bajo dosis máxima de ARA-II) y un agonista GLP-1 con beneficio renal demostrado como semaglutida (ensayo FLOW), vigilando potasio a las 4 semanas.",
                        },
                    },
                    {
                        "titulo": "Vasculitis asociadas a ANCA renales y glomerulonefritis rápidamente progresiva",
                        "rotulos": [
                            "Clínica de GNRP y síndrome riñón-pulmón",
                            "Serología PR3/c-ANCA frente a MPO/p-ANCA",
                            "Patrón histológico: semilunas y pauciinmune",
                            "Inducción moderna: rituximab, ciclofosfamida y avacopán",
                            "Papel de la plasmaféresis y terapia de mantenimiento",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-lupus-anca-renal",
                            "Glomerulonefritis necrosante con semilunas epiteliales y ausencia de depósitos inmunes (pauciinmune) en vasculitis asociada a ANCA.",
                        ),
                        "puntos": [
                            "Las vasculitis asociadas a ANCA (granulomatosis con poliangitis [GPA], poliangitis microscópica [MPA] y granulomatosis eosinofílica con poliangitis [EGPA]) son la causa más frecuente de glomerulonefritis rápidamente progresiva (GNRP) en adultos mayores, definida por pérdida acelerada de TFG en días a semanas acompañada de sedimento nefrítico activo; la coexistencia con hemorragia alveolar difusa conforma el síndrome riñón-pulmón, una emergencia médica que también obliga a descartar enfermedad anti-MBG (Goodpasture).",
                            "La serología por ELISA específico orienta fenotipo y riesgo de recaída: anti-PR3 (patrón citoplásmico c-ANCA) predomina en GPA con afección granulomatosa de vía aérea superior (sinusitis destructiva, nariz en silla de montar, nódulos pulmonares cavitados) y mayor tasa de recaídas, mientras anti-MPO (patrón perinuclear p-ANCA) domina en MPA con presentación más renal y fibrosis pulmonar, con complemento C3/C4 característicamente normal.",
                            "En la biopsia renal el sello diagnóstico es la glomerulonefritis necrosante segmentaria con proliferación extracapilar en semilunas ('crescents') y tinción pauciinmune (ausencia o escasez de inmunoglobulinas y complemento en inmunofluorescencia); si existe sospecha alta y deterioro rápido de creatinina, NO se debe retrasar el inicio de pulsos de esteroides mientras se espera el resultado de la biopsia.",
                            "La inducción en enfermedad órgano-amenazante según KDIGO 2024 consiste en glucocorticoides (con pauta de reducción rápida tipo PEXIVAS para disminuir infecciones graves) combinados con rituximab (preferido en enfermedad recidivante, anti-PR3 positivo o deseo de preservar fertilidad) o ciclofosfamida (preferida o combinada con rituximab si creatinina >4 mg/dL); avacopán (inhibidor oral del receptor C5a del complemento, ensayo ADVOCATE) puede reemplazar la mayor parte de los esteroides reduciendo toxicidad glucocorticoidea.",
                            "Según el ensayo PEXIVAS y KDIGO 2024, la plasmaféresis ya no se indica de forma rutinaria en toda vasculitis ANCA, sino que se considera en pacientes con creatinina >3.4 mg/dL (>300 umol/L) o requerimiento de diálisis para disminuir progresión a ERC terminal, así como en hemorragia alveolar hipoxémica grave o superposición con anticuerpos anti-MBG; el mantenimiento de primera línea es rituximab programado (o azatioprina/MMF) durante al menos 18–48 meses con profilaxis contra P. jirovecii.",
                        ],
                    },
                    {
                        "titulo": "Amiloidosis renal: diferenciación AL frente a AA y abordaje diagnóstico",
                        "rotulos": [
                            "Sospecha clínica de amiloidosis renal",
                            "Tinción rojo Congo y microscopía electrónica",
                            "Diferenciación esencial entre amiloidosis AL y AA",
                            "Confirmación del subtipo y compromiso extrarrenal",
                            "Principios terapéuticos según tipo de amiloide",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-glomerulo-secundarias",
                            "Algoritmo diagnóstico de amiloidosis renal desde la proteinuria nefrótica y rojo Congo hasta la tipificación proteica AL frente a AA.",
                        ),
                        "puntos": [
                            "La amiloidosis renal se presenta característicamente como síndrome nefrótico con proteinuria masiva, edema refractario e hipotensión ortostática (incluso normalización paradójica de una hipertensión previa por neuropatía autonómica o infiltración cardiaca) y riñones de tamaño normal o aumentado en el ultrasonido pese a enfermedad renal crónica avanzada.",
                            "El diagnóstico histológico (en biopsia renal o alternativamente en aspirado de grasa abdominal/glándula salival menor en AL) se establece mediante depósito extracelular acelular eosinofílico que tiñe positivo con rojo Congo y exhibe birrefringencia verde manzana bajo luz polarizada; la microscopía electrónica confirma fibrillas rígidas no ramificadas de 8 a 12 nm dispuestas al azar.",
                            "Las dos formas renales más importantes para el internista son la amiloidosis AL (cadenas ligeras monoclonales, habitualmente lambda, derivada de una discrasia de células plasmáticas o mieloma múltiple) y la amiloidosis AA (proteína amiloide A sérica reactiva a inflamación crónica mal controlada como artritis reumatoide, espondiloartritis, enfermedad inflamatoria intestinal, bronquiectasias, tuberculosis o fiebre mediterránea familiar).",
                            "Nunca asumas amiloidosis AL solo por hallar una gammapatía monoclonal sérica, ni AA solo por antecedentes inflamatorios: el tejido debe tipificarse de forma definitiva mediante inmunofluorescencia/inmunohistoquímica para cadenas kappa/lambda y proteína SAA, o idealmente espectrometría de masas con microdisección láser; evalúa siempre corazón (NT-proBNP, troponina, ecocardiograma con strain apical preservado), hígado y neuropatía.",
                            "El tratamiento se dirige a suprimir el precursor proteico: en amiloidosis AL el estándar de primera línea es la combinación daratumumab más ciclofosfamida, bortezomib y dexametasona (Dara-CyBorD, ensayo ANDROMEDA) y trasplante autólogo de médula en elegibles; en amiloidosis AA el objetivo es erradicar la infección o suprimir estrictamente la inflamación de base (biológicos anti-TNF, anti-IL-6 o colchicina en fiebre mediterránea familiar).",
                        ],
                    },
                    {
                        "titulo": "Glomerulonefritis crioglobulinémica mixta y síndrome riñón-pulmón integrado",
                        "rotulos": [
                            "Clasificación y fisiopatología de las crioglobulinas",
                            "Asociación con VHC, C4 muy bajo y clínica sistémica",
                            "Histología membranoproliferativa y manejo antiviral",
                            "Diagnóstico diferencial integrado de la GNRP",
                            "Abordaje inicial del síndrome riñón-pulmón en guardia",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-glomerulo-secundarias",
                            "Diferenciación práctica de la glomerulonefritis crioglobulinémica (VHC, C4 bajo) y del síndrome riñón-pulmón en urgencias.",
                        ),
                        "puntos": [
                            "Las crioglobulinas son inmunoglobulinas que precipitan reversiblemente in vitro a temperaturas inferiores a 37 °C y se disuelven al recalentar; las tipo I son monoclonales (asociadas a mieloma o macroglobulinemia de Waldenström), mientras que las crioglobulinemias mixtas tipo II (IgM monoclonal con actividad factor reumatoide contra IgG policlonal) y tipo III (policlonales) desencadenan vasculitis de pequeños vasos mediada por inmunocomplejos.",
                            "Más del 80 % de las crioglobulinemias mixtas esenciales se asocian a infección crónica por virus de hepatitis C (VHC), y el resto a síndrome de Sjögren, LES o VHB; clínicamente manifiestan la tríada de Meltzer (púrpura palpable en miembros inferiores, artralgias y debilidad), neuropatía periférica y síndrome nefrítico o nefrótico, con una firma serológica muy característica: factor reumatoide positivo y C4 desproporcionadamente bajo o indetectable (más descendido que C3).",
                            "La biopsia renal muestra un patrón de glomerulonefritis membranoproliferativa (doble contorno o 'vías de tren' en membrana basal) con trombos hialinos intraluminales PAS-positivos y subestructuras microtubulares en ME; el tratamiento de casos leves-moderados por VHC es la erradicación viral con antivirales de acción directa (AAD), mientras que en enfermedad renal grave o vasculitis severa se inician esteroides más rituximab (y plasmaféresis en casos fulminantes) junto con AAD.",
                            "Al enfrentar una glomerulonefritis rápidamente progresiva (semilunas en biopsia), clasifícala en tres grupos por inmunofluorescencia: Tipo I lineal de IgG en membrana basal (enfermedad anti-MBG o Goodpasture), Tipo II granular por inmunocomplejos (nefritis lúpica, crioglobulinemia, postinfecciosa o IgA crescéntica) y Tipo III pauciinmune (vasculitis asociadas a ANCA).",
                            "Ante un síndrome riñón-pulmón en piso o urgencias (hematuria glomerular con ascenso rápido de creatinina más hemoptisis o infiltrados alveolares bilaterales), solicita de inmediato ANCA, anti-MBG, ANA, anti-dsDNA, C3/C4 y crioglobulinas (muestra transportada a 37 °C), descarta sobrecarga hídrica e infección oportunista por lavado broncoalveolar si procede, e inicia pulsos de metilprednisolona sin demorar por resultados serológicos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 53 años con antecedentes de transfusión antigua acude con púrpura palpable en piernas, artralgias, creatinina 2.2 mg/dL, cilindros eritrocitarios, proteinuria 2.8 g/24 h, factor reumatoide muy alto, C3 de 68 mg/dL y C4 indetectable (<2 mg/dL). ¿Cuál es el estudio viral prioritario y el diagnóstico más probable?",
                            "respuesta": "Solicitar anticuerpos y carga viral (ARN) para virus de hepatitis C (VHC) y crioglobulinas séricas a 37 °C: el C4 desproporcionadamente bajo, factor reumatoide positivo, púrpura palpable y síndrome nefrítico son clásicos de glomerulonefritis crioglobulinémica mixta.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Claves serológicas, histológicas y terapéuticas de las glomerulopatías secundarias",
                    "columnas": ["Entidad", "Serología / Complemento", "Hallazgo histológico clásico", "Tratamiento base de elección"],
                    "filas": [
                        ["Nefritis lúpica III/IV", "ANA+, anti-dsDNA+, C3 y C4 bajos", "'Asas de alambre'; IF 'full-house' (IgG/A/M/C3/C1q)", "HCQ + pulsos MP + MMF o Euro-Lupus (+/- belimumab/voclosporina)"],
                        ["Nefropatía diabética", "RAC >=30 mg/g; complemento normal", "Engrosamiento MBG; nódulos de Kimmelstiel-Wilson", "IECA/ARA + iSGLT2 + finerenona + aGLP-1"],
                        ["Vasculitis ANCA", "PR3/c-ANCA o MPO/p-ANCA; C3/C4 normal", "GNRP con semilunas; IF pauciinmune", "Esteroides + rituximab o ciclofosfamida (+ avacopán)"],
                        ["Amiloidosis renal", "Inmunofijación/CLL (AL) o inflamación (AA)", "Rojo Congo birrefringencia verde manzana; fibrillas 8–12 nm", "AL: Dara-CyBorD; AA: controlar inflamación/infección base"],
                        ["Crioglobulinemia mixta", "VHC+, FR+, C4 muy bajo/indetectable", "GN membranoproliferativa con trombos hialinos", "AAD contra VHC; si grave: esteroides + rituximab (+/- PF)"],
                    ],
                },
                "banderas_rojas": [
                    "Tratar una nefritis lúpica únicamente por el nivel de proteinuria sin realizar biopsia renal, omitiendo la clase histológica y el índice de cronicidad.",
                    "Atribuir automáticamente a nefropatía diabética un síndrome nefrítico con cilindros eritrocitarios o un síndrome nefrótico explosivo en un diabético tipo 1 sin retinopatía.",
                    "Retrasar los pulsos de esteroides varios días esperando el reporte de biopsia o ELISA de ANCA en un paciente con GNRP fulminante o síndrome riñón-pulmón.",
                    "Diagnosticar amiloidosis AL sin tipificación tisular definitiva cuando un paciente con inflamación crónica tiene una MGUS incidental (riesgo de dar quimioterapia a una AA).",
                ],
                "perlas": [
                    "La hidroxicloroquina es el cimiento obligatorio en TODAS las clases de nefritis lúpica (I a VI) salvo toxicidad retiniana demostrada.",
                    "Los cuatro pilares contemporáneos en nefropatía diabética tipo 2 con albuminuria son IECA/ARA-II, iSGLT2, finerenona y agonistas GLP-1.",
                    "Un complemento C4 desproporcionadamente bajo o indetectable con factor reumatoide positivo y púrpura palpable orienta de inmediato a crioglobulinemia mixta asociada a VHC.",
                    "En vasculitis ANCA, avacopán (antagonista del receptor C5a) ofrece una alternativa ahorradora de esteroides en inducción junto a rituximab o ciclofosfamida.",
                    "Una biopsia positiva para rojo Congo exige tipificación definitiva (AL frente a AA) por inmunofluorescencia o espectrometría de masas antes de prescribir quimioterapia o biológicos.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al segundo tema del Bloque 4 de Medicina Interna R2: glomerulopatías secundarias. Recorreremos las cinco entidades sistémicas que todo internista debe dominar en piso y consulta: nefritis lúpica, nefropatía diabética, vasculitis ANCA, amiloidosis renal y crioglobulinemia mixta.",
                "puentes": [
                    "Iniciaremos con la nefritis lúpica, entendiendo por qué la biopsia ISN/RPS es obligatoria y cómo se estructura la inducción moderna de KDIGO 2024.",
                    "Seguiremos con la nefropatía diabética: qué banderas rojas obligan a sospechar otra glomerulopatía y cómo implementar la cuádruple protección renal.",
                    "Abordaremos después las vasculitis renales asociadas a ANCA, su presentación como glomerulonefritis rápidamente progresiva y las terapias de inducción actuales.",
                    "Continuaremos con la amiloidosis renal, el valor de la tinción rojo Congo y la necesidad de tipificar con precisión AL frente a AA.",
                    "Finalizaremos integrando la crioglobulinemia mixta asociada a hepatitis C y el abordaje de emergencia del síndrome riñón-pulmón.",
                ],
                "cierre": "Correlacionar el órgano sistémico con el complemento, los autoanticuerpos y la biopsia renal permite rescatar la función renal a tiempo en lupus, vasculitis ANCA y crioglobulinemia, y frenar decisivamente la progresión en nefropatía diabética.",
            },
            "tarjetas": [
                card("¿Qué hallazgos en inmunofluorescencia y microscopía óptica son clásicos de la nefritis lúpica proliferativa (clases III y IV)?", "Asas de alambre (depósitos subendoteliales masivos) en microscopía óptica y tinción 'full-house' (IgG, IgA, IgM, C3 y C1q positivos) en inmunofluorescencia."),
                card("¿Cuál es el esquema de inducción recomendado en nefritis lúpica proliferativa clase III/IV según KDIGO 2024?", "Pulsos de metilprednisolona IV + prednisona descendente combinados con micofenolato de mofetilo o ciclofosfamida Euro-Lupus (pudiendo añadir belimumab o voclosporina)."),
                card("¿Qué fármaco base debe mantenerse en TODAS las clases de nefritis lúpica (I–VI) salvo contraindicación?", "Hidroxicloroquina (<=5 mg/kg peso real/día con vigilancia oftalmológica), por reducir recaídas, trombosis y mortalidad."),
                card("¿Qué hallazgo histológico es patognomónico de la nefropatía diabética avanzada?", "Glomeruloesclerosis nodular intercapilar (nódulos de Kimmelstiel-Wilson), acompañada de engrosamiento de la membrana basal glomerular y hialinosis arteriolar."),
                card("Menciona tres banderas rojas que obligan a biopsiar a un paciente diabético por sospecha de glomerulopatía NO diabética.", "Ausencia de retinopatía diabética en DM1, hematuria glomerular con cilindros eritrocitarios, inicio abrupto de síndrome nefrótico o caída acelerada de TFG."),
                card("¿Cuáles son los cuatro pilares farmacológicos actuales de protección renal en nefropatía diabética tipo 2 con albuminuria?", "1) IECA o ARA-II a dosis máxima tolerada, 2) inhibidor SGLT2, 3) finerenona (ARM no esteroideo) y 4) agonista del receptor GLP-1 (semaglutida)."),
                card("¿Qué patrón define a las vasculitis renales asociadas a ANCA en la biopsia renal?", "Glomerulonefritis necrosante con semilunas (GNRP) y patrón pauciinmune (ausencia o escasez de inmunoglobulinas y complemento) en inmunofluorescencia."),
                card("¿Cuáles son los esquemas de inducción de primera línea en vasculitis ANCA con compromiso renal grave y qué aporta avacopán?", "Glucocorticoides más rituximab o ciclofosfamida; avacopán (antagonista del receptor C5a) permite reducir sustancialmente la exposición a esteroides."),
                card("¿Cuál es la tinción diagnóstica de la amiloidosis renal y qué patrón produce bajo luz polarizada?", "Tinción de rojo Congo, que exhibe birrefringencia verde manzana característica bajo luz polarizada (con fibrillas no ramificadas de 8–12 nm en ME)."),
                card("¿Cuál es la diferencia etiológica fundamental entre amiloidosis renal AL y AA?", "AL deriva de cadenas ligeras monoclonales (discrasia de células plasmáticas/mieloma); AA deriva de proteína amiloide A sérica por inflamación o infección crónica."),
                card("¿Qué perfil serológico y viral caracteriza a la glomerulonefritis crioglobulinémica mixta?", "Asociación a infección crónica por VHC (>80 %), factor reumatoide positivo y complemento C4 marcadamente bajo o indetectable."),
                card("¿Cómo se clasifican los tres tipos inmunopatológicos de glomerulonefritis rápidamente progresiva (semilunas)?", "Tipo I: depósito lineal de IgG (anti-MBG/Goodpasture); Tipo II: depósito granular por inmunocomplejos (lupus, crioglobulinemia, IgA, postinfecciosa); Tipo III: pauciinmune (vasculitis ANCA)."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 27 años con LES presenta proteinuria de 3.2 g/24 h, creatinina 1.6 mg/dL, eritrocitos dismórficos, C3 y C4 bajos y biopsia con proliferación endocapilar en 70 % de los glomérulos, 'asas de alambre' y tinción 'full-house'. ¿Qué clase ISN/RPS corresponde y cuál es el tratamiento de inducción óptimo?",
                    [
                        "Clase II; solo hidroxicloroquina y losartán",
                        "Clase IV proliferativa difusa; hidroxicloroquina base + pulsos de metilprednisolona + micofenolato de mofetilo (o ciclofosfamida Euro-Lupus), valorando añadir belimumab o voclosporina",
                        "Clase V pura; únicamente observación durante 6 meses",
                        "Clase VI esclerosante; preparar directamente para diálisis sin inmunosupresión",
                    ],
                    1,
                    "El compromiso de >=50 % de glomérulos con proliferación endocapilar, asas de alambre y full-house define nefritis lúpica clase IV, que requiere inducción intensiva más hidroxicloroquina base.",
                ),
                preg(
                    "Un paciente de 34 años con diabetes mellitus tipo 1 de 4 años de evolución, fondo de ojo completamente normal sin retinopatía, presenta súbitamente hematuria macroscópica con cilindros eritrocitarios, TA 165/95 mmHg y caída de TFGe de 95 a 52 mL/min en tres semanas. ¿Cuál es la conducta diagnóstica correcta?",
                    [
                        "Diagnosticar nefropatía diabética típica y aumentar la dosis de insulina",
                        "Iniciar finerenona y repetir exámenes en 6 meses",
                        "Indicar biopsia renal y perfil serológico glomerular por múltiples banderas rojas de glomerulopatía NO diabética",
                        "Solicitar únicamente ultrasonido doppler renal",
                    ],
                    2,
                    "La corta evolución en DM1, ausencia de retinopatía, cilindros eritrocitarios y caída abrupta de TFG descartan nefropatía diabética clásica y obligan a biopsia renal.",
                ),
                preg(
                    "Una paciente de 62 años con DM2, TFGe de 38 mL/min, RAC de 620 mg/g y potasio de 4.4 mEq/L ya recibe dosis máxima de irbesartán y dapagliflozina. ¿Qué fármaco aprobado por ensayos FIDELIO/FIGARO añade nefroprotección adicional bloqueando selectivamente el receptor de mineralocorticoides?",
                    [
                        "Finerenona, vigilando potasio sérico a las 4 semanas",
                        "Ciclofosfamida oral a dosis bajas",
                        "Combinar irbesartán con enalapril a dosis plenas",
                        "Prednisona 30 mg diarios",
                    ],
                    0,
                    "Finerenona reduce eventos renales y cardiovasculares sobre IECA/ARA-II en DM2 con albuminuria, TFGe >=25 mL/min y potasio normal; combinar IECA + ARA-II está contraindicado.",
                ),
                preg(
                    "Varón de 66 años acude con sinusitis sanguinolenta crónica, nódulos pulmonares cavitados, hemoptisis leve, creatinina que subió de 1.1 a 3.9 mg/dL en 10 días, acantocitos en orina, C3/C4 normales y anti-PR3 (c-ANCA) positivo. ¿Qué patrón esperas en la biopsia renal y qué esquema de inducción indicas?",
                    [
                        "Depósitos lineales de IgG; solo antibióticos de amplio espectro",
                        "Tinción full-house; hidroxicloroquina y azatioprina",
                        "Fibrillas rojo Congo positivas; colchicina diaria",
                        "Glomerulonefritis necrosante con semilunas pauciinmune; esteroides sistémicos + rituximab (o ciclofosfamida) considerando avacopán y plasmaféresis por Cr >3.4 mg/dL",
                    ],
                    3,
                    "El cuadro corresponde a granulomatosis con poliangitis (PR3/c-ANCA) con GNRP pauciinmune; requiere inducción urgente con esteroides + rituximab o ciclofosfamida (y plasmaféresis opcional en Cr >3.4 mg/dL o hemorragia alveolar grave).",
                ),
                preg(
                    "Un paciente de 64 años con macroglosia, hipotensión ortostática, miocardiopatía restrictiva con bajo voltaje en el ECG y proteinuria de 9.5 g/24 h es sometido a biopsia renal que muestra material acelular rojo Congo positivo con birrefringencia verde manzana. ¿Cuál es el paso diagnóstico esencial antes de iniciar quimioterapia?",
                    [
                        "Confirmar el subtipo de amiloide (cadenas ligeras AL frente a AA/ATTR) mediante inmunohistoquímica/inmunofluorescencia o espectrometría de masas y estudiar cadenas ligeras libres más médula ósea",
                        "Asumir amiloidosis AA e iniciar anti-TNF inmediatamente",
                        "Iniciar rituximab empírico sin estudiar cadenas ligeras",
                        "Suspender el estudio porque no existe tratamiento modificador para amiloidosis AL",
                    ],
                    0,
                    "La tipificación proteica del depósito amiloide es obligatoria antes de indicar Dara-CyBorD en AL, evitando errores terapéuticos por gammapatías incidentales.",
                ),
                preg(
                    "¿Cuál de las siguientes enfermedades se asocia clásicamente a amiloidosis renal secundaria tipo AA?",
                    [
                        "Mieloma múltiple con cadenas ligeras lambda",
                        "Artritis reumatoide grave de larga evolución mal controlada o fiebre mediterránea familiar",
                        "Nefropatía membranosa anti-PLA2R positiva",
                        "Diabetes mellitus tipo 2 de 5 años",
                    ],
                    1,
                    "La amiloidosis AA resulta del depósito de proteína amiloide A sérica producida por el hígado en respuesta a inflamación o infección crónica prolongada (AR, EII, bronquiectasias, FMF).",
                ),
                preg(
                    "Mujer de 57 años con hepatitis C crónica presenta púrpura palpable en piernas, neuropatía periférica, síndrome nefrítico, factor reumatoide positivo, C3 discretamente bajo y C4 indetectable. La biopsia reporta patrón membranoproliferativo con trombos hialinos intraluminales. ¿Cuál es el diagnóstico y pilares del manejo si existe deterioro renal agudo?",
                    [
                        "Nefropatía por IgA; solo losartán",
                        "Nefritis intersticial aguda; suspender antivirales",
                        "Glomerulonefritis crioglobulinémica mixta asociada a VHC; terapia inmunosupresora (esteroides + rituximab) combinada con antivirales de acción directa contra VHC",
                        "Enfermedad de cambios mínimos; prednisona sola",
                    ],
                    2,
                    "La crioglobulinemia mixta por VHC cursa con C4 muy bajo, FR positivo y GN membranoproliferativa; los casos graves exigen control inmunológico agudo (esteroides + rituximab) junto con erradicación del VHC mediante AAD.",
                ),
                preg(
                    "En una paciente joven con nefritis lúpica proliferativa clase IV que logró remisión completa tras 6 meses de inducción con micofenolato y esteroides y desea embarazarse el próximo año, ¿qué ajuste de mantenimiento es más seguro?",
                    [
                        "Mantener micofenolato de mofetilo durante todo el embarazo",
                        "Cambiar a ciclofosfamida oral mensual",
                        "Suspender hidroxicloroquina e inmunosupresión por completo",
                        "Rotar micofenolato a azatioprina al menos 3 meses antes de concebir manteniendo hidroxicloroquina y control estrecho de actividad lúpica",
                    ],
                    3,
                    "El micofenolato y la ciclofosfamida son teratógenos; azatioprina, hidroxicloroquina y dosis bajas de prednisona (o tacrolimus) son las opciones seguras para mantener remisión en el embarazo.",
                ),
            ],
            "caso": {
                "titulo": "Piso de Medicina Interna: Deterioro renal rápidamente progresivo con manifestaciones sistémicas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 63 años que ingresa por fatiga, febrícula de 3 semanas, artralgias, hemoptisis escasa en las últimas 24 horas y oliguria progresiva. Laboratorios: creatinina 4.1 mg/dL (basal de 0.9 mg/dL hace un mes), Hb 9.2 g/dL, plaquetas 310,000/uL, EGO con 3+ sangre, acantocitos abundantes, cilindros eritrocitarios y proteinuria 1.8 g/24 h. Radiografía de tórax con infiltrados alveolares bilaterales difusos sin cardiomegalia. ¿Cuál es tu acción inmediata prioritaria?",
                        "opciones": [
                            {
                                "t": "Reconocer un síndrome riñón-pulmón con GNRP, solicitar de urgencia ANCA (MPO y PR3), anti-MBG, ANA, anti-dsDNA, C3/C4 y crioglobulinas, coordinar biopsia renal urgente y, tras descartar infección evidente, iniciar pulsos de metilprednisolona IV sin esperar la biopsia",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Conducta de alto nivel: ante una GNRP con hemorragia alveolar sospechada, cada día de retraso en esteroides aumenta la probabilidad de esclerosis irreversible y fallo respiratorio.",
                            },
                            {
                                "t": "Indicar furosemida IV a dosis altas por supuesto edema pulmonar cardiogénico y esperar 7 días los resultados de laboratorio antes de considerar esteroides",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error peligroso: los cilindros eritrocitarios, la caída vertiginosa de TFG y la hemoptisis señalan síndrome riñón-pulmón inflamatorio; diferir tratamiento 7 días puede dejar al paciente en diálisis permanente.",
                            },
                            {
                                "t": "Iniciar anticoagulación plena con enoxaparina por sospecha de tromboembolia pulmonar",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Catastrófico: anticoagular una hemorragia alveolar difusa desencadena sangrado pulmonar masivo y la enoxaparina se acumula con Cr de 4.1 mg/dL.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Iniciaste metilprednisolona 500 mg IV diarios. A las 48 horas llegan resultados: MPO-ANCA (p-ANCA) altamente positivo, anti-MBG negativo, ANA negativos, C3 y C4 normales y cultivos negativos. La biopsia renal confirma glomerulonefritis necrosante con semilunas celulares en 65 % de los glomérulos e inmunofluorescencia pauciinmune. La creatinina subió a 4.6 mg/dL y requiere oxígeno suplementario a 4 L/min por hemorragia alveolar leve-moderada. ¿Qué esquema de inducción eliges?",
                        "opciones": [
                            {
                                "t": "Iniciar inducción con rituximab o ciclofosfamida (o combinación) junto con esquema glucocorticoideo reductor tipo PEXIVAS (valorando avacopán para ahorro esteroideo), considerar plasmaféresis por creatinina >3.4 mg/dL y añadir profilaxis contra Pneumocystis jirovecii con TMP-SMX ajustado a TFG",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo impecable según KDIGO 2024: cubriste la inducción citotóxica/anti-CD20, protegiste contra infección oportunista y aplicaste los criterios actualizados de plasmaféresis.",
                            },
                            {
                                "t": "Continuar únicamente con prednisona oral como monoterapia para evitar toxicidad por rituximab o ciclofosfamida",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Insuficiente: la monoterapia con esteroides en vasculitis ANCA con GNRP se asocia a tasas inaceptablemente altas de fracaso, recaída y mortalidad.",
                            },
                            {
                                "t": "Suspender toda inmunosupresión porque el 65 % de semilunas implica daño crónico irreversible",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error conceptual: las semilunas CELULARES representan inflamación activa potencialmente reversible, a diferencia de las semilunas fibrosas o la esclerosis difusa.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Cuatro meses después el paciente resolvió la hemorragia alveolar, su creatinina descendió y estabilizó en 1.8 mg/dL y el sedimento urinario ya no tiene hematuria ni cilindros eritrocitarios (remisión clínica completa). ¿Cuál es el plan de mantenimiento más apropiado?",
                        "opciones": [
                            {
                                "t": "Iniciar terapia de mantenimiento de primera línea con rituximab programado cada 6 meses (o azatioprina como alternativa) durante al menos 18–36 meses, continuar nefroprotección (IECA/ARA-II y control tensional) y vigilar inmunoglobulinas y riesgo infeccioso",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente continuidad asistencial: rituximab en mantenimiento supera a azatioprina en prevención de recaídas (ensayo MAINRITSAN) y reduce el daño renal acumulativo.",
                            },
                            {
                                "t": "Suspender toda medicación inmunosupresora de inmediato porque ya alcanzó remisión clínica",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Alto riesgo de recaída: suspender sin fase de mantenimiento en vasculitis ANCA provoca recaídas frecuentes que deterioran definitivamente la función renal.",
                            },
                            {
                                "t": "Mantener ciclofosfamida oral diaria durante los próximos 5 años",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Toxicidad inaceptable: la exposición prolongada a ciclofosfamida causa cistitis hemorrágica, cáncer vesical, infertilidad y neoplasias hematológicas.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manejo sobresaliente de vasculitis ANCA renal. Reconociste la urgencia del síndrome riñón-pulmón, interpretaste la biopsia pauciinmune con semilunas celulares, elegiste inducción actualizada KDIGO 2024 y aseguraste mantenimiento seguro.",
                    },
                },
            },
            "guias": [
                {"nombre": "KDIGO 2024 Clinical Practice Guideline for the Management of Lupus Nephritis", "anio": 2024, "url": "https://kdigo.org/guidelines/lupus-nephritis/"},
                {"nombre": "KDIGO 2024 Clinical Practice Guideline for the Management of ANCA-Associated Vasculitis", "anio": 2024, "url": "https://kdigo.org/guidelines/anca-vasculitis/"},
                {"nombre": "KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease", "anio": 2022, "url": "https://kdigo.org/guidelines/diabetes-ckd/"},
                {"nombre": "FLOW Trial — Effects of Semaglutide on Chronic Kidney Disease in Patients with Type 2 Diabetes (NEJM)", "anio": 2024, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2403347"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },

        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b4-tubulointersticiales-litiasis",
            "numero": 3,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Enfermedades tubulointersticiales y litiasis renal",
            "subtitulo": "Nefritis intersticial aguda, acidosis tubulares renales (tipos 1, 2 y 4), poliquistosis renal autosómica dominante y abordaje metabólico de nefrolitiasis",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "NIA inducida por fármacos, algoritmo diagnóstico de ATR tipos 1/2/4, criterios Pei-Ravine y clase Mayo en PQRAD, y prevención metabólica de litos",
            "preguntaInicial": "Una mujer de 41 años con síndrome de Sjögren presenta debilidad progresiva, potasio de 2.6 mEq/L, bicarbonato de 14 mEq/L, cloro de 114 mEq/L, brecha aniónica sérica de 10 mEq/L, pH urinario de 6.6, brecha aniónica urinaria positiva y nefrocalcinosis medular bilateral: ¿qué acidosis tubular renal explica el cuadro y cómo se distingue fisiopatológicamente de la ATR tipo 2 y tipo 4?",
            "resumen": {
                "intro": "Las enfermedades tubulointersticiales y la nefrolitiasis recurrente representan un reto cotidiano en consulta y hospitalización de Medicina Interna porque rara vez debutan con proteinuria masiva o hematuria dismórfica, por lo que suelen pasar inadvertidas hasta generar daño irreversible. Para el residente de segundo año, reconocer tempranamente una nefritis intersticial aguda por fármacos, diferenciar con precisión las acidosis tubulares renales mediante potasio, pH y brecha aniónica urinaria, estratificar la progresión de la poliquistosis renal autosómica dominante y prescribir prevención metabólica racional en nefrolitiasis evita diálisis prematura y recurrencias prevenibles.",
                "secciones": [
                    {
                        "titulo": "Nefritis intersticial aguda (NIA): etiologías farmacológicas, diagnóstico clínico y manejo",
                        "rotulos": [
                            "Fármacos desencadenantes clásicos y contemporáneos",
                            "Presentación clínica y baja sensibilidad de la tríada",
                            "Sedimento urinario, eosinofiluria y papel de la biopsia",
                            "Suspensión inmediata y cuándo iniciar esteroides",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-tubulo-litiasis",
                            "Esquema clínico integrado de nefritis intersticial aguda por fármacos, acidosis tubulares renales, poliquistosis y nefrolitiasis.",
                        ),
                        "puntos": [
                            "La nefritis intersticial aguda (NIA) es una lesión renal aguda inflamatoria del intersticio y túbulos causada en más del 70 % de los casos por reacciones de hipersensibilidad tipo IV a fármacos: destacan betalactámicos (penicilinas, cefalosporinas), sulfonamidas, rifampicina, fluoroquinolonas, AINEs (que pueden coexistir con enfermedad de cambios mínimos), inhibidores de bomba de protones e inhibidores de puntos de control inmunitario (anti-PD-1/PD-L1 y anti-CTLA-4); menos frecuentemente obedece a infecciones o enfermedades sistémicas como sarcoidosis, síndrome de Sjögren, enfermedad por IgG4 y síndrome TINU.",
                            "El diagnóstico exige alta sospecha clínica porque la tríada clásica de fiebre, exantema maculopapular y eosinofilia periférica aparece completa en menos del 10–15 % de los pacientes; habitualmente cursa con elevación subaguda no oligúrica de creatinina entre 7 y 14 días tras iniciar un antibiótico, o semanas a meses después de comenzar un inhibidor de bomba de protones o inmunoterapia oncológica, acompañada de proteinuria tubular leve (<1–2 g/día).",
                            "En el sedimento urinario predominan piuria estéril (leucocituria con urocultivo negativo), cilindros leucocitarios y hematuria leve no dismórfica; la eosinofiluria posee baja sensibilidad (~30 %) y especificidad (~68 %), pues aparece también en embolia por colesterol, pielonefritis o prostatitis. La biopsia renal confirma infiltrado linfohistiocitario y eosinofílico con tubulitis cuando persiste duda diagnóstica o falta recuperación tras suspender el fármaco.",
                            "La intervención más decisiva es identificar y suspender de inmediato todo fármaco potencialmente culpable (antibióticos recientes, AINEs de venta libre, IBP o inmunoterapia). Si la función renal no muestra tendencia clara a descender en 3 a 7 días tras el retiro, o desde el inicio en NIA grave o inducida por inhibidores de checkpoint, se inicia prednisona (0.5–1 mg/kg/día por 2–4 semanas con descenso gradual) para frenar la progresión hacia fibrosis intersticial irreversible.",
                        ],
                    },
                    {
                        "titulo": "Acidosis tubulares renales (ATR tipos 1, 2 y 4): fisiopatología y diagnóstico paso a paso",
                        "rotulos": [
                            "Confirmación de acidosis hiperclorémica y brecha urinaria",
                            "ATR tipo 1 (distal): defecto de secreción de H+ y litiasis",
                            "ATR tipo 2 (proximal): fuga de bicarbonato y Fanconi",
                            "ATR tipo 4 (hipoaldosteronismo): hiperkalemia en DM/ERC",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-tubulo-atr-litiasis",
                            "Segmentos de la nefrona afectados en acidosis tubulares renales tipos 1, 2 y 4, con perfil de potasio sérico, pH urinario y nefrocalcinosis.",
                        ),
                        "puntos": [
                            "Las acidosis tubulares renales cursan con acidosis metabólica hiperclorémica de brecha aniónica sérica normal (8–12 mEq/L) desproporcionada a la TFG. Para diferenciarlas de diarrea, calcula la brecha aniónica urinaria (BAU = Na+u + K+u − Cl−u): en diarrea la amoniuria intacta vuelve la BAU negativa (<0), mientras en ATR tipos 1 y 4 falla la excreción de NH4+ y la BAU es positiva (>0).",
                            "La ATR tipo 1 (distal) se debe a fallo de secreción de H+ en células intercaladas alfa; cursa con acidosis severa (HCO3− <10–15 mEq/L), hipokalemia, pH urinario persistentemente >5.5, hipercalciuria e hipocitraturia con nefrocalcinosis y litos de fosfato cálcico. En adultos busca Sjögren, lupus, anfotericina B, litio u obstrucción; se trata con citrato de potasio (1–2 mEq/kg/día), reponiendo primero el K+ si es grave.",
                            "La ATR tipo 2 (proximal) refleja falla en la reabsorción proximal de bicarbonato con acidosis moderada (HCO3− 14–18 mEq/L), hipokalemia y pH urinario <5.5 en estado estable (alcalino al cargar bicarbonato). En adultos integra casi siempre un síndrome de Fanconi (glucosuria normoglucémica, fosfaturia, aminoaciduria y uricosuria) por mieloma múltiple, tenofovir (TDF), ifosfamida o acetazolamida; requiere álcali en dosis altas, K+ y fosfato.",
                            "La ATR tipo 4 es la más frecuente en Medicina Interna y la ÚNICA con HIPERKALEMIA; obedece a hipoaldosteronismo hiporreninémico (DM, nefropatía intersticial) o resistencia a aldosterona por fármacos (IECA, ARA-II, espironolactona, TMP-SMX, CNI, AINEs, heparina). La hiperkalemia inhibe la amoniogénesis manteniendo pH urinario <5.5 con BAU positiva; se trata retirando ofensores, dieta baja en K+, diuréticos de asa/tiazidas o quelantes modernos (SZC/patirómer).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años con DM2 y ERC G3b (TFGe 36 mL/min) en lisinopril y trimetoprim-sulfametoxazol presenta K+ 5.9 mEq/L, HCO3− 17 mEq/L, Cl− 113 mEq/L, AG sérica 10 mEq/L, pH urinario 5.2 y BAU positiva (+24). ¿Qué tipo de ATR presenta y cuál es el primer paso terapéutico?",
                            "respuesta": "Presenta ATR tipo 4 (acidosis hiperclorémica con hiperkalemia y pH urinario <5.5) precipitada por nefropatía diabética, IECA y TMP-SMX (que bloquea canales ENaC como amilorida); el primer paso es suspender TMP-SMX, evaluar ECG y corregir la hiperkalemia.",
                        },
                    },
                    {
                        "titulo": "Enfermedad renal poliquística autosómica dominante (PQRAD): diagnóstico, estratificación y tolvaptán",
                        "rotulos": [
                            "Genética PKD1/PKD2 y criterios ecográficos de Pei-Ravine",
                            "Complicaciones renales y extrarrenales críticas",
                            "Clasificación de imagen Mayo y control hemodinámico",
                            "Indicaciones y vigilancia de seguridad de tolvaptán",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-tubulo-litiasis",
                            "Criterios diagnósticos Pei-Ravine, tamizaje selectivo de aneurismas intracraneales y criterios de uso de tolvaptán en PQRAD.",
                        ),
                        "puntos": [
                            "La poliquistosis renal autosómica dominante (PQRAD) es la nefropatía hereditaria más común (5–10 % de diálisis): ~78 % por mutación PKD1 (progresión rápida, ERT hacia 55–58 años) y ~15 % por PKD2 (curso lento hacia ~75 años). Con antecedente familiar, el diagnóstico ecográfico aplica los criterios de Pei-Ravine: >=3 quistes totales entre 15–39 años, >=2 por riñón entre 40–59 años y >=4 por riñón en >=60 años.",
                            "Renalmente cursa con HTA temprana por activación del SRAA, dolor por hemorragia o infección quística (tratar con antibióticos lipofílicos como fluoroquinolonas o TMP-SMX, evitando aminoglucósidos), hematuria y litiasis. Extrarrenalmente destacan quistes hepáticos (80 %), prolapso mitral, diverticulosis y aneurismas intracraneales (~8–12 %); la angiorresonancia cerebral se solicita ante historia familiar/personal de aneurisma o HSA, síntomas neurológicos o profesiones de alto riesgo.",
                            "El pronóstico se estratifica por volumen renal ajustado a talla (htTKV) según la clasificación de imagen de Mayo (1C–1E identifican progresores rápidos). Según KDIGO 2025 y HALT-PKD, el manejo base incluye control estricto de TA (<110/75 mmHg en adultos 18–49 años con TFGe >60 mL/min) con IECA/ARA-II, sodio <2 g/día, alta ingesta hídrica (~2.5–3 L/día para suprimir vasopresina) y evitar AINEs.",
                            "Tolvaptán, antagonista del receptor V2 de vasopresina, frena el crecimiento quístico y la caída de TFGe (TEMPO 3:4 y REPRISE); se indica en adultos con progresión rápida (clases Mayo 1C–1E o descenso de TFGe >=3 mL/min/año). Por su riesgo de hepatotoxicidad idiosincrásica (~4–5 %) y acuaresis intensa, exige vigilancia mensual de transaminasas y bilirrubinas durante 18 meses y luego trimestral.",
                        ],
                    },
                    {
                        "titulo": "Nefropatía tubulointersticial crónica, toxicidad por analgésicos, litio y nefropatía por cristales",
                        "rotulos": [
                            "Fenotipo de daño tubulointersticial crónico",
                            "Nefropatía por analgésicos, litio y ácido aristolóquico",
                            "Nefropatía aguda por fosfato y por oxalato",
                            "Nefropatía por ácido úrico y cilindros en mieloma",
                        ],
                        "puntos": [
                            "La nefropatía tubulointersticial crónica se distingue de las glomerulopatías por cursar con proteinuria tubular leve (<1–1.5 g/24 h de proteínas de bajo peso molecular como beta-2 microglobulina más que albúmina), sedimento blando con piuria discreta, poliuria y nicturia tempranas por pérdida de capacidad concentradora urinaria, acidosis metabólica hiperclorémica y riñones pequeños con contornos irregulares o calcificaciones papilares en estudios de imagen.",
                            "El consumo crónico acumulado de analgésicos combinados (AINEs con cafeína o acetaminofén) provoca necrosis papilar renal (dolor cólico, hematuria macroscópica y cavidades caliciales en urotomografía) y eleva el riesgo de carcinoma urotelial. Por su parte, el litio crónico induce diabetes insípida nefrogénica por resistencia a vasopresina (tratable con amilorida) y microquistes corticales, mientras las hierbas con ácido aristolóquico causan fibrosis intersticial rápidamente progresiva y alto riesgo oncológico urotelial.",
                            "Entre las nefropatías por depósito intratubular de cristales destacan la nefropatía aguda por fosfato (tras preparaciones intestinales con fosfato sódico en adultos mayores o ERC) y la nefropatía por oxalato secundaria a hiperoxaluria entérica en cirugía bariátrica malabsortiva (bypass gástrico), enfermedad inflamatoria intestinal o megadosis de vitamina C, donde los ácidos grasos libres secuestran el calcio intestinal aumentando la absorción colónica de oxalato.",
                            "En hematooncología, el riñón del mieloma (nefropatía por cilindros de cadenas ligeras libres monoclonales >500 mg/L precipitadas con proteína de Tamm-Horsfall en túbulos distales) ocasiona LRA oligúrica con tira reactiva negativa para albúmina pero proteinuria cuantitativa elevada; igualmente, el síndrome de lisis tumoral precipita cristales de ácido úrico y fosfato cálcico, previniéndose con hidratación intensa y alopurinol o rasburicasa en alto riesgo.",
                        ],
                    },
                    {
                        "titulo": "Estudio metabólico de la nefrolitiasis y prevención dirigida de cálculos de calcio",
                        "rotulos": [
                            "Indicaciones de estudio metabólico en orina de 24 h",
                            "Hipercalciuria, sal y el mito de restringir calcio",
                            "Hipocitraturia e hiperoxaluria: terapia dirigida",
                            "Diferenciación entre oxalato y fosfato de calcio",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-tubulo-atr-litiasis",
                            "Fisiopatología y algoritmos de prevención metabólica de cálculos de oxalato de calcio, fosfato de calcio, ácido úrico y estruvita.",
                        ),
                        "puntos": [
                            "Los cálculos de calcio (oxalato ~75–80 % y fosfato ~5–10 %) dominan la nefrolitiasis; un primer lito no complicado requiere química (calcio, fósforo, ácido úrico, bicarbonato, PTH si hipercalcemia), EGO y análisis del cálculo, mientras las guías AUA/EAU indican estudio metabólico con dos orinas de 24 horas (volumen, pH, calcio, oxalato, citrato, ácido úrico, sodio) en formadores recurrentes, riñón único, cálculos múltiples o nefrocalcinosis.",
                            "La medida universal más eficaz es lograr un volumen urinario >=2.5 L/día. En litos de oxalato cálcico con hipercalciuria NUNCA restrinjas el calcio dietético normal (1,000–1,200 mg/día con alimentos), porque liga oxalato intestinal y reducirlo empeora la litiasis y desmineraliza el hueso; en cambio, restringe sodio (<2.3 g/día) y proteínas animales y añade diuréticos tiazídicos (clortalidona, indapamida o hidroclorotiazida).",
                            "El citrato urinario inhibe la cristalización cálcica; ante hipocitraturia (<320 mg/día), diarrea crónica o ATR distal, el citrato de potasio es el tratamiento de elección (además repone K+ con tiazidas). En hiperoxaluria se moderan alimentos ricos en oxalato (espinacas, almendras, chocolate negro) y se administra calcio con las comidas para quelarlo en el intestino.",
                            "Los cálculos predominantes de fosfato de calcio (hidroxiapatita/brushita) cristalizan en orina alcalina (pH >6.2–6.5); obligan a descartar ATR tipo 1 e hiperparatiroidismo primario, vigilando que el citrato de potasio no eleve en exceso el pH urinario (>6.5–7.0).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 44 años con tres episodios de cálculos de oxalato de calcio en dos años trae orina de 24 h con volumen de 1.3 L, calcio 340 mg/d, sodio 230 mEq/d, citrato 180 mg/d y calcio sérico normal. El paciente dejó todos los lácteos por consejo de un conocido. ¿Qué errores debes corregir y qué fármacos están indicados?",
                            "respuesta": "Debe restablecer calcio dietético normal (1,000–1,200 mg/día con comidas) porque restringirlo eleva la absorción de oxalato y empeora la litiasis; además indicar hidratación para diuresis >=2.5 L/día, restricción de sodio (<2 g/día), un diurético tiazídico (hipercalciuria) y citrato de potasio (hipocitraturia).",
                        },
                    },
                    {
                        "titulo": "Litiasis de ácido úrico, estruvita y cistina, y manejo agudo del cólico nefrítico",
                        "rotulos": [
                            "Ácido úrico: radiolucidez y alcalinización urinaria",
                            "Estruvita: bacterias productoras de ureasa y erradicación",
                            "Cistina: defecto genético, cristales hexagonales y prevención",
                            "Manejo agudo, terapia expulsiva y urgencias urológicas",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-tubulo-litiasis",
                            "Diferenciación radiológica y manejo específico de cálculos de ácido úrico, estruvita y cistina junto a banderas rojas de obstrucción infectada.",
                        ),
                        "puntos": [
                            "Los cálculos de ácido úrico (~8–10 %) son radiolúcidos en radiografía (visibles en TC sin contraste) y se asocian a DM2, obesidad, gota y diarrea crónica; su causa principal es la orina ácida (pH <5.5). La terapia de primera línea —incluso capaz de disolver litos— es alcalinizar la orina con citrato de potasio (meta pH 6.5–7.0), reservando alopurinol si hay hiperuricosuria marcada (>800 mg/día) o gota.",
                            "Los cálculos de estruvita (fosfato amónico magnésico) forman litos coraliformes exclusivamente en infecciones por gérmenes productores de ureasa (Proteus mirabilis, Klebsiella, Pseudomonas, Ureaplasma) con pH urinario >7.5–8.0; como los antibióticos no esterilizan el núcleo litiásico, requieren extracción urológica completa más antibiótico dirigido.",
                            "La cistinuria autosómica recesiva impide reabsorber aminoácidos dibásicos causando litiasis juvenil recurrente con cristales hexagonales patognomónicos; exige hiperhidratación (diuresis >3–4 L/día), alcalinización (pH >7.0–7.5), restricción de sodio y quelantes tiólicos como tiopronina en refractarios.",
                            "En el cólico renal agudo, la TC helicoidal de baja dosis sin contraste es estándar (ultrasonido en embarazo) y los AINEs son analgésicos de primera línea si la TFG lo permite; en litos ureterales distales de 5–10 mm no complicados puede usarse tamsulosina. Toda obstrucción litiásica con fiebre/sepsis, anuria o riñón único obstruido exige derivación urinaria urgente inmediata (catéter doble J o nefrostomía) y antibióticos IV.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferenciación operativa de acidosis tubulares renales y tipos de litiasis renal",
                    "columnas": ["Entidad", "K+ sérico / pH urinario", "Claves diagnósticas", "Tratamiento principal"],
                    "filas": [
                        ["ATR tipo 1 (distal)", "Hipokalemia / pH U >5.5", "BAU+, Sjögren/LES, nefrocalcinosis y litos fosfato Ca", "Citrato de potasio 1–2 mEq/kg/d (reponer K+ primero)"],
                        ["ATR tipo 2 (proximal)", "Hipokalemia / pH U <5.5 estable", "Síndrome de Fanconi, mieloma múltiple, TDF", "Álcali en dosis altas + potasio y fosfato; tratar causa"],
                        ["ATR tipo 4", "HIPERKALEMIA / pH U <5.5", "BAU+, DM/ERC, IECA/ARA, TMP-SMX, AINEs", "Corregir hiperkalemia (retirar ofensor, asa/quelantes)"],
                        ["Lito oxalato de Ca", "K+ normal / pH U variable", "Radiopaco; hipercalciuria, hipocitraturia, hiperoxaluria", "Agua >=2.5 L/d, baja sal, Ca dietético normal, tiazida/citrato K+"],
                        ["Lito ácido úrico", "K+ normal / pH U <5.5", "Radiolúcido en Rx (visible en TC); DM2, gota, obesidad", "Alcalinizar orina (citrato K+, meta pH 6.5–7.0)"],
                        ["Lito estruvita", "K+ normal / pH U >7.5–8.0", "Coraliforme; infección por Proteus/Klebsiella (ureasa+)", "Extracción urológica completa + antibiótico dirigido"],
                    ],
                },
                "banderas_rojas": [
                    "Restringir el calcio dietético en pacientes con cálculos de oxalato de calcio: eleva paradójicamente la absorción intestinal de oxalato, empeora la recurrencia litiásica y favorece osteoporosis.",
                    "Esperar la tríada clásica de fiebre, rash y eosinofilia (<15 %) o confiar en la eosinofiluria para diagnosticar una nefritis intersticial aguda, retrasando la suspensión del fármaco causal.",
                    "Demorar la descompresión urinaria urgente (catéter doble J o nefrostomía) en una litiasis obstructiva con fiebre o sepsis urinaria: la pionefrosis evoluciona rápidamente a choque séptico letal.",
                    "Administrar tolvaptán en PQRAD sin vigilar mensualmente enzimas hepáticas durante los primeros 18 meses o prescribir aminoglucósidos en infección quística renal.",
                ],
                "perlas": [
                    "En acidosis metabólica hiperclorémica, una brecha aniónica urinaria negativa señala pérdida gastrointestinal (diarrea) con excreción intacta de NH4+, mientras una BAU positiva confirma defecto renal de acidificación.",
                    "La ATR tipo 4 es la única acidosis tubular renal que cursa con hiperkalemia; suele precipitarse en diabéticos con ERC por IECA/ARA-II, AINEs, espironolactona o TMP-SMX.",
                    "La tríada de fiebre, rash y eosinofilia aparece en menos del 15 % de las nefritis intersticiales agudas; revisar IBP, antibióticos, AINEs e inhibidores de checkpoint es obligatorio ante LRA con piuria estéril.",
                    "En cálculos de ácido úrico la terapia de primera línea es alcalinizar la orina con citrato de potasio (meta pH 6.5–7.0), NO iniciar alopurinol empírico de entrada.",
                    "En PQRAD, los antibióticos de elección para infección quística son fluoroquinolonas o TMP-SMX por su alta penetración lipofílica en quistes, y el tamizaje de aneurismas intracraneales es selectivo (no universal).",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al tercer tema del Bloque 4 de Medicina Interna R2: enfermedades tubulointersticiales y litiasis renal. Aprenderemos a diagnosticar la nefritis intersticial aguda sin depender de signos poco sensibles, descifrar las acidosis tubulares renales con química básica, manejar la poliquistosis renal con criterios modernos y diseñar prevención metabólica efectiva contra la nefrolitiasis.",
                "puentes": [
                    "Empezaremos con la nefritis intersticial aguda, sus principales fármacos inductores, el valor real del sedimento y el momento óptimo para indicar esteroides.",
                    "A continuación resolveremos las acidosis tubulares renales tipos 1, 2 y 4 paso a paso a partir del potasio sérico, el pH urinario y la brecha aniónica urinaria.",
                    "Después abordaremos la enfermedad renal poliquística autosómica dominante, integrando los criterios Pei-Ravine, la clasificación Mayo y la terapia con tolvaptán.",
                    "Revisaremos luego las nefropatías tubulointersticiales crónicas y por depósito intratubular de cristales y cadenas ligeras.",
                    "Pasaremos al estudio metabólico de la nefrolitiasis y a las intervenciones con mayor evidencia para prevenir cálculos de calcio sin cometer el error de restringir calcio dietético.",
                    "Y cerraremos con los cálculos de ácido úrico, estruvita y cistina, además de las urgencias obstructivas del cólico nefrítico.",
                ],
                "cierre": "Cuando integras una revisión farmacológica minuciosa, el cálculo de la brecha aniónica urinaria, la estratificación por imagen en poliquistosis y la fisiología de la cristalización urinaria, transformas patologías tubulares complejas en decisiones clínicas claras y preventivas.",
            },
            "tarjetas": [
                card("¿Qué grupo de fármacos contemporáneos se ha convertido en causa creciente de nefritis intersticial aguda además de betalactámicos, AINEs e IBP?", "Los inhibidores de puntos de control inmunitario (anti-PD-1/PD-L1 y anti-CTLA-4), que suelen requerir suspensión del fármaco e inicio de corticosteroides."),
                card("¿Por qué no debe confiarse en la eosinofiluria ni en la tríada clásica para descartar nefritis intersticial aguda?", "Porque la tríada fiebre/rash/eosinofilia aparece en <15 % de los casos y la eosinofiluria tiene baja sensibilidad (~30 %) y especificidad (~68 %)."),
                card("¿Cómo distingue la brecha aniónica urinaria (Na+u + K+u − Cl−u) entre diarrea y acidosis tubular renal en una acidosis hiperclorémica?", "En diarrea la excreción renal de amonio está intacta y la BAU es negativa (<0); en ATR tipo 1 y tipo 4 la amoniuria falla y la BAU resulta positiva (>0)."),
                card("¿Qué hallazgos clínicos y bioquímicos definen la acidosis tubular renal tipo 1 (distal)?", "Acidosis hiperclorémica frecuentemente grave, hipokalemia, pH urinario persistentemente >5.5, BAU positiva, hipocitraturia, hipercalciuria y nefrocalcinosis/litiasis (asociada a Sjögren o LES)."),
                card("¿Qué síndrome tubular acompaña clásicamente a la ATR tipo 2 (proximal) en adultos y qué causas obligatorias debes descartar?", "El síndrome de Fanconi (glucosuria normoglucémica, fosfaturia, aminoaciduria y uricosuria); descartar mieloma múltiple (cadenas ligeras) y toxicidad por tenofovir (TDF)."),
                card("¿Cuál es la única acidosis tubular renal que cursa con hiperkalemia y cuáles son sus desencadenantes clásicos?", "La ATR tipo 4 (hipoaldosteronismo hiporreninémico o resistencia a aldosterona), típica de DM/ERC precipitada por IECA/ARA-II, espironolactona, AINEs o TMP-SMX."),
                card("¿Qué diferencia pronóstica existe entre mutaciones PKD1 y PKD2 en la poliquistosis renal autosómica dominante?", "PKD1 (~78 %) progresa más rápido a enfermedad renal terminal (edad promedio 55–58 años), mientras PKD2 (~15 %) tiene curso más lento (~75 años)."),
                card("¿Qué indicaciones y vigilancia obligatoria exige el uso de tolvaptán en PQRAD?", "Indicado en progresores rápidos (clases Mayo 1C–1E o caída acelerada de TFGe); exige monitoreo mensual de pruebas hepáticas durante los primeros 18 meses por riesgo de hepatotoxicidad."),
                card("¿Cuándo se indica tamizaje de aneurismas intracraneales por angiorresonancia en pacientes con PQRAD?", "En pacientes con antecedente familiar o personal de aneurisma/hemorragia subaracnoidea, síntomas neurológicos sospechosos o profesiones de alto riesgo (no es universal en asintomáticos sin historia)."),
                card("¿Por qué está contraindicado restringir el calcio dietético normal en pacientes con cálculos recurrentes de oxalato de calcio?", "Porque el calcio dietético liga el oxalato en el intestino; restringirlo aumenta la absorción entérica de oxalato, incrementando la recurrencia de litos y la pérdida ósea."),
                card("¿Cuál es el pilar terapéutico de primera línea para prevenir y disolver cálculos de ácido úrico?", "Alcalinizar la orina con citrato de potasio hasta lograr un pH urinario sostenido de 6.5 a 7.0, acompañado de hidratación para diuresis >=2.5 L/día."),
                card("¿Qué gérmenes causan los cálculos coraliformes de estruvita y por qué no bastan los antibióticos solos?", "Bacterias productoras de ureasa (Proteus mirabilis, Klebsiella, Pseudomonas) que elevan el pH urinario >7.5; requieren extracción urológica completa porque las bacterias persisten dentro del lito."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 68 años tratado por neumonía adquirida en la comunidad con ceftriaxona hace 10 días presenta elevación de creatinina de 1.0 a 2.9 mg/dL, sin fiebre ni exantema. La orina muestra 45 leucocitos/campo, cilindros leucocitarios, proteinuria 0.8 g/24 h y urocultivo negativo. ¿Cuál es el diagnóstico más probable y la primera conducta?",
                    [
                        "Nefritis intersticial aguda inducida por betalactámicos; suspender el antibiótico sospechoso y vigilar función renal para iniciar prednisona si no mejora en 3–7 días",
                        "Descartar NIA porque no presenta fiebre, rash ni eosinofiluria",
                        "Necrosis tubular aguda isquémica pura; continuar ceftriaxona y administrar bolo de albúmina",
                        "Glomerulonefritis postestreptocócica; iniciar ciclofosfamida IV",
                    ],
                    0,
                    "La NIA por fármacos suele cursar sin la tríada clásica (<15 %); la piuria estéril con cilindros leucocitarios tras betalactámicos obliga a suspender el agente de inmediato y valorar esteroides ante falta de recuperación.",
                ),
                preg(
                    "Una mujer de 39 años con xerostomía, xeroftalmía y anti-Ro positivo consulta por calambres musculares y cólicos renales repetidos. Laboratorios: Na+ 139, K+ 2.7, Cl− 115, HCO3− 13 mEq/L, pH arterial 7.26, pH urinario 6.7, BAU +22 y nefrocalcinosis medular. ¿Cuál es el diagnóstico y tratamiento de elección?",
                    [
                        "ATR tipo 4; iniciar fludrocortisona y suspender potasio",
                        "ATR tipo 1 (distal) secundaria a síndrome de Sjögren; reponer potasio e iniciar terapia alcalinizante con citrato de potasio",
                        "ATR tipo 2 (proximal); iniciar acetazolamida",
                        "Acidosis metabólica por diarrea oculta; solo loperamida",
                    ],
                    1,
                    "La acidosis hiperclorémica con hipokalemia, pH urinario >5.5, BAU positiva y nefrocalcinosis en síndrome de Sjögren define ATR tipo 1 (distal), tratada con citrato de potasio tras corregir la hipokalemia grave.",
                ),
                preg(
                    "Un varón de 51 años con VIH tratado con tenofovir disoproxil fumarato (TDF) presenta creatinina 1.5 mg/dL, K+ 3.1 mEq/L, fósforo 1.8 mg/dL, ácido úrico 2.1 mg/dL, HCO3− 16 mEq/L, glucemia sérica 92 mg/dL y EGO con glucosuria 3+ y proteinuria tubular. ¿Qué trastorno renal padece?",
                    [
                        "ATR tipo 4 por hipoaldosteronismo",
                        "Nefropatía membranosa asociada a VIH",
                        "Síndrome de Fanconi con ATR tipo 2 (proximal) por toxicidad tubular de tenofovir (TDF), requiriendo cambio a un régimen sin TDF (p. ej. TAF) y reposición electrolítica",
                        "Glomeruloesclerosis focal y segmentaria colapsante",
                    ],
                    2,
                    "Glucosuria con normoglucemia, hipofosfatemia, hipouricemia, hipokalemia y acidosis hiperclorémica definen síndrome de Fanconi con ATR tipo 2, complicación tubular clásica de tenofovir disoproxil fumarato.",
                ),
                preg(
                    "Un paciente de 66 años con DM2 y ERC G3b toma losartán y acaba de iniciar trimetoprim-sulfametoxazol por celulitis; acude asintomático con K+ 6.0 mEq/L, Cl− 114 mEq/L, HCO3− 17 mEq/L, AG sérica 9 mEq/L, pH urinario 5.1 y BAU +19. ¿Cuál es el diagnóstico fisiopatológico?",
                    [
                        "ATR tipo 1 distal por hipercalciuria",
                        "Acidosis láctica por metformina",
                        "Síndrome de Bartter del adulto",
                        "ATR tipo 4 exacerbada por bloqueo de canales ENaC por trimetoprim sobre un hipoaldosteronismo hiporreninémico diabético",
                    ],
                    3,
                    "La combinación de acidosis hiperclorémica con hiperkalemia, pH urinario <5.5 y BAU positiva en un diabético expuesto a ARA-II y TMP-SMX corresponde a ATR tipo 4.",
                ),
                preg(
                    "Un varón de 36 años con padre trasplantado por PQRAD presenta 4 quistes bilaterales en ultrasonido, TFGe 78 mL/min, TA 142/92 mmHg y resonancia que lo clasifica en clase Mayo 1D (progresor rápido). Niega historia familiar de aneurismas o hemorragia cerebral. ¿Qué esquema cumple KDIGO 2025?",
                    [
                        "IECA o ARA-II buscando meta estricta de TA (<110/75 mmHg), restricción de sodio, alta ingesta hídrica y valoración de tolvaptán con vigilancia hepática mensual durante 18 meses",
                        "Restricción estricta de líquidos a <1 L/día para deshidratar los quistes",
                        "Angiorresonancia cerebral urgente cada año aunque no existan factores de riesgo ni antecedentes familiares",
                        "Iniciar diurético de asa como monoterapia y AINEs diarios para el dolor lumbar",
                    ],
                    0,
                    "En PQRAD joven con clase Mayo 1D, KDIGO 2025 recomienda bloqueo SRAA con meta estricta de TA, hidratación abundante, restricción de sodio y tolvaptán con monitoreo mensual de transaminasas.",
                ),
                preg(
                    "Una mujer de 48 años con cálculos recurrentes de oxalato de calcio tiene orina de 24 horas con volumen 1.4 L, calcio 330 mg/día, sodio 215 mEq/día, citrato 210 mg/día y calcio sérico normal. ¿Cuál es la intervención preventiva MÁS eficaz y basada en evidencia?",
                    [
                        "Eliminar completamente lácteos y alimentos con calcio de la dieta",
                        "Aumentar ingesta hídrica (meta diuresis >=2.5 L/día), restringir sodio (<2.3 g/día), mantener calcio dietético normal e iniciar un diurético tiazídico más citrato de potasio",
                        "Iniciar alopurinol 300 mg/día como única medida",
                        "Administrar vitamina C 2 g/día para acidificar la orina",
                    ],
                    1,
                    "Mantener calcio dietético normal junto con alta hidratación, restricción de sodio, tiazidas (para hipercalciuria) y citrato de potasio (para hipocitraturia) reduce drásticamente la recurrencia; la vitamina C aumenta el oxalato urinario.",
                ),
                preg(
                    "Un paciente de 55 años con obesidad y diabetes tipo 2 elimina un cálculo radiolúcido en la radiografía simple pero claramente visible en TC sin contraste; su orina de 24 horas muestra pH de 5.0 y ácido úrico normal. ¿Cuál es el tratamiento médico de primera línea?",
                    [
                        "Hidroclorotiazida 50 mg/día",
                        "Restricción total de calcio y acidificación con cloruro de amonio",
                        "Alcalinización urinaria con citrato de potasio hasta alcanzar pH urinario de 6.5 a 7.0 junto con hidratación abundante",
                        "Antibioticoterapia prolongada contra Proteus mirabilis",
                    ],
                    2,
                    "Los cálculos de ácido úrico se forman principalmente por orina ácida (pH <5.5); alcalinizar la orina con citrato de potasio a pH 6.5–7.0 previene recurrencias e incluso logra quimiolisis.",
                ),
                preg(
                    "Una mujer de 59 años con DM2 acude a urgencias con dolor en flanco derecho intenso, fiebre de 39.2 °C, escalofríos, TA 88/54 mmHg, leucocitos 19,400/uL y TC sin contraste que demuestra un cálculo de 8 mm impactado en uréter proximal derecho con hidronefrosis moderada. ¿Cuál es la conducta prioritaria inmediata?",
                    [
                        "Iniciar tamsulosina oral y enviar a domicilio con ciprofloxacino",
                        "Programar litotricia extracorpórea ambulatoria en 2 semanas",
                        "Administrar únicamente ketorolaco IV y observar 24 horas si expulsa el lito",
                        "Reanimación con líquidos, hemocultivos/urocultivo, antibióticos IV de amplio espectro y derivación urinaria urgente inmediata (catéter doble J o nefrostomía percutánea)",
                    ],
                    3,
                    "La litiasis ureteral obstructiva con fiebre/sepsis es una emergencia urológica absoluta que requiere descompresión inmediata de la vía urinaria además de reanimación y antibióticos IV.",
                ),
            ],
            "caso": {
                "titulo": "Consulta de Medicina Interna: Acidosis hiperclorémica, debilidad y nefrocalcinosis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 43 años con antecedente de sequedad ocular y bucal de 3 años que acude por debilidad progresiva en extremidades y antecedente de dos cólicos renales en el último año. Exploración sin edema ni diarrea. Laboratorios: Na+ 140 mEq/L, K+ 2.5 mEq/L, Cl− 116 mEq/L, HCO3− 14 mEq/L, creatinina 1.1 mg/dL, glucosa 88 mg/dL, calcio 9.4 mg/dL. EGO: pH urinario 6.8, sin glucosa ni cilindros hemáticos. Electrolitos urinarios: Na+ 42, K+ 28, Cl− 46 mEq/L. ¿Cuál es tu interpretación diagnóstica inicial?",
                        "opciones": [
                            {
                                "t": "Acidosis metabólica con brecha aniónica sérica normal (AG = 10) y brecha aniónica urinaria positiva (+24) acompañada de hipokalemia y pH urinario >5.5: diagnóstico de ATR tipo 1 (distal), probablemente secundaria a síndrome de Sjögren",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente deducción fisiopatológica: la BAU positiva (+24) descartó pérdida extrarrenal y el pH urinario persistentemente >5.5 con hipokalemia selló el diagnóstico de ATR distal.",
                            },
                            {
                                "t": "Acidosis metabólica por diarrea crónica oculta debido a que la brecha aniónica urinaria es positiva",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error de signo: en la diarrea el riñón excreta abundante NH4+ (acompañado de Cl−), haciendo la BAU NEGATIVA; una BAU positiva confirma defecto renal de excreción de ácido.",
                            },
                            {
                                "t": "ATR tipo 4 por el antecedente de litiasis renal",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto: la ATR tipo 4 se distingue por cursar SIEMPRE con hiperkalemia y pH urinario habitualmente <5.5, no con hipokalemia de 2.5 mEq/L ni pH urinario de 6.8.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El ultrasonido renal reporta nefrocalcinosis medular bilateral sin hidronefrosis y el panel autoinmune confirma anti-Ro/SSA intensamente positivo. La paciente tiene potasio sérico de 2.5 mEq/L con ondas U prominentes en el ECG y bicarbonato de 14 mEq/L. ¿Cuál es el orden terapéutico seguro?",
                        "opciones": [
                            {
                                "t": "Corregir primero la hipokalemia (reposición de potasio IV/VO vigilada) ANTES de administrar bicarbonato o álcali en dosis altas, y luego iniciar mantenimiento oral con citrato de potasio para corregir la acidosis y frenar la nefrocalcinosis",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Medida que salva vidas: alcalinizar antes de reponer un potasio de 2.5 mEq/L desplaza K+ al interior celular y puede precipitar arritmias malignas o parálisis respiratoria.",
                            },
                            {
                                "t": "Administrar de inmediato 3 ámpulas de bicarbonato de sodio en bolo IV sin reponer potasio para normalizar el pH en una hora",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Peligroso: el bicarbonato en bolo ante hipokalemia severa agrava bruscamente la hipokalemia por entrada intracelular de K+ y riesgo de torsades de pointes.",
                            },
                            {
                                "t": "Indicar restricción estricta de calcio dietético y furosemida diaria para barrer las calcificaciones",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error: la furosemida empeora la hipercalciuria y la hipokalemia, y restringir calcio dietético aumenta el riesgo de osteopenia y litiasis por oxalato.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Tres meses después, estable con citrato de potasio, la paciente regresa por un ascenso brusco de creatinina de 1.1 a 2.4 mg/dL tras tomar omeprazol y amoxicilina-clavulanato durante 12 días por una sinusitis. Está afebril y sin rash; el EGO muestra 38 leucocitos/campo, cilindros leucocitarios y urocultivo estéril. ¿Qué conducta adoptas?",
                        "opciones": [
                            {
                                "t": "Sospechar nefritis intersticial aguda inducida por amoxicilina-clavulanato y/o omeprazol pese a ausencia de fiebre y rash; suspender ambos fármacos de inmediato y evaluar inicio de prednisona si la creatinina no comienza a descender en 3–7 días",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Criterio clínico sobresaliente: reconociste una NIA sin tríada clásica, retiraste los dos fármacos ofensores más comunes y estableciste el umbral correcto para corticoterapia.",
                            },
                            {
                                "t": "Descartar nefritis intersticial aguda porque carece de fiebre, exantema y eosinofilia, y prescribir ciprofloxacino por la leucocituria",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Trampa clásica: menos del 15 % tiene tríada completa y la piuria con urocultivo negativo no es infección urinaria; añadir otro antibiótico prolonga la injuria intersticial.",
                            },
                            {
                                "t": "Suspender el citrato de potasio pensando que causó necrosis tubular aguda y mantener el omeprazol",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: el citrato de potasio no causa NIA, mientras que tanto los betalactámicos como los IBP son desencadenantes principales de nefritis intersticial aguda.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominio completo de patología tubulointersticial. Integraste la brecha aniónica urinaria para diagnosticar ATR distal por Sjögren, respetaste la seguridad electrofisiológica reponiendo potasio antes del álcali e identificaste una NIA farmacológica sin tríada clásica.",
                    },
                },
            },
            "guias": [
                {"nombre": "KDIGO 2025 Clinical Practice Guideline for the Evaluation, Management, and Treatment of Autosomal Dominant Polycystic Kidney Disease (ADPKD)", "anio": 2025, "url": "https://kdigo.org/guidelines/adpkd/"},
                {"nombre": "AUA Guideline — Medical Management of Kidney Stones (Pearle MS et al.)", "anio": 2019, "url": "https://www.auanet.org/guidelines-and-quality/guidelines/kidney-stones-medical-mangement-guideline"},
                {"nombre": "EAU Guidelines on Urolithiasis — European Association of Urology", "anio": 2024, "url": "https://uroweb.org/guidelines/urolithiasis"},
                {"nombre": "KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney Disease", "anio": 2024, "url": "https://kdigo.org/guidelines/ckd-evaluation-and-management/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b4-terapia-reemplazo-renal",
            "numero": 4,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Principios de terapia de reemplazo renal",
            "subtitulo": "Indicaciones agudas y crónicas, hemodiálisis intermitente vs TRR continua, accesos vasculares, complicaciones intradiálisis y manejo de peritonitis en diálisis peritoneal",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Principios de difusión/convección/ultrafiltración, modalidades HD/DP/TRRC, jerarquía Fístula Primero, desequilibrio dialítico y algoritmo ISPD de peritonitis",
            "preguntaInicial": "Un varón de 58 años en diálisis peritoneal continua ambulatoria acude a urgencias por dolor abdominal difuso y líquido peritoneal turbio desde hace 6 horas, sin fiebre alta ni choque: ¿cuáles son los criterios celulares diagnósticos de peritonitis según ISPD 2022, qué antibióticos y por qué vía debes iniciar de inmediato tras tomar el cultivo, y cuándo está indicado retirar el catéter de Tenckhoff?",
            "resumen": {
                "intro": "El internista atiende diariamente pacientes en enfermedad renal crónica avanzada, lesión renal aguda crítica y unidades de hospitalización que reciben hemodiálisis o diálisis peritoneal. Dominar cuándo indicar terapia de reemplazo renal urgente o programada, elegir la modalidad adecuada según la estabilidad hemodinámica, proteger el capital venoso siguiendo la jerarquía del acceso vascular, prevenir complicaciones intradiálisis y ejecutar sin demora el protocolo ISPD de peritonitis peritoneal reduce de forma tangible la mortalidad, las infecciones del torrente sanguíneo y la pérdida de la membrana peritoneal.",
                "secciones": [
                    {
                        "titulo": "Indicaciones urgentes y crónicas de TRR y fundamentos físicos de la diálisis",
                        "rotulos": [
                            "Indicaciones agudas de emergencia (mnemotecnia AEIOU)",
                            "Inicio programado en ERC G5 y lección del ensayo IDEAL",
                            "Difusión y convección: depuración de solutos",
                            "Ultrafiltración y depuración de tóxicos dializables",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-dialisis-trasplante",
                            "Principios físicos de hemodiálisis y diálisis peritoneal, modalidades de reemplazo renal y fundamentos de trasplante.",
                        ),
                        "puntos": [
                            "Las indicaciones urgentes de terapia de reemplazo renal (TRR) en LRA o ERC reagudizada se resumen en la mnemotecnia AEIOU: Acidosis metabólica grave refractaria (pH <7.10–7.15 sin respuesta a bicarbonato), Electrolitos amenazantes (hiperkalemia refractaria >6.5 mEq/L o con cambios ECG persistentes), Intoxicaciones por tóxicos dializables, sobrecarga hídrica (Overload con edema agudo pulmonar resistente a diuréticos de asa) y síntomas Urémicos graves (pericarditis urémica, encefalopatía, asterixis o diátesis hemorrágica urémica).",
                            "En enfermedad renal crónica estadio G5, el inicio programado de diálisis NO depende de un valor aislado de TFGe sino de la evaluación clínica integral: el ensayo aleatorizado IDEAL demostró que iniciar diálisis tempranamente únicamente por TFGe (10–14 mL/min) no reduce la mortalidad ni los eventos cardiovasculares frente a esperar síntomas urémicos, desnutrición, sobrecarga refractaria o TFGe <5–7 mL/min, dando margen para planificar oportunamente el acceso vascular y educar al paciente.",
                            "La depuración de solutos en cualquier modalidad combina dos mecanismos físicos complementarios: la difusión, que mueve solutos pequeños (urea, creatinina, potasio, bicarbonato) a favor de un gradiente de concentración a través de una membrana semipermeable (predominante en hemodiálisis convencional y diálisis peritoneal), y la convección (arrastre por solvente), que elimina moléculas de mediano peso molecular (como beta-2 microglobulina) arrastradas junto al flujo de agua generado por presión hidrostática.",
                            "La ultrafiltración corresponde al retiro neto de agua plasmática mediante presión transmembrana (en hemodiálisis) o gradiente osmótico creado por dextrosa o icodextrina (en diálisis peritoneal). Según el grupo EXTRIP, son altamente dializables los tóxicos hidrosolubles, de bajo peso molecular, escasa unión proteica y bajo volumen de distribución —destacando metanol, etilenglicol, litio, salicilatos, metformina en acidosis láctica grave y ácido valproico— mientras que digoxina y antidepresivos tricíclicos NO son dializables.",
                        ],
                    },
                    {
                        "titulo": "Hemodiálisis intermitente frente a terapias de reemplazo renal continuas (TRRC)",
                        "rotulos": [
                            "Prescripción básica y adecuación (Kt/V) en HD crónica",
                            "Elección de TRRC en paciente crítico inestable",
                            "Modalidades continuas: CVVH, CVVHD y CVVHDF",
                            "Anticoagulación con citrato y ajuste de fármacos en TRR",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-trr-dialisis",
                            "Comparativa clínica de modalidades de TRR, accesos vasculares, complicaciones intradiálisis y protocolo de peritonitis.",
                        ),
                        "puntos": [
                            "La hemodiálisis intermitente (HDI) crónica estándar consiste en 3 sesiones semanales de 3.5–4 horas con flujos sanguíneos altos (300–450 mL/min) y dializado en contracorriente (500–800 mL/min), logrando depuración rápida de potasio, ácido y volumen; su adecuación se mide mediante spKt/V >=1.2 (meta >=1.4) o tasa de reducción de urea >=65 %.",
                            "En UCI, aunque la mortalidad global no difiere en población no seleccionada, KDIGO recomienda preferir TRRC (o terapias híbridas como SLED) en pacientes hemodinámicamente inestables con vasopresores, sobrecarga masiva difícil de ultrafiltrar en 4 horas y, con indicación firme, en edema cerebral, hipertensión intracraneal o falla hepática fulminante para evitar cambios osmóticos bruscos.",
                            "Las modalidades continuas operan 24 horas al día con ultrafiltración lenta: CVVH (convección), CVVHD (difusión) y CVVHDF (ambas). Los ensayos RENAL y ATN demostraron que una dosis efectiva de efluente de 20–25 mL/kg/h (prescribir 25–30 por pausas del circuito) equivale en supervivencia a dosis mayores y reduce pérdidas de fosfato, potasio y antibióticos.",
                            "En TRRC la anticoagulación regional con citrato es primera línea sobre heparina porque prolonga la vida del filtro y disminuye sangrado (exige vigilar calcio ionizado del paciente y circuito, y cociente Ca total/ionizado >2.5 por toxicidad de citrato en falla hepática grave o choque láctico). Ajusta siempre antimicrobianos (vancomicina, meropenem, cefepime) para evitar infradosificación o neurotoxicidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 62 años con choque séptico abdominal en infusión de norepinefrina a dosis altas, LRA KDIGO 3 anúrica, edema pulmonar severo y pH de 7.12 requiere iniciar TRR en UCI. ¿Qué modalidad eliges y qué dosis objetivo de efluente prescribirías?",
                            "respuesta": "Terapia de reemplazo renal continua (CVVH, CVVHD o CVVHDF) por su inestabilidad hemodinámica con vasopresores y sobrecarga severa, buscando una dosis efectiva entregada de 20–25 mL/kg/h (prescribiendo ~25–30 mL/kg/h) y prefiriendo anticoagulación regional con citrato si no hay falla hepática aguda grave.",
                        },
                    },
                    {
                        "titulo": "Accesos vasculares para hemodiálisis: estrategia 'Fístula Primero' e infecciones de catéter",
                        "rotulos": [
                            "Jerarquía del acceso vascular y plan de vida KDOQI",
                            "Protección venosa temprana y maduración de la FAV",
                            "Vigilancia clínica de permeabilidad y síndrome de robo",
                            "Bacteriemia relacionada con catéter tunelizado",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-trr-dialisis",
                            "Jerarquía de accesos vasculares en hemodiálisis, protección del brazo no dominante y conducta ante bacteriemia de catéter.",
                        ),
                        "puntos": [
                            "La jerarquía clásica de accesos vasculares de menor a mayor morbimortalidad es: 1) fístula arteriovenosa (FAV) nativa (radiocefálica de Brescia-Cimino o braquiocefálica), 2) injerto arteriovenoso protésico (PTFE) y 3) catéter venoso central tunelizado (preferentemente yugular interno derecho, evitando siempre la vena subclavia por alto riesgo de estenosis venosa central que inutiliza el brazo). Las guías KDOQI 2019 integran además el plan de vida individualizado para cada paciente.",
                            "La protección del capital venoso comienza desde ERC G4 (TFGe <30 mL/min): instruye al paciente y al equipo de enfermería para evitar venopunciones, vías periféricas y sobre todo catéteres PICC en el brazo no dominante (preferir venas del dorso de la mano si es indispensable). La FAV nativa requiere referencia temprana a cirugía vascular porque necesita 6 a 12 semanas para madurar (regla de los 6: flujo >=600 mL/min, diámetro >=6 mm y profundidad <=6 mm).",
                            "En cada hospitalización explora la FAV palpando el frémito (thrill) continuo y auscultando el soplo sistodiastólico, prohibiendo tomar presión arterial o colocar torniquetes en esa extremidad; la pérdida súbita de frémito señala trombosis aguda que exige intervención urgente, mientras un frémito pulsátil sugiere estenosis del flujo de salida. Vigila también el síndrome de robo vascular (mano fría, pálida o dolorosa) y aneurismas con piel adelgazada o ulcerada.",
                            "Los catéteres tunelizados multiplican por 7 a 10 el riesgo de bacteriemia y endocarditis frente a las FAV nativas. Ante fiebre o escalofríos durante la hemodiálisis, toma dos juegos de hemocultivos (periférico y de lúmenes del catéter) e inicia antibióticos IV empíricos inmediatos contra SARM (vancomicina) y bacilos Gram negativos incluyendo Pseudomonas (ceftazidima o cefepime ajustados a diálisis); el retiro del catéter es OBLIGATORIO ante choque séptico, infección del túnel, tromboflebitis supurativa o aislamiento de S. aureus, Pseudomonas o Candida.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones agudas intradiálisis: hipotensión, desequilibrio dialítico y urgencias del circuito",
                        "rotulos": [
                            "Hipotensión intradiálisis: mecanismos y prevención",
                            "Síndrome de desequilibrio dialítico en primeras sesiones",
                            "Calambres, arritmias, hipokalemia y reacciones al dializador",
                            "Embolia aérea, hemólisis aguda y sangrado del acceso",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-dialisis-trasplante",
                            "Fisiopatología del síndrome de desequilibrio dialítico por gradiente osmótico de urea e hipotensión intradiálisis por ultrafiltración excesiva.",
                        ),
                        "puntos": [
                            "La hipotensión intradiálisis (15–30 % de sesiones) se asocia a isquemia miocárdica, trombosis de FAV y mortalidad; surge cuando la ultrafiltración supera el rellenado vascular (>10–13 mL/kg/h), agravada por antihipertensivos prediálisis o comidas intradiálisis. El manejo inmediato es detener ultrafiltración, posición plana/Trendelenburg y bolo pequeño de salina 0.9 % (100–250 mL), previniéndola al reevaluar peso seco y enfriar el dializado (35.5–36 °C).",
                            "El síndrome de desequilibrio dialítico (SDD) ocurre en pacientes con uremia extrema (BUN >100–150 mg/dL) sometidos a primeras sesiones agresivas: la urea cae mucho más rápido en plasma que en cerebro, generando gradiente osmótico y edema cerebral (cefalea, náusea, agitación, convulsiones y coma). Se previene con primeras sesiones cortas (2 h), flujo bajo (150–200 mL/min) y reducción de BUN <30–40 %; ante síntomas graves se detiene diálisis y se considera salina hipertónica o manitol.",
                            "Los calambres musculares traducen contracción de volumen por debajo del peso seco real; además, cambios abruptos de potasio (dializados con K+ muy bajo en cardiópatas) desencadenan arritmias. Las reacciones anafilactoides al dializador (tipo A en los primeros minutos por óxido de etileno o membranas AN69 con IECA) obligan a detener la bomba SIN retornar la sangre del circuito.",
                            "Dos urgencias catastróficas exigen acción inmediata: la embolia aérea (disnea súbita, hipoxemia y espuma en líneas), que requiere pinzar línea venosa, detener bomba, decúbito lateral izquierdo cabeza abajo (maniobra de Durant) y O2 100 %; y la hemólisis aguda (dolor lumbar/torácico y sangre rojo vino translúcida), donde NUNCA se retorna la sangre hemolizada por riesgo de hiperkalemia letal.",
                        ],
                    },
                    {
                        "titulo": "Diálisis peritoneal: fisiología de la membrana, modalidades, soluciones y contraindicaciones",
                        "rotulos": [
                            "Membrana peritoneal, transporte de solutos y prueba PET",
                            "Modalidades DPCA frente a DPA y soluciones osmóticas",
                            "Ventajas clínicas, función renal residual y adecuación",
                            "Contraindicaciones absolutas y complicaciones mecánicas",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-trr-dialisis",
                            "Esquema funcional de la diálisis peritoneal (DPCA y DPA), soluciones con dextrosa e icodextrina y preservación de función renal residual.",
                        ),
                        "puntos": [
                            "La diálisis peritoneal (DP) emplea la red capilar peritoneal como membrana semipermeable mediante un catéter tunelizado de Tenckhoff. La prueba de equilibrio peritoneal (PET) clasifica el transporte de solutos (rápido, promedio o lento): los transportadores rápidos absorben rápido la glucosa perdiendo ultrafiltración en permanencias largas, beneficiándose de ciclos cortos automatizados o icodextrina.",
                            "Las modalidades son DPCA (3–5 recambios manuales diurnos) y DPA (cicladora nocturna automatizada). Las soluciones estándar usan dextrosa (1.5 %, 2.5 % o 4.25 %; mayor ultrafiltración a mayor concentración, pero riesgo de hiperglucemia y daño peritoneal), mientras la icodextrina (polímero isoosmolar) mantiene ultrafiltración sostenida de 8–16 horas con menor carga glucémica.",
                            "La DP ofrece autonomía domiciliaria, estabilidad hemodinámica superior, mejor preservación de la función renal residual —asociada a menor mortalidad— y supervivencia comparable a la hemodiálisis; requiere un Kt/V semanal combinado (peritoneal + residual) >=1.7 junto con buen control de volumen.",
                            "Sus contraindicaciones absolutas son pérdida de función peritoneal o adherencias extensas, incapacidad física/cognitiva sin cuidador para técnica aséptica y defectos mecánicos incorregibles (fugas pleuroperitoneales o hernias gigantes); diabetes y obesidad NO son contraindicaciones absolutas. Complicaciones mecánicas clásicas incluyen hernias, hidrotórax derecho (líquido pleural con glucosa muy alta respecto al suero), fuga pericatéter y malposición.",
                        ],
                    },
                    {
                        "titulo": "Peritonitis asociada a diálisis peritoneal (ISPD 2022) e infecciones de sitio de salida",
                        "rotulos": [
                            "Criterios diagnósticos obligatorios (regla 2 de 3)",
                            "Toma adecuada de cultivos y cobertura empírica IP",
                            "Duración dirigida según microorganismo aislado",
                            "Indicaciones estrictas de retiro del catéter de Tenckhoff",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-dialisis-trasplante",
                            "Algoritmo ISPD 2022 para diagnóstico celular, antibióticos intraperitoneales empíricos y criterios de retiro del catéter en peritonitis.",
                        ),
                        "puntos": [
                            "Según la guía ISPD 2022, el diagnóstico de peritonitis asociada a diálisis peritoneal exige al menos dos de tres criterios: 1) manifestaciones clínicas compatibles (dolor abdominal y/o efluente turbio), 2) conteo celular del efluente peritoneal >=100 leucocitos/uL (después de permanencia >=2 horas) con >50 % de polimorfonucleares (PMN) y 3) cultivo positivo del efluente. Todo líquido turbio se asume como peritonitis y se trata de inmediato sin esperar el cultivo.",
                            "Antes de la primera dosis antibiótica, toma muestra del efluente para citológico diferencial, tinción de Gram e inoculación directa de 5–10 mL en frascos de hemocultivo aerobio y anaerobio (eleva positividad >80 %). Inicia de urgencia antibióticos INTRAPERITONEALES empíricos cubriendo simultáneamente Gram positivos (vancomicina o cefazolina según resistencia local) y Gram negativos incluyendo Pseudomonas (ceftazidima, cefepime o aminoglucósido en curso corto), añadiendo siempre profilaxis antifúngica (nistatina oral o fluconazol) para evitar peritonitis fúngica secundaria.",
                            "Tras el aislamiento microbiológico se ajusta espectro y duración según ISPD 2022: Staphylococcus epidermidis/coagulasa negativo y estreptococos requieren 14 días (revisando errores de técnica de conexión); Staphylococcus aureus, Enterococcus y Gram negativos no-Pseudomonas requieren 21 días; Pseudomonas aeruginosa exige doble cobertura antipseudomónica por 21 días; y una flora polimicrobiana con anaerobios alerta perforación visceral quirúrgica que amerita TC abdominal y valoración por cirugía general.",
                            "Las indicaciones absolutas de retiro oportuno del catéter de Tenckhoff (con transferencia temporal o definitiva a hemodiálisis) son: 1) peritonitis FÚNGICA (retiro inmediato más antifúngico sistémico durante >=2 semanas tras el retiro por altísima mortalidad), 2) peritonitis refractaria (falta de aclaramiento tras 5 días de antibióticos adecuados), 3) peritonitis por micobacterias, 4) infección concomitante del túnel o refractaria por Pseudomonas/S. aureus y 5) peritonitis recidivante por el mismo microorganismo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 52 años en DPCA acude por dolor abdominal y bolsa turbia; el conteo celular reporta 1,450 leucocitos/uL con 88 % PMN y el Gram muestra levaduras (Candida albicans confirmada al día siguiente). ¿Puede tratarse únicamente con fluconazol intraperitoneal conservando el catéter?",
                            "respuesta": "No. La peritonitis fúngica es una indicación absoluta de RETIRO INMEDIATO del catéter de Tenckhoff acompañado de terapia antifúngica sistémica (p. ej. equinocandina o fluconazol según sensibilidad) durante al menos 2 semanas tras el retiro y transferencia a hemodiálisis.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de modalidades de TRR, accesos y peritonitis ISPD 2022",
                    "columnas": ["Área clínica", "Criterio o elección clave", "Riesgo principal", "Conducta basada en evidencia"],
                    "filas": [
                        ["Inicio de TRR", "Urgente: AEIOU · Crónica: síntomas (IDEAL)", "Iniciar solo por TFGe sin acceso listo", "Planificar acceso en ERC G4–G5; tratar AEIOU sin demora"],
                        ["HDI vs TRRC", "TRRC en choque/vasopresores o edema cerebral", "Hipotensión o edema cerebral en HDI", "Dosis efluente 20–25 mL/kg/h; citrato regional 1.ª línea"],
                        ["Acceso vascular", "FAV nativa > injerto PTFE > catéter tunelizado", "Bacteriemia CVC y estenosis subclavia", "Proteger brazo no dominante; retirar CVC si S. aureus/Candida"],
                        ["Desequilibrio HD", "BUN extremo en primeras sesiones de HDI", "Edema cerebral, convulsiones y coma", "Sesiones iniciales cortas (2 h), flujo bajo, bajar BUN <30–40 %"],
                        ["Peritonitis DP", ">=100 leucos/uL con >50 % PMN (2 de 3)", "Falla de membrana o sepsis fúngica", "Antibiótico IP empírico (Gram+/Gram-) + profilaxis antifúngica"],
                        ["Retiro Tenckhoff", "Fúngica, refractaria (>5 d), túnel, micobacterias", "Mortalidad elevada si se retiene", "Retiro precoz y puenteo a hemodiálisis + terapia dirigida"],
                    ],
                },
                "banderas_rojas": [
                    "Colocar catéteres PICC o realizar venopunciones repetidas en el brazo no dominante de pacientes con ERC G4–G5, destruyendo el capital venoso necesario para una fístula arteriovenosa nativa.",
                    "Prescribir una primera sesión de hemodiálisis prolongada (4 horas, flujo alto) a un paciente con uremia severa (BUN >120 mg/dL), desencadenando síndrome de desequilibrio dialítico con edema cerebral.",
                    "Demorar el inicio de antibióticos intraperitoneales esperando el resultado del cultivo en un paciente de DP con efluente turbio, o intentar conservar el catéter ante peritonitis fúngica.",
                    "Retornar la sangre del circuito extracorpóreo durante una reacción anafilactoide al dializador o ante hemólisis aguda intradiálisis (riesgo de choque anafiláctico o hiperkalemia letal).",
                ],
                "perlas": [
                    "El ensayo IDEAL demostró que en ERC G5 asintomática iniciar diálisis temprano por TFGe (10–14 mL/min) no mejora la supervivencia frente al inicio guiado por clínica.",
                    "En pacientes críticos con inestabilidad hemodinámica, edema cerebral o falla hepática fulminante, la TRRC (efluente 20–25 mL/kg/h con citrato regional) es la modalidad de elección.",
                    "Para prevenir el síndrome de desequilibrio dialítico, las primeras sesiones de hemodiálisis en uremia severa deben ser cortas (2 h), con flujo bajo y meta de reducción de BUN <30–40 %.",
                    "En diálisis peritoneal, >=100 leucocitos/uL con >50 % PMN confirma peritonitis; se trata con antibióticos INTRAPERITONEALES empíricos (Gram+ y Gram-) más profilaxis antifúngica simultánea.",
                    "La peritonitis fúngica y la peritonitis refractaria tras 5 días de antibióticos adecuados exigen retiro obligatorio del catéter de Tenckhoff para reducir mortalidad y preservar el peritoneo.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al cuarto tema del Bloque 4 de Medicina Interna R2: principios de terapia de reemplazo renal. Revisaremos cómo decidir el inicio oportuno de diálisis, elegir entre hemodiálisis intermitente, terapia continua y diálisis peritoneal, resguardar el acceso vascular y resolver urgencias dialíticas y peritonitis con seguridad.",
                "puentes": [
                    "Comenzaremos repasando las indicaciones urgentes AEIOU, el aprendizaje del ensayo IDEAL para ERC G5 y los mecanismos físicos de difusión, convección y ultrafiltración.",
                    "Después contrastaremos la hemodiálisis intermitente con las terapias continuas en UCI, incluyendo dosis de efluente y anticoagulación regional con citrato.",
                    "A continuación abordaremos la jerarquía de accesos vasculares, la preservación venosa temprana y el manejo correcto de la bacteriemia asociada a catéter.",
                    "Seguiremos con las complicaciones agudas intradiálisis, poniendo énfasis en hipotensión, síndrome de desequilibrio dialítico y emergencias del circuito.",
                    "Pasaremos luego a la fisiología, modalidades y soluciones de la diálisis peritoneal, comprendiendo el papel clave de la función renal residual.",
                    "Y cerraremos dominando el protocolo ISPD 2022 para el diagnóstico, antibioticoterapia intraperitoneal y criterios de retiro del catéter en peritonitis.",
                ],
                "cierre": "Preservar las venas antes de la diálisis, dosificar con suavidad las primeras sesiones en uremia grave, elegir TRRC en el paciente inestable y tratar sin demora toda peritonitis peritoneal son decisiones de alto impacto que todo internista debe dominar.",
            },
            "tarjetas": [
                card("¿Qué significan las cinco letras de la mnemotecnia AEIOU para indicaciones urgentes de terapia de reemplazo renal?", "Acidosis metabólica refractaria, Electrolitos (hiperkalemia amenazante), Intoxicaciones dializables, sobrecarga hídrica (Overload/EAP refractario) y síntomas Urémicos (pericarditis/encefalopatía)."),
                card("¿Qué demostró el ensayo clínico aleatorizado IDEAL sobre el momento de inicio de diálisis crónica en ERC G5?", "Que iniciar diálisis de forma temprana solo por TFGe (10–14 mL/min) NO reduce mortalidad ni eventos cardiovasculares frente a esperar síntomas urémicos o sobrecarga clínica."),
                card("Menciona cuatro tóxicos altamente dializables y dos tóxicos clásicos que NO se eliminan eficazmente por hemodiálisis.", "Dializables: metanol, etilenglicol, litio, salicilatos y metformina. No dializables: digoxina y antidepresivos tricíclicos (alto volumen de distribución/unión proteica)."),
                card("¿En qué dos escenarios críticos se prefiere firmemente la terapia de reemplazo renal continua (TRRC) sobre la hemodiálisis intermitente?", "En pacientes con inestabilidad hemodinámica/choque con vasopresores y en pacientes con edema cerebral, hipertensión intracraneal o falla hepática fulminante."),
                card("¿Cuál es la dosis objetivo de efluente en TRRC y cuál es el anticoagulante de primera línea del circuito según KDIGO?", "Dosis efectiva entregada de 20–25 mL/kg/h (prescribir 25–30 mL/kg/h) y anticoagulación regional con citrato (vigilando calcio ionizado y toxicidad en falla hepática grave)."),
                card("¿Cuál es la jerarquía de accesos vasculares en hemodiálisis y qué vena central debe evitarse siempre que sea posible?", "FAV nativa > injerto protésico PTFE > catéter tunelizado (yugular interno derecho); debe evitarse la vena subclavia por alto riesgo de estenosis venosa central."),
                card("¿Ante qué microorganismos o complicaciones es OBLIGATORIO retirar un catéter tunelizado de hemodiálisis con bacteriemia?", "Choque séptico, infección del túnel, tromboflebitis supurativa, endocarditis o aislamiento de Staphylococcus aureus, Pseudomonas aeruginosa o Candida."),
                card("¿Cómo se fisiopatológicamente produce y cómo se previene el síndrome de desequilibrio dialítico?", "Por remoción rápida de urea plasmática que crea gradiente osmótico hacia el cerebro (edema cerebral); se previene con primeras sesiones cortas (2 h), flujo bajo y reducción de BUN <30–40 %."),
                card("¿Qué acción está estrictamente prohibida ante hemólisis aguda o reacción anafilactoide tipo A durante una sesión de hemodiálisis?", "Detener la bomba SIN retornar la sangre del circuito extracorpóreo al paciente, para evitar infundir potasio masivo (hemólisis) o mediadores anafilácticos."),
                card("¿Qué ventaja ofrece la icodextrina frente a la dextrosa en soluciones de diálisis peritoneal?", "Es un polímero de glucosa isoosmolar que mantiene ultrafiltración sostenida en permanencias largas (8–16 h) en transportadores rápidos con menor carga glucémica."),
                card("¿Cuáles son los criterios diagnósticos de peritonitis asociada a diálisis peritoneal según ISPD 2022?", "Al menos 2 de 3: 1) dolor abdominal y/o efluente turbio, 2) conteo del efluente >=100 leucocitos/uL con >50 % PMN (permanencia >=2 h) y 3) cultivo positivo."),
                card("¿Cuál es la vía de elección de antibióticos en peritonitis por DP y qué profilaxis adicional recomienda ISPD durante el curso antibiótico?", "Vía INTRAPERITONEAL empírica cubriendo Gram+ (vancomicina/cefazolina) y Gram- (ceftazidima/cefepime), acompañada siempre de profilaxis antifúngica (nistatina oral o fluconazol)."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 64 años con ERC G5 secundaria a nefropatía diabética tiene TFGe de 11 mL/min, creatinina 5.6 mg/dL, K+ 4.7 mEq/L, HCO3− 22 mEq/L, apetito conservado, buen estado nutricional y sin edema ni síntomas urémicos. ¿Cuál es la conducta mejor respaldada por el ensayo IDEAL?",
                    [
                        "Colocar un catéter femoral urgente e iniciar hemodiálisis hoy mismo por TFGe <15 mL/min",
                        "Posponer el inicio de diálisis mientras permanezca asintomático y estable metabólicamente, aprovechando para completar educación y crear oportunamente una fístula arteriovenosa nativa",
                        "Iniciar diálisis peritoneal únicamente si la creatinina supera 15 mg/dL aunque tenga pericarditis",
                        "Prescribir AINEs y dieta hiperproteica para elevar la filtración glomerular",
                    ],
                    1,
                    "El ensayo IDEAL mostró que iniciar diálisis en ERC G5 asintomática con TFGe 10–14 mL/min no mejora la supervivencia; lo óptimo es planificar el acceso definitivo y diferir hasta síntomas clínicos o sobrecarga refractaria.",
                ),
                preg(
                    "Un paciente de 55 años con uremia severa nunca dializada ingresa con BUN de 168 mg/dL, creatinina 14.2 mg/dL y náusea persistente. Durante su primera sesión de hemodiálisis agresiva de 4 horas con flujo de 400 mL/min desarrolla cefalea intensa, agitación, visión borrosa y una crisis convulsiva tónico-clónica. ¿Cuál es el diagnóstico y cómo debió prevenirse?",
                    [
                        "Síndrome de desequilibrio dialítico por edema cerebral osmótico; debió prevenirse con una primera sesión corta (2 horas), flujo sanguíneo bajo y reducción gradual del BUN (<30–40 %)",
                        "Hipotensión intradiálisis leve; debió administrarse furosemida IV antes de la sesión",
                        "Embolia aérea masiva; debió usarse heparina a dosis dobles",
                        "Hipoglucemia por icodextrina; debió aumentarse el flujo de sangre a 500 mL/min",
                    ],
                    0,
                    "La caída vertiginosa de urea sanguínea en las primeras sesiones genera un gradiente osmótico hacia el parénquima cerebral (síndrome de desequilibrio dialítico), prevenible con sesiones iniciales suaves y cortas.",
                ),
                preg(
                    "Una mujer de 61 años con ERC G4 (TFGe 22 mL/min) hospitalizada por neumonía requiere acceso venoso para antibióticos durante 10 días; es diestra y elegible para hemodiálisis futura. ¿Cuál es la medida de protección vascular más apropiada según KDOQI?",
                    [
                        "Colocar un catéter PICC en la vena basílica del brazo izquierdo no dominante",
                        "Insertar un catéter venoso central subclavio izquierdo de manera preventiva",
                        "Evitar punciones y catéteres PICC en el brazo no dominante (protegiendo venas cefálicas y basílicas para futura FAV) y utilizar preferentemente venas del dorso de la mano o vía yugular interna si se requiere acceso central",
                        "Crear una fístula en la vena femoral derecha de rutina",
                    ],
                    2,
                    "Proteger las venas del brazo no dominante y evitar PICC y accesos subclavios desde ERC G4 preserva el capital vascular para una FAV nativa con menor mortalidad.",
                ),
                preg(
                    "Un paciente de 49 años en hemodiálisis crónica a través de un catéter yugular tunelizado presenta fiebre de 38.9 °C y escalofríos intensos a los 45 minutos de iniciar su sesión. Los hemocultivos confirman bacteriemia por Staphylococcus aureus resistente a meticilina (SARM). ¿Cuál es el manejo definitivo?",
                    [
                        "Mantener el catéter tunelizado y administrar únicamente cefazolina oral por 7 días",
                        "Tratar exclusivamente con sellado antibiótico del catéter sin antibióticos sistémicos",
                        "Cambiar a diálisis peritoneal el mismo día dejando el catéter venoso colocado",
                        "Administrar vancomicina IV ajustada a hemodiálisis (descartando endocarditis/metástasis sépticas) y RETIRAR obligatoriamente el catéter tunelizado",
                    ],
                    3,
                    "La bacteriemia por S. aureus (SARM o SASM) asociada a catéter tunelizado exige terapia IV dirigida más retiro del catéter por alta tasa de recurrencia, endocarditis y mortalidad.",
                ),
                preg(
                    "Un varón de 70 años en hemodiálisis crónica presenta caída brusca de TA de 135/80 a 78/46 mmHg con diaforesis a la tercera hora de sesión tras ultrafiltrar 3.8 litros. ¿Cuál es la acción inmediata más correcta?",
                    [
                        "Detener o reducir al mínimo la ultrafiltración, colocar al paciente plano/Trendelenburg leve y administrar un bolo pequeño de solución salina 0.9 % (100–250 mL), reevaluando después su peso seco y enfriando el dializado",
                        "Aumentar la tasa de ultrafiltración para terminar la sesión más rápido",
                        "Administrar nitroglicerina sublingual y continuar ultrafiltración",
                        "Pinzar definitivamente las líneas y tirar la sangre sin hidratación",
                    ],
                    0,
                    "En hipotensión intradiálisis la prioridad inmediata es frenar la ultrafiltración, optimizar el retorno venoso y administrar pequeños bolos de salina 0.9 %, corrigiendo luego causas como peso seco sobreestimado o exceso de ganancia interdiálisis.",
                ),
                preg(
                    "Una mujer de 56 años en diálisis peritoneal automatizada acude por dolor abdominal difuso y líquido peritoneal turbio desde hace 4 horas; está hemodinámicamente estable. El laboratorio del efluente (permanencia 3 h) reporta 620 leucocitos/uL con 78 % PMN. ¿Cuál es la conducta inmediata según ISPD 2022?",
                    [
                        "Esperar 72 horas al resultado del cultivo antes de iniciar antibióticos para no generar resistencias",
                        "Diagnosticar peritonitis, asegurar inoculación en frascos de hemocultivo e iniciar de inmediato antibióticos INTRAPERITONEALES empíricos (cobertura Gram+ y Gram-) más profilaxis antifúngica",
                        "Retirar hoy mismo el catéter de Tenckhoff como primera medida aunque aún no tenga tratamiento",
                        "Administrar únicamente ciprofloxacino oral por 5 días sin antibióticos intraperitoneales",
                    ],
                    1,
                    "Con dolor abdominal, efluente turbio y >=100 leucocitos/uL (>50 % PMN) se confirma peritonitis; la guía ISPD 2022 indica antibióticos intraperitoneales empíricos inmediatos tras cultivo y profilaxis antifúngica.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes en diálisis peritoneal con peritonitis tiene indicación ABSOLUTA de retiro del catéter de Tenckhoff?",
                    [
                        "Primer episodio por Staphylococcus epidermidis que aclara el efluente a las 48 horas",
                        "Peritonitis por Streptococcus viridans con descenso de leucocitos a 40/uL al tercer día",
                        "Peritonitis con cultivo positivo para Candida parapsilosis o peritonitis bacteriana refractaria que persiste turbia tras 5 días de antibióticos adecuados",
                        "Paciente asintomático con 15 leucocitos/uL y cultivo negativo",
                    ],
                    2,
                    "La peritonitis fúngica (retiro inmediato) y la peritonitis refractaria (>5 días sin respuesta adecuada) son indicaciones absolutas de retiro del catéter según ISPD 2022.",
                ),
                preg(
                    "Un paciente de 44 años con falla hepática fulminante por intoxicación con paracetamol presenta edema cerebral incipiente, LRA KDIGO 3 oligúrica y choque vasopléjico. ¿Qué estrategia de TRR ofrece mayor neuroprotección y estabilidad hemodinámica?",
                    [
                        "Hemodiálisis intermitente rápida de 3 horas con flujo de 450 mL/min",
                        "Diálisis peritoneal aguda con dextrosa al 4.25 %",
                        "Diferir la TRR hasta que el pH arterial descienda por debajo de 6.90",
                        "Terapia de reemplazo renal continua (TRRC) con control cuidadoso del sodio sérico y precaución o alternativa sin citrato debido al riesgo de acumulación de citrato por insuficiencia hepática grave",
                    ],
                    3,
                    "La TRRC evita fluctuaciones osmóticas bruscas que agravan el edema cerebral y tolera mejor la inestabilidad; además, la falla hepática aguda impide metabolizar el citrato, obligando a vigilancia estrecha o circuitos sin citrato.",
                ),
            ],
            "caso": {
                "titulo": "Urgencias de Medicina Interna: Efluente turbio en paciente en diálisis peritoneal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a un varón de 59 años con DM2 en diálisis peritoneal continua ambulatoria (DPCA) desde hace 18 meses. Consulta por dolor abdominal difuso de 8 horas de evolución y nota que el último recambio salió turbio. Signos vitales: TA 128/76 mmHg, FC 96 lpm, temperatura 37.9 °C, abdomen blando con dolor difuso sin rebote franco; orificio de salida del catéter limpio sin eritema ni pus. ¿Cuál es tu paso diagnóstico y terapéutico inicial?",
                        "opciones": [
                            {
                                "t": "Sospechar peritonitis asociada a DP, obtener muestra del efluente (permanencia >=2 h) para citológico diferencial, Gram y cultivo en frascos de hemocultivo, e iniciar sin demora antibióticos INTRAPERITONEALES empíricos cubriendo Gram+ (vancomicina o cefazolina) y Gram- (ceftazidima o cefepime) más profilaxis antifúngica (nistatina/fluconazol)",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Ejecución impecable de la guía ISPD 2022: nunca se espera el cultivo ante efluente turbio, se inocula en frascos de hemocultivo para maximizar rendimiento y se agrega profilaxis antifúngica.",
                            },
                            {
                                "t": "Tomar un cultivo en tubo estéril convencional y citar al paciente en 72 horas sin antibióticos para elegir terapia dirigida",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error grave: demorar antibióticos en peritonitis eleva el riesgo de sepsis, falla de ultrafiltración y pérdida definitiva de la membrana peritoneal.",
                            },
                            {
                                "t": "Solicitar retiro quirúrgico inmediato del catéter de Tenckhoff hoy mismo antes de dar antibióticos porque la bolsa está turbia",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Prematuro: la mayoría de las peritonitis bacterianas no complicadas resuelven con antibióticos intraperitoneales sin necesidad de retirar el catéter.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El citológico del efluente reporta 2,100 leucocitos/uL con 91 % de polimorfonucleares, confirmando peritonitis. Iniciaste vancomicina y ceftazidima intraperitoneales más nistatina oral. A los 3 días el cultivo reporta Staphylococcus epidermidis sensible a vancomicina y el efluente se aclaró visiblemente con 180 leucocitos/uL y resolución del dolor. ¿Cómo ajustas el esquema terapéutico?",
                        "opciones": [
                            {
                                "t": "Suspender ceftazidima (desescalamiento dirigido), completar 14 días de vancomicina intraperitoneal vigilando niveles/intervalo, mantener profilaxis antifúngica durante el curso antibiótico y reentrenar al paciente en técnica aséptica de conexión",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo de libro ISPD 2022: S. epidermidis proviene habitualmente de contaminación por contacto, requiere 14 días de terapia dirigida y obliga a revisar la técnica de recambio.",
                            },
                            {
                                "t": "Suspender todos los antibióticos hoy mismo porque el líquido ya se aclaró",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Insuficiente: suspender antes de 14 días favorece recaídas rápidas y formación de biofilm resistente dentro del catéter.",
                            },
                            {
                                "t": "Retirar el catéter de inmediato porque S. epidermidis nunca responde a antibióticos",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: el estafilococo coagulasa negativo tiene alta tasa de curación conservando el catéter si responde en los primeros 5 días.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Seis meses después el mismo paciente acude nuevamente por dolor abdominal intenso y efluente turbio tras olvidar la profilaxis antifúngica durante un antibiótico dental. Recibe terapia empírica IP durante 5 días pero el líquido persiste turbio (1,800 leucocitos/uL) y el laboratorio reporta desarrollo de Candida glabrata en el efluente. ¿Qué conducta definitiva indicas?",
                        "opciones": [
                            {
                                "t": "Indicar RETIRO INMEDIATO del catéter de Tenckhoff, iniciar terapia antifúngica sistémica dirigida (equinocandina como caspofungina/micafungina durante al menos 2 semanas tras el retiro) y transferir temporalmente al paciente a hemodiálisis",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Decisión que salva la vida: la peritonitis fúngica (y más por C. glabrata, frecuentemente menos sensible a azoles) exige retiro precoz del catéter y antifúngico sistémico adecuado.",
                            },
                            {
                                "t": "Conservar el catéter de Tenckhoff y añadir únicamente fluconazol intraperitoneal por 7 días adicionales",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Alto riesgo de mortalidad: intentar tratar una peritonitis fúngica sin retirar el catéter fracasa en la mayoría de los casos y provoca esclerosis peritoneal severa.",
                            },
                            {
                                "t": "Escalar a meropenem intraperitoneal manteniendo el catéter 10 días más",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inútil y riesgoso: meropenem carece de actividad frente a Candida y prolongar la permanencia del catéter colonizado dispara la mortalidad.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Resolución sobresaliente de diálisis peritoneal y peritonitis. Aplicaste diagnóstico rápido con regla 2 de 3, antibióticos intraperitoneales empíricos, desescalamiento con reentrenamiento en técnica y retiro oportuno del catéter ante peritonitis fúngica.",
                    },
                },
            },
            "guias": [
                {"nombre": "ISPD Peritonitis Guideline Recommendations: 2022 Update on Prevention and Treatment (Li PKT et al., Perit Dial Int)", "anio": 2022, "url": "https://journals.sagepub.com/doi/10.1177/08968608221080586"},
                {"nombre": "KDOQI Clinical Practice Guideline for Vascular Access: 2019 Update (Lok CE et al., Am J Kidney Dis)", "anio": 2020, "url": "https://www.ajkd.org/article/S0272-6386(19)31137-0/fulltext"},
                {"nombre": "KDIGO Clinical Practice Guideline for Acute Kidney Injury — Renal Replacement Therapy", "anio": 2012, "url": "https://kdigo.org/guidelines/acute-kidney-injury/"},
                {"nombre": "IDEAL Study — A Randomized, Controlled Trial of Early versus Late Initiation of Dialysis (Cooper BA et al., NEJM)", "anio": 2010, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1000552"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b4-hta-secundaria-trasplante",
            "numero": 5,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Hipertensión arterial secundaria y trasplante renal básico",
            "subtitulo": "Tamizaje de hipertensión secundaria, hiperaldosteronismo primario, estenosis de arteria renal, feocromocitoma y seguimiento clínico básico del receptor renal",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo de HTA secundaria (ARR, feocromocitoma, estenosis renal/DFM) y seguimiento del trasplante renal (tacrolimus/CYP3A4, rechazo, BK y profilaxis)",
            "preguntaInicial": "Un receptor de trasplante renal hace 4 meses —en esquema con tacrolimus, micofenolato y prednisona— inicia claritromicina por bronquitis aguda y una semana después acude con temblor fino, cefalea, hiperkalemia y ascenso de creatinina de 1.1 a 2.3 mg/dL: ¿qué interacción farmacológica explica este cuadro, cómo diferencias nefrotoxicidad por inhibidor de calcineurina de rechazo agudo y nefropatía por virus BK, y qué errores críticos debes evitar en la consulta de Medicina Interna?",
            "resumen": {
                "intro": "Identificar una causa curable de hipertensión arterial secundaria y cuidar de manera segura a un receptor de trasplante renal en la sala de hospitalización o consulta externa son dos competencias distintivas del internista bien formado. En esta lección final del Bloque 4 integrarás las señales de alerta para estudiar hipertensión secundaria —hiperaldosteronismo primario, estenosis de arteria renal y feocromocitoma— con los principios prácticos de inmunosupresión, interacciones CYP3A4, diagnóstico diferencial de disfunción del injerto y profilaxis infecciosa en el paciente trasplantado renal.",
                "secciones": [
                    {
                        "titulo": "Sospecha clínica de hipertensión arterial secundaria y tamizaje estructurado",
                        "rotulos": [
                            "Banderas rojas clínicas para investigar HTA secundaria",
                            "Confirmación de HTA resistente y descarte de pseudoresistencia",
                            "Causas más frecuentes según edad y fenotipo clínico",
                            "Evaluación básica inicial antes de pruebas especializadas",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-hta-sec-trasplante",
                            "Claves diagnósticas de hipertensión arterial secundaria y pilares de seguimiento clínico del trasplante renal.",
                        ),
                        "puntos": [
                            "Aunque 85–90 % de adultos tienen hipertensión esencial, las causas secundarias deben investigarse ante banderas rojas: inicio <30 años sin obesidad ni antecedentes familiares, HTA grave (>180/110 mmHg), HTA resistente (descontrol pese a 3 fármacos incluido un diurético, o controlada con >=4 fármacos), empeoramiento súbito de HTA estable, hipokalemia espontánea o inducida por diuréticos, y daño a órgano blanco desproporcionado.",
                            "Antes de iniciar estudios costosos por HTA resistente, descarta pseudoresistencia: confirma adherencia real, técnica de medición con brazalete correcto, MAPA o automonitoreo domiciliario (descartar bata blanca) y revisa sustancias presoras ocultas como AINEs, descongestionantes, estrógenos orales, esteroides, inhibidores de calcineurina, eritropoyetina, alcohol excesivo, cocaína o regaliz.",
                            "La etiología varía por edad: en jóvenes (<35 años) predominan displasia fibromuscular, nefropatía parenquimatosa, coartación aórtica e hiperaldosteronismo primario; en mediana edad y mayores destacan apnea obstructiva del sueño (AOS), enfermedad renal parenquimatosa, hiperaldosteronismo primario (10–20 % de las HTA resistentes), estenosis aterosclerótica renal, distiroidismo y síndrome de Cushing.",
                            "El tamizaje basal incluye electrolitos (K+, HCO3−, calcio), creatinina/TFGe, EGO con RAC, TSH y ECG; según pistas clínicas se dirige la prueba específica: polisomnografía en AOS, Doppler/angio-TC en soplo abdominal o edema pulmonar súbito, metanefrinas en tríada paroxística y relación aldosterona/renina en HTA resistente o hipokalemia.",
                        ],
                    },
                    {
                        "titulo": "Hiperaldosteronismo primario: relación aldosterona/renina, confirmación y lateralización",
                        "rotulos": [
                            "Cuándo tamizar y por qué la normokalemia NO lo descarta",
                            "Interpretación correcta de la relación aldosterona/renina (ARR)",
                            "Pruebas confirmatorias y necesidad de muestreo venoso",
                            "Tratamiento definitivo: adrenalectomía vs antagonistas MR",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-hta-sec-trasplante",
                            "Algoritmo diagnóstico escalonado del hiperaldosteronismo primario desde el tamizaje con ARR hasta la lateralización adrenal.",
                        ),
                        "puntos": [
                            "El hiperaldosteronismo primario (HAP) conlleva un riesgo cardiovascular, de fibrilación auricular, evento vascular cerebral y daño renal significativamente superior al de la hipertensión esencial con igual nivel de presión arterial; las guías de la Endocrine Society indican tamizarlo en toda HTA resistente, HTA con hipokalemia espontánea o inducida por diuréticos, HTA con incidentaloma suprarrenal, HTA con AOS o historia familiar de HTA/EVC temprano (<40 años). Es un error clásico descartarlo por potasio normal, pues más del 60 % de los casos son normokalémicos.",
                            "La prueba de tamizaje es la relación aldosterona plasmática / actividad de renina plasmática (ARR) tomada por la mañana tras estar sentado o erguido 2 horas y con potasio sérico previamente corregido (la hipokalemia suprime la aldosterona generando falsos negativos); un resultado positivo típico combina renina suprimida (ARP <1 ng/mL/h), aldosterona elevada (>10–15 ng/dL) y ARR >20–30. Los antagonistas del receptor de mineralocorticoides (espironolactona, eplerenona) deben suspenderse al menos 4 semanas antes, mientras que verapamilo LP, hidralazina, prazosina y doxazosina no interfieren y permiten controlar la TA.",
                            "Un tamizaje positivo se confirma mediante una prueba de supresión de aldosterona (infusión salina IV de 2 litros en 4 horas, carga oral de sodio o prueba de captopril), salvo en fenotipos floridos (hipokalemia espontánea + renina indetectable + aldosterona >20 ng/dL) donde puede procederse directamente a imagen. Luego se solicita TC suprarrenal para descartar carcinoma adrenocortical, pero en candidatos quirúrgicos mayores de 35 años el muestreo venoso suprarrenal (AVS) sigue siendo el estándar de oro para diferenciar secreción unilateral de bilateral y evitar resecar un incidentaloma no funcionante.",
                            "El tratamiento definitivo depende de la lateralización: en enfermedad unilateral (adenoma productor de aldosterona o hiperplasia unilateral), la adrenalectomía laparoscópica cura la hipokalemia en casi el 100 % y cura o mejora sustancialmente la hipertensión; en hiperplasia adrenal bilateral (~60 % de los casos) o en pacientes no candidatos a cirugía, el pilar es el bloqueo médico con antagonistas del receptor de mineralocorticoides (espironolactona como primera línea o eplerenona si aparece ginecomastia/mastalgia), acompañado de restricción de sodio y monitoreo de potasio y creatinina.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 47 años con HTA resistente (losartán, amlodipino, clortalidona) presenta K+ de 3.2 mEq/L, renina plasmática indetectable, aldosterona de 28 ng/dL y TC que reporta un nódulo suprarrenal izquierdo de 1.2 cm. Desea opción quirúrgica curativa. ¿Basta la TC para enviarlo directo a adrenalectomía izquierda?",
                            "respuesta": "No. Por ser mayor de 35 años, la TC puede confundir un incidentaloma no funcionante con un adenoma productor o pasar por alto una hiperplasia bilateral; se requiere muestreo venoso suprarrenal (AVS) para confirmar lateralización izquierda antes de operar.",
                        },
                    },
                    {
                        "titulo": "Estenosis de arteria renal (aterosclerótica vs DFM) y feocromocitoma",
                        "rotulos": [
                            "Sospecha y diagnóstico de enfermedad renovascular",
                            "Aterosclerosis (CORAL/ASTRAL) vs displasia fibromuscular",
                            "Feocromocitoma: sospecha, metanefrinas e imagen",
                            "Regla sagrada preoperatoria: bloqueo ALFA antes que beta",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-hta-sec-trasplante",
                            "Diferenciación terapéutica entre estenosis aterosclerótica y displasia fibromuscular, más secuencia de bloqueo alfa-beta en feocromocitoma.",
                        ),
                        "puntos": [
                            "La hipertensión renovascular debe sospecharse ante inicio de HTA grave <30 años o >55 años, asimetría renal >1.5 cm en ultrasonido, soplo abdominal lateralizado, episodios recurrentes de edema agudo pulmonar súbito ('flash pulmonary edema') con fracción de eyección preservada o un ascenso agudo de creatinina >30 % tras iniciar IECA o ARA-II (sugiere estenosis bilateral o en riñón único). El diagnóstico no invasivo inicial emplea ultrasonido Doppler dúplex renal, angio-TC o angio-RM.",
                            "Distinguir la etiología define por completo el manejo: en estenosis aterosclerótica (~90 %, adultos mayores, localización proximal/ostial), los ensayos aleatorizados CORAL y ASTRAL demostraron que el stent rutinario NO supera a la terapia médica óptima intensiva (antihipertensivos, estatina de alta intensidad, antiagregación y cese de tabaco), reservándose la revascularización para edema pulmonar flash recurrente, HTA refractaria o deterioro rápido de función renal bilateral. En cambio, en displasia fibromuscular (~10 %, mujeres jóvenes, patrón en 'collar de perlas' medio-distal), la angioplastia con balón ofrece altas tasas de curación.",
                            "El feocromocitoma (médula suprarrenal) y el paraganglioma (ganglios simpáticos extrasuprarrenales) secretan catecolaminas de manera episódica o sostenida, sospechándose ante crisis paroxísticas de cefalea, palpitaciones y diaforesis, HTA paradójica con betabloqueadores o anestesia, incidentaloma hipervascular (>10 UH) o síndromes hereditarios (MEN2, VHL, NF1, SDHx; ~30–40 % tienen base genética). El tamizaje bioquímico de mayor sensibilidad (>95 %) son las metanefrinas fraccionadas libres en plasma o en orina de 24 horas; solo tras confirmación bioquímica se localiza con TC/RM abdominal.",
                            "En el manejo preoperatorio del feocromocitoma rige una regla absoluta de seguridad: iniciar SIEMPRE bloqueo ALFA-adrenérgico (doxazosina, prazosina o fenoxibenzamina) durante 7 a 14 días junto con ingesta alta de sodio y líquidos para expandir el volumen intravascular ANTES de agregar cualquier betabloqueador. Administrar betabloqueador sin bloqueo alfa previo deja la vasoconstricción alfa-1 sin oposición beta-2 vasodilatadora, precipitando crisis hipertensiva y edema pulmonar catastróficos.",
                        ],
                    },
                    {
                        "titulo": "Principios del trasplante renal: compatibilidad e inmunosupresión de mantenimiento",
                        "rotulos": [
                            "Beneficio de supervivencia y evaluación pretrasplante",
                            "Compatibilidad ABO/HLA, prueba cruzada y riesgo inmunológico",
                            "Esquema de inducción y triple terapia de mantenimiento",
                            "Monitoreo de niveles valle de tacrolimus y toxicidades",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-dialisis-trasplante",
                            "Esquema del trasplante renal heterotópico en fosa iliaca, mecanismos de inmunosupresión triple y vigilancia del injerto.",
                        ),
                        "puntos": [
                            "El trasplante renal es la modalidad de TRR de elección en candidatos elegibles por ofrecer mayor supervivencia y calidad de vida que diálisis, especialmente de donador vivo o anticipado (preemptive). La evaluación excluye contraindicaciones absolutas: malignidad activa no controlada, infección sistémica activa, cardiopatía terminal incorregible o no adherencia grave persistente.",
                            "La compatibilidad evalúa grupo ABO, tipificación HLA (-A, -B, -DR), panel de anticuerpos reactivos (cPRA) y prueba cruzada negativa para evitar rechazo hiperagudo por anticuerpos preformados. El injerto se implanta heterotópicamente en fosa iliaca extraperitoneal sobre vasos iliacos externos, facilitando su palpación, ultrasonido y biopsia.",
                            "La inmunosupresión combina inducción perioperatoria (basiliximab en bajo riesgo o timoglobulina en alto riesgo) con el esquema triple de mantenimiento KDIGO: tacrolimus (primera línea sobre ciclosporina), micofenolato de mofetilo o ácido micofenólico (azatioprina si embarazo) y prednisona en dosis bajas.",
                            "Reconoce toxicidades clave: tacrolimus produce vasoconstricción aferente (nefrotoxicidad), temblor, hiperkalemia, hipomagnesemia y diabetes postrasplante (medir nivel valle C0 a las 12 h; meta 8–10 ng/mL inicial, luego 5–8 ng/mL); micofenolato causa diarrea, citopenias y teratogenicidad grave; los inhibidores mTOR (sirolimus/everolimus) generan proteinuria, neumonitis y dehiscencia de heridas.",
                        ],
                    },
                    {
                        "titulo": "Abordaje del deterioro agudo del injerto renal: rechazo, toxicidad por CNI y virus BK",
                        "rotulos": [
                            "Evaluación inicial rápida ante ascenso de creatinina en el injerto",
                            "Nefrotoxicidad por tacrolimus y microangiopatía trombótica",
                            "Rechazo agudo celular frente a rechazo mediado por anticuerpos",
                            "Nefropatía por poliomavirus BK y recurrencia de enfermedad basal",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b4-dialisis-trasplante",
                            "Diagnóstico diferencial paso a paso de la elevación de creatinina en el injerto renal: prerrenal, uropatía, CNI, rechazo y virus BK.",
                        ),
                        "puntos": [
                            "Todo ascenso sostenido de creatinina >=20–25 % sobre el basal del injerto es una urgencia diagnóstica: evalúa volemia y AINEs, solicita EGO/urocultivo, nivel valle de tacrolimus, ultrasonido Doppler del injerto (descartar hidronefrosis, linfocele o estenosis/trombosis vascular), carga viral plasmática de poliomavirus BK y anticuerpos donador-específicos (DSA).",
                            "La nefrotoxicidad aguda por CNI refleja vasoconstricción aferente dependiente de dosis (niveles valle >12–15 ng/mL) y suele revertir al bajar dosis o corregir interacciones; en casos graves desencadena microangiopatía trombótica (esquistocitos, LDH alta, trombocitopenia). La nefrotoxicidad crónica produce hialinosis arteriolar en 'collar de perlas' y fibrosis en banda.",
                            "Descartadas obstrucción, infección, hipovolemia y sobredosis de CNI, la biopsia del injerto (clasificación de Banff) define el rechazo agudo —frecuentemente asintomático— diferenciando rechazo celular T (tubulitis: pulsos de metilprednisolona o timoglobulina) del rechazo mediado por anticuerpos (C4d positivo y DSA: plasmaféresis e inmunoglobulina IV).",
                            "La nefropatía por poliomavirus BK ocurre por sobreinmunosupresión (habitualmente primer año) con ascenso silencioso de creatinina, células señuelo en orina, viremia BK >10,000 copias/mL y tinción SV40 positiva en biopsia. NUNCA se trata con pulsos de esteroides; el pilar es REDUCIR escalonadamente la inmunosupresión (bajar/suspender micofenolato y ajustar tacrolimus) vigilando aclaramiento viral.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un receptor renal de 8 meses de evolución acude asintomático a revisión con ascenso de creatinina de 1.2 a 2.1 mg/dL, nivel valle de tacrolimus de 7.4 ng/mL, Doppler del injerto normal, carga viral plasmática de poliomavirus BK de 180,000 copias/mL y biopsia con tinción tubular SV40 positiva. ¿Qué error sería catastrófico y cuál es la conducta correcta?",
                            "respuesta": "Sería catastrófico administrar pulsos de metilprednisolona asumiendo rechazo agudo, ya que agravaría la replicación viral; la conducta correcta ante nefropatía por virus BK es reducir escalonadamente la inmunosupresión (reducir/suspender micofenolato y ajustar tacrolimus) vigilando carga viral y creatinina.",
                        },
                    },
                    {
                        "titulo": "Infecciones postrasplante, interacciones CYP3A4 y prevención cardiovascular/oncológica",
                        "rotulos": [
                            "Cronología clásica de infecciones oportunistas postrasplante",
                            "Profilaxis obligatoria: Pneumocystis, CMV y vacunación",
                            "Interacciones medicamentosas críticas vía CYP3A4",
                            "Riesgo cardiovascular, diabetes postrasplante y neoplasias",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b4-svg-hta-sec-trasplante",
                            "Línea temporal de infecciones postrasplante, profilaxis estándar (TMP-SMX y valganciclovir) e interacciones de alto riesgo con tacrolimus.",
                        ),
                        "puntos": [
                            "Las infecciones en el receptor renal siguen una cronología predecible que orienta el abordaje febril: durante el primer mes predominan infecciones nosocomiales y quirúrgicas (IVU por sonda/stent ureteral, herida quirúrgica, C. difficile, bacteriemia de catéter); entre los meses 1 y 6 (pico máximo de inmunosupresión) dominan los oportunistas clásicos (citomegalovirus [CMV], Pneumocystis jirovecii, poliomavirus BK, Nocardia, Aspergillus y tuberculosis); y después de los 6 meses en receptores estables predominan infecciones comunitarias habituales salvo bolos recientes antirrechazo.",
                            "La profilaxis antimicrobiana estandarizada reduce sustancialmente la mortalidad: trimetoprim-sulfametoxazol (TMP-SMX) durante 6–12 meses previene Pneumocystis jirovecii (además reduce IVU, Nocardia y Toxoplasma), mientras valganciclovir durante 3–6 meses (esencial en el binomio de máximo riesgo Donador CMV positivo / Receptor CMV negativo [D+/R−]) previene enfermedad por CMV. Las vacunas inactivadas (influenza anual, neumococo, VHB, COVID-19, zóster recombinante) son recomendadas, pero las vacunas de virus VIVOS atenuados (SRP, varicela, fiebre amarilla) están estrictamente contraindicadas.",
                            "Tacrolimus, ciclosporina y sirolimus se metabolizan intensamente vía citocromo CYP3A4 y glucoproteína P, obligando a revisar interacciones antes de cualquier receta: inhibidores potentes (claritromicina, eritromicina —preferir azitromicina si se requiere—, antifúngicos azoles como fluconazol/voriconazol/itraconazol, diltiazem, verapamilo, nirmatrelvir/ritonavir [Paxlovid] y jugo de toronja) disparan toxicidad renal y neurológica severa; inductores (rifampicina, fenitoína, carbamazepina y hierba de San Juan) desploman niveles precipitando rechazo agudo.",
                            "A largo plazo, la enfermedad cardiovascular (infarto, insuficiencia cardiaca y muerte súbita) es la primera causa de muerte con injerto funcionante: controla estrictamente TA (<130/80 mmHg, prefiriendo calcioantagonistas dihidropiridínicos como amlodipino para contrarrestar la vasoconstricción por CNI), estatinas compatibles y diabetes postrasplante (PTDM). Asimismo, la inmunosupresión crónica multiplica el riesgo de cáncer de piel no melanoma (carcinoma espinocelular: fotoprotección y revisión dermatológica anual obligatoria) y trastorno linfoproliferativo postrasplante asociado a EBV (PTLD).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de hipertensión secundaria y cuidados esenciales del trasplante renal",
                    "columnas": ["Escenario clínico", "Estudio clave de tamizaje/confirmación", "Error crítico a evitar", "Manejo de elección"],
                    "filas": [
                        ["Hiperaldosteronismo 1.º", "ARR (renina baja + aldo alta) -> supresión -> AVS", "Descartarlo por K+ normal u operar >35 a sin AVS", "Unilateral: adrenalectomía · Bilateral: espironolactona"],
                        ["Estenosis arteria renal", "Doppler dúplex / angio-TC / angio-RM renal", "Colocar stent rutinario en aterosclerosis estable", "Aterosclerótica: manejo médico óptimo · DFM: angioplastia"],
                        ["Feocromocitoma", "Metanefrinas fraccionadas plasma/orina 24 h", "Dar betabloqueador SIN bloqueo alfa previo", "Bloqueo ALFA 7–14 d + sal/líquidos -> beta -> cirugía"],
                        ["Toxicidad por tacrolimus", "Nivel valle C0 (12 h posdosis) >12–15 ng/mL", "Prescribir claritromicina/azoles/Paxlovid sin ajuste", "Suspender inhibidor CYP3A4 y reducir dosis de tacrolimus"],
                        ["Rechazo agudo vs BK", "Biopsia del injerto (Banff/C4d/SV40) + carga BK", "Dar pulsos de esteroides en nefropatía por virus BK", "Rechazo T: pulsos MP · Virus BK: reducir inmunosupresión"],
                        ["Profilaxis postrasplante", "Serología CMV D/R y cronología 1–6 meses", "Aplicar vacunas vivas atenuadas o suspender TMP-SMX", "TMP-SMX (PJP) + valganciclovir (CMV) + fotoprotección"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar un betabloqueador a un paciente con feocromocitoma antes de lograr bloqueo alfa-adrenérgico adecuado: precipita crisis hipertensiva fulminante, edema agudo pulmonar y colapso hemodinámico.",
                    "Descartar hiperaldosteronismo primario porque el potasio sérico es normal (>60 % son normokalémicos) o enviar a adrenalectomía a un adulto >35 años basándose solo en la TC sin muestreo venoso suprarrenal.",
                    "Prescribir claritromicina, fluconazol, voriconazol, diltiazem o nirmatrelvir/ritonavir (Paxlovid) a un trasplantado en tacrolimus sin ajuste estrecho o alternativa segura, desencadenando toxicidad renal y neurológica severa.",
                    "Indicar pulsos de metilprednisolona por sospecha clínica de rechazo en un receptor con elevación de creatinina sin descartar primero obstrucción, toxicidad por tacrolimus o nefropatía por poliomavirus BK.",
                ],
                "perlas": [
                    "Más del 60 % de los pacientes con hiperaldosteronismo primario tienen potasio sérico normal; la relación aldosterona/renina (ARR) debe solicitarse en toda hipertensión resistente con K+ corregido.",
                    "En estenosis aterosclerótica de arteria renal el tratamiento inicial de elección es terapia médica intensiva (CORAL/ASTRAL), mientras que en displasia fibromuscular ('collar de perlas') la angioplastia con balón ofrece altas tasas de curación.",
                    "En feocromocitoma se bloquea SIEMPRE primero el receptor ALFA (7–14 días con hidratación y sodio) y solo después se agrega betabloqueador si persiste taquicardia.",
                    "En receptores renales en tacrolimus, evita inhibidores potentes de CYP3A4 (claritromicina, azoles, Paxlovid, diltiazem) y evita inductores (rifampicina, fenitoína, carbamazepina) que disparan rechazo agudo.",
                    "La nefropatía por poliomavirus BK se trata REDUCIENDO la inmunosupresión (no con esteroides), y la enfermedad cardiovascular junto al cáncer de piel espinocelular son prioridades mayores del seguimiento a largo plazo.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al quinto y último tema del Bloque 4 de Medicina Interna R2: hipertensión arterial secundaria y trasplante renal básico. Integraremos cómo detectar y confirmar causas curables de hipertensión con las reglas de oro para cuidar al receptor de trasplante renal sin cometer errores farmacológicos ni diagnósticos.",
                "puentes": [
                    "Iniciaremos identificando las banderas rojas de hipertensión arterial secundaria y cómo descartar pseudoresistencia antes de pedir estudios especializados.",
                    "Seguiremos con el hiperaldosteronismo primario, su tamizaje correcto con la relación aldosterona/renina, la importancia del muestreo venoso suprarrenal y el manejo según lateralización.",
                    "Continuaremos contrastando la estenosis aterosclerótica de arteria renal con la displasia fibromuscular, y repasando el protocolo seguro de diagnóstico y bloqueo alfa-beta en feocromocitoma.",
                    "Después entraremos al cuidado básico del trasplante renal: compatibilidad inmunológica, esquema triple de mantenimiento y toxicidades del tacrolimus y micofenolato.",
                    "Abordaremos luego el algoritmo frente a la elevación aguda de creatinina en el injerto para separar nefrotoxicidad por inhibidores de calcineurina, rechazo agudo y nefropatía por virus BK.",
                    "Y cerraremos con la cronología de infecciones oportunistas, la profilaxis obligatoria, las interacciones críticas por CYP3A4 y el riesgo cardiovascular y oncológico del receptor.",
                ],
                "cierre": "Bloquear primero los receptores alfa en feocromocitoma, lateralizar correctamente el hiperaldosteronismo, respetar la evidencia en enfermedad renovascular y vigilar interacciones CYP3A4 y virus BK en el trasplantado renal completa tu formación intermedia en Nefrología Clínica.",
            },
            "tarjetas": [
                card("¿Por qué un potasio sérico normal NO descarta hiperaldosteronismo primario y qué prueba inicial lo tamiza?", "Porque más del 60 % de los casos son normokalémicos; se tamiza mediante la relación aldosterona plasmática / actividad de renina plasmática (ARR) matutina con K+ previamente corregido."),
                card("¿Qué antihipertensivos interfieren mínimamente con la relación aldosterona/renina (ARR) durante el estudio de hiperaldosteronismo primario?", "Verapamilo de liberación prolongada, hidralazina y bloqueadores alfa-1 (prazosina, doxazosina); en cambio espironolactona y eplerenona deben suspenderse al menos 4 semanas antes."),
                card("¿Para qué sirve el muestreo venoso suprarrenal (AVS) en adultos >35 años con hiperaldosteronismo primario confirmado?", "Para confirmar si la hipersecreción es unilateral (candidata a adrenalectomía curativa) o bilateral (tratamiento médico con espironolactona/eplerenona), evitando resecar incidentalomas no funcionantes."),
                card("¿Qué diferencias diagnósticas y terapéuticas existen entre estenosis renal aterosclerótica y displasia fibromuscular?", "Aterosclerótica (ancianos, ostial): terapia médica óptima inicial (CORAL/ASTRAL). Displasia fibromuscular (mujeres jóvenes, 'collar de perlas'): angioplastia con balón con alta curación."),
                card("¿Cuál es la prueba bioquímica inicial de mayor sensibilidad para diagnosticar feocromocitoma?", "Metanefrinas fraccionadas libres en plasma o metanefrinas fraccionadas en orina de 24 horas (sensibilidad >95 %), realizando imagen solo tras confirmación bioquímica."),
                card("¿Por qué está estrictamente prohibido iniciar un betabloqueador antes del bloqueo alfa en feocromocitoma?", "Porque bloquea la vasodilatación mediada por receptores beta-2 dejando la vasoconstricción alfa-1 sin oposición, lo que desencadena crisis hipertensiva letal y edema pulmonar."),
                card("¿Cuál es el esquema triple estándar de inmunosupresión de mantenimiento en el trasplante renal contemporáneo?", "Inhibidor de calcineurina (tacrolimus de primera línea) + antiproliferativo (micofenolato de mofetilo o ácido micofenólico) + corticosteroides en dosis bajas (prednisona)."),
                card("¿Qué fármacos cotidianos inhiben CYP3A4 y disparan peligrosamente los niveles tóxicos de tacrolimus?", "Macrólidos (claritromicina, eritromicina), antifúngicos azoles (fluconazol, voriconazol, itraconazol), diltiazem, verapamilo, nirmatrelvir/ritonavir (Paxlovid) y jugo de toronja."),
                card("¿Qué fármacos inducen CYP3A4 y desploman los niveles de tacrolimus provocando rechazo agudo del injerto?", "Rifampicina, fenitoína, carbamazepina, fenobarbital y hierba de San Juan."),
                card("¿Cómo se diagnostica y cuál es el tratamiento fundamental de la nefropatía por poliomavirus BK en el injerto renal?", "Elevación asintomática de creatinina, carga viral plasmática de BK elevada y tinción SV40 positiva en biopsia; se trata REDUCIENDO escalonadamente la inmunosupresión (nunca con bolos de esteroides)."),
                card("¿Qué profilaxis antimicrobianas estándar se indican durante los primeros 3–12 meses tras un trasplante renal?", "TMP-SMX (profilaxis contra Pneumocystis jirovecii, IVU y Nocardia por 6–12 meses) y valganciclovir (profilaxis contra CMV por 3–6 meses, esencial en binomio D+/R−)."),
                card("¿Cuál es la principal causa de muerte con injerto funcionante a largo plazo y qué neoplasia aumenta marcadamente en trasplantados renales?", "La enfermedad cardiovascular es la causa #1 de mortalidad; el cáncer de piel no melanoma (en especial carcinoma espinocelular) es la neoplasia más frecuente, exigiendo fotoprotección y revisión anual."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 46 años con HTA resistente en tratamiento con losartán 100 mg, amlodipino 10 mg y clortalidona 25 mg presenta TA 158/96 mmHg, potasio sérico de 3.9 mEq/L, creatinina 0.9 mg/dL y sin soplos abdominales. ¿Cuál es la afirmación más acertada respecto al hiperaldosteronismo primario?",
                    [
                        "Debe solicitarse relación aldosterona/renina (ARR) matutina porque la HTA resistente tiene alta prevalencia de hiperaldosteronismo primario y >60 % de los casos cursan con potasio normal",
                        "Queda completamente descartado porque su potasio sérico es normal",
                        "Debe solicitarse directamente una TC suprarrenal antes de cualquier prueba hormonal",
                        "Debe iniciarse espironolactona 2 semanas antes de tomar la ARR para sensibilizar la prueba",
                    ],
                    0,
                    "La normokalemia NO excluye hiperaldosteronismo primario; el tamizaje con ARR está indicado en toda HTA resistente y los antagonistas MR deben suspenderse al menos 4 semanas antes para evitar falsos resultados.",
                ),
                preg(
                    "Una mujer de 29 años previamente sana consulta por hipertensión grave de reciente inicio (176/104 mmHg) y soplo sistodiastólico en cuadrante superior derecho del abdomen. La angio-TC demuestra estenosis multifocal en patrón de 'collar de perlas' en el tercio medio-distal de la arteria renal derecha. ¿Cuál es el diagnóstico y tratamiento de elección?",
                    [
                        "Estenosis aterosclerótica ostial; solo atorvastatina y aspirina sin intervención",
                        "Displasia fibromuscular de la arteria renal; angioplastia transluminal percutánea con balón, con alta probabilidad de curación o mejoría marcada de la hipertensión",
                        "Poliarteritis nodosa; pulsos de ciclofosfamida IV",
                        "Hiperaldosteronismo bilateral; espironolactona definitiva",
                    ],
                    1,
                    "El patrón en 'collar de perlas' medio-distal en una mujer joven corresponde a displasia fibromuscular medial, cuya terapia de elección es la angioplastia con balón (sin stent rutinario).",
                ),
                preg(
                    "Un varón de 71 años fumador con enfermedad coronaria y TA de 146/86 mmHg bajo enalapril y amlodipino presenta en una angio-TC incidental una estenosis aterosclerótica unilateral del 75 % en el ostium de la arteria renal izquierda, con función renal estable (creatinina 1.2 mg/dL) y sin episodios de edema pulmonar. ¿Cuál es la conducta respaldada por los ensayos CORAL y ASTRAL?",
                    [
                        "Colocar un stent renal de urgencia para prevenir infarto renal",
                        "Realizar nefrectomía izquierda laparoscópica",
                        "Optimizar la terapia médica intensiva (antihipertensivos, estatina de alta intensidad, antiagregación y suspensión de tabaco) sin colocación rutinaria de stent",
                        "Suspender todos los antihipertensivos por riesgo de hipoperfusión",
                    ],
                    2,
                    "CORAL y ASTRAL demostraron que el stent rutinario en estenosis aterosclerótica estable no mejora desenlaces renales ni cardiovasculares frente a la terapia médica óptima.",
                ),
                preg(
                    "Una paciente de 42 años con crisis paroxísticas de cefalea, palpitaciones y diaforesis tiene metanefrinas plasmáticas libres 6 veces por encima del límite superior y una masa suprarrenal derecha de 4.2 cm en TC. Antes de la adrenalectomía laparoscópica su TA es 168/102 mmHg y FC 108 lpm. ¿Qué secuencia farmacológica preoperatoria es obligatoria?",
                    [
                        "Iniciar propranolol 40 mg c/8 h hoy mismo para controlar la taquicardia y operar en 48 horas",
                        "Operar de urgencia mañana sin preparación farmacológica para retirar la fuente de catecolaminas",
                        "Administrar únicamente losartán y restricción estricta de sodio",
                        "Iniciar bloqueo ALFA-adrenérgico (p. ej. doxazosina o fenoxibenzamina) durante 7–14 días junto con ingesta alta de sodio y líquidos, y añadir un betabloqueador SOLO después de lograr bloqueo alfa efectivo",
                    ],
                    3,
                    "El bloqueo alfa previo durante 7–14 días con expansión de volumen es innegociable en feocromocitoma; dar betabloqueador primero desencadena crisis hipertensiva por estimulación alfa sin oposición.",
                ),
                preg(
                    "Un receptor de trasplante renal de 7 meses de evolución (en tacrolimus, micofenolato y prednisona) acude a urgencias por temblor fino marcado, cefalea, potasio de 5.8 mEq/L y aumento de creatinina de 1.0 a 2.2 mg/dL cinco días después de que le prescribieron claritromicina por una bronquitis. ¿Cuál es la causa más probable?",
                    [
                        "Nefrotoxicidad y neurotoxicidad aguda por acumulación de tacrolimus secundaria a inhibición potente de CYP3A4 por claritromicina; suspender claritromicina (cambiar a alternativa sin interacción como azitromicina si se requiere) y medir nivel valle de tacrolimus",
                        "Rechazo hiperagudo mediado por anticuerpos preformados",
                        "Inducción enzimática por claritromicina que desplomó el tacrolimus a cero",
                        "Nefritis lúpica clase IV de novo",
                    ],
                    0,
                    "Claritromicina es un inhibidor potente de CYP3A4 que dispara abruptamente los niveles sanguíneos de tacrolimus provocando vasoconstricción aferente (LRA), hiperkalemia y temblor.",
                ),
                preg(
                    "Un varón de 53 años trasplantado renal hace 10 meses consulta asintomático con elevación progresiva de creatinina de 1.1 a 2.0 mg/dL, tacrolimus valle en 6.8 ng/mL, ultrasonido Doppler normal sin hidronefrosis, viremia plasmática de poliomavirus BK de 240,000 copias/mL y biopsia renal con inclusiones intranucleares y tinción SV40 positiva. ¿Cuál es el tratamiento correcto?",
                    [
                        "Administrar 3 pulsos de metilprednisolona 500 mg IV más timoglobulina",
                        "Reducir escalonadamente la inmunosupresión (disminuir o suspender micofenolato y ajustar a la baja el tacrolimus) con monitoreo seriado de carga viral de BK y creatinina",
                        "Iniciar valganciclovir IV a dosis máximas manteniendo la misma inmunosupresión",
                        "Duplicar la dosis de micofenolato y añadir rituximab",
                    ],
                    1,
                    "La nefropatía por virus BK resulta de sobreinmunosupresión y carece de antiviral específico de alta eficacia; el pilar terapéutico es reducir la inmunosupresión para restaurar la inmunidad celular anti-BK.",
                ),
                preg(
                    "Un paciente de 48 años trasplantado renal hace 3 meses (donador CMV positivo / receptor CMV negativo) acude con fiebre, tos seca progresiva, hipoxemia (SpO2 87 %) e infiltrados intersticiales bilaterales tras haber suspendido por su cuenta su profilaxis oral hace un mes. ¿Qué dos oportunistas son prioritarios en este periodo (meses 1–6) y qué profilaxis omitió?",
                    [
                        "Rabia y sarampión; omitió vacunación con virus vivos",
                        "Estafilococo epidermidis y Candida de catéter peritoneal",
                        "Pneumocystis jirovecii y citomegalovirus (CMV); omitió profilaxis con trimetoprim-sulfametoxazol y valganciclovir",
                        "Clostridioides difficile únicamente; omitió vancomicina oral profiláctica",
                    ],
                    2,
                    "Entre el mes 1 y 6 postrasplante ocurre el pico de oportunistas (en especial P. jirovecii y CMV en binomio D+/R−), prevenidos mediante TMP-SMX y valganciclovir.",
                ),
                preg(
                    "Una mujer de 31 años receptora de trasplante renal estable desde hace 2 años (creatinina 0.9 mg/dL, sin proteinuria) recibe tacrolimus, micofenolato de mofetilo y prednisona 5 mg/día, y planea embarazarse el próximo año. ¿Qué ajuste farmacológico es OBLIGATORIO antes de intentar la concepción?",
                    [
                        "Suspender toda la inmunosupresión durante el embarazo para proteger al feto",
                        "Cambiar tacrolimus por sirolimus y mantener micofenolato",
                        "Administrar vacuna viva contra rubéola mientras continúa micofenolato",
                        "Sustituir micofenolato de mofetilo (altamente teratógeno) por azatioprina al menos 6 semanas a 3 meses antes de concebir, manteniendo tacrolimus y prednisona bajo vigilancia nefrológica y obstétrica estrecha",
                    ],
                    3,
                    "El micofenolato causa malformaciones congénitas graves y aborto espontáneo; debe rotarse a azatioprina antes de concebir manteniendo tacrolimus y dosis bajas de prednisona para evitar rechazo.",
                ),
            ],
            "caso": {
                "titulo": "Piso de Medicina Interna: Receptor de trasplante renal con elevación de creatinina y fiebre",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en piso a un varón de 54 años con antecedente de trasplante renal de donador vivo hace 5 meses (esquema: tacrolimus, micofenolato de mofetilo 1 g c/12 h y prednisona 5 mg/d; creatinina basal 1.1 mg/dL). Hace 6 días acudió a una clínica externa por sinusitis aguda y le prescribieron claritromicina 500 mg c/12 h más ibuprofeno 600 mg c/8 h. Hoy acude por temblor fino en manos, malestar general y oliguria leve. Signos vitales: TA 156/94 mmHg, FC 84 lpm, afebril. Laboratorios: creatinina 2.6 mg/dL, K+ 5.7 mEq/L, Mg2+ 1.3 mg/dL, EGO sin leucocituria ni hematuria. ¿Cuál es tu acción inmediata prioritaria?",
                        "opciones": [
                            {
                                "t": "Suspender de inmediato claritromicina (inhibidor potente de CYP3A4) e ibuprofeno (AINE nefrotóxico), solicitar nivel valle de tacrolimus (C0), ultrasonido Doppler del injerto para descartar obstrucción/compromiso vascular y carga viral de virus BK, e hidratar cautelosamente corrigiendo la hiperkalemia",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Abordaje de especialista: detectaste al instante el doble golpe hemodinámico/tóxico (inhibición CYP3A4 por claritromicina + vasoconstricción aferente por AINE) sin omitir el Doppler del injerto.",
                            },
                            {
                                "t": "Iniciar hoy mismo 3 pulsos de metilprednisolona 500 mg IV por rechazo agudo celular sin suspender la claritromicina",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error peligroso: antes de indicar pulsos empíricos de esteroides debes retirar nefrotoxinas/interacciones CYP3A4, medir nivel de tacrolimus y descartar obstrucción o infección.",
                            },
                            {
                                "t": "Suspender completamente el tacrolimus durante 14 días y darlo de alta sin seguimiento",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Riesgoso: retirar por completo la inmunosupresión durante 2 semanas sin monitoreo de niveles valle precipita un rechazo agudo severo del injerto.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El nivel valle de tacrolimus reporta 26.4 ng/mL (rango objetivo 5–8 ng/mL), el Doppler del injerto descarta hidronefrosis y confirma índices de resistencia y perfusión conservados, y la carga viral de BK es indetectable. Tras suspender claritromicina e ibuprofeno, omitir temporalmente dosis de tacrolimus hasta caer a rango terapéutico y reponer magnesio, la creatinina retorna a 1.15 mg/dL en 5 días. Sin embargo, el paciente consulta ahora por presión arterial persistente en 154/92 mmHg pese a amlodipino 10 mg y furosemida. ¿Qué antihipertensivo y cuidado de salud preventiva a largo plazo priorizas?",
                        "opciones": [
                            {
                                "t": "Mantener amlodipino (contrarresta vasoconstricción aferente por CNI), optimizar control tensional (<130/80 mmHg) evitando diltiazem/verapamilo por interacción CYP3A4, confirmar profilaxis vigente con TMP-SMX/valganciclovir según riesgo CMV, prescribir estatina compatible y fotoprotección dermatológica estricta",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente medicina preventiva postrasplante: elegiste antihipertensivos seguros sin interferir con tacrolimus y cubriste los riesgos cardiovascular, infeccioso y cutáneo.",
                            },
                            {
                                "t": "Añadir diltiazem 120 mg c/12 h y aplicar vacuna viva atenuada contra varicela-zóster para protegerlo",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error grave: diltiazem inhibe CYP3A4 elevando de nuevo el tacrolimus a niveles tóxicos, y las vacunas de virus vivos atenuados están contraindicadas en pacientes inmunosuprimidos.",
                            },
                            {
                                "t": "Indicar ibuprofeno profiláctico para el dolor y suspender la consulta dermatológica porque solo importa la creatinina",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Inaceptable: los AINEs son nefrotóxicos en el injerto y el carcinoma espinocelular cutáneo es la neoplasia más frecuente en receptores renales.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Cuatro meses más tarde el paciente acude por dolor en fosa iliaca derecha sin fiebre; su creatinina volvió a subir de 1.15 a 2.3 mg/dL, el tacrolimus valle está en 6.4 ng/mL, niega fármacos nuevos, el Doppler es normal y la carga viral de BK y CMV resultan negativas. ¿Cuál es el paso diagnóstico definitivo?",
                        "opciones": [
                            {
                                "t": "Coordinar biopsia percutánea del injerto renal (clasificación de Banff con tinción C4d y SV40) más determinación de anticuerpos donador-específicos (DSA) para confirmar y tipificar rechazo agudo celular frente a mediado por anticuerpos antes de definir terapia definitiva",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Conducta de rigor nefrológico: una vez descartadas causas prerrenales, obstrucción, sobredosis de CNI y virus BK, la biopsia del injerto dirige con precisión el tratamiento del rechazo.",
                            },
                            {
                                "t": "Reducir a la mitad el tacrolimus y el micofenolato asumiendo toxicidad pese a nivel valle normal de 6.4 ng/mL",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error crítico: disminuir inmunosupresión frente a un rechazo agudo en curso acelera la pérdida irreversible del injerto.",
                            },
                            {
                                "t": "Iniciar ciprofloxacino empírico por 14 días y citarlo en dos meses para ver si baja la creatinina",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Demora injustificada: diferir dos meses una elevación inexplicada de creatinina en un injerto renal permite daño crónico fibroso irreversible.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Cuidado impecable del receptor de trasplante renal. Resolviste una intoxicación grave por interacción CYP3A4, blindaste el seguimiento cardiovascular/infeccioso sin fármacos prohibidos y aplicaste el algoritmo exacto hacia biopsia ante sospecha de rechazo agudo.",
                    },
                },
            },
            "guias": [
                {"nombre": "Endocrine Society Clinical Practice Guideline — The Management of Primary Aldosteronism (Funder JW et al., JCEM)", "anio": 2016, "url": "https://academic.oup.com/jcem/article/101/5/1889/2804729"},
                {"nombre": "Endocrine Society Clinical Practice Guideline — Pheochromocytoma and Paraganglioma (Lenders JWM et al., JCEM)", "anio": 2014, "url": "https://academic.oup.com/jcem/article/99/6/1915/2537399"},
                {"nombre": "KDIGO Clinical Practice Guideline for the Care of Kidney Transplant Recipients", "anio": 2009, "url": "https://kdigo.org/guidelines/transplant-recipient/"},
                {"nombre": "CORAL Trial — Stenting and Medical Therapy for Atherosclerotic Renal-Artery Stenosis (Cooper CJ et al., NEJM)", "anio": 2014, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1310753"},
                {"nombre": "AHA/ACC Guideline for the Prevention, Detection, Evaluation, and Management of High Blood Pressure in Adults", "anio": 2018, "url": "https://www.ahajournals.org/doi/10.1161/HYP.0000000000000065"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(4, build_lessons(), anio="R2")
