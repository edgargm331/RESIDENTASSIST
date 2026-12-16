"""Generador de Medicina Interna R1 Bloque 4: Endocrinología y Metabolismo (Nivel R1).
Produce apps/study/galeria/mi-r1-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r1-b4-svg-dm2",
        "Diabetes mellitus tipo 2: manejo ambulatorio y hospitalario",
        "Criterios ADA 2025/2026 · Protección cardiorrenal · Esquema basal-bolo · Regla 15/15",
        [
            ("Diagnóstico ADA", "Ayuno >=126 · HbA1c >=6.5% · CTOG 2h >=200 · Azar >=200", "Confirmar con segunda prueba salvo síntomas clásicos o crisis; recordar falsos de HbA1c en anemia, hemólisis, ERC avanzada y embarazo."),
            ("Protección Órgano", "iSGLT2 en IC/ERC/ECVA · aGLP-1 en ECVA/obesidad", "Priorizar iSGLT2 o aGLP-1 con beneficio cardiorrenal independientemente de la HbA1c basal; metformina contraindicada si TFGe <30."),
            ("Piso Basal-Bolo", "Meta 140–180 mg/dL · DTD 0.3–0.5 U/kg/d (50/50)", "Proscribir la escala móvil sola; usar basal-bolo si come o basal-plus en ayuno; reducir DTD a 0.2–0.3 U/kg/d en ancianos o ERC."),
            ("Hipoglucemia", "Nivel 1 <70 · Nivel 2 <54 · Nivel 3 requiere ayuda", "Consciente: regla 15/15 (15 g CHO rápidos y rechecar en 15 min). Alteración alerta: dextrosa IV 12.5–25 g o glucagón IM/intranasal."),
        ],
        nota="El manejo moderno de la DM2 protege corazón y riñón en consulta y sustituye la escala móvil reactiva por basal-bolo en hospitalización.",
    )
    write_clinical_svg(
        "mi-r1-b4-svg-crisis-hipergluc",
        "Crisis hiperglucémicas: CAD y EHH (Consenso ADA/EASD 2024)",
        "Criterios diferenciados · Hidratación · Candado de potasio · Insulina IV y traslape SC",
        [
            ("CAD vs EHH", "CAD: Glu >=200, pH <7.3/HCO3 <18, BHB >=3 mmol/L", "EHH: Glu >=600, osmolaridad efectiva >=300 mOsm/kg sin cetoacidosis. Sospechar CAD euglucémica con iSGLT2 aunque Glu <200–250."),
            ("1. Hidratación", "NaCl 0.9% o balanceada 15–20 mL/kg en la 1.ª h", "Calcular Na corregido (+1.6 por cada 100 mg/dL sobre 100) y osmolaridad efectiva (2xNa + Glu/18); buscar precipitante (infección #1)."),
            ("2. Candado de K+", "NUNCA iniciar insulina si K <3.3–3.5 mEq/L", "Reponer KCl primero hasta K >=3.5; meta K 4–5 mEq/L agregando 20–30 mEq/L si K 3.5–5.2 y diuresis adecuada; vigilar K c/2–4 h."),
            ("3. Insulina y Fin", "Insulina regular IV 0.1 U/kg/h + dextrosa <250", "Agregar dextrosa 5% al bajar de 250 (CAD) o 300 (EHH) sin suspender insulina; al resolver, dar basal SC 1–2 h ANTES de apagar bomba."),
        ],
        nota="En CAD y EHH la secuencia salva vidas: 1) líquidos, 2) candado de potasio, 3) insulina IV + dextrosa oportuna, 4) traslape SC 1–2 h.",
    )
    write_clinical_svg(
        "mi-r1-b4-svg-tiroides",
        "Patología tiroidea frecuente y emergencias tiroideas",
        "Eje TSH/T4L · Levotiroxina · Graves y nódulo TI-RADS · Tormenta y coma mixedematoso",
        [
            ("Hipotiroidismo", "LT4 1.6 mcg/kg/d jóvenes vs 25–50 ancianos", "Iniciar bajo en >60 años o cardiopatía; ajustar TSH c/6–8 sem. En embarazo subir LT4 25–30% precozmente; evitar tratar eutiroideo enfermo."),
            ("Hipertiroidismo", "Metimazol 1.ª línea · PTU en 1er trim/tormenta", "Propranolol controla síntomas y bloquea T4->T3; advertir agranulocitosis (fiebre/odinofagia -> BH urgente). Gammagrama separa Graves de tiroiditis."),
            ("Nódulo Tiroideo", "TSH + USG TI-RADS -> BAAF Bethesda (o gammagrama)", "Si TSH suprimida pedir gammagrama (nódulo caliente no se biopsia). Si TSH normal/alta usar TI-RADS (TR3 >=2.5, TR4 >=1.5, TR5 >=1.0 cm)."),
            ("Emergencias", "Tormenta (BW >=45) y Coma mixedematoso", "Tormenta: PTU + yoduro 1 h DESPUÉS + propranolol + hidrocortisona. Coma mixedematoso: hidrocortisona ANTES o con LT4 IV sin esperar labs."),
        ],
        nota="Dos candados tiroideos de guardia: yoduro siempre >=1 h después de PTU en tormenta, e hidrocortisona antes o con LT4 IV en coma mixedematoso.",
    )
    write_clinical_svg(
        "mi-r1-b4-svg-dislipidemias",
        "Dislipidemias, hipertrigliceridemia y síndrome metabólico",
        "Riesgo CV · Metas c-LDL · Estatinas alta intensidad y combinada · TG >500 y NOM-008",
        [
            ("Metas c-LDL", "Muy alto riesgo <55 · Alto riesgo <70 mg/dL", "Estratificar con PREVENT/SCORE2; tratamiento inmediato en ECVA, LDL >=190 o DM2. Descartar hipotiroidismo, ERC y colestasis antes de escalar."),
            ("Estatina + Combo", "Atorva 40–80 / Rosuva 20–40 -> Ezetimiba -> PCSK9", "Ajustar rosuvastatina (máx 10 mg) si TFGe <30 mL/min; atorvastatina no requiere ajuste renal. Ezetimiba suma -20% y PCSK9 -55% de LDL."),
            ("TG Severos", "TG >=500 riesgo de pancreatitis aguda", "Dieta muy baja en grasa, cero alcohol, fenofibrato y omega-3; si pancreatitis con TG >1,000 iniciar insulina IV 0.1 U/kg/h hasta TG <500."),
            ("Sx Metabólico", ">=3/5 criterios + abordaje integral NOM-008", "Cintura (MX >=90/80 cm), TG >=150, HDL <40/50, PA >=130/85, ayuno >=100. Estilo de vida, aGLP-1/tirzepatida y cirugía bariátrica reglada."),
        ],
        nota="Cuanto más bajo y sostenido el c-LDL mayor protección vascular; en triglicéridos >500–1,000 mg/dL la prioridad inmediata es prevenir pancreatitis.",
    )
    write_clinical_svg(
        "mi-r1-b4-svg-suprarrenal-calcio",
        "Trastornos suprarrenales y del calcio en Medicina Interna",
        "Addison vs secundaria · Crisis suprarrenal · Hipercalcemia por PTH · Hipocalcemia aguda",
        [
            ("Addison vs Sec.", "Primaria: hiperpigmentación + Na bajo + K alto", "Secundaria/esteroides: sin hiperpigmentación ni hiperkalemia (aldosterona intacta), pero sí hiponatremia. Diagnóstico: cortisol 8 am + cosintropina."),
            ("Crisis Suprarrenal", "NO esperar labs: Hidrocortisona 100 mg IV bolo", "Seguir 200 mg/24 h + NaCl 0.9% vigoroso + dextrosa y tratar precipitante. Sospechar ante choque refractario a vasopresores y dolor abdominal."),
            ("Hipercalcemia", "Corregir Ca por albúmina/ionizado y medir PTHi", "PTH alta/normal -> hiperparatiroidismo 1.º; PTH baja -> malignidad (PTHrP/osteólisis). Agudo: NaCl 0.9%, calcitonina puente y zoledrónico/denosumab."),
            ("Hipocalcemia", "Chvostek, Trousseau, tetania y QTc prolongado", "Gluconato de calcio 10% 1–2 g IV en 10–20 min con monitoreo ECG. Candado obligatorio: reponer hipomagnesemia o el calcio no corregirá."),
        ],
        nota="Reglas críticas de guardia: hidrocortisona inmediata ante sospecha de crisis suprarrenal, PTH para clasificar hipercalcemia y Mg en hipocalcemia.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b4-diabetes-mellitus-2",
            "numero": 1,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Diabetes mellitus tipo 2 (manejo ambulatorio y hospitalario)",
            "subtitulo": "Criterios ADA 2025/2026, protección cardiorrenal con iSGLT2 y aGLP-1, insulinización basal-bolo y prevención de hipoglucemia",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Criterios ADA, protección cardiorrenal (metformina/iSGLT2/aGLP-1), esquema basal-bolo hospitalario y manejo de hipoglucemia",
            "preguntaInicial": "Un paciente de 64 años con DM2, insuficiencia cardiaca con FEVI 38 % y TFGe 42 mL/min ingresa por neumonía con glucemia de 268 mg/dL y HbA1c de 8.4 %: ¿cómo diseñas su insulina hospitalaria evitando la escala móvil sola y qué fármacos protectores debes asegurar al alta?",
            "resumen": {
                "intro": "La diabetes mellitus tipo 2 (DM2) es la patología crónica más frecuente en Medicina Interna en México, presente en más de un tercio de los pacientes hospitalizados y principal causa de enfermedad renal crónica terminal, cardiopatía isquémica y ceguera prevenible. Durante el primer año de residencia debes dominar tanto el manejo ambulatorio contemporáneo —que evolucionó de un enfoque puramente glucocéntrico hacia la protección activa cardiorrenal— como el control hospitalario fisiológico con insulina basal-bolo y la prevención sistemática de la hipoglucemia conforme a los estándares ADA 2025/2026.",
                "secciones": [
                    {
                        "titulo": "Criterios diagnósticos actuales (ADA 2025/2026) y tamizaje oportuno",
                        "rotulos": [
                            "Cuatro criterios diagnósticos ADA",
                            "Reglas de confirmación diagnóstica",
                            "Prediabetes y riesgo cardiometabólico",
                            "Limitaciones y falsos de la HbA1c",
                            "Tamizaje sistemático en adultos"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-dm2", "Algoritmo integral de diagnóstico ADA 2025/2026, protección cardiorrenal, esquema basal-bolo hospitalario y manejo de hipoglucemia."),
                        "puntos": [
                            "Los estándares ADA 2025/2026 diagnostican diabetes con cualquiera de cuatro criterios: glucosa en ayuno (>=8 h) >=126 mg/dL, HbA1c >=6.5 % por método certificado NGSP/DCCT, glucosa a las 2 horas >=200 mg/dL en CTOG de 75 g, o glucosa al azar >=200 mg/dL acompañada de síntomas clásicos (poliuria, polidipsia, pérdida ponderal) o crisis hiperglucémica.",
                            "Salvo hiperglucemia inequívoca con síntomas clásicos o crisis, se exige confirmación con una segunda prueba en otro día o con dos pruebas diferentes alteradas en la misma toma (por ejemplo, ayuno >=126 mg/dL y HbA1c >=6.5 %). Si dos pruebas simultáneas resultan discordantes, se repite aquella que superó el umbral diagnóstico.",
                            "La prediabetes (glucosa en ayuno 100–125 mg/dL, CTOG 2 h 140–199 mg/dL o HbA1c 5.7–6.4 %) conlleva alto riesgo de DM2 y enfermedad cardiovascular. La pérdida ponderal del 7 %, el ejercicio estructurado y la metformina en subgrupos de mayor riesgo (IMC >=35 kg/m², menores de 60 años o diabetes gestacional previa) retrasan significativamente la progresión.",
                            "La HbA1c pierde confiabilidad cuando se altera el recambio eritrocitario: hemólisis, transfusiones recientes, uso de eritropoyetina, ERC en hemodiálisis, sangrado agudo y 2.º–3.er trimestre del embarazo producen valores falsamente bajos, mientras la anemia ferropénica grave puede elevarla. En estos casos o ante hemoglobinopatías se usan únicamente criterios de glucosa plasmática o monitoreo continuo.",
                            "El tamizaje universal inicia a los 35 años cada 3 años, y antes en adultos con IMC >=25 kg/m² (>=23 en ascendencia asiática) más al menos un factor de riesgo: familiar de primer grado, población mexicana de alto riesgo, HTA, HDL <35 o TG >250 mg/dL, SOP, ECVA, sedentarismo o acantosis nigricans."
                        ]
                    },
                    {
                        "titulo": "Metas glucémicas individualizadas y tamizaje de complicaciones crónicas",
                        "rotulos": [
                            "Meta general para adultos no gestantes",
                            "Individualización en frágiles y jóvenes",
                            "Métricas del monitoreo continuo (MCG)",
                            "Tamizaje nefrológico y oftalmológico",
                            "Exploración preventiva del pie diabético"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-dm2-organos", "Protección de órganos blanco en diabetes mellitus tipo 2: integración de ejes cardiovascular, renal y metabólico."),
                        "puntos": [
                            "En la mayoría de los adultos no embarazados sin alto riesgo hipoglucémico, la meta es HbA1c <7.0 %, equivalente a glucemias preprandiales de 80–130 mg/dL y posprandiales (1–2 h) <180 mg/dL. Este objetivo reduce de forma sostenida retinopatía, nefropatía y neuropatía con beneficio prolongado.",
                            "La meta debe flexibilizarse a HbA1c <8.0 % en adultos mayores frágiles, esperanza de vida limitada, comorbilidades múltiples, enfermedad vascular avanzada o antecedente de hipoglucemia grave o inadvertida. Una meta <6.5 % se reserva únicamente para jóvenes recién diagnosticados sin riesgo de hipoglucemia.",
                            "En usuarios de monitoreo continuo de glucosa (MCG), el objetivo estándar es tiempo en rango (TIR 70–180 mg/dL) >70 %, tiempo debajo de rango (<70 mg/dL) <4 % y tiempo <54 mg/dL menor al 1 %. En ancianos o pacientes frágiles la prioridad absoluta es mantener el tiempo <70 mg/dL por debajo del 1 %.",
                            "En la DM2, el tamizaje de complicaciones microvasculares inicia DESDE EL DIAGNÓSTICO y se repite cada año: relación albúmina/creatinina urinaria (RAC) en muestra aislada matutina, tasa de filtración glomerular estimada (TFGe) y fondo de ojo dilatado o retinografía validada.",
                            "La revisión anual completa de los pies previene amputaciones: inspección de piel, deformidades y calzado, palpación de pulsos pedios y tibiales posteriores (índice tobillo-brazo si se sospecha isquemia) y evaluación neurológica con monofilamento de 10 g más sensibilidad vibratoria con diapasón de 128 Hz."
                        ]
                    },
                    {
                        "titulo": "Pilares farmacológicos ambulatorios centrados en protección cardiorrenal",
                        "rotulos": [
                            "Paradigma cardiorrenal independiente de HbA1c",
                            "Metformina: dosis, TFGe y vitamina B12",
                            "iSGLT2 en IC, ERC y precauciones",
                            "aGLP-1 y duales GIP/GLP-1 en ECVA y peso",
                            "iDPP-4, sulfonilureas, TZD e insulina ambulatoria"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-dm2-organos", "Selección farmacológica centrada en riesgo cardiovascular, insuficiencia cardiaca, nefropatía diabética y control ponderal."),
                        "puntos": [
                            "Las guías ADA 2025/2026 priorizan la protección de órganos blanco: en todo paciente con DM2 y enfermedad cardiovascular aterosclerótica (ECVA), insuficiencia cardiaca (ICFEr o ICFEp) o ERC (TFGe 20–60 o albuminuria), se inicia un iSGLT2 o un aGLP-1 con beneficio demostrado INDEPENDIENTEMENTE de la HbA1c basal o del uso de metformina.",
                            "La metformina permanece como base por eficacia, bajo costo y seguridad ponderal (titular con alimentos hasta 2,000 mg/d). Es segura con TFGe >=45 mL/min; entre 30 y 44 mL/min no debe iniciarse y su dosis máxima baja a 1,000 mg/d; está contraindicada con TFGe <30 mL/min. Vigilar periódicamente vitamina B12 en uso prolongado.",
                            "Los iSGLT2 (empagliflozina, dapagliflozina, canagliflozina) reducen hospitalizaciones por IC, mortalidad CV y progresión renal incluso hasta TFGe de 20 mL/min. Sus efectos adversos son micosis genitales, depleción de volumen y CAD euglucémica; suspenderlos 3–4 días antes de cirugía programada y durante enfermedad aguda o ayuno.",
                            "Los aGLP-1 (semaglutida, liraglutida, dulaglutida) y agonistas duales GIP/GLP-1 (tirzepatida) logran la mayor reducción de HbA1c y pérdida ponderal (10–20 %), reduciendo MACE en ECVA y progresión renal con semaglutida. Están contraindicados en antecedente personal o familiar de carcinoma medular de tiroides o NEM-2.",
                            "Los iDPP-4 (linagliptina sin ajuste renal) son seguros en ancianos frágiles (evitar saxagliptina en IC); las sulfonilureas (preferir glimepirida sobre glibenclamida) implican alto riesgo hipoglucémico; la pioglitazona está contraindicada en IC III–IV; y la insulina basal temprana es obligatoria con HbA1c >10 %, glucosa >=300 mg/dL o síntomas catabólicos."
                        ],
                        "ejercicio": {
                            "pregunta": "Paciente de 61 años con DM2, HbA1c 6.8 % con metformina 1,000 mg c/12 h, TFGe 38 mL/min y RAC 480 mg/g. ¿Qué dos ajustes farmacológicos son prioritarios?",
                            "respuesta": "Reducir metformina a máximo 1,000 mg/día por TFGe de 30–44 mL/min y agregar un iSGLT2 por nefroprotección independientemente de que su HbA1c ya sea 6.8 %."
                        }
                    },
                    {
                        "titulo": "Manejo de la hiperglucemia en hospitalización: esquema basal-bolo",
                        "rotulos": [
                            "Meta glucémica intrahospitalaria segura",
                            "Por qué está proscrita la escala móvil sola",
                            "Cálculo de dosis total diaria (DTD)",
                            "Distribución basal-bolo vs basal-plus",
                            "Ajuste de hipoglucemiantes orales al ingreso"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-dm2", "Cálculo práctico de insulina basal-bolo y basal-plus en piso de Medicina Interna frente a los riesgos de la escala móvil."),
                        "puntos": [
                            "En el hospital se inicia insulina ante hiperglucemia persistente >=180 mg/dL, buscando una meta segura de 140 a 180 mg/dL en pacientes críticos y no críticos. Metas más estrictas (<110 mg/dL) aumentaron la mortalidad por hipoglucemia grave en el ensayo NICE-SUGAR y se reservan (110–140 mg/dL) solo a casos seleccionados como posoperados cardiacos.",
                            "La 'escala móvil' (sliding scale) de insulina rápida como monoterapia está PROSCRITA por los ensayos RABBIT-2 y las guías ADA: es puramente reactiva, genera excursiones glucémicas extremas, incrementa infecciones nosocomiales, prolonga la estancia hospitalaria y puede desencadenar cetoacidosis.",
                            "El cálculo práctico de la dosis total diaria (DTD) en piso es de 0.4 a 0.5 U/kg/día en adultos con glucosa >200 mg/dL y función renal normal; se reduce a 0.2–0.3 U/kg/día en mayores de 70 años, TFGe <60 mL/min, desnutrición, cirrosis o vírgenes a insulina. Si ya usaba insulina en casa, iniciar al 75–80 % de su dosis habitual.",
                            "La DTD se distribuye en 50 % insulina basal (glargina una vez al día o NPH en dos dosis) y 50 % insulina prandial (lispro, aspártica o regular) dividida en 3 comidas, más correctiva complementaria. En pacientes en ayuno (NPO) o pobre ingesta oral se indica esquema 'basal-plus': insulina basal reducida ~20 % más correctiva cada 4–6 horas sin bolos prandiales.",
                            "Al ingreso agudo se suspenden metformina (riesgo de LRA, hipoxia o contraste), iSGLT2 (riesgo de CAD euglucémica hospitalaria) y sulfonilureas (hipoglucemia prolongada). En pacientes estables con hiperglucemia leve y buena vía oral, los iDPP-4 solos o con basal son una opción segura."
                        ]
                    },
                    {
                        "titulo": "Escenarios especiales en piso: esteroides, soporte nutricional y alta hospitalaria",
                        "rotulos": [
                            "Hiperglucemia inducida por glucocorticoides",
                            "Nutrición enteral continua y parenteral",
                            "Prevención de hipoglucemia al suspender nutrición",
                            "Titulación diaria en el pase de visita",
                            "Planeación estructurada del egreso por HbA1c"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-dm2", "Ajustes insulínicos en escenarios hospitalarios de alto riesgo: esteroides, nutrición enteral y transición al alta."),
                        "puntos": [
                            "Los glucocorticoides matutinos (como prednisona) causan glucemia en ayuno casi normal pero hiperglucemia intensa en la tarde y noche. Administrar insulina NPH por la mañana simultáneamente con la prednisona (0.1–0.4 U/kg según dosis) empareja exactamente ambos picos y evita hipoglucemia en la madrugada.",
                            "En nutrición enteral continua se emplea insulina basal (glargina c/24 h o NPH c/8–12 h) más regular correctiva cada 6 h (~1 U por cada 10–15 g de carbohidratos). En nutrición parenteral total (NPT) suele añadirse insulina regular dentro de la misma bolsa para detener ambos aportes simultáneamente si se interrumpe la infusión.",
                            "Regla crítica de seguridad en piso: si se obstruye o suspende bruscamente una sonda de nutrición enteral continua en un paciente que ya recibió insulina basal (glargina o NPH), debe iniciarse de inmediato una infusión de dextrosa al 10 % a la misma velocidad para prevenir hipoglucemia grave.",
                            "En cada pase de visita se titula según las glucemias de 24 horas: aumentar basal 10–20 % si el ayuno persiste >180 mg/dL, ajustar bolos ante picos posprandiales, reducir basal 10–20 % si hay glucemias <100 mg/dL y bajar 20–30 % de inmediato tras cualquier evento <70 mg/dL.",
                            "El egreso se planea guiado por HbA1c de ingreso (solicitar si no hay una en últimos 3 meses): con HbA1c <7.5–8 % retomar terapia ambulatoria optimizada; con 8–10 % intensificar fármacos o agregar basal al 50–80 % de la dosis hospitalaria; con >10 % egresar con basal-bolo o basal + aGLP-1 y cita en 1–2 semanas."
                        ]
                    },
                    {
                        "titulo": "Clasificación, prevención y manejo escalonado de la hipoglucemia",
                        "rotulos": [
                            "Tres niveles ADA de gravedad hipoglucémica",
                            "Regla 15/15 en paciente consciente",
                            "Dextrosa IV y glucagón en hipoglucemia grave",
                            "Trampa de hipoglucemia por sulfonilureas",
                            "Prevención activa en pacientes de alto riesgo"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-dm2", "Protocolo escalonado de rescate ante hipoglucemia niveles 1, 2 y 3 en urgencias y piso de Medicina Interna."),
                        "puntos": [
                            "La ADA clasifica la hipoglucemia en tres niveles: Nivel 1 (<70 y >=54 mg/dL, umbral de alerta para actuar), Nivel 2 (<54 mg/dL, hipoglucemia clínicamente significativa con neuroglucopenia inminente) y Nivel 3 (evento grave con alteración mental o física que requiere ayuda de terceros independientemente del valor).",
                            "En pacientes despiertos con vía oral segura se aplica la regla 15/15: dar 15 g de carbohidratos simples sin grasa (120 mL de jugo o refresco regular, tabletas de glucosa o 3 cucharaditas de azúcar en agua; evitar chocolate o pan dulce porque la grasa retrasa el vaciamiento gástrico), reevaluar glucemia a los 15 minutos, repetir si sigue <70 mg/dL y luego ofrecer una colación con carbohidrato complejo y proteína para sostener la normoglucemia.",
                            "Si hay alteración del estado de alerta, convulsiones o imposibilidad para deglutir, se prohíbe la vía oral por riesgo de broncoaspiración. Con acceso venoso se administran 12.5–25 g de dextrosa IV (25–50 mL al 50 % o, preferiblemente, 125–250 mL al 10 % en infusión rápida por menor riesgo de necrosis por extravasación y menor rebote hiperglucémico) rechecando en 15 min; sin vía venosa se aplica glucagón 1 mg IM/SC o 3 mg intranasal (recordando menor respuesta en cirrosis o desnutrición extrema).",
                            "La hipoglucemia por sulfonilureas —en particular glibenclamida con deterioro renal agudo o crónico— produce recaídas graves durante 24 a 72 horas por metabolitos activos prolongados y secreción endógena de insulina disparada tras bolos aislados de dextrosa. Exige hospitalización obligatoria al menos 24 horas, infusión continua de dextrosa y octreótido (50–100 mcg SC/IV cada 6–8 h) si recurre refractariamente.",
                            "Prevenir hipoglucemia implica reducir insulina al suspender esteroides, al mejorar una sepsis o ante deterioro agudo de TFGe, omitir bolos prandiales durante el ayuno para estudios o cuando no llega la charola de alimentos, evitar sulfonilureas en adultos mayores frágiles y prescribir glucagón de rescate ambulatorio a todo paciente con insulina o hipoglucemia previa."
                        ],
                        "ejercicio": {
                            "pregunta": "Hombre de 74 años con DM2 y TFGe 24 mL/min en glibenclamida ingresa confuso con glucemia de 38 mg/dL; despierta tras un bolo de dextrosa IV con 142 mg/dL y pide alta. ¿Cuál es la conducta segura?",
                            "respuesta": "No egresarlo: los metabolitos activos de glibenclamida en ERC causan hipoglucemia de rebote por 24–48 h. Requiere hospitalización en vigilancia, dextrosa según respuesta, octreótido si recurre y suspensión definitiva de glibenclamida."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Guía operativa de DM2 ambulatoria y hospitalaria para el R1",
                    "columnas": ["Escenario clínico", "Meta o criterio clave", "Conducta farmacológica de elección"],
                    "filas": [
                        ["Diagnóstico ADA", "Ayuno >=126, HbA1c >=6.5%, CTOG 2h >=200, azar >=200 + síntomas", "Confirmar con segunda prueba salvo síntomas clásicos o crisis"],
                        ["DM2 + IC o ERC", "HbA1c <7% (individualizar <8% en frágiles)", "iSGLT2 obligatorio independiente de HbA1c; ajustar metformina según TFGe"],
                        ["DM2 + ECVA / obesidad", "HbA1c <7% y pérdida ponderal sostenida", "aGLP-1 (o tirzepatida) y/o iSGLT2 con beneficio CV demostrado"],
                        ["Hospitalizado comiendo", "Glucemia 140–180 mg/dL (iniciar si >=180)", "Esquema basal-bolo: DTD 0.3–0.5 U/kg/d (50% basal / 50% prandial + correctiva)"],
                        ["Hospitalizado en ayuno", "Glucemia 140–180 mg/dL (sin hipoglucemia)", "Basal-plus: insulina basal (0.2–0.3 U/kg/d) + correctiva c/4–6 h; cero escala móvil sola"],
                        ["Hipoglucemia", "Nivel 1 <70 · Nivel 2 <54 · Nivel 3 ayuda externa", "Consciente: regla 15/15. Inconsciente: dextrosa IV 12.5–25 g o glucagón IM/IN"]
                    ]
                },
                "banderas_rojas": [
                    "Indicar insulina rápida en 'escala móvil' como monoterapia en piso: genera descontrol glucémico severo, infecciones nosocomiales y mayor mortalidad.",
                    "Mantener iSGLT2 o metformina durante enfermedad aguda grave, sepsis, ayuno perioperatorio o caída de TFGe <30 mL/min.",
                    "Dar de alta desde urgencias a un paciente con hipoglucemia por sulfonilureas (especialmente glibenclamida en ERC) tras un solo bolo de dextrosa IV.",
                    "Suspender abruptamente una nutrición enteral o parenteral sin iniciar dextrosa al 10 % cuando ya se aplicó insulina basal."
                ],
                "perlas": [
                    "En pacientes con DM2 y enfermedad cardiovascular, insuficiencia cardiaca o ERC, los iSGLT2 y aGLP-1 se indican por protección orgánica incluso si la HbA1c ya está por debajo de 7.0 %.",
                    "El cálculo estándar de piso es 0.4–0.5 U/kg/día (50 % basal y 50 % prandial), pero baja siempre a 0.2–0.3 U/kg/día en mayores de 70 años, ERC o desnutrición.",
                    "Ante hiperglucemia inducida por prednisona matutina, la insulina NPH administrada al mismo tiempo que el esteroide empareja el pico vespertino mejor que la glargina sola.",
                    "En hipoglucemia grave con vía venosa periférica, 125–250 mL de dextrosa al 10 % logran igual rescate que la dextrosa al 50 % con mucho menor riesgo de extravasación y rebote."
                ]
            },
            "guion": {
                "entrada": "Bienvenidos al bloque de Endocrinología y Metabolismo de Medicina Interna R1. Comenzamos con el tema más cotidiano y decisivo de tu práctica en consulta y hospitalización: la diabetes mellitus tipo 2, desde los criterios ADA 2025/2026 y la protección cardiorrenal hasta el cálculo seguro de insulina basal-bolo y el rescate de la hipoglucemia.",
                "puentes": [
                    "Empecemos revisando con precisión los criterios diagnósticos actuales de la ADA, cuándo debemos confirmar y en qué escenarios clínicos la hemoglobina glucosilada puede engañarnos.",
                    "Ahora definamos metas glucémicas individualizadas según fragilidad y edad, junto con el tamizaje obligatorio de complicaciones microvasculares desde el primer día del diagnóstico.",
                    "Pasemos al corazón del tratamiento ambulatorio moderno: cómo elegir entre metformina, iSGLT2 y agonistas de GLP-1 priorizando la protección del corazón y del riñón.",
                    "Traslademos este conocimiento al pase de visita en piso: por qué la escala móvil sola quedó proscrita y cómo calcular paso a paso un esquema basal-bolo o basal-plus seguro.",
                    "Revisemos a continuación los escenarios hospitalarios que más dudas generan en la guardia: glucocorticoides, nutrición enteral y la planeación ordenada del egreso según la HbA1c.",
                    "Cerraremos con un pilar de seguridad del paciente: la clasificación en tres niveles de la hipoglucemia, la regla 15/15, el rescate intravenoso y el manejo específico de la intoxicación por sulfonilureas."
                ],
                "cierre": "Dominar la DM2 en el R1 significa proteger corazón y riñón en el consultorio, prescribir esquemas fisiológicos basal-bolo en el hospital y anticipar la hipoglucemia antes de que ocurra. Aplica estos cálculos en tu próximo pase de visita."
            },
            "tarjetas": [
                card("¿Cuáles son los 4 criterios diagnósticos de diabetes mellitus según ADA 2025/2026?", "Glucosa en ayuno >=126 mg/dL, HbA1c >=6.5 %, CTOG 2 h >=200 mg/dL o glucosa al azar >=200 mg/dL con síntomas clásicos o crisis hiperglucémica."),
                card("¿En qué condiciones clínicas la HbA1c puede resultar falsamente baja e inválida para diagnosticar DM2?", "Anemia hemolítica, transfusiones recientes, uso de eritropoyetina, ERC en hemodiálisis, sangrado agudo y 2.º–3.er trimestre del embarazo."),
                card("¿Cuál es la meta general de HbA1c en DM2 y cuándo se flexibiliza a <8.0 %?", "Meta general <7.0 %; se flexibiliza a <8.0 % en adultos mayores frágiles, esperanza de vida limitada, comorbilidades múltiples o alto riesgo de hipoglucemia grave."),
                card("¿A partir de qué nivel de TFGe está contraindicada la metformina y en cuál rango debe reducirse a máximo 1,000 mg/día?", "Contraindicada si TFGe <30 mL/min/1.73 m²; entre 30 y 44 mL/min no debe iniciarse y, si ya la toma, limitar a máximo 1,000 mg/día."),
                card("¿Cuándo se debe suspender un iSGLT2 de forma preventiva para evitar CAD euglucémica?", "3 a 4 días antes de una cirugía electiva y de inmediato durante cualquier enfermedad aguda con fiebre, deshidratación, sepsis o ayuno prolongado."),
                card("¿Cuál es la contraindicación absoluta más importante de los agonistas de GLP-1 (semaglutida, liraglutida, tirzepatida)?", "Antecedente personal o familiar de carcinoma medular de tiroides o síndrome de neoplasia endocrina múltiple tipo 2 (NEM-2)."),
                card("¿Cuál es la meta glucémica recomendada para la mayoría de los pacientes hospitalizados con hiperglucemia?", "140 a 180 mg/dL, iniciando insulinoterapia cuando persisten glucemias >=180 mg/dL."),
                card("¿Cómo se calcula y distribuye un esquema hospitalario de insulina basal-bolo en un paciente no crítico que tolera vía oral?", "Dosis total diaria de 0.4–0.5 U/kg/d (0.2–0.3 en ancianos o ERC): 50 % insulina basal y 50 % prandial dividida en 3 alimentos, más correctiva complementaria."),
                card("¿Qué insulina empareja mejor el pico hiperglucémico vespertino inducido por prednisona administrada por la mañana?", "Insulina NPH administrada por la mañana de manera simultánea con la prednisona (0.1–0.4 U/kg), evitando hipoglucemia nocturna."),
                card("¿Cómo se define la hipoglucemia Nivel 1, Nivel 2 y Nivel 3 según la ADA?", "Nivel 1: <70 y >=54 mg/dL (alerta); Nivel 2: <54 mg/dL (clínicamente significativa); Nivel 3: evento grave con alteración mental/física que requiere asistencia de terceros."),
                card("¿En qué consiste la regla 15/15 para tratar hipoglucemia en un paciente consciente?", "Administrar 15 g de carbohidratos simples rápidos, reevaluar glucemia capilar a los 15 minutos, repetir si sigue <70 mg/dL y luego ofrecer una colación compleja."),
                card("¿Por qué un paciente con hipoglucemia por glibenclamida debe hospitalizarse y qué fármaco se usa si recurre pese a dextrosa IV?", "Por metabolitos activos de vida media prolongada (24–72 h, peor en ERC) que provocan hipoglucemia de rebote; si recurre refractariamente se administra octreótido SC/IV.")
            ],
            "preguntas": [
                preg("Un hombre de 52 años asintomático con obesidad acude a revisión anual y presenta glucosa plasmática en ayuno de 134 mg/dL y HbA1c de 6.8 % en la misma toma sanguínea (laboratorio certificado NGSP). ¿Cuál es la interpretación diagnóstica correcta?",
                     ["El diagnóstico de diabetes mellitus está confirmado de inmediato porque dos pruebas distintas superan el umbral en la misma muestra", "Es necesario esperar 3 meses y repetir una curva de tolerancia oral obligatoriamente", "Solo cumple criterios de prediabetes porque no tiene síntomas clásicos", "La HbA1c no sirve para diagnóstico de diabetes mellitus"], 0,
                     "Según la ADA, dos resultados anormales de pruebas diferentes en la misma muestra (ayuno >=126 mg/dL y HbA1c >=6.5 %) confirman el diagnóstico sin requerir una cita adicional."),
                preg("Mujer de 66 años con DM2, insuficiencia cardiaca con FEVI 40 % y TFGe de 38 mL/min/1.73 m², actualmente con metformina 1,000 mg/día y HbA1c de 6.9 %. ¿Cuál es el siguiente paso terapéutico de mayor beneficio clínico?",
                     ["No modificar el tratamiento porque la HbA1c ya está por debajo de 7.0 %", "Agregar un inhibidor de SGLT2 (empagliflozina o dapagliflozina) por protección cardiaca y renal demostrada independientemente de la HbA1c", "Agregar pioglitazona 30 mg/día para mejorar la sensibilidad a la insulina", "Sustituir metformina por glibenclamida 5 mg cada 12 horas"], 1,
                     "En DM2 con insuficiencia cardiaca o ERC, los iSGLT2 reducen hospitalizaciones por IC y progresión renal independientemente de la HbA1c basal; la pioglitazona está contraindicada en IC y la glibenclamida causa hipoglucemia en ERC."),
                preg("Un paciente de 76 años, 60 kg, con DM2 y TFGe de 34 mL/min ingresa a piso por celulitis de pierna; tolera adecuadamente la vía oral y presenta glucemias de 240–270 mg/dL. ¿Cuál es el esquema intrahospitalario inicial más apropiado?",
                     ["Indicar únicamente escala móvil de insulina rápida cada 6 horas según glucemia capilar", "Suspender hipoglucemiantes orales e iniciar esquema basal-bolo conservador a 0.3 U/kg/día (18 U/día: 9 U basal y 3 U rápidas preprandiales + correctiva)", "Iniciar esquema basal-bolo a 0.6 U/kg/día (36 U/día) buscando meta de 80–110 mg/dL", "Mantener metformina 2,550 mg/día y agregar glibenclamida hospitalaria"], 1,
                     "En mayores de 70 años o pacientes con ERC se calcula una DTD conservadora de 0.2–0.3 U/kg/día dividida 50 % basal y 50 % prandial con meta de 140–180 mg/dL, proscribiendo la escala móvil aislada."),
                preg("Un paciente hospitalizado con DM2 recibe nutrición enteral continua por sonda nasogástrica y se controla con insulina glargina 24 U cada 24 h más regular correctiva cada 6 h. A las 14:00 h se obstruye la sonda y enfermería suspende la nutrición hasta el día siguiente. ¿Cuál es la indicación inmediata más segura?",
                     ["Mantener vigilancia expectante sin soluciones porque la glargina no causa hipoglucemia", "Aplicar un bolo extra de insulina rápida para evitar hiperglucemia de estrés", "Administrar únicamente solución salina al 0.9 % y medir glucemia al día siguiente", "Iniciar infusión de dextrosa al 10 % a velocidad equivalente al aporte enteral previo y monitorear glucemia capilar estrechamente"], 3,
                     "Si se interrumpe bruscamente la nutrición enteral tras haber administrado insulina basal de acción prolongada, debe sustituirse el aporte calórico con dextrosa IV al 10 % para evitar hipoglucemia grave."),
                preg("Un paciente de 58 años con EPOC exacerbada recibe prednisona 40 mg VO cada mañana a las 08:00 h; presenta glucemias de 112 mg/dL en ayuno, 248 mg/dL a las 14:00 h y 296 mg/dL a las 19:00 h. ¿Qué ajuste insulínico se acopla mejor a este perfil glucémico?",
                     ["Duplicar la dosis de insulina glargina nocturna", "Iniciar únicamente metformina 500 mg por la noche", "Agregar insulina NPH subcutánea por la mañana al mismo tiempo que la prednisona", "Indicar escala móvil exclusivamente a las 03:00 h"], 2,
                     "La insulina NPH matutina tiene su pico farmacocinético a las 4–10 horas, emparejando el pico hiperglucémico vespertino de la prednisona sin provocar hipoglucemia en la madrugada."),
                preg("¿En cuál de los siguientes pacientes con DM2 está formalmente contraindicado el inicio de semaglutida subcutánea?",
                     ["Antecedente personal o familiar de carcinoma medular de tiroides o NEM-2", "Enfermedad cardiovascular aterosclerótica con infarto previo", "Enfermedad renal crónica estadio G3b con albuminuria", "Obesidad grado II con apnea obstructiva del sueño"], 0,
                     "Los agonistas de GLP-1 llevan advertencia y contraindicación absoluta en pacientes con historia personal o familiar de carcinoma medular de tiroides o NEM-2."),
                preg("Durante tu guardia, una paciente hospitalizada con DM2 despierta sudorosa y temblorosa pero alerta y orientada; su glucemia capilar es de 56 mg/dL. ¿Cuál es la conducta de primera línea?",
                     ["Administrar 50 mL de dextrosa al 50 % en bolo IV rápido inmediatamente", "Aplicar la regla 15/15: dar 15 g de carbohidratos simples vía oral y reevaluar glucemia capilar en 15 minutos", "Ofrecer una barra de chocolate con nueces y repetir glucemia en 2 horas", "Suspender definitivamente toda insulina durante el resto del internamiento"], 1,
                     "En una paciente consciente y con vía oral segura, la regla 15/15 con carbohidratos rápidos sin grasa es el tratamiento de elección, evitando la invasión venosa innecesaria."),
                preg("Un paciente de 71 años con DM2 y TFGe de 28 mL/min ingresa inconsciente por hipoglucemia de 32 mg/dL tras tomar glibenclamida; pese a dos bolos de dextrosa al 10 % e infusión continua, vuelve a caer a 48 mg/dL a las 4 horas. ¿Qué fármaco específico corta la secreción endógena de insulina inducida por la sulfonilurea?",
                     ["Glucagón en infusión continua por 48 horas", "Hidrocortisona 100 mg IV cada 6 horas", "Furosemida IV para forzar diuresis", "Octreótido 50–100 mcg SC o IV cada 6–8 horas"], 3,
                     "El octreótido es un análogo de somatostatina que inhibe directamente la liberación pancreática de insulina estimulada por sulfonilureas, evitando episodios recurrentes de hipoglucemia refractaria.")
            ],
            "caso": {
                "titulo": "Guardia en piso de Medicina Interna: descontrol glucémico hospitalario e hipoglucemia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en piso de Medicina Interna a un hombre de 64 años (peso 80 kg) con DM2 de 12 años de evolución, insuficiencia cardiaca (FEVI 38 %) y ERC estadio G3b (TFGe 39 mL/min), hospitalizado por neumonía adquirida en la comunidad. En casa tomaba metformina 850 mg c/8 h y glibenclamida 5 mg c/12 h. Tolera la vía oral, su HbA1c de ingreso es de 8.6 % y sus glucemias iniciales son de 254 y 276 mg/dL sin cetosis. ¿Qué conducta glucémica indicas al ingreso?",
                        "opciones": [
                            {"t": "Suspender metformina y glibenclamida al ingreso e iniciar esquema basal-bolo conservador (0.3 U/kg/d = 24 U/día: 12 U basal + 4 U rápidas antes de cada alimento + correctiva complementaria) con meta de 140–180 mg/dL", "ok": True, "ir": "n2", "fb": "Excelente decisión clínica. Suspendes fármacos de riesgo en hospitalización aguda con ERC e instauras un esquema fisiológico basal-bolo ajustado por TFGe <60 mL/min."},
                            {"t": "Mantener su metformina y glibenclamida habituales y añadir escala móvil de insulina regular cada 6 horas si supera 200 mg/dL", "ok": False, "ir": "n1", "fb": "Error de seguridad: la metformina en dosis alta con TFGe 39 y neumonía conlleva riesgo de acidosis láctica, la glibenclamida provoca hipoglucemia grave en ERC y la escala móvil no corrige la hiperglucemia basal."},
                            {"t": "Indicar exclusivamente escala móvil de insulina rápida cada 6 horas y observar 48 horas antes de decidir si requiere insulina basal", "ok": False, "ir": "n1", "fb": "Conducta proscrita: la escala móvil aislada produce descontrol glucémico persistente y empeora el pronóstico infeccioso intrahospitalario."}
                        ]
                    },
                    "n2": {
                        "texto": "Al tercer día de internamiento la neumonía mejora notablemente, pero el paciente queda en ayuno desde medianoche para una ecocardiografía transesofágica programada a las 10:00 h. A las 07:30 h enfermería te llama porque el paciente está sudoroso, pálido y algo lento para responder (pero despierto y capaz de deglutir); la glucemia capilar es de 52 mg/dL. ¿Cuál es tu manejo inmediato y qué ajuste realizas a su esquema de insulina?",
                        "opciones": [
                            {"t": "Aplicar de inmediato 15 g de glucosa/dextrosa (o 125 mL de dextrosa al 10 % IV dado el ayuno para procedimiento), reevaluar glucemia a los 15 minutos, omitir bolos prandiales durante el ayuno y reducir la insulina basal en 20 % para evitar recurrencia", "ok": True, "ir": "n3", "fb": "Manejo impecable: rescatas una hipoglucemia Nivel 2 sin romper el ayuno del estudio usando dextrosa IV (o reevaluación a 15 min) y corriges la causa reduciendo la basal 20 % al remitir el estrés infeccioso."},
                            {"t": "Dar un vaso de leche con pan dulce y suspender definitivamente toda insulina el resto de la hospitalización", "ok": False, "ir": "n2", "fb": "Doble error: la leche/pan contienen grasa y retrasan la absorción (además rompen el ayuno del procedimiento), y suspender toda la insulina provocará rebote hiperglucémico grave."},
                            {"t": "Esperar 30 minutos a que termine el estudio y entonces medir otra glucemia capilar", "ok": False, "ir": "n2", "fb": "Peligroso: una hipoglucemia Nivel 2 (<54 mg/dL) sintomática exige rescate inmediato antes de progresar a convulsiones, arritmia o coma."}
                        ]
                    },
                    "n3": {
                        "texto": "Dos días después el paciente se encuentra estable, afebril, comiendo bien y listo para egresar. Recuerdas que tiene DM2 con HbA1c de 8.6 %, IC con FEVI 38 % y TFGe de 39 mL/min. ¿Cuál es la mejor prescripción antidiabética al alta?",
                        "opciones": [
                            {"t": "Suspender definitivamente la glibenclamida, ajustar metformina a máximo 1,000 mg/día (por TFGe 30–44), iniciar un iSGLT2 (empagliflozina o dapagliflozina) por protección cardiaca y renal, valorar insulina basal domiciliaria reducida (o aGLP-1) con cita en 1–2 semanas y educación en hipoglucemia", "ok": True, "ir": "fin", "fb": "Egreso de nivel especialista: eliminas la sulfonilurea peligrosa en ERC, respetas el tope renal de metformina e incorporas terapia fundacional cardiorrenal con seguimiento estrecho."},
                            {"t": "Reanudar exactamente su esquema previo (metformina 2,550 mg/d + glibenclamida 10 mg/d) porque ya lo conoce", "ok": False, "ir": "n3", "fb": "Inaceptable: mantiene una dosis nefrotóxica/riesgosa de metformina, expone a hipoglucemia grave por glibenclamida y priva al paciente de protección cardiorrenal."},
                            {"t": "Indicar pioglitazona 30 mg/día y saxagliptina 5 mg/día para evitar inyecciones", "ok": False, "ir": "n3", "fb": "Contraindicado: tanto la pioglitazona como la saxagliptina aumentan el riesgo de descompensación y hospitalización por insuficiencia cardiaca."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia. Integraste el cálculo basal-bolo ajustado a ERC, el rescate seguro de hipoglucemia Nivel 2 en ayuno y la transición al alta centrada en protección cardiorrenal."
                    }
                }
            },
            "guias": [
                {"nombre": "ADA — Standards of Care in Diabetes 2025 (Diagnosis, Pharmacologic Approaches & Hospital Care)", "anio": 2025, "url": "https://diabetesjournals.org/care/issue/48/Supplement_1"},
                {"nombre": "Endocrine Society — Management of Hyperglycemia in Hospitalized Adult Patients in Non-Critical Care Settings", "anio": 2022, "url": "https://academic.oup.com/jcem/article/107/8/2101/6605637"},
                {"nombre": "KDIGO — Clinical Practice Guideline for Diabetes Management in Chronic Kidney Disease", "anio": 2022, "url": "https://kdigo.org/guidelines/diabetes-ckd/"},
                {"nombre": "ADA — Glycemic Goals and Hypoglycemia: Standards of Care in Diabetes", "anio": 2025, "url": "https://diabetesjournals.org/care/article/48/Supplement_1/S128/157561/"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b4-crisis-hiperglucemicas",
            "numero": 2,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Crisis hiperglucémicas",
            "subtitulo": "Criterios ADA/EASD 2024 de CAD y EHH, CAD euglucémica, reanimación hídrica, candado de potasio, insulina IV y traslape subcutáneo",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Criterios CAD vs EHH (ADA/EASD 2024), CAD euglucémica, reanimación hídrica, candado de potasio e insulina IV con traslape SC",
            "preguntaInicial": "Ingresa a urgencias una mujer de 48 años usuaria de empagliflozina con dolor abdominal, polipnea, glucemia de 218 mg/dL, pH venoso 7.18, HCO3 11 mEq/L, beta-hidroxibutirato 4.8 mmol/L y potasio sérico de 3.1 mEq/L: ¿cuál es el diagnóstico exacto y qué orden terapéutica está estrictamente prohibida antes de corregir el potasio?",
            "resumen": {
                "intro": "La cetoacidosis diabética (CAD) y el estado hiperosmolar hiperglucémico (EHH) son las dos emergencias metabólicas más graves de la diabetes mellitus y motivo cotidiano de ingreso a urgencias y terapia intensiva en el primer año de Medicina Interna. El Consenso Internacional ADA/EASD 2024 actualizó sus criterios diagnósticos e integró de forma explícita la CAD euglucémica. Su mortalidad suele depender menos de la cifra inicial de glucosa y más de errores evitables del protocolo: violar el candado de potasio, apagar la insulina antes de cerrar la brecha aniónica o no traslapar la insulina subcutánea.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología y diferenciación diagnóstica CAD vs EHH (Consenso ADA/EASD 2024)",
                        "rotulos": [
                            "Mecanismo compartido y divergencia cetogénica",
                            "Criterios diagnósticos actuales de CAD",
                            "Criterios diagnósticos actuales de EHH",
                            "Síndromes mixtos CAD-EHH",
                            "CAD euglucémica asociada a iSGLT2"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-cad-ehh-fisiopat", "Fisiopatología comparada de la cetoacidosis diabética (CAD) y el estado hiperosmolar hiperglucémico (EHH): lipólisis, cetogénesis y diuresis osmótica."),
                        "puntos": [
                            "Ambas crisis nacen de deficiencia severa de insulina más exceso de hormonas contrarreguladoras (glucagón, catecolaminas, cortisol). En CAD la insulinopenia profunda desata lipólisis y cetogénesis hepática (beta-hidroxibutirato y acetoacetato) con acidosis de brecha aniónica elevada. En EHH persiste insulina portal residual suficiente para frenar la cetogénesis, pero no para impedir hiperglucemia extrema y deshidratación masiva (déficit de 8–10 L).",
                            "El Consenso ADA/EASD 2024 define CAD por glucosa >=200 mg/dL (o antecedente de diabetes en formas euglucémicas), beta-hidroxibutirato >=3.0 mmol/L (o cetonuria >=2+) y acidosis metabólica con pH <7.3 y/o bicarbonato <18 mEq/L. Se clasifica en leve (pH 7.25–7.30, alerta), moderada (pH 7.0–7.24) y grave (pH <7.0, HCO3 <10 o estupor/coma).",
                            "En el EHH los criterios 2024 exigen glucosa >=600 mg/dL, osmolaridad sérica efectiva >=300 mOsm/kg (2×Na + Glucosa/18; osmolaridad total >=320) y ausencia de cetoacidosis significativa (pH >=7.3, HCO3 >=15–18 mEq/L y beta-hidroxibutirato <3.0 mmol/L). Afecta sobre todo a adultos mayores con DM2, produce mayor deterioro neurológico y conlleva mortalidad de 10–20 %.",
                            "Hasta 20–30 % de los pacientes debutan con cuadros mixtos CAD-EHH, combinando osmolaridad efectiva >300 mOsm/kg y acidosis cetósica franca. Identificarlos obliga a integrar reposición hídrica generosa con cierre estricto de la cetogénesis mediante insulina continua.",
                            "La CAD euglucémica cursa con acidosis de brecha aniónica elevada y beta-hidroxibutirato >=3.0 mmol/L pese a glucemia <200–250 mg/dL. Su detonante principal son los iSGLT2 (empagliflozina, dapagliflozina, canagliflozina), seguidos de embarazo, ayuno prolongado, hepatopatía y alcohol. Se trata con el protocolo completo de CAD agregando dextrosa desde el inicio."
                        ]
                    },
                    {
                        "titulo": "Evaluación inicial en urgencias, precipitantes y fórmulas indispensables",
                        "rotulos": [
                            "Búsqueda dirigida de factores precipitantes",
                            "Panel de laboratorio inicial y gasometría venosa",
                            "Ventaja del beta-hidroxibutirato sobre cetonuria",
                            "Sodio corregido y osmolaridad efectiva",
                            "Brecha aniónica corregida por albúmina"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-crisis-hipergluc", "Secuencia clínica de urgencias en CAD y EHH: diferenciación diagnóstica, fórmulas críticas y protocolo escalonado."),
                        "puntos": [
                            "Siempre rastrea el factor precipitante: infecciones (causa #1: neumonía, IVU, pie diabético; la CAD puede cursar sin fiebre), omisión de insulina, isquemia aguda (IAM silencioso, EVC, isquemia mesentérica), fármacos (esteroides, iSGLT2, tiazidas, antipsicóticos atípicos, cocaína) y debut de DM1.",
                            "El panel inicial incluye glucosa, electrolitos (Na, K, Cl, P, Mg), creatinina/urea, BH (la CAD induce leucocitosis reactiva de 10,000–15,000/mcL; >25,000 sugiere infección), EGO, ECG de 12 derivaciones (buscar hiperkalemia e isquemia silente) y cultivos dirigidos. La gasometría VENOSA es equivalente a la arterial para pH y HCO3 (diferencia ~0.03), reservando arterial si hay hipoxemia.",
                            "El beta-hidroxibutirato sanguíneo es superior a las tiras de cetonuria (reacción de nitroprusiato). En CAD aguda predomina el beta-hidroxibutirato (3:1 a 10:1 sobre acetoacetato), pero el nitroprusiato solo detecta acetoacetato; al mejorar la CAD, el beta-hidroxibutirato se oxida a acetoacetato y mantiene la cetonuria falsamente positiva.",
                            "Calcula siempre dos fórmulas clave: sodio corregido = Na medido + 1.6 × [(Glucosa - 100) / 100] (factor 2.4 si glucosa >400 mg/dL); y osmolaridad sérica efectiva = 2 × Na medido + (Glucosa / 18), excluyendo la urea porque difunde libremente y no ejerce tonicidad efectiva.",
                            "Calcula la brecha aniónica = Na medido - (Cl + HCO3) (normal 8–12 mEq/L) corrigiendo por hipoalbuminemia (+2.5 mEq/L por cada 1 g/dL de albúmina debajo de 4.0). Recuerda que la acidosis causa dolor abdominal e hiperamilasemia inespecífica; sospecha pancreatitis real solo si el dolor persiste tras corregir la acidosis o lipasa >3× LSN con imagen."
                        ]
                    },
                    {
                        "titulo": "Pilar 1 y Pilar 2: Reanimación hídrica y el candado obligatorio de potasio",
                        "rotulos": [
                            "Expansión inicial de volumen intravascular",
                            "Elección posterior según sodio corregido",
                            "Déficit corporal total oculto de potasio",
                            "Candado obligatorio de potasio antes de insulina",
                            "Protocolo de reposición según rango de K+"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-crisis-hipergluc", "Candado de seguridad de potasio y algoritmo de hidratación inicial en crisis hiperglucémicas."),
                        "puntos": [
                            "La reanimación hídrica es el primer paso porque restaura el volumen intravascular y la perfusión renal, reduce hormonas contrarreguladoras y desciende la glucemia incluso antes de iniciar insulina. Se administran 15–20 mL/kg (~1,000 mL) de NaCl 0.9 % o cristaloides balanceados (Ringer lactato/Plasma-Lyte, avalados en 2024 por reducir acidosis hiperclorémica y acelerar ligeramente la resolución) durante la primera hora.",
                            "Posteriormente se infunden 250–500 mL/h ajustados a hemodinamia, gasto urinario y comorbilidades (en adultos mayores, insuficiencia cardiaca o ERC avanzada emplear volúmenes cautelosos guiados por exploración pulmonar y ultrasonido a la cabecera). La solución posterior depende del sodio corregido: si es normal o alto (>=135 mEq/L) cambiar a NaCl 0.45 %; si es bajo (<135 mEq/L) mantener NaCl 0.9 % o cristaloide balanceado.",
                            "Pese a un potasio sérico inicial normal o alto por desplazamiento desde el compartimento intracelular secundario a acidosis, hiperosmolaridad e insulinopenia, existe invariablemente un déficit corporal total profundo de 3 a 5 mEq/kg. Apenas se administran líquidos e insulina, el potasio entra masivamente a las células y puede precipitar paro cardiaco por hipokalemia fulminante.",
                            "CANDADO OBLIGATORIO DE POTASIO: jamás iniciar insulina IV sin conocer el potasio sérico, y está TERMINANTEMENTE PROHIBIDO iniciarla si K <3.3–3.5 mEq/L. En ese escenario se difiere la insulina, se continúan líquidos y se repone KCl a 10–20 mEq/h por vía periférica (o hasta 20–40 mEq/h por acceso venoso central con monitoreo electrocardiográfico continuo) hasta documentar K >=3.5 mEq/L.",
                            "La meta durante todo el protocolo es sostener el potasio sérico estable entre 4.0 y 5.0 mEq/L asegurando gasto urinario adecuado (>=0.5 mL/kg/h): si K está entre 3.5 y 5.2 mEq/L, añadir 20–30 mEq de KCl por cada litro de solución e iniciar insulina; si K >5.2–5.5 mEq/L, iniciar insulina sin KCl inicial y repetir electrolitos a las 2 horas."
                        ],
                        "ejercicio": {
                            "pregunta": "Paciente de 29 años con CAD grave (glucosa 480 mg/dL, pH 7.12, HCO3 9 mEq/L), K+ 3.0 mEq/L y Na medido 130 mEq/L. ¿Cuál es su sodio corregido y qué orden das sobre la insulina?",
                            "respuesta": "Na corregido = 130 + 1.6×3.8 = 136 mEq/L (139 con factor 2.4). NO iniciar insulina porque K+ <3.3–3.5 mEq/L; hidratar y reponer KCl IV primero con monitoreo cardiaco hasta K+ >=3.5 mEq/L."
                        }
                    },
                    {
                        "titulo": "Pilar 3: Insulinoterapia IV, adición de dextrosa y terapias adyuvantes",
                        "rotulos": [
                            "Infusión de insulina regular IV en CAD y EHH",
                            "Meta segura de descenso glucémico horario",
                            "Regla obligatoria de agregar dextrosa al 5 %",
                            "Contraindicación rutinaria de bicarbonato",
                            "Criterios estrictos para reposición de fosfato"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-cad-ehh-fisiopat", "Integración del bloqueo cetogénico mediante insulina IV continua y prevención de hipoglucemia con dextrosa oportuna."),
                        "puntos": [
                            "Superado el candado de potasio, se inicia infusión continua de insulina regular IV a 0.1 U/kg/h (sin bolo obligatorio si la infusión empieza de inmediato). En EHH puro sin cetosis se prioriza hidratación y suele iniciarse insulina a 0.05 U/kg/h; en CAD leve-moderada no complicada se aceptan protocolos de análogos rápidos SC cada 1–2 h.",
                            "El descenso glucémico seguro es de 50–75 mg/dL por hora. Si cae menos de 50 mg/dL/h con hidratación adecuada, duplicar velocidad de infusión; evitar descensos bruscos (>100 mg/dL/h) en EHH por riesgo de cambios osmóticos neurológicos.",
                            "REGLA DE LA DEXTROSA: cuando la glucosa baja de 250 mg/dL en CAD (o de 300 mg/dL en EHH), NUNCA suspender la insulina si persiste acidosis/cetosis; cambiar soluciones a dextrosa 5 % con NaCl 0.45 % y reducir insulina a 0.05 U/kg/h para sostener glucemia en 150–200 mg/dL (CAD) o 200–250 (EHH) hasta resolver.",
                            "El bicarbonato de sodio NO se usa de rutina porque agrava hipokalemia, desvía la curva de oxihemoglobina y provoca acidosis paradójica del SNC. Se considera únicamente si pH <6.9–7.0 (100 mmol NaHCO3 en 400 mL agua estéril + 20 mEq KCl en 2 horas).",
                            "La reposición rutinaria de fosfato tampoco mejora desenlaces y puede inducir hipocalcemia. Se repone cuidadosamente (20–30 mEq de fosfato de potasio en soluciones) solo si el fosfato sérico es <1.0 mg/dL o existe disfunción cardiaca, respiratoria, hemólisis o rabdomiólisis."
                        ]
                    },
                    {
                        "titulo": "Monitoreo estrecho, criterios de resolución y transición a insulina SC",
                        "rotulos": [
                            "Frecuencia de monitoreo clínico y bioquímico",
                            "Criterios ADA/EASD 2024 de resolución de CAD",
                            "Criterios de resolución completa de EHH",
                            "Regla de oro del traslape SC de 1–2 horas",
                            "Cálculo del régimen subcutáneo post-crisis"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-crisis-hipergluc", "Criterios de resolución metabólica y protocolo de traslape de 1 a 2 horas hacia insulina basal subcutánea."),
                        "puntos": [
                            "En hoja de flujo horaria se vigila glucemia capilar cada 1 hora, y cada 2 a 4 horas se miden electrolitos, brecha aniónica, creatinina, gasometría venosa y beta-hidroxibutirato capilar, junto con estado neurológico (Glasgow), signos vitales y gasto urinario horario.",
                            "Criterios ADA/EASD 2024 de resolución de CAD: glucemia <200 mg/dL más al menos dos de los siguientes: beta-hidroxibutirato <0.6 mmol/L, pH venoso >=7.3 y bicarbonato >=18 mEq/L (confirmando brecha aniónica <=12 mEq/L). Nunca declarar resolución solo por glucemia normal si persiste acidosis.",
                            "En el EHH la resolución exige osmolaridad sérica efectiva <300 mOsm/kg, recuperación del estado mental basal, estabilidad hemodinámica, gasto urinario adecuado (>=0.5 mL/kg/h) y glucemia estabilizada por debajo de 250 mg/dL.",
                            "REGLA DEL TRASLAPE OBLIGATORIO: la insulina regular IV tiene vida media de 5–7 minutos y la basal SC tarda 1–2 horas en absorberse. Al resolver la crisis y tolerar vía oral, se aplica insulina basal subcutánea 1 a 2 horas ANTES de apagar la bomba IV; apagarla sin traslape provoca rebote rápido de CAD.",
                            "Para calcular la dosis SC post-crisis (o basal temprana de 0.15–0.3 U/kg durante la infusión): si usaba insulina con buen control previo, retomar su esquema; si es virgen a insulina, iniciar basal-bolo a 0.5–0.6 U/kg/d (0.3–0.4 en ancianos/ERC) o al 80 % de la dosis IV de 24 h."
                        ]
                    },
                    {
                        "titulo": "Complicaciones del tratamiento y prevención de recurrencias",
                        "rotulos": [
                            "Hipoglucemia e hipokalemia iatrogénicas",
                            "Edema cerebral: alarma neurológica",
                            "Acidosis hiperclorémica sin brecha aniónica",
                            "Profilaxis antitrombótica en EHH y CAD",
                            "Educación de días de enfermedad al egreso"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-crisis-hipergluc", "Vigilancia de complicaciones iatrogénicas durante la reanimación y medidas de prevención secundaria al alta."),
                        "puntos": [
                            "Las complicaciones iatrogénicas más frecuentes son completamente prevenibles: hipoglucemia (por retrasar la adición de dextrosa cuando la glucemia baja de 250 mg/dL o no ajustar la bomba) e hipokalemia arritmogénica grave (por violar el candado de potasio o espaciar demasiado el control de electrolitos cada 2–4 horas).",
                            "El edema cerebral es infrecuente en adultos (<1 %) pero catastrófico, sobre todo en adolescentes y jóvenes con CAD grave: sospecharlo ante cefalea súbita intensa, deterioro del sensorio tras mejoría inicial, bradicardia inapropiada, hipertensión (tríada de Cushing) o anisocoria. Tratar de inmediato sin esperar tomografía elevando la cabecera 30°, reduciendo líquidos y administrando manitol IV 0.5–1 g/kg o solución salina hipertónica al 3 %.",
                            "Los grandes volúmenes de NaCl 0.9 % (154 mEq/L de cloro) generan acidosis metabólica hiperclorémica con brecha aniónica NORMAL que mantiene bajo el HCO3 aunque la cetosis ya resolvió por completo. Guiarse por brecha aniónica y beta-hidroxibutirato —y emplear cristaloides balanceados— evita prolongar innecesariamente la infusión de insulina IV.",
                            "La deshidratación extrema, la hiperviscosidad sanguínea y la inflamación convierten al EHH (y a la CAD grave) en estados altamente protrombóticos con riesgo elevado de trombosis venosa profunda, tromboembolia pulmonar, evento vascular cerebral e infarto mesentérico. Indicar tromboprofilaxis farmacológica con heparina de bajo peso molecular o no fraccionada desde el ingreso salvo contraindicación hemorrágica.",
                            "Antes del egreso instruir en 'reglas de días de enfermedad': recalcar que la insulina basal NUNCA debe suspenderse por falta de apetito durante una infección, enseñar cuándo medir glucosa y cetonas (cada 2–4 h si glucemia >250 mg/dL o ante náusea/vómito), mantener hidratación oral con electrolitos y suspender temporalmente los iSGLT2 ante infección aguda, diarrea o cirugía."
                        ],
                        "ejercicio": {
                            "pregunta": "Tras 10 h de NaCl 0.9 % e insulina IV por CAD, el paciente tiene glucosa 175 mg/dL, pH 7.31, HCO3 15, Na 140, Cl 117, brecha aniónica 8 y BHB 0.4 mmol/L. ¿Por qué sigue bajo el HCO3 y qué decides?",
                            "respuesta": "La CAD ya resolvió (brecha aniónica 8 y BHB <0.6); el HCO3 en 15 refleja acidosis hiperclorémica por NaCl 0.9 %. Ya puede iniciarse la transición a insulina SC con traslape de 1–2 horas."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa diagnóstica y protocolo terapéutico CAD vs EHH (ADA/EASD 2024)",
                    "columnas": ["Parámetro", "Cetoacidosis diabética (CAD)", "Estado hiperosmolar hiperglucémico (EHH)"],
                    "filas": [
                        ["Glucosa plasmática", ">=200 mg/dL (o <200 en CAD euglucémica con DM)", ">=600 mg/dL"],
                        ["pH venoso / HCO3", "pH <7.3 y/o HCO3 <18 mEq/L", "pH >=7.3 y HCO3 >=15–18 mEq/L"],
                        ["Beta-hidroxibutirato", ">=3.0 mmol/L (o cetonuria >=2+)", "<3.0 mmol/L (ausente o leve)"],
                        ["Osmolaridad efectiva", "Variable (habitualmente <300 mOsm/kg)", ">=300 mOsm/kg (2×Na + Glu/18)"],
                        ["Inicio de dextrosa 5%", "Al descender glucosa <250 mg/dL (meta 150–200)", "Al descender glucosa <300 mg/dL (meta 200–250)"],
                        ["Resolución y traslape", "Glu <200 + >=2: BHB <0.6, pH >=7.3, HCO3 >=18; basal SC 1–2 h antes", "Osmolaridad <300 + alerta basal + diuresis; basal SC 1–2 h antes"]
                    ]
                },
                "banderas_rojas": [
                    "Iniciar infusión de insulina IV con potasio sérico <3.3–3.5 mEq/L o sin haber verificado primero el resultado de potasio.",
                    "Descartar CAD en un usuario de iSGLT2, embarazada o paciente en ayuno solo porque la glucemia está por debajo de 200–250 mg/dL (CAD euglucémica).",
                    "Suspender la infusión de insulina IV en cuanto la glucemia baja de 250 mg/dL sin haber resuelto la cetosis, o desconectar la bomba sin traslapar insulina basal SC 1–2 horas antes.",
                    "Administrar bicarbonato de sodio de forma rutinaria con pH >=7.0 o guiar la resolución de la CAD únicamente por tiras reactivas de cetonuria."
                ],
                "perlas": [
                    "El candado de potasio es innegociable: si K <3.3–3.5 mEq/L se difiere la insulina y se repone KCl primero; la meta durante todo el protocolo es K entre 4.0 y 5.0 mEq/L.",
                    "El beta-hidroxibutirato sanguíneo es el marcador más fiel tanto para diagnosticar (>=3.0 mmol/L) como para confirmar la resolución (<0.6 mmol/L) de la CAD.",
                    "Cuando la glucemia cae por debajo de 250 mg/dL en CAD, se agrega dextrosa al 5 % y se baja la insulina a 0.05 U/kg/h, pero NUNCA se apaga la insulina hasta cerrar la brecha aniónica.",
                    "Los cristaloides balanceados reducen la acidosis metabólica hiperclorémica iatrogénica que frecuentemente confunde el criterio de bicarbonato al final del tratamiento."
                ]
            },
            "guion": {
                "entrada": "En esta segunda lección del bloque de Endocrinología abordaremos dos verdaderas emergencias de guardia en Medicina Interna: la cetoacidosis diabética y el estado hiperosmolar hiperglucémico, actualizados al Consenso Internacional ADA/EASD 2024.",
                "puentes": [
                    "Comencemos diferenciando la fisiopatología y los nuevos umbrales diagnósticos de CAD, EHH, cuadros mixtos y la cada vez más frecuente CAD euglucémica por iSGLT2.",
                    "Pasemos a la evaluación inicial en urgencias: cómo rastrear el factor precipitante, qué estudios pedir y las fórmulas exactas de sodio corregido, osmolaridad efectiva y brecha aniónica.",
                    "Ahora entremos a los dos primeros pilares salvavidas: la reanimación hídrica escalonada y el candado obligatorio de potasio antes de tocar la bomba de insulina.",
                    "A continuación revisaremos el tercer pilar: la infusión de insulina regular intravenosa, el momento exacto para añadir dextrosa al 5 % y por qué evitamos el bicarbonato de rutina.",
                    "Después analizaremos los criterios de resolución del Consenso 2024 y la regla de oro del traslape subcutáneo de una a dos horas para evitar rebotes.",
                    "Para cerrar, identificaremos las complicaciones iatrogénicas del manejo, la tromboprofilaxis obligatoria y la educación de días de enfermedad que previene reingresos."
                ],
                "cierre": "Si recuerdas la secuencia ordenada —hidratar, verificar el candado de potasio, infundir insulina IV agregando dextrosa oportunamente y traslapar 1 a 2 horas antes de apagar la bomba— manejarás con total seguridad cualquier crisis hiperglucémica en tu guardia."
            },
            "tarjetas": [
                card("¿Cuáles son los criterios diagnósticos de CAD según el Consenso ADA/EASD 2024?", "Glucosa >=200 mg/dL (o antecedente de DM en formas euglucémicas), beta-hidroxibutirato >=3.0 mmol/L (o cetonuria >=2+) y pH <7.3 y/o HCO3 <18 mEq/L."),
                card("¿Cuáles son los criterios diagnósticos de EHH según el Consenso ADA/EASD 2024?", "Glucosa >=600 mg/dL, osmolaridad sérica efectiva >=300 mOsm/kg y ausencia de cetoacidosis significativa (pH >=7.3, HCO3 >=15–18 mEq/L y BHB <3.0 mmol/L)."),
                card("¿Qué fármacos antidiabéticos son hoy la causa principal de cetoacidosis diabética euglucémica?", "Los inhibidores de SGLT2 (empagliflozina, dapagliflozina, canagliflozina), que mantienen glucosuria constante enmascarando glucemias <200–250 mg/dL."),
                card("¿Cuál es la fórmula del sodio corregido por hiperglucemia?", "Na corregido = Na medido + 1.6 × [(Glucosa - 100) / 100] (usando factor 2.4 cuando la glucosa supera 400 mg/dL)."),
                card("¿Cuál es la fórmula de la osmolaridad sérica efectiva y por qué se excluye la urea?", "2 × Na medido + (Glucosa / 18); la urea se excluye porque atraviesa libremente las membranas celulares y no ejerce tonicidad efectiva."),
                card("¿En qué consiste el candado obligatorio de potasio en el protocolo de CAD/EHH?", "Jamás iniciar insulina IV si K sérico <3.3–3.5 mEq/L; se debe diferir la insulina y reponer KCl primero hasta alcanzar K >=3.5 mEq/L."),
                card("¿Cuál es la meta de potasio sérico durante el tratamiento de una crisis hiperglucémica?", "Mantener K sérico entre 4.0 y 5.0 mEq/L (agregando 20–30 mEq de KCl/L cuando K está entre 3.5 y 5.2 mEq/L y hay diuresis adecuada)."),
                card("¿Qué debe hacerse cuando la glucemia baja de 250 mg/dL en CAD (o de 300 mg/dL en EHH) si la crisis aún no resuelve?", "NO suspender la insulina; agregar dextrosa al 5 % a las soluciones y reducir la infusión de insulina a 0.05 U/kg/h para sostener glucemia en 150–200 mg/dL (CAD) o 200–250 (EHH)."),
                card("¿Cuál es la única indicación aceptada para considerar bicarbonato de sodio IV en CAD?", "Acidosis extrema potencialmente mortal con pH <6.9–7.0 (100 mmol de NaHCO3 en 400 mL de agua estéril + 20 mEq KCl en 2 h)."),
                card("¿Por qué el beta-hidroxibutirato sanguíneo es superior a las tiras de cetonuria para vigilar la resolución de la CAD?", "Porque las tiras solo miden acetoacetato y, al mejorar la CAD, el beta-hidroxibutirato se convierte en acetoacetato dando cetonuria falsamente persistente."),
                card("¿Cuánto tiempo antes de suspender la infusión de insulina regular IV debe aplicarse la primera dosis de insulina basal SC?", "1 a 2 horas antes (traslape obligatorio), pues la vida media de la insulina regular IV es de apenas 5 a 7 minutos."),
                card("¿Qué complicación metabólica provocada por grandes volúmenes de NaCl 0.9 % mantiene bajo el HCO3 pese a que la brecha aniónica ya normalizó?", "Acidosis metabólica hiperclorémica sin brecha aniónica, prevenible empleando cristaloides balanceados.")
            ],
            "preguntas": [
                preg("Mujer de 54 años con DM2 en tratamiento con dapagliflozina ingresa por vómitos y disnea tras 3 días con gastroenteritis. Presenta glucemia de 188 mg/dL, pH venoso 7.16, HCO3 10 mEq/L, Na 136, Cl 102 y beta-hidroxibutirato de 5.1 mmol/L. ¿Cuál es el diagnóstico y la primera clave terapéutica específica?",
                     ["Descartar CAD por glucemia <200 mg/dL y tratar únicamente con antieméticos", "Acidosis láctica pura; contraindicar insulina y administrar bicarbonato en bolo", "Cetoacidosis diabética euglucémica inducida por iSGLT2; iniciar líquidos, verificar potasio e infundir insulina IV junto con dextrosa desde el inicio", "Estado hiperosmolar hiperglucémico en fase inicial"], 2,
                     "Los iSGLT2 causan CAD euglucémica con glucemias <200–250 mg/dL; requiere el protocolo completo de CAD añadiendo dextrosa desde el principio para poder administrar insulina y frenar la cetogénesis."),
                preg("Un paciente con CAD grave tiene al ingreso glucosa de 510 mg/dL, pH 7.11, HCO3 8 mEq/L, Na 132 mEq/L y K sérico de 3.2 mEq/L. Ya recibió 1,000 mL de cristaloide. ¿Cuál es la siguiente orden prioritaria?",
                     ["Iniciar inmediatamente insulina regular IV a 0.1 U/kg/h y repetir K en 4 horas", "Administrar 2 ámpulas de bicarbonato de sodio IV en bolo", "Diferir el inicio de insulina IV y reponer KCl intravenoso con monitoreo ECG continuo hasta alcanzar K >=3.5 mEq/L", "Aplicar insulina glargina 40 U SC y esperar respuesta"], 2,
                     "Con K <3.3–3.5 mEq/L está prohibido iniciar insulina porque el desplazamiento intracelular precipitaría hipokalemia mortal y paro cardiaco."),
                preg("Hombre de 72 años con DM2 ingresa somnoliento tras 6 días de diarrea e ingesta pobre. Laboratorios: glucosa 810 mg/dL, Na medido 146 mEq/L, K 4.4 mEq/L, BUN 62 mg/dL, pH venoso 7.36, HCO3 21 mEq/L y beta-hidroxibutirato 0.8 mmol/L. ¿Cuál es su osmolaridad sérica efectiva aproximada y su diagnóstico?",
                     ["337 mOsm/kg — Estado hiperosmolar hiperglucémico (EHH)", "292 mOsm/kg — Hiperglucemia simple no complicada", "360 mOsm/kg — Cetoacidosis diabética grave", "270 mOsm/kg — Síndrome de secreción inapropiada de ADH"], 0,
                     "Osmolaridad efectiva = 2(146) + 810/18 = 292 + 45 = 337 mOsm/kg (>=300), con glucosa >=600 y sin cetoacidosis significativa: diagnóstico inequívoco de EHH."),
                preg("Un paciente en tratamiento por CAD con insulina regular IV a 7 U/h baja su glucemia de 460 a 228 mg/dL a las 4 horas, pero su pH sigue en 7.21, HCO3 en 13 mEq/L y brecha aniónica en 19 mEq/L. ¿Qué modificación debes ordenar?",
                     ["Suspender inmediatamente la infusión de insulina IV para evitar hipoglucemia", "Agregar dextrosa al 5 % a las soluciones IV y reducir la infusión de insulina a 0.05 U/kg/h manteniendo glucemia entre 150 y 200 mg/dL hasta resolver la acidosis", "Duplicar la infusión de insulina a 14 U/h sin agregar dextrosa", "Cambiar a metformina vía oral y egresar a piso"], 1,
                     "Nunca se suspende la insulina en CAD mientras persista acidosis/brecha aniónica elevada; al bajar de 250 mg/dL se agrega dextrosa al 5 % y se reduce la velocidad de insulina."),
                preg("Tras 14 horas de manejo protocolizado de CAD, un paciente está alerta, tolera vía oral y presenta glucosa de 162 mg/dL, pH venoso 7.35, HCO3 20 mEq/L, brecha aniónica 10 mEq/L y beta-hidroxibutirato 0.3 mmol/L. ¿Cómo realizas la transición a insulina subcutánea?",
                     ["Apagar la bomba de insulina IV y administrar insulina basal SC 4 horas después", "Administrar la primera dosis de insulina basal subcutánea y mantener la infusión de insulina IV durante 1 a 2 horas antes de apagarla", "Suspender la insulina IV y dejar únicamente escala móvil subcutánea por 24 horas", "Mantener la bomba IV 48 horas adicionales hasta que la cetonuria sea completamente negativa"], 1,
                     "El traslape de 1 a 2 horas entre la administración de insulina basal SC y la suspensión de la infusión IV es indispensable para evitar rebote de cetoacidosis."),
                preg("¿En cuál de las siguientes situaciones está justificado administrar bicarbonato de sodio intravenoso en una cetoacidosis diabética?",
                     ["En todo paciente con bicarbonato sérico <15 mEq/L", "En todo paciente con respiración de Kussmaul", "Únicamente cuando el pH es menor a 6.9–7.0", "Siempre que la brecha aniónica supere 20 mEq/L"], 2,
                     "El bicarbonato de rutina empeora la hipokalemia y la acidosis paradójica del SNC; solo se considera en acidemia extrema con pH <6.9–7.0."),
                preg("Un hombre de 24 años con CAD moderada lleva 8 horas recibiendo solución salina al 0.9 % a gran volumen. Su glucosa es 180 mg/dL, beta-hidroxibutirato 0.4 mmol/L, Na 141, Cl 118, HCO3 15 mEq/L (brecha aniónica 8 mEq/L). ¿Qué fenómeno explica el bicarbonato persistente en 15 mEq/L?",
                     ["Resistencia absoluta a la insulina", "Acidosis metabólica hiperclorémica sin brecha aniónica inducida por el alto contenido de cloro del NaCl 0.9 %", "Fracaso hepático fulminante", "Error del glucómetro capilar"], 1,
                     "La brecha aniónica normalizada (8 mEq/L) y el BHB <0.6 mmol/L demuestran que la cetosis ya resolvió; el cloro elevado (118 mEq/L) explica la acidosis hiperclorémica secundaria al NaCl 0.9 %."),
                preg("¿Por qué los pacientes hospitalizados por estado hiperosmolar hiperglucémico (EHH) requieren tromboprofilaxis farmacológica sistemática salvo contraindicación?",
                     ["Porque la insulina intravenosa induce agregación plaquetaria masiva", "Porque el bicarbonato produce trombosis arterial", "Porque la hiperosmolaridad solo afecta al sistema nervioso central", "Porque la deshidratación extrema, la hiperviscosidad y la inflamación generan un estado protrombótico con alto riesgo de TEV y eventos arteriales"], 3,
                     "La deshidratación grave y la hiperviscosidad del EHH aumentan marcadamente el riesgo de trombosis venosa y arterial, haciendo mandatoria la profilaxis con heparina.")
            ],
            "caso": {
                "titulo": "Urgencias nocturnas: cetoacidosis diabética euglucémica con trampa de potasio",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 02:00 h recibes en urgencias a una mujer de 51 años con DM2 (70 kg) en tratamiento con metformina y empagliflozina. Acude por 48 horas de fiebre, disuria, náusea, vómito y dolor abdominal difuso. Signos vitales: TA 94/58 mmHg, FC 118 lpm, FR 28 rpm profunda, Temp 38.3 °C. Laboratorios iniciales: glucosa 212 mg/dL, pH venoso 7.17, HCO3 11 mEq/L, Na 135, Cl 100, K 3.1 mEq/L, beta-hidroxibutirato 4.9 mmol/L y EGO con piuria intensa. ¿Cuál es tu diagnóstico y primera acción terapéutica?",
                        "opciones": [
                            {"t": "Diagnosticar CAD euglucémica precipitada por pielonefritis e iSGLT2; iniciar hidratación vigorosa (cristaloide 15–20 mL/kg en 1.ª h), antibiótico empírico IV, suspender empagliflozina y REPONER KCl IV DIFIRIENDO LA INSULINA hasta K >=3.5 mEq/L", "ok": True, "ir": "n2", "fb": "Diagnóstico y seguridad impecables. Reconociste la CAD euglucémica por iSGLT2, tratas el foco infeccioso y respetas el candado de potasio (K 3.1 <3.5 mEq/L)."},
                            {"t": "Iniciar de inmediato infusión de insulina regular IV a 7 U/h junto con bicarbonato de sodio IV porque el pH es 7.17", "ok": False, "ir": "n1", "fb": "Doble error letal: iniciar insulina con K de 3.1 mEq/L puede causar paro por hipokalemia fulminante, y el bicarbonato no está indicado con pH >7.0."},
                            {"t": "Descartar CAD porque la glucosa es solo 212 mg/dL y manejarla ambulatoriamente con antibiótico oral", "ok": False, "ir": "n1", "fb": "Error crítico: la paciente tiene acidosis metabólica con brecha aniónica de 24 y beta-hidroxibutirato de 4.9 mmol/L (CAD euglucémica grave)."}
                        ]
                    },
                    "n2": {
                        "texto": "Tras 2 horas de hidratación balanceada y reposición de KCl IV, la TA mejora a 112/68 mmHg, la diuresis es de 60 mL/h, el K sube a 3.9 mEq/L y la glucosa está en 196 mg/dL (con pH 7.19 y BHB 4.4 mmol/L). Es momento de iniciar insulina regular IV a 0.1 U/kg/h (7 U/h). ¿Qué solución debes acompañar obligatoriamente desde este instante?",
                        "opciones": [
                            {"t": "Iniciar infusión de insulina regular IV acompañada DESDE EL INICIO de solución con dextrosa al 5 % (más 20–30 mEq/L de KCl) para sostener glucemia en 150–200 mg/dL mientras se depura la cetosis", "ok": True, "ir": "n3", "fb": "Exacto. Al estar ya por debajo de 250 mg/dL en una CAD euglucémica, se requiere dextrosa al 5 % concomitante desde el inicio de la insulina junto con mantenimiento de potasio."},
                            {"t": "Infundir insulina regular IV a 0.1 U/kg/h exclusivamente con NaCl 0.9 % sin dextrosa hasta que la glucosa baje a 80 mg/dL", "ok": False, "ir": "n2", "fb": "Error grave: con glucosa inicial de 196 mg/dL, infundir insulina sin dextrosa provocará hipoglucemia severa antes de cerrar la brecha aniónica."},
                            {"t": "No iniciar insulina nunca porque la glucosa ya está debajo de 200 mg/dL", "ok": False, "ir": "n2", "fb": "Falso: sin insulina no se frena la lipólisis ni la cetogénesis hepática y la acidosis seguirá empeorando."}
                        ]
                    },
                    "n3": {
                        "texto": "A las 14 horas de manejo, la paciente está afebril, tolerando líquidos claros, con glucosa 168 mg/dL, pH venoso 7.36, HCO3 20 mEq/L, brecha aniónica 10 mEq/L, K 4.3 mEq/L y beta-hidroxibutirato de 0.4 mmol/L (aunque una tira de cetonuria aún marca ++). ¿Cómo ejecutas la salida de la bomba de insulina?",
                        "opciones": [
                            {"t": "Confirmar resolución de la CAD por BHB <0.6, pH >=7.3 y HCO3 >=18 (ignorando la cetonuria residual), administrar insulina basal subcutánea y mantener la infusión de insulina IV durante 1 a 2 horas antes de suspenderla", "ok": True, "ir": "fin", "fb": "Transición de libro. Sabes que la cetonuria tarda en negativizarse y ejecutas el traslape obligatorio de 1 a 2 horas para prevenir rebote cetósico."},
                            {"t": "Mantener la bomba IV 24 horas más hasta que la tira reactiva de orina sea completamente negativa", "ok": False, "ir": "n3", "fb": "Incorrecto: el nitroprusiato urinario mide acetoacetato y permanece positivo horas después de resuelta la CAD, prolongando innecesariamente la terapia IV."},
                            {"t": "Apagar inmediatamente la bomba IV ahora y aplicar la insulina basal subcutánea mañana por la mañana", "ok": False, "ir": "n3", "fb": "Error clásico que precipita recaída de CAD en pocas horas debido a la vida media ultracorta (5–7 min) de la insulina IV."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Crisis hiperglucémica resuelta de forma ejemplar. Dominaste la CAD euglucémica, el candado de potasio, la dextrosa temprana y el traslape subcutáneo de 1 a 2 horas."
                    }
                }
            },
            "guias": [
                {"nombre": "ADA / EASD / JBDS / AACE / DTS — Hyperglycemic Crises in Adults With Diabetes: A Consensus Report", "anio": 2024, "url": "https://diabetesjournals.org/care/article/47/8/1257/156808/"},
                {"nombre": "JBDS-IP — The Management of Diabetic Ketoacidosis in Adults (Updated Guideline)", "anio": 2023, "url": "https://abcd.care/resource/current/jbds-02-management-diabetic-ketoacidosis-adults"},
                {"nombre": "JBDS-IP — The Management of Hyperosmolar Hyperglycaemic State (HHS) in Adults", "anio": 2022, "url": "https://abcd.care/resource/current/jbds-06-management-hyperosmolar-hyperglycaemic-state-hhs-adults"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b4-patologia-tiroidea",
            "numero": 3,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Patología tiroidea frecuente",
            "subtitulo": "Eje TSH/T4L/T3, hipotiroidismo e hipertiroidismo, abordaje del nódulo tiroideo (TI-RADS/Bethesda), tormenta tiroidea y coma mixedematoso",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Eje TSH/T4L/T3, levotiroxina en jóvenes vs ancianos, Graves y metimazol/PTU, nódulo TI-RADS/Bethesda, tormenta tiroidea y coma mixedematoso",
            "preguntaInicial": "Ingresa a urgencias una mujer de 34 años con Enfermedad de Graves abandonada, fiebre de 39.8 °C, agitación psicomotriz, ictericia y fibrilación auricular a 156 lpm (Burch-Wartofsky 70 puntos): ¿en qué orden exacto debes administrar propiltiouracilo, solución de yoduro, propranolol e hidrocortisona para evitar agravar la crisis?",
            "resumen": {
                "intro": "Las enfermedades de la glándula tiroides representan uno de los motivos de consulta e interconsulta más frecuentes en el primer año de Medicina Interna, abarcando desde el hipotiroidismo autoinmune de Hashimoto, el hipertiroidismo de Graves y los nódulos tiroideos incidentales hasta dos emergencias endocrinas con elevada mortalidad: la tormenta tiroidea y el coma mixedematoso. Dominar la lectura fisiológica del eje TSH/T4L/T3 evita errores frecuentes —como tratar un síndrome del eutiroideo enfermo o biopsiar un nódulo caliente— y permite ejecutar con precisión los candados de seguridad en guardia.",
                "secciones": [
                    {
                        "titulo": "Interpretación fisiológica del eje TSH/T4L/T3 y trampas diagnósticas",
                        "rotulos": [
                            "Relación log-lineal del eje hipotálamo-hipófisis-tiroides",
                            "Patrones bioquímicos de disfunción primaria y central",
                            "Tirotoxicosis por T3 y patología subclínica",
                            "Síndrome del eutiroideo enfermo en hospitalizados",
                            "Interferencias por fármacos y biotina"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-tiroides-eje", "Regulación neuroendocrina del eje hipotálamo-hipófisis-tiroides, conversión periférica T4 a T3 y retroalimentación negativa."),
                        "puntos": [
                            "El eje hipotálamo-hipófisis-tiroides (TRH-TSH-tiroides) opera mediante retroalimentación negativa: la glándula secreta principalmente T4 (prohormona con vida media de 7 días) y una fracción menor de T3 (hormona biológicamente activa, cuyo 80 % deriva de desyodación periférica de T4 en hígado y riñón). Su relación log-lineal inversa hace que pequeños cambios en T4 libre generen cambios exponenciales en TSH, convirtiendo a la TSH en la prueba inicial más sensible de tamizaje ambulatorio.",
                            "Patrones bioquímicos fundamentales: TSH alta con T4L baja define hipotiroidismo primario; TSH suprimida con T4L y/o T3 elevadas define hipertiroidismo manifiesto; mientras una T4L baja acompañada de TSH baja o inapropiadamente normal señala hipotiroidismo central (hipofisario o hipotalámico), escenario donde jamás debe usarse la TSH para titular la levotiroxina sino únicamente la T4L en la mitad superior del rango normal.",
                            "Ante TSH suprimida con T4L normal, el R1 debe solicitar obligatoriamente T3 total o libre para distinguir el hipertiroidismo subclínico (T4L y T3 normales) de la tirotoxicosis aislada por T3 (T3 elevada, frecuente al inicio de la enfermedad de Graves y en el bocio multinodular tóxico). A la inversa, TSH elevada con T4L normal identifica el hipotiroidismo subclínico.",
                            "En hospitalizados críticos (sepsis, infarto, politrauma o UCI) aparece el síndrome del eutiroideo enfermo (enfermedad no tiroidea): las citocinas inflamatorias bloquean la desyodasa D1 disminuyendo la T3 y elevando T3 reversa, la TSH baja levemente (y sube transitoriamente en la recuperación) y en gravedad extrema cae también la T4L. No solicitar perfil tiroideo de rutina en críticos sin sospecha fundada ni iniciar levotiroxina ante este patrón.",
                            "Interferencias analíticas y farmacológicas clave: la biotina en suplementos de cabello o uñas interfiere con inmunoensayos simulando hipertiroidismo falso (suspender 48–72 h antes); los glucocorticoides y la dopamina suprimen transitoriamente la TSH; el litio induce hipotiroidismo y bocio; y la amiodarona (rica en yodo) puede causar hipotiroidismo o tirotoxicosis inducida por amiodarona tipo 1 (hiperfunción) o tipo 2 (tiroiditis destructiva)."
                        ]
                    },
                    {
                        "titulo": "Hipotiroidismo primario, subclínico y manejo en poblaciones especiales",
                        "rotulos": [
                            "Etiología y espectro clínico del hipotiroidismo",
                            "Dosis de levotiroxina en jóvenes vs ancianos/cardiópatas",
                            "Reglas de administración e interacciones de LT4",
                            "Conducta en hipotiroidismo subclínico",
                            "Ajuste precoz y metas en el embarazo"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-tiroides", "Dosificación escalonada de levotiroxina según edad y cardiopatía, criterios de hipotiroidismo subclínico y ajuste gestacional."),
                        "puntos": [
                            "La tiroiditis autoinmune de Hashimoto (anticuerpos anti-TPO positivos en >90 %) es la causa principal de hipotiroidismo primario en regiones yodo-suficientes como México, seguida de cirugía, yodo radiactivo y fármacos (amiodarona, litio, inmunoterapia). Clínicamente cursa con astenia, intolerancia al frío, piel seca, estreñimiento, bradicardia, fase de relajación lenta de reflejos osteotendinosos, hipercolesterolemia marcada (c-LDL elevado), hiperprolactinemia leve, elevación de CK e hiponatremia.",
                            "La sustitución con levotiroxina (LT4) oral se inicia a dosis de reemplazo plena de 1.6 mcg/kg/día (peso ideal) en adultos jóvenes sanos (<50–60 años sin cardiopatía). En adultos mayores (>60–65 años) o pacientes con cardiopatía isquémica conocida o sospechada se sigue la regla 'iniciar bajo y subir lento': 25–50 mcg/día (o 12.5–25 mcg en angina/cardiopatía grave) aumentando 12.5–25 mcg cada 6–8 semanas para evitar angina, infarto o arritmias.",
                            "Dada la vida media de 7 días de la T4, debe esperarse 6 a 8 semanas antes de repetir la TSH y ajustar la dosis. La LT4 debe ingerirse en ayuno estricto con agua simple 30–60 min antes del desayuno (o al acostarse 3–4 h después de cenar), separada al menos 4 horas de hierro, suplementos de calcio, sucralfato, inhibidores de bomba de protones, sevelámero y resinas; evitar café o soya simultáneos.",
                            "En el hipotiroidismo subclínico (TSH elevada con T4L normal) se repite siempre el perfil en 2–3 meses para descartar elevación transitoria. Se trata claramente si TSH >=10 mUI/L, embarazo o deseo gestacional; con TSH 4.5–9.9 mUI/L se individualiza en <65–70 años según síntomas claros, anti-TPO positivos, bocio o riesgo cardiovascular; en mayores de 70–80 años con TSH <10 suele observarse.",
                            "Durante el embarazo aumenta la TBG por estímulo estrogénico y la demanda fetal temprana, elevando los requerimientos de LT4 en 25–30 % desde las semanas 4 a 6. Instruye a toda paciente hipotiroidea en edad fértil a tomar dos tabletas adicionales por semana (pasar de 7 a 9 dosis/sem) apenas tenga prueba positiva de embarazo y acudir pronto a ajuste buscando TSH <2.5 mUI/L en el primer trimestre."
                        ]
                    },
                    {
                        "titulo": "Hipertiroidismo y tirotoxicosis: diagnóstico diferencial y tratamiento",
                        "rotulos": [
                            "Hipertiroidismo verdadero vs tiroiditis destructiva",
                            "Enfermedad de Graves y orbitopatía tiroidea",
                            "Betabloqueadores y tionamidas: metimazol vs PTU",
                            "Agranulocitosis y hepatotoxicidad por antitiroideos",
                            "Terapias definitivas: yodo radiactivo y cirugía"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-tiroides-eje", "Mecanismo autoinmune de la enfermedad de Graves, diferenciación de causas de tirotoxicosis y sitios de acción de antitiroideos."),
                        "puntos": [
                            "Ante TSH suprimida con T4L/T3 elevadas distingue siempre el hipertiroidismo verdadero con síntesis aumentada (enfermedad de Graves, bocio multinodular tóxico, adenoma tóxico -> captación elevada en gammagrama) de las tiroiditis destructivas con liberación de hormona preformada (tiroiditis subaguda dolorosa de De Quervain posviral con VSG muy alta, tiroiditis silente/posparto indolora o tirotoxicosis facticia -> captación abolida, donde las tionamidas son ineficaces).",
                            "La enfermedad de Graves (autoanticuerpos estimulantes del receptor de TSH, TRAb/TSI) es la causa más común en adultos jóvenes: combina síndrome hipermetabólico (palpitaciones, pérdida ponderal con apetito aumentado, intolerancia al calor, temblor fino, diarrea, debilidad proximal y fibrilación auricular en mayores), bocio difuso con soplo vascular, orbitopatía de Graves (exoftalmos, retracción palpebral, diplopía; suspender tabaquismo obligatoriamente) y mixedema pretibial.",
                            "El control sintomático inmediato en toda tirotoxicosis utiliza betabloqueadores (propranolol 20–40 mg c/6–8 h o atenolol; el propranolol además inhibe la conversión periférica T4->T3). Entre las tionamidas, el metimazol es primera línea en casi todos los escenarios por eficacia, toma única diaria y menor hepatotoxicidad; el propiltiouracilo (PTU) se reserva exclusivamente al primer trimestre del embarazo (menor embriopatía específica, cambiando a metimazol en el 2.º trimestre) y a la tormenta tiroidea.",
                            "Antes de iniciar tionamidas solicita BH y pruebas hepáticas basales y advierte siempre sobre dos toxicidades graves: agranulocitosis (0.2–0.5 %, típicamente primeros 3 meses: ante fiebre u odinofagia suspender el medicamento de inmediato y acudir a BH urgente) y hepatotoxicidad (colestásica con metimazol; necrosis hepatocelular fulminante con PTU).",
                            "Terapias definitivas: yodo radiactivo I-131 (muy eficaz en Graves y bocio nodular tóxico pero contraindicado en embarazo, lactancia y orbitopatía moderada-grave activa; en orbitopatía leve requiere profilaxis con prednisona) y tiroidectomía total o casi total (indicada en bocios grandes compresivos, sospecha de malignidad, orbitopatía moderada-grave activa o intolerancia a fármacos)."
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 27 años con enfermedad de Graves lleva 4 semanas con metimazol 20 mg/d y acude a urgencias por odinofagia intensa y fiebre de 38.9 °C. ¿Cuál es tu acción inmediata?",
                            "respuesta": "Suspender de inmediato el metimazol y realizar biometría hemática urgente con diferencial para descartar agranulocitosis; si se confirma neutropenia febril iniciar antibiótico IV antipseudomónico y contraindicar definitivamente tanto metimazol como PTU por reactividad cruzada."
                        }
                    },
                    {
                        "titulo": "Evaluación sistemática del nódulo tiroideo (TSH, USG TI-RADS y BAAF Bethesda)",
                        "rotulos": [
                            "Paso inicial obligatorio: TSH y ultrasonido cervical",
                            "Algoritmo ante TSH suprimida: gammagrama primero",
                            "Estratificación ecográfica ACR TI-RADS",
                            "Umbrales de tamaño para BAAF guiada por USG",
                            "Interpretación y conducta según sistema Bethesda"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-tiroides", "Algoritmo paso a paso del nódulo tiroideo desde la TSH inicial hasta la clasificación ACR TI-RADS y citología Bethesda."),
                        "puntos": [
                            "Aunque los nódulos tiroideos son hallazgos muy frecuentes (>50 % en ultrasonido en mayores de 60 años), más del 90 % son benignos; el objetivo clínico es identificar oportunamente los carcinomas relevantes (papilar 85 %, folicular, medular) evitando procedimientos innecesarios. El paso inicial obligatorio ante cualquier nódulo palpable o incidental es solicitar únicamente TSH sérica y ultrasonido tiroideo/cervical de alta resolución.",
                            "Si la TSH resulta SUPRIMIDA (baja), el siguiente estudio obligado ANTES de biopsiar es un gammagrama tiroideo (Tc-99m o I-123): los nódulos autónomos hiperfuncionantes ('calientes') presentan riesgo de malignidad <1 % y NO deben someterse a BAAF (cuya citología suele simular neoplasia folicular), sino tratarse como hipertiroidismo con I-131 o cirugía.",
                            "Si la TSH es normal o elevada (o el nódulo es 'frío' en el gammagrama), se estratifica el riesgo ecográfico con ACR TI-RADS sumando puntos en cinco ejes: composición sólida (2 pts), hipoecogenicidad marcada (3 pts), forma más alta que ancha en plano transverso (3 pts, altamente específica de malignidad), márgenes irregulares/extensión extratiroidea (2–3 pts) y microcalcificaciones puntiformes (3 pts).",
                            "Umbrales de tamaño ACR TI-RADS para BAAF guiada por ultrasonido: TR1 y TR2 (benignos, quísticos o espongiformes) NO requieren biopsia; TR3 (levemente sospechoso) >=2.5 cm; TR4 (moderadamente sospechoso) >=1.5 cm; TR5 (altamente sospechoso) >=1.0 cm. La calcitonina basal se reserva ante sospecha o historia familiar de carcinoma medular de tiroides o NEM-2.",
                            "La citología se clasifica con el sistema Bethesda: I (no diagnóstica -> repetir BAAF guiada por USG), II (benigna, riesgo <3 % -> vigilancia ecográfica), III (atipia indeterminada) y IV (neoplasia folicular, riesgo 15–30 % -> repetir BAAF, pruebas moleculares o lobectomía diagnóstica), V (sospechosa) y VI (maligna -> referencia quirúrgica para tiroidectomía)."
                        ]
                    },
                    {
                        "titulo": "Emergencia tiroidea 1: Tormenta tiroidea y secuencia de bloqueo hormonal",
                        "rotulos": [
                            "Diagnóstico clínico y precipitantes clásicos",
                            "Escala de Burch-Wartofsky en urgencias",
                            "Bloqueo de síntesis y regla de 1 hora del yoduro",
                            "Control adrenérgico e hidrocortisona en estrés",
                            "Soporte térmico y proscripción de salicilatos"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-tiroides", "Bloqueo fisiológico en cuatro pasos de la tormenta tiroidea y escala de gravedad de Burch-Wartofsky."),
                        "puntos": [
                            "La tormenta tiroidea es la descompensación hipermetabólica potencialmente fatal (mortalidad 10–30 %) precipitada por infección, cirugía, trauma, parto, carga de yodo o suspensión abrupta de antitiroideos en un hipertiroideo. Su diagnóstico es ESTRICTAMENTE CLÍNICO y jamás debe retrasarse por laboratorio, pues los niveles de T4L y T3 no distinguen tormenta de tirotoxicosis no complicada.",
                            "La escala de Burch-Wartofsky puntúa hipertermia (hasta 30 pts si >=40 °C), disfunción del SNC (agitación, delirium, psicosis, convulsiones o coma, hasta 30 pts), disfunción GI/hepática (diarrea, vómito, ictericia), taquicardia (>140 lpm), fibrilación auricular, insuficiencia cardiaca y factor precipitante. Un puntaje >=45 indica tormenta tiroidea altamente probable que exige manejo inmediato en UCI; 25–44 sugiere tormenta inminente.",
                            "La secuencia terapéutica sigue un orden fisiológico estricto: 1) Bloquear síntesis de hormona nueva con PTU (dosis carga 500–1,000 mg VO/SNG, luego 250 mg c/4 h; preferido sobre metimazol porque además inhibe conversión T4->T3); 2) Bloquear liberación de hormona preformada con solución de yoduro (Lugol 8–10 gotas o SSKI 5 gotas c/6–8 h) OBLIGATORIAMENTE >=1 HORA DESPUÉS del PTU para evitar alimentar nueva síntesis (efecto Jod-Basedow).",
                            "De manera simultánea: 3) Control adrenérgico con propranolol (60–80 mg VO c/4–6 h o infusión titulada de esmolol IV si hay duda de falla cardiaca sistólica o broncoespasmo); 4) Hidrocortisona IV (300 mg carga seguida de 100 mg IV cada 8 h), que cubre insuficiencia suprarrenal relativa, frena la desyodación T4->T3 y mejora supervivencia.",
                            "El soporte complementario en UCI incluye antipiréticos con paracetamol y enfriamiento físico, hidratación con dextrosa, colestiramina (4 g c/6 h para interrumpir circulación enterohepática) y tratamiento agresivo del precipitante. Está PROHIBIDO usar ácido acetilsalicílico o salicilatos porque desplazan T4 de proteínas transportadoras elevando la fracción de hormona libre circulante."
                        ]
                    },
                    {
                        "titulo": "Emergencia tiroidea 2: Coma mixedematoso y candado suprarrenal",
                        "rotulos": [
                            "Presentación clínica: hipotermia e hipoventilación",
                            "Alteraciones metabólicas y precipitantes típicos",
                            "Inicio empírico inmediato sin esperar perfil",
                            "Candado suprarrenal: hidrocortisona antes que LT4",
                            "Levotiroxina IV y recalentamiento pasivo seguro"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-tiroides", "Reconocimiento temprano del coma mixedematoso, candado de hidrocortisona IV y soporte ventilatorio/térmico."),
                        "puntos": [
                            "El coma mixedematoso es la descompensación extrema del hipotiroidismo grave (mortalidad 20–50 %), típico de mujeres adultas mayores en meses fríos tras infección, sedantes/opioides, EVC, infarto, cirugía o suspensión de LT4. Pese a su nombre, la mayoría debuta con letargia, confusión o estupor antes del coma profundo.",
                            "La tríada orientadora en urgencias integra alteración del sensorio, hipotermia (<35.5 °C; recordar que una temperatura 'normal' de 37 °C en sepsis y mixedema representa fiebre relativa) e hipoventilación alveolar central con hipercapnia progresiva. Bioquímicamente destacan hiponatremia dilucional (exceso de ADH), hipoglucemia, bradicardia con bajo voltaje ECG, hipotensión y elevación de CPK.",
                            "Regla de oro diagnóstica y terapéutica: ante alta sospecha clínica, extraer muestras de sangre para TSH, T4L y cortisol basal al canalizar la vía e iniciar tratamiento empírico de inmediato en UCI SIN esperar resultados de laboratorio.",
                            "CANDADO SUPRARRENAL OBLIGATORIO: administrar hidrocortisona 100 mg IV cada 8 horas ANTES o simultáneamente con la levotiroxina IV, pues puede coexistir insuficiencia suprarrenal (síndrome poliglandular autoinmune o hipopituitarismo) y la LT4 acelera bruscamente el catabolismo hepático del cortisol precipitando una crisis suprarrenal letal.",
                            "Sustitución y soporte: levotiroxina IV en carga de 200–400 mcg (200 mcg en ancianos frágiles o cardiópatas) seguida de 50–100 mcg/d IV (algunos protocolos añaden liotironina T3 IV en dosis bajas si hay choque refractario vigilando arritmias), soporte ventilatorio temprano ante hipercapnia, manejo prudente de hiponatremia, antibiótico empírico si hay sospecha de infección y recalentamiento exclusivamente PASIVO (el calentamiento activo rápido causa vasodilatación periférica y colapso hemodinámico)."
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 78 años con tiroidectomía antigua ingresa estuporosa con Temp 34.4 °C, FC 46 lpm, TA 84/52, PaCO2 64 mmHg y Na 122 mEq/L. Tras asegurar vía aérea y tomar muestras, ¿qué dos fármacos IV indicas de inmediato?",
                            "respuesta": "Primero hidrocortisona 100 mg IV (candado suprarrenal obligatorio antes o simultáneamente) seguida de levotiroxina IV en carga conservadora de 200 mcg por ser adulta mayor, más recalentamiento pasivo, líquidos cautelosos y búsqueda empírica de foco infeccioso."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Resumen clínico de patología y emergencias tiroideas para Medicina Interna R1",
                    "columnas": ["Entidad clínica", "Hallazgo clave / criterio", "Manejo de primera línea y candado de seguridad"],
                    "filas": [
                        ["Hipotiroidismo primario", "TSH alta + T4L baja (Hashimoto anti-TPO+)", "LT4 1.6 mcg/kg/d jóvenes vs 25–50 mcg/d en >60 años o cardiópatas; ajustar TSH c/6–8 sem"],
                        ["Hipotiroidismo y embarazo", "Mayor demanda por TBG y feto desde sem 4–6", "Subir LT4 25–30 % (2 tabletas extra/sem) apenas prueba positiva; meta TSH <2.5 en 1er trim"],
                        ["Hipertiroidismo (Graves)", "TSH baja + T4L/T3 altas + TRAb+/captación alta", "Propranolol + metimazol (PTU solo en 1er trimestre embarazo o tormenta); vigilar agranulocitosis"],
                        ["Nódulo tiroideo", "TSH + USG cuello (TI-RADS) -> Bethesda", "TSH baja -> gammagrama (caliente NO BAAF); TSH normal/alta -> BAAF TR3>=2.5, TR4>=1.5, TR5>=1.0"],
                        ["Tormenta tiroidea", "Burch-Wartofsky >=45 (diagnóstico clínico)", "PTU -> yoduro >=1 h DESPUÉS + propranolol + hidrocortisona IV; evitar aspirina"],
                        ["Coma mixedematoso", "Estupor + hipotermia + hipercapnia + hipoNa", "NO esperar labs: hidrocortisona 100 mg IV ANTES/con LT4 IV 200–400 mcg + recalentamiento pasivo"]
                    ]
                },
                "banderas_rojas": [
                    "Administrar solución de yoduro (Lugol o SSKI) antes de haber bloqueado la síntesis tiroidea con PTU o metimazol (mínimo 1 hora antes) en tormenta tiroidea.",
                    "Administrar levotiroxina IV en coma mixedematoso sin dar previamente o en forma simultánea hidrocortisona IV para cubrir insuficiencia suprarrenal oculta.",
                    "Iniciar dosis plena de levotiroxina (1.6 mcg/kg/d) en un adulto mayor con cardiopatía isquémica o tratar con levotiroxina un síndrome del eutiroideo enfermo en UCI.",
                    "Continuar metimazol o PTU en un paciente que presenta fiebre u odinofagia sin realizar una biometría hemática urgente para descartar agranulocitosis."
                ],
                "perlas": [
                    "En hipotiroidismo central (hipofisario), la TSH es inútil para titular la levotiroxina; el seguimiento se hace exclusivamente buscando T4 libre en la mitad superior del rango normal.",
                    "En la tormenta tiroidea, jamás uses ácido acetilsalicílico para bajar la fiebre porque desplaza a la T4 de sus proteínas transportadoras y eleva la hormona libre circulante.",
                    "Ante un nódulo tiroideo con TSH suprimida, el gammagrama precede a la biopsia: los nódulos calientes tienen riesgo mínimo de cáncer (<1 %) y no deben someterse a BAAF.",
                    "En el coma mixedematoso, el recalentamiento debe ser exclusivamente pasivo con mantas porque el calentamiento activo rápido causa vasodilatación periférica y colapso circulatorio."
                ]
            },
            "guion": {
                "entrada": "Llegamos a la tercera lección del bloque de Endocrinología: patología tiroidea frecuente. Aquí conectaremos la lectura fina del eje TSH/T4 libre con el manejo práctico del hipotiroidismo, el hipertiroidismo, el nódulo tiroideo y las dos grandes emergencias tiroideas de guardia.",
                "puentes": [
                    "Empecemos dominando la interpretación del eje hipotálamo-hipófisis-tiroides, el síndrome del eutiroideo enfermo y las trampas farmacológicas como la biotina y la amiodarona.",
                    "Pasemos ahora al hipotiroidismo primario y subclínico, diferenciando la dosis plena del adulto joven frente al inicio prudente en ancianos y cardiópatas, y el ajuste inmediato en el embarazo.",
                    "En la tercera sección analizaremos el hipertiroidismo, cómo separar la enfermedad de Graves de las tiroiditis destructivas, cuándo elegir metimazol frente a PTU y la alerta vital de agranulocitosis.",
                    "A continuación recorreremos el algoritmo moderno del nódulo tiroideo: TSH inicial, gammagrama en nódulos calientes, clasificación ecográfica TI-RADS y conducta según citología Bethesda.",
                    "Después enfrentaremos la primera emergencia tiroidea: la tormenta tiroidea, la escala de Burch-Wartofsky y la secuencia obligatoria de PTU, yoduro una hora después, propranolol e hidrocortisona.",
                    "Y cerraremos con la segunda emergencia mortal: el coma mixedematoso, su tríada clínica y el candado innegociable de hidrocortisona antes o junto con la levotiroxina intravenosa."
                ],
                "cierre": "La endocrinología tiroidea premia el razonamiento fisiológico ordenado: interpreta bien el eje antes de prescribir, respeta la hora entre PTU y yoduro en la tormenta, y cubre siempre la suprarrenal antes de dar levotiroxina en el coma mixedematoso."
            },
            "tarjetas": [
                card("¿Por qué la TSH es la mejor prueba inicial de tamizaje tiroideo ambulatorio y en qué condición NO sirve para titular LT4?", "Por la relación log-lineal inversa con T4L (pequeños cambios en T4L generan cambios exponenciales en TSH); NO sirve para titular LT4 en hipotiroidismo central (se titula con T4L)."),
                card("¿Cómo se interpreta el perfil tiroideo en el síndrome del eutiroideo enfermo de un paciente en UCI y cuál es la conducta?", "T3 baja, T3 reversa alta, TSH normal o discretamente baja (y T4L baja en gravedad extrema); NO debe tratarse con levotiroxina, sino manejar la enfermedad sistémica subyacente."),
                card("¿Qué dosis inicial de levotiroxina se indica en un joven sano vs un adulto mayor (>60 años) o con cardiopatía isquémica?", "Joven sano: 1.6 mcg/kg/día; adulto mayor o cardiópata: iniciar bajo con 25–50 mcg/día (12.5–25 en cardiopatía grave) y titular cada 6–8 semanas."),
                card("¿Qué ajuste inmediato de levotiroxina debe hacer una mujer hipotiroidea al confirmar embarazo?", "Aumentar la dosis semanal en 25–30 % (tomar 2 tabletas extra por semana, pasando de 7 a 9 dosis/sem) y vigilar TSH con meta <2.5 mUI/L en el 1er trimestre."),
                card("¿Qué fármacos o alimentos deben separarse al menos 4 horas de la toma de levotiroxina?", "Hierro, suplementos de calcio, sucralfato, inhibidores de bomba de protones, sevelámero y resinas (colestiramina)."),
                card("¿En qué dos escenarios clínicos principales se prefiere propiltiouracilo (PTU) sobre metimazol?", "En el primer trimestre del embarazo (menor teratogenicidad específica) y en la tormenta tiroidea (bloquea además la conversión periférica T4->T3)."),
                card("¿Cuál es la señal de alarma de agranulocitosis por tionamidas (metimazol/PTU) y la conducta inmediata?", "Aparición de fiebre u odinofagia: suspender de inmediato el antitiroideo y solicitar biometría hemática urgente con diferencial."),
                card("¿Cuál es el paso diagnóstico obligatorio ante un nódulo tiroideo cuando la TSH sérica resulta SUPRIMIDA?", "Solicitar un gammagrama tiroideo ANTES de biopsiar; los nódulos hiperfuncionantes ('calientes') tienen <1 % de riesgo de malignidad y NO requieren BAAF."),
                card("¿Cuáles son los umbrales de tamaño para indicar BAAF guiada por USG en categorías ACR TI-RADS 3, 4 y 5?", "TR3 >=2.5 cm, TR4 >=1.5 cm y TR5 >=1.0 cm (TR1 y TR2 no requieren BAAF)."),
                card("¿Qué puntaje de la escala de Burch-Wartofsky indica tormenta tiroidea altamente probable y qué antipirético está contraindicado?", "Puntaje >=45 indica tormenta tiroidea altamente probable; está contraindicado el ácido acetilsalicílico (salicilatos) porque desplaza T4 de proteínas transportadoras aumentando T4 libre."),
                card("¿Por qué en la tormenta tiroidea la solución de yoduro (Lugol/SSKI) debe administrarse al menos 1 hora DESPUÉS del PTU?", "Porque si se administra yodo antes de bloquear la síntesis hormonal, la glándula utiliza el yodo como sustrato para fabricar aún más hormona tiroidea (efecto Jod-Basedow)."),
                card("¿Por qué es obligatorio administrar hidrocortisona IV antes o junto con levotiroxina IV en el coma mixedematoso?", "Porque puede coexistir insuficiencia suprarrenal (autoinmune o central) y la levotiroxina acelera el catabolismo del cortisol, pudiendo precipitar una crisis suprarrenal mortal.")
            ],
            "preguntas": [
                preg("Hombre de 68 años con antecedente de infarto agudo de miocardio hace 1 año acude por fatiga y estreñimiento; presenta TSH de 42 mUI/L y T4 libre de 0.4 ng/dL (baja). Peso: 75 kg. ¿Cuál es la dosis inicial más segura de levotiroxina?",
                     ["125 mcg/día (dosis plena de 1.6 mcg/kg/día) para normalizar la TSH en 1 semana", "25 mcg/día vía oral con reevaluación de TSH e incrementos lentos cada 6 a 8 semanas", "Liotironina (T3) 50 mcg cada 8 horas por acción más rápida", "No iniciar tratamiento hasta que la TSH supere 100 mUI/L"], 1,
                     "En adultos mayores o pacientes con cardiopatía isquémica la regla es iniciar bajo (25–50 mcg/d, o 12.5–25 en cardiopatía reciente) y titular lentamente cada 6–8 semanas para evitar angina o infarto."),
                preg("Una mujer de 31 años con enfermedad de Graves bien controlada con metimazol 10 mg/día acude al confirmar un embarazo de 6 semanas de gestación. ¿Qué ajuste terapéutico recomiendan las guías en el primer trimestre?",
                     ["Administrar yodo radiactivo I-131 de inmediato", "Duplicar la dosis de metimazol durante todo el embarazo", "Cambiar metimazol por propiltiouracilo (PTU) durante el primer trimestre (menor teratogenicidad específica) y posteriormente regresar a metimazol en el segundo trimestre", "Suspender todo tratamiento sin vigilancia hormonal"], 2,
                     "El PTU es la tionamida de elección exclusivamente en el primer trimestre del embarazo para reducir el riesgo de embriopatía por metimazol, regresando luego a metimazol para evitar hepatotoxicidad materna por PTU."),
                preg("Un paciente de 55 años acude por un nódulo tiroideo derecho palpable de 2.2 cm. Su TSH sérica resulta suprimida (<0.01 mUI/L) y la T4 libre está levemente elevada. ¿Cuál es el siguiente estudio indicado?",
                     ["Biopsia por aspiración con aguja fina (BAAF) inmediata sin estudios previos", "Gammagrama tiroideo (Tc-99m o I-123) para determinar si el nódulo es autónomo hiperfuncionante ('caliente')", "Tomografía computarizada de cuello con medio de contraste yodado", "Tiroidectomía total directa por tamaño mayor a 2 cm"], 1,
                     "Ante un nódulo con TSH suprimida siempre se solicita primero un gammagrama tiroideo; si es hiperfuncionante ('caliente') rara vez es maligno (<1 %) y no debe biopsiarse."),
                preg("Paciente de 38 años hospitalizado en UCI por sepsis abdominal severa con choque séptico; alguien solicitó un perfil tiroideo rutinario que reporta T3 total baja, T4 libre normal-baja y TSH de 0.35 mUI/L (levemente baja). No tiene bocio ni antecedentes tiroideos. ¿Cuál es la interpretación y conducta adecuada?",
                     ["Síndrome del eutiroideo enfermo (enfermedad no tiroidea); no iniciar levotiroxina y reevaluar el perfil solo tras la recuperación clínica si persiste sospecha", "Coma mixedematoso incipiente; administrar levotiroxina 400 mcg IV de inmediato", "Tormenta tiroidea; iniciar PTU y propranolol", "Hipotiroidismo central definitivo; pedir resonancia hipofisaria urgente hoy mismo"], 0,
                     "Las enfermedades críticas suprimen la conversión periférica T4->T3 y alteran levemente la TSH; no requieren suplementación con hormona tiroidea."),
                preg("Una mujer de 42 años con enfermedad de Graves no tratada ingresa con temperatura de 39.6 °C, agitación extrema, diarrea, ictericia leve y fibrilación auricular a 154 lpm (Burch-Wartofsky 75 puntos). Además de propranolol e hidrocortisona IV, ¿en qué orden debes administrar PTU y solución de Lugol?",
                     ["Administrar primero solución de Lugol y esperar 6 horas para dar PTU", "Administrar primero PTU y administrar la solución de Lugol obligatoriamente al menos 1 hora DESPUÉS", "Administrar ácido acetilsalicílico 1 g IV junto con Lugol sin tionamidas", "Dar únicamente yodo radiactivo urgente en las primeras 2 horas"], 1,
                     "Siempre se bloquea primero la síntesis de hormona nueva con PTU y al menos 1 hora después se administra el yoduro para bloquear la liberación hormonal sin alimentar el efecto Jod-Basedow."),
                preg("Un hombre de 49 años acude por dolor intenso en cara anterior del cuello irradiado a oídos 2 semanas después de una infección viral respiratoria, acompañado de palpitaciones, fiebre de 37.9 °C, VSG de 78 mm/h, TSH <0.01 mUI/L, T4 libre elevada y captación de yodo <2 % en el gammagrama. ¿Cuál es el diagnóstico y tratamiento apropiado?",
                     ["Enfermedad de Graves; iniciar metimazol 30 mg/día por 18 meses", "Tiroiditis subaguda dolorosa (De Quervain); tratar con AINE (o prednisona si dolor severo) y propranolol para síntomas adrenérgicos, SIN tionamidas", "Cáncer anaplásico de tiroides; radioterapia urgente", "Bocio multinodular tóxico; yodo radiactivo I-131 inmediato"], 1,
                     "La tiroiditis subaguda libera hormona preformada (captación abolida), por lo que las tionamidas son ineficaces; se maneja con antiinflamatorios/esteroides y betabloqueador."),
                preg("Ingresa una mujer de 76 años en estupor profundo con hipotermia de 34.1 °C, bradicardia de 44 lpm, PaCO2 de 62 mmHg, hiponatremia de 124 mEq/L y cicatriz de tiroidectomía antigua. Se extraen muestras de TSH, T4L y cortisol. ¿Cuál de las siguientes medidas representa un ERROR grave en su manejo inicial?",
                     ["Administrar hidrocortisona 100 mg IV antes o junto con la levotiroxina IV", "Asegurar soporte ventilatorio temprano ante la hipoventilación hipercápnica", "Iniciar recalentamiento activo rápido con mantas térmicas calientes y soluciones calientes para subir la temperatura a 37 °C en 1 hora", "Iniciar levotiroxina IV en dosis de carga sin esperar el reporte de laboratorio"], 2,
                     "En el coma mixedematoso el recalentamiento activo agresivo provoca vasodilatación periférica abrupta y colapso hemodinámico; debe realizarse únicamente recalentamiento pasivo gradual."),
                preg("Un nódulo tiroideo sólido hipoecoico de 1.7 cm con márgenes irregulares y forma más alta que ancha (ACR TI-RADS 5) en una paciente con TSH normal es sometido a BAAF, reportándose Bethesda II (nódulo folicular benigno). ¿Cuál es la conducta recomendada?",
                     ["Tiroidectomía total inmediata por ser Bethesda II", "Repetir gammagrama con I-131", "Iniciar terapia supresiva agresiva con levotiroxina hasta TSH <0.01 mUI/L", "Seguimiento clínico y vigilancia ecográfica periódica (o repetir BAAF solo si hay discordancia clínico-ecográfica muy alta o crecimiento significativo)"], 3,
                     "Una citología Bethesda II tiene riesgo de malignidad <3 % y se maneja con seguimiento ecográfico (en lesiones TR5 altamente sospechosas suele repetirse una BAAF confirmatoria en <12 meses por discordancia ecográfica, evitando cirugía inmediata innecesaria).")
            ],
            "caso": {
                "titulo": "Urgencias endocrinas: de la tormenta tiroidea a la prevención de complicaciones",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude a urgencias una mujer de 36 años con diagnóstico de enfermedad de Graves hace 2 años que suspendió el metimazol hace 4 meses. Presenta 3 días de tos con expectoración purulenta y hoy inicia con agitación severa, confusión, vómitos, diarrea y palpitaciones. Signos vitales: Temp 39.7 °C, FC 158 lpm (ECG: fibrilación auricular con respuesta rápida), TA 148/62 mmHg, FR 28 rpm, piel caliente y húmeda, exoftalmos bilateral y estertores en base derecha. Calculas un puntaje de Burch-Wartofsky de 75 puntos. ¿Cuál es tu diagnóstico y conducta inicial respecto a laboratorio?",
                        "opciones": [
                            {"t": "Diagnosticar clínicamente tormenta tiroidea precipitada por neumonía y abandono de tratamiento; extraer perfil tiroideo y cultivos pero iniciar tratamiento multimodal completo en UCI DE INMEDIATO sin esperar resultados de TSH/T4L", "ok": True, "ir": "n2", "fb": "Criterio de guardia sobresaliente. El diagnóstico de tormenta tiroidea es estrictamente clínico (Burch-Wartofsky >=45) y esperar el laboratorio incrementa gravemente la mortalidad."},
                            {"t": "Esperar 6 horas al reporte cuantitativo de T4 libre y T3 antes de administrar antitiroideos para confirmar que superan el triple del límite normal", "ok": False, "ir": "n1", "fb": "Error mortal: los niveles hormonales no distinguen tormenta de hipertiroidismo no complicado; el retraso terapéutico es la primera causa de muerte."},
                            {"t": "Administrar solo paracetamol, antibiótico oral y citarla en consulta externa de Endocrinología la próxima semana", "ok": False, "ir": "n1", "fb": "Inaceptable: la paciente cursa con falla multiorgánica hipermetabólica aguda y requiere manejo intensivo inmediato."}
                        ]
                    },
                    "n2": {
                        "texto": "Ya aseguraste accesos venosos, hidratación con dextrosa y antibiótico IV para la neumonía. Ahora debes indicar el bloqueo hormonal y el control febril/adrenérgico exacto. ¿Cuál de las siguientes órdenes médicas es fisiológicamente correcta y segura?",
                        "opciones": [
                            {"t": "Administrar PTU carga 500–1,000 mg VO/SNG (luego 250 mg c/4 h), programar solución de Lugol/yoduro al menos 1 HORA DESPUÉS del PTU, iniciar propranolol (o esmolol IV titulado) + hidrocortisona 300 mg IV carga (100 mg c/8 h) y controlar fiebre con paracetamol y medios físicos", "ok": True, "ir": "n3", "fb": "Secuencia fisiológica perfecta: bloqueas síntesis (PTU), esperas >=1 hora para bloquear liberación (yoduro), frenas tormenta adrenérgica y conversión T4->T3 (propranolol + hidrocortisona) y evitas salicilatos."},
                            {"t": "Administrar solución de Lugol inmediatamente primero para frenar la tiroides en minutos, dar ácido acetilsalicílico 1 g IV para la fiebre y agregar metimazol mañana", "ok": False, "ir": "n2", "fb": "Doble error grave: el yoduro antes de la tionamida agrava la síntesis hormonal (efecto Jod-Basedow) y la aspirina desplaza la T4 unida a proteínas aumentando la T4 libre."},
                            {"t": "Administrar únicamente propranolol sin antitiroideos ni esteroides para no enmascarar el perfil tiroideo", "ok": False, "ir": "n2", "fb": "Insuficiente y riesgoso: sin bloqueo de síntesis, liberación y cobertura esteroidea de estrés, la tormenta progresará a choque cardiogénico."}
                        ]
                    },
                    "n3": {
                        "texto": "A las 72 horas la tormenta tiroidea ha remitido completamente, la neumonía está controlada, la paciente está alerta en ritmo sinusal a 88 lpm y se planea el manejo definitivo al estabilizar el eutiroidismo. La paciente presenta orbitopatía de Graves moderada-grave activa y refiere que planea embarazarse en un año. ¿Cuál es el plan definitivo más seguro a discutir con Endocrinología y Cirugía?",
                        "opciones": [
                            {"t": "Mantener puente con metimazol hasta lograr eutiroidismo bioquímico (evitando I-131 porque empeora la orbitopatía moderada-grave activa) y programar tiroidectomía total definitiva una vez eutiroidea", "ok": True, "ir": "fin", "fb": "Decisión multidisciplinaria impecable. Reconoces que el yodo radiactivo está contraindicado en orbitopatía moderada-grave activa y que la tiroidectomía tras alcanzar eutiroidismo ofrece solución segura y definitiva."},
                            {"t": "Administrar yodo radiactivo I-131 hoy mismo sin cobertura esteroidea", "ok": False, "ir": "n3", "fb": "Contraindicado: el I-131 puede desencadenar otra tormenta si no está eutiroidea y empeora severamente la orbitopatía de Graves moderada-grave activa."},
                            {"t": "Suspender todos los fármacos antitiroideos al alta y vigilar sin tratamiento", "ok": False, "ir": "n3", "fb": "Riesgo altísimo de recurrencia rápida de otra tormenta tiroidea potencialmente fatal."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste el manejo integral de la tormenta tiroidea: diagnóstico clínico temprano por Burch-Wartofsky, secuencia exacta de PTU seguido de yoduro >=1 hora después, propranolol e hidrocortisona, y elección segura de terapia definitiva."
                    }
                }
            },
            "guias": [
                {"nombre": "ATA — 2016 American Thyroid Association Guidelines for Diagnosis and Management of Hyperthyroidism and Other Causes of Thyrotoxicosis", "anio": 2016, "url": "https://www.liebertpub.com/doi/10.1089/thy.2016.0229"},
                {"nombre": "ATA — Guidelines for the Treatment of Hypothyroidism (Task Force on Thyroid Hormone Replacement)", "anio": 2014, "url": "https://www.liebertpub.com/doi/10.1089/thy.2014.0028"},
                {"nombre": "ACR — Thyroid Imaging, Reporting and Data System (ACR TI-RADS) White Paper", "anio": 2017, "url": "https://www.jacr.org/article/S1546-1440(17)30186-2/fulltext"},
                {"nombre": "ETA — 2023 European Thyroid Association Clinical Practice Guidelines for Thyroid Nodule Management", "anio": 2023, "url": "https://etj.bioscientifica.com/view/journals/etj/12/5/ETJ-23-0067.xml"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b4-dislipidemias-metabolico",
            "numero": 4,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Dislipidemias y síndrome metabólico",
            "subtitulo": "Estratificación CV (PREVENT/SCORE2), metas de c-LDL, estatinas de alta intensidad, terapia combinada, hipertrigliceridemia severa y obesidad (NOM-008)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estratificación PREVENT/SCORE2, metas LDL (<55/<70), estatinas alta intensidad + ezetimiba/PCSK9, TG >500 pancreatitis y síndrome metabólico/NOM-008",
            "preguntaInicial": "Un paciente de 58 años con infarto agudo de miocardio reciente y ERC estadio G4 (TFGe 24 mL/min) tiene c-LDL de 148 mg/dL y triglicéridos de 190 mg/dL: ¿qué estatina de alta intensidad puedes usar sin ajuste renal peligroso, cuál es su meta estricta de c-LDL y cuándo añades ezetimiba o un inhibidor de PCSK9?",
            "resumen": {
                "intro": "La enfermedad cardiovascular aterosclerótica es la primera causa de mortalidad en México, impulsada directamente por la exposición acumulada a lipoproteínas aterogénicas con ApoB y por la epidemia nacional de síndrome metabólico y obesidad. En el primer año de Medicina Interna debes estratificar con precisión el riesgo cardiovascular mediante PREVENT/SCORE2, perseguir metas exigentes de c-LDL combinando estatinas de alta intensidad, ezetimiba e inhibidores de PCSK9, ajustar fármacos con seguridad en insuficiencia renal, prevenir pancreatitis en hipertrigliceridemia severa y abordar integralmente la obesidad conforme a la NOM-008-SSA3-2017.",
                "secciones": [
                    {
                        "titulo": "Biología lipoproteica, perfil lipídico y estratificación de riesgo cardiovascular",
                        "rotulos": [
                            "Lipoproteínas aterogénicas ApoB y no-HDL",
                            "Cálculo de c-LDL y validez del perfil sin ayuno",
                            "Cuatro grupos de beneficio estatínico inmediato",
                            "Calculadoras PREVENT y SCORE2 en prevención primaria",
                            "Descarte obligado de dislipidemias secundarias"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-dislipidemias", "Estratificación del riesgo cardiovascular, metas de c-LDL, terapia combinada e hipertrigliceridemia severa."),
                        "puntos": [
                            "La aterosclerosis inicia con la retención subendotelial de partículas con apolipoproteína B (ApoB): LDL, VLDL, lipoproteínas remanentes ricas en triglicéridos y lipoproteína(a) [Lp(a)]. Aunque el c-LDL es el objetivo primario demostrado, en pacientes con DM2, síndrome metabólico o hipertrigliceridemia conviene evaluar además colesterol no-HDL (CT menos HDL; meta siempre 30 mg/dL arriba del LDL) y ApoB directa para capturar con mayor precisión el riesgo residual real.",
                            "La fórmula clásica de Friedewald [CT - HDL - (TG/5)] pierde exactitud cuando los triglicéridos superan 400 mg/dL o el c-LDL es <70 mg/dL, debiendo emplear Martin-Hopkins, Sampson o LDL directo. El perfil sin ayuno es válido para tamizaje inicial, reservando ayuno de 12 h si los TG superan 400 mg/dL.",
                            "Tres grupos tienen indicación inmediata de estatina sin calculadora: 1) prevención secundaria por ECVA clínica establecida (IAM, SCA, revascularización, EVC/AIT o EAP); 2) hipercolesterolemia primaria severa (c-LDL >=190 mg/dL, descartando hipercolesterolemia familiar); y 3) diabetes mellitus en adultos de 40–75 años con c-LDL >=70 mg/dL.",
                            "En prevención primaria se estratifica mediante AHA PREVENT (2024, integra función renal y riesgo cardiometabólico) o ESC SCORE2. En riesgo limítrofe o intermedio, potenciadores como historia familiar prematura, ERC, síndrome metabólico, enfermedades inflamatorias, Lp(a) >=50 mg/dL o calcio coronario CAC >0–100 deciden el inicio de estatina.",
                            "Antes de etiquetar una dislipidemia como primaria o escalar fármacos, descarta siempre causas secundarias: hipotiroidismo (solicitar TSH en toda hipercolesterolemia nueva, pues eleva c-LDL y favorece miopatía), síndrome nefrótico, colestasis, diabetes descontrolada, alcohol y fármacos (esteroides, tiazidas, betabloqueadores no selectivos, antirretrovirales e isotretinoína)."
                        ]
                    },
                    {
                        "titulo": "Metas estrictas de c-LDL y terapia con estatinas de alta intensidad",
                        "rotulos": [
                            "Principio de reducción proporcional del c-LDL",
                            "Metas de c-LDL en muy alto y alto riesgo",
                            "Estatinas de alta vs moderada intensidad",
                            "Ajuste renal crítico de rosuvastatina vs atorvastatina",
                            "Manejo práctico de síntomas musculares y seguridad"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-dislipidemias", "Metas escalonadas de c-LDL, potencia relativa de estatinas y precauciones de seguridad renal y muscular."),
                        "puntos": [
                            "Los ensayos aleatorizados demuestran una relación lineal sin umbral inferior de daño: cada reducción de 38.7 mg/dL (1 mmol/L) en c-LDL disminuye ~22 % los eventos vasculares mayores (infarto, EVC y revascularización) y 10 % la mortalidad total. En prevención moderna rige el principio 'cuanto más bajo y más temprano, mejor', porque el daño arterial depende de la exposición acumulada a LDL.",
                            "Metas integradas ESC/EAS y ACC: en MUY ALTO RIESGO (ECVA establecida, DM2 con daño a órgano blanco o >=3 factores mayores, o ERC estadios G4–G5) la meta es c-LDL <55 mg/dL Y reducción >=50 % del basal (<40 mg/dL si sufre evento recurrente en <2 años pese a estatina máxima); en ALTO RIESGO (LDL >=190, DM >10 años, HTA grado 3 o ERC G3) c-LDL <70 mg/dL con reducción >=50 %; en riesgo moderado <100 mg/dL.",
                            "Las estatinas inhiben la HMG-CoA reductasa sobreexpresando receptores hepáticos de LDL. Solo dos esquemas clasifican como ALTA INTENSIDAD (reducen c-LDL >=50 %): atorvastatina 40–80 mg/día y rosuvastatina 20–40 mg/día. Las de intensidad moderada (30–49 %) incluyen atorvastatina 10–20 mg, rosuvastatina 5–10 mg, pravastatina 40–80 mg, simvastatina 20–40 mg y pitavastatina 1–4 mg.",
                            "Candado renal indispensable para el R1: en ERC con TFGe <30 mL/min/1.73 m², la rosuvastatina presenta acumulación renal relevante y está contraindicada en dosis altas (iniciar 5 mg y NO exceder 10 mg/día por riesgo de miopatía, rabdomiólisis y proteinuria tubular); en contraste, la atorvastatina tiene eliminación predominantemente biliar y NO requiere ajuste renal. En hemodiálisis sin ECVA previa no se inicia estatina de novo, pero si ya la tomaba se mantiene.",
                            "Las estatinas poseen un perfil de seguridad excelente: la esteatosis hepática MASLD no contraindica su uso y la rabdomiólisis verdadera (CK >10× LSN) ocurre en <0.1 %. Ante mialgias —a menudo amplificadas por efecto nocebo—, mide CK y TSH, descarta interacciones (claritromicina, ciclosporina, gemfibrozilo), pausa brevemente y reintenta dosis menor, cambio a estatina hidrofílica o dosificación en días alternos antes de etiquetar intolerancia definitiva."
                        ]
                    },
                    {
                        "titulo": "Terapia hipolipemiante combinada: ezetimiba, inhibidores PCSK9 y otros agentes",
                        "rotulos": [
                            "Control lipídico a las 4–12 semanas e intensificación",
                            "Ezetimiba: mecanismo, potencia y beneficio CV",
                            "Inhibidores de PCSK9 e inclisirán en muy alto riesgo",
                            "Ácido bempedoico en intolerancia real a estatinas",
                            "Icosapento de etilo en riesgo residual con TG elevados"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-dm2-organos", "Protección cardiometabólica y vascular integral mediante reducción intensiva de lipoproteínas aterogénicas."),
                        "puntos": [
                            "Tras iniciar o ajustar terapia hipolipemiante se repite el perfil lipídico a las 4–12 semanas para verificar apego y cumplimiento de meta absoluta y porcentaje de reducción. En pacientes egresados tras un síndrome coronario agudo con c-LDL basal muy alejado de meta (>130 mg/dL), las guías contemporáneas avalan iniciar directamente combinación de estatina de alta intensidad más ezetimiba desde el hospital.",
                            "La ezetimiba (10 mg VO/día, sin ajuste renal) inhibe el transportador intestinal NPC1L1 bloqueando la absorción de colesterol biliar y dietético. Combinada con estatina aporta una reducción adicional de 18–25 % en c-LDL con tolerabilidad casi idéntica a placebo, bajo costo en genéricos y reducción comprobada de eventos cardiovasculares mayores en el ensayo IMPROVE-IT.",
                            "Si un paciente de muy alto riesgo (o hipercolesterolemia familiar) permanece fuera de meta con estatina máxima más ezetimiba, se escalona a inhibidores de PCSK9: los anticuerpos monoclonales evolocumab (140 mg SC c/2 sem) y alirocumab (75–150 mg SC c/2 sem) impiden la degradación del receptor de LDL logrando descensos adicionales de 50–60 % y reducción de infarto y EVC (FOURIER, ODYSSEY OUTCOMES); inclisirán (siRNA SC semestral) silencia su síntesis hepática.",
                            "En intolerancia verdadera documentada a múltiples estatinas, el ácido bempedoico (180 mg VO/día) es un profármaco que inhibe la ATP-citrato liasa activándose exclusivamente en hígado y NO en músculo esquelético, evitando miotoxicidad. Reduce c-LDL ~18–25 % (~38 % junto con ezetimiba) y redujo MACE en el ensayo CLEAR Outcomes; vigilar elevación leve de ácido úrico/gota.",
                            "Para el riesgo cardiovascular residual en pacientes con ECVA establecida (o DM2 con >=2 factores de riesgo) cuyo c-LDL ya está controlado con estatina pero persisten con triglicéridos entre 150 y 499 mg/dL, el icosapento de etilo (EPA purificado, 2 g c/12 h con alimentos) redujo en 25 % los eventos cardiovasculares mayores en REDUCE-IT (vigilar discreto aumento de fibrilación auricular y sangrado menor)."
                        ],
                        "ejercicio": {
                            "pregunta": "Hombre de 62 años posinfarto agudo de miocardio hace 2 meses toma atorvastatina 80 mg/d con buen apego; su control muestra c-LDL 86 mg/dL y TG 140 mg/dL. ¿Alcanzó la meta y qué fármaco agregas?",
                            "respuesta": "No alcanzó la meta de prevención secundaria (muy alto riesgo: c-LDL <55 mg/dL). El siguiente paso es agregar ezetimiba 10 mg/día (~20–25 % de reducción adicional) y reevaluar en 4–8 semanas; si sigue >=55 mg/dL, escalar a inhibidor de PCSK9."
                        }
                    },
                    {
                        "titulo": "Hipertrigliceridemia leve-moderada vs severa y prevención de pancreatitis aguda",
                        "rotulos": [
                            "Clasificación por riesgo cardiovascular vs pancreático",
                            "Manejo de TG 150–499 mg/dL y lección del ensayo PROMINENT",
                            "Protocolo en TG >=500 mg/dL: dieta, fenofibrato y omega-3",
                            "Interacción peligrosa gemfibrozilo + estatina",
                            "Manejo urgente de pancreatitis por TG >1,000 mg/dL"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-dislipidemias", "Algoritmo diferenciado de hipertrigliceridemia leve-moderada vs severa y terapia aguda con insulina IV en pancreatitis."),
                        "puntos": [
                            "La conducta frente a triglicéridos (TG) cambia radicalmente según la cifra: normal <150 mg/dL; leve-moderada 150–499 mg/dL (riesgo principalmente cardiovascular por acumulación de lipoproteínas remanentes aterogénicas); severa >=500 mg/dL y muy severa >=1,000 mg/dL (acumulación de quilomicrones y suero lipémico con riesgo exponencial de pancreatitis aguda hipertrigliceridémica potencialmente mortal).",
                            "En TG 150–499 mg/dL la prioridad NO son los fibratos, sino cambios intensivos de estilo de vida (bajar 5–10 % de peso, suspender alcohol, eliminar bebidas azucaradas/fructosa y carbohidratos refinados), controlar DM2/hipotiroidismo y optimizar estatina. El ensayo clínico PROMINENT demostró que añadir fibratos sobre estatina en DM2 con TG moderados NO reduce eventos cardiovasculares.",
                            "Con TG >=500 mg/dL (y obligatoriamente >=1,000 mg/dL) la prioridad inmediata es prevenir pancreatitis aguda: dieta muy baja en grasas (<10–15 % de calorías totales), abstinencia estricta de alcohol, control glucémico intensivo, retiro de fármacos agravantes (estrógenos orales, retinoides, esteroides, tiazidas) e inicio inmediato de fibratos (bajan TG 30–50 %) y/o ácidos grasos omega-3 de prescripción (4 g/día).",
                            "Cuando sea necesario combinar un fibrato con una estatina, elegir siempre FENOFIBRATO y NUNCA gemfibrozilo: el gemfibrozilo inhibe la glucuronidación hepática de estatinas elevando dramáticamente sus concentraciones y disparando el riesgo de rabdomiólisis. Recordar que fenofibrato eleva funcionalmente la creatinina, requiere ajuste renal y debe evitarse si TFGe <30 mL/min.",
                            "Ante una pancreatitis aguda confirmada por hipertrigliceridemia (usualmente TG >1,000 mg/dL), además del soporte estándar de pancreatitis (hidratación moderada, analgesia y ayuno inicial), iniciar infusión continua de insulina regular IV a 0.1 U/kg/h (acompañada de dextrosa al 5–10 % cuando la glucosa sea <200–250 mg/dL, incluso sin diabetes) para activar la lipoproteína lipasa endotelial y llevar TG <500 mg/dL en 24–72 h; reservar plasmaféresis para falla orgánica o refractariedad extrema."
                        ]
                    },
                    {
                        "titulo": "Síndrome metabólico: criterios diagnósticos y enfoque sistémico",
                        "rotulos": [
                            "Fisiopatología de adiposidad visceral y resistencia insulínica",
                            "Cinco criterios armonizados IDF/AHA/NHLBI",
                            "Puntos de corte de cintura en población mexicana",
                            "Comorbilidades asociadas: MASLD, SAOS y gota",
                            "Intervención integral en estilo de vida"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-dm2-organos", "Eje sistémico del síndrome metabólico: adiposidad visceral, hígado esteatósico, dislipidemia aterogénica e hipertensión."),
                        "puntos": [
                            "El síndrome metabólico refleja la convergencia de adiposidad visceral disfuncional y resistencia a la insulina: los adipocitos viscerales liberan ácidos grasos libres al hígado y citocinas proinflamatorias (TNF-alfa, IL-6) reduciendo adiponectina, lo que produce dislipidemia aterogénica (TG altos, HDL bajo, LDL pequeñas densas), hipertensión y disfunción endotelial, duplicando el riesgo de ECVA y quintuplicando el de DM2.",
                            "Según los criterios armonizados internacionales (IDF/AHA/NHLBI 2009), el diagnóstico exige al menos TRES de cinco componentes: 1) obesidad abdominal por circunferencia de cintura específica de etnia; 2) triglicéridos >=150 mg/dL (o tratamiento); 3) c-HDL bajo (<40 mg/dL en hombres o <50 mg/dL en mujeres); 4) presión arterial >=130/85 mmHg (o tratamiento antihipertensivo); y 5) glucosa en ayuno >=100 mg/dL (o diagnóstico/tratamiento de DM2).",
                            "En la práctica clínica mexicana es indispensable aplicar el punto de corte étnico de circunferencia de cintura recomendado por IDF y consensos latinoamericanos: >=90 cm en hombres y >=80 cm en mujeres (menores que el umbral clásico estadounidense ATP III de 102/88 cm), debido a nuestra mayor predisposición a acumular grasa visceral y desarrollar resistencia insulínica con perímetros menores.",
                            "Diagnosticar síndrome metabólico obliga al R1 a tamizar activamente comorbilidades silenciosas: enfermedad hepática esteatósica asociada a disfunción metabólica (MASLD/MASH) calculando el puntaje FIB-4 (edad, AST, ALT y plaquetas) para detectar fibrosis avanzada temprana, apnea obstructiva del sueño (cuestionario STOP-BANG), hiperuricemia/gota, síndrome de ovario poliquístico y albuminuria precoz.",
                            "El manejo sistémico ataca todos los factores simultáneamente sin fragmentar al paciente: alimentación tipo mediterránea o DASH con déficit calórico moderado (500 kcal/d), eliminación de bebidas azucaradas, >=150 minutos semanales de actividad aeróbica moderada más 2 sesiones semanales de ejercicio de fuerza muscular, higiene del sueño y suspensión total de tabaquismo."
                        ]
                    },
                    {
                        "titulo": "Abordaje integral de la obesidad en México (NOM-008-SSA3-2017)",
                        "rotulos": [
                            "Marco legal y multidisciplinario de la NOM-008",
                            "Estadificación más allá del IMC (EOSS y talla baja)",
                            "Terapias prohibidas y seguridad del paciente",
                            "Farmacoterapia antiobesidad basada en evidencia",
                            "Criterios y vigilancia de la cirugía bariátrica"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-dislipidemias", "Abordaje escalonado de la obesidad en México según NOM-008-SSA3-2017: evaluación clínica, farmacoterapia moderna y cirugía bariátrica."),
                        "puntos": [
                            "Con más del 75 % de los adultos mexicanos viviendo con sobrepeso u obesidad (ENSANUT), esta debe abordarse como enfermedad crónica recidivante. En México, la NOM-008-SSA3-2017 exige manejo multidisciplinario (médico, nutricional y psicológico), historia clínica completa y consentimiento informado en terapia farmacológica o quirúrgica.",
                            "Además del IMC estándar (25–29.9 sobrepeso, >=30 obesidad), la NOM-008 ajusta umbrales en talla baja (<1.50 m mujeres / <1.60 m hombres: obesidad desde IMC >=25), complementando con índice cintura-estatura (<0.5) y estadificación de Edmonton (EOSS) por comorbilidades.",
                            "La NOM-008 prohíbe explícitamente productos milagro, fórmulas magistrales secretas, hormonas tiroideas en eutiroideos, diuréticos o anfetaminas no reguladas para bajar de peso por alto riesgo de tirotoxicosis, arritmias y muerte súbita.",
                            "Farmacoterapia antiobesidad basada en evidencia (indicada con IMC >=30 kg/m² o >=27 kg/m² con comorbilidad como DM2, HTA, dislipidemia o SAOS): semaglutida 2.4 mg SC semanal (~15 % pérdida ponderal y reducción de 20 % en MACE incluso sin diabetes en el ensayo SELECT), tirzepatida (~18–22 % pérdida ponderal), liraglutida 3 mg/d, orlistat, fentermina/topiramato (evitar en HTA no controlada o cardiopatía) y naltrexona/bupropión.",
                            "La cirugía bariátrica y metabólica (manga gástrica laparoscópica y bypass en Y de Roux) logra la mayor pérdida ponderal sostenida (25–35 %) y remisión de DM2 y SAOS; se indica clásicamente con IMC >=40 kg/m² o >=35 kg/m² con comorbilidades graves (y considerada en 30–34.9 con DM2 refractaria tras protocolo multidisciplinario). Requiere vigilancia vitalicia de hierro, B12, ácido fólico, calcio/vitamina D y tiamina ante vómitos para prevenir encefalopatía de Wernicke."
                        ],
                        "ejercicio": {
                            "pregunta": "Hombre de 41 años ingresa por pancreatitis aguda (lipasa 1,420 U/L), glucosa 156 mg/dL y triglicéridos de 2,340 mg/dL (suero lipémico). ¿Cuál es la intervención farmacológica urgente más eficaz para reducir rápidamente los triglicéridos?",
                            "respuesta": "Infusión continua de insulina regular IV a 0.1 U/kg/h acompañada de dextrosa al 5–10 % (para evitar hipoglucemia dada su glucosa basal de 156 mg/dL) con vigilancia estrecha de glucemia y potasio hasta lograr TG <500 mg/dL."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Metas lipídicas, terapias combinadas y síndrome metabólico en Medicina Interna R1",
                    "columnas": ["Escenario clínico", "Meta o umbral crítico", "Intervención de primera elección"],
                    "filas": [
                        ["ECVA / Muy alto riesgo", "c-LDL <55 mg/dL y reducción >=50 %", "Atorvastatina 40–80 mg o Rosuvastatina 20–40 mg -> + Ezetimiba -> + iPCSK9"],
                        ["Alto riesgo (LDL>=190, DM)", "c-LDL <70 mg/dL y reducción >=50 %", "Estatina alta intensidad + ajuste escalonado si fuera de meta a las 4–12 sem"],
                        ["ERC con TFGe <30 mL/min", "Seguridad muscular y renal en estatinas", "Preferir atorvastatina (sin ajuste renal); limitar rosuvastatina a máx 10 mg/d"],
                        ["TG 500–999 mg/dL", "Prevenir pancreatitis aguda", "Dieta muy baja en grasa, cero alcohol, control DM + fenofibrato y/o omega-3 4 g/d"],
                        ["Pancreatitis con TG >1,000", "Descenso rápido hasta TG <500 mg/dL", "Insulina regular IV 0.1 U/kg/h (+ dextrosa si Glu <200–250); plasmaféresis si refractaria"],
                        ["Síndrome metabólico / Obesidad", ">=3/5 criterios (cintura MX >=90/80 cm)", "Estilo de vida + NOM-008 + aGLP-1/tirzepatida (IMC>=30 o >=27+comorb.) o bariátrica"]
                    ]
                },
                "banderas_rojas": [
                    "Prescribir rosuvastatina 40 mg/día en un paciente con ERC estadio G4–G5 (TFGe <30 mL/min) o combinar gemfibrozilo con cualquier estatina por alto riesgo de rabdomiólisis.",
                    "Ignorar unos triglicéridos >500–1,000 mg/dL o indicar únicamente estatina sin dieta restrictiva, abstinencia alcohólica ni fibrato/omega-3 para prevenir pancreatitis.",
                    "Usar la fórmula de Friedewald para reportar c-LDL cuando los triglicéridos superan 400 mg/dL.",
                    "Prescribir hormonas tiroideas en eutiroideos, diuréticos o productos sin registro sanitario para bajar de peso (práctica prohibida por la NOM-008-SSA3-2017)."
                ],
                "perlas": [
                    "La atorvastatina tiene excreción biliar y es segura en dosis plenas incluso con TFGe <30 mL/min, mientras la rosuvastatina debe limitarse a máximo 10 mg/día en ERC avanzada.",
                    "Siempre pide una TSH antes de escalar estatinas ante una hipercolesterolemia nueva severa: el hipotiroidismo oculto eleva el c-LDL y multiplica el riesgo de miopatía.",
                    "Cuando necesites combinar un fibrato con una estatina, elige siempre fenofibrato y evita rotundamente gemfibrozilo por su interacción hepática miotóxica.",
                    "En el paciente posoperado de cirugía bariátrica que presenta vómitos persistentes, administra tiamina IV antes de dextrosa para prevenir encefalopatía de Wernicke aguda."
                ]
            },
            "guion": {
                "entrada": "En la cuarta lección de Endocrinología R1 abordaremos un eje clave de la prevención cardiovascular moderna: las dislipidemias, la hipertrigliceridemia severa, el síndrome metabólico y el manejo integral de la obesidad en México.",
                "puentes": [
                    "Iniciemos revisando la biología de las lipoproteínas ApoB, la validez del perfil sin ayuno, las calculadoras PREVENT y SCORE2 y el descarte obligado de causas secundarias.",
                    "Pasemos a las metas estrictas de c-LDL de menos de 55 y menos de 70 mg/dL, las estatinas de alta intensidad y la precaución renal vital que distingue a rosuvastatina de atorvastatina.",
                    "A continuación exploraremos la terapia hipolipemiante combinada cuando la estatina sola no basta: ezetimiba, inhibidores de PCSK9, ácido bempedoico e icosapento de etilo.",
                    "Después diferenciaremos la hipertrigliceridemia moderada frente a la severa mayor de 500 a 1,000 mg/dL, donde la prioridad absoluta pasa a ser prevenir o tratar la pancreatitis aguda.",
                    "En la quinta sección integraremos los criterios armonizados del síndrome metabólico con los puntos de corte de cintura para población mexicana y el tamizaje de MASLD y SAOS.",
                    "Y cerraremos con el abordaje científico y normativo de la obesidad bajo la NOM-008-SSA3-2017, los nuevos fármacos incretínicos y los criterios de cirugía bariátrica."
                ],
                "cierre": "Cada miligramo de c-LDL que reduces de manera segura y cada kilo de adiposidad visceral que tratas integralmente se traducen en menos infartos, menos pancreatitis y más años de vida saludable para tus pacientes."
            },
            "tarjetas": [
                card("¿Cuáles son los 3 grupos de pacientes que tienen indicación directa de estatina sin requerir calculadora de riesgo a 10 años?", "ECVA clínica establecida (prevención secundaria), hipercolesterolemia primaria severa (c-LDL >=190 mg/dL) y adultos de 40–75 años con diabetes mellitus."),
                card("¿A partir de qué nivel de triglicéridos se invalida la fórmula clásica de Friedewald para calcular c-LDL?", "Cuando los triglicéridos superan 400 mg/dL (en ese escenario usar ecuación de Martin-Hopkins/Sampson o medición directa de LDL)."),
                card("¿Cuáles son las metas de c-LDL en pacientes de muy alto riesgo y de alto riesgo cardiovascular?", "Muy alto riesgo (ECVA, DM con daño orgánico, ERC G4–G5): c-LDL <55 mg/dL y reducción >=50 %. Alto riesgo: c-LDL <70 mg/dL y reducción >=50 %."),
                card("¿Cuáles son los únicos dos esquemas clasificados como estatinas de alta intensidad (reducción >=50 % de c-LDL)?", "Atorvastatina 40–80 mg/día y rosuvastatina 20–40 mg/día."),
                card("¿Qué precaución renal específica debe tener el R1 con la rosuvastatina frente a la atorvastatina cuando la TFGe es <30 mL/min?", "La rosuvastatina requiere ajuste estricto (iniciar 5 mg y máximo 10 mg/día por acumulación renal), mientras la atorvastatina es de eliminación biliar y NO requiere ajuste renal."),
                card("¿Qué porcentaje adicional de reducción de c-LDL aportan la ezetimiba y los inhibidores de PCSK9 al añadirse a una estatina?", "Ezetimiba añade ~18–25 % de reducción (bloquea NPC1L1 intestinal) y los inhibidores de PCSK9 (evolocumab/alirocumab) añaden ~50–60 % de reducción adicional."),
                card("¿Por qué está contraindicado combinar gemfibrozilo con estatinas y qué fibrato debe elegirse en su lugar?", "El gemfibrozilo inhibe la glucuronidación de estatinas disparando el riesgo de rabdomiólisis; cuando se requiere combinación debe usarse fenofibrato (si TFGe >=30)."),
                card("¿Cuál es la prioridad clínica y el tratamiento agudo cuando los triglicéridos superan 1,000 mg/dL en un paciente con pancreatitis aguda?", "Bajar los TG <500 mg/dL rápidamente mediante infusión continua de insulina regular IV a 0.1 U/kg/h (+ dextrosa para evitar hipoglucemia), activando la lipoproteína lipasa."),
                card("¿Qué demostró el ensayo clínico PROMINENT sobre añadir fibratos en pacientes con DM2 y TG moderados (200–499 mg/dL) en estatina?", "Que los fibratos NO reducen eventos cardiovasculares mayores en ese grupo; su indicación principal es prevenir pancreatitis cuando los TG son >=500 mg/dL."),
                card("¿Cuáles son los 5 criterios armonizados de síndrome metabólico (se requieren >=3) y los puntos de corte de cintura en México?", "Cintura elevada (MX >=90 cm hombres / >=80 cm mujeres), TG >=150, HDL <40 H / <50 M, PA >=130/85 y glucosa en ayuno >=100 mg/dL."),
                card("¿Qué exige la NOM-008-SSA3-2017 para el manejo de la obesidad en México y qué prácticas prohíbe expresamente?", "Exige manejo integral multidisciplinario (médico, nutricional, psicológico) con ajuste de IMC en talla baja; prohíbe productos milagro, hormonas tiroideas en eutiroideos y diuréticos para bajar de peso."),
                card("¿Cuáles son los criterios de IMC para indicar farmacoterapia antiobesidad y cirugía bariátrica estándar?", "Farmacoterapia: IMC >=30 o >=27 con comorbilidad (DM2, HTA, dislipidemia, SAOS). Cirugía bariátrica: IMC >=40 o >=35 con comorbilidades graves (o 30–34.9 con DM2 refractaria en guías modernas).")
            ],
            "preguntas": [
                preg("Hombre de 64 años con infarto agudo de miocardio reciente y enfermedad renal crónica estadio G4 (TFGe 22 mL/min/1.73 m²), sin diálisis, con c-LDL de 154 mg/dL. ¿Cuál es la estatina de alta intensidad más segura y eficaz para iniciar?",
                     ["Rosuvastatina 40 mg/día", "Simvastatina 80 mg/día combinada con gemfibrozilo", "Atorvastatina 40 a 80 mg/día (eliminación biliar sin requerir ajuste en TFGe <30 mL/min)", "Pravastatina 10 mg/día únicamente"], 2,
                     "Atorvastatina no requiere ajuste en insuficiencia renal avanzada y logra alta intensidad; rosuvastatina en dosis altas está contraindicada con TFGe <30 mL/min."),
                preg("Mujer de 59 años con antecedente de EVC isquémico hace 6 meses toma atorvastatina 80 mg/día más ezetimiba 10 mg/día con excelente apego, pero su c-LDL persiste en 88 mg/dL. ¿Cuál es el siguiente paso farmacológico respaldado por las guías?",
                     ["Suspender atorvastatina y cambiar a fenofibrato 160 mg/día", "Aceptar el resultado porque ya bajó de 100 mg/dL", "Agregar un inhibidor de PCSK9 (evolocumab o alirocumab) para alcanzar la meta de c-LDL <55 mg/dL", "Agregar ácidos grasos omega-3 de venta libre"], 2,
                     "En prevención secundaria (muy alto riesgo) la meta es c-LDL <55 mg/dL; si no se logra con estatina máxima + ezetimiba, se añade un inhibidor de PCSK9 (reducción adicional 50–60 %)."),
                preg("Acude a consulta un hombre de 46 años con sobrepeso y consumo frecuente de refrescos y cerveza; su perfil en ayuno reporta CT 240 mg/dL, HDL 32 mg/dL y triglicéridos de 780 mg/dL. ¿Cuál es el riesgo inmediato más importante y la conducta prioritaria?",
                     ["Riesgo de pancreatitis aguda; indicar dieta muy baja en grasas, abstinencia estricta de alcohol, buscar causas secundarias (DM2/TSH) e iniciar fenofibrato y/o omega-3 de prescripción", "Calcular c-LDL con la fórmula de Friedewald y repetir perfil en 1 año", "Iniciar únicamente gemfibrozilo combinado con simvastatina 80 mg/día", "Indicar dieta cetogénica muy alta en grasas saturadas"], 0,
                     "Con TG >=500 mg/dL la prioridad es prevenir pancreatitis aguda mediante dieta baja en grasas, cero alcohol, control de causas secundarias y fenofibrato/omega-3; Friedewald es inválida con TG >400."),
                preg("Un paciente de 39 años sin diabetes ingresa por pancreatitis aguda severa secundaria a hipertrigliceridemia con triglicéridos de 2,800 mg/dL y glucemia de 128 mg/dL. ¿Cuál es el tratamiento intravenoso de primera línea para depurar rápidamente los quilomicrones?",
                     ["Bolo de furosemida IV y bicarbonato de sodio", "Infusión continua de insulina regular IV a 0.1 U/kg/h junto con solución con dextrosa al 5–10 % para prevenir hipoglucemia, hasta alcanzar TG <500 mg/dL", "Atorvastatina 80 mg por sonda nasogástrica como monoterapia", "Heparina a dosis anticoagulante plena en bolo repetido"], 1,
                     "La insulina IV activa potentemente la lipoproteína lipasa endotelial reduciendo los triglicéridos de forma rápida y segura; se añade dextrosa concomitante para evitar hipoglucemia."),
                preg("Mujer de 51 años acude a consulta por colesterol LDL de 218 mg/dL de reciente aparición junto con aumento de peso discreto, intolerancia al frío y fatiga. ¿Qué estudio diagnóstico de causa secundaria es obligatorio antes de escalar hipolipemiantes?",
                     ["Cortisol libre urinario de 24 horas", "TSH sérica para descartar hipotiroidismo primario", "Biopsia hepática percutánea", "Angiografía coronaria diagnóstica"], 1,
                     "El hipotiroidismo es una causa secundaria clásica de hipercolesterolemia severa (reduce receptores hepáticos de LDL) y predispone a miopatía si se inician estatinas antes de corregirlo."),
                preg("¿Qué fármaco hipolipemiante aprobado para intolerancia verdadera a estatinas actúa como profármaco activado exclusivamente en el hígado, evitando toxicidad muscular esquelética?",
                     ["Gemfibrozilo", "Colestiramina", "Niacina de liberación prolongada", "Ácido bempedoico"], 3,
                     "El ácido bempedoico inhibe la ATP-citrato liasa únicamente en hepatocitos (carece de la enzima activadora en músculo esquelético), reduciendo LDL y MACE sin miotoxicidad."),
                preg("Una mujer mexicana de 44 años tiene circunferencia de cintura de 86 cm, presión arterial de 134/86 mmHg, glucosa en ayuno de 108 mg/dL, triglicéridos de 172 mg/dL y c-HDL de 46 mg/dL. ¿Cumple criterios diagnósticos armonizados de síndrome metabólico para población mexicana?",
                     ["No cumple, porque su cintura es menor a 88 cm y su glucosa menor a 126 mg/dL", "Sí cumple los 5 criterios completos (cintura >=80 cm en mujer mexicana, PA >=130/85, ayuno >=100, TG >=150 y HDL <50 mg/dL)", "Solo cumple 2 criterios y requiere prueba de tolerancia oral obligatoria", "El síndrome metabólico requiere IMC >=35 kg/m² obligatoriamente"], 1,
                     "Usando los puntos de corte étnicos de cintura para población mexicana/latinoamericana (>=80 cm en mujeres, >=90 cm en hombres), reúne los 5 criterios armonizados (bastan >=3)."),
                preg("¿Qué fármaco antiobesidad demostró en el ensayo clínico SELECT reducir en 20 % los eventos cardiovasculares mayores (infarto, EVC o muerte CV) en adultos con IMC >=27 kg/m² y ECVA establecida incluso SIN diabetes mellitus?",
                     ["Orlistat 120 mg cada 8 horas", "Levotiroxina en dosis supresivas", "Fentermina en monoterapia continua", "Semaglutida 2.4 mg subcutánea semanal"], 3,
                     "El ensayo SELECT demostró beneficio cardiovascular directo con semaglutida 2.4 mg/semana en pacientes con sobrepeso/obesidad y enfermedad cardiovascular establecida sin diabetes.")
            ],
            "caso": {
                "titulo": "Consulta externa y urgencias: paciente de muy alto riesgo con dislipidemia mixta y obesidad",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en consulta de Medicina Interna a un hombre mexicano de 56 años, posoperado de angioplastia coronaria con stent por infarto agudo de miocardio hace 6 semanas. Tiene IMC de 33.4 kg/m², cintura de 106 cm, HTA controlada y ERC estadio G4 (TFGe 25 mL/min/1.73 m²). Llega sin estatina porque suspendió rosuvastatina 40 mg que le indicaron afuera tras presentar mialgias leves (CK normal). Su perfil en ayuno muestra c-LDL 164 mg/dL, HDL 36 mg/dL, TG 182 mg/dL y TSH normal. ¿Qué estatina y qué meta de c-LDL estableces hoy?",
                        "opciones": [
                            {"t": "Establecer meta estricta de c-LDL <55 mg/dL (y reducción >=50 %), explicar que rosuvastatina 40 mg estaba sobredosificada para su TFGe <30 mL/min e iniciar atorvastatina 40–80 mg/día (sin ajuste renal) idealmente combinada con ezetimiba 10 mg/día", "ok": True, "ir": "n2", "fb": "Criterio farmacológico impecable. Detectaste el error de dosificación renal de rosuvastatina en TFGe <30, cambiaste a atorvastatina segura en ERC y fijaste la meta correcta de <55 mg/dL."},
                            {"t": "Reiniciar rosuvastatina 40 mg/día y añadir gemfibrozilo 600 mg cada 12 horas para bajar también los triglicéridos de 182 mg/dL", "ok": False, "ir": "n1", "fb": "Combinación altamente miotóxica: rosuvastatina a dosis plena se acumula con TFGe <30 y el gemfibrozilo dispara el riesgo de rabdomiólisis con estatinas."},
                            {"t": "Declararlo intolerante definitivo a todas las estatinas y fijar meta de c-LDL <130 mg/dL solo con dieta", "ok": False, "ir": "n1", "fb": "Error grave en prevención secundaria: sin terapia intensiva para llegar a <55 mg/dL su riesgo de reinfarto es altísimo."}
                        ]
                    },
                    "n2": {
                        "texto": "A las 8 semanas el paciente tolera perfectamente atorvastatina 80 mg + ezetimiba 10 mg/día sin mialgias. Su perfil lipídico de control reporta c-LDL de 78 mg/dL y TG de 165 mg/dL. ¿Cuál es el siguiente paso terapéutico para alcanzar su meta de prevención secundaria?",
                        "opciones": [
                            {"t": "Escalonar a un inhibidor de PCSK9 (evolocumab o alirocumab SC) para reducir el c-LDL un 50–60 % adicional y llevarlo con seguridad por debajo de 55 mg/dL", "ok": True, "ir": "n3", "fb": "Excelente escalonamiento basado en evidencia (FOURIER / ODYSSEY OUTCOMES): al seguir >=55 mg/dL pese a estatina máxima + ezetimiba, el inhibidor de PCSK9 es el paso correcto."},
                            {"t": "Cambiar atorvastatina por fenofibrato 160 mg/día porque los triglicéridos están en 165 mg/dL", "ok": False, "ir": "n2", "fb": "Doble error: el fenofibrato está contraindicado con TFGe <30 mL/min y no logra reducir c-LDL ni eventos cardiovasculares en este escenario."},
                            {"t": "No hacer cambios porque 78 mg/dL ya es un resultado excelente para cualquier paciente", "ok": False, "ir": "n2", "fb": "Insuficiente: tras un infarto reciente, permanecer en 78 mg/dL deja un riesgo residual alto por encima de la meta estricta de <55 mg/dL."}
                        ]
                    },
                    "n3": {
                        "texto": "Con el inhibidor de PCSK9 su c-LDL baja a 38 mg/dL. El paciente te comenta que quiere bajar de peso (IMC 33.4 kg/m², cintura 106 cm, sin diabetes pero con glucemia en ayuno de 108 mg/dL y SAOS leve) y te pregunta si puede tomar 'cápsulas naturales con hormona tiroidea y diurético' que le ofreció un conocido. ¿Cuál es tu recomendación conforme a evidencia y NOM-008?",
                        "opciones": [
                            {"t": "Prohibir rotundamente las cápsulas con hormona tiroidea y diurético (riesgo de arritmia/tirotoxicosis y prohibido por NOM-008), integrar manejo multidisciplinario nutricional/ejercicio y proponer semaglutida 2.4 mg SC semanal por su pérdida ponderal sostenida y beneficio cardiovascular demostrado (SELECT)", "ok": True, "ir": "fin", "fb": "Atención integral de primer nivel: proteges al paciente de terapias peligrosas no reguladas y aplicas evidencia cardiovascular contemporánea para obesidad y síndrome metabólico."},
                            {"t": "Autorizar las cápsulas de hormona tiroidea por 2 meses para darle un impulso inicial al metabolismo", "ok": False, "ir": "n3", "fb": "Práctica peligrosa y prohibida por NOM-008: en un paciente con infarto reciente puede desencadenar angina, fibrilación auricular o reinfarto."},
                            {"t": "Prescribir fentermina 30 mg diarios porque es más barata y no tiene riesgos cardiovasculares", "ok": False, "ir": "n3", "fb": "Contraindicado: los simpaticomiméticos como la fentermina elevan frecuencia cardiaca y presión arterial y están contraindicados en cardiopatía isquémica reciente."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manejo cardiometabólico sobresaliente. Ajustaste la estatina a la función renal, lograste c-LDL <55 mg/dL con terapia triple y abordaste la obesidad bajo NOM-008 y evidencia cardiovascular."
                    }
                }
            },
            "guias": [
                {"nombre": "ESC / EAS — Guidelines for the Management of Dyslipidaemias: Lipid Modification to Reduce Cardiovascular Risk", "anio": 2019, "url": "https://academic.oup.com/eurheartj/article/41/1/111/5556353"},
                {"nombre": "ACC — 2022 Expert Consensus Decision Pathway on the Role of Nonstatin Therapies for LDL-Cholesterol Lowering", "anio": 2022, "url": "https://www.jacc.org/doi/10.1016/j.jacc.2022.07.006"},
                {"nombre": "AHA — Predicting Risk of Cardiovascular Disease EVENTs (PREVENT) Risk Equations Scientific Statement", "anio": 2024, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001191"},
                {"nombre": "DOF México — NOM-008-SSA3-2017 Para el tratamiento integral del sobrepeso y la obesidad", "anio": 2018, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5523105&fecha=18/05/2018"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r1-b4-suprarrenal-calcio",
            "numero": 5,
            "anio": "R1",
            "bloque": 4,
            "titulo": "Trastornos suprarrenales y del calcio básicos",
            "subtitulo": "Insuficiencia suprarrenal primaria vs secundaria, crisis suprarrenal aguda, algoritmo de hipercalcemia por PTH e hipocalcemia aguda",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Addison vs secundaria, crisis suprarrenal (hidrocortisona IV inmediata), hipercalcemia guiada por PTH y hipocalcemia aguda con magnesio",
            "preguntaInicial": "Ingresa a urgencias un hombre de 44 años con dolor abdominal intenso, vómitos, hiperpigmentación en pliegues palmares y encías, TA 76/44 mmHg refractaria a 2 litros de NaCl 0.9 %, Na 126 mEq/L, K 5.9 mEq/L y glucosa de 54 mg/dL: ¿esperas el cortisol sérico antes de tratar o cuál es tu orden inmediata?",
            "resumen": {
                "intro": "Los trastornos de la corteza suprarrenal y del metabolismo del calcio figuran entre las urgencias endocrinas más decisivas del primer año de Medicina Interna. Una crisis suprarrenal aguda no reconocida mata rápidamente por choque refractario, una hipercalcemia severa deteriora el sensorio y el riñón en horas, y una hipocalcemia aguda amenaza con tetania, laringoespasmo y torsades de pointes. En esta quinta lección dominarás el diagnóstico diferencial entre falla suprarrenal primaria y secundaria, el rescate inmediato de la crisis, el algoritmo de hipercalcemia por PTH y la reposición segura de calcio y magnesio.",
                "secciones": [
                    {
                        "titulo": "Insuficiencia suprarrenal primaria (Addison) vs secundaria y terciaria",
                        "rotulos": [
                            "Diferencia fisiopatológica: aldosterona preservada o ausente",
                            "Fenotipo clínico y bioquímico de la enfermedad de Addison",
                            "Etiologías clave en México: autoinmune, TB y hemorragia",
                            "Insuficiencia secundaria y terciaria por glucocorticoides",
                            "Claves rápidas para distinguir primaria vs secundaria"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-suprarrenal-calcio", "Eje hipotálamo-hipófisis-suprarrenal y homeostasis paratiroidea del calcio: diferenciación de falla primaria y secundaria."),
                        "puntos": [
                            "La diferencia fisiológica clave radica en la aldosterona: en la insuficiencia suprarrenal PRIMARIA (enfermedad de Addison) se destruye toda la corteza suprarrenal provocando déficit de cortisol Y aldosterona (+ andrógenos) con elevación intensa de ACTH y POMC hipofisaria; en la SECUNDARIA (hipófisis) y TERCIARIA (hipotálamo) falta ACTH/cortisol, pero la zona glomerulosa sigue controlada por el sistema renina-angiotensina preservando intacta la aldosterona.",
                            "El fenotipo clásico de la enfermedad de Addison combina manifestaciones de déficit glucocorticoide (astenia profunda, pérdida ponderal, anorexia, náusea, dolor abdominal e hipoglucemia), exceso de POMC/MSH (hiperpigmentación mucocutánea en pliegues palmares, encías, nudillos, areolas y cicatrices recientes) y déficit mineralocorticoide (avidez por sal, hipotensión ortostática severa, hiponatremia, HIPERKALEMIA y acidosis metabólica leve sin brecha aniónica).",
                            "Entre las etiologías primarias destacan la adrenalitis autoinmune (asociada a vitíligo, tiroiditis de Hashimoto o DM1 en síndromes poliglandulares), la tuberculosis suprarrenal (crucial en México; busca calcificaciones suprarrenales en TC), infecciones oportunistas en VIH (CMV, histoplasmosis), metástasis bilaterales (pulmón, mama, melanoma), hemorragia suprarrenal bilateral (Waterhouse-Friderichsen/SAF) e inhibidores de puntos de control inmunitario.",
                            "La causa más frecuente en el hospital es la insuficiencia TERCIARIA iatrogénica por supresión del eje tras uso crónico de glucocorticoides exógenos (>=5–7.5 mg/d de prednisona o equivalente por >3 semanas, incluyendo esteroides intraarticulares repetidos o productos 'milagro' ocultos) suspendidos bruscamente; las causas secundarias incluyen adenomas/cirugía hipofisaria, apoplejía hipofisaria y síndrome de Sheehan posparto.",
                            "Dos signos negativos distinguen inmediatamente la falla secundaria/terciaria en el pase de visita: NO produce hiperpigmentación cutánea (ACTH baja) y NO produce hiperkalemia (aldosterona conservada). Sin embargo, SÍ genera hiponatremia dilucional severa idéntica a un SIADH —porque la falta de cortisol desinhibe la secreción de ADH— además de hipoglucemia y posibles déficits de otros ejes hipofisarios."
                        ]
                    },
                    {
                        "titulo": "Diagnóstico hormonal y tratamiento crónico de la insuficiencia suprarrenal",
                        "rotulos": [
                            "Cortisol matutino 8:00 am y ACTH simultánea",
                            "Prueba de estimulación con cosintropina (ACTH 250 mcg)",
                            "Trampa de la cosintropina en lesión hipofisaria reciente",
                            "Reemplazo fisiológico con hidrocortisona y fludrocortisona",
                            "Educación obligatoria en días de enfermedad"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-suprarrenal-calcio", "Algoritmo diagnóstico de insuficiencia suprarrenal (cortisol 8 am, ACTH y cosintropina) y manejo agudo de crisis."),
                        "puntos": [
                            "En el paciente estable el tamizaje inicial consiste en obtener simultáneamente cortisol sérico matutino a las 8:00 am y ACTH plasmática: un cortisol 8:00 am <3–5 mcg/dL con ACTH marcadamente elevada (>2 veces el límite superior normal) confirma prácticamente insuficiencia primaria; un cortisol >15–18 mcg/dL (>14–15 en inmunoensayos monoclonales modernos más específicos) prácticamente descarta insuficiencia suprarrenal.",
                            "Si el cortisol 8:00 am cae en zona gris (5–15 mcg/dL) o se requiere confirmación formal, se realiza prueba de estimulación con cosintropina (ACTH sintética 250 mcg IV o IM) midiendo cortisol basal, a los 30 y 60 minutos: una respuesta normal exige pico >=18 mcg/dL (>=14–15 en ensayos monoclonales); un pico inferior confirma el diagnóstico y la ACTH basal distingue primaria de central.",
                            "Trampa diagnóstica fundamental: durante las primeras 4 a 6 semanas posteriores a una lesión o cirugía hipofisaria aguda (como resección de adenoma o apoplejía), la corteza suprarrenal aún no se ha atrofiado y puede responder falsamente normal a 250 mcg de cosintropina; en esa ventana temprana guiarse por cortisol matutino basal y clínica.",
                            "El mantenimiento crónico busca replicar el ritmo circadiano evitando sobredosificación (Cushing iatrogénico): hidrocortisona oral 15–25 mg/día dividida en 2–3 tomas (dosis mayor al despertar, p. ej. 10–15 mg am y 5–10 mg tarde temprana) o prednisona 3–5 mg/d. Exclusivamente en la forma PRIMARIA se añade fludrocortisona (0.05–0.2 mg/día) titulada según presión arterial, ortostatismo, potasio y renina plasmática.",
                            "La educación en 'reglas de días de enfermedad' previene muertes evitables: portar tarjeta o brazalete de alerta médica, duplicar o triplicar la dosis oral de hidrocortisona durante fiebre (>38 °C) o infección, autoaplicarse hidrocortisona 100 mg IM de rescate (o acudir de inmediato a urgencias) si hay vómitos o diarrea que impidan la absorción oral, y recibir esteroide IV en cirugías mayores."
                        ]
                    },
                    {
                        "titulo": "Crisis suprarrenal aguda: reconocimiento y protocolo inmediato en guardia",
                        "rotulos": [
                            "Presentación de choque refractario y abdomen agudo médico",
                            "Regla innegociable: NO esperar resultados de laboratorio",
                            "Hidrocortisona IV en bolo y dosis de mantenimiento 24 h",
                            "Reanimación hídrica, dextrosa y ajuste en hiponatremia",
                            "Tratamiento del precipitante y alternativa con dexametasona"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-suprarrenal-calcio", "Protocolo de emergencia en crisis suprarrenal aguda: hidrocortisona IV inmediata, volumen y dextrosa."),
                        "puntos": [
                            "La crisis suprarrenal aguda se manifiesta por hipotensión grave o choque hipovolémico/distributivo REFRACTARIO a volumen y vasopresores (el cortisol es permisivo para los receptores adrenérgicos vasculares), fiebre inexplicable, dolor abdominal intenso con defensa que simula un abdomen agudo quirúrgico, vómitos, confusión, hiponatremia, hiperkalemia (en primaria) e hipoglucemia, precipitada por infección, trauma, cirugía u omisión de esteroides.",
                            "REGLA INNEGOCIABLE DE GUARDIA: jamás esperar resultados de cortisol ni realizar prueba de cosintropina antes de tratar a un paciente hemodinámicamente inestable. Al canalizar la vía venosa puede extraerse un tubo rápido para cortisol y ACTH basales, pero la hidrocortisona IV se administra de inmediato sin retrasar un solo minuto.",
                            "Protocolo esteroideo de elección: hidrocortisona 100 mg IV en bolo estat, seguido de 200 mg cada 24 horas administrados como 50 mg IV cada 6 horas o en infusión intravenosa continua. A dosis de estrés (>50 mg/día), la hidrocortisona ejerce suficiente actividad mineralocorticoide intrínseca y NO requiere fludrocortisona durante la fase aguda.",
                            "Reanimación concomitante: solución salina al 0.9 % vigorosa (1,000 mL en la primera hora y 2–4 L en 24 h vigilando congestión pulmonar y cuidando NO sobrecorregir una hiponatremia crónica >6–8 mEq/L en 24 h, pues la hidrocortisona suprime rápidamente la ADH disparando acuaresis brusca) junto con dextrosa IV para corregir y prevenir hipoglucemia.",
                            "En crisis leve sin diagnóstico previo donde se planee hacer cosintropina en las próximas horas, la dexametasona 4 mg IV no tiene reacción cruzada en el ensayo de cortisol sérico pero carece de actividad mineralocorticoide; ante choque franco o sospecha de Addison grave preferir siempre hidrocortisona y tratar agresivamente el foco infeccioso precipitante."
                        ],
                        "ejercicio": {
                            "pregunta": "Hombre de 49 años con artritis reumatoide suspendió prednisona 15 mg/d hace 4 días; llega con TA 78/46 refractaria a 2 L de NaCl 0.9 %, Na 127, K 4.1 y glucosa 58 mg/dL. ¿Por qué su K es normal y cuál es el tratamiento inmediato?",
                            "respuesta": "El potasio es normal por tratarse de insuficiencia terciaria (aldosterona intacta). Sin esperar laboratorio, administrar hidrocortisona 100 mg IV bolo seguido de 200 mg/24 h (50 mg c/6 h), dextrosa IV, NaCl 0.9 % y tratar el factor precipitante."
                        }
                    },
                    {
                        "titulo": "Hipercalcemia: cálculo correcto, clínica y algoritmo guiado por PTH",
                        "rotulos": [
                            "Calcio corregido por albúmina vs calcio ionizado",
                            "Manifestaciones sistémicas y hallazgos en el ECG",
                            "Paso diagnóstico decisivo: medición de PTH intacta",
                            "Hipercalcemia PTH-dependiente: HPTP vs HHF",
                            "Hipercalcemia PTH-independiente: malignidad y calcitriol"
                        ],
                        "figura": fig_png("mi-r1-nb3-b4-suprarrenal-calcio", "Regulación del calcio por PTH y vitamina D y algoritmo etiológico diferencial de hipercalcemia e hipocalcemia."),
                        "puntos": [
                            "Aproximadamente 40–45 % del calcio sérico circula unido a albúmina y 50 % como calcio ionizado biológicamente activo. Ante hipoalbuminemia el calcio total subestima la calcemia real: calcular calcio corregido = Ca medido + 0.8 × (4.0 - albúmina en g/dL), pero en UCI, acidosis/alcalosis, ERC o mieloma solicitar directamente calcio ionizado (verdadero estándar de oro).",
                            "La clínica sistémica depende de magnitud y velocidad de ascenso: renal (poliuria y deshidratación severa por diabetes insípida nefrogénica, nefrolitiasis, lesión renal aguda), digestiva (estreñimiento, náusea, vómito, úlcera péptica, pancreatitis), ósea (osteoporosis, dolor óseo), neuropsiquiátrica (confusión, estupor, coma) y cardiovascular (hipertensión, bradicardia, bloqueos y acortamiento característico del intervalo QT en el ECG).",
                            "Confirmada la hipercalcemia verdadera, el examen más decisivo del algoritmo etiológico es la hormona paratiroidea intacta (PTHi), que separa de inmediato las causas PTH-dependientes (PTH elevada o inapropiadamente normal pese al calcio alto) de las PTH-independientes (PTH francamente suprimida, <20 pg/mL).",
                            "En hipercalcemia PTH-dependiente, la causa #1 (y causa principal en ambulatorios) es el hiperparatiroidismo primario (>80 % adenoma solitario, hipofosfatemia e hipercalciuria; operar si síntomas, Ca >1 mg/dL sobre LSN, osteoporosis, TFGe <60, litiasis o <50 años). Descartar siempre hipercalcemia hipocalciúrica familiar (HHF: relación aclaramiento Ca/Cr en orina de 24 h <0.01, benigna, NO operar) y uso crónico de litio o tiazidas.",
                            "En hipercalcemia PTH-independiente (PTH <20 pg/mL), la causa #1 en hospitalizados es la malignidad por tres mecanismos: humoral por PTHrP (carcinoma escamoso pulmonar/cabeza y cuello, renal), osteólisis local (mieloma múltiple, cáncer de mama) o producción ectópica de calcitriol (linfomas). Otras causas incluyen enfermedades granulomatosas (sarcoidosis, tuberculosis -> calcitriol elevado), intoxicación por vitamina D, tirotoxicosis, inmovilización y síndrome leche-álcali."
                        ]
                    },
                    {
                        "titulo": "Manejo agudo escalonado de la hipercalcemia moderada y severa",
                        "rotulos": [
                            "Estratificación de gravedad y criterios de hospitalización",
                            "Paso 1: reanimación vigorosa con NaCl 0.9 % (sin furosemida rutinaria)",
                            "Paso 2: calcitonina como puente rápido de 48 horas",
                            "Paso 3: ácido zoledrónico y denosumab en ERC",
                            "Terapias dirigidas: esteroides y hemodiálisis de rescate"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-suprarrenal-calcio", "Manejo agudo escalonado de la hipercalcemia severa: hidratación salina, calcitonina puente y terapia antirresortiva."),
                        "puntos": [
                            "Estratificación terapéutica: hipercalcemia leve (<12 mg/dL, estudio ambulatorio, hidratación oral y retiro de tiazidas/calcio), moderada (12–13.9 mg/dL, tratar agudamente si es sintomática o de ascenso rápido) y severa (>=14 mg/dL, o cualquier nivel con deterioro neurológico, lesión renal aguda o alteración ECG -> hospitalización y protocolo IV urgente).",
                            "Paso 1 (pilar inmediato): hidratación intravenosa vigorosa con NaCl 0.9 % a 200–300 mL/h iniciales buscando sostener gasto urinario de 100–150 mL/h (con cautela en IC/ERC); corrige la depleción de volumen, restaura la TFG e inhibe la reabsorción proximal acoplada de Na y Ca promoviendo calciuresis. NO usar furosemida de rutina (agrava deshidratación y calcio); reservarla únicamente ante sobrecarga hídrica clínica.",
                            "Paso 2 (puente de acción rápida en 4–6 horas): calcitonina de salmón (4 UI/kg SC o IM cada 12 horas por máximo 48 horas), que inhibe la resorción osteoclástica y eleva la calciuresis reduciendo el calcio 1–2 mg/dL rápidamente; suspender tras 48 horas porque desarrolla taquifilaxia por regulación a la baja de receptores.",
                            "Paso 3 (antirresortivo definitivo, inicio 24–48 h, duración semanas): bisfosfonatos IV, prefiriendo ácido zoledrónico (4 mg IV en 15–30 min) sobre pamidronato, evitando o ajustando si TFGe <30–35 mL/min por nefrotoxicidad. En ERC avanzada o refractariedad a bisfosfonatos emplear denosumab (anticuerpo anti-RANKL, 60–120 mg SC, sin toxicidad renal, vigilando hipocalcemia posterior).",
                            "Terapias dirigidas según etiología: glucocorticoides (prednisona 20–40 mg/d VO o hidrocortisona 200 mg/d IV) en hipercalcemia mediada por calcitriol (linfomas, sarcoidosis, tuberculosis, intoxicación por vitamina D), inhibiendo la 1-alfa-hidroxilasa en 2–5 días; y hemodiálisis con baño bajo en calcio en hipercalcemia potencialmente mortal (>18 mg/dL), coma o anuria."
                        ]
                    },
                    {
                        "titulo": "Hipocalcemia aguda: manifestaciones, causas y el candado del magnesio",
                        "rotulos": [
                            "Principales causas hospitalarias de hipocalcemia",
                            "Irritabilidad neuromuscular: Chvostek, Trousseau y tetania",
                            "Riesgo cardiovascular: QTc prolongado y torsades",
                            "Reposición aguda segura con gluconato de calcio IV",
                            "Candado del magnesio y transición a vía oral"
                        ],
                        "figura": fig_svg("mi-r1-b4-svg-suprarrenal-calcio", "Reconocimiento de hipocalcemia sintomática (Chvostek, Trousseau, QTc largo), gluconato de calcio IV y candado de magnesio."),
                        "puntos": [
                            "Descartada la pseudohipocalcemia por hipoalbuminemia, las causas hospitalarias principales incluyen hipoparatiroidismo posquirúrgico (post-tiroidectomía/paratiroidectomía, causa #1), déficit grave de vitamina D, ERC avanzada (hiperfosfatemia y falta de calcitriol), pancreatitis aguda (saponificación), transfusión masiva (quelación por citrato), síndrome de lisis tumoral, síndrome de hueso hambriento, denosumab/zoledrónico e hipomagnesemia severa.",
                            "Produce hiperexcitabilidad neuromuscular progresiva: parestesias periorales y acras, calambres, espasmo carpopedal (tetania), laringoespasmo con estridor y convulsiones. En la exploración física destacan el signo de Chvostek (contracción facial al percutir el nervio facial delante del trago; menos específico) y el signo de Trousseau (espasmo carpopedal al inflar el baumanómetro >20 mmHg sobre PAS por 3 minutos; altamente sensible y específico).",
                            "En el aparato cardiovascular prolonga característicamente el segmento ST y el intervalo QTc, predisponiendo a taquicardia ventricular polimórfica (torsades de pointes), hipotensión e insuficiencia cardiaca reversible; todo caso moderado o severo exige ECG basal de 12 derivaciones y monitorización cardiaca continua.",
                            "Ante hipocalcemia sintomática, QTc prolongado o calcio corregido <7.5 mg/dL, administrar gluconato de calcio al 10 % IV (1–2 g = 10–20 mL, 90–180 mg de Ca elemental) diluidos en 50–100 mL de dextrosa 5 % o NaCl 0.9 % en infusión lenta de 10–20 minutos con monitoreo ECG (nunca en bolo rápido), seguido de infusión continua (0.5–1.5 mg/kg/h de Ca elemental). Preferir gluconato sobre cloruro de calcio en vía periférica porque el cloruro es intensamente vesicante.",
                            "CANDADO DEL MAGNESIO: la hipomagnesemia (<1.5 mg/dL, común en alcoholismo, diarrea, diuréticos de asa o IBP) bloquea tanto la secreción de PTH como la sensibilidad tisular a la PTH. La hipocalcemia NO corregirá de forma sostenida hasta reponer simultáneamente el magnesio (sulfato de magnesio 1–2 g IV en 15–30 min y mantenimiento), traslapando luego a sales de calcio oral más calcitriol."
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 52 años post-tiroidectomía total hace 24 h presenta parestesias, Trousseau positivo, QTc 515 ms, Ca corregido 6.9 mg/dL y Mg 1.1 mg/dL. ¿Cuáles son las dos intervenciones IV inmediatas?",
                            "respuesta": "1) Gluconato de calcio al 10 % 1–2 g IV diluidos en 50–100 mL en 10–20 min con monitoreo ECG continuo (seguido de infusión y calcio oral + calcitriol); 2) Sulfato de magnesio 2 g IV lento, pues sin corregir la hipomagnesemia la hipocalcemia persistirá refractaria."
                        }
                    }
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de guardia: trastornos suprarrenales y del metabolismo del calcio",
                    "columnas": ["Entidad clínica", "Clave diagnóstica inmediata", "Tratamiento de elección y candado de guardia"],
                    "filas": [
                        ["Addison (primaria)", "Hiperpigmentación + hipoNa + hiperK + ACTH alta", "Hidrocortisona 15–25 mg/d + fludrocortisona 0.05–0.2 mg/d + días de enfermedad"],
                        ["Insuficiencia secundaria", "SIN hiperpigmentación, SIN hiperK (sí hipoNa)", "Hidrocortisona 15–25 mg/d (NO requiere fludrocortisona); cosintropina confirma"],
                        ["Crisis suprarrenal", "Choque refractario + dolor abdominal + hipoglucemia", "NO esperar labs: hidrocortisona 100 mg IV bolo -> 200 mg/24 h + NaCl 0.9% + dextrosa"],
                        ["Hipercalcemia PTH alta", "Ca corregido/ionizado alto + PTHi alta o normal", "Hiperparatiroidismo 1.º (descartar HHF con aclaramiento Ca/Cr <0.01 antes de operar)"],
                        ["Hipercalcemia severa PTH baja", "Ca >=14 o sintomática + PTHi <20 (malignidad)", "NaCl 0.9% vigoroso (no furosemida rutina) + calcitonina 48 h + zoledrónico/denosumab"],
                        ["Hipocalcemia aguda", "Trousseau/Chvostek, tetania, QTc prolongado", "Gluconato de calcio 10% 1–2 g IV en 10–20 min + ECG + corregir hipomagnesemia"]
                    ]
                },
                "banderas_rojas": [
                    "Retrasar la administración de hidrocortisona IV en un paciente inestable con sospecha de crisis suprarrenal para esperar el resultado del cortisol o realizar una prueba de cosintropina.",
                    "Administrar furosemida de rutina en hipercalcemia aguda antes de rehidratar vigorosamente con solución salina isotónica (empeora depleción de volumen y calcio).",
                    "Infusión rápida en bolo sin diluir de calcio IV o administración de cloruro de calcio por vía venosa periférica (riesgo de asistolia y necrosis cutánea por extravasación).",
                    "Intentar corregir una hipocalcemia refractaria sin medir ni reponer simultáneamente el magnesio sérico."
                ],
                "perlas": [
                    "La hiperkalemia distingue de inmediato la insuficiencia suprarrenal primaria (falta aldosterona) de la secundaria/terciaria por esteroides (aldosterona intacta), aunque ambas producen hiponatremia.",
                    "El calcio ionizado directo es el estándar de oro en UCI y alteraciones ácido-base; recuerda que la alcalosis respiratoria aguda (hiperventilación) reduce el calcio ionizado y desencadena tetania con calcio total normal.",
                    "En hipercalcemia severa por malignidad con TFGe <30 mL/min, el denosumab sustituye de forma segura al ácido zoledrónico porque no depende de depuración renal.",
                    "El signo de Trousseau (espasmo carpopedal con manguito >20 mmHg sobre PAS por 3 min) es mucho más específico que el signo de Chvostek para confirmar tetania hipocalcémica latente."
                ]
            },
            "guion": {
                "entrada": "Cerramos el bloque de Endocrinología de Medicina Interna R1 integrando dos áreas críticas de guardia y hospitalización: los trastornos suprarrenales y las alteraciones agudas del metabolismo del calcio.",
                "puentes": [
                    "Empecemos estableciendo la diferencia fisiológica esencial entre la insuficiencia suprarrenal primaria o enfermedad de Addison y las formas secundaria y terciaria por esteroides.",
                    "Pasemos al diagnóstico bioquímico ordenado con cortisol matutino, ACTH y prueba de estimulación con cosintropina, junto con las reglas de sustitución crónica y días de enfermedad.",
                    "Ahora revisaremos el protocolo salvavidas de la crisis suprarrenal aguda: por qué nunca se esperan laboratorios y cómo combinar hidrocortisona en bolo, solución salina y dextrosa.",
                    "En la cuarta sección cambiaremos al eje del calcio: cómo corregir adecuadamente la calcemia por albúmina o medir calcio ionizado y clasificar toda hipercalcemia usando la PTH intacta.",
                    "A continuación veremos el tratamiento escalonado de la hipercalcemia moderada y severa, desde la hidratación salina vigorosa y la calcitonina puente hasta el ácido zoledrónico y el denosumab.",
                    "Y concluiremos con la hipocalcemia aguda: los signos de Chvostek y Trousseau, la vigilancia del QTc, la infusión segura de gluconato de calcio IV y el candado indispensable del magnesio."
                ],
                "cierre": "Con esta lección completas el Bloque 4 de Medicina Interna R1. Lleva contigo las tres reglas de oro de hoy: hidrocortisona inmediata ante crisis suprarrenal, PTH intacta como brújula de toda hipercalcemia y magnesio obligatorio en toda hipocalcemia."
            },
            "tarjetas": [
                card("¿Qué hallazgos clínicos y electrolíticos distinguen la insuficiencia suprarrenal primaria (Addison) de la secundaria/terciaria?", "Primaria: hiperpigmentación mucocutánea + hiponatremia + HIPERKALEMIA (déficit de aldosterona). Secundaria/terciaria: SIN hiperpigmentación y SIN hiperkalemia (aldosterona intacta), pero sí hiponatremia."),
                card("¿Cuál es la causa más frecuente de insuficiencia suprarrenal en la práctica clínica general?", "Insuficiencia suprarrenal terciaria iatrogénica por supresión del eje tras uso crónico de glucocorticoides exógenos (>=5–7.5 mg/d de prednisona por >3 semanas) suspendidos abruptamente."),
                card("¿Cómo se interpreta el cortisol sérico matutino (8:00 am) y la prueba de estimulación con cosintropina (250 mcg)?", "Cortisol 8 am <3–5 mcg/dL con ACTH alta confirma primaria; >15–18 mcg/dL la descarta; zona gris requiere cosintropina 250 mcg IV/IM (respuesta normal pico >=18 mcg/dL o >=14–15 en ensayos monoclonales)."),
                card("¿Cuál es el protocolo inmediato de una crisis suprarrenal aguda en urgencias?", "NO esperar resultados de laboratorio: hidrocortisona 100 mg IV en bolo seguida de 200 mg/24 h (50 mg IV c/6 h o infusión continua) + NaCl 0.9 % vigoroso + dextrosa IV y tratar precipitante."),
                card("¿Por qué NO se necesita fludrocortisona durante la fase aguda de una crisis suprarrenal tratada con hidrocortisona 200 mg/24 h?", "Porque a dosis de estrés (>50 mg/día), la hidrocortisona ejerce actividad mineralocorticoide intrínseca suficiente sobre el receptor de aldosterona."),
                card("¿Cuál es la fórmula del calcio corregido por albúmina y cuándo es indispensable pedir calcio ionizado?", "Ca corregido = Ca total + 0.8 × (4.0 - albúmina en g/dL); el calcio ionizado directo es el estándar de oro en UCI, acidosis/alcalosis, ERC y mieloma."),
                card("¿Cuál es la primera prueba bioquímica decisiva para clasificar la etiología de cualquier hipercalcemia confirmada?", "PTH intacta (PTHi): elevada o inapropiadamente normal apunta a hiperparatiroidismo primario (o HHF/litio); suprimida (<20 pg/mL) apunta a malignidad (PTHrP/osteólisis/calcitriol) o granulomatosis."),
                card("¿Qué estudio diferencia el hiperparatiroidismo primario quirúrgico de la hipercalcemia hipocalciúrica familiar (HHF) benigna?", "La relación aclaramiento calcio/creatinina en orina de 24 horas: en HHF es <0.01 (hipocalciuria marcada) y NO debe operarse."),
                card("¿Cuáles son los tres pasos escalonados del manejo agudo de la hipercalcemia severa (>=14 mg/dL)?", "1) Hidratación vigorosa con NaCl 0.9 % (200–300 mL/h, sin furosemida rutinaria); 2) Calcitonina puente 4 UI/kg c/12 h (máx 48 h por taquifilaxia); 3) Ácido zoledrónico IV (o denosumab si TFGe <30)."),
                card("¿En qué causas de hipercalcemia PTH-independiente están específicamente indicados los glucocorticoides?", "En hipercalcemia mediada por exceso de calcitriol (1,25-OH-vitamina D): linfomas, sarcoidosis, tuberculosis e intoxicación por vitamina D."),
                card("¿Cuál es la alteración electrocardiográfica característica de la hipercalcemia frente a la hipocalcemia?", "Hipercalcemia: acortamiento del intervalo QT. Hipocalcemia: prolongación del segmento ST y del intervalo QTc (riesgo de torsades de pointes)."),
                card("¿Cómo se trata la hipocalcemia aguda sintomática y cuál es el candado electrolítico obligatorio para que corrija?", "Gluconato de calcio al 10 % 1–2 g (10–20 mL) IV diluidos en 10–20 min con monitoreo ECG (preferido sobre cloruro en vía periférica); candado obligatorio: reponer hipomagnesemia simultáneamente.")
            ],
            "preguntas": [
                preg("Mujer de 38 años consulta por 6 meses de fatiga progresiva, pérdida de 8 kg, mareo al ponerse de pie, avidez por alimentos salados y oscurecimiento de encías y pliegues palmares. Laboratorios: Na 129 mEq/L, K 5.6 mEq/L, glucosa 68 mg/dL. ¿Qué patrón hormonal esperas encontrar a las 8:00 am?",
                     ["Cortisol matutino muy bajo (<3 mcg/dL) con ACTH plasmática marcadamente elevada", "Cortisol matutino muy bajo con ACTH suprimida", "Cortisol matutino elevado con ACTH suprimida", "Aldosterona elevada con renina suprimida"], 0,
                     "El cuadro clásico de enfermedad de Addison (hiperpigmentación, hiponatremia e hiperkalemia) refleja destrucción primaria suprarrenal con cortisol bajo y ACTH muy elevada por pérdida de retroalimentación."),
                preg("Un hombre de 54 años con EPOC en tratamiento crónico con prednisona oral 20 mg/día desde hace 1 año suspende el esteroide por 5 días y llega a urgencias con fiebre, dolor abdominal difuso, TA 74/42 mmHg que no responde a 2 litros de NaCl 0.9 % ni a noradrenalina inicial, Na 128 mEq/L, K 4.0 mEq/L y glucosa 52 mg/dL. ¿Cuál es la conducta inmediata más adecuada?",
                     ["Programar una prueba de estimulación con cosintropina y esperar 60 minutos antes de dar esteroides", "Administrar de inmediato hidrocortisona 100 mg IV en bolo (seguida de 200 mg/24 h), dextrosa IV, continuar NaCl 0.9 % y buscar infección precipitante", "Administrar fludrocortisona 0.2 mg vía oral exclusivamente", "Llevar de inmediato a laparotomía exploradora por dolor abdominal"], 1,
                     "Ante choque refractario con sospecha de crisis suprarrenal jamás se esperan resultados hormonales: la hidrocortisona IV inmediata restaura el tono vascular y salva la vida."),
                preg("Una paciente de 63 años asintomática tiene un hallazgo incidental de calcio sérico total de 11.4 mg/dL con albúmina de 4.0 g/dL, fósforo bajo de 2.2 mg/dL, creatinina normal y PTH intacta de 118 pg/mL (elevada). ¿Cuál es el diagnóstico más probable y qué estudio urinario ayuda a descartar la variante familiar benigna?",
                     ["Mieloma múltiple; solicitar electroforesis de proteínas únicamente", "Hiperparatiroidismo primario; solicitar calcio y creatinina en orina de 24 horas para descartar hipercalcemia hipocalciúrica familiar (aclaramiento Ca/Cr <0.01)", "Intoxicación por vitamina D; iniciar prednisona inmediata", "Carcinoma escamoso productor de PTHrP"], 1,
                     "Calcio elevado con PTH elevada y fósforo bajo sugiere fuertemente hiperparatiroidismo primario; siempre se debe descartar HHF (aclaramiento Ca/Cr <0.01) antes de plantear paratiroidectomía."),
                preg("Ingresa un hombre de 67 años con cáncer pulmonar de células escamosas, somnoliento y deshidratado; calcio total de 14.2 mg/dL, albúmina de 2.5 g/dL, creatinina de 2.4 mg/dL (TFGe 26 mL/min) y PTHi <6 pg/mL. ¿Cuál es su calcio corregido y cuál es la secuencia aguda más segura?",
                     ["Calcio corregido 13.0 mg/dL; iniciar solo furosemida IV 80 mg cada 6 horas", "Calcio corregido 14.2 mg/dL; iniciar ácido zoledrónico 8 mg sin hidratar", "Calcio corregido 15.4 mg/dL; hidratación vigorosa con NaCl 0.9 %, calcitonina puente por 48 h y denosumab (evitando ácido zoledrónico por TFGe <30 mL/min)", "Calcio corregido 15.4 mg/dL; administrar únicamente prednisona 10 mg VO"], 2,
                     "Ca corregido = 14.2 + 0.8 × (4.0 - 2.5) = 15.4 mg/dL. En hipercalcemia maligna severa con ERC avanzada (TFGe <30), tras NaCl 0.9 % y calcitonina puente se prefiere denosumab sobre bisfosfonatos nefrotóxicos."),
                preg("¿Por qué la calcitonina administrada en el tratamiento agudo de la hipercalcemia severa se suspende habitualmente después de 48 horas?",
                     ["Porque provoca hiperkalemia mortal al tercer día", "Porque induce taquifilaxia rápida por regulación a la baja de receptores osteoclásticos, perdiendo eficacia tras 48 horas", "Porque produce necrosis mandibular inmediata", "Porque estimula la secreción de PTH"], 1,
                     "La calcitonina es un excelente puente de inicio rápido (4–6 h), pero desarrolla taquifilaxia alrededor de las 48 horas, momento en que ya comienzan a actuar los bisfosfonatos o el denosumab."),
                preg("Un paciente de 55 años con sarcoidosis pulmonar activa ingresa con calcio corregido de 13.6 mg/dL, PTH intacta suprimida (<10 pg/mL), 25-OH-vitamina D normal y 1,25-dihidroxivitamina D (calcitriol) marcadamente elevada. Además de hidratación con NaCl 0.9 %, ¿qué fármaco ataca directamente el mecanismo fisiopatológico?",
                     ["Glucocorticoides sistémicos (prednisona o hidrocortisona) para inhibir la 1-alfa-hidroxilasa de los granulomas", "Calcio oral con colecalciferol", "Tiazidas diarias", "Paratiroidectomía urgente"], 0,
                     "Los granulomas de sarcoidosis, tuberculosis y linfomas expresan 1-alfa-hidroxilasa independiente de PTH; los glucocorticoides inhiben esta enzima y normalizan el calcitriol y el calcio en pocos días."),
                preg("A las 18 horas de una tiroidectomía total por cáncer papilar, una paciente de 40 años refiere hormigueo perioral, espasmo doloroso de ambas manos al tomar la presión arterial (signo de Trousseau positivo) y QTc de 508 ms con calcio corregido de 7.0 mg/dL. ¿Cuál es el tratamiento IV inicial más seguro por vía periférica?",
                     ["Cloruro de calcio 10 % en bolo directo rápido de 30 segundos por vía periférica", "Carbonato de calcio 500 mg vía oral y repetir calcio mañana", "Gluconato de calcio al 10 % 1–2 g (10–20 mL) diluidos en 50–100 mL IV a pasar en 10–20 minutos con monitoreo ECG continuo", "Furosemida 40 mg IV para reducir edema paratiroideo"], 2,
                     "En hipocalcemia sintomática con QTc prolongado se administra gluconato de calcio al 10 % diluido en 10–20 min con monitoreo cardiaco (el cloruro de calcio es sumamente vesicante en vía periférica)."),
                preg("Un paciente con alcoholismo crónico ingresa con tetania y calcio corregido de 6.8 mg/dL; pese a recibir tres infusiones de gluconato de calcio IV en 24 horas, su calcio persiste en 7.1 mg/dL. ¿Qué electrolito no corregido explica casi con certeza esta refractariedad?",
                     ["Hipercloremia leve", "Hipouricemia", "Hiponatremia leve", "Hipomagnesemia severa (<1.5 mg/dL), que inhibe la secreción y la acción periférica de la PTH"], 3,
                     "La deficiencia de magnesio bloquea la liberación y la respuesta tisular a la PTH; ninguna reposición aislada de calcio normalizará la calcemia hasta corregir el magnesio sérico.")
            ],
            "caso": {
                "titulo": "Guardia crítica: choque refractario por crisis suprarrenal y urgencia del calcio",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 03:30 h llega a urgencias un hombre de 43 años traído por su esposa por 3 días de vómitos, diarrea, dolor abdominal intenso y debilidad extrema; en los últimos 5 meses había bajado 9 kg y notado oscurecimiento de encías, nudillos y cicatrices. Signos vitales: TA 74/42 mmHg (sin respuesta tras 2,000 mL de NaCl 0.9 %), FC 124 lpm, Temp 38.1 °C, somnoliento. Laboratorios rápidos: Na 125 mEq/L, K 6.0 mEq/L, glucosa 52 mg/dL, creatinina 1.9 mg/dL. ¿Cuál es tu diagnóstico y orden inmediata?",
                        "opciones": [
                            {"t": "Sospechar crisis suprarrenal aguda sobre enfermedad de Addison; extraer tubo rápido para cortisol y ACTH sin perder un minuto y administrar DE INMEDIATO hidrocortisona 100 mg IV en bolo (seguida de 200 mg/24 h), dextrosa IV para la hipoglucemia, continuar NaCl 0.9 % y buscar infección precipitante", "ok": True, "ir": "n2", "fb": "Acción salvavidas impecable. Reconociste la tríada clásica de Addison en crisis (hiperpigmentación + hipoNa + hiperK + choque refractario) e iniciaste hidrocortisona IV sin esperar laboratorio."},
                            {"t": "Solicitar prueba de cosintropina 250 mcg y esperar las muestras de 30 y 60 minutos antes de indicar esteroides para no alterar el diagnóstico", "ok": False, "ir": "n1", "fb": "Error mortal en guardia: en un paciente en choque refractario JAMÁS se pospone la hidrocortisona IV por pruebas diagnósticas."},
                            {"t": "Iniciar insulina más dextrosa por la hiperkalemia de 6.0 mEq/L y esperar valoración por Cirugía General por el dolor abdominal", "ok": False, "ir": "n1", "fb": "Peligroso: el dolor abdominal es un 'abdomen agudo médico' por crisis suprarrenal y darle insulina con glucosa de 52 mg/dL sin hidrocortisona agravará la hipoglucemia y el choque."}
                        ]
                    },
                    "n2": {
                        "texto": "Con hidrocortisona IV, volumen y dextrosa la TA se normaliza a 114/70 mmHg en 4 horas y el K baja a 4.6 mEq/L. En la misma guardia te llaman para evaluar a otro paciente en piso: mujer de 64 años con mieloma múltiple que presenta confusión progresiva, poliuria y estreñimiento; su calcio sérico total es de 14.0 mg/dL con albúmina de 2.5 g/dL (Ca corregido = 15.2 mg/dL), TFGe de 24 mL/min y PTH intacta de 7 pg/mL. ¿Qué esquema agudo escalonado indicas?",
                        "opciones": [
                            {"t": "Iniciar hidratación vigorosa monitorizada con NaCl 0.9 % (200–300 mL/h ajustado a diuresis, sin furosemida de rutina), agregar calcitonina 4 UI/kg SC c/12 h como puente rápido por 48 h e indicar denosumab SC como antirresortivo seguro en TFGe <30 mL/min (evitando ácido zoledrónico nefrotóxico)", "ok": True, "ir": "n3", "fb": "Manejo experto de hipercalcemia maligna severa con ERC avanzada: hidratas correctamente sin abusar de furosemida, usas calcitonina puente y proteges el riñón eligiendo denosumab."},
                            {"t": "Administrar furosemida 80 mg IV inmediata sin líquidos y ácido zoledrónico 4 mg IV rápido en 5 minutos", "ok": False, "ir": "n2", "fb": "Doble error nefrotóxico grave: la furosemida sin rehidratación empeora la depleción de volumen y el ácido zoledrónico en infusión rápida con TFGe 24 precipita necrosis tubular aguda."},
                            {"t": "Indicar paratiroidectomía de urgencia porque el calcio supera 15 mg/dL", "ok": False, "ir": "n2", "fb": "Incorrecto: la PTH está suprimida (7 pg/mL), lo que descarta hiperparatiroidismo y confirma hipercalcemia osteolítica maligna por mieloma."}
                        ]
                    },
                    "n3": {
                        "texto": "Cinco días después de recibir denosumab y quimioterapia para su mieloma, la misma paciente (con déficit no corregido de vitamina D) comienza con parestesias periorales intensas, espasmo carpopedal al inflar el manguito de presión (Trousseau positivo) y QTc de 512 ms; el calcio corregido bajó a 6.9 mg/dL y el magnesio sérico es de 1.2 mg/dL. ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {"t": "Administrar 1–2 g de gluconato de calcio al 10 % IV diluidos en 50–100 mL en 10–20 minutos con monitoreo ECG continuo, iniciar infusión de mantenimiento/traslape a calcio + vitamina D y REPONER SIMULTÁNEAMENTE sulfato de magnesio IV para romper la refractariedad hipocalcémica", "ok": True, "ir": "fin", "fb": "Cierre magistral: manejas con seguridad la hipocalcemia sintomática post-denosumab protegiendo el corazón y recuerdas el candado innegociable de corregir la hipomagnesemia."},
                            {"t": "Administrar cloruro de calcio 10 % sin diluir en 30 segundos por vía periférica y no tocar el magnesio", "ok": False, "ir": "n3", "fb": "Peligroso por partida doble: el cloruro de calcio rápido por vía periférica puede causar asistolia y necrosis cutánea, y sin corregir el magnesio la hipocalcemia recurrirá."},
                            {"t": "Indicar solo carbonato de calcio 500 mg vía oral y revisar en 24 horas", "ok": False, "ir": "n3", "fb": "Insuficiente ante tetania franca y QTc de 512 ms con riesgo inminente de laringoespasmo o torsades de pointes."}
                        ]
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Guardia endocrina resuelta con excelencia. Dominaste la crisis suprarrenal aguda sin retrasos, el manejo renal seguro de la hipercalcemia maligna y el rescate combinado de hipocalcemia e hipomagnesemia."
                    }
                }
            },
            "guias": [
                {"nombre": "Endocrine Society — Diagnosis and Treatment of Primary Adrenal Insufficiency: Clinical Practice Guideline", "anio": 2016, "url": "https://academic.oup.com/jcem/article/101/2/364/2810222"},
                {"nombre": "Endocrine Society — Treatment of Hypercalcemia of Malignancy in Adults: Clinical Practice Guideline", "anio": 2023, "url": "https://academic.oup.com/jcem/article/108/3/507/6916871"},
                {"nombre": "Endocrine Society / ESE — Diagnosis and Management of Glucocorticoid-Induced Adrenal Insufficiency", "anio": 2024, "url": "https://academic.oup.com/jcem/article/109/7/1657/7667842"},
                {"nombre": "Fifth International Workshop — Evaluation and Management of Primary Hyperparathyroidism: Summary Statement", "anio": 2022, "url": "https://asbmr.onlinelibrary.wiley.com/doi/10.1002/jbmr.4677"}
            ],
            "estado": "educativo",
            "aprobado": None
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(4, build_lessons(), anio="R1")
