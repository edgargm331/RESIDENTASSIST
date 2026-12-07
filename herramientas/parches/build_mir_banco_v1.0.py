# -*- coding: utf-8 -*-
"""MIR Assist v1.0 — genera el primer banco en borrador (apps/mir/data/*.json).

Preguntas originales «estilo MIR» escritas desde la guía citada (no copiadas del examen real ni de academias).
Cada caso: correcta + 3 distractores con su descarte; `pos` fija la letra correcta (0–3) para repartir A–D.
Uso: python herramientas/parches/build_mir_banco_v1.0.py   (desde la raíz del repo)
"""
import io, json, os

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA = os.path.join(RAIZ, "apps", "mir", "data")
AUTOR = "Dr. Edgar Leonardo Garduño Martínez"


def R(enfoque, pregunta, correcta, distractores, explicacion, pos):
    """distractores: lista de (texto, descarte). pos: índice 0–3 de la correcta."""
    assert len(distractores) == 3 and 0 <= pos <= 3
    ops = [d[0] for d in distractores]
    ops.insert(pos, correcta)
    return {"enfoque": enfoque, "pregunta": pregunta, "opciones": ops, "correcta": pos,
            "explicacion": explicacion, "descarte_distractores": [d[1] for d in distractores]}


def C(area, asignatura, subtema, guia, vineta, reactivos, alto=True, etiquetas=None):
    c = {"area": area, "asignatura": asignatura, "subtema": subtema, "alto_rendimiento": alto, "guia_ref": guia}
    if etiquetas:
        c["etiquetas"] = etiquetas
    c["vineta"] = vineta
    c["reactivos"] = reactivos
    return c


BANCOS = {}

