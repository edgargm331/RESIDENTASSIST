"""Generador de Medicina Interna R1 Bloque 3: Neumología y Patología Respiratoria (Nivel R1).
Produce apps/study/galeria/mi-r1-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r1-b3-svg-neumonia",
        "Neumonía adquirida en la comunidad (NAC) y nosocomial (NIH/NAVM)",
        "Estratificación CURB-65 / PSI / ATS-IDSA · Empírico dirigido · Estabilidad a 5 días",
        [
            ("1. Gravedad NAC", "CURB-65 (0–1 ambulatorio · 2 piso · >=3 UCI) y criterios ATS/IDSA: 1 mayor o >=3 menores", "Mayor: choque séptico con vasopresores o VMI. Menores: FR>=30, PaFi<=250, multilobar, confusión, BUN>=20, leuco<4k, plaq<100k, T<36."),
            ("2. Empírico NAC", "Ambulatorio sano: amoxicilina o doxiciclina · Piso: ceftriaxona + azitromicina (o FQ resp.)", "UCI: betalactámico + macrólido/FQ (NUNCA quinolona sola). Añadir vancomicina/linezolid o antipseudomónico solo con riesgo validado."),
            ("3. NIH / NAVM", "Inicio >=48 h tras ingreso (NIH) o intubación (NAVM): cubrir Pseudomonas y SARM según riesgo", "Factores clave: ATB IV en últimos 90 días, aislamiento previo, choque séptico o prevalencia local SARM >20 %. Desescalar a 48–72 h."),
            ("4. Duración / Falla", "NAC: mínimo 5 días si afebril y estable 48–72 h · NIH/NAVM: 7 días en mayoría de casos", "Sin mejoría a 48–72 h: descartar empiema, absceso, patógeno resistente (TB/hongos) o imitadores (TEP, EAP, neoplasia)."),
        ],
        nota="La primera dosis de antibiótico en NAC grave o sepsis debe administrarse de inmediato sin retrasar por estudios no indispensables.",
    )
    write_clinical_svg(
        "mi-r1-b3-svg-asma-epoc",
        "Asma (GINA) y EPOC (GOLD ABE): espirometría, sostén y exacerbaciones",
        "VEF1/CVF <0.70 · GINA Track 1 (CI-formoterol) · GOLD ABE + eosinófilos · Rescate agudo",
        [
            ("1. Espirometría", "Patrón obstructivo: VEF1/CVF <0.70 (persistente pos-BD confirma EPOC; variable en asma)", "Respuesta positiva a broncodilatador: aumento de VEF1 o CVF >=12 % y >=200 mL (400 mcg de salbutamol)."),
            ("2. Asma GINA", "NUNCA SABA en monoterapia · Track 1 preferido: CI-formoterol (terapia MART) en pasos 1–5", "Evaluar control (4 sem), técnica inhalatoria y adherencia antes de escalar; en paso 5 evaluar LAMA y biológicos T2."),
            ("3. EPOC GOLD ABE", "A: BD solo · B (mMRC>=2 o CAT>=10): LABA+LAMA · E (>=2 mod o >=1 hosp): LABA+LAMA", "Añadir corticoesteroide inhalado (triple LABA+LAMA+CI) si eosinófilos >=300 cél/µL (o >=100 con exacerbaciones persistentes)."),
            ("4. Exacerbación", "SABA + SAMA + prednisona 40 mg VO × 5 d (EPOC) · MgSO4 2 g IV en asma grave refractaria", "Meta SpO2 88–92 % en EPOC (93–95 % asma); ATB en EPOC según Anthonisen; BiPAP temprano si pH <=7.35 con hipercapnia."),
        ],
        nota="En EPOC las intervenciones con mayor impacto en mortalidad son cesación tabáquica, oxígeno crónico (>=15 h/d si PaO2 <=55) y VMNI en acidosis.",
    )
    write_clinical_svg(
        "mi-r1-b3-svg-pleural",
        "Abordaje sistemático del derrame pleural y toracocentesis segura",
        "Criterios de Light · Gradiente albúmina · Paraneumónico/Empiema · ADA TB · Técnica US",
        [
            ("1. Light y Falsos", "Exudado si >=1: Prot pl/s >0.5 · DHL pl/s >0.6 · DHL pleural >2/3 del LSN sérico", "Si el paciente usa diuréticos (IC/cirrosis) y Light da exudado: gradiente albúmina suero-pleura >1.2 g/dL reclasifica como trasudado."),
            ("2. Paraneumónico", "Simple: pH >=7.20, glu >=60, cultivo neg (ATB) · Complicado: pH <7.20, glu <60, septos", "Empiema (pus franca) o complicado: drenaje con sonda endopleural (10–14 Fr guiado por US) + ATB antianaerobio; tPA+DNasa si loculado."),
            ("3. TB / Maligno", "TB pleural: exudado linfocítico con ADA >40 U/L y mesoteliales <5 % (biopsia >85 % rend.)", "Maligno: citología positiva ~60–75 %; manejo paliativo con catéter tunelizado o pleurodesis. Quilotórax: triglicéridos >110 mg/dL."),
            ("4. Toracocentesis", "Guía ecográfica SIEMPRE · Punción sobre borde SUPERIOR de la costilla INFERIOR", "Evacuar <=1.5 L en una sesión (detener si tos intensa u opresión torácica) para prevenir edema pulmonar por reexpansión."),
        ],
        nota="El pH pleural debe tomarse en jeringa heparinizada en anaerobiosis y procesarse en gasómetro (evitar contaminación con lidocaína).",
    )
    write_clinical_svg(
        "mi-r1-b3-svg-insuf-resp",
        "Insuficiencia respiratoria aguda, gradiente A-a, oxigenoterapia y VMNI",
        "Tipo I (PaO2 <60) vs Tipo II (PaCO2 >45–50, pH <7.35) · 5 mecanismos · Bajo/Alto flujo · VMNI",
        [
            ("1. Clasificación", "Tipo I (hipoxémica): PaO2 <60 mmHg con PaCO2 normal/baja · Tipo II (hipercápnica): PaCO2 >45–50 y pH <7.35", "En altitud (ej. CDMX 2,240 msnm, PB ~585 mmHg), la PaO2 esperada normal es menor (~65–72 mmHg): ajustar el cálculo de PAO2."),
            ("2. Gradiente A-a", "A-a normal (<Edad/4 + 4): hipoventilación o baja PIO2 · A-a elevado: V/Q, shunt o difusión", "El desequilibrio V/Q responde bien a O2; el SHUNT (consolidación densa, SDRA, EAP masivo) es refractario a O2 y requiere PEEP."),
            ("3. O2 Bajo vs Alto", "Bajo flujo (FiO2 variable): puntas 1–6 L/m, masc. simple 5–10 L/m, reservorio 10–15 L/m", "Alto flujo (FiO2 fija): Venturi (ideal EPOC 88–92 %) y CNAF hasta 60 L/m (PEEP 2–5 cmH2O + lavado espacio muerto; seguir índice ROX)."),
            ("4. VMNI Práctica", "CPAP (5–10 cmH2O): edema agudo pulmonar · BiPAP (IPAP 10–14 / EPAP 4–5): EPOC con acidosis", "Reevaluar clínica y gasometría a los 30–60 min; si no mejora pH, empeora taquipnea o cae estado mental -> intubar sin demora."),
        ],
        nota="Fórmula del índice ROX en CNAF: (SpO2 / FiO2) / FR. A las 12 h, ROX >=4.88 predice éxito y <3.85 alto riesgo de intubación.",
    )
    write_clinical_svg(
        "mi-r1-b3-svg-tuberculosis",
        "Tuberculosis pulmonar en México (NOM-006-SSA2-2013): diagnóstico y TAES",
        "Sintomático respiratorio (>=2 sem) · BAAR ×3 + Xpert Ultra · 2HRZE / 4HR · Aislamiento N95",
        [
            ("1. Sospecha y Dx", "Tos con flema/hemoptisis >=2 semanas (en VIH cualquier duración) · Tamizar SIEMPRE VIH y DM", "BAAR seriado ×3 (contagiosidad/seguimiento) + Xpert MTB/RIF Ultra (rápido 2 h + gen rpoB rifampicina) + cultivo MGIT/LJ (estándar oro)."),
            ("2. Esquema TAES", "Fase intensiva (2 meses, 60 dosis): HRZE diario (L–S) · Sostén (4 meses, 45 dosis): HR 3×/sem", "Supervisión directa (TAES/DOTS) evita farmacorresistencia. Añadir piridoxina (B6 25–50 mg/d) en DM, VIH, embarazo, alcoholismo o ERC."),
            ("3. Toxicidad DILI", "Suspender H, R y Z si ALT/AST >=3× LSN CON síntomas O >=5× LSN SIN síntomas (o BT >2×)", "Rifampicina: potente inductor CYP450 y orina naranja benigna. Etambutol: neuritis óptica (visión rojo-verde). Pirazinamida: hiperuricemia."),
            ("4. ITBL y Aislamiento", "TB latente (PPD/IGRA + sin enfermedad activa): descartar SIEMPRE TB activa antes de profilaxis", "Aislamiento aéreo: cuarto con presión negativa, puerta cerrada y respirador N95 para personal; mascarilla quirúrgica al paciente en traslados."),
        ],
        nota="Nunca usar Xpert MTB/RIF para vigilar respuesta terapéutica (detecta ADN de bacilos muertos); el seguimiento se realiza con baciloscopía mensual.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Neumonía adquirida en la comunidad y nosocomial
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b3-neumonia-nac-nosocomial",
            "titulo": "Neumonía adquirida en la comunidad y nosocomial",
            "anio": "R1",
            "bloque": 3,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Consolidación alveolar, estratificación CURB-65 y ATS/IDSA, esquemas empíricos NAC vs NIH/NAVM y criterios de estabilidad",
            "minutos": 18,
            "preguntaInicial": "Un hombre de 69 años con diabetes tipo 2 ingresa a urgencias por fiebre de 38.8 °C, tos productiva y confusión reciente; tiene FR 32/min, TA 88/54 mmHg que responde parcialmente a cristaloides, BUN 28 mg/dL y consolidación multilobar en la radiografía: ¿qué lugar de atención, esquema antibiótico empírico inicial y duración mínima de tratamiento debes indicar?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La neumonía es una de las primeras causas de ingreso hospitalario y mortalidad infecciosa en los servicios de Medicina Interna de México. Para el residente de primer año, el manejo seguro exige dominar cuatro decisiones críticas desde la primera hora en urgencias: confirmar el diagnóstico clínico-radiológico sin caer en trampas de presentación atípica en el adulto mayor, estratificar objetivamente la gravedad para decidir entre manejo ambulatorio, piso o terapia intensiva, distinguir cuándo cubrir patógenos resistentes como SARM o Pseudomonas en neumonía nosocomial y asociada a ventilación mecánica, y suspender el antibiótico a los cinco días cuando se alcanza estabilidad clínica evitando esquemas innecesariamente prolongados.",
                "secciones": [
                    {
                        "titulo": "1. Diagnóstico clínico-radiológico y papel de los biomarcadores",
                        "rotulos": [
                            "Tríada sindromática y confirmación radiográfica",
                            "Presentación atípica en ancianos e inmunocomprometidos",
                            "Limitaciones de la radiografía y papel del ultrasonido",
                            "Procalcitonina y estudios microbiológicos dirigidos",
                        ],
                        "puntos": [
                            "El diagnóstico de neumonía adquirida en la comunidad (NAC) exige síntomas agudos de infección respiratoria baja (tos, expectoración, disnea o dolor pleurítico), manifestaciones sistémicas (fiebre >38 °C, hipotermia <36 °C, escalofríos o leucocitosis) y un infiltrado parenquimatoso nuevo en la radiografía de tórax PA y lateral. Sin imagen compatible no debe diagnosticarse neumonía ante una bronquitis aguda; la placa también evalúa extensión multilobar, cavitación y derrame pleural.",
                            "En el adulto mayor, frágil o institucionalizado, la fiebre y la tos suelen estar ausentes; con frecuencia el único signo inicial en urgencias es delirium hipoactivo, caídas recientes, taquipnea aislada (>24 respiraciones/min) o descontrol glucémico agudo. La exploración física clásica (estertores crepitantes, matidez, aumento de vibraciones vocales y broncofonía) orienta el síndrome de condensación, pero tiene sensibilidad moderada (~50–60 %) y nunca reemplaza a la imagen torácica.",
                            "Una radiografía portátil AP inicial puede resultar falsamente negativa en fases muy tempranas, deshidratación severa o neutropenia profunda, y tiende a sobrestimar cardiomegalia o congestión hiliar. Ante alta sospecha clínica con placa equívoca, el ultrasonido pulmonar a pie de cama (consolidación subpleural con broncograma aéreo dinámico y líneas B focales) o la tomografía de tórax simple ofrecen mayor sensibilidad y detectan derrame paraneumónico precoz.",
                            "Según ATS/IDSA, la procalcitonina sérica jamás debe usarse para retrasar o negar antibióticos ante NAC radiológicamente confirmada, aunque su descenso seriado sí apoya la suspensión temprana. Los hemocultivos y el cultivo de esputo no son necesarios en NAC ambulatoria ni hospitalizada leve, pero resultan obligatorios en NAC grave, cuando se indica cobertura empírica de SARM o Pseudomonas, o ante antecedente de hospitalización con antibióticos IV en los últimos 90 días.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-neumonia-alveolo",
                            "Consolidación alveolar con exudado neutrofílico intraalveolar y alteración del intercambio gaseoso en la neumonía bacteriana.",
                        ),
                    },
                    {
                        "titulo": "2. Escalas de gravedad: CURB-65, PSI/PORT y criterios ATS/IDSA de NAC grave",
                        "rotulos": [
                            "Escala CURB-65 y CRB-65 en el primer contacto",
                            "Índice de gravedad de neumonía (PSI/PORT)",
                            "Criterios ATS/IDSA de ingreso a terapia intensiva",
                            "Juicio clínico y determinantes sociales del ingreso",
                        ],
                        "puntos": [
                            "La escala CURB-65 suma un punto por cada variable: Confusión de nueva aparición, Urea >42 mg/dL (BUN >19–20 mg/dL), frecuencia Respiratoria >=30/min, PAS <90 o PAD <=60 mmHg y Edad >=65 años (en consultorio sin laboratorio se usa CRB-65). Un puntaje de 0–1 (mortalidad <3 %) favorece manejo ambulatorio; 2 puntos (~9 %) indica hospitalización o estancia corta; y >=3 puntos (15–40 %) define neumonía grave que obliga a valorar ingreso a UCI.",
                            "El índice PSI/PORT integra veinte variables demográficas, comorbilidades, signos vitales y laboratorio en cinco clases de riesgo (I–II ambulatorio seguro, III observación breve, IV–V hospitalización). Las guías ATS/IDSA prefieren PSI/PORT sobre CURB-65 cuando hay laboratorio disponible porque identifica con mayor precisión el bajo riesgo real y reduce el peligro de egresar adultos jóvenes con hipoxemia o comorbilidad importante.",
                            "Los criterios ATS/IDSA de NAC grave para ingreso a UCI exigen un criterio MAYOR —choque séptico con requerimiento de vasopresores o insuficiencia respiratoria con necesidad de ventilación mecánica— o tres o más criterios MENORES: FR >=30/min, PaO2/FiO2 <=250, infiltrados multilobares, confusión/desorientación, BUN >=20 mg/dL, leucopenia <4,000/µL, plaquetas <100,000/µL, hipotermia <36 °C e hipotensión que exige reanimación hídrica agresiva.",
                            "Ninguna escala sustituye al juicio clínico del internista al pie de cama. Un adulto joven con CURB-65 de cero pero SpO2 <90 % en aire ambiente, intolerancia a la vía oral, derrame pleural moderado, embarazo, descontrol metabólico severo o barreras socioeconómicas que impidan adquirir el tratamiento y acudir a revaloración oportuna debe hospitalizarse de inmediato.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-neumonia",
                            "Algoritmo clínico de estratificación de gravedad en NAC (CURB-65, criterios ATS/IDSA) y selección del sitio de atención.",
                        ),
                        "ejercicio": {
                            "pregunta": "Un paciente de 54 años acude con neumonía lobar derecha, alerta, BUN 16 mg/dL, TA 110/70 mmHg, FR 26/min y SpO2 de 85 % en aire ambiente. Su CURB-65 es 0. ¿Es seguro enviarlo a casa con antibiótico oral?",
                            "respuesta": "No. Aunque su CURB-65 es 0, presenta hipoxemia significativa (SpO2 <90 %) que requiere oxigenoterapia suplementaria y vigilancia intrahospitalaria; las escalas complementan pero nunca anulan las indicaciones fisiológicas de ingreso.",
                        },
                    },
                    {
                        "titulo": "3. Microbiología de la NAC, neumonía nosocomial (NIH) y asociada a ventilación (NAVM)",
                        "rotulos": [
                            "Patógenos típicos frente a atípicos en NAC",
                            "Claves epidemiológicas que orientan etiología específica",
                            "Definición y flora de la NIH y la NAVM",
                            "Factores de riesgo validados para SARM y Pseudomonas",
                        ],
                        "puntos": [
                            "En la NAC, Streptococcus pneumoniae es el patógeno bacteriano principal en todos los grupos de edad, seguido por Haemophilus influenzae (predominante en EPOC y tabaquismo), Moraxella catarrhalis y Staphylococcus aureus (posinfluenza o neumonía necrosante cavitada). Los gérmenes atípicos —Mycoplasma pneumoniae, Chlamydophila pneumoniae y Legionella pneumophila— carecen de pared o son intracelulares y no responden a betalactámicos; los virus respiratorios (influenza, SARS-CoV-2, VSR) representan una proporción creciente de ingresos.",
                            "Algunas claves sindromáticas orientan etiología sin confirmarla: Legionella cursa frecuentemente con fiebre alta, diarrea acuosa, hiponatremia, transaminasemia y bradicardia relativa tras exposición a agua estancada o aire acondicionado; Mycoplasma predomina en adultos jóvenes con tos seca prolongada, miringitis bullosa o crioaglutininas; y en la neumonía aspirativa comunitaria no complicada ya no se añade cobertura antianaerobia de rutina salvo absceso pulmonar o empiema.",
                            "La neumonía intrahospitalaria (NIH) inicia >=48 horas después del ingreso sin incubación previa, mientras la asociada a ventilación mecánica (NAVM) aparece >=48 horas tras la intubación endotraqueal. En ambas la flora se desplaza hacia bacilos Gram negativos hospitalarios (Pseudomonas aeruginosa, Enterobacterales BLEE, Acinetobacter baumannii) y Staphylococcus aureus resistente a meticilina (SARM).",
                            "ATS/IDSA eliminó el concepto impreciso de neumonía asociada a cuidados de la salud (HCAP) porque detonaba sobreuso de carbapenémicos y vancomicina. Hoy la cobertura empírica anti-SARM o antipseudomónica exige factores de riesgo validados: aislamiento respiratorio previo del patógeno, hospitalización con antibióticos IV en los últimos 90 días y, en NIH/NAVM, choque séptico, SDRA previo, estancia >=5 días, terapia de reemplazo renal aguda o prevalencia local de SARM >20 %.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-neumonia-alveolo",
                            "Diferencia entre invasión parenquimatosa comunitaria y colonización nosocomial con patógenos multidrogorresistentes.",
                        ),
                    },
                    {
                        "titulo": "4. Esquemas antibióticos empíricos: ambulatorio, hospitalización en piso y UCI",
                        "rotulos": [
                            "NAC ambulatoria sin y con comorbilidades",
                            "NAC hospitalizada en piso sin riesgo de MDR",
                            "NAC grave en UCI y papel de los esteroides",
                            "Abordaje empírico y desescalamiento en NIH/NAVM",
                        ],
                        "puntos": [
                            "En NAC ambulatoria sin comorbilidades ni antibióticos en 90 días, la primera línea es amoxicilina 1 g VO c/8 h o doxiciclina 100 mg c/12 h (macrólido solo únicamente si resistencia neumocócica local <25 %, rara en México). Si existen comorbilidades mayores (EPOC, DM, IC, cirrosis, ERC, alcoholismo, asplenia), se indica amoxicilina-clavulanato o cefalosporina oral más macrólido o doxiciclina, o bien monoterapia con fluoroquinolona respiratoria (levofloxacino 750 mg/d o moxifloxacino 400 mg/d), vigilando siempre no enmascarar tuberculosis.",
                            "En NAC hospitalizada no grave en piso sin factores de riesgo para SARM/Pseudomonas, las dos opciones de primera línea con eficacia equivalente son betalactámico IV (ceftriaxona 1–2 g c/24 h o ampicilina-sulbactam) más macrólido (azitromicina 500 mg/d), O monoterapia con fluoroquinolona respiratoria (útil en alergia grave a betalactámicos). Si hay contraindicación para macrólidos (prolongación del QT) y quinolonas, betalactámico más doxiciclina es la alternativa respaldada.",
                            "En NAC grave (UCI) está contraindicada la monoterapia con quinolona porque aumenta mortalidad: se exige terapia combinada con betalactámico (ceftriaxona, cefotaxima o ampicilina-sulbactam) más azitromicina o fluoroquinolona respiratoria. Se añade vancomicina/linezolid o betalactámico antipseudomónico solo con factores de riesgo validados. En NAC grave con hipoxemia severa o choque séptico, el ensayo CAPE COD respalda hidrocortisona 200 mg/d IV para reducir mortalidad a 28 días.",
                            "En NIH/NAVM se inicia un antipseudomónico (piperacilina-tazobactam, cefepime o meropenem) y se añade cobertura anti-SARM (vancomicina ajustada a niveles o linezolid) si hay alto riesgo de mortalidad, antibiótico IV en 90 días o SARM local >20 %; la doble cobertura Gram negativa se reserva a choque séptico o NAVM de alto riesgo. A las 48–72 h desescala obligatoriamente con cultivos y retira vancomicina si la PCR nasal de SARM es negativa (VPN >95 %).",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-neumonia",
                            "Selección escalonada del esquema empírico según escenario clínico (ambulatorio, piso, UCI y NIH/NAVM) y criterios de desescalamiento.",
                        ),
                    },
                    {
                        "titulo": "5. Duración del tratamiento, criterios de estabilidad clínica y terapia secuencial",
                        "rotulos": [
                            "Regla de los cinco días en NAC y siete en NIH",
                            "Siete criterios objetivos de estabilidad clínica",
                            "Cambio temprano de vía intravenosa a oral",
                            "Excepciones que requieren cursos prolongados",
                        ],
                        "puntos": [
                            "La evidencia de ensayos aleatorizados demuestra que prolongar antibióticos más allá de la recuperación clínica no reduce recaídas y sí incrementa infecciones por Clostridioides difficile, toxicidad y resistencia. En NAC, la duración mínima es de 5 días siempre que exista estabilidad clínica y ausencia de fiebre durante 48–72 horas. En NIH y NAVM, el esquema estándar es de 7 días en la mayoría de los pacientes con buena respuesta.",
                            "Verifica diariamente los siete criterios objetivos de estabilidad clínica (Halm): temperatura <=37.8 °C, FC <=100/min, FR <=24/min, PAS >=90 mmHg sin vasopresores, SpO2 >=90 % (o PaO2 >=60 mmHg) en aire ambiente o basal, estado mental normal/basal y tolerancia a la vía oral.",
                            "La transición temprana de antibiótico intravenoso a oral (terapia secuencial) es segura en cuanto se cumplen criterios de estabilidad clínica (habitualmente días 2–3 de internamiento), sin esperar normalización de la leucocitosis ni limpieza radiográfica, y sin requerir 24 horas extra de hospitalización únicamente para vigilar la tolerancia al fármaco oral.",
                            "Requieren esquemas más prolongados (>=14 días individualizados) la bacteriemia complicada por Staphylococcus aureus (mínimo 14 días desde el primer hemocultivo negativo y descartar endocarditis), Legionella grave o en inmunocomprometidos, neumonía necrosante, absceso pulmonar, empiema no drenado por completo y patógenos infrecuentes como Nocardia o micosis invasivas.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-neumonia",
                            "Criterios objetivos de estabilidad clínica para transición a vía oral, egreso hospitalario seguro y suspensión a los 5 días.",
                        ),
                        "ejercicio": {
                            "pregunta": "Una paciente de 62 años internada por NAC no grave en piso con ceftriaxona más azitromicina lleva 4 días de tratamiento: está afebril hace 48 horas, con FC 82/min, FR 18/min, TA 122/76 mmHg, SpO2 94 % en aire ambiente y tolera vía oral. ¿Cuál es la conducta correcta respecto a la duración antibiótica y a repetir la placa de tórax?",
                            "respuesta": "Completar 5 días totales de tratamiento (pudiendo egresar con el último día por vía oral) y NO repetir radiografía de tórax antes del alta, ya que la resolución radiológica tarda 4 a 8 semanas y no guía la suspensión.",
                        },
                    },
                    {
                        "titulo": "6. Fracaso terapéutico, complicaciones y seguimiento radiológico",
                        "rotulos": [
                            "Definición de neumonía que no responde a 48–72 h",
                            "Complicaciones locales: derrame y absceso",
                            "Patógenos no cubiertos e imitadores no infecciosos",
                            "Seguimiento radiológico y prevención con vacunas",
                        ],
                        "puntos": [
                            "La mejoría clínica inicial de una neumonía ocurre entre 48 y 72 horas. Si persiste fiebre alta, progresa la hipoxemia o hay deterioro hemodinámico (fracaso terapéutico temprano), evita añadir antibióticos al azar y reevalúa metódicamente cuatro pilares: diagnóstico correcto, patógeno cubierto, complicaciones locales y adherencia o dosificación adecuada.",
                            "La complicación local más frecuente es el derrame paraneumónico complicado o empiema: todo derrame >1–2 cm en ultrasonido obliga a toracocentesis pronta para medir pH, glucosa, DHL y cultivo. Descarta también absceso pulmonar con nivel hidroaéreo, neumonía necrosante, bacteriemia con focos metastásicos (meningitis, endocarditis) y SDRA.",
                            "Si la tomografía descarta complicación pleural, amplía el estudio pensando en bacterias resistentes (SARM, Pseudomonas, Enterobacterales BLEE), tuberculosis pulmonar (solicitar BAAR y Xpert en México ante evolución subaguda o cavitada), Pneumocystis en VIH no diagnosticado o micosis endémicas, además de imitadores no infecciosos: tromboembolia pulmonar, edema pulmonar, cáncer posobstructivo, neumonía organizada y vasculitis.",
                            "No repitas radiografía antes del alta si la evolución clínica es favorable (la resolución radiológica tarda 6–12 semanas, especialmente en ancianos y EPOC). Sí indícala en el seguimiento a las 6–12 semanas en mayores de 50 años o fumadores para descartar neoplasia pulmonar oculta, y asegura vacunación antineumocócica, influenza, COVID-19 y cesación tabáquica.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-neumonia-alveolo",
                            "Abordaje del fracaso terapéutico a las 48–72 horas: exclusión de empiema, absceso, tuberculosis e imitadores no infecciosos.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: esquemas empíricos y duración en neumonía",
                    "columnas": ["Escenario clínico", "Primera línea empírica", "Cobertura especial", "Duración estándar"],
                    "filas": [
                        ["NAC ambulatoria sana", "Amoxicilina 1 g c/8 h o doxiciclina", "Macrólido solo si resistencia <25 %", "5 días si estable"],
                        ["NAC ambulatoria comórbida", "Amox-clav + macrólido/doxi o FQ resp.", "Evitar FQ si riesgo de TB no descartada", "5 días si estable"],
                        ["NAC hospitalizada piso", "Ceftriaxona + azitromicina (o FQ resp.)", "Agregar SARM/PsA solo con riesgo validado", "5 días si estable 48 h"],
                        ["NAC grave (UCI)", "Ceftriaxona + azitromicina o FQ resp.", "Valorar hidrocortisona 200 mg/d + SARM/PsA", "5–7 días (según germen)"],
                        ["NIH / NAVM (>=48 h)", "Pip-tazo, cefepime o meropenem", "Vancomicina/linezolid si riesgo SARM >20 %", "7 días y desescalar"],
                    ],
                },
                "banderas_rojas": [
                    "Enviar a domicilio a un paciente con CURB-65 de 0–1 que presenta SpO2 <90 % en aire ambiente, taquipnea progresiva o intolerancia a la vía oral.",
                    "Usar fluoroquinolona respiratoria en monoterapia en NAC grave en UCI o emplearla sin pensar en tuberculosis pulmonar (puede enmascarar parcialmente la TB y generar resistencia).",
                    "Retrasar la primera dosis de antibiótico intravenoso en neumonía grave con sepsis esperando resultados de procalcitonina o cultivos de esputo.",
                    "Prolongar empíricamente vancomicina y meropenem por 14 días en NIH/NAVM pese a cultivos negativos y PCR nasal de SARM negativa a las 48 horas.",
                ],
                "perlas": [
                    "En NAC grave, basta un criterio mayor ATS/IDSA (vasopresores o ventilación mecánica) o tres menores para indicar ingreso inmediato a UCI.",
                    "El aislamiento respiratorio previo y el uso de antibióticos intravenosos en los últimos 90 días son los predictores más sólidos para cubrir SARM o Pseudomonas.",
                    "Una PCR nasal negativa para SARM tiene un valor predictivo negativo mayor de 95 % para descartar neumonía por SARM y permite suspender vancomicina con seguridad.",
                    "La duración estándar de la NAC es de 5 días si el enfermo logra estabilidad clínica durante 48–72 horas; la radiografía normalizada NO es requisito de suspensión ni de alta.",
                    "Ante toda NAC que no mejora a las 48–72 horas, descarta primero derrame paraneumónico complicado o empiema mediante ultrasonido y toracocentesis.",
                ],
            },
            "guion": {
                "entrada": "La neumonía es el pan de cada día en una guardia de Medicina Interna, pero los errores graves ocurren en los extremos: subestimar a un paciente que necesita terapia intensiva o abusar de carbapenémicos y vancomicina sin factores de riesgo. Hoy vas a dominar el abordaje exacto desde la placa de tórax hasta el desescalamiento antibiótico.",
                "puentes": [
                    "Empecemos por confirmar bien el diagnóstico clínico-radiológico y reconocer cuándo la neumonía se disfraza de delirium en el adulto mayor.",
                    "Con el diagnóstico confirmado, aprendamos a estratificar la gravedad usando CURB-65, PSI y los criterios ATS/IDSA para decidir el sitio de manejo.",
                    "Ahora distingamos la flora comunitaria típica y atípica de los patógenos hospitalarios en NIH y NAVM para no cubrir a ciegas.",
                    "Pasemos a la indicación práctica de los esquemas antibióticos empíricos en consultorio, piso, terapia intensiva y neumonía nosocomial.",
                    "Una vez iniciado el tratamiento, revisemos los criterios de estabilidad clínica que nos permiten pasar a vía oral y suspender con seguridad al quinto día.",
                    "Por último, veamos cómo actuar con método cuando la neumonía no mejora a las 72 horas y cuándo repetir la radiografía en el seguimiento.",
                ],
                "cierre": "Recuerda la secuencia de oro en neumonía: confirma con imagen, estratifica con PSI o CURB-65 más criterios ATS/IDSA, cubre SARM o Pseudomonas solo con factores de riesgo reales, desescala a las 48 horas y suspende a los cinco días si hay estabilidad clínica. Apliquémoslo en el caso clínico.",
            },
            "guias": [
                {"nombre": "Metlay JP et al. — ATS/IDSA Diagnosis and Treatment of Adults with Community-acquired Pneumonia (AJRCCM)", "anio": 2019, "url": "https://www.atsjournals.org/doi/full/10.1164/rccm.201908-1581ST"},
                {"nombre": "Kalil AC et al. — IDSA/ATS Management of Adults With Hospital-acquired and Ventilator-associated Pneumonia (CID)", "anio": 2016, "url": "https://academic.oup.com/cid/article/63/5/e61/2237650"},
                {"nombre": "Dequin PF et al. — Hydrocortisone in Severe Community-Acquired Pneumonia (CAPE COD Trial, NEJM)", "anio": 2023, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2215145"},
            ],
            "tarjetas": [
                card("¿Qué variables integran la escala CURB-65 y cómo guía el sitio de manejo en NAC?", "Confusión, Urea >42 mg/dL (BUN >19–20), FR >=30/min, PAS <90 o PAD <=60 mmHg y Edad >=65 años. 0–1 ambulatorio, 2 hospitalización/observación, >=3 valorar UCI."),
                card("¿Cuáles son los dos criterios MAYORES ATS/IDSA que indican ingreso inmediato a UCI en NAC?", "Choque séptico con requerimiento de vasopresores e insuficiencia respiratoria con necesidad de ventilación mecánica."),
                card("¿Cuántos criterios menores ATS/IDSA definen NAC grave y cuáles son los principales?", "Tres o más menores: FR >=30, PaO2/FiO2 <=250, infiltrados multilobares, confusión, BUN >=20 mg/dL, leucopenia <4,000, plaquetas <100,000, T <36 °C e hipotensión que requiere volumen agresivo."),
                card("¿Cuál es el esquema empírico de primera línea en NAC ambulatoria en un adulto sano sin comorbilidades ni ATB en 90 días?", "Amoxicilina 1 g VO cada 8 horas o doxiciclina 100 mg VO cada 12 horas (macrólido en monoterapia solo si resistencia local de neumococo <25 %)."),
                card("¿Cuál es el esquema empírico recomendado en NAC hospitalizada en piso sin factores de riesgo para SARM ni Pseudomonas?", "Betalactámico IV (ceftriaxona 1–2 g/d o ampicilina-sulbactam) más macrólido (azitromicina), O monoterapia con fluoroquinolona respiratoria."),
                card("¿Por qué está contraindicada la monoterapia con fluoroquinolona en la NAC grave ingresada a UCI?", "Porque se asocia a mayor mortalidad; en UCI es obligatoria la terapia combinada con betalactámico más macrólido o fluoroquinolona respiratoria."),
                card("¿Qué factores de riesgo validados justifican cobertura empírica anti-SARM o antipseudomónica en NAC hospitalizada?", "Aislamiento respiratorio previo de SARM o Pseudomonas aeruginosa, o hospitalización reciente con antibióticos intravenosos en los últimos 90 días (especialmente en NAC grave)."),
                card("¿Cuál es el umbral temporal que define neumonía intrahospitalaria (NIH) y neumonía asociada a ventilación mecánica (NAVM)?", "NIH: inicio >=48 horas después del ingreso hospitalario. NAVM: inicio >=48 horas después de la intubación endotraqueal."),
                card("¿Cuál es la utilidad práctica de la PCR nasal de SARM en pacientes con cobertura empírica de vancomicina por neumonía?", "Tiene un valor predictivo negativo >95 % para neumonía por SARM, permitiendo desescalar y suspender vancomicina de forma segura a las 48 horas."),
                card("¿Cuál es la duración mínima recomendada del antibiótico en NAC y qué condición exige para suspenderlo?", "Mínimo 5 días totales, siempre que el paciente haya alcanzado estabilidad clínica y permanecido afebril durante 48 a 72 horas."),
                card("¿Qué cuadro clínico-laboratorial clásico sugiere neumonía por Legionella pneumophila?", "Fiebre alta, síntomas gastrointestinales (diarrea acuosa), hiponatremia, elevación de transaminasas hepáticas y bradicardia relativa."),
                card("¿Debe repetirse la radiografía de tórax antes del alta en una NAC con evolución clínica favorable?", "No de rutina; la resolución radiológica tarda 6–12 semanas. Solo se repite en el seguimiento ambulatorio (6–12 sem) en mayores de 50 años o fumadores para descartar neoplasia oculta."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 71 años ingresa a urgencias con tos productiva, fiebre de 38.9 °C y desorientación de 12 horas. Signos vitales: TA 94/58 mmHg, FC 112/min, FR 32/min, SpO2 87 % al aire ambiente. BUN 26 mg/dL, leucocitos 3,600/µL, plaquetas 92,000/µL y radiografía con infiltrado bilobar derecho e izquierdo. Sin hospitalizaciones ni antibióticos previos. ¿Cuál es la decisión correcta?",
                    [
                        "Egreso a domicilio con amoxicilina-clavulanato oral",
                        "Ingreso a UCI por NAC grave (>=3 criterios menores ATS/IDSA) e inicio inmediato de ceftriaxona más azitromicina IV",
                        "Ingreso a piso con levofloxacino oral en monoterapia",
                        "Esperar procalcitonina y hemocultivos durante 12 horas antes de iniciar antibióticos",
                    ],
                    1,
                    "El paciente cumple 6 criterios menores ATS/IDSA (confusión, FR >=30, infiltrados multilobares, BUN >=20, leucopenia <4,000, plaquetas <100,000) y CURB-65 de 5, indicando UCI y terapia combinada con betalactámico más macrólido.",
                ),
                preg(
                    "Una mujer de 34 años previamente sana, sin comorbilidades ni uso de antibióticos en el último año, consulta por fiebre de 38.3 °C, tos productiva y consolidación en lóbulo inferior derecho. Está alerta, TA 118/74 mmHg, FR 18/min, SpO2 96 % y tolera vía oral. ¿Cuál es el manejo ambulatorio de primera elección según ATS/IDSA?",
                    [
                        "Vancomicina más cefepime por 10 días",
                        "Moxifloxacino intravenoso en hospitalización",
                        "Amoxicilina 1 g VO cada 8 horas (o doxiciclina 100 mg c/12 h) por 5 días con datos de alarma",
                        "Metronidazol en monoterapia por 7 días",
                    ],
                    2,
                    "En NAC ambulatoria sin comorbilidades ni ATB recientes (CURB-65 de 0 y SpO2 normal), amoxicilina a dosis altas o doxiciclina son los esquemas de primera línea.",
                ),
                preg(
                    "Un paciente de 64 años lleva 6 días hospitalizado por fractura de cadera y desarrolla fiebre de 38.6 °C, secreción purulenta, hipoxemia y consolidación nueva en el lóbulo inferior izquierdo; recibió ceftriaxona IV hace 3 semanas por IVU. ¿Qué esquema empírico inicial corresponde a esta neumonía intrahospitalaria (NIH)?",
                    [
                        "Piperacilina-tazobactam (o cefepime/meropenem) más cobertura anti-SARM (vancomicina o linezolid) y toma previa de cultivos para desescalar a 48–72 h",
                        "Amoxicilina oral más azitromicina",
                        "Ceftriaxona sola porque no está intubado",
                        "Doxiciclina en monoterapia por 5 días",
                    ],
                    0,
                    "Por ocurrir >=48 h tras el ingreso (NIH) y contar con antecedente de antibiótico IV en los últimos 90 días, se requiere cobertura empírica antipseudomónica y anti-SARM con posterior desescalamiento dirigido.",
                ),
                preg(
                    "Un paciente de 58 años internado por NAC en piso con ceftriaxona más azitromicina cumple hoy 5 días de tratamiento. Lleva 72 horas afebril, FC 78/min, FR 18/min, TA 124/78 mmHg, SpO2 95 % aire ambiente y tolera vía oral; una radiografía tomada innecesariamente muestra persistencia parcial del infiltrado. ¿Cuál es la conducta adecuada?",
                    [
                        "Extender ceftriaxona IV hasta completar 14 días por la persistencia del infiltrado",
                        "Escalar a meropenem pensando en resistencia bacteriana",
                        "Solicitar broncoscopía urgente antes de suspender el tratamiento",
                        "Suspender el antibiótico al completar los 5 días porque cumplió criterios objetivos de estabilidad clínica durante >=48 h",
                    ],
                    3,
                    "La resolución radiológica es mucho más lenta que la clínica (tarda 6–12 semanas); con estabilidad clínica sostenida 48–72 h, 5 días es la duración adecuada en NAC.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos orienta con mayor fuerza hacia una neumonía por Legionella pneumophila en un adulto hospitalizado?",
                    [
                        "Eosinofilia periférica >2,000 células/µL y asma crónica",
                        "Diarrea acuosa, hiponatremia, elevación de transaminasas y bradicardia relativa con fiebre alta",
                        "Cavitación apical crónica con pérdida de 10 kg en 3 meses",
                        "Miringitis bullosa aislada en un adolescente sin fiebre",
                    ],
                    1,
                    "Legionella pneumophila combina frecuentemente síntomas extrapulmonares como diarrea, hiponatremia, disfunción hepática y disociación pulso-temperatura (bradicardia relativa).",
                ),
                preg(
                    "Un hombre de 66 años hospitalizado en UCI por NAC grave con antecedente de hospitalización previa recibió empíricamente cefepime, azitromicina y vancomicina. A las 48 horas los hemocultivos, el cultivo de aspirado traqueal y la PCR nasal de SARM resultan negativos y el paciente mejora. ¿Qué acción representa el mejor uso racional de antimicrobianos?",
                    [
                        "Suspender vancomicina de inmediato aprovechando el alto valor predictivo negativo (>95 %) de la PCR nasal y desescalar el espectro según evolución",
                        "Mantener vancomicina 14 días para evitar recaída",
                        "Cambiar vancomicina por linezolid durante 10 días",
                        "Añadir anfotericina B empírica por cultivos negativos",
                    ],
                    0,
                    "Una PCR nasal negativa para SARM en conjunto con cultivos negativos permite retirar vancomicina con seguridad, evitando nefrotoxicidad y presión selectiva innecesaria.",
                ),
                preg(
                    "Un paciente de 60 años en su cuarto día de manejo hospitalario por NAC con ceftriaxona y azitromicina continúa con fiebre de 38.7 °C, leucocitosis de 19,000/µL y dolor pleurítico derecho. ¿Cuál es el siguiente paso prioritario en el abordaje del fracaso terapéutico?",
                    [
                        "Añadir un corticoesteroide oral y observar 5 días más",
                        "Cambiar azitromicina por doxiciclina sin reevaluar imágenes",
                        "Dar de alta con analgésico porque el dolor pleurítico es esperado",
                        "Reevaluar con ultrasonido o TC torácica para descartar derrame paraneumónico complicado/empiema o absceso y ampliar estudio microbiológico",
                    ],
                    3,
                    "El fracaso terapéutico a las 48–72 h exige descartar complicaciones locales drenables (derrame complicado/empiema o absceso), patógenos no cubiertos (incluyendo TB) e imitadores no infecciosos.",
                ),
                preg(
                    "En una paciente de 74 años con diabetes mellitus y EPOC leve que presenta NAC manejada en forma ambulatoria (CURB-65 de 1, SpO2 94 %), ¿qué régimen oral cumple con las recomendaciones ATS/IDSA para paciente con comorbilidades?",
                    [
                        "Amoxicilina sola 500 mg cada 12 horas por 3 días",
                        "Cefalexina oral en monoterapia por 7 días",
                        "Amoxicilina-clavulanato combinada con azitromicina o doxiciclina (o levofloxacino 750 mg/d en monoterapia)",
                        "Trimetoprim-sulfametoxazol en monoterapia",
                    ],
                    2,
                    "Las comorbilidades mayores (EPOC, DM, IC, cirrosis, ERC) aumentan el riesgo de H. influenzae productor de betalactamasas y Gram negativos, por lo que ATS/IDSA indica betalactámico con inhibidor/cefalosporina + macrólido/doxiciclina o fluoroquinolona respiratoria.",
                ),
            ],
            "caso": {
                "titulo": "NAC grave con deterioro rápido y sospecha de complicación pleural",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a un varón de 68 años con diabetes mellitus tipo 2 y tabaquismo intenso. Presenta 3 días de fiebre de 39 °C, tos con esputo herrumbroso y desorientación progresiva. Exploración: TA 86/52 mmHg (mejora a 102/64 tras 1,500 mL de Ringer lactato), FC 118/min, FR 32/min, SpO2 86 % con aire ambiente. Laboratorios: BUN 27 mg/dL, leucocitos 18,400/µL, plaquetas 94,000/µL. Radiografía: consolidación en lóbulos medio e inferior derechos e infiltrado basal izquierdo. No ha estado hospitalizado ni tomó antibióticos en el último año. ¿Dónde debe internarse y qué esquema inicial indicas?",
                        "opciones": [
                            {
                                "t": "Hospitalizar en piso general con levofloxacino oral 750 mg cada 24 horas y reevaluar mañana",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Subestimas la gravedad: tiene CURB-65 de 5 y cumple >=3 criterios menores ATS/IDSA (confusión, FR >=30, infiltrados multilobares, BUN >=20, plaquetas <100,000, hipotensión que requirió volumen). Además, en NAC grave la monoterapia con quinolona aumenta la mortalidad.",
                            },
                            {
                                "t": "Solicitar ingreso a UCI, tomar hemocultivos y esputo, e iniciar de inmediato ceftriaxona IV más azitromicina IV (valorando hidrocortisona IV por NAC grave)",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Decisión impecable: reconoce NAC grave por criterios ATS/IDSA (>=3 menores), prioriza vigilancia en UCI, toma cultivos antes del antibiótico sin retrasarlo e inicia terapia combinada betalactámico + macrólido sin sobretratar empíricamente SARM/Pseudomonas porque carece de factores de riesgo.",
                            },
                            {
                                "t": "Iniciar meropenem más vancomicina más amikacina de entrada solo porque tiene diabetes y edad avanzada",
                                "ok": False,
                                "ir": "n1",
                                "fb": "La diabetes y la edad por sí solas no son factores de riesgo validados para SARM ni Pseudomonas. El sobreuso empírico de antibióticos de ultraamplio espectro eleva toxicidad renal y resistencia sin mejorar supervivencia.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "A las 72 horas en terapia intensiva el paciente ya no requiere vasopresores, está alerta y su PaO2/FiO2 mejoró, pero vuelve a presentar picos febriles de 38.6 °C, dolor pleurítico derecho y aumento de leucocitos a 21,000/µL. Los hemocultivos desarrollaron Streptococcus pneumoniae sensible a penicilina y ceftriaxona. Al auscultar notas abolición del murmullo vesicular en la base derecha. ¿Cuál es la conducta inmediata correcta?",
                        "opciones": [
                            {
                                "t": "Cambiar ceftriaxona por meropenem y añadir vancomicina pensando en falla antibiótica por resistencia",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Ya tienes el patógeno confirmado (S. pneumoniae sensible a ceftriaxona). Escalar antibióticos a ciegas sin investigar una complicación mecánica local retrasará el drenaje definitivo.",
                            },
                            {
                                "t": "Suspender los antibióticos porque ya cumplió 72 horas y la fiebre puede ser medicamentosa",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto y peligroso: la fiebre recurrente con leucocitosis creciente y abolición del murmullo vesicular en una neumonía neumocócica sugiere fuertemente derrame paraneumónico complicado.",
                            },
                            {
                                "t": "Realizar ultrasonido torácico a pie de cama y, si confirma derrame pleural libre o tabicado >1–2 cm, efectuar toracocentesis diagnóstica urgente con pH, glucosa y cultivo",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Excelente juicio clínico: el derrame paraneumónico complicado/empiema es la primera causa local de fracaso terapéutico a las 72 horas y exige diagnóstico oportuno por ultrasonido y análisis pleural.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "El ultrasonido demuestra un derrame pleural derecho moderado sin tabiques; la toracocentesis obtiene líquido citrino con pH 7.34, glucosa 98 mg/dL, DHL 420 U/L y tinción de Gram negativa (derrame paraneumónico simple). Al día 5 de ceftriaxona dirigida (ya suspendida azitromicina tras descartar coinfección atípica), el paciente lleva 48 horas afebril, FC 84/min, FR 19/min, TA 126/74 mmHg, SpO2 94 % en aire ambiente y tolera dieta. ¿Cuál es la conducta correcta para completar su manejo?",
                        "opciones": [
                            {
                                "t": "Desescalar a amoxicilina oral y programar egreso con plan de completar 5–7 días totales y radiografía de control ambulatoria en 6–12 semanas (fumador >50 años) más vacunación",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Manejo integral perfecto: el derrame paraneumónico simple se resuelve sin sonda endopleural, la estabilidad clínica >=48 h permite terapia secuencial oral y egreso seguro, y se asegura seguimiento radiológico tardío por tabaquismo + prevención vacunal.",
                            },
                            {
                                "t": "Colocar sonda endopleural de 28 Fr de forma profiláctica aunque el pH sea 7.34 y el Gram sea negativo",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Innecesario y riesgoso: un derrame paraneumónico simple (pH >=7.20, glucosa >=60, sin pus ni bacterias) se trata únicamente con antibióticos.",
                            },
                            {
                                "t": "Mantenerlo hospitalizado 10 días más con ceftriaxona IV hasta que desaparezca por completo el infiltrado en la radiografía diaria",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Prolongar la estancia esperando resolución radiográfica aumenta riesgo de infecciones nosocomiales y trombosis; la placa tarda semanas en limpiarse.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El paciente egresa en el día 6 con amoxicilina oral para completar su esquema, vacuna antineumocócica e influenza programadas y referencia a clínica de cesación tabáquica. En la consulta de las 8 semanas la radiografía de tórax muestra resolución completa del infiltrado y del derrame paraneumónico simple.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Asma y EPOC (estable y exacerbación)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b3-asma-epoc",
            "titulo": "Asma y EPOC (estable y exacerbación)",
            "anio": "R1",
            "bloque": 3,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Espirometría obstructiva, terapéutica GINA Track 1 (CI-formoterol), clasificación GOLD ABE y manejo escalonado de exacerbaciones",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 67 años fumador de 40 paquetes-año con EPOC GOLD grupo E y eosinófilos en sangre de 380 células/µL acude a urgencias con aumento de disnea y esputo purulento abundante, SpO2 84 % y gasometría con pH 7.30 y PaCO2 58 mmHg: ¿qué meta de oxígeno, tratamiento broncodilatador/esteroide/antibiótico y soporte ventilatorio debes instaurar de inmediato?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El asma y la enfermedad pulmonar obstructiva crónica (EPOC) comparten la limitación al flujo aéreo espiratorio, pero difieren profundamente en su fisiopatología, historia natural y estrategia terapéutica crónica y aguda. En la rotación de Medicina Interna R1 verás tanto pacientes con sibilancias y exacerbaciones que amenazan la vida en urgencias como consultas de control donde un ajuste basado en GINA y GOLD evita reingresos repetidos. Esta clase sintetiza la lectura esencial de la espirometría, la prohibición actual del SABA en monoterapia en asma, la clasificación GOLD ABE guiada por eosinófilos y el protocolo exacto de manejo agudo con oxígeno titulado, esteroides sistémicos, sulfato de magnesio y ventilación no invasiva.",
                "secciones": [
                    {
                        "titulo": "1. Interpretación básica de la espirometría y diferenciación clínica",
                        "rotulos": [
                            "Definición espirométrica de obstrucción",
                            "Prueba con broncodilatador y reversibilidad",
                            "Clasificación espirométrica de gravedad GOLD",
                            "Diferenciación práctica entre asma, EPOC y restricción",
                        ],
                        "puntos": [
                            "La espirometría forzada es indispensable para confirmar asma y EPOC tras verificar calidad técnica (esfuerzo máximo sin tos, meseta espiratoria y repetibilidad de tres maniobras). El patrón obstructivo se define por una relación VEF1/CVF menor de 0.70. En la EPOC esa relación <0.70 debe persistir DESPUÉS del broncodilatador para confirmar el diagnóstico definitivo, mientras que en el asma la obstrucción es variable y puede ser completamente normal entre crisis.",
                            "La prueba de respuesta a broncodilatador se repite 15 minutos después de administrar 400 mcg de salbutamol con espaciador. El criterio clásico de respuesta positiva exige aumento del VEF1 o de la CVF >=12 % Y >=200 mL respecto al valor basal. Una reversibilidad muy marcada (>400 mL) apoya fuertemente asma, aunque hasta un tercio de los pacientes con EPOC muestran reversibilidad parcial sin normalizar la relación VEF1/CVF.",
                            "Confirmada la EPOC (VEF1/CVF pos-BD <0.70), la gravedad espirométrica de la obstrucción se gradúa por el porcentaje del VEF1 predicho: GOLD 1 (leve) >=80 %, GOLD 2 (moderada) 50–79 %, GOLD 3 (grave) 30–49 % y GOLD 4 (muy grave) <30 %. Esta clasificación estima pronóstico funcional, pero el tratamiento inhalatorio inicial se guía actualmente por síntomas y exacerbaciones (grupos ABE).",
                            "Un patrón con CVF disminuida (<80 % predicho) y relación VEF1/CVF normal o elevada (>=0.70) sugiere restricción (fibrosis pulmonar, obesidad mórbida, derrame pleural o debilidad neuromuscular) y requiere pletismografía corporal (CPT) para confirmarse. Clínicamente, el asma inicia a edades más tempranas con síntomas variables y atopia, mientras la EPOC aparece tras los 40 años con disnea progresiva por tabaco o humo de leña (biomasa, causa muy frecuente en mujeres rurales de México).",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-asma-epoc-via",
                            "Comparación fisiopatológica de la vía aérea en asma (inflamación eosinofílica reversible y broncoespasmo) frente a EPOC (bronquitis crónica y enfisema con atrapamiento aéreo).",
                        ),
                    },
                    {
                        "titulo": "2. Asma estable según GINA 2024/2025: terapia MART y control de síntomas",
                        "rotulos": [
                            "Fin de la era del SABA en monoterapia",
                            "Vía 1 preferida (Track 1): CI-formoterol como rescatador",
                            "Vía 2 alternativa y escalamiento hasta el paso 5",
                            "Evaluación de control y técnica antes de subir dosis",
                        ],
                        "puntos": [
                            "El cambio cardinal de GINA 2024/2025 es prohibir categóricamente el SABA (salbutamol) en monoterapia en adultos y adolescentes con asma. El SABA aislado alivia transitoriamente el broncoespasmo sin controlar la inflamación eosinofílica subyacente, induce desensibilización de receptores beta-2 y eleva de manera directa el riesgo de crisis graves y muerte por asma. Todo paciente asmático debe recibir un corticoesteroide inhalado (CI).",
                            "La Vía 1 (Track 1, preferida en todos los pasos) emplea terapia MART (Maintenance and Reliever Therapy) con CI en dosis bajas más formoterol (LABA de inicio rápido en 1–3 min, ej. budesonida-formoterol) como rescatador antiinflamatorio: a demanda en los pasos 1 y 2; mantenimiento diario en dosis bajas más rescate a demanda en el paso 3; y mantenimiento en dosis medias más rescate a demanda en el paso 4.",
                            "La Vía 2 (alternativa cuando no hay acceso a CI-formoterol) emplea SABA de rescate pero acompañado siempre de un CI: CI cada vez que se use SABA (paso 1), CI diario en dosis bajas (paso 2), CI-LABA dosis bajas (paso 3) y CI-LABA dosis medias o altas (paso 4). En paso 5 se añade LAMA (tiotropio) y se fenotipa inflamación tipo 2 (eosinófilos, FeNO e IgE total) para candidatos a terapia biológica (omalizumab, mepolizumab, benralizumab, dupilumab o tezepelumab).",
                            "Antes de escalar de paso por mal control —evaluado en las últimas 4 semanas con cuatro preguntas: síntomas diurnos >2/sem, despertares nocturnos, rescate SABA >2/sem o limitación de actividades— confirma siempre el diagnóstico, observa personalmente la técnica inhalatoria y adherencia, y controla desencadenantes o comorbilidades (rinitis alérgica, ERGE, obesidad, tabaco, AINE o betabloqueadores no selectivos).",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-asma-epoc",
                            "Escalamiento terapéutico del asma estable según GINA Track 1 (CI-formoterol) frente a la clasificación GOLD ABE en EPOC.",
                        ),
                        "ejercicio": {
                            "pregunta": "Una estudiante de 23 años con asma confirmada refiere opresión torácica y sibilancias una vez por semana al correr, sin despertares nocturnos, y pide únicamente un inhalador de salbutamol 'para cuando le falte el aire'. ¿Por qué no debes prescribir SABA solo y cuál es el régimen preferido por GINA?",
                            "respuesta": "El SABA en monoterapia deja sin control la inflamación de la vía aérea y aumenta el riesgo de crisis graves y mortalidad. El régimen preferido (GINA Track 1, paso 1–2) es budesonida-formoterol a dosis bajas a demanda como rescatador antiinflamatorio.",
                        },
                    },
                    {
                        "titulo": "3. EPOC estable según GOLD 2024/2025: clasificación ABE y terapias que salvan vidas",
                        "rotulos": [
                            "Evaluación multidimensional GOLD ABE (CAT, mMRC y exacerbaciones)",
                            "Selección del inhalador inicial y papel de los eosinófilos",
                            "Cuándo evitar corticoesteroides inhalados en EPOC",
                            "Intervenciones no farmacológicas que modifican mortalidad",
                        ],
                        "puntos": [
                            "GOLD sustituyó los antiguos grupos C y D por un único grupo E (Exacerbadores) cruzando dos ejes: carga sintomática —escala de disnea mMRC (0–1 vs >=2) o cuestionario CAT (<10 vs >=10)— e historial anual de exacerbaciones (0–1 moderadas sin hospitalización vs >=2 moderadas o >=1 con hospitalización). Grupo A: pocos síntomas y bajo riesgo; Grupo B: alta carga sintomática y bajo riesgo; Grupo E: todo exacerbador sin importar su puntuación de síntomas.",
                            "La terapia inhalatoria inicial sigue directamente el grupo ABE: en el grupo A se indica un broncodilatador (LAMA o LABA de acción prolongada preferido); en el grupo B doble broncodilatación LABA + LAMA en un mismo dispositivo; y en el grupo E también LABA + LAMA, considerando triple terapia (LABA + LAMA + CI) desde el inicio o al seguimiento si los eosinófilos en sangre periférica son >=300 células/µL (o >=100 si persisten exacerbaciones).",
                            "A diferencia del asma, en la EPOC no se recomienda usar la combinación LABA + CI sin LAMA: siempre que exista indicación de corticoesteroide inhalado debe prescribirse en triple terapia. Evita o retira los CI cuando los eosinófilos en sangre son <100 células/µL o ante neumonías repetidas o infección previa por micobacterias/TB, ya que elevan el riesgo de neumonía sin prevenir exacerbaciones.",
                            "Las intervenciones no farmacológicas cambian realmente la mortalidad: la cesación tabáquica (consejería más terapia de reemplazo de nicotina, bupropión o vareniclina) es la única medida que frena la caída acelerada del VEF1; el oxígeno domiciliario continuo >=15 h/d mejora la supervivencia si la PaO2 en reposo es <=55 mmHg (SpO2 <=88 %) o 56–59 mmHg con cor pulmonale o hematocrito >55 %. Suma rehabilitación pulmonar y vacunas (influenza, neumococo, COVID-19, VSR y Tdap).",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-asma-epoc",
                            "Algoritmo GOLD ABE para terapia inhalatoria inicial en EPOC y umbrales de eosinófilos periféricos para triple terapia.",
                        ),
                    },
                    {
                        "titulo": "4. Manejo agudo de la exacerbación de asma en urgencias",
                        "rotulos": [
                            "Reconocimiento de crisis grave y casi fatal",
                            "Broncodilatadores intensivos y esteroides tempranos",
                            "Sulfato de magnesio IV y meta de oxigenación",
                            "Errores fatales y criterios de intubación en asma",
                        ],
                        "puntos": [
                            "Clasifica de inmediato toda crisis asmática en urgencias: la crisis grave cursa con habla en palabras sueltas, FR >30/min, FC >120/min, músculos accesorios, SpO2 <90 % y PEF <50 %. Son signos de asma potencialmente fatal la somnolencia/confusión, tórax silencioso sin sibilancias, bradicardia, agotamiento y una PaCO2 normal o elevada (>=42–45 mmHg).",
                            "La primera hora integra tres pilares: 1) SABA repetido (salbutamol 4–8 disparos IDM con espaciador o 2.5–5 mg nebulizado c/20 min × 3 dosis); 2) bromuro de ipratropio (SAMA, 0.5 mg nebulizado o 4–8 disparos c/20 min × 3) en crisis moderadas a graves; y 3) corticoesteroide sistémico temprano (prednisona 40–50 mg VO × 5–7 días o metilprednisolona 40–60 mg IV si no tolera vía oral).",
                            "En crisis asmática grave refractaria a la primera hora o con PEF/VEF1 <25–30 %, administra dosis única de sulfato de magnesio 2 gramos IV en 20 minutos (broncodilatador que bloquea canales de calcio y reduce ingresos). Titula el oxígeno a una meta de SpO2 de 93 a 95 % en adultos.",
                            "En asma aguda NO se dan antibióticos de rutina, NO se usan sedantes ni ansiolíticos (deprimen el impulso ventilatorio y precipitan paro) y NO debe retrasarse la intubación orotraqueal probando VMNI prolongada ante deterioro mental, hipercapnia creciente o agotamiento.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-asma-epoc-via",
                            "Broncoespasmo severo, edema mucoso y tapones de moco en la crisis asmática grave: blanco de SABA+SAMA, esteroides sistémicos y sulfato de magnesio IV.",
                        ),
                    },
                    {
                        "titulo": "5. Manejo agudo de la exacerbación de EPOC: oxígeno titulado, esteroides y Anthonisen",
                        "rotulos": [
                            "Oxigenoterapia titulada estricta a SpO2 88–92 %",
                            "Broncodilatadores y pauta corta de prednisona (5 días)",
                            "Criterios de Anthonisen para indicar antibióticos",
                            "Descartar diagnósticos diferenciales que simulan exacerbación",
                        ],
                        "puntos": [
                            "El error clásico en EPOC exacerbado es inducir hiperoxia (SpO2 98–100 %), lo cual agrava la hipercapnia por pérdida de vasoconstricción pulmonar hipóxica (empeora V/Q), efecto Haldane (desplaza CO2 al plasma) y menor estímulo hipóxico. Mantén una meta estricta de SpO2 de 88 a 92 % usando mascarilla Venturi 24–28 % o puntas nasales a 1–2 L/min.",
                            "La base farmacológica combina SABA + SAMA (salbutamol + bromuro de ipratropio) y prednisona 40 mg VO cada 24 horas por exactamente 5 días. El ensayo REDUCE demostró que 5 días equivalen a 14 días con menor hiperglucemia y toxicidad, y la vía oral es equivalente a la intravenosa si tolera deglución.",
                            "Indica antibióticos durante 5 días en EPOC exacerbado según criterios de Anthonisen: los tres síntomas cardinales (más disnea, más volumen y purulencia del esputo), dos síntomas si uno es purulencia del esputo, o requerimiento de ventilación mecánica (VMNI o invasiva). Usa amoxicilina-clavulanato, doxiciclina o azitromicina; antipseudomónico solo con riesgo validado.",
                            "Ante una exacerbación que no responde, descarta diagnósticos diferenciales o concomitantes: neumonía (radiografía), insuficiencia cardiaca descompensada (NT-proBNP/POCUS), tromboembolia pulmonar (hasta 15–20 % de exacerbaciones hospitalizadas inexplicadas), neumotórax secundario y fibrilación auricular rápida.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-asma-epoc",
                            "Protocolo integral de exacerbación de EPOC: meta SpO2 88–92 %, prednisona 40 mg × 5 días, criterios de Anthonisen y BiPAP.",
                        ),
                        "ejercicio": {
                            "pregunta": "Ingresa un varón de 70 años con EPOC por disnea creciente y esputo amarillento espeso de 48 horas; en urgencias le colocaron mascarilla con reservorio y su SpO2 es de 98 %, pero comienza a ponerse somnoliento con pH 7.26 y PaCO2 68 mmHg. ¿Qué error ocurrió y cuáles son tus dos acciones inmediatas?",
                            "respuesta": "Se indujo acidosis hipercápnica agravada por hiperoxia. Las acciones inmediatas son titular el oxígeno a la baja hacia una meta de SpO2 de 88–92 % (Venturi 24–28 %) e iniciar ventilación mecánica no invasiva en modo BiPAP con vigilancia estrecha.",
                        },
                    },
                    {
                        "titulo": "6. Ventilación no invasiva en EPOC, alta hospitalaria segura y prevención de recaídas",
                        "rotulos": [
                            "Indicaciones de VMNI (BiPAP) en EPOC agudizado",
                            "Vigilancia a 30–60 minutos y criterios de intubación",
                            "Lista de verificación antes del alta hospitalaria",
                            "Plan de acción escrito y seguimiento temprano",
                        ],
                        "puntos": [
                            "La VMNI en modo BiPAP reduce contundentemente mortalidad e intubación en EPOC agudizado (NNT ~8–10). Sus indicaciones formales son acidosis respiratoria aguda (pH <=7.35 con PaCO2 >=45 mmHg), disnea grave con signos de fatiga muscular o uso intenso de músculos accesorios e hipoxemia persistente pese a oxígeno titulado.",
                            "Tras iniciar BiPAP (IPAP 10–14 cmH2O, EPAP 4–5 cmH2O), verifica sello sin fugas y sincronía a pie de cama, y repite gasometría arterial a los 30–60 minutos: mejoría del pH y descenso de la FR confirman respuesta; empeoramiento del pH, coma, inestabilidad hemodinámica o secreciones inmanejables obligan a intubar sin retraso.",
                            "Antes del alta hospitalaria completa una lista anti-reingreso: actualizar el inhalador de mantenimiento (CI-formoterol en asma; LABA+LAMA o triple según eosinófilos en EPOC), observar físicamente la técnica inhalatoria con espaciador, concluir el curso corto de esteroide sin duplicarlo y revisar SpO2 basal para valorar oxígeno domiciliario.",
                            "Entrega un plan de acción escrito claro con signos tempranos de recaída y programa consulta de seguimiento en 1 a 4 semanas para reforzar cesación tabáquica, completar vacunas y realizar espirometría una vez estable (nunca en plena exacerbación).",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-asma-epoc-via",
                            "Efecto fisiológico de la presión positiva (BiPAP) para contrarrestar la auto-PEEP, reducir el trabajo ventilatorio y prevenir reingresos tras el alta.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa operativa: asma frente a EPOC (estable y agudo)",
                    "columnas": ["Parámetro", "Asma (GINA 2024/2025)", "EPOC (GOLD 2024/2025)", "Clave de guardia R1"],
                    "filas": [
                        ["Espirometría", "Obstrucción variable; BD >=12 % y >=200 mL", "VEF1/CVF <0.70 persistente pos-BD", "Verificar calidad técnica antes de leer"],
                        ["Base terapéutica", "CI-formoterol (Track 1 MART); nunca SABA solo", "A: BD; B/E: LABA+LAMA (+CI si eos >=300)", "Revisar técnica inhalatoria antes de escalar"],
                        ["Meta SpO2 aguda", "93–95 %", "88–92 % (evitar hiperoxia)", "Usar Venturi 24–28 % en retenedores de CO2"],
                        ["Esteroide agudo", "Prednisona 40–50 mg/d × 5–7 días", "Prednisona 40 mg/d VO × 5 días (REDUCE)", "Vía oral igual de eficaz que IV si tolera"],
                        ["Rescate avanzado", "Sulfato de magnesio 2 g IV en crisis grave", "ATB (Anthonisen) + BiPAP si pH <=7.35", "Silencio auscultatorio en asma = peligro vital"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir salbutamol (SABA) en monoterapia sin corticoesteroide inhalado a un adulto con asma leve: aumenta exacerbaciones graves y muerte súbita asmática.",
                    "Administrar oxígeno de alto flujo no titulado a un paciente con EPOC exacerbado buscando SpO2 de 99–100 %: desencadena hipercapnia severa y narcosis por CO2.",
                    "Tranquilizarse al ver una PaCO2 'normal' (42–45 mmHg) o un tórax sin sibilancias ('silencioso') en una crisis asmática grave: ambos son signos de agotamiento y paro respiratorio inminente.",
                    "Administrar sedantes o ansiolíticos para calmar la agitación de un paciente con asma o EPOC exacerbado: la agitación suele ser por hipoxemia o hipercapnia y la sedación precipita paro ventilatorio.",
                ],
                "perlas": [
                    "En asma, la Vía 1 de GINA usa CI-formoterol (terapia MART) como rescatador antiinflamatorio desde el paso 1; jamás se usa SABA en monoterapia.",
                    "En EPOC GOLD ABE, la doble broncodilatación LABA+LAMA es el estándar en grupos B y E, añadiendo CI en triple terapia cuando los eosinófilos en sangre son >=300 células/µL.",
                    "En la exacerbación de EPOC, cinco días de prednisona 40 mg vía oral son tan efectivos como catorce días y reducen efectos adversos metabólicos.",
                    "Los antibióticos en EPOC agudizado se reservan para criterios de Anthonisen (los 3 síntomas cardinales, o 2 si uno es purulencia del esputo) o necesidad de ventilación mecánica.",
                    "En crisis asmática grave refractaria a la primera hora de SABA+SAMA+esteroide, una dosis única de sulfato de magnesio 2 g IV en 20 minutos reduce hospitalizaciones.",
                ],
            },
            "guion": {
                "entrada": "Sibilancias, disnea y pacientes retenedores de dióxido de carbono son escenas inevitables en cualquier guardia de Medicina Interna. Hoy vas a separar con claridad quirúrgica el manejo moderno del asma según GINA y de la EPOC según GOLD, tanto en consulta externa como en la primera hora crítica de una exacerbación.",
                "puentes": [
                    "Comencemos por la base diagnóstica: cómo leer una espirometría con criterio y distinguir obstrucción reversible, obstrucción fija y restricción.",
                    "Entremos al manejo del asma estable según GINA y entendamos por qué desapareció el SABA en monoterapia a favor de la terapia MART con CI-formoterol.",
                    "Ahora pasemos a la EPOC estable con la clasificación GOLD ABE, el papel decisivo de los eosinófilos en sangre y las medidas que realmente reducen mortalidad.",
                    "Trasladémonos a urgencias para revisar el protocolo paso a paso de la crisis asmática grave, incluyendo cuándo usar sulfato de magnesio intravenoso.",
                    "En seguida abordaremos la exacerbación de EPOC: por qué el oxígeno debe titularse estrictamente entre 88 y 92 %, la pauta corta de esteroide y los criterios de Anthonisen.",
                    "Cerraremos con la indicación de ventilación no invasiva en modo BiPAP y la lista de verificación para un alta hospitalaria que evite reingresos.",
                ],
                "cierre": "Graba estas cuatro reglas: VEF1/CVF menor de 0.70 define obstrucción, en asma siempre CI-formoterol y nunca SABA solo, en EPOC exacerbado oxígeno a 88–92 % con prednisona cinco días y BiPAP si el pH cae a 7.35 o menos, y en asma grave refractaria sulfato de magnesio IV. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "Global Initiative for Asthma (GINA) — Global Strategy for Asthma Management and Prevention", "anio": 2024, "url": "https://ginasthma.org/reports/"},
                {"nombre": "Global Initiative for Chronic Obstructive Lung Disease (GOLD) — Global Strategy for Prevention, Diagnosis and Management of COPD", "anio": 2025, "url": "https://goldcopd.org/2025-gold-report/"},
                {"nombre": "Leuppi JD et al. — Short-term vs Conventional Glucocorticoid Therapy in Acute Exacerbations of COPD (REDUCE Trial, JAMA)", "anio": 2013, "url": "https://jamanetwork.com/journals/jama/fullarticle/1689897"},
            ],
            "tarjetas": [
                card("¿Qué criterio espirométrico confirma el diagnóstico definitivo de EPOC?", "Una relación VEF1/CVF menor de 0.70 persistente DESPUÉS de la administración de broncodilatador."),
                card("¿Cuál es la definición clásica de respuesta positiva a broncodilatador en la espirometría?", "Un incremento en el VEF1 o en la CVF mayor o igual a 12 % Y mayor o igual a 200 mL respecto al valor basal tras 400 mcg de salbutamol."),
                card("¿Cuál es la estrategia de rescate preferida en todos los pasos del asma adulta según GINA Track 1?", "Corticoesteroide inhalado a dosis bajas más formoterol (terapia MART); jamás SABA en monoterapia."),
                card("¿Cómo se definen los grupos A, B y E en la clasificación GOLD ABE de la EPOC?", "Grupo A: pocos síntomas (mMRC 0–1, CAT <10) y 0–1 exacerbaciones sin hospitalización; Grupo B: mMRC >=2 o CAT >=10 con bajo riesgo; Grupo E: >=2 exacerbaciones moderadas o >=1 con hospitalización."),
                card("¿Qué umbral de eosinófilos en sangre respalda iniciar o escalar a triple terapia (LABA+LAMA+CI) en EPOC grupo E?", "Eosinófilos en sangre periférica >=300 células/µL (o >=100 células/µL si persisten exacerbaciones pese a LABA+LAMA)."),
                card("¿Qué dos intervenciones no farmacológicas tienen mayor impacto demostrado sobre la mortalidad en la EPOC?", "La cesación tabáquica (frena la caída del VEF1) y la oxigenoterapia domiciliaria >=15 h/d cuando PaO2 <=55 mmHg (o 56–59 mmHg con cor pulmonale o Hto >55 %)."),
                card("¿Cuál es la meta estricta de SpO2 en la exacerbación aguda de EPOC y por qué se evita la hiperoxia?", "SpO2 de 88 a 92 %; la hiperoxia empeora la hipercapnia por pérdida de vasoconstricción pulmonar hipóxica (V/Q), efecto Haldane y menor impulso ventilatorio."),
                card("¿Cuál es la dosis y duración recomendada de corticoesteroide sistémico en una exacerbación de EPOC?", "Prednisona 40 mg vía oral cada 24 horas durante 5 días (estudio REDUCE: igual eficacia que 14 días con menos toxicidad)."),
                card("¿Cuándo están indicados los antibióticos en una exacerbación de EPOC según los criterios de Anthonisen?", "Ante los 3 síntomas cardinales (más disnea, más volumen y purulencia del esputo), ante 2 síntomas si uno es purulencia del esputo, o si requiere ventilación mecánica."),
                card("¿Cuándo se indica sulfato de magnesio intravenoso en una crisis asmática y a qué dosis?", "En exacerbaciones de asma grave sin respuesta tras la primera hora de SABA+SAMA+esteroide (o PEF/VEF1 <25–30 %): 2 g IV en infusión durante 20 minutos dosis única."),
                card("¿Qué hallazgo gasométrico en una exacerbación de EPOC indica inicio inmediato de BiPAP (VMNI)?", "Acidosis respiratoria aguda con pH <=7.35 y PaCO2 >=45 mmHg (además de fatiga muscular respiratoria o disnea severa con músculos accesorios)."),
                card("¿Qué significa encontrar una PaCO2 normal (43 mmHg) y ausencia de sibilancias en un paciente con crisis asmática grave?", "Signos de asma casi fatal: indican agotamiento ventilatorio y obstrucción crítica del flujo aéreo con riesgo inminente de paro respiratorio."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 64 años con tabaquismo de 35 paquetes-año acude a consulta por disnea al caminar rápido en plano (mMRC 2, CAT 14). Tuvo dos exacerbaciones tratadas con prednisona ambulatoria el último año. Su espirometría posbroncodilatador muestra VEF1/CVF de 0.58 y VEF1 de 54 % del predicho; biometría hemática con eosinófilos de 360 células/µL. ¿Qué clasificación GOLD ABE y qué tratamiento inicial le corresponden?",
                    [
                        "GOLD B; salbutamol a demanda en monoterapia",
                        "GOLD E; triple terapia inhalada (LABA + LAMA + corticoesteroide inhalado) por ser exacerbador con eosinófilos >=300 células/µL",
                        "GOLD A; monoterapia con corticoesteroide inhalado",
                        "GOLD E; únicamente LABA + corticoesteroide inhalado sin LAMA",
                    ],
                    1,
                    "Tener >=2 exacerbaciones moderadas lo ubica en GOLD grupo E independientemente de sus síntomas; la combinación LABA+LAMA es base y los eosinófilos >=300 células/µL respaldan considerar triple terapia desde el inicio.",
                ),
                preg(
                    "Una mujer de 29 años con diagnóstico confirmado de asma presenta síntomas diurnos 3 veces por semana y un despertar nocturno en el último mes. Actualmente usa solo salbutamol a demanda. Según la Vía 1 (Track 1) de GINA 2024/2025, ¿cuál es el manejo más adecuado?",
                    [
                        "Mantener salbutamol solo y añadir teofilina oral",
                        "Iniciar prednisona 20 mg diarios por tiempo indefinido",
                        "Iniciar terapia MART con CI-formoterol en dosis bajas diarias de mantenimiento más rescate a demanda con el mismo inhalador (Paso 3) y verificar técnica inhalatoria",
                        "Iniciar tiotropio en monoterapia sin corticoesteroide inhalado",
                    ],
                    2,
                    "Presenta asma no controlada (síntomas >2/sem y despertar nocturno); en GINA Track 1 paso 3 se indica CI-formoterol en dosis bajas como mantenimiento y rescate (MART), eliminando el SABA aislado.",
                ),
                preg(
                    "Un hombre de 72 años con EPOC conocida llega a urgencias con exacerbación moderada-grave: FR 28/min, sibilancias difusas, esputo abundante pero claro/mucoide y SpO2 85 %. ¿Qué dispositivo y meta de saturación de oxígeno debes prescribir inicialmente?",
                    [
                        "Mascarilla Venturi al 24–28 % (o puntas nasales a 1–2 L/min) titulando para mantener SpO2 estrictamente entre 88 y 92 %",
                        "Mascarilla con reservorio a 15 L/min para asegurar SpO2 de 99–100 %",
                        "No administrar oxígeno bajo ninguna circunstancia en EPOC",
                        "Intubación endotraqueal inmediata antes de probar broncodilatadores y oxígeno titulado",
                    ],
                    0,
                    "En EPOC agudizado el objetivo de oxigenación es 88–92 % para corregir hipoxemia peligrosa sin precipitar hipercapnia por hiperoxia (efecto Haldane y pérdida de vasoconstricción hipóxica).",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes con exacerbación de EPOC cumple criterios de Anthonisen para recibir antibioticoterapia durante 5 días?",
                    [
                        "Paciente con aumento leve de disnea sin cambios en volumen ni color del esputo, sin necesidad de ventilación",
                        "Paciente con tos seca de 24 horas y fiebre de 37.3 °C con SpO2 basal",
                        "Paciente con aumento de disnea y aumento de volumen de esputo transparente, sin ventilación mecánica",
                        "Paciente con aumento de disnea y cambio del esputo a amarillo-verdoso purulento (dos síntomas cardinales incluyendo purulencia)",
                    ],
                    3,
                    "Los criterios de Anthonisen indican antibiótico ante los 3 síntomas cardinales, ante 2 síntomas siempre que uno sea purulencia del esputo, o ante requerimiento de ventilación mecánica.",
                ),
                preg(
                    "Una mujer de 32 años con asma grave acude a urgencias por crisis de 6 horas. Tras tres ciclos de salbutamol más ipratropio nebulizados y 50 mg de prednisona oral, persiste con FR 32/min, uso de esternocleidomastoideos, habla entrecortada y PEF en 30 % del predicho (alerta, sin agotamiento aún). ¿Qué fármaco adyuvante intravenoso ha demostrado reducir hospitalizaciones en este escenario?",
                    [
                        "Aminofilina en bolo rápido de 500 mg",
                        "Sulfato de magnesio 2 gramos IV pasados en 20 minutos en dosis única",
                        "Lorazepam 2 mg IV para reducir la taquipnea por ansiedad",
                        "Ceftriaxona 2 g IV empírica",
                    ],
                    1,
                    "El sulfato de magnesio IV (2 g en 20 min) es el broncodilatador adyuvante de elección en asma grave refractaria a la primera hora de manejo convencional.",
                ),
                preg(
                    "En un paciente de 68 años con exacerbación de EPOC que recibe broncodilatadores, oxígeno titulado y prednisona 40 mg VO, la gasometría a los 30 minutos reporta pH 7.29, PaCO2 62 mmHg, PaO2 64 mmHg y HCO3 29 mEq/L; el paciente está despierto, cooperador y con FR 30/min. ¿Cuál es la intervención prioritaria con mayor evidencia de reducir mortalidad?",
                    [
                        "Iniciar ventilación mecánica no invasiva en modo BiPAP y repetir gasometría en 30–60 minutos",
                        "Administrar bicarbonato de sodio IV para corregir el pH a 7.40",
                        "Aumentar el flujo de oxígeno a 10 L/min para subir la PaO2 a 120 mmHg",
                        "Suspender el esteroide y observar 6 horas sin soporte ventilatorio",
                    ],
                    0,
                    "Con acidosis respiratoria aguda (pH <=7.35 y PaCO2 >=45) en EPOC y paciente cooperador, la VMNI (BiPAP) reduce de manera contundente la necesidad de intubación y la mortalidad hospitalaria.",
                ),
                preg(
                    "Un paciente de 55 años presenta una espirometría basal con VEF1 1.80 L (60 % predicho), CVF 3.20 L y relación VEF1/CVF 0.56. Tras 400 mcg de salbutamol, su VEF1 sube a 2.15 L (+19 % y +350 mL) y su relación VEF1/CVF sube a 0.65. ¿Cómo interpretas correctamente este resultado?",
                    [
                        "Patrón restrictivo puro sin obstrucción",
                        "Espirometría completamente normal por la mejoría de 350 mL",
                        "Patrón obstructivo grave sin respuesta alguna al broncodilatador",
                        "Patrón obstructivo persistente posbroncodilatador (VEF1/CVF <0.70) con respuesta significativa al broncodilatador (>=12 % y >=200 mL)",
                    ],
                    3,
                    "Persiste obstrucción (VEF1/CVF 0.65 <0.70 pos-BD), pero sí cumple el criterio de reversibilidad significativa (+19 % y +350 mL); correlacionar clínicamente con EPOC con componente reversible o asma con remodelación.",
                ),
                preg(
                    "Un paciente con EPOC estable GOLD grupo E recibe LABA+LAMA+CI (triple terapia), tiene eosinófilos en sangre de 60 células/µL y ha sufrido tres neumonías bacterianas en los últimos 18 meses. ¿Qué ajuste terapéutico es el más seguro?",
                    [
                        "Duplicar la dosis del corticoesteroide inhalado",
                        "Añadir prednisona oral diaria como profilaxis",
                        "Retirar el corticoesteroide inhalado y continuar doble broncodilatación LABA+LAMA por eosinófilos <100 células/µL y neumonías recurrentes",
                        "Suspender todos los inhaladores de mantenimiento y dejar solo salbutamol",
                    ],
                    2,
                    "En EPOC con eosinófilos <100 células/µL el beneficio del CI es nulo y su riesgo de neumonía aumenta sustancialmente, por lo que GOLD recomienda desescalar a LABA+LAMA.",
                ),
            ],
            "caso": {
                "titulo": "Exacerbación acidótica de EPOC en urgencias y ajuste GOLD al alta",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en urgencias a un varón de 66 años exfumador (45 paquetes-año) con EPOC conocida, usuario solo de tiotropio diario. Acude por 3 días de aumento de disnea, mayor volumen de esputo y cambio a esputo verdoso purulento. Signos vitales: TA 138/84 mmHg, FC 108/min, FR 30/min, T 37.6 °C, SpO2 83 % aire ambiente; despierto y cooperador, usa músculos accesorios. Gasometría inicial: pH 7.31, PaCO2 59 mmHg, PaO2 50 mmHg, HCO3 29 mEq/L. Radiografía sin consolidación ni neumotórax. ¿Cuál es tu paquete inicial correcto?",
                        "opciones": [
                            {
                                "t": "Oxígeno con mascarilla Venturi titulando a SpO2 88–92 %, nebulizaciones con salbutamol + ipratropio, prednisona 40 mg VO (por 5 días), antibiótico (criterios de Anthonisen) e inicio temprano de BiPAP",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Paquete inicial ejemplar: cubre los cinco pilares basados en evidencia en EPOC exacerbado acidótico (oxígeno titulado 88–92 %, SABA+SAMA, prednisona 40 mg VO × 5 d, antibiótico por los 3 criterios de Anthonisen y BiPAP por pH <=7.35).",
                            },
                            {
                                "t": "Mascarilla con reservorio a 15 L/min para llevar SpO2 a 98 %, metilprednisolona 500 mg IV cada 6 horas y observación sin BiPAP",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Doble error peligroso: la hiperoxia disparará la PaCO2 agravando la acidosis, y omitir BiPAP con pH 7.31 aumenta drásticamente la necesidad de intubación y la mortalidad.",
                            },
                            {
                                "t": "Sulfato de magnesio IV y lorazepam 2 mg IV para aliviar la disnea antes de iniciar broncodilatadores",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Los sedantes están estrictamente contraindicados en la exacerbación hipercápnica de EPOC porque deprimen el centro respiratorio y precipitan paro ventilatorio.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Inicias BiPAP (IPAP 12 cmH2O, EPAP 5 cmH2O, FiO2 titulada para SpO2 90 %) junto con SABA+SAMA, prednisona 40 mg VO y amoxicilina-clavulanato. A los 45 minutos el paciente se ve más cómodo, su frecuencia respiratoria bajó a 22/min, SpO2 90 % y la gasometría de control reporta pH 7.37, PaCO2 51 mmHg y PaO2 62 mmHg. ¿Cuál es el paso correcto a seguir?",
                        "opciones": [
                            {
                                "t": "Intubar de inmediato porque la PaCO2 sigue por arriba de 45 mmHg",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error: muchos pacientes con EPOC avanzada tienen retención basal compensada; la normalización del pH (7.31 -> 7.37) y el descenso de la FR demuestran respuesta excelente a la VMNI.",
                            },
                            {
                                "t": "Continuar sesiones de VMNI con destete progresivo según tolerancia clínica, completar 5 días de prednisona 40 mg VO y 5 días de antibiótico",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Correcto: el éxito temprano de la VMNI se juzga por la mejoría del pH y del trabajo respiratorio; se continúa soporte y se desteta progresivamente manteniendo el curso corto de 5 días.",
                            },
                            {
                                "t": "Extender la prednisona a 14 días en dosis crecientes para asegurar que no regrese la hipercapnia",
                                "ok": False,
                                "ir": "n2",
                                "fb": "El ensayo REDUCE confirmó que 5 días de prednisona 40 mg VO son equivalentes a 14 días con menor toxicidad metabólica e infecciosa.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al cuarto día el paciente ya no requiere VMNI ni oxígeno suplementario (SpO2 92 % aire ambiente) y está listo para el egreso. Revisas su biometría hemática previa a los esteroides: tenía eosinófilos periféricos de 390 células/µL y esta es su hospitalización por exacerbación de EPOC (además tuvo otra moderada hace 5 meses). ¿Qué régimen de mantenimiento GOLD debes prescribir antes del alta?",
                        "opciones": [
                            {
                                "t": "Dejarlo únicamente con salbutamol a demanda y citarlo en 6 meses",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inaceptable: un paciente GOLD grupo E tras hospitalización tiene altísimo riesgo de reingreso y muerte sin terapia controladora adecuada.",
                            },
                            {
                                "t": "Mantener tiotropio solo (monoterapia LAMA) porque ya estaba acostumbrado a ese inhalador",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Insuficiente: tuvo exacerbaciones recurrentes y hospitalización bajo monoterapia LAMA, por lo que requiere escalamiento según GOLD.",
                            },
                            {
                                "t": "Escalar a triple terapia (LABA + LAMA + corticoesteroide inhalado) por ser GOLD grupo E con eosinófilos >=300 células/µL, verificar técnica inhalatoria, indicar vacunas y rehabilitación pulmonar",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Decisión basada en guías GOLD: en grupo E con eosinófilos >=300 células/µL (especialmente tras fracasar monoterapia), la triple terapia reduce significativamente nuevas exacerbaciones y hospitalizaciones.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El paciente egresa con triple terapia inhalada tras demostrar técnica correcta frente al equipo, plan de acción escrito, vacunas actualizadas y cita en consulta externa en 2 semanas, logrando permanecer libre de hospitalizaciones durante el año siguiente.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Derrame pleural
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b3-derrame-pleural",
            "titulo": "Derrame pleural",
            "anio": "R1",
            "bloque": 3,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Criterios de Light, gradiente de albúmina, diferenciación de empiema/TB/maligno y toracocentesis guiada por ultrasonido",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 59 años con neumonía en lóbulo inferior izquierdo desarrolla un derrame pleural moderado; la toracocentesis guiada por ultrasonido obtiene líquido turbio con proteínas 4.8 g/dL, DHL 1,450 U/L, glucosa 38 mg/dL y pH 7.11: ¿qué tipo de derrame es y qué procedimiento urgente requiere además del antibiótico?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El derrame pleural es uno de los síndromes clínicos más frecuentes y didácticos en Medicina Interna porque su estudio bioquímico, citológico y microbiológico permite llegar a diagnósticos precisos que cambian radicalmente la conducta. En el primer año de residencia es indispensable dominar cuatro competencias prácticas: interpretar con rigor los criterios de Light y corregir los falsos exudados inducidos por diuréticos, identificar en minutos un derrame paraneumónico complicado o empiema que exige sonda endopleural, diferenciar etiologías clave en México como la pleuritis tuberculosa, el derrame maligno y el quilotórax, y ejecutar una toracocentesis guiada por ultrasonido con técnica segura libre de complicaciones evitables.",
                "secciones": [
                    {
                        "titulo": "1. Fisiopatología, semiología e imagen inicial del derrame pleural",
                        "rotulos": [
                            "Mecanismos de trasudado frente a exudado",
                            "Síndrome de derrame pleural a la exploración física",
                            "Umbrales de detección en radiografía de tórax",
                            "Superioridad del ultrasonido torácico a pie de cama",
                        ],
                        "puntos": [
                            "En condiciones fisiológicas el espacio pleural aloja apenas 10–20 mL de líquido producido por la pleura parietal y reabsorbido por estomas linfáticos. Un trasudado se produce con pleura sana por desequilibrio de fuerzas de Starling sistémicas (aumento de presión hidrostática en insuficiencia cardiaca o caída de presión oncótica en cirrosis y síndrome nefrótico). Un exudado refleja daño inflamatorio o neoplásico local con mayor permeabilidad capilar pleural u obstrucción del drenaje linfático.",
                            "En la exploración física, un derrame moderado o grande ocasiona disminución de la amplexión y amplexación del hemitórax afectado, abolición de vibraciones vocales a la palpación, matidez hídrica a la percusión (con curva parabólica de Damoiseau) y abolición del murmullo vesicular a la auscultación; en el borde superior del líquido comprimido puede auscultarse egofonía o soplo pleurítico, aunque derrames <300 mL suelen pasar inadvertidos.",
                            "La radiografía de tórax PA en bipedestación requiere alrededor de 200 mL para borrar el ángulo costofrénico lateral, mientras que la proyección lateral detecta líquido desde 50–75 mL obliterando el ángulo posterior. En pacientes encamados con radiografía AP portátil en decúbito supino el líquido se extiende posteriormente como una veladura homogénea difusa sin menisco claro, pudiendo subestimar derrames voluminosos.",
                            "El ultrasonido torácico a pie de cama (POCUS) es el estándar de oro diagnóstico y procedimental: detecta volúmenes desde 20 mL con sensibilidad superior al 95 %, distingue con certeza líquido libre de consolidación parenquimatosa o elevación diafragmática, visualiza septos, tabiques de fibrina y ecogenicidad interna sugestiva de exudado o empiema, y reduce el neumotórax de la toracocentesis a <1 % frente a 5–10 % en punciones a ciegas.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-derrame-toracocentesis",
                            "Anatomía del espacio pleural ocupado por líquido y referencias intercostales seguras para la toracocentesis guiada por ultrasonido.",
                        ),
                    },
                    {
                        "titulo": "2. Criterios de Light y corrección de falsos exudados por diuréticos",
                        "rotulos": [
                            "Tres criterios de Light y su sensibilidad",
                            "La trampa del falso exudado en insuficiencia cardiaca",
                            "Gradiente albúmina y proteínas suero-pleura",
                            "Causas frecuentes de trasudado y pistas bioquímicas",
                        ],
                        "puntos": [
                            "Siempre que efectúes una toracocentesis diagnóstica toma simultáneamente muestra venosa para proteínas totales, albúmina y DHL. Los criterios de Light clasifican el líquido como EXUDADO si cumple AL MENOS UNO de tres parámetros: 1) cociente proteínas pleura/suero >0.5; 2) cociente DHL pleura/suero >0.6; o 3) DHL pleural >2/3 (>0.67) del límite superior normal sérico del laboratorio. Si no cumple ninguno, es trasudado.",
                            "Los criterios de Light ofrecen una altísima sensibilidad (~98 %) para no dejar escapar exudados infecciosos o malignos, pero su especificidad ronda 75–80 %: hasta 20–25 % de los trasudados verdaderos en pacientes con insuficiencia cardiaca o cirrosis que recibieron diuréticos de asa concentran proteínas pleurales al reabsorber agua y salen falsamente clasificados como exudados.",
                            "Ante un supuesto exudado por Light en un paciente con clínica de trasudado bajo diuréticos, calcula el gradiente de albúmina suero-pleura (albúmina sérica menos pleural): un valor >1.2 g/dL (o gradiente de proteínas totales suero-pleura >3.1 g/dL) reclasifica correctamente el líquido como TRASUDADO evitando estudios invasivos innecesarios. Un NT-proBNP sérico o pleural >1,500 pg/mL refuerza fuertemente el origen cardiaco.",
                            "Las causas más frecuentes de trasudado son insuficiencia cardiaca congestiva (primera causa global, bilateral o de predominio derecho), hidrotórax hepático por cirrosis con paso de ascitis por fenestraciones diafragmáticas (predominio derecho en >80 %), síndrome nefrótico, hipoalbuminemia grave, diálisis peritoneal, atelectasia y un trasudado singular con pH ácido: el urinotórax, confirmado por creatinina pleura/suero >1.0.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-pleural",
                            "Algoritmo bioquímico de los criterios de Light y reclasificación mediante gradiente de albúmina suero-pleura >1.2 g/dL.",
                        ),
                        "ejercicio": {
                            "pregunta": "Un paciente con insuficiencia cardiaca crónica en tratamiento con furosemida IV tiene derrame pleural bilateral de predominio derecho. Líquido pleural: proteínas 3.2 g/dL (suero 6.0 g/dL, cociente 0.53), DHL 130 U/L (suero 250 U/L), albúmina pleural 1.6 g/dL (suero 3.3 g/dL). ¿Cómo clasificas este derrame?",
                            "respuesta": "Aunque el cociente de proteínas (0.53) cumple Light para exudado, el paciente usa diuréticos y el gradiente de albúmina suero-pleura es 3.3 − 1.6 = 1.7 g/dL (>1.2 g/dL), lo que lo reclasifica correctamente como un TRASUDADO cardiaco.",
                        },
                    },
                    {
                        "titulo": "3. Derrame paraneumónico simple, complicado y empiema pleural",
                        "rotulos": [
                            "Tres fases evolutivas de la infección pleural",
                            "Paraneumónico simple frente a complicado",
                            "Empiema y manejo con sonda endopleural y antibióticos",
                            "Terapia intrapleural fibrinolítica (MIST2) y cirugía VATS",
                        ],
                        "puntos": [
                            "El derrame paraneumónico acompaña 20–40 % de las neumonías hospitalizadas y evoluciona en tres fases: exudativa (estéril y libre con pH normal), fibrinopurulenta (invasión bacteriana, acumulación neutrofílica, consumo de glucosa, caída del pH, DHL elevada y tabiques de fibrina que loculan el líquido) y organizativa (corteza fibrosa que atrapa el pulmón e impide su reexpansión).",
                            "El derrame paraneumónico simple (líquido claro, pH >=7.20, glucosa >=60 mg/dL, DHL <1,000 U/L, Gram y cultivo negativos, sin septos) se resuelve con antibióticos solos. El paraneumónico complicado se define por pH <7.20 (medido en gasómetro con jeringa heparinizada en anaerobiosis, evitando contaminación con lidocaína ácida), glucosa <60 mg/dL, DHL >1,000 U/L, loculaciones en ultrasonido o Gram/cultivo positivos.",
                            "El empiema se define por la presencia de pus franca macroscópica en el espacio pleural. Tanto el paraneumónico complicado como el empiema exigen drenaje urgente con sonda endopleural (catéter pequeño 10–14 Fr guiado por US con lavados periódicos, igual de eficaz y menos doloroso que calibre grueso) más antibiótico IV con cobertura antianaerobia (ceftriaxona + metronidazol o ampicilina-sulbactam en comunitarios; piperacilina-tazobactam o meropenem + vancomicina en nosocomiales; evitar aminoglucósidos porque se inactivan en pH ácido).",
                            "Si a las 48 horas persisten colecciones locularizadas con fiebre o sepsis pese al tubo pleural permeable, el ensayo MIST2 respalda la administración intrapleural combinada de tPA más DNasa durante tres días para lisar tabiques y disminuir la viscosidad del pus (los fibrinolíticos solos no demostraron beneficio). Ante fracaso del drenaje o pulmón atrapado se indica decorticación por cirugía toracoscópica (VATS).",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-pleural",
                            "Criterios bioquímicos (pH <7.20, glucosa <60 mg/dL) y microbiológicos que separan el derrame paraneumónico simple del complicado y el empiema.",
                        ),
                    },
                    {
                        "titulo": "4. Derrame tuberculoso, derrame maligno, quilotórax y hemotórax",
                        "rotulos": [
                            "Pleuritis tuberculosa: predominio linfocítico y ADA >40 U/L",
                            "Derrame pleural maligno: diagnóstico y paliación",
                            "Quilotórax verdadero frente a seudoquilotórax",
                            "Hemotórax y otros exudados específicos (pancreatitis, AR)",
                        ],
                        "puntos": [
                            "En México, la pleuritis tuberculosa se presenta típicamente como exudado de predominio linfocítico (>50–80 %) con células mesoteliales <5 % en jóvenes o pacientes con fiebre vespertina. Como es una reacción paucibacilar (baciloscopía <10 % y cultivo 20–40 %), una adenosín deaminasa (ADA) >40 U/L tiene altísimo valor diagnóstico en áreas endémicas (recordar falsos positivos en empiema, linfoma y artritis reumatoide); la biopsia pleural cerrada o por toracoscopía eleva el rendimiento por encima del 85 %.",
                            "El derrame pleural maligno (pulmón, mama, linfoma, ovario y gastrointestinal) suele ser grande, unilateral y serohemático; pH <7.30 o glucosa <60 mg/dL predicen menor supervivencia y menor éxito de pleurodesis. La citología pleural es positiva en ~60 % con la primera muestra y ~70–75 % con la segunda. En pacientes sintomáticos se ofrece pleurodesis química con talco o catéter pleural tunelizado permanente (IPC), siendo el catéter tunelizado la elección obligada cuando existe pulmón atrapado.",
                            "Ante un líquido lechoso o blanquecino que NO aclara al centrifugar (diferenciándolo del empiema cuyo sobrenadante sí aclara), solicita triglicéridos y colesterol. El quilotórax verdadero —por lesión del conducto torácico tras cirugía/trauma o por obstrucción neoplásica (linfoma)— se confirma con triglicéridos >110 mg/dL (o quilomicrones si 50–110 mg/dL) y colesterol <200 mg/dL; en cambio, el seudoquilotórax (pleuritis crónica por TB o AR) cursa con colesterol >200 mg/dL, cristales y triglicéridos bajos.",
                            "Claves especiales en guardia: el hemotórax verdadero se confirma cuando el hematocrito del líquido pleural es >=50 % del hematocrito de sangre periférica (exige drenaje de calibre grueso y valoración quirúrgica si el gasto supera 1,500 mL inicial o >200 mL/h); una amilasa pleural muy elevada orienta a pancreatitis aguda/fístula pancreatopleural o perforación esofágica (síndrome de Boerhaave, con pH muy ácido); y una glucosa <30 mg/dL en líquido estéril sugiere pleuritis reumatoide.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-pleural",
                            "Claves diagnósticas diferenciales del exudado: ADA >40 U/L en TB, citología en malignidad, triglicéridos >110 mg/dL en quilotórax y hematocrito >=50 % en hemotórax.",
                        ),
                    },
                    {
                        "titulo": "5. Técnica segura de toracocentesis guiada por ultrasonido",
                        "rotulos": [
                            "Indicaciones y contraindicaciones relativas",
                            "Posicionamiento y marcaje ecográfico en tiempo real",
                            "Punción sobre el borde superior de la costilla inferior",
                            "Límite de evacuación <=1.5 L y edema por reexpansión",
                        ],
                        "puntos": [
                            "Indica toracocentesis diagnóstica en todo derrame pleural nuevo >1–2 cm de causa incierta; la única excepción cotidiana es insuficiencia cardiaca típica con derrame bilateral simétrico sin fiebre ni dolor pleurítico, donde se prueba diurético 48–72 h. Habitualmente es segura con INR <=1.5–2.0 y plaquetas >=50,000/µL, evitando puncionar piel infectada.",
                            "Sienta al paciente al borde de la cama inclinado hacia adelante sobre una mesa acolchada para abrir los espacios intercostales y desplazar las escápulas. Con ultrasonido en tiempo real identifica diafragma, hígado o bazo y un bolsillo libre >=2 cm durante todo el ciclo respiratorio, evitando puncionar por debajo del noveno espacio intercostal en línea medioescapular o axilar posterior.",
                            "Tras consentimiento informado, asepsia y lidocaína local hasta la pleura parietal, avanza la aguja o catéter SIEMPRE rasando el BORDE SUPERIOR DE LA COSTILLA INFERIOR, ya que el paquete vasculonervioso intercostal discurre protegido en el surco subcostal del borde inferior de la costilla superior. Nunca dejes el catéter abierto al aire ambiente durante la inspiración.",
                            "En drenaje terapéutico limita la evacuación a un máximo seguro de <=1.5 litros en una sola sesión (salvo manometría pleural continua manteniendo presión >−20 cmH2O) y detén inmediatamente el procedimiento —aun con menor volumen— si surge tos persistente, opresión torácica retroesternal o mareo vasovagal, advertencias tempranas de edema pulmonar por reexpansión.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-derrame-toracocentesis",
                            "Sitio anatómico seguro de punción sobre el borde superior de la costilla inferior evitando el paquete neurovascular subcostal, con control ecográfico.",
                        ),
                        "ejercicio": {
                            "pregunta": "Durante una toracocentesis terapéutica guiada por ultrasonido llevas extraídos 1,100 mL de un derrame maligno masivo cuando el paciente comienza con tos seca incontrolable y dolor opresivo retroesternal. ¿Debes completar los 1,500 mL o detener el procedimiento?",
                            "respuesta": "Debes detener de inmediato el drenaje y retirar el catéter. Aunque no se hayan alcanzado los 1.5 L, la tos intensa y el dolor retroesternal señalan caída excesiva de la presión intrapleural y riesgo inminente de edema pulmonar por reexpansión.",
                        },
                    },
                    {
                        "titulo": "6. Manejo de muestras pleurales, complicaciones y vigilancia posprocedimiento",
                        "rotulos": [
                            "Batería ordenada de tubos al puncionar",
                            "Cuándo solicitar radiografía de control pospunción",
                            "Detección temprana de neumotórax y hemotórax iatrogénico",
                            "Seguimiento escalonado de exudados sin diagnóstico",
                        ],
                        "puntos": [
                            "Para aprovechar al máximo una sola toracocentesis sin punciones repetidas, prepara tus tubos antes de empezar: jeringa heparinizada en anaerobiosis y hielo para pH en gasómetro; tubo bioquímico para proteínas, DHL, albúmina, glucosa y ADA (o triglicéridos/amilasa según sospecha); tubo con EDTA para conteo celular y diferencial (predominio neutrofílico sugiere proceso agudo como paraneumónico/TEP; linfocítico sugiere TB o malignidad); frascos de hemocultivo aerobio y anaerobio inoculados a pie de cama (duplican el aislamiento); y 50–100 mL en frasco estéril para citología.",
                            "No solicites radiografía de tórax de rutina tras una toracocentesis guiada por ultrasonido simple, sin complicaciones y asintomática, ya que añade costo y radiación sin cambiar conducta. En cambio, está indicada de inmediato si se aspiró aire durante la punción, si hubo múltiples pases, si surgen dolor torácico agudo, disnea o hipoxemia, o si existe sospecha clínica de pulmón atrapado.",
                            "Vigila estrechamente en las primeras horas posprocedimiento las cuatro complicaciones mayores: neumotórax (descartable a pie de cama con ultrasonido verificando deslizamiento pleural), hemotórax por laceración de arteria intercostal (taquicardia, hipotensión y descenso de hemoglobina), reacción vasovagal (bradicardia e hipotensión transitorias) y edema pulmonar por reexpansión (hipoxemia progresiva e infiltrados alveolares unilaterales en el hemitórax drenado).",
                            "En el 15–20 % de los exudados que permanecen sin etiología definida tras la primera punción, evita observar pasivamente: descarta siempre tromboembolia pulmonar mediante angio-TC torácica (causa subdiagnosticada de exudado pequeño con dolor pleurítico), revisa fármacos y enfermedades autoinmunes, repite una segunda citología si sospechas neoplasia y remite a neumología para toracoscopía médica con biopsia pleural bajo visión directa.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-derrame-toracocentesis",
                            "Procesamiento sistematizado del líquido pleural (gasómetro, bioquímica, frascos de hemocultivo y citología) y vigilancia pospunción.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de interpretación del líquido pleural",
                    "columnas": ["Entidad clínica", "Perfil bioquímico / celular clave", "Estudio confirmatorio", "Conducta inicial"],
                    "filas": [
                        ["Trasudado (IC/cirrosis)", "No cumple Light; si usa diuréticos GASP >1.2", "NT-proBNP >1,500 pg/mL", "Diuréticos / tratar causa base"],
                        ["Paraneumónico simple", "Exudado PMN, pH >=7.20, glu >=60, Gram −", "Cultivos negativos, sin septos", "Antibióticos solos"],
                        ["Complicado / Empiema", "pH <7.20, glu <60, DHL >1,000, pus/septos", "Gram/cultivo en frasco hemocultivo", "Sonda endopleural + ATB antianaerobio"],
                        ["TB pleural", "Exudado linfocítico, mesoteliales <5 %", "ADA >40 U/L; biopsia pleural >85 %", "Esquema TAES antifímico"],
                        ["Quilotórax", "Líquido lechoso que no aclara al centrifugar", "Triglicéridos >110 mg/dL", "Dieta TCM/ayuno, octreótido, tratar causa"],
                    ],
                },
                "banderas_rojas": [
                    "Puncionar por debajo del borde inferior de una costilla (lesión directa del paquete vasculonervioso intercostal y riesgo de hemotórax masivo).",
                    "Drenar más de 1.5 litros en una sola toracocentesis o continuar evacuando ante tos intensa u opresión torácica (riesgo de edema pulmonar por reexpansión letal).",
                    "Tratar un derrame paraneumónico con pH <7.20, glucosa <60 mg/dL o pus franca únicamente con antibióticos sin colocar sonda endopleural.",
                    "Confiar en una baciloscopía de líquido pleural negativa para descartar tuberculosis pleural (su sensibilidad es menor al 10 %; requiere ADA y/o biopsia pleural).",
                ],
                "perlas": [
                    "Basta cumplir UN solo criterio de Light (Prot pl/s >0.5, DHL pl/s >0.6 o DHL >2/3 LSN) para clasificar el líquido como exudado.",
                    "Ante un presunto exudado en un paciente con IC o cirrosis bajo diuréticos, calcula el gradiente de albúmina suero-pleura: si es >1.2 g/dL se trata realmente de un trasudado.",
                    "Inocular líquido pleural directamente en frascos de hemocultivo aerobio y anaerobio a pie de cama aumenta drásticamente la detección bacteriológica del empiema.",
                    "Un exudado linfocítico con ADA >40 U/L en un país endémico como México tiene altísimo valor diagnóstico para tuberculosis pleural, salvo empiema, linfoma o artritis reumatoide.",
                    "Guía ecográfica en tiempo real + punción por el borde superior de la costilla inferior + límite <=1.5 L son los tres candados de seguridad de la toracocentesis.",
                ],
            },
            "guion": {
                "entrada": "Un derrame pleural en la placa de tórax nunca es un diagnóstico final; es una pista clínica que exige una pregunta ordenada y una punción segura. Hoy vas a dominar los criterios de Light, cómo descubrir falsos exudados por diuréticos, cuándo colocar una sonda endopleural de urgencia y cómo hacer una toracocentesis sin complicaciones.",
                "puentes": [
                    "Primero revisemos la fisiopatología, el síndrome físico de derrame pleural y por qué el ultrasonido a pie de cama superó a la radiografía simple.",
                    "Ahora analicemos los criterios de Light y la herramienta clave para rescatar trasudados disfrazados por diuréticos: el gradiente de albúmina.",
                    "Pasemos a la urgencia pleural más frecuente del piso: distinguir el derrame paraneumónico simple del complicado y el empiema que exige drenaje.",
                    "Exploremos las otras causas indispensables de exudado en México: tuberculosis pleural con ADA, derrame maligno, quilotórax y hemotórax.",
                    "A continuación veremos paso a paso la técnica segura de toracocentesis guiada por ultrasonido y cómo evitar el edema por reexpansión.",
                    "Cerramos con el envío correcto de las muestras en los frascos adecuados y la vigilancia posterior al procedimiento.",
                ],
                "cierre": "Llévate estas reglas prácticas: usa Light y corrige con gradiente de albúmina >1.2 si el paciente toma diuréticos, drena de inmediato todo paraneumónico con pH menor de 7.20 o pus, pide ADA en exudados linfocíticos y punciona siempre con ultrasonido sobre el borde superior de la costilla inferior sin rebasar 1.5 litros. Vamos al caso.",
            },
            "guias": [
                {"nombre": "Roberts ME et al. — British Thoracic Society (BTS) Guideline for Pleural Disease (Thorax)", "anio": 2023, "url": "https://thorax.bmj.com/content/78/Suppl_3/s1"},
                {"nombre": "Light RW — Clinical Practice: Pleural Effusion (NEJM)", "anio": 2002, "url": "https://www.nejm.org/doi/full/10.1056/NEJMcp010731"},
                {"nombre": "Rahman NM et al. — Intrapleural Use of Tissue Plasminogen Activator and DNase in Pleural Infection (MIST2, NEJM)", "anio": 2011, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1012740"},
            ],
            "tarjetas": [
                card("¿Cuáles son los tres criterios de Light que definen un exudado pleural?", "Cumplir >=1 de: proteínas pleura/suero >0.5, DHL pleura/suero >0.6 o DHL pleural >2/3 del límite superior normal sérico."),
                card("¿Qué fórmula corrige los falsos exudados por Light en pacientes con insuficiencia cardiaca o cirrosis bajo diuréticos?", "El gradiente de albúmina suero-pleura (albúmina sérica menos pleural): si es >1.2 g/dL (o gradiente de proteínas >3.1 g/dL), reclasifica el líquido como trasudado."),
                card("¿Qué parámetros definen un derrame paraneumónico complicado que requiere sonda endopleural?", "pH pleural <7.20 (en gasómetro), glucosa <60 mg/dL, DHL >1,000 U/L, loculaciones/septos en ultrasonido o Gram/cultivo positivo."),
                card("¿Cuál es la definición de empiema pleural y qué antibióticos deben evitarse?", "Presencia de pus franca en el espacio pleural; requiere sonda endopleural + antibiótico IV con cobertura antianaerobia, evitando aminoglucósidos porque se inactivan en pH ácido."),
                card("¿Qué combinación intrapleural demostró el ensayo MIST2 para derrames pleurales infectados loculados que no drenan bien?", "tPA (activador tisular del plasminógeno) combinado con DNasa intrapleural por 3 días (los fibrinolíticos solos no mejoran desenlaces)."),
                card("¿Qué perfil pleural orienta fuertemente a tuberculosis pleural en México?", "Exudado de predominio linfocítico (>50–80 %), células mesoteliales <5 % y adenosín deaminasa (ADA) >40 U/L."),
                card("¿Qué tres patologías pueden causar un falso positivo de ADA >40 U/L además de la tuberculosis pleural?", "Empiema bacteriano, linfoma pleural y pleuritis por artritis reumatoide."),
                card("¿Cómo se distingue en laboratorio un quilotórax verdadero de un seudoquilotórax?", "Quilotórax: triglicéridos >110 mg/dL (o quilomicrones) y colesterol <200 mg/dL. Seudoquilotórax: colesterol >200 mg/dL con cristales de colesterol y triglicéridos bajos."),
                card("¿Qué criterio de laboratorio confirma un hemotórax verdadero en un derrame hemático?", "Hematocrito del líquido pleural mayor o igual al 50 % del hematocrito de sangre periférica."),
                card("¿Por qué borde costal debe avanzar siempre la aguja en una toracocentesis?", "Por el borde SUPERIOR de la costilla INFERIOR, para evitar el paquete vasculonervioso intercostal que corre en el surco subcostal del borde inferior de la costilla superior."),
                card("¿Cuál es el volumen máximo recomendado a evacuar en una sola toracocentesis y qué complicación previene?", "Máximo 1.5 litros (deteniendo antes si aparece tos intensa u opresión retroesternal) para prevenir el edema pulmonar por reexpansión."),
                card("¿Cuál es el manejo paliativo de elección en un derrame pleural maligno sintomático cuando existe pulmón atrapado?", "Colocación de un catéter pleural tunelizado permanente (IPC), ya que la pleurodesis química con talco fracasa si las hojas pleurales no pueden adosarse."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 68 años con insuficiencia cardiaca con FEVI reducida recibe furosemida IV desde hace 4 días y persiste con derrame derecho moderado. Suero: proteínas 6.4 g/dL, albúmina 3.5 g/dL, DHL 210 U/L (LSN 220). Líquido pleural: proteínas 3.4 g/dL, albúmina 1.9 g/dL, DHL 115 U/L. ¿Cuál es la interpretación correcta?",
                    [
                        "Exudado confirmado por Light que obliga a biopsia pleural urgente",
                        "Empiema pleural incipiente",
                        "Falso exudado por diuréticos; el gradiente de albúmina suero-pleura es 1.6 g/dL (>1.2 g/dL), por lo que corresponde a un trasudado",
                        "Quilotórax secundario a insuficiencia cardiaca",
                    ],
                    2,
                    "El cociente de proteínas es 0.53 (>0.5), dando un falso exudado de Light por concentración diurética; el gradiente albúmina suero-pleura de 1.6 g/dL (>1.2) lo reclasifica correctamente como trasudado.",
                ),
                preg(
                    "Un paciente de 52 años hospitalizado por neumonía adquirida en la comunidad presenta derrame pleural izquierdo de 4 cm. La toracocentesis obtiene líquido turbio con pH 7.14, glucosa 42 mg/dL, DHL 1,380 U/L y 90 % neutrófilos (Gram pendiente). ¿Cuál es la conducta inmediata obligatoria?",
                    [
                        "Colocar sonda endopleural guiada por ultrasonido (10–14 Fr) y asegurar antibiótico IV con cobertura antianaerobia",
                        "Observar 5 días solo con antibiótico oral porque aún no sale el cultivo",
                        "Administrar gentamicina intrapleural en monoterapia",
                        "Dar de alta con ibuprofeno porque no se vio pus franca",
                    ],
                    0,
                    "Cumple criterios claros de derrame paraneumónico complicado (pH <7.20, glucosa <60, DHL >1,000), lo que exige drenaje endopleural oportuno además del esquema antibiótico adecuado.",
                ),
                preg(
                    "Un joven de 27 años residente de la Ciudad de México consulta por 3 semanas de fiebre vespertina, sudoración nocturna y dolor pleurítico derecho. La toracocentesis muestra exudado claro con 86 % linfocitos, mesoteliales 2 %, glucosa 72 mg/dL, baciloscopía negativa y ADA de 68 U/L. ¿Cuál es el diagnóstico más probable?",
                    [
                        "Derrame paraneumónico simple por neumococo",
                        "Pleuritis tuberculosa",
                        "Hidrotórax hepático",
                        "Quilotórax traumático",
                    ],
                    1,
                    "En México, un exudado de predominio linfocítico con células mesoteliales bajas y ADA >40 U/L tiene muy alta especificidad para tuberculosis pleural pese a baciloscopía negativa.",
                ),
                preg(
                    "Un paciente de 61 años con linfoma mediastinal presenta derrame pleural izquierdo de aspecto blanco lechoso que permanece turbio tras centrifugación. El laboratorio reporta triglicéridos pleurales de 340 mg/dL y colesterol de 110 mg/dL. ¿Qué diagnóstico confirmas?",
                    [
                        "Empiema anaerobio",
                        "Seudoquilotórax crónico",
                        "Hemotórax antiguo",
                        "Quilotórax verdadero por obstrucción o ruptura del conducto torácico",
                    ],
                    3,
                    "Líquido lechoso que no aclara al centrifugar con triglicéridos >110 mg/dL y colesterol <200 mg/dL es diagnóstico de quilotórax verdadero; el linfoma es su principal causa no traumática.",
                ),
                preg(
                    "Al realizar una toracocentesis guiada por ultrasonido en el séptimo espacio intercostal línea medioescapular derecha, ¿por qué punto anatómico exacto debe ingresar la aguja para evitar lesionar la arteria intercostal?",
                    [
                        "Inmediatamente por el borde inferior de la séptima costilla",
                        "Directamente por el borde superior de la octava costilla (borde superior de la costilla inferior)",
                        "Exactamente a la mitad entre dos costillas sin palpar borde óseo",
                        "A través del undécimo espacio intercostal para llegar al punto más bajo",
                    ],
                    1,
                    "El paquete vasculonervioso intercostal discurre en el surco subcostal del borde inferior de la costilla superior; entrar sobre el borde superior de la costilla inferior protege dichos vasos.",
                ),
                preg(
                    "Durante una toracocentesis evacuadora de un derrame maligno derecho llevas 1,400 mL drenados cuando el paciente refiere tos persistente y opresión torácica retroesternal. ¿Qué complicación estás evitando al suspender inmediatamente la extracción?",
                    [
                        "Edema pulmonar por reexpansión",
                        "Tromboembolia pulmonar masiva inmediata",
                        "Pericarditis constrictiva aguda",
                        "Hipocalcemia por citrato",
                    ],
                    0,
                    "La tos intensa y la opresión torácica durante el drenaje pleural indican presión intrapleural muy negativa y anuncian edema pulmonar por reexpansión; detener el drenaje y nunca superar 1.5 L previene esta complicación.",
                ),
                preg(
                    "Una paciente de 63 años con cáncer de mama metastásico presenta derrame pleural maligno recurrente con disnea invalidante; tras la evacuación, la radiografía muestra que el pulmón izquierdo no logra reexpandir por corteza tumoral visceral ('pulmón atrapado'). ¿Cuál es la estrategia paliativa de elección?",
                    [
                        "Pleurodesis con talco por tubo torácico",
                        "Toracocentesis repetidas cada tercer día de manera indefinida",
                        "Colocación de catéter pleural tunelizado permanente (IPC) para drenaje ambulatorio intermitente",
                        "Antibioticoterapia intravenosa por 14 días",
                    ],
                    2,
                    "En presencia de pulmón atrapado la pleurodesis fracasa porque las pleuras parietal y visceral no hacen contacto; el catéter pleural tunelizado es el tratamiento paliativo estándar.",
                ),
                preg(
                    "¿Cuál de las siguientes prácticas aumenta de forma comprobada el rendimiento microbiológico del cultivo en una sospecha de infección pleural y preserva la exactitud del pH?",
                    [
                        "Guardar el líquido en tubo seco a temperatura ambiente durante 6 horas",
                        "Lavar la jeringa con lidocaína antes de medir el pH pleural",
                        "Realizar solo tinción de Gram sin cultivos",
                        "Inocular líquido pleural en frascos de hemocultivo aerobio/anaerobio a pie de cama y medir el pH en jeringa heparinizada en anaerobiosis en gasómetro",
                    ],
                    3,
                    "Los frascos de hemocultivo incrementan sensiblemente el aislamiento bacteriano, mientras que el gasómetro con jeringa heparinizada sin aire ni lidocaína asegura un pH fiable.",
                ),
            ],
            "caso": {
                "titulo": "Derrame pleural febril loculado que evoluciona a empiema",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un hombre de 56 años con alcoholismo crónico ingresa por 7 días de fiebre, tos productiva y dolor pleurítico izquierdo. En la radiografía hay borramiento de todo el tercio inferior del hemitórax izquierdo y el ultrasonido a pie de cama confirma un derrame de 5 cm con ecos internos móviles. El paciente tiene TA 116/72 mmHg, FC 104/min, FR 24/min, SpO2 92 % con aire ambiente y plaquetas 210,000/µL. ¿Cuál es la técnica correcta para su toracocentesis diagnóstica inicial?",
                        "opciones": [
                            {
                                "t": "Diferir la toracocentesis 5 días mientras pruebas si el antibiótico oral resuelve el derrame",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Retrasar la toracocentesis en un derrame paraneumónico >1–2 cm con fiebre y ecos internos retrasa el diagnóstico de empiema y aumenta mortalidad y estancia.",
                            },
                            {
                                "t": "Realizar toracocentesis guiada por ultrasonido ingresando sobre el borde superior de la costilla inferior, enviando pH en jeringa heparinizada, bioquímica simultánea con suero y cultivos en frascos de hemocultivo",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Técnica de libro: guía ecográfica en tiempo real, acceso seguro sobre el borde superior de la costilla inferior y recolección óptima de muestras para Light, pH en gasómetro y microbiología.",
                            },
                            {
                                "t": "Puncionar a ciegas por el borde inferior de la costilla superior para asegurar llegar al bolsillo más profundo",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Alto riesgo de laceración de la arteria intercostal y hemotórax iatrogénico: el borde inferior costal aloja el paquete vasculonervioso.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Obtienes líquido turbio fétido con proteínas 5.1 g/dL (suero 6.6 g/dL), DHL 2,180 U/L (suero 260 U/L), glucosa 24 mg/dL, pH 7.06 y 92 % de neutrófilos; el Gram muestra cocos Gram positivos en cadenas y bacilos polimorfos. ¿Cuál es la conducta terapéutica obligatoria en las siguientes horas?",
                        "opciones": [
                            {
                                "t": "Colocar sonda endopleural (12–14 Fr guiada por ultrasonido) e iniciar antibiótico IV con cobertura antianaerobia (ceftriaxona más metronidazol o ampicilina-sulbactam)",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Exacto: el líquido cumple criterios indiscutibles de derrame paraneumónico complicado/empiema (pH <7.20, glucosa <60, DHL >1,000, Gram positivo y olor fétido típico de anaerobios); requiere drenaje inmediato y antibiótico con cobertura anaerobia.",
                            },
                            {
                                "t": "Administrar amikacina IV sola porque el paciente tiene fiebre alta",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error: omites el drenaje pleural obligatorio y además los aminoglucósidos se inactivan en el pH ácido del empiema y no cubren anaerobios.",
                            },
                            {
                                "t": "Iniciar esquema antifímico TAES empírico solo porque el exudado tiene proteínas altas",
                                "ok": False,
                                "ir": "n2",
                                "fb": "El cuadro es agudo con 92 % de neutrófilos, olor fétido y bacterias en el Gram (infección piógena anaerobia/estreptocócica), no una pleuritis tuberculosa linfocítica.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Se coloca la sonda endopleural de 14 Fr con drenaje inicial de 900 mL de pus. Sin embargo, a las 48 horas el gasto cae casi a cero mientras el paciente sigue febril (38.4 °C) y la TC torácica muestra múltiples colecciones pleurales tabicadas residuales con el catéter permeable y bien posicionado. ¿Cuál es la intervención basada en evidencia indicada ahora?",
                        "opciones": [
                            {
                                "t": "Retirar la sonda endopleural porque dejó de drenar y continuar solo con antibiótico",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error grave: el drenaje se detuvo por tabiques de fibrina, no porque se haya curado; dejar empiema loculado perpetúa la sepsis y causa pulmón atrapado.",
                            },
                            {
                                "t": "Instilar únicamente solución salina fría sin fibrinolíticos ni valoración quirúrgica",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Los lavados simples con salina no logran romper los septos gruesos de fibrina ni licuar el ADN purulento.",
                            },
                            {
                                "t": "Iniciar terapia intrapleural combinada con tPA más DNasa (protocolo MIST2) o coordinar desbridamiento temprano por cirugía toracoscópica (VATS)",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente resolución: la combinación intrapleural de tPA + DNasa rompe tabiques y reduce viscosidad mejorando el drenaje y evitando cirugía en muchos casos, y VATS es la alternativa definitiva si fracasa.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras tres días de terapia intrapleural con tPA y DNasa se evacuan 1,100 mL adicionales de líquido purulento, desaparece la fiebre y el pulmón izquierdo reexpande por completo. La sonda se retira al sexto día y el paciente completa antibióticos dirigidos sin secuelas fibrothorácicas.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Insuficiencia respiratoria aguda y oxigenoterapia
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b3-insuficiencia-respiratoria",
            "titulo": "Insuficiencia respiratoria aguda y oxigenoterapia",
            "anio": "R1",
            "bloque": 3,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Clasificación tipo I y II, gradiente alveolo-arterial (A-a), dispositivos de bajo y alto flujo (CNAF) e inicio práctico de VMNI",
            "minutos": 18,
            "preguntaInicial": "Un hombre de 62 años con edema agudo pulmonar hipertensivo ingresa con SpO2 82 %, FR 34/min, TA 190/110 mmHg, PaO2 48 mmHg y PaCO2 34 mmHg (pH 7.46) pese a mascarilla con reservorio: ¿qué tipo de insuficiencia respiratoria presenta, qué mecanismo fisiopatológico explica la hipoxemia refractaria y qué modalidad de soporte no invasivo mejora simultáneamente oxigenación y hemodinámica?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La insuficiencia respiratoria aguda es la emergencia fisiológica más frecuente en la guardia de Medicina Interna y exige pensar con precisión en minutos mientras se sostiene la vida del enfermo. Un residente de primer año no puede limitarse a 'subir los litros de oxígeno': debe clasificar de inmediato si el problema es de oxigenación (tipo I) o de ventilación (tipo II), usar el gradiente alveolo-arterial para distinguir hipoventilación pura de desequilibrio V/Q o cortocircuito, seleccionar con fundamento el dispositivo exacto entre bajo flujo, Venturi o cánula nasal de alto flujo, y programar con seguridad CPAP o BiPAP reconociendo a tiempo los signos de falla que obligan a intubar.",
                "secciones": [
                    {
                        "titulo": "1. Definición gasométrica y clasificación fisiopatológica (Tipo I vs Tipo II)",
                        "rotulos": [
                            "Criterios gasométricos y ajuste por altitud en México",
                            "Insuficiencia respiratoria tipo I (hipoxémica)",
                            "Insuficiencia respiratoria tipo II (hipercápnica)",
                            "Tipos III y IV y lectura rápida del pH en la guardia",
                        ],
                        "puntos": [
                            "La insuficiencia respiratoria aguda se define gasométricamente como la incapacidad del aparato respiratorio para sostener el intercambio gaseoso, manifestada a nivel del mar en aire ambiente por PaO2 <60 mmHg (SpO2 <90 % en la pendiente empinada de la curva de disociación de la oxihemoglobina) y/o PaCO2 >45–50 mmHg con acidemia (pH <7.35). En ciudades de altitud como la Ciudad de México (2,240 msnm, presión barométrica ~585 mmHg), la PaO2 basal sana es ~65–72 mmHg y la PaCO2 normal ronda 30–34 mmHg, ajuste indispensable al interpretar gasometrías en México.",
                            "La insuficiencia respiratoria tipo I (hipoxémica o falla parenquimatosa/intercambio) presenta PaO2 <60 mmHg con PaCO2 normal o disminuida por hiperventilación compensatoria secundaria al estímulo hipóxico. Sus causas más frecuentes en hospitalización son neumonía extensa, edema agudo pulmonar cardiogénico, síndrome de dificultad respiratoria aguda (SDRA), tromboembolia pulmonar, hemorragia alveolar, atelectasia y exacerbación de enfermedad pulmonar intersticial.",
                            "La insuficiencia respiratoria tipo II (hipercápnica o falla de bomba ventilatoria) cursa con PaCO2 >45–50 mmHg y acidosis respiratoria aguda (pH <7.35), acompañándose habitualmente de hipoxemia al respirar aire ambiente. Se produce por depresión del sistema nervioso central (sobredosis de opioides o benzodiacepinas, EVC de tallo), enfermedades neuromusculares (Guillain-Barré, crisis miasténica), fatiga muscular en exacerbación de EPOC o asma grave y síndrome de hipoventilación por obesidad.",
                            "Se reconocen además el tipo III (atelectasias perioperatorias por dolor y caída de la capacidad residual funcional) y el tipo IV (choque con consumo excesivo de oxígeno por los músculos respiratorios). Al interpretar una hipercapnia, revisa siempre pH y bicarbonato: un pH <7.35 con bicarbonato normal indica hipercapnia AGUDA urgente, mientras un pH cercano a 7.38 con bicarbonato >30 mEq/L señala retención CRÓNICA compensada.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-insuf-resp",
                            "Clasificación gasométrica de la insuficiencia respiratoria aguda (tipo I hipoxémica frente a tipo II hipercápnica) y lectura de compensación.",
                        ),
                    },
                    {
                        "titulo": "2. Los cinco mecanismos de hipoxemia y el gradiente alveolo-arterial (A-a)",
                        "rotulos": [
                            "Ecuación del gas alveolar y gradiente A-a normal",
                            "Mecanismos con A-a normal: PIO2 baja e hipoventilación",
                            "Mecanismos con A-a elevado: V/Q y difusión",
                            "Cortocircuito (shunt) e índice PaO2/FiO2 (Kirby)",
                        ],
                        "puntos": [
                            "El gradiente alveolo-arterial de oxígeno, P(A-a)O2 = PAO2 − PaO2, ubica con precisión el origen fisiológico de la hipoxemia. La PAO2 se calcula con la ecuación del gas alveolar: PAO2 = FiO2 × (PB − 47) − (PaCO2 / 0.8), donde PB es 760 mmHg a nivel del mar (585 mmHg en Ciudad de México) y 47 mmHg la presión de vapor de agua. El gradiente A-a normal esperado aumenta con la edad y es menor de (Edad / 4) + 4 mmHg.",
                            "Un gradiente A-a NORMAL demuestra que el parénquima pulmonar está sano y limita la hipoxemia a dos mecanismos: 1) disminución de la PIO2 (grandes altitudes o mezcla hipóxica) y 2) hipoventilación alveolar pura (intoxicación por opioides, benzodiacepinas o debilidad neuromuscular), donde el CO2 acumulado desplaza al oxígeno intraalveolar. Aunque el oxígeno suplementario sube fácilmente la SpO2, puede enmascarar una hipercapnia letal si no restauras la ventilación.",
                            "Un gradiente A-a ELEVADO señala daño parenquimatoso o vascular pulmonar por tres mecanismos: el desequilibrio ventilación/perfusión (V/Q) es la causa más frecuente en hospitalización (EPOC, asma, tromboembolia pulmonar, neumonía leve) y se distingue porque RESPONDE muy bien al oxígeno suplementario; y la alteración de la difusión (fibrosis pulmonar o EPID) empeora notoriamente al ejercicio al acortarse el tiempo de tránsito capilar, pero también corrige con oxígeno.",
                            "El quinto mecanismo —y el más grave en urgencias— es el cortocircuito derecha-izquierda (SHUNT), donde alvéolos perfundidos tienen ventilación cero (consolidación lobar densa, SDRA severo, edema pulmonar masivo, atelectasia completa o fístula AV). Su sello es la hipoxemia REFRACTARIA incluso a FiO2 del 100 %, por lo que exige reclutamiento alveolar con PEEP/CPAP o posición prono. Cuantifica la gravedad con el índice de Kirby (PaO2/FiO2: normal >400, leve <300, moderada <200 y grave <100 mmHg).",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-neumonia-alveolo",
                            "Unidad alveolocapilar ocupada por exudado o líquido: mecanismo del cortocircuito (shunt) con gradiente A-a elevado y refractariedad al oxígeno simple.",
                        ),
                        "ejercicio": {
                            "pregunta": "Una mujer de 32 años ingresa obnubilada tras sobredosis de opioides con FR 6/min en aire ambiente (nivel del mar, PIO2 150 mmHg). Gasometría: pH 7.22, PaCO2 64 mmHg, PaO2 58 mmHg. Calcula su PAO2 y gradiente A-a y explica qué mecanismo causa su hipoxemia.",
                            "respuesta": "PAO2 = 150 − (64 / 0.8) = 150 − 80 = 70 mmHg. Gradiente A-a = 70 − 58 = 12 mmHg (normal para 32 años: límite <12 mmHg). Se trata de hipoventilación alveolar pura (pulmón sano) que requiere revertir con naloxona y soporte ventilatorio, no solo puntas nasales.",
                        },
                    },
                    {
                        "titulo": "3. Metas de oxigenoterapia y dispositivos de bajo flujo",
                        "rotulos": [
                            "El oxígeno como fármaco y sus metas de SpO2",
                            "Puntas nasales (cánula nasal convencional)",
                            "Mascarilla facial simple y riesgo de reinhalación",
                            "Mascarilla con bolsa reservorio no reinhalante",
                        ],
                        "puntos": [
                            "Prescribe el oxígeno como un medicamento especificando dispositivo, flujo y rango objetivo. Las guías BTS establecen SpO2 94–98 % para la mayoría de los pacientes agudos sin riesgo de retención de CO2 (neumonía, sepsis, EAP), y 88–92 % en EPOC, síndrome de hipoventilación por obesidad, cifoescoliosis o enfermedades neuromusculares. Evitar hiperoxia sostenida previene vasoconstricción coronaria/cerebral y atelectasias por absorción.",
                            "Los dispositivos de bajo flujo suministran menos flujo que la demanda inspiratoria pico del paciente disneico (>30–60 L/min), mezclándose con aire ambiental y dando una FiO2 variable. Las puntas nasales convencionales operan entre 1 y 6 L/min (FiO2 aproximada 24–44 %, sumando ~3–4 % por cada L/min); rebasar 6 L/min no aumenta proporcionalmente la FiO2 y causa sequedad nasal dolorosa y epistaxis.",
                            "La mascarilla facial simple se utiliza con flujos de 5 a 10 L/min, proporcionando una FiO2 aproximada de 40 a 60 %. Regla absoluta de seguridad en piso: NUNCA utilizarla con flujos menores de 5 L/min, porque un flujo demasiado bajo no logra lavar el CO2 espirado atrapado dentro de la máscara y genera reinhalación progresiva.",
                            "La mascarilla con bolsa reservorio de no reinhalación opera entre 10 y 15 L/min (FiO2 ~60–90 % según sellado facial y esfuerzo inspiratorio). Infla siempre la bolsa antes de colocarla comprobando que nunca se colapse al inspirar; sirve como puente rápido en hipoxemia severa o intoxicación por monóxido de carbono, pero jamás en EPOC estable.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-insuf-resp",
                            "Comparativa práctica de dispositivos de oxigenoterapia de bajo flujo frente a alto flujo (Venturi y CNAF) con rangos de flujo y FiO2.",
                        ),
                    },
                    {
                        "titulo": "4. Dispositivos de alto flujo: mascarilla Venturi y cánula nasal de alto flujo (CNAF)",
                        "rotulos": [
                            "Mascarilla Venturi y precisión de FiO2 en EPOC",
                            "Principios y efectos fisiológicos de la CNAF",
                            "Indicaciones clave de CNAF en insuficiencia tipo I",
                            "Monitoreo estricto con el índice ROX",
                        ],
                        "puntos": [
                            "Los dispositivos de alto flujo aportan un flujo total igual o superior al pico inspiratorio del paciente, garantizando una FiO2 fija e independiente de la taquipnea. La mascarilla Venturi emplea el principio de Bernoulli con adaptadores codificados por color que entregan FiO2 exacta (24 %, 28 %, 31 %, 35 %, 40 % o 50 %), siendo ideal en EPOC para titular con precisión sin rebasar 88–92 %.",
                            "La cánula nasal de alto flujo (CNAF o HFNC) suministra mezcla aire-oxígeno calentada a 37 °C y humidificada al 100 % hasta 60 L/min con FiO2 precisa de 21 a 100 %. Ofrece cuatro ventajas fisiológicas directas: FiO2 estable sin dilución ambiental, lavado continuo del espacio muerto anatómico nasofaríngeo (reduce CO2 y frecuencia respiratoria), generación de PEEP bajo (~2–5 cmH2O con la boca cerrada) que ayuda al reclutamiento alveolar y excelente tolerancia y aclaramiento mucociliar.",
                            "Con base en el ensayo FLORALI, la CNAF es primera línea en insuficiencia respiratoria aguda hipoxémica de novo (neumonía grave, neumonía viral, hipoxemia posoperatoria o prevención de falla posextubación), disminuyendo intubación y mortalidad cuando la relación PaO2/FiO2 es menor de 200. En exacerbación de EPOC con acidosis respiratoria franca (pH <=7.35), la VMNI (BiPAP) sigue siendo superior.",
                            "Para evitar retrasar una intubación necesaria por la buena comodidad de la CNAF, vigila de forma seriada el índice ROX = (SpO2 / FiO2) / frecuencia respiratoria (con FiO2 en decimal, ej. 0.60). Un índice ROX >=4.88 predice éxito; por el contrario, ROX <2.85 a las 2 horas, <3.47 a las 6 horas o <3.85 a las 12 horas identifica alto riesgo de falla y exige preparar intubación endotraqueal.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-insuf-resp",
                            "Efectos fisiológicos de la cánula nasal de alto flujo (lavado de espacio muerto, PEEP bajo, FiO2 fija) y seguimiento mediante el índice ROX.",
                        ),
                    },
                    {
                        "titulo": "5. Introducción práctica a la ventilación mecánica no invasiva (CPAP vs BiPAP)",
                        "rotulos": [
                            "CPAP en edema agudo pulmonar cardiogénico",
                            "BiPAP (presión de soporte binivel) en EPOC hipercápnico",
                            "Programación inicial segura para el R1",
                            "Contraindicaciones absolutas de la VMNI",
                        ],
                        "puntos": [
                            "La VMNI brinda soporte ventilatorio con presión positiva mediante mascarilla oronasal sin invadir la tráquea. La CPAP mantiene una presión única constante (5–10 cmH2O) durante todo el ciclo y es la modalidad ideal en el edema agudo pulmonar cardiogénico (EAP) porque recluta alvéolos inundados, disminuye el retorno venoso (precarga) y reduce la presión transmural del ventrículo izquierdo (poscarga).",
                            "La BiPAP combina presión inspiratoria (IPAP) y presión espiratoria (EPAP); la diferencia IPAP − EPAP constituye la presión de soporte que incrementa el volumen corriente y lava eficazmente el CO2, mientras la EPAP recluta alvéolos y contrarresta la auto-PEEP. Por ello es primera línea en la exacerbación de EPOC con acidosis respiratoria (pH 7.25–7.35, PaCO2 >=45 mmHg) y en el síndrome de hipoventilación por obesidad.",
                            "Programación inicial segura en BiPAP para el R1: mascarilla oronasal bien sellada sin fugas hacia los ojos (debe caber un dedo bajo el arnés), IPAP 10–12 cmH2O, EPAP 4–5 cmH2O (presión de soporte inicial de 6–8 cmH2O), frecuencia de respaldo 12–14/min y FiO2 titulada a meta. Sube IPAP de 2 en 2 cmH2O (hasta 16–20) para lavar más CO2 y sube EPAP si persiste hipoxemia o auto-PEEP.",
                            "Descarta siempre contraindicaciones absolutas de VMNI: paro cardiorrespiratorio, coma o incapacidad de proteger la vía aérea (única excepción relativa: encefalopatía hipercápnica pura en EPOC vigilada en UCI), secreciones copiosas inmanejables, vómito o hemorragia digestiva alta activa (alto riesgo de aspiración), choque refractario, trauma/cirugía facial o esofágica reciente y neumotórax no drenado.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-asma-epoc-via",
                            "Acción de la EPAP contra la auto-PEEP y de la presión de soporte (IPAP-EPAP) en la falla respiratoria hipercápnica por EPOC.",
                        ),
                        "ejercicio": {
                            "pregunta": "Llega a urgencias un hombre de 70 años con cardiopatía hipertensiva en edema agudo pulmonar agudo (TA 188/106 mmHg, crepitantes hasta ápices, SpO2 84 % con reservorio, alerta y cooperador, sin vómito). ¿Qué modalidad de soporte no invasivo eliges y por qué mejora su gasto cardiaco?",
                            "respuesta": "CPAP (5–10 cmH2O) o BiPAP junto con vasodilatador IV y diurético. La presión intratorácica positiva recluta los alvéolos inundados, disminuye la precarga venosa y reduce la poscarga del ventrículo izquierdo, mejorando de forma rápida la oxigenación y el trabajo cardiaco.",
                        },
                    },
                    {
                        "titulo": "6. Monitoreo de respuesta, signos de falla y decisión oportuna de intubación",
                        "rotulos": [
                            "La regla de oro de la reevaluación a 30–60 minutos",
                            "Signos clínicos y gasométricos de falla de VMNI",
                            "Por qué retrasar la intubación aumenta mortalidad",
                            "Criterios universales de intubación endotraqueal",
                        ],
                        "puntos": [
                            "Reevalúa SIEMPRE clínica y gasometría a los 30–60 minutos de iniciar VMNI. El éxito se demuestra por caída de la frecuencia respiratoria, desaparición del tiraje o respiración paradójica, mejor alerta y ascenso del pH con descenso de PaCO2 o mejora de PaO2/FiO2.",
                            "Signos de falla temprana: pH sin mejoría o <7.25 persistente, PaCO2 en ascenso, FR sostenida >30–35/min con agotamiento, asincronía severa, deterioro neurológico (caída de Glasgow), vómito, secreciones inmanejables o inestabilidad hemodinámica nueva.",
                            "Retrasar la intubación cuando la VMNI o la CNAF fracasan aumenta marcadamente la mortalidad por lesión pulmonar autoinfligida (P-SILI), fatiga diafragmática y paro hipóxico durante una inducción de emergencia.",
                            "Indica intubación endotraqueal inmediata ante: incapacidad para proteger la vía aérea (Glasgow <=8 sin reversión pronta), hipoxemia refractaria pese a CNAF/VMNI, acidosis respiratoria progresiva con agotamiento, choque grave que requiere descarga respiratoria o paro inminente.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-insuf-resp",
                            "Ventana de vigilancia de 30–60 minutos en VMNI/CNAF y criterios clínicos y gasométricos para transición oportuna a intubación endotraqueal.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: mecanismos de hipoxemia y escalera de oxigenoterapia",
                    "columnas": ["Mecanismo / Dispositivo", "Gradiente A-a / FiO2", "Respuesta a O2 / Flujo", "Escenario clínico típico"],
                    "filas": [
                        ["Hipoventilación pura", "A-a normal", "Corrige O2 (pero CO2 sigue alto)", "Sobredosis opioides, neuromuscular"],
                        ["Desequilibrio V/Q", "A-a elevado", "SÍ corrige bien con O2", "EPOC, asma, TEP, neumonía leve"],
                        ["Cortocircuito (Shunt)", "A-a muy elevado", "Refractario a O2 (exige PEEP)", "SDRA, consolidación densa, EAP masivo"],
                        ["Venturi / CNAF (alto flujo)", "FiO2 fija (24–50 % / 21–100 %)", "Alto flujo (CNAF hasta 60 L/min)", "Venturi en EPOC; CNAF en falla tipo I"],
                        ["VMNI (CPAP / BiPAP)", "Presión positiva no invasiva", "Reevaluar pH y clínica 30–60 min", "CPAP en EAP; BiPAP en EPOC acidótico"],
                    ],
                },
                "banderas_rojas": [
                    "Utilizar una mascarilla facial simple con flujo menor de 5 L/min: provoca reinhalación de CO2 dentro de la máscara y empeora la hipercapnia.",
                    "Colocar mascarilla de VMNI en un paciente con vómito activo, hemorragia digestiva alta o incapacidad para proteger la vía aérea: altísimo riesgo de broncoaspiración fatal.",
                    "Mantener a un paciente en CNAF con índice ROX <3.85 o en BiPAP sin mejoría del pH a los 60 minutos: retrasar la intubación incrementa drásticamente la mortalidad.",
                    "Confiar en una saturación de 97 % con oxígeno suplementario en un paciente intoxicado por opioides: la hipoxemia se oculta mientras la hipercapnia progresa al paro respiratorio.",
                ],
                "perlas": [
                    "Tipo I = falla de oxigenación (PaO2 <60 mmHg con PaCO2 normal/baja); Tipo II = falla ventilatoria (PaCO2 >45–50 mmHg con pH <7.35).",
                    "Un gradiente A-a normal descarta daño parenquimatoso y limita la hipoxemia a baja PIO2 o hipoventilación alveolar pura.",
                    "Si la hipoxemia NO corrige pese a FiO2 elevadas, el mecanismo dominante es cortocircuito (shunt) y necesita reclutamiento alveolar con PEEP/CPAP.",
                    "La CNAF a 40–60 L/min aporta FiO2 estable, lava el espacio muerto nasofaríngeo y genera PEEP bajo (2–5 cmH2O); vigila su respuesta con el índice ROX.",
                    "CPAP es el soporte no invasivo ideal en edema agudo pulmonar cardiogénico y BiPAP lo es en exacerbación acidótica de EPOC, reevaluando siempre a los 30–60 minutos.",
                ],
            },
            "guion": {
                "entrada": "Cuando suena la alarma de desaturación en el piso o llega un paciente ahogándose a urgencias, la diferencia entre improvisar y actuar con precisión está en dominar la fisiología respiratoria aplicada. Hoy conectarás la gasometría y el gradiente A-a con la elección exacta del dispositivo de oxígeno y la ventilación no invasiva.",
                "puentes": [
                    "Arranquemos por clasificar con precisión la insuficiencia respiratoria tipo I y tipo II, sin olvidar el ajuste por altitud en México.",
                    "Ahora resolvamos los cinco mecanismos fisiopatológicos de hipoxemia usando el gradiente alveolo-arterial para distinguir hipoventilación, V/Q y shunt.",
                    "Pasemos a prescribir el oxígeno como fármaco y conocer los límites y trampas de los dispositivos de bajo flujo.",
                    "Avancemos a los sistemas de alto flujo: la precisión de la mascarilla Venturi y el impacto fisiológico de la cánula nasal de alto flujo monitoreada con el índice ROX.",
                    "En la quinta sección aprenderemos a indicar y programar de forma práctica CPAP en edema pulmonar y BiPAP en EPOC acidótico, respetando sus contraindicaciones.",
                    "Para cerrar, veremos cómo reevaluar a los 30–60 minutos y reconocer los signos de falla temprana que obligan a intubar sin demora.",
                ],
                "cierre": "Consolida estas claves: clasifica tipo I frente a tipo II, usa el gradiente A-a y la respuesta al oxígeno para identificar shunt, elige Venturi para titular EPOC y CNAF con índice ROX en hipoxemia de novo, y nunca retrases la intubación si la VMNI fracasa a la hora. Pongámoslo en práctica en el caso clínico.",
            },
            "guias": [
                {"nombre": "O'Driscoll BR et al. — British Thoracic Society (BTS) Guideline for Oxygen Use in Adults in Healthcare and Emergency Settings (Thorax)", "anio": 2017, "url": "https://thorax.bmj.com/content/72/Suppl_1/ii1"},
                {"nombre": "Rochwerg B et al. — Official ERS/ATS Clinical Practice Guidelines: Noninvasive Ventilation for Acute Respiratory Failure (ERJ)", "anio": 2017, "url": "https://erj.ersjournals.com/content/50/2/1602426"},
                {"nombre": "Frat JP et al. — High-Flow Oxygen through Nasal Cannula in Acute Hypoxemic Respiratory Failure (FLORALI Trial, NEJM)", "anio": 2015, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1503326"},
                {"nombre": "Roca O et al. — An Index Combining Respiratory Rate and Oxygenation to Predict Outcome of Nasal High-Flow Therapy (ROX Index, AJRCCM)", "anio": 2019, "url": "https://www.atsjournals.org/doi/full/10.1164/rccm.201803-0589OC"},
            ],
            "tarjetas": [
                card("¿Cómo se diferencian gasométricamente la insuficiencia respiratoria tipo I y la tipo II?", "Tipo I (hipoxémica): PaO2 <60 mmHg con PaCO2 normal o baja. Tipo II (hipercápnica): PaCO2 >45–50 mmHg con pH <7.35 (falla ventilatoria)."),
                card("¿Cuál es la ecuación del gas alveolar para calcular la PAO2 y el valor normal esperado del gradiente A-a?", "PAO2 = FiO2 × (PB − 47) − (PaCO2 / 0.8). Gradiente A-a = PAO2 − PaO2; normal esperado < (Edad / 4) + 4 mmHg."),
                card("¿Qué dos mecanismos de hipoxemia cursan con gradiente alveolo-arterial (A-a) NORMAL?", "Disminución de la PIO2 (grandes alturas) e hipoventilación alveolar pura (depresión del SNC o debilidad neuromuscular)."),
                card("¿Cómo diferencias a pie de cama un desequilibrio V/Q de un cortocircuito derecha-izquierda (shunt)?", "Ambos tienen gradiente A-a elevado, pero el desequilibrio V/Q mejora claramente con oxígeno suplementario, mientras el shunt es REFRACTARIO al oxígeno y exige PEEP/reclutamiento."),
                card("¿Por qué está prohibido usar una mascarilla facial simple con flujos menores de 5 L/min?", "Porque flujos menores de 5 L/min no lavan el CO2 espirado dentro de la mascarilla y provocan reinhalación progresiva de dióxido de carbono."),
                card("¿Cuál es el rango de flujo y FiO2 aproximada de puntas nasales, mascarilla simple y mascarilla con reservorio?", "Puntas: 1–6 L/min (24–44 %); mascarilla simple: 5–10 L/min (40–60 %); reservorio no reinhalante: 10–15 L/min (60–90 %)."),
                card("¿Por qué la mascarilla Venturi es el dispositivo ideal para titular oxígeno en pacientes con EPOC?", "Porque es un sistema de alto flujo que entrega una FiO2 fija y exacta (24 %, 28 %, 31 %, etc.) independiente del patrón respiratorio, evitando exceder la meta de 88–92 %."),
                card("¿Cuáles son los tres mecanismos fisiológicos principales de la cánula nasal de alto flujo (CNAF) a 40–60 L/min?", "Entrega de FiO2 estable sin dilución ambiental, lavado del espacio muerto anatómico nasofaríngeo y generación de PEEP bajo (~2–5 cmH2O con boca cerrada)."),
                card("¿Cómo se calcula el índice ROX en CNAF y qué puntos de corte a las 12 horas guían la decisión clínica?", "ROX = (SpO2 / FiO2) / FR. A las 12 h, ROX >=4.88 predice éxito y <3.85 predice alto riesgo de falla e intubación (<2.85 a las 2 h; <3.47 a las 6 h)."),
                card("¿Qué modalidad de VMNI es de elección en edema agudo pulmonar cardiogénico frente a EPOC acidótico?", "CPAP (5–10 cmH2O) en edema agudo pulmonar cardiogénico (reduce precarga y poscarga VI); BiPAP (IPAP/EPAP) en EPOC exacerbado con pH <=7.35 (aumenta volumen corriente y lava CO2)."),
                card("¿Cuáles son las contraindicaciones absolutas clave para iniciar VMNI?", "Paro respiratorio, coma/incapacidad de proteger vía aérea, vómito o hemorragia digestiva alta activa, secreciones copiosas, choque refractario, trauma facial reciente y neumotórax no drenado."),
                card("¿En qué ventana de tiempo se debe reevaluar la respuesta clínica y gasométrica tras iniciar VMNI?", "A los 30 a 60 minutos; la falta de mejoría del pH, persistencia de taquipnea severa o deterioro mental obligan a intubar sin demora."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 40 años ingresa a urgencias a nivel del mar (PIO2 150 mmHg) por debilidad ascendente progresiva compatible con síndrome de Guillain-Barré. Gasometría en aire ambiente: pH 7.26, PaCO2 60 mmHg, PaO2 62 mmHg. ¿Cuál es su gradiente A-a aproximado y qué mecanismo explica la alteración?",
                    [
                        "Gradiente A-a de 45 mmHg por cortocircuito intrapulmonar masivo",
                        "Gradiente A-a de 13 mmHg (normal para su edad: límite ~14 mmHg), indicando hipoventilación alveolar pura por falla de bomba neuromuscular (insuficiencia respiratoria tipo II)",
                        "Gradiente A-a de 60 mmHg por alteración severa de la difusión",
                        "Alcalosis respiratoria compensada sin falla ventilatoria",
                    ],
                    1,
                    "PAO2 = 150 − (60/0.8) = 75 mmHg; gradiente A-a = 75 − 62 = 13 mmHg (normal). La hipercapnia con pH 7.26 y A-a normal confirma falla de bomba ventilatoria pura.",
                ),
                preg(
                    "Un paciente con neumonía bilateral grave y SDRA presenta PaO2 de 54 mmHg respirando con mascarilla con reservorio; al pasar a FiO2 del 100 % su PaO2 apenas sube a 60 mmHg. ¿Qué mecanismo fisiopatológico explica esta refractariedad al oxígeno y qué estrategia fisiológica la corrige?",
                    [
                        "Hipoventilación alveolar; corregir con naloxona",
                        "Desequilibrio V/Q puro; basta cambiar a puntas nasales a 4 L/min",
                        "Cortocircuito derecha-izquierda (shunt intrapulmonar); requiere reclutamiento alveolar con presión positiva (PEEP/CPAP y eventualmente ventilación protectora/prono)",
                        "Alteración aislada de la difusión; solo reposo en cama",
                    ],
                    2,
                    "La escasa respuesta a FiO2 100 % es el rasgo definitorio del shunt: los alvéolos colapsados o inundados no ventilan y requieren PEEP para reabrirse.",
                ),
                preg(
                    "En un piso de hospitalización observas a una paciente de 75 años con mascarilla facial simple conectada a 2 L/min de oxígeno porque 'ya saturaba bien'. ¿Por qué debes corregir esa indicación de inmediato?",
                    [
                        "Porque una mascarilla simple a menos de 5 L/min no lava el CO2 espirado y provoca reinhalación e hipercapnia; debe cambiarse a puntas nasales o Venturi",
                        "Porque a 2 L/min la mascarilla simple entrega FiO2 de 95 %",
                        "Porque produce barotrauma pleural inmediato",
                        "No requiere corrección, 2 L/min es el flujo estándar de la mascarilla simple",
                    ],
                    0,
                    "La mascarilla simple requiere al menos 5 L/min para barrer el espacio muerto de la máscara; si el paciente solo necesita 2 L/min se deben usar puntas nasales.",
                ),
                preg(
                    "Un hombre de 54 años con neumonía comunitaria bilateral hipoxémica (sin EPOC) está en manejo con cánula nasal de alto flujo (CNAF) a 55 L/min y FiO2 0.70. A las 6 horas presenta SpO2 88 % y FR 38/min. ¿Cuánto vale su índice ROX y qué acción clínica indica?",
                    [
                        "ROX = 5.8; reducir el flujo a 20 L/min porque va mejorando",
                        "ROX = 4.9; mantener igual otras 24 horas sin cambios",
                        "ROX = 6.2; cambiar a mascarilla simple a 5 L/min",
                        "ROX = (88 / 0.70) / 38 = 3.31 (<3.47 a las 6 horas); indica alto riesgo de falla de CNAF y obliga a preparar intubación endotraqueal temprana",
                    ],
                    3,
                    "A las 6 horas un índice ROX menor de 3.47 predice falla de la CNAF con alta probabilidad; insistir sin intubar eleva la mortalidad.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes es el candidato MÁS apropiado para iniciar VMNI en modo CPAP (5–10 cmH2O) en el servicio de urgencias?",
                    [
                        "Paciente con vómito incoercible y hematemesis activa con SpO2 85 %",
                        "Paciente alerta y cooperador con edema agudo pulmonar cardiogénico hipertensivo, disnea severa y SpO2 84 % pese a oxígeno convencional",
                        "Paciente en coma (Glasgow 6) tras intoxicación por benzodiacepinas",
                        "Paciente con neumotórax a tensión derecho aún no drenado",
                    ],
                    1,
                    "El EAP cardiogénico en un paciente cooperador es una indicación clase I de CPAP; vómito activo, coma y neumotórax no drenado son contraindicaciones absolutas de VMNI.",
                ),
                preg(
                    "Al programar BiPAP en un paciente de 66 años con exacerbación de EPOC y acidosis respiratoria (pH 7.30, PaCO2 58 mmHg), inicias IPAP 12 cmH2O y EPAP 5 cmH2O. A los 45 minutos el paciente sigue con pH 7.28, PaCO2 61 mmHg y volumen corriente bajo, aunque está alerta y sincronizado con buena SpO2 (90 %). ¿Qué parámetro debes ajustar principalmente para aumentar el lavado de CO2?",
                    [
                        "Aumentar la IPAP (por ejemplo a 14–16 cmH2O) para incrementar la presión de soporte (IPAP − EPAP) y el volumen corriente",
                        "Subir la FiO2 a 100 % dejando la IPAP igual",
                        "Igualar la EPAP a 12 cmH2O para eliminar la presión de soporte",
                        "Bajar la IPAP a 6 cmH2O",
                    ],
                    0,
                    "El lavado de CO2 depende de la ventilación minuto, la cual aumenta incrementando la presión de soporte (diferencia IPAP − EPAP) mediante el ascenso gradual de la IPAP.",
                ),
                preg(
                    "¿Cuál es el rango objetivo de SpO2 recomendado por las guías BTS para un paciente de 45 años previamente sano ingresado por neumonía comunitaria sin riesgo de retención de CO2?",
                    [
                        "82–86 % para estimular eritropoyetina",
                        "88–92 % en absolutamente todos los pacientes hospitalizados",
                        "94–98 % evitando tanto hipoxemia como hiperoxia innecesaria",
                        "100 % obligatorio con reservorio en todo paciente con neumonía",
                    ],
                    2,
                    "En pacientes sin riesgo de hipercapnia la meta estándar es 94–98 %, reservando la meta 88–92 % para EPOC y otros cuadros con riesgo de falla hipercápnica.",
                ),
                preg(
                    "Un paciente con neumonía grave fracasa a 60 minutos de VMNI: su pH cayó de 7.31 a 7.22, la FR subió a 38/min con respiración paradójica abdominal y comienza con somnolencia marcada. ¿Cuál es la conducta correcta?",
                    [
                        "Subir la mascarilla a mayor presión y esperar 3 horas más",
                        "Cambiar a puntas nasales a 6 L/min para que descanse la cara",
                        "Administrar bicarbonato IV y diferir decisiones hasta el cambio de turno",
                        "Proceder de inmediato a intubación orotraqueal y ventilación mecánica invasiva protectora",
                    ],
                    3,
                    "El deterioro del pH, la fatiga muscular (respiración paradójica) y la caída del estado de alerta son criterios claros de falla de VMNI que exigen intubación inmediata.",
                ),
            ],
            "caso": {
                "titulo": "Insuficiencia respiratoria hipoxémica en neumonía bilateral: CNAF, índice ROX e intubación",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en urgencias (a nivel del mar) a una mujer de 57 años con neumonía bilateral extensa sin antecedente de EPOC. Está alerta, sudorosa, con TA 122/76 mmHg, FC 114/min, FR 32/min y SpO2 84 % pese a puntas nasales a 5 L/min. La gasometría con aire ambiente previa mostró pH 7.46, PaCO2 30 mmHg y PaO2 49 mmHg (PAO2 calculada ~112 mmHg, gradiente A-a de 63 mmHg). ¿Cómo clasificas su falla respiratoria y qué soporte de oxígeno inicial tiene mayor respaldo?",
                        "opciones": [
                            {
                                "t": "Insuficiencia respiratoria tipo II por hipoventilación; iniciar mascarilla Venturi al 24 %",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto: su PaCO2 está baja (30 mmHg) por hiperventilación y el gradiente A-a está muy elevado (63 mmHg). Es una falla tipo I hipoxémica pura, no tipo II.",
                            },
                            {
                                "t": "Insuficiencia respiratoria tipo I hipoxémica con A-a elevado (V/Q y shunt); iniciar cánula nasal de alto flujo (CNAF) a 50–60 L/min titulando FiO2 para SpO2 94–96 %",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente abordaje: identifica falla tipo I con gradiente A-a elevado y elige CNAF de primera línea (respaldada por FLORALI), que entrega FiO2 precisa, lava espacio muerto y aporta PEEP bajo.",
                            },
                            {
                                "t": "Colocar mascarilla facial simple a 3 L/min para que no se seque la nariz",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Doble error: la paciente está gravemente hipoxémica y además una mascarilla simple a menos de 5 L/min genera reinhalación peligrosa de CO2.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Inicias CNAF a 55 L/min con FiO2 0.65. A las 2 horas la paciente satura 94 %, pero mantiene FR de 30/min (índice ROX = (94 / 0.65) / 30 = 4.82). A las 6 horas de estancia notas que requiere subir FiO2 a 0.80 para apenas sostener SpO2 90 %, su FR sube a 36/min y comienza a usar músculos esternocleidomastoideos. Calculas el índice ROX: (90 / 0.80) / 36 = 3.12. ¿Cómo interpretas este resultado?",
                        "opciones": [
                            {
                                "t": "ROX de 3.12 a las 6 horas (<3.47) indica fracaso inminente de la CNAF y alto riesgo de paro hipóxico si se retrasa el aseguramiento de la vía aérea",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Interpretación precisa: un ROX menor de 3.47 a las 6 horas acompañado de aumento del trabajo respiratorio y necesidad de FiO2 0.80 señala falla de CNAF.",
                            },
                            {
                                "t": "ROX de 3.12 es normal porque la saturación se mantiene en 90 %; basta vigilar 12 horas más",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Trampa clásica de la CNAF: sostener SpO2 de 90 % a costa de FiO2 0.80 y FR 36/min oculta fatiga inminente y lesión pulmonar autoinfligida.",
                            },
                            {
                                "t": "Bajar el flujo de la CNAF a 15 L/min para reducir la sensación de aire en la nariz",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Reducir el flujo anula el lavado de espacio muerto y el efecto PEEP, agravando inmediatamente la hipoxemia.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Treinta minutos después la paciente presenta fatiga diafragmática (respiración paradójica), PaO2/FiO2 de 95 mmHg y somnolencia incipiente (Glasgow 12). ¿Cuál es la conducta inmediata que salva su vida?",
                        "opciones": [
                            {
                                "t": "Probar mascarilla con reservorio por 2 horas antes de llamar a terapia intensiva",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Retroceder a bajo flujo ante una falla de CNAF con PaO2/FiO2 de 95 mmHg y agotamiento precipitará un paro cardiorrespiratorio.",
                            },
                            {
                                "t": "Iniciar BiPAP de prueba pese a la somnolencia progresiva y la hipoxemia severa refractaria",
                                "ok": False,
                                "ir": "n3",
                                "fb": "En falla hipoxémica grave (PaFi <100) con agotamiento y deterioro neurológico, intentar VMNI solo retrasa la intubación y aumenta mortalidad.",
                            },
                            {
                                "t": "Realizar intubación orotraqueal controlada de inmediato e iniciar ventilación mecánica invasiva protectora (volumen corriente 6 mL/kg predicho y PEEP titulada)",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Decisión oportuna y salvadora: la intubación controlada antes del paro hipóxico y la ventilación protectora con PEEP permiten revertir el shunt del SDRA.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La paciente es intubada sin incidentes hemodinámicos, inicia ventilación mecánica protectora con PEEP de 12 cmH2O y responde progresivamente con mejoría de PaO2/FiO2 a 240 mmHg en 48 horas, logrando extubación exitosa al sexto día.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Tuberculosis pulmonar y enfermedades infecciosas respiratorias
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r1-b3-tuberculosis-pulmonar",
            "titulo": "Tuberculosis pulmonar y enfermedades infecciosas respiratorias",
            "anio": "R1",
            "bloque": 3,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Granuloma caseificante tuberculoso, diagnóstico BAAR ×3 y Xpert MTB/RIF Ultra, esquema TAES 2HRZE/4HR (NOM-006) y aislamiento aéreo N95",
            "minutos": 18,
            "preguntaInicial": "Un hombre de 49 años con diabetes mellitus mal controlada acude por 4 semanas de tos con esputo hemoptoico, fiebre vespertina, pérdida de 6 kg y cavitación en el ápice derecho: ¿qué pruebas microbiológicas solicitas de inmediato en México, qué precauciones de aislamiento aplicas y cuál es el esquema primario acortado bajo estrategia TAES?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "En México la tuberculosis pulmonar continúa siendo un problema prioritario de salud pública estrechamente entrelazado con la epidemia de diabetes mellitus y la infección por VIH. Para el residente de primer año de Medicina Interna, pensar temprano en tuberculosis ante todo sintomático respiratorio evita brotes intrahospitalarios, previene mortalidad por formas diseminadas y combate la farmacorresistencia. En esta clase integrarás la sospecha clínica y radiológica, el algoritmo diagnóstico actual con baciloscopía seriada y Xpert MTB/RIF Ultra, el esquema primario acortado TAES de la NOM-006-SSA2-2013, la vigilancia estricta de hepatotoxicidad, el abordaje de la tuberculosis latente, el aislamiento aéreo y los diagnósticos diferenciales infecciosos clave.",
                "secciones": [
                    {
                        "titulo": "1. Fisiopatología, epidemiología en México y sospecha del sintomático respiratorio",
                        "rotulos": [
                            "Biología del bacilo y formación del granuloma caseificante",
                            "Definición de sintomático respiratorio (NOM-006)",
                            "Diabetes mellitus, VIH y otros factores de riesgo en México",
                            "Patrones radiológicos: primaria, posprimaria y miliar",
                        ],
                        "puntos": [
                            "Mycobacterium tuberculosis es un bacilo aerobio estricto, ácido-alcohol resistente (BAAR) y de crecimiento lento, transmitido por aerosoles (<5 micras) con predilección por los segmentos apicales y posteriores de lóbulos superiores debido a su alta presión alveolar de oxígeno. La respuesta inmune celular Th1 (IL-12, IFN-gamma y TNF-alfa) recluta macrófagos epitelioides formando el granuloma con necrosis caseosa central que contiene al bacilo (infección latente) o se licua y cavita hacia la vía aérea (enfermedad activa bacilífera).",
                            "Según la Norma Oficial Mexicana NOM-006-SSA2-2013, toda persona con tos con expectoración o hemoptisis de DOS SEMANAS O MÁS de evolución es un 'sintomático respiratorio' y obliga a estudio microbiológico inmediato de tuberculosis, habitualmente acompañada de fiebre vespertina, diaforesis nocturna, hiporexia y pérdida ponderal. En personas con VIH o inmunosupresión profunda, la sospecha se activa ante cualquier duración de tos, fiebre o pérdida de peso.",
                            "En México la diabetes mellitus es la principal comorbilidad asociada a tuberculosis pulmonar (~25–30 % de los casos nacionales), triplica el riesgo de reactivación y eleva fracaso y recaída si existe descontrol glucémico. Es obligatorio ofrecer prueba de VIH a todo caso diagnosticado de TB; otros factores clave son desnutrición, alcoholismo, tabaquismo, hacinamiento, enfermedad renal crónica en diálisis, terapia biológica anti-TNF-alfa y contacto estrecho con caso bacilífero.",
                            "En la radiografía de tórax: la TB primaria produce infiltrados en lóbulos medios o inferiores con adenopatía hiliar/mediastínica (complejo de Ghon) y a veces derrame pleural; la TB posprimaria o de reactivación clásica afecta ápices con cavernas de pared gruesa y diseminación broncógena en 'árbol en gemación' en TC; la TB miliar muestra micronódulos difusos de 1–3 mm. En VIH con CD4 <200 la radiografía puede ser atípica sin cavernas o normal.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-tb-granuloma",
                            "Estructura del granuloma tuberculoso con necrosis caseosa central, macrófagos epitelioides, células gigantes de Langhans y corona linfocítica, base de la cavitación apical.",
                        ),
                    },
                    {
                        "titulo": "2. Diagnóstico microbiológico en México: BAAR ×3, Xpert MTB/RIF Ultra y cultivo",
                        "rotulos": [
                            "Baciloscopía seriada de esputo (BAAR ×3)",
                            "Prueba molecular Xpert MTB/RIF Ultra y gen rpoB",
                            "Cultivo Löwenstein-Jensen y medio líquido MGIT",
                            "Regla crítica de seguimiento y muestras alternativas",
                        ],
                        "puntos": [
                            "La baciloscopía seriada de esputo (BAAR ×3 con Ziehl-Neelsen o auramina-rodamina: primera muestra en consulta, segunda matutina al despertar y tercera al entregar la anterior) es accesible, evalúa directamente la contagiosidad (bacilífero +, ++ o +++) y guía el seguimiento mensual, pero requiere 5,000–10,000 bacilos/mL, por lo que pierde sensibilidad en pacientes con VIH y formas paucibacilares.",
                            "La prueba molecular rápida Xpert MTB/RIF Ultra es recomendada por la Organización Mundial de la Salud como prueba diagnóstica inicial en todo paciente con sospecha de TB: entrega resultado en ~2 horas con sensibilidad muy superior a la baciloscopía (incluso en BAAR negativos y VIH) y detecta simultáneamente mutaciones en el gen rpoB que confieren resistencia a rifampicina (marcador subrogado de TB-MDR).",
                            "El cultivo micobacteriano sigue siendo el estándar de oro diagnóstico porque detecta desde 10 a 100 bacilos/mL, tipifica especie (diferencia M. tuberculosis de micobacterias no tuberculosas) y brinda farmacosusceptibilidad fenotípica completa: el medio sólido Löwenstein-Jensen demora 4–8 semanas y el medio líquido automatizado MGIT solo 1–3 semanas. Es indispensable en VIH, retratamientos, sospecha de resistencia y formas extrapulmonares.",
                            "Regla crítica de examen y guardia: NUNCA utilices Xpert MTB/RIF para vigilar respuesta terapéutica ni declarar curación porque amplifica ADN de bacilos muertos y puede seguir positivo meses después de un esquema exitoso. El seguimiento de la TB pulmonar sensible se realiza con baciloscopía mensual (y cultivo si persiste positiva al mes 2); si el paciente no expectora, recurre a esputo inducido o lavado broncoalveolar.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-tuberculosis",
                            "Algoritmo diagnóstico microbiológico de tuberculosis pulmonar en México: BAAR seriado ×3, Xpert MTB/RIF Ultra y cultivo MGIT/LJ.",
                        ),
                        "ejercicio": {
                            "pregunta": "Un paciente diagnosticado con TB pulmonar sensible por Xpert MTB/RIF completa sus dos meses de fase intensiva con excelente mejoría clínica y baciloscopía negativa al mes 2, pero un médico repite un Xpert de esputo que sale 'MTB detectado bajo'. ¿Significa fracaso terapéutico?",
                            "respuesta": "No. Xpert MTB/RIF detecta ADN tanto de bacilos vivos como de bacilos muertos y no sirve para monitoreo terapéutico. El seguimiento se guía por evolución clínica y baciloscopía mensual (o cultivo si la baciloscopía persiste positiva al mes 2).",
                        },
                    },
                    {
                        "titulo": "3. Esquema primario acortado TAES/DOTS en México (NOM-006-SSA2-2013)",
                        "rotulos": [
                            "Estrategia TAES/DOTS: por qué la observación directa salva",
                            "Fase intensiva (2HRZE, 60 dosis) y fase de sostén (4HR, 45 dosis)",
                            "Papel de la piridoxina (Vitamina B6) y control de comorbilidades",
                            "Escenarios que prolongan el tratamiento y noción de TB-MDR",
                        ],
                        "puntos": [
                            "La estrategia TAES (Tratamiento Acortado Estrictamente Supervisado, equivalente a DOTS de la OMS) consiste en la observación directa de cada dosis ingerida por personal de salud o promotor capacitado usando combinaciones en dosis fijas (Dotbal en México), lo que garantiza adherencia real, eleva tasas de curación y previene la farmacorresistencia adquirida.",
                            "De acuerdo con la NOM-006-SSA2-2013, el esquema primario acortado para TB pulmonar nueva sensible dura 6 meses (105 dosis totales): fase intensiva de 2 meses (60 dosis diarias de lunes a sábado) con Isoniacida (H), Rifampicina (R), Pirazinamida (Z) y Etambutol (E), seguida de fase de sostén de 4 meses (45 dosis intermitentes 3 veces por semana: lunes, miércoles y viernes) con HR. (Las guías recientes de la OMS favorecen sostén diario especialmente en VIH, diabetes descontrolada o enfermedad cavitaria extensa).",
                            "Suplementa piridoxina (vitamina B6, 25–50 mg VO al día) para prevenir neuropatía periférica por isoniacida en embarazo/lactancia, diabetes mellitus, VIH, alcoholismo, desnutrición, enfermedad renal crónica y adultos mayores. En coinfección TB-VIH inicia primero antifímicos y luego terapia antirretroviral temprana (<=2 semanas si CD4 <50 células/µL; <=8 semanas si CD4 >=50, difiriendo 4–8 semanas en meningitis tuberculosa por riesgo de síndrome inflamatorio de reconstitución inmune).",
                            "Prolonga el esquema a 9–12 meses en formas graves como TB meníngea (siempre añadiendo dexametasona o prednisona para reducir mortalidad y secuelas), TB osteoarticular y TB miliar. Ante resistencia a rifampicina detectada por Xpert o fracaso terapéutico, jamás agregues un solo medicamento a un esquema fallido: refiere de inmediato al comité COEFAR para régimen integral contra TB-MDR.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-tuberculosis",
                            "Estructura del esquema primario acortado TAES en México (2HRZE fase intensiva 60 dosis + 4HR fase de sostén 45 dosis) y profilaxis con piridoxina.",
                        ),
                    },
                    {
                        "titulo": "4. Vigilancia de toxicidad: hepatotoxicidad (DILI), neuritis óptica e interacciones",
                        "rotulos": [
                            "Perfil toxicológico individual de H, R, Z y E",
                            "Regla clínica 3× con síntomas / 5× sin síntomas para DILI",
                            "Manejo de la hepatotoxicidad y reintroducción secuencial",
                            "Interacciones farmacológicas críticas de la rifampicina",
                        ],
                        "puntos": [
                            "Perfil toxicológico individual: Isoniacida (H) provoca hepatotoxicidad, neuropatía periférica y ocasionalmente lupus inducido; Rifampicina (R) produce coloración naranja-rojiza completamente benigna de orina, lágrimas y sudor (advertir al paciente), colestasis y trombocitopenia; Pirazinamida (Z) conlleva el mayor potencial hepatotóxico e hiperuricemia con artralgias; y Etambutol (E) produce neuritis óptica retrobulbar con pérdida de agudeza visual y discriminación rojo-verde (ajustar intervalo en ERC).",
                            "Antes de iniciar antifímicos solicita pruebas de función hepática basales, biometría hemática, creatinina, glucemia y VIH. La regla internacional de oro para lesión hepática inducida por fármacos (DILI) ordena SUSPENDER DE INMEDIATO H, R y Z si ALT o AST >=3 veces el límite superior normal CON síntomas (náusea, vómito, dolor en hipocondrio derecho o ictericia), O >=5 veces el límite superior normal SIN síntomas, o ante bilirrubina total >2 veces lo normal.",
                            "Tras suspender H, R y Z por DILI, descarta hepatitis virales y alcohol; si el enfermo tiene TB grave o altamente bacilífera indica un esquema puente no hepatotóxico (etambutol más levofloxacino). Una vez que desaparecen los síntomas y ALT/AST bajan <2× LSN, reintroduce secuencialmente uno por uno cada 3–7 días vigilando enzimas (habitualmente primero rifampicina, luego isoniacida, omitiendo pirazinamida si la hepatitis fue severa y extendiendo el tratamiento a 9 meses).",
                            "La rifampicina es uno de los inductores más potentes del sistema citocromo P450 (CYP3A4, CYP2C9) en medicina: reduce drásticamente las concentraciones séricas y anula la eficacia de warfarina, anticonceptivos hormonales orales (indicar método de barrera), corticoesteroides, tacrolimus, azoles y varios antirretrovirales (requiere duplicar dosis de dolutegravir). Concilia siempre todos los medicamentos del paciente antes de la primera toma.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-tuberculosis",
                            "Regla de suspensión por hepatotoxicidad (3× LSN con síntomas o 5× sin síntomas), toxicidad ocular por etambutol e interacciones CYP450 de rifampicina.",
                        ),
                    },
                    {
                        "titulo": "5. Tuberculosis latente (ITBL) y precauciones de aislamiento aéreo hospitalario",
                        "rotulos": [
                            "Diferencia entre infección latente (ITBL) y TB activa",
                            "Interpretación de PPD (Mantoux) frente a IGRA",
                            "Regla absoluta antes de tratar ITBL y esquemas preventivos",
                            "Protocolo hospitalario de aislamiento aéreo y desaislamiento",
                        ],
                        "puntos": [
                            "La infección tuberculosa latente (ITBL) cursa completamente asintomática, con radiografía de tórax normal y NO es contagiosa, pero conlleva un riesgo vitalicio de 5–10 % de progresar a TB activa (riesgo que se dispara a ~10 % por año en personas con VIH sin TAR o bajo terapia anti-TNF-alfa).",
                            "Se diagnostica con prueba cutánea PPD/Mantoux (midiendo induración a 48–72 h: >=5 mm en VIH, contactos recientes de TB bacilífera, cambios fibróticos en placa o inmunosupresión/anti-TNF; >=10 mm en personal de salud, diabetes mellitus, ERC o zonas endémicas; >=15 mm sin factores de riesgo) o con pruebas IGRA en sangre (QuantiFERON o T-SPOT.TB), cuya gran ventaja en México es NO generar falsos positivos por vacunación previa con BCG.",
                            "Mandamiento absoluto antes de iniciar terapia preventiva de ITBL (isoniacida diaria 6–9 meses, rifampicina diaria 4 meses o esquema semanal 3HP de isoniacida más rifapentina por 12 semanas): DESCARTAR SIEMPRE TUBERCULOSIS ACTIVA mediante clínica y radiografía de tórax para evitar administrar monoterapia a una enfermedad bacilífera y generar farmacorresistencia.",
                            "En el hospital, toda sospecha o confirmación de TB pulmonar o laríngea exige aislamiento AÉREO estricto: habitación individual con presión negativa (>=6–12 recambios de aire/hora con filtración HEPA), puerta cerrada, respirador N95 ajustado para todo el personal (nunca cubre-bocas quirúrgico simple) y mascarilla quirúrgica al paciente solo en traslados indispensables. Para retirar el aislamiento se requieren >=2 semanas de tratamiento efectivo, mejoría clínica y tres baciloscopías consecutivas negativas.",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b3-tb-granuloma",
                            "Contención inmune en TB latente frente a ruptura cavitaria bacilífera que exige aislamiento aéreo en presión negativa y respirador N95.",
                        ),
                        "ejercicio": {
                            "pregunta": "Una paciente de 42 años con artritis reumatoide iniciará infliximab (anti-TNF-alfa). Está asintomática, su placa de tórax es normal y su prueba de IGRA resulta positiva. ¿Cuál es la conducta obligatoria antes de empezar el biológico?",
                            "respuesta": "Diagnosticar infección tuberculosa latente (ya descartada TB activa con clínica y radiografía normal) e iniciar tratamiento preventivo de ITBL (ej. isoniacida o rifampicina/3HP) antes de administrar el anti-TNF-alfa, ya que bloquear el TNF rompe los granulomas y precipita TB miliar grave.",
                        },
                    },
                    {
                        "titulo": "6. Diagnósticos diferenciales infecciosos respiratorios subagudos y crónicos",
                        "rotulos": [
                            "Absceso pulmonar por aspiración y anaerobios",
                            "Micosis endémicas en México: histoplasmosis y coccidioidomicosis",
                            "Aspergilosis pulmonar: aspergiloma en caverna previa",
                            "Neumonía por Pneumocystis jirovecii en VIH avanzado",
                        ],
                        "puntos": [
                            "El absceso pulmonar surge clásicamente tras microaspiración o macroaspiración en pacientes con alcoholismo, convulsiones, EVC o mala higiene dental, afectando segmentos declives (posterior de lóbulo superior derecho o superior de lóbulos inferiores); cursa con fiebre subaguda, esputo pútrido fétido y caverna con nivel hidroaéreo. Su flora anaerobia oral se trata con ampicilina-sulbactam o clindamicina durante varias semanas hasta resolución clínica y radiológica.",
                            "Las micosis endémicas en México imitan fielmente a la TB pulmonar y miliar: la coccidioidomicosis (norte árido del país: Sonora, Baja California, Chihuahua, Coahuila, Nuevo León) produce neumonía persistente, cavernas de pared fina, eosinofilia y eritema nodoso; la histoplasmosis (exposición a guano de murciélagos o aves en cuevas y construcciones) causa neumonía aguda, nódulos calcificados o diseminación grave en VIH.",
                            "En cavernas tuberculosas antiguas curadas, Aspergillus fumigatus puede colonizar la cavidad formando un aspergiloma ('bola fúngica' móvil con signo del halo aéreo o media luna en la TC) cuyo síntoma cardinal es la hemoptisis recurrente o masiva; en neutropenia profunda o trasplante produce aspergilosis angioinvasiva tratada con voriconazol.",
                            "En todo paciente con VIH y linfocitos CD4 <200 células/µL, la neumonía por Pneumocystis jirovecii (PCP) es una urgencia diagnóstica: cursa con disnea subaguda progresiva, tos seca, hipoxemia desproporcionada al esfuerzo, infiltrados bilaterales en vidrio despulido y DHL sérica elevada. Se trata con trimetoprim-sulfametoxazol en dosis altas por 21 días, añadiendo obligatoriamente prednisona sistémica cuando la PaO2 es <70 mmHg o el gradiente A-a >=35 mmHg.",
                        ],
                        "figura": fig_svg(
                            "mi-r1-b3-svg-tuberculosis",
                            "Mapa diferencial de enfermedades infecciosas respiratorias subagudas en México: TB, absceso pulmonar anaerobio, micosis endémicas y PCP en VIH.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: fármacos de primera línea TAES y su toxicidad clave",
                    "columnas": ["Fármaco (sigla)", "Fase en NOM-006", "Toxicidad característica", "Medida preventiva / vigilancia"],
                    "filas": [
                        ["Isoniacida (H)", "Intensiva + Sostén", "Hepatotoxicidad, neuropatía periférica", "Piridoxina 25–50 mg/d si riesgo; vigilar PFH"],
                        ["Rifampicina (R)", "Intensiva + Sostén", "Hepatotoxicidad, orina naranja, inductor CYP", "Conciliar fármacos (warfarina, TAR, AOC)"],
                        ["Pirazinamida (Z)", "Solo Intensiva (2 m)", "Mayor hepatotoxicidad, hiperuricemia", "Vigilar ALT/AST; suspender si DILI 3×/5×"],
                        ["Etambutol (E)", "Solo Intensiva (2 m)", "Neuritis óptica (visión rojo-verde)", "Evaluar agudeza visual/colores; ajustar en ERC"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar isoniacida sola para supuesta tuberculosis latente sin descartar antes TB activa con radiografía de tórax: induce resistencia adquirida.",
                    "Ingresar a la habitación de un paciente con sospecha de TB pulmonar usando solo cubre-bocas quirúrgico simple en lugar de respirador N95 ajustado.",
                    "Continuar isoniacida, rifampicina y pirazinamida en un paciente con vómito, ictericia o ALT/AST >=3× LSN con síntomas (o >=5× sin síntomas): riesgo de falla hepática fulminante.",
                    "Usar Xpert MTB/RIF para monitorear curación o añadir un solo fármaco a un esquema que fracasa: interpreta falsos fracasos o fabrica TB multidrogorresistente.",
                ],
                "perlas": [
                    "En México, toda persona con tos productiva o hemoptisis >=2 semanas es sintomático respiratorio y amerita BAAR ×3, Xpert MTB/RIF Ultra y tamizaje de VIH y diabetes.",
                    "Xpert MTB/RIF Ultra ofrece diagnóstico molecular en 2 horas y detecta mutaciones del gen rpoB (resistencia a rifampicina), pero NO sirve para seguimiento terapéutico.",
                    "El esquema primario acortado TAES de la NOM-006-SSA2-2013 consta de 2HRZE (60 dosis diarias L–S) seguido de 4HR (45 dosis 3×/semana) bajo supervisión directa.",
                    "Regla de hepatotoxicidad (DILI): suspender H, R y Z ante ALT/AST >=3× LSN con síntomas o >=5× LSN sin síntomas, y reintroducir secuencialmente al bajar <2× LSN.",
                    "El aislamiento aéreo en TB exige cuarto con presión negativa, respirador N95 para el personal y 3 baciloscopías negativas con >=2 semanas de tratamiento efectivo para retirarlo.",
                ],
            },
            "guion": {
                "entrada": "En México, dejar pasar una tuberculosis pulmonar en un paciente diabético o con tos de varias semanas no solo complica al enfermo, también expone a todo el piso hospitalario. Hoy vas a dominar el algoritmo diagnóstico actual, el esquema TAES de la norma mexicana, la regla de hepatotoxicidad y el aislamiento aéreo seguro.",
                "puentes": [
                    "Empecemos por la fisiopatología del granuloma, la definición de sintomático respiratorio y el peso crítico de la diabetes y el VIH en nuestro país.",
                    "Pasemos al diagnóstico microbiológico moderno: cómo combinar baciloscopía seriada, Xpert MTB/RIF Ultra y cultivo sin caer en trampas de seguimiento.",
                    "Ahora revisemos en detalle el esquema primario acortado TAES de la NOM-006-SSA2-2013 y cuándo es indispensable añadir piridoxina.",
                    "Hablemos de seguridad farmacológica: la regla 3× con síntomas o 5× sin síntomas para hepatotoxicidad, la neuritis óptica por etambutol y las interacciones de rifampicina.",
                    "En la quinta sección diferenciaremos la tuberculosis latente mediante PPD e IGRA y estableceremos el protocolo estricto de aislamiento aéreo con N95.",
                    "Cerraremos con los cuatro grandes diagnósticos diferenciales infecciosos respiratorios subagudos: absceso pulmonar, micosis endémicas, aspergiloma y Pneumocystis.",
                ],
                "cierre": "Llévate estas reglas claras: busca TB en toda tos de dos semanas o más, pide BAAR ×3 y Xpert Ultra, inicia TAES 2HRZE/4HR con piridoxina si hay riesgo de neuropatía, suspende hepatotóxicos bajo la regla 3×/5× y protege siempre al equipo con presión negativa y respirador N95. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "Secretaría de Salud (DOF) — Norma Oficial Mexicana NOM-006-SSA2-2013 para la prevención y control de la tuberculosis", "anio": 2013, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5321934&fecha=13/11/2013"},
                {"nombre": "World Health Organization (WHO) — Consolidated Guidelines on Tuberculosis: Module 3 Diagnosis (Rapid Diagnostics)", "anio": 2024, "url": "https://www.who.int/publications/i/item/9789240089488"},
                {"nombre": "World Health Organization (WHO) — Consolidated Guidelines on Tuberculosis: Module 4 Treatment (Drug-susceptible TB)", "anio": 2022, "url": "https://www.who.int/publications/i/item/9789240048126"},
                {"nombre": "Nahid P et al. — Official ATS/CDC/IDSA Clinical Practice Guidelines: Treatment of Drug-Susceptible Tuberculosis (CID)", "anio": 2016, "url": "https://academic.oup.com/cid/article/63/7/e147/2196792"},
            ],
            "tarjetas": [
                card("¿Cómo define la NOM-006-SSA2-2013 a un 'sintomático respiratorio' que amerita búsqueda de tuberculosis?", "Toda persona con tos con expectoración o hemoptisis de 2 semanas o más de evolución (en VIH sospechar ante cualquier duración)."),
                card("¿Cuál es la principal comorbilidad asociada a tuberculosis pulmonar en México y qué otra prueba es obligatoria en todo caso nuevo?", "La diabetes mellitus es la principal comorbilidad en México (~25–30 %); además es obligatorio ofrecer prueba de VIH a todo paciente diagnosticado con TB."),
                card("¿Qué dos resultados entrega la prueba molecular Xpert MTB/RIF Ultra en aproximadamente 2 horas?", "Detecta ADN de Mycobacterium tuberculosis (con sensibilidad superior a la baciloscopía) y mutaciones en el gen rpoB asociadas a resistencia a rifampicina."),
                card("¿Por qué NO debe utilizarse Xpert MTB/RIF para vigilar la respuesta al tratamiento antifímico?", "Porque detecta ADN de bacilos muertos y puede mantenerse positivo meses tras curación; el seguimiento se hace con baciloscopía mensual."),
                card("¿Cuáles son las fases, fármacos y número de dosis del esquema primario acortado TAES según NOM-006-SSA2-2013?", "Fase intensiva: 2 meses (60 dosis diarias L–S) de HRZE; fase de sostén: 4 meses (45 dosis 3×/semana) de HR (105 dosis totales bajo observación directa)."),
                card("¿En qué pacientes con tuberculosis se debe prescribir piridoxina (vitamina B6, 25–50 mg/d) junto con isoniacida?", "En embarazo/lactancia, diabetes mellitus, VIH, alcoholismo, desnutrición, enfermedad renal crónica y adultos mayores para prevenir neuropatía periférica."),
                card("¿Cuál es la regla de oro para suspender los fármacos hepatotóxicos (H, R, Z) por lesión hepática inducida por antifímicos (DILI)?", "Suspender de inmediato si ALT/AST >=3× LSN CON síntomas (náusea, vómito, dolor en HCD, ictericia) O >=5× LSN SIN síntomas (o bilirrubina >2× LSN)."),
                card("¿Qué efecto adverso específico produce el etambutol y qué alteración benigna y qué interacción produce la rifampicina?", "Etambutol: neuritis óptica retrobulbar (visión rojo-verde). Rifampicina: coloración naranja benigna de fluidos y potente inducción enzimática del CYP450."),
                card("¿Qué ventaja diagnóstica tienen las pruebas IGRA (QuantiFERON/T-SPOT) sobre el PPD en población mexicana?", "No producen falsos positivos por vacunación previa con BCG (y requieren una sola visita al laboratorio)."),
                card("¿Cuál es el paso obligatorio ANTES de iniciar tratamiento preventivo para tuberculosis latente (ITBL)?", "Descartar siempre tuberculosis activa (clínica y radiografía de tórax) para no administrar monoterapia a una enfermedad activa y generar resistencia."),
                card("¿Qué medidas constituyen el aislamiento aéreo hospitalario en sospecha de TB pulmonar y qué criterios permiten retirarlo?", "Habitación individual con presión negativa, puerta cerrada y respirador N95 para personal (quirúrgica al paciente en traslados); desaislar tras >=2 semanas de tratamiento efectivo, mejoría clínica y 3 baciloscopías negativas."),
                card("¿Cuándo se añaden esteroides sistémicos (prednisona) al trimetoprim-sulfametoxazol en la neumonía por Pneumocystis jirovecii (VIH)?", "Cuando la PaO2 respirando aire ambiente es <70 mmHg o el gradiente alveolo-arterial (A-a) es >=35 mmHg."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 51 años con diabetes mellitus tipo 2 acude a urgencias por 5 semanas de tos con flema hemoptoica, sudoración nocturna, pérdida de 7 kg y caverna en el ápice pulmonar derecho. ¿Cuál es la primera medida de bioseguridad y el paquete diagnóstico inicial correcto?",
                    [
                        "Dejarlo en sala de espera general con cubre-bocas de tela y pedir PPD",
                        "Colocarle mascarilla quirúrgica, aislarlo en habitación con presión negativa (personal con respirador N95), solicitar BAAR seriado ×3, Xpert MTB/RIF Ultra, cultivo, PFH basales y prueba de VIH",
                        "Iniciar levofloxacino empírico 7 días para ver si mejora la tos antes de tomar esputo",
                        "Solicitar únicamente IGRA sérico para confirmar TB pulmonar activa",
                    ],
                    1,
                    "El aislamiento aéreo inmediato con N95 protege al personal y pacientes; el diagnóstico de TB activa exige microbiología (BAAR ×3, Xpert Ultra y cultivo) y tamizaje de VIH, nunca PPD/IGRA ni fluoroquinolonas empíricas.",
                ),
                preg(
                    "Un paciente de 44 años inicia esquema primario acortado TAES (2HRZE) por TB pulmonar bacilífera sensible. A las 3 semanas consulta por náusea intensa, vómito, anorexia e ictericia conjuntival; sus laboratorios muestran ALT 210 U/L (LSN 40, >5×), AST 190 U/L y bilirrubina total 3.4 mg/dL. ¿Cuál es la conducta inmediata obligatoria?",
                    [
                        "Continuar los 4 fármacos y añadir metoclopramida porque la náusea es esperada",
                        "Suspender únicamente el etambutol y continuar H, R y Z",
                        "Suspender de inmediato los fármacos hepatotóxicos (isoniacida, rifampicina y pirazinamida), estudiar otras causas de hepatitis y reintroducir secuencialmente cuando ALT/AST caigan <2× LSN",
                        "Cambiar a dosis doble de pirazinamida para acortar el tratamiento",
                    ],
                    2,
                    "Cumple ambos umbrales de DILI grave (síntomas + ALT >3× y >5× LSN + hiperbilirrubinemia); continuar H, R y Z conlleva riesgo de insuficiencia hepática aguda fulminante.",
                ),
                preg(
                    "De acuerdo con la Norma Oficial Mexicana NOM-006-SSA2-2013, ¿cómo se estructura el esquema primario acortado bajo estrategia TAES para un paciente adulto con TB pulmonar nueva sensible?",
                    [
                        "Fase intensiva: 2 meses (60 dosis diarias L–S) de HRZE; fase de sostén: 4 meses (45 dosis 3×/semana) de HR bajo supervisión directa",
                        "Un mes de isoniacida sola seguido de 5 meses de rifampicina sola",
                        "Seis meses continuos de los cuatro fármacos HRZE sin fase de sostén",
                        "Dos semanas de ceftriaxona más 4 meses de etambutol",
                    ],
                    0,
                    "La NOM-006-SSA2-2013 establece 2HRZE (60 dosis) + 4HR (45 dosis intermitentes 3×/semana) = 105 dosis totales bajo TAES.",
                ),
                preg(
                    "Un paciente en su segundo mes de tratamiento con 2HRZE refiere dificultad reciente para distinguir semáforos rojos y verdes y visión borrosa progresiva bilateral. ¿Cuál es el fármaco responsable y el mecanismo toxicológico?",
                    [
                        "Isoniacida por déficit de vitamina B12",
                        "Rifampicina por depósito pigmentario retiniano",
                        "Pirazinamida por cristales de ácido úrico en córnea",
                        "Etambutol por neuritis óptica retrobulbar (requiere suspensión inmediata y valoración oftalmológica)",
                    ],
                    3,
                    "La neuritis óptica retrobulbar con discromatopsia rojo-verde y disminución de agudeza visual es la toxicidad clásica del etambutol.",
                ),
                preg(
                    "Una mujer de 35 años que toma anticonceptivos orales combinados y warfarina por válvula protésica iniciará tratamiento con rifampicina por tuberculosis pulmonar. ¿Qué efecto farmacocinético crítico debes anticipar?",
                    [
                        "La rifampicina inhibe el CYP450 y eleva peligrosamente el INR a >10",
                        "La rifampicina es un potente inductor del CYP450 que reduce drásticamente el efecto de la warfarina (caída del INR) y provoca falla de los anticonceptivos hormonales",
                        "La rifampicina no interactúa con ningún medicamento hepático",
                        "Solo provoca coloración naranja de la orina sin relevancia farmacológica",
                    ],
                    1,
                    "Al inducir potentemente el CYP450, la rifampicina exige estrecho monitoreo y ajuste al alza de warfarina (o puente alternativo) y cambio a método anticonceptivo de barrera o no hormonal.",
                ),
                preg(
                    "Un paciente de 38 años con diagnóstico reciente de VIH (CD4 80 células/µL) consulta por 3 semanas de disnea progresiva, tos seca, fiebre y saturación que cae de 92 % en reposo a 82 % al caminar 10 metros. Radiografía con infiltrado intersticial bilateral en vidrio despulido, DHL de 680 U/L y gasometría en aire ambiente con PaO2 61 mmHg. ¿Cuál es el diagnóstico y tratamiento inicial correcto?",
                    [
                        "Neumonía por Pneumocystis jirovecii; iniciar trimetoprim-sulfametoxazol dosis altas más prednisona sistémica porque la PaO2 es <70 mmHg",
                        "Tuberculosis latente; iniciar isoniacida sola",
                        "Absceso pulmonar anaerobio; iniciar metronidazol solo",
                        "Aspergiloma simple; solo observación ambulatoria",
                    ],
                    0,
                    "VIH con CD4 <200, hipoxemia desproporcionada al esfuerzo, vidrio despulido y DHL alta son clásicos de PCP; PaO2 <70 mmHg (o A-a >=35) obliga a añadir prednisona para disminuir mortalidad.",
                ),
                preg(
                    "Un hombre de 58 años con alcoholismo crónico y gingivitis severa consulta por 3 semanas de fiebre, mal estado general y expectoración abundante de olor pútrido fétido. La radiografía muestra una cavidad de 5 cm con nivel hidroaéreo en el segmento superior del lóbulo inferior derecho; tres BAAR y Xpert MTB/RIF resultan negativos. ¿Cuál es el diagnóstico y esquema empírico más apropiado?",
                    [
                        "Tuberculosis MDR; iniciar bedaquilina",
                        "Neumonía por Mycoplasma; azitromicina 3 días",
                        "Absceso pulmonar por aspiración (flora polimicrobiana/anaerobios); iniciar ampicilina-sulbactam o clindamicina",
                        "Coccidioidomicosis aguda; fluconazol 5 días",
                    ],
                    2,
                    "Esputo pútrido, antecedente de riesgo de aspiración y caverna con nivel hidroaéreo en segmento declive con estudios negativos para TB confirman absceso pulmonar anaerobio.",
                ),
                preg(
                    "¿Qué paciente con prueba de tuberculina (PPD) positiva debe considerarse positivo a partir de un umbral de induración >=5 mm?",
                    [
                        "Un estudiante universitario sano de 22 años sin contactos ni viajes",
                        "Un residente de medicina sano de 26 años sin contacto reciente",
                        "Un paciente con hipertensión controlada sin inmunosupresión",
                        "Una persona que vive con VIH, un contacto cercano reciente de un caso bacilífero o un paciente que recibirá terapia anti-TNF-alfa",
                    ],
                    3,
                    "El punto de corte >=5 mm se aplica a inmunocomprometidos (VIH, anti-TNF, esteroides crónicos, trasplante), contactos recientes de TB activa y lesiones fibróticas en radiografía.",
                ),
            ],
            "caso": {
                "titulo": "Sintomático respiratorio diabético con cavitación apical y vigilancia de DILI",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a urgencias un hombre de 53 años con diabetes mellitus tipo 2 (HbA1c 10.4 %) por 6 semanas de tos productiva con estrías de sangre, fiebre vespertina y pérdida de 8 kg. La radiografía de tórax muestra una caverna de paredes gruesas en el lóbulo superior derecho con infiltrado satélite. TA 118/74 mmHg, FC 94/min, FR 20/min, SpO2 94 %. ¿Cuál es tu conducta inmediata de bioseguridad y diagnóstico?",
                        "opciones": [
                            {
                                "t": "Mantenerlo en cama compartida con cubre-bocas quirúrgico para el personal e iniciar moxifloxacino empírico mientras esperas el cultivo en 6 semanas",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error triple grave: sin presión negativa ni respirador N95 expones a contagio aéreo a todo el piso, y usar moxifloxacino empírico enmascara la TB y genera resistencia a quinolonas.",
                            },
                            {
                                "t": "Instaurar aislamiento aéreo inmediato (presión negativa y respirador N95 para personal), solicitar BAAR seriado ×3, Xpert MTB/RIF Ultra, cultivo, PFH basales y prueba de VIH",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Conducta sobresaliente: protege al equipo desde el minuto uno, aplica el algoritmo diagnóstico moderno (BAAR + Xpert Ultra + cultivo), verifica función hepática basal y tamiza VIH.",
                            },
                            {
                                "t": "Solicitar solo PPD y, si sale positivo, iniciar isoniacida en monoterapia por 6 meses",
                                "ok": False,
                                "ir": "n1",
                                "fb": "El PPD no distingue TB activa de latente y dar isoniacida sola ante una caverna bacilífera garantiza fracaso y resistencia adquirida.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "En dos horas el laboratorio reporta BAAR +++ y Xpert MTB/RIF Ultra positivo para Mycobacterium tuberculosis SIN resistencia detectada a rifampicina. Prueba de VIH negativa, ALT 28 U/L, AST 30 U/L, bilirrubina total 0.7 mg/dL, creatinina 0.9 mg/dL. ¿Qué esquema terapéutico y coadyuvante debes indicar siguiendo la NOM-006-SSA2-2013?",
                        "opciones": [
                            {
                                "t": "Iniciar esquema primario acortado TAES: fase intensiva 2HRZE (60 dosis diarias L–S) seguida de fase de sostén 4HR (45 dosis 3×/semana), añadir piridoxina 25–50 mg/d por diabetes mellitus y optimizar control glucémico",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Prescripción exacta: cubre los 4 fármacos de primera línea bajo TAES, previene neuropatía por isoniacida con piridoxina (obligatoria en DM) y ataca el descontrol glucémico que empeora el pronóstico.",
                            },
                            {
                                "t": "Iniciar solo rifampicina y etambutol por 6 meses porque la diabetes contraindica isoniacida y pirazinamida",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: la diabetes no contraindica H ni Z; omitir los dos fármacos bactericidas principales dispara la tasa de fracaso y recaída.",
                            },
                            {
                                "t": "Indicar esquema autoadministrado sin TAES y dar el alta del aislamiento aéreo mañana mismo tras la primera dosis",
                                "ok": False,
                                "ir": "n2",
                                "fb": "El paciente es altamente bacilífero (BAAR +++): requiere TAES para garantizar adherencia y mantener aislamiento hasta >=2 semanas de tratamiento efectivo, mejoría clínica y 3 baciloscopías negativas.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "A los 18 días de iniciar 2HRZE (en seguimiento ambulatorio estricto) el paciente acude refiriendo náusea constante, dos episodios de vómito y dolor sordo en hipocondrio derecho. Sus pruebas hepáticas reportan ALT 165 U/L (LSN 40 -> 4.1×), AST 152 U/L y bilirrubina total 1.9 mg/dL. ¿Cuál es la conducta clínica segura ahora?",
                        "opciones": [
                            {
                                "t": "No suspender ningún medicamento porque las transaminasas aún no llegan a 5 veces el límite superior normal",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Trampa mortal: el umbral de 5× aplica solo en pacientes ASINTOMÁTICOS. Con síntomas digestivos (náusea, vómito, dolor en HCD), el punto de corte para suspender es >=3× LSN.",
                            },
                            {
                                "t": "Suspender de inmediato H, R y Z por DILI (>=3× LSN con síntomas), descartar otras causas de hepatitis, evaluar esquema puente no hepatotóxico por su alta carga bacilar y reintroducir secuencialmente al bajar ALT/AST <2× LSN",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Manejo ejemplar de la hepatotoxicidad por antifímicos: aplica correctamente la regla 3× con síntomas, protege al paciente de falla hepática aguda y planifica la reintroducción segura.",
                            },
                            {
                                "t": "Suspender definitivamente todos los antifímicos para siempre y darlo por curado con 18 días de tratamiento",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Abandonar el tratamiento a los 18 días provocará reactivación grave, contagio familiar y riesgo de TB farmacorresistente.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras suspender H, R y Z con puente temporal de etambutol y levofloxacino, las transaminasas se normalizan en 10 días. Se reintroducen secuencialmente rifampicina e isoniacida con excelente tolerancia (omitiendo pirazinamida y ajustando la duración total a 9 meses bajo TAES), logrando conversión bacteriológica negativa y curación completa.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(3, build_lessons(), anio="R1")