# ============================================================ MEDICINA
BANCOS["med"] = ("Medicina (cardiología, neumología, digestivo, nefrología, endocrino, infecciosas, hematología, neurología, reumatología)", [
    C("med", "cardiologia", "SCACEST: estrategia de reperfusión",
      "ESC 2023 Guidelines for the management of acute coronary syndromes",
      "Varón de 58 años, fumador e hipertenso, que acude a urgencias de un hospital comarcal sin sala de hemodinámica por dolor torácico opresivo de 90 minutos de evolución. El ECG muestra elevación del ST de 3 mm en II, III y aVF. Está hemodinámicamente estable. El traslado al hospital de referencia con angioplastia disponible 24 horas se estima en 45 minutos.",
      [R("siguiente_paso", "¿Cuál es la estrategia de reperfusión más adecuada?",
         "Traslado inmediato para angioplastia primaria",
         [("Fibrinólisis en el hospital comarcal y alta si se resuelve el dolor", "La fibrinólisis solo se prefiere si la angioplastia no puede hacerse en ≤ 120 min desde el diagnóstico; aquí sí es posible."),
          ("Esperar a la troponina para confirmar el infarto antes de decidir", "En el SCACEST el diagnóstico es electrocardiográfico; esperar a la troponina retrasa la reperfusión."),
          ("Ingreso en planta con doble antiagregación y coronariografía programada en 72 horas", "La coronariografía diferida no es reperfusión; el SCACEST de < 12 h requiere reperfusión inmediata.")],
         "En el SCACEST de < 12 h la angioplastia primaria es la estrategia de elección si puede realizarse en ≤ 120 min desde el diagnóstico electrocardiográfico; si no, fibrinólisis en ≤ 10 min y traslado (ESC 2023).", 0),
       R("tratamiento", "Tras la angioplastia con implante de stent farmacoactivo, sin alto riesgo hemorrágico, ¿qué tratamiento antiagregante corresponde por defecto?",
         "AAS más prasugrel o ticagrelor durante 12 meses",
         [("AAS en monoterapia indefinida desde el alta", "Tras un SCA con stent se indica doble antiagregación; la monoterapia desde el alta es insuficiente."),
          ("Clopidogrel más anticoagulante oral durante 1 mes", "La anticoagulación solo se añade si hay otra indicación (p. ej., fibrilación auricular)."),
          ("AAS más clopidogrel durante 1 mes y después suspender ambos", "El AAS se mantiene de por vida y la doble antiagregación estándar dura 12 meses.")],
         "La ESC 2023 recomienda doble antiagregación con AAS y un inhibidor potente del P2Y12 (prasugrel o ticagrelor) durante 12 meses por defecto, salvo alto riesgo hemorrágico; el AAS se mantiene de forma indefinida.", 1)],
      etiquetas=["urgencias"]),
    C("med", "cardiologia", "Fibrilación auricular: anticoagulación",
      "ESC 2024 Guidelines for the management of atrial fibrillation (CHA2DS2-VA)",
      "Varón de 72 años con hipertensión arterial bien controlada que consulta en atención primaria por palpitaciones. El ECG confirma fibrilación auricular. No tiene antecedentes hemorrágicos y su filtrado glomerular estimado es de 68 mL/min/1,73 m². No tiene valvulopatía mitral reumática ni prótesis mecánica.",
      [R("tratamiento", "Respecto a la prevención de ictus, ¿qué es lo más adecuado?",
         "Anticoagular con un anticoagulante oral de acción directa",
         [("Antiagregar con AAS 100 mg al día", "El AAS no previene el ictus de forma eficaz en la FA y no sustituye a la anticoagulación."),
          ("No anticoagular hasta que tenga un segundo factor de riesgo", "Con CHA2DS2-VA ≥ 2 (edad ≥ 65 y HTA = 2) la anticoagulación está indicada."),
          ("Anticoagular con acenocumarol como primera opción", "Los ACOD se prefieren a los antagonistas de la vitamina K salvo prótesis mecánica o estenosis mitral moderada-grave.")],
         "La ESC 2024 usa la escala CHA2DS2-VA (sin el sexo). Edad 65–74 (1) + HTA (1) = 2: se recomienda anticoagulación oral, preferiblemente con ACOD frente a antivitamina K.", 2)]),
    C("med", "neumologia", "EPOC: escalada con eosinófilos",
      "GOLD 2026 Report; GesEPOC 2025",
      "Mujer de 67 años con EPOC (FEV1 posbroncodilatador 45 %) en tratamiento con LAMA más LABA y buena técnica inhalatoria. En el último año ha tenido dos agudizaciones moderadas que precisaron corticoide oral. En la analítica, los eosinófilos en sangre son 350 células/µL.",
      [R("tratamiento", "¿Cuál es el siguiente paso terapéutico más adecuado?",
         "Añadir un corticoide inhalado (triple terapia)",
         [("Retirar el LAMA y dejar LABA más corticoide inhalado", "Se pierde broncodilatación; con agudizaciones a pesar de doble broncodilatación se escala a triple terapia."),
          ("Añadir azitromicina como primera opción", "Con eosinófilos ≥ 300/µL la primera opción es el corticoide inhalado; la azitromicina se reserva para eosinófilos < 100 o si persisten las agudizaciones."),
          ("Pautar corticoide oral de mantenimiento a dosis bajas", "El corticoide sistémico de mantenimiento no está indicado en la EPOC por sus efectos adversos.")],
         "En pacientes con agudizaciones a pesar de LAMA+LABA, GOLD 2026 recomienda escalar a LABA+LAMA+CI si los eosinófilos son ≥ 100/µL (beneficio mayor con ≥ 300/µL); GesEPOC 2025 la indica en el agudizador eosinofílico.", 3)]),
    C("med", "digestivo", "Hemorragia por varices esofágicas",
      "Baveno VII Consensus (2022)",
      "Varón de 61 años con cirrosis enólica conocida que acude a urgencias por hematemesis de sangre roja. PA 95/60 mmHg, FC 112 lpm. Se canalizan dos vías periféricas y se inicia reposición de volumen. La hemoglobina es de 7,4 g/dL.",
      [R("manejo", "Además de la reposición prudente, ¿qué medida debe iniciarse antes de la endoscopia?",
         "Fármaco vasoactivo (somatostatina o terlipresina) y profilaxis antibiótica con ceftriaxona",
         [("Omeprazol IV en bolo y endoscopia en 48 horas", "El IBP no trata la hemorragia varicosa y la endoscopia debe hacerse en las primeras 12 horas."),
          ("Transfundir hasta alcanzar una hemoglobina de 12 g/dL", "La transfusión es restrictiva (umbral 7 g/dL, objetivo 7–8): la sobretransfusión aumenta la presión portal y el resangrado."),
          ("Propranolol IV para reducir la presión portal", "Los betabloqueantes no selectivos se usan en profilaxis, no en la hemorragia aguda con hipotensión.")],
         "Ante sospecha de hemorragia varicosa se inicia un fármaco vasoactivo lo antes posible, profilaxis antibiótica (ceftriaxona 1 g/24 h) y endoscopia con ligadura en ≤ 12 h; la transfusión es restrictiva (Baveno VII).", 0)],
      etiquetas=["urgencias"]),
    C("med", "nefrologia", "Hiperpotasemia grave",
      "UK Kidney Association: Treatment of Acute Hyperkalaemia in Adults (actualización 2026); ERC Guidelines 2025 (circunstancias especiales)",
      "Mujer de 74 años con enfermedad renal crónica estadio 4 en tratamiento con enalapril y espironolactona que acude por debilidad. La analítica muestra K 7,2 mmol/L. En el ECG se observan ondas T picudas y ensanchamiento del QRS.",
      [R("siguiente_paso", "¿Cuál es la primera medida terapéutica?",
         "Gluconato cálcico intravenoso",
         [("Resinas o quelantes de potasio (patirómero, ciclosilicato de sodio y zirconio) por vía oral", "Eliminan potasio en horas; no protegen el miocardio ante cambios en el ECG."),
          ("Furosemida intravenosa", "La eliminación renal es lenta y poco fiable en ERC avanzada; no es la primera medida."),
          ("Bicarbonato sódico como único tratamiento", "El bicarbonato solo tiene papel con acidosis metabólica y no estabiliza la membrana.")],
         "Con cambios electrocardiográficos, lo primero es estabilizar la membrana miocárdica con calcio IV (gluconato cálcico al 10 %, 30 mL en 10 min, o cloruro cálcico al 10 %, 10 mL; repetible según ECG); después, redistribuir (insulina con glucosa, salbutamol) y eliminar potasio.", 1)],
      etiquetas=["urgencias"]),
    C("med", "endocrinologia", "Cetoacidosis diabética con potasio bajo",
      "Consenso ADA/EASD/JBDS/AACE/DTS: Hyperglycemic crises in adults with diabetes (2024)",
      "Mujer de 22 años con diabetes tipo 1 que acude por vómitos y dolor abdominal. Glucemia 480 mg/dL, pH 7,10, bicarbonato 9 mmol/L, cetonemia 5,2 mmol/L y potasio 3,0 mmol/L. Se ha iniciado suero salino fisiológico.",
      [R("manejo", "¿Qué debe hacerse a continuación?",
         "Reponer potasio y no iniciar la insulina hasta que el potasio supere 3,5 mmol/L",
         [("Iniciar insulina IV en perfusión de inmediato", "La insulina introduce potasio en la célula y puede causar hipopotasemia grave y arritmias."),
          ("Administrar bicarbonato para corregir el pH", "El bicarbonato solo se considera con pH < 7,0 y empeora la hipopotasemia."),
          ("Cambiar a suero glucosado al 5 %", "El suero glucosado se añade cuando la glucemia baja a ~250 mg/dL, no al inicio.")],
         "En la CAD, con potasio < 3,5 mmol/L se repone potasio antes de iniciar la insulina (consenso 2024, que subió el umbral de 3,3 a 3,5).", 2)],
      etiquetas=["urgencias"]),
    C("med", "infecciosas", "Meningitis bacteriana en mayores de 50 años",
      "ESCMID Guideline: diagnosis and treatment of acute bacterial meningitis (2016)",
      "Varón de 68 años, diabético, traído a urgencias por fiebre de 39,5 °C, cefalea intensa, rigidez de nuca y somnolencia de 12 horas de evolución. No tiene focalidad neurológica ni papiledema. Se extraen hemocultivos.",
      [R("tratamiento", "¿Cuál es el tratamiento empírico más adecuado?",
         "Dexametasona más cefotaxima o ceftriaxona, vancomicina y ampicilina",
         [("Ceftriaxona en monoterapia", "A los 68 años debe cubrirse Listeria (ampicilina) y neumococo resistente (vancomicina, según resistencias locales)."),
          ("Aciclovir en monoterapia", "Se añade si se sospecha encefalitis herpética, pero no cubre la meningitis bacteriana."),
          ("Esperar al resultado de la punción lumbar para iniciar antibióticos", "El tratamiento no debe retrasarse; si la punción se demora, se inicia antes tras los hemocultivos.")],
         "En adultos > 50 años o inmunodeprimidos se añade ampicilina para cubrir Listeria. La dexametasona se administra antes o con la primera dosis del antibiótico (ESCMID 2016).", 3)],
      etiquetas=["urgencias"]),
    C("med", "hematologia", "Púrpura trombótica trombocitopénica",
      "ISTH Guidelines for the treatment of thrombotic thrombocytopenic purpura (2020) y focused update 2025",
      "Mujer de 34 años con astenia, petequias y confusión fluctuante. Analítica: hemoglobina 8,1 g/dL con esquistocitos en el frotis, plaquetas 18 000/µL, LDH elevada, haptoglobina indetectable y creatinina 1,3 mg/dL. Coagulación normal.",
      [R("tratamiento", "¿Cuál es el tratamiento de elección inmediato?",
         "Recambio plasmático urgente con corticoides",
         [("Transfusión de plaquetas", "En la PTT la transfusión de plaquetas puede empeorar la trombosis; solo con sangrado grave."),
          ("Heparina de bajo peso molecular a dosis plenas", "No es una trombosis por coagulación y la heparina no trata la PTT."),
          ("Esperar al resultado de ADAMTS13 antes de tratar", "Ante sospecha clínica se inicia el recambio plasmático sin esperar el resultado.")],
         "La PTT es una urgencia: se inicia recambio plasmático y corticoides ante la sospecha (anemia hemolítica microangiopática + trombopenia), sin esperar a ADAMTS13; la ISTH 2020 sugiere además caplacizumab en la PTT inmune.", 0)],
      etiquetas=["urgencias"]),
    C("med", "neurologia", "Ictus isquémico: presión arterial y trombólisis",
      "ESO Guidelines on intravenous thrombolysis for acute ischaemic stroke (2021); AHA/ASA 2026",
      "Mujer de 70 años con hemiparesia derecha y afasia de inicio hace 2 horas (NIHSS 12). La TC craneal no muestra hemorragia. Su presión arterial es de 200/110 mmHg y la glucemia, 130 mg/dL.",
      [R("manejo", "Antes de la trombólisis intravenosa, ¿qué debe hacerse con la presión arterial?",
         "Reducirla por debajo de 185/110 mmHg y mantenerla < 180/105 mmHg durante 24 h",
         [("No tratarla: la hipertensión es protectora en el ictus", "Sin trombólisis se toleran cifras altas, pero para trombolizar debe bajar a < 185/110."),
          ("Bajarla a menos de 120/80 mmHg antes de trombolizar", "Un descenso brusco puede reducir la perfusión de la penumbra isquémica."),
          ("Descartar la trombólisis por la cifra tensional", "La HTA controlable no contraindica la trombólisis; se trata y se tromboliza.")],
         "Para la trombólisis se requiere PA < 185/110 mmHg antes del bolo y < 180/105 mmHg en las 24 h siguientes (labetalol, urapidilo o nicardipino IV según disponibilidad).", 1)],
      etiquetas=["urgencias"]),
    C("med", "reumatologia", "Arteritis de células gigantes",
      "2025 EULAR recommendations for the management of polymyalgia rheumatica and primary large vessel vasculitis",
      "Mujer de 76 años con cefalea temporal de 3 semanas, claudicación mandibular y un episodio de visión borrosa transitoria en el ojo derecho hace 24 horas. VSG 92 mm/h y PCR elevada. La arteria temporal está engrosada y dolorosa.",
      [R("siguiente_paso", "¿Cuál es la actitud más adecuada?",
         "Iniciar glucocorticoides a dosis altas de inmediato y solicitar biopsia o ecografía temporal",
         [("Esperar el resultado de la biopsia para iniciar el tratamiento", "La clínica visual obliga a tratar ya; la biopsia sigue siendo útil hasta 1–2 semanas después de iniciar el corticoide."),
          ("Pautar AINE y revisar en 2 semanas", "Los AINE no previenen la ceguera en la arteritis de células gigantes."),
          ("Iniciar metotrexato en monoterapia", "El metotrexato es ahorrador de corticoides, no tratamiento inicial en monoterapia.")],
         "Ante sospecha de ACG se inician glucocorticoides sin demora (con síntomas visuales se considera metilprednisolona IV en pulsos) y se confirma con ecografía o biopsia (EULAR 2025).", 2)],
      etiquetas=["urgencias"]),
    C("med", "endocrinologia", "Enfermedad de Graves",
      "European Thyroid Association Guideline for the management of Graves' hyperthyroidism (2018)",
      "Mujer de 31 años con nerviosismo, pérdida de 5 kg, temblor y palpitaciones. Presenta bocio difuso y exoftalmos leve. TSH < 0,01 mU/L, T4 libre elevada y anticuerpos antirreceptor de TSH positivos. No está embarazada ni desea gestación próxima.",
      [R("tratamiento", "¿Cuál es el tratamiento inicial de elección en Europa?",
         "Tiamazol (metimazol) con betabloqueante para los síntomas",
         [("Yodo radiactivo como primera opción", "En Europa se prefieren los antitiroideos de inicio; el radioyodo puede empeorar la orbitopatía."),
          ("Tiroidectomía total urgente", "La cirugía se reserva para bocio grande, nódulo sospechoso, orbitopatía activa grave o fracaso del tratamiento."),
          ("Propiltiouracilo como fármaco de primera línea", "El propiltiouracilo se reserva para el primer trimestre del embarazo y la tormenta tiroidea por su hepatotoxicidad.")],
         "La ETA 2018 recomienda como primera línea un curso de 12–18 meses de tiamazol; el betabloqueante controla los síntomas adrenérgicos.", 3)]),
    C("med", "cardiologia", "Insuficiencia cardiaca con FEVI reducida",
      "2026 ESC Guidelines for the management of heart failure",
      "Varón de 64 años con insuficiencia cardiaca y FEVI del 30 % en tratamiento con sacubitrilo-valsartán, bisoprolol y eplerenona a dosis optimizadas. Sigue en clase funcional II de la NYHA. FGe 55 mL/min/1,73 m², K 4,6 mmol/L, PA 115/70 mmHg.",
      [R("tratamiento", "¿Qué fármaco debe añadirse para reducir la mortalidad y los ingresos?",
         "Dapagliflozina o empagliflozina",
         [("Digoxina", "La digoxina reduce ingresos en algunos pacientes, pero no la mortalidad, y no es un pilar del tratamiento."),
          ("Diltiazem", "Los antagonistas del calcio no dihidropiridínicos están contraindicados con FEVI reducida."),
          ("Ivabradina como cuarto fármaco obligatorio", "Solo se considera en ritmo sinusal con FC ≥ 70 lpm a pesar del betabloqueante; no es uno de los cuatro pilares.")],
         "Los cuatro fármacos de la terapia médica fundamental en la IC-FEr son IECA/ARA-II o ARNI, betabloqueante, antagonista mineralocorticoide e iSGLT2 (dapagliflozina o empagliflozina), que reducen mortalidad y hospitalizaciones (ESC 2026).", 0)]),
])

# ============================================================ CIRUGÍA
BANCOS["cx"] = ("Cirugía general, traumatología, urología y urgencias quirúrgicas", [
    C("cx", "cirugia_general", "Colecistitis aguda litiásica",
      "Tokyo Guidelines 2018 (TG18)",
      "Mujer de 52 años con dolor en hipocondrio derecho de 30 horas, fiebre de 38,2 °C y signo de Murphy positivo. Leucocitos 14 500/µL, bilirrubina normal. La ecografía muestra colelitiasis, pared vesicular engrosada y líquido perivesicular. No tiene disfunción orgánica y su riesgo quirúrgico es bajo.",
      [R("tratamiento", "¿Cuál es el tratamiento más adecuado?",
         "Colecistectomía laparoscópica precoz durante el mismo ingreso",
         [("Antibiótico y colecistectomía diferida a las 8 semanas como norma", "En el paciente de bajo riesgo la colecistectomía precoz reduce estancia y reingresos."),
          ("Colecistostomía percutánea", "Se reserva para colecistitis grave o pacientes de alto riesgo quirúrgico."),
          ("CPRE urgente", "Sin colangitis ni coledocolitiasis no está indicada.")],
         "En la colecistitis aguda grado I–II con buen estado general, las TG18 recomiendan colecistectomía laparoscópica precoz (idealmente en ≤ 72 h, aceptable hasta 7 días).", 1)]),
    C("cx", "traumatologia", "Fractura de cadera en el anciano",
      "NICE CG124 Hip fracture: management (actualización 2023); Registro Nacional de Fracturas de Cadera (RNFC)",
      "Mujer de 84 años, independiente para las actividades básicas, que tras una caída en casa presenta dolor inguinal derecho y el miembro inferior acortado y en rotación externa. La radiografía muestra una fractura subcapital de cuello femoral desplazada (Garden IV).",
      [R("tratamiento", "¿Cuál es el tratamiento más adecuado?",
         "Artroplastia (hemiartroplastia o prótesis total) en las primeras 48 horas",
         [("Tratamiento conservador con reposo en cama durante 6 semanas", "La inmovilización prolongada aumenta neumonía, úlceras y trombosis; la cirugía precoz reduce la mortalidad."),
          ("Osteosíntesis con tornillos canulados", "En la fractura subcapital desplazada del anciano la osteosíntesis tiene alto riesgo de necrosis avascular y fracaso."),
          ("Diferir la cirugía hasta completar un estudio de osteoporosis", "El estudio de osteoporosis no debe retrasar la cirugía.")],
         "En la fractura intracapsular desplazada del anciano se indica artroplastia, y la cirugía debe hacerse el día del ingreso o el siguiente (≤ 36–48 h).", 2)]),
    C("cx", "urologia", "Cólico renal: tratamiento expulsivo",
      "EAU Guidelines on Urolithiasis (2026)",
      "Varón de 38 años con dolor lumbar izquierdo cólico irradiado a la ingle. Tras analgesia con AINE está asintomático. La TC sin contraste muestra una litiasis de 7 mm en el uréter distal izquierdo, sin hidronefrosis significativa. Afebril, función renal normal.",
      [R("tratamiento", "¿Cuál es la actitud más adecuada?",
         "Tratamiento expulsivo con tamsulosina y analgesia con AINE",
         [("Ureteroscopia urgente", "Sin infección, dolor refractario ni fracaso renal, una litiasis distal de 7 mm tiene buena probabilidad de expulsión con tratamiento médico."),
          ("Nefrostomía percutánea", "Se indica en la obstrucción con infección (pielonefritis obstructiva), no en este caso."),
          ("Litotricia extracorpórea en las primeras 24 horas", "No está indicada en una litiasis distal pequeña con buena evolución.")],
         "En la litiasis ureteral distal de 5–10 mm con buen control del dolor, la EAU 2026 recomienda tratamiento médico expulsivo con alfabloqueante (tamsulosina, uso fuera de ficha técnica); los AINE son la analgesia de primera línea.", 3)]),
    C("cx", "urgencias", "Neumotórax a tensión",
      "ATLS 11.ª ed. (American College of Surgeons, 2025) — POR PRECISAR texto literal del manual",
      "Motorista de 25 años traído tras un accidente de tráfico. Presenta disnea intensa, PA 75/40 mmHg, FC 135 lpm, ingurgitación yugular, desviación traqueal a la izquierda y abolición del murmullo vesicular en el hemitórax derecho. SatO2 84 % con mascarilla reservorio.",
      [R("siguiente_paso", "¿Cuál es la actuación inmediata?",
         "Descompresión con aguja o toracostomía digital en el hemitórax derecho",
         [("Radiografía de tórax urgente para confirmar el diagnóstico", "El neumotórax a tensión es un diagnóstico clínico; esperar la radiografía puede ser mortal."),
          ("Pericardiocentesis", "La desviación traqueal y la abolición del murmullo orientan a neumotórax, no a taponamiento."),
          ("Intubación orotraqueal y ventilación con presión positiva antes de descomprimir", "La presión positiva empeora el neumotórax a tensión si no se descomprime antes.")],
         "Ante shock obstructivo con desviación traqueal y abolición del murmullo se descomprime de inmediato, mediante toracostomía digital o punción con aguja en el 4.º–5.º espacio intercostal justo por delante de la línea axilar media en adultos, y después se coloca tubo de tórax (ATLS 11.ª ed.).", 0)],
      etiquetas=["urgencias"]),
])

# ============================================================ PEDIATRÍA
BANCOS["pedi"] = ("Pediatría", [
    C("pedi", "pediatria", "Bronquiolitis aguda",
      "NICE NG9 Bronchiolitis in children (actualización 2021); Protocolos AEP de Neumología",
      "Lactante de 4 meses, nacido a término, con 2 días de rinorrea y tos y desde hoy dificultad respiratoria. Frecuencia respiratoria 52 rpm, tiraje subcostal leve, crepitantes y sibilancias dispersas. Satura al 95 % en aire ambiente y mantiene buena ingesta. Es diciembre.",
      [R("tratamiento", "¿Cuál es el manejo más adecuado?",
         "Medidas de soporte: lavados nasales, fraccionar tomas y vigilar signos de alarma",
         [("Salbutamol inhalado cada 4 horas", "Los broncodilatadores no mejoran la evolución de la bronquiolitis y no se recomiendan de rutina."),
          ("Corticoide oral durante 3 días", "Los corticoides no son eficaces en la bronquiolitis."),
          ("Amoxicilina oral por los crepitantes", "La bronquiolitis es viral; los crepitantes no indican sobreinfección bacteriana.")],
         "La bronquiolitis es autolimitada y su tratamiento es de soporte; no se recomiendan broncodilatadores, corticoides ni antibióticos. Se deriva al hospital con SatO2 persistente < 92 % y se ingresa con SatO2 < 90 % a partir de las 6 semanas (< 92 % en menores de 6 semanas o con comorbilidad), apneas, ingesta < 50–75 % o dificultad respiratoria grave (NICE NG9, 2021).", 1)]),
    C("pedi", "pediatria", "Enfermedad de Kawasaki",
      "AHA Scientific Statement: Update on diagnosis and management of Kawasaki disease (2024); Consenso nacional SECPCC sobre enfermedad de Kawasaki (2018)",
      "Niño de 3 años con fiebre de 6 días, conjuntivitis bilateral no exudativa, labios fisurados, lengua aframbuesada, exantema polimorfo y adenopatía cervical de 2 cm. Tiene edema indurado de manos. PCR 120 mg/L, plaquetas normales.",
      [R("tratamiento", "¿Cuál es el tratamiento de elección?",
         "Inmunoglobulina intravenosa 2 g/kg en dosis única junto con AAS",
         [("Amoxicilina-clavulánico y reevaluar en 48 horas", "No es una infección bacteriana; retrasar el tratamiento aumenta el riesgo de aneurismas coronarios."),
          ("Esperar al ecocardiograma para decidir el tratamiento", "El tratamiento no debe retrasarse por el ecocardiograma; idealmente antes del día 10 de fiebre."),
          ("Corticoide oral en monoterapia", "Los corticoides se reservan como adyuvantes en pacientes de alto riesgo o resistentes a la IGIV.")],
         "Con Kawasaki completo se administra IGIV 2 g/kg en dosis única (en 8–12 h) más AAS a dosis moderadas (30–50 mg/kg/día) en la fase aguda, pasando después a dosis bajas (3–5 mg/kg/día) (AHA 2024; tope en adultos POR PRECISAR). Debe darse en los primeros 10 días de fiebre.", 2)]),
    C("pedi", "pediatria", "Deshidratación por gastroenteritis",
      "ESPGHAN/ESPID Guidelines for acute gastroenteritis in children in Europe (2014)",
      "Niña de 18 meses con 2 días de diarrea acuosa y vómitos ocasionales. Pérdida estimada de peso del 5 %. Mucosas algo secas, llanto con lágrimas, relleno capilar < 2 segundos y alerta. Tolera pequeñas cantidades de líquido.",
      [R("tratamiento", "¿Cuál es el tratamiento de elección?",
         "Rehidratación oral con solución de osmolaridad reducida",
         [("Rehidratación intravenosa con suero salino", "La vía IV se reserva para deshidratación grave, shock o fracaso de la vía oral."),
          ("Loperamida", "Los antidiarreicos tipo loperamida no se recomiendan en niños pequeños."),
          ("Dieta absoluta durante 24 horas", "La alimentación debe reiniciarse precozmente tras la rehidratación (4–6 h).")],
         "En la deshidratación leve-moderada la rehidratación oral con SRO de osmolaridad reducida es el tratamiento de elección; si vomita, en tomas pequeñas y frecuentes o por sonda nasogástrica (ESPGHAN 2014).", 3)]),
    C("pedi", "pediatria", "Crisis febril simple",
      "AAP Clinical Practice Guideline: Febrile seizures (2011); Protocolos AEP de Neurología",
      "Niño de 20 meses, sano, que en el contexto de fiebre de 39 °C por una infección respiratoria presenta una crisis tónico-clónica generalizada de 2 minutos con recuperación completa en 20 minutos. La exploración neurológica posterior es normal y no tiene signos meníngeos. Está correctamente vacunado.",
      [R("manejo", "¿Qué es lo más adecuado?",
         "Tranquilizar a la familia, tratar la fiebre y explicar qué hacer si se repite",
         [("Realizar EEG y TC craneal", "En la crisis febril simple no están indicados el EEG ni la neuroimagen."),
          ("Iniciar ácido valproico como profilaxis", "La profilaxis antiepiléptica no está indicada: sus riesgos superan el beneficio."),
          ("Punción lumbar obligatoria", "Solo se considera con signos meníngeos, mal estado, vacunación incompleta frente a Hib o neumococo en menores de 12 meses o tratamiento antibiótico previo.")],
         "La crisis febril simple (generalizada, < 15 min, no recurre en 24 h, 6–60 meses) tiene buen pronóstico y no requiere estudios ni tratamiento antiepiléptico. Los antitérmicos no previenen las recurrencias.", 0)]),
])

# ============================================================ GINECOLOGÍA Y OBSTETRICIA
BANCOS["gyo"] = ("Ginecología y Obstetricia", [
    C("gyo", "obstetricia", "Preeclampsia con criterios de gravedad",
      "SEGO Guía de Asistencia Práctica: Trastornos hipertensivos en la gestación (Prog Obstet Ginecol 2020;63:244-272)",
      "Gestante de 34 semanas, primigesta, con PA 168/112 mmHg mantenida, cefalea intensa y fotopsias. Proteinuria positiva, plaquetas 110 000/µL y transaminasas normales. El registro cardiotocográfico es normal.",
      [R("tratamiento", "Además del antihipertensivo, ¿qué fármaco debe administrarse para prevenir la eclampsia?",
         "Sulfato de magnesio intravenoso",
         [("Diazepam intravenoso", "El sulfato de magnesio es superior a las benzodiacepinas en la prevención y el tratamiento de la eclampsia."),
          ("Fenitoína oral", "La fenitoína es menos eficaz que el magnesio en la preeclampsia."),
          ("Ácido acetilsalicílico 150 mg", "El AAS previene la preeclampsia si se inicia antes de la semana 16 en gestantes de riesgo; no trata la preeclampsia establecida.")],
         "En la preeclampsia con criterios de gravedad se administra sulfato de magnesio (dosis de carga y mantenimiento, vigilando reflejos, diuresis y frecuencia respiratoria; antídoto: gluconato cálcico), se controla la PA y se planifica la finalización de la gestación.", 1)],
      etiquetas=["urgencias"]),
    C("gyo", "ginecologia", "Embarazo ectópico: tratamiento médico",
      "Protocolo SEGO: Embarazo ectópico (Prog Obstet Ginecol 2007); NICE NG126 Ectopic pregnancy and miscarriage (2019, actualizada 2023) — POR PRECISAR si existe una GAP SEGO posterior",
      "Mujer de 29 años con amenorrea de 6 semanas y leve dolor en fosa ilíaca derecha. Hemodinámicamente estable. La ecografía transvaginal muestra útero vacío y una masa anexial derecha de 2 cm sin latido cardiaco y sin líquido libre. β-hCG 1800 UI/L. Función hepática y renal normales. Desea gestaciones futuras y puede acudir a controles.",
      [R("tratamiento", "¿Cuál es el tratamiento más adecuado?",
         "Metotrexato intramuscular con control seriado de β-hCG",
         [("Salpingectomía laparoscópica urgente", "La cirugía se indica con inestabilidad, rotura, latido embrionario o contraindicación al metotrexato."),
          ("Legrado uterino", "El legrado no trata un embarazo ectópico tubárico."),
          ("Alta sin seguimiento", "Toda gestación ectópica requiere tratamiento o seguimiento estrecho de la β-hCG.")],
         "El metotrexato es adecuado en la paciente estable, sin rotura, sin latido, con masa < 3,5–4 cm y β-hCG baja (< 5000 UI/L), que puede cumplir el seguimiento de la β-hCG.", 2)]),
    C("gyo", "obstetricia", "Hemorragia posparto por atonía",
      "OMS/FIGO/ICM: Consolidated guidelines for the prevention, diagnosis and treatment of postpartum haemorrhage (2025); Guía multidisciplinar para el manejo de la hemorragia posparto (SEDAR/SEGO/SETH/SERVEI, 2025)",
      "Puérpera de 31 años, segundo parto vaginal, que a los 20 minutos del alumbramiento presenta sangrado vaginal abundante (estimado en 900 mL). El útero está blando y por encima del ombligo. La placenta salió completa. PA 100/60 mmHg, FC 110 lpm.",
      [R("manejo", "¿Cuál es la primera actuación?",
         "Masaje uterino y oxitocina intravenosa, junto con ácido tranexámico",
         [("Histerectomía urgente", "Es el último escalón, tras fracasar fármacos y medidas conservadoras."),
          ("Revisión del canal del parto como única medida", "La causa más probable es la atonía (útero blando); hay que tratarla de inmediato."),
          ("Taponamiento uterino con balón como primera medida", "El balón es el segundo escalón cuando fracasan el masaje y los uterotónicos.")],
         "La atonía uterina es la causa más frecuente de hemorragia posparto: masaje uterino bimanual, uterotónicos (oxitocina en primer lugar) y ácido tranexámico 1 g IV en 10 min en las primeras 3 horas (repetible si persiste a los 30 min); después, escalada a balón y cirugía.", 3)],
      etiquetas=["urgencias"]),
    C("gyo", "obstetricia", "Cribado de diabetes gestacional",
      "SEGO/GEDE: Diabetes mellitus y embarazo. Guía de práctica clínica actualizada 2021 (Prog Obstet Ginecol 2022;65:35-41)",
      "Gestante de 26 semanas, sin factores de riesgo, a la que se realiza el test de O'Sullivan (sobrecarga con 50 g de glucosa) en el cribado universal. La glucemia a la hora es de 155 mg/dL.",
      [R("prueba", "¿Cuál es el siguiente paso?",
         "Realizar una sobrecarga oral con 100 g de glucosa (curva de 3 horas)",
         [("Diagnosticar diabetes gestacional e iniciar insulina", "El O'Sullivan es una prueba de cribado; el diagnóstico requiere la sobrecarga de 100 g."),
          ("Repetir el O'Sullivan en la semana 32", "Un cribado positivo obliga a la prueba diagnóstica, no a repetir el cribado."),
          ("Solicitar HbA1c para confirmar", "La HbA1c no se usa para diagnosticar la diabetes gestacional.")],
         "En España se usa la estrategia en dos pasos: O'Sullivan (positivo ≥ 140 mg/dL) y, si es positivo, sobrecarga oral de 100 g; dos o más valores alterados confirman la diabetes gestacional (GEDE).", 0)]),
])

# ============================================================ PSIQUIATRÍA
BANCOS["psiq"] = ("Psiquiatría", [
    C("psiq", "psiquiatria", "Síndrome neuroléptico maligno",
      "Ficha técnica de haloperidol (AEMPS/CIMA); NICE CKS: neuroleptic malignant syndrome — POR PRECISAR guía de referencia española",
      "Varón de 35 años con esquizofrenia al que se aumentó la dosis de haloperidol hace 4 días. Presenta fiebre de 40 °C, rigidez muscular generalizada «en tubo de plomo», sudoración, PA lábil y disminución del nivel de conciencia. CK 9500 U/L.",
      [R("diagnostico", "¿Cuál es el diagnóstico más probable?",
         "Síndrome neuroléptico maligno",
         [("Síndrome serotoninérgico", "Cursa con clonus, hiperreflexia y midriasis, se instaura en horas y se asocia a serotoninérgicos, no a haloperidol."),
          ("Hipertermia maligna", "Aparece en anestesia con halogenados o succinilcolina, no con antipsicóticos."),
          ("Catatonía sin causa farmacológica", "La fiebre, la disautonomía y la CK muy elevada tras aumentar el antipsicótico orientan a síndrome neuroléptico maligno.")],
         "El síndrome neuroléptico maligno (fiebre, rigidez, alteración de conciencia, disautonomía y CK elevada) se trata suspendiendo el antipsicótico, con soporte y, en casos graves, dantroleno o bromocriptina.", 1)],
      etiquetas=["urgencias"]),
    C("psiq", "psiquiatria", "Intoxicación por litio por interacción",
      "Ficha técnica de carbonato de litio (Plenur®, AEMPS/CIMA)",
      "Mujer de 48 años con trastorno bipolar estable con litio desde hace años (litemia previa 0,7 mmol/L). Hace 2 semanas su médico inició un fármaco para la hipertensión. Acude con temblor grosero, diarrea, ataxia y confusión. Litemia 2,1 mmol/L.",
      [R("mecanismo", "¿Cuál de los siguientes fármacos es el responsable más probable?",
         "Hidroclorotiazida",
         [("Amlodipino", "Los antagonistas del calcio dihidropiridínicos no elevan de forma relevante la litemia."),
          ("Doxazosina", "Los alfabloqueantes no reducen la eliminación renal del litio."),
          ("Bisoprolol", "Los betabloqueantes no modifican la eliminación renal del litio; el propranolol incluso se usa para el temblor por litio.")],
         "Las tiazidas reducen la eliminación renal del litio y pueden causar intoxicación; también lo hacen los IECA, los ARA-II y los AINE. Hay que vigilar la litemia al iniciarlos.", 2)]),
])

# ============================================================ PREVENTIVA, BIOESTADÍSTICA Y GESTIÓN
BANCOS["prev"] = ("Preventiva, bioestadística, ética y legislación", [
    C("prev", "bioestadistica", "Valor predictivo positivo",
      "Principios de epidemiología clínica (definiciones estándar de validez de pruebas diagnósticas)",
      "Se estudia una prueba de cribado en una población de 1000 personas, de las que 100 tienen la enfermedad. La prueba es positiva en 90 de los 100 enfermos y negativa en 810 de los 900 sanos.",
      [R("bioestadistica", "¿Cuál es el valor predictivo positivo de la prueba en esta población?",
         "50 %",
         [("90 %", "El 90 % es la sensibilidad (90/100) y también la especificidad (810/900), no el VPP."),
          ("10 %", "El 10 % es la prevalencia (100/1000)."),
          ("99 %", "El 99 % se aproxima al valor predictivo negativo (810/820), no al positivo.")],
         "VPP = verdaderos positivos / todos los positivos = 90 / (90 + 90) = 50 %. Con una prevalencia baja, incluso una prueba con sensibilidad y especificidad altas tiene un VPP modesto.", 3)],
      etiquetas=["bioestadistica"]),
    C("prev", "bioestadistica", "Número necesario a tratar",
      "Principios de epidemiología clínica (medidas de efecto en ensayos clínicos)",
      "En un ensayo clínico aleatorizado, la incidencia de ictus a 5 años fue del 10 % en el grupo placebo y del 6 % en el grupo que recibió el fármaco.",
      [R("bioestadistica", "¿Cuántos pacientes hay que tratar durante 5 años para evitar un ictus?",
         "25",
         [("4", "4 es la reducción absoluta del riesgo expresada en puntos porcentuales, no el NNT."),
          ("40", "40 % es la reducción relativa del riesgo (4/10), no el NNT."),
          ("17", "Resulta de dividir 1 entre 0,06, el riesgo del grupo tratado, que no es la medida correcta.")],
         "Reducción absoluta del riesgo = 10 % − 6 % = 4 % (0,04). NNT = 1 / RAR = 1 / 0,04 = 25 pacientes durante 5 años.", 0)],
      etiquetas=["bioestadistica"]),
    C("prev", "preventiva", "Cribado de cáncer colorrectal en España",
      "Cartera común de servicios del SNS: cribado poblacional de cáncer colorrectal (RD 1030/2006, actualizado por la Orden SND/356/2026, de 13 de abril) — POR PRECISAR n.º BOE-A",
      "Varón de 56 años, sin antecedentes personales ni familiares de cáncer colorrectal ni de enfermedad inflamatoria intestinal, que consulta en atención primaria porque quiere saber qué prueba de cribado le corresponde.",
      [R("prevencion", "Según el programa poblacional del Sistema Nacional de Salud, ¿qué cribado le corresponde?",
         "Sangre oculta en heces inmunológica cada 2 años (programa poblacional de 50 a 74 años)",
         [("Colonoscopia anual desde los 45 años", "La colonoscopia es la prueba de confirmación tras un test positivo o se usa en grupos de riesgo, no en el cribado poblacional anual."),
          ("Antígeno carcinoembrionario anual", "El CEA no es una prueba de cribado; se usa en el seguimiento del cáncer ya tratado."),
          ("No le corresponde cribado hasta los 60 años", "El programa poblacional comienza a los 50 años.")],
         "El programa poblacional del SNS se dirige a personas de 50 a 74 años con sangre oculta en heces cada 2 años; si es positiva, colonoscopia. La Orden SND/356/2026 amplió el límite superior de 69 a 74 años con implantación progresiva en las comunidades autónomas.", 1)],
      etiquetas=["prevencion"]),
    C("prev", "etica_legislacion", "Consentimiento informado del menor maduro",
      "Ley 41/2002, básica reguladora de la autonomía del paciente, art. 9.4 (modificado por la Ley 26/2015 y la LO 1/2023)",
      "Adolescente de 16 años, capaz intelectual y emocionalmente de comprender el alcance de la intervención, que acude con sus padres a consulta para una intervención programada de una hernia inguinal. No hay situación de grave riesgo para su vida o su salud.",
      [R("etica_legal", "¿Quién debe otorgar el consentimiento informado?",
         "El propio paciente",
         [("Sus padres o representantes legales, obligatoriamente", "A partir de los 16 años no cabe el consentimiento por representación, salvo grave riesgo o incapacidad."),
          ("El juez de guardia", "La autorización judicial solo interviene en conflictos o situaciones excepcionales."),
          ("El comité de ética asistencial", "El comité asesora, pero no otorga el consentimiento.")],
         "La Ley 41/2002 establece que el mayor de 16 años o el menor emancipado consiente por sí mismo. En actuaciones de grave riesgo para su vida o su salud, según el criterio del facultativo, consiente el representante tras oír su opinión.", 2)],
      etiquetas=["legislacion"]),
])

# ============================================================ PERLAS
MAZOS = [
    {"id": "guias_es", "nombre": "Guías españolas y europeas", "descripcion": "Objetivos y umbrales de guías de sociedades españolas, europeas e internacionales que el MIR pregunta."},
    {"id": "farmacos_cima", "nombre": "Fármacos (ficha técnica)", "descripcion": "Contraindicaciones, antídotos y efectos adversos según la ficha técnica de la AEMPS (CIMA)."},
    {"id": "vacunas_cisns", "nombre": "Vacunas (calendario CISNS)", "descripcion": "Calendario común de vacunación a lo largo de toda la vida. Verificar contra el calendario vigente del año."},
    {"id": "bioestadistica", "nombre": "Bioestadística y epidemiología", "descripcion": "Fórmulas y conceptos que se repiten cada convocatoria."},
    {"id": "legislacion", "nombre": "Ética y legislación", "descripcion": "Ley 41/2002, Ley General de Sanidad y otras normas que el MIR pregunta."},
    {"id": "asociaciones", "nombre": "Asociaciones clásicas", "descripcion": "Tríadas, signos y combinaciones clínicas que apuntan a un diagnóstico."},
]
PERLAS = [
    ("guias_es", "Objetivo de colesterol LDL en pacientes de muy alto riesgo cardiovascular", "< 55 mg/dL (1,4 mmol/L) y reducción ≥ 50 % respecto al basal.", "ESC/EAS 2019 Guidelines for the management of dyslipidaemias (actualización focalizada 2025)"),
    ("guias_es", "Objetivo de presión arterial sistólica en tratamiento si se tolera", "120–129 mmHg (en la mayoría de los adultos).", "ESC 2024 Guidelines for the management of elevated blood pressure and hypertension"),
    ("guias_es", "Umbral de transfusión en la hemorragia digestiva alta no varicosa sin cardiopatía", "Hb < 7 g/dL, con objetivo de 7–9 g/dL (con cardiopatía: umbral ≤ 8 y objetivo ≥ 10).", "ESGE: hemorragia por úlcera péptica (2026; actualiza NVUGIH 2021) — POR PRECISAR referencia primaria"),
    ("guias_es", "Primera línea farmacológica en la diabetes tipo 2 con enfermedad cardiovascular establecida", "iSGLT2 o arGLP-1 con beneficio cardiovascular demostrado, independientemente de la HbA1c (junto con metformina si no hay contraindicación).", "ESC 2023 Guidelines for the management of cardiovascular disease in patients with diabetes"),
    ("farmacos_cima", "Metformina: ¿a partir de qué filtrado glomerular está contraindicada?", "FG < 30 mL/min/1,73 m²; entre 30 y 44 se reduce la dosis (máximo 1000 mg/día).", "Ficha técnica de metformina (AEMPS/CIMA)"),
    ("farmacos_cima", "Antídoto específico del dabigatrán", "Idarucizumab (fragmento de anticuerpo monoclonal).", "Ficha técnica de Praxbind® (idarucizumab, AEMPS/CIMA)"),
    ("farmacos_cima", "Efecto adverso grave del metamizol sobre el que alertó la AEMPS", "Agranulocitosis (no dependiente de la dosis, en cualquier momento del tratamiento): ante fiebre, escalofríos, odinofagia o úlceras en mucosas, suspender de inmediato y pedir hemograma.", "AEMPS: notas MUH(FV) 15/2018 y 04/2024 sobre metamizol y agranulocitosis"),
    ("farmacos_cima", "Amiodarona: controles analíticos periódicos por sus efectos adversos", "Función tiroidea (hipo e hipertiroidismo) y hepática; vigilar además toxicidad pulmonar y ocular.", "Ficha técnica de amiodarona (AEMPS/CIMA)"),
    ("vacunas_cisns", "Edades de la triple vírica en el calendario común", "12 meses y 3–4 años (algunas comunidades adelantan la 2.ª dosis a los 2 años en 2026).", "Calendario común de vacunación e inmunización a lo largo de toda la vida, CISNS (calendario 2026)"),
    ("vacunas_cisns", "Vacuna dTpa en el embarazo: ¿cuándo?", "En cada embarazo, a partir de la semana 27 (preferiblemente en la 27–28).", "Calendario común de vacunación e inmunización a lo largo de toda la vida, CISNS (calendario 2026)"),
    ("vacunas_cisns", "Gripe en la embarazada: ¿en qué trimestre se vacuna?", "En cualquier trimestre durante la temporada de gripe.", "Recomendaciones de vacunación frente a gripe, Ministerio de Sanidad — POR PRECISAR temporada 2026–2027"),
    ("vacunas_cisns", "Prevención del VRS en lactantes en España desde la temporada 2023–2024", "Nirsevimab a los lactantes menores de 6 meses al inicio de la temporada y a los nacidos durante ella (preferentemente en las primeras 24–48 h de vida), y a grupos de riesgo hasta los 24 meses.", "Calendario común de vacunación e inmunización a lo largo de toda la vida, CISNS (calendario 2026)"),
    ("bioestadistica", "¿De qué depende el valor predictivo positivo además de la sensibilidad y la especificidad?", "De la prevalencia: a mayor prevalencia, mayor VPP.", "Principios de epidemiología clínica"),
    ("bioestadistica", "Fórmula del número necesario a tratar", "NNT = 1 / reducción absoluta del riesgo.", "Principios de epidemiología clínica"),
    ("bioestadistica", "¿Qué es el error tipo I (alfa)?", "Rechazar la hipótesis nula cuando es cierta (falso positivo del estudio).", "Principios de bioestadística"),
    ("bioestadistica", "Medida de asociación típica de un estudio de casos y controles", "Odds ratio (en cohortes, riesgo relativo).", "Principios de epidemiología clínica"),
    ("legislacion", "Ley 41/2002: ¿cuándo debe ser escrito el consentimiento informado?", "En intervención quirúrgica, procedimientos diagnósticos y terapéuticos invasores y procedimientos con riesgos notorios; por regla general es verbal.", "Ley 41/2002, art. 8.2"),
    ("legislacion", "Tiempo mínimo de conservación de la documentación clínica", "Al menos 5 años desde la fecha del alta de cada proceso asistencial.", "Ley 41/2002, art. 17.1"),
    ("legislacion", "Edad a partir de la cual el paciente consiente por sí mismo (mayoría de edad sanitaria)", "16 años, salvo grave riesgo (consiente el representante tras oírle), ensayos clínicos y reproducción asistida (18 años); desde la LO 1/2023, las de 16–17 años consienten por sí mismas la IVE.", "Ley 41/2002, art. 9 (modificado por la Ley 26/2015)"),
    ("legislacion", "Eutanasia en España: ¿cuántas solicitudes escritas y con qué separación?", "Dos solicitudes por escrito (o por otro medio que deje constancia), separadas al menos 15 días naturales.", "Ley Orgánica 3/2021, de regulación de la eutanasia, art. 5"),
    ("asociaciones", "Fiebre, ictericia y dolor en hipocondrio derecho", "Tríada de Charcot: colangitis aguda (con hipotensión y confusión, péntada de Reynolds).", "Tokyo Guidelines 2018 (TG18)"),
    ("asociaciones", "Hipotensión, ingurgitación yugular y tonos cardiacos apagados", "Tríada de Beck: taponamiento cardiaco.", "2025 ESC Guidelines for the management of myocarditis and pericarditis"),
    ("asociaciones", "Síntomas de hipoglucemia, glucemia baja documentada y alivio al administrar glucosa", "Tríada de Whipple (orienta a insulinoma si hay hiperinsulinismo endógeno).", "Endocrine Society Clinical Practice Guideline: hypoglycemic disorders (2009)"),
    ("asociaciones", "Ictericia indolora con vesícula palpable no dolorosa", "Signo de Courvoisier-Terrier: obstrucción maligna distal (cabeza de páncreas o periampular).", "Semiología clínica clásica"),
]


def main():
    os.makedirs(DATA, exist_ok=True)
    indice = {"schema_version": "1.0", "app": "mir", "bancos": []}
    for mod, (titulo, casos) in BANCOS.items():
        for i, c in enumerate(casos, 1):
            cid = "mir_%s_c%03d" % (mod, i)
            c2 = {"id": cid}
            c2.update(c)
            for n, r in enumerate(c2["reactivos"], 1):
                r2 = {"id": "%s_r%d" % (cid, n)}
                r2.update(r)
                c2["reactivos"][n - 1] = r2
            casos[i - 1] = c2
        banco = {"schema_version": "1.0", "modulo": mod, "titulo": "MIR · " + titulo, "autor_responsable": AUTOR,
                 "estado": "borrador", "aprobado": None, "casos": casos}
        with io.open(os.path.join(DATA, mod + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(banco, f, ensure_ascii=False, indent=1)
            f.write("\n")
        indice["bancos"].append({"archivo": mod + ".json", "modulo": mod, "tipo": "casos"})
    cont = {}
    perlas = []
    for mz, fr, rv, ref in PERLAS:
        cont[mz] = cont.get(mz, 0) + 1
        perlas.append({"id": "mir_p_%s_%03d" % (mz, cont[mz]), "mazo": mz, "f": fr, "r": rv, "ref": ref})
    pj = {"schema_version": "1.0", "modulo": "srs", "titulo": "Perlas MIR (guías españolas y europeas)", "autor_responsable": AUTOR,
          "estado": "borrador", "aprobado": None, "mazos": MAZOS, "perlas": perlas}
    with io.open(os.path.join(DATA, "perlas-es.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(pj, f, ensure_ascii=False, indent=1)
        f.write("\n")
    indice["bancos"].append({"archivo": "perlas-es.json", "modulo": "srs", "tipo": "perlas"})
    with io.open(os.path.join(DATA, "manifest-index.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(indice, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("OK · banco MIR v1.0 escrito en apps/mir/data/")


if __name__ == "__main__":
    main()
