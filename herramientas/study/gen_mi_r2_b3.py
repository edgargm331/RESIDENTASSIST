"""Generador de Medicina Interna R2 Bloque 3: Gastroenterología y Hepatología Intermedia.
Produce apps/study/galeria/mi-r2-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r2-b3-svg-eii",
        "Enfermedad inflamatoria intestinal: Crohn vs CUCI y terapia",
        "Diferenciación · Calprotectina · Truelove-Witts / rescate · Tamizaje prebiológico",
        [
            (
                "CROHN vs CUCI",
                "Transmural salteado (boca a ano) vs mucosa continua rectal",
                "Crohn: granulomas no caseificantes, fístulas/estenosis, tabaquismo empeora. CUCI: mucosa continua desde recto, criptitis/abscesos crípticos, p-ANCA, tabaco paradójico.",
            ),
            (
                "CUCI GRAVE AGUDA",
                "Truelove-Witts >=6 evac. con sangre + toxicidad sistémica",
                "Hospitalizar: esteroide IV, HBPM obligatoria, descartar C. difficile/CMV, Rx abdomen. Evaluar día 3 (Oxford): rescate con infliximab o ciclosporina vs colectomía.",
            ),
            (
                "TERAPIA ESCALONADA",
                "5-ASA en CUCI; esteroides SOLO inducción; biológicos/JAK",
                "Nunca usar esteroides de mantenimiento. Tiopurinas/MTX ahorradores. Anti-TNF en Crohn fistulizante y CUCI grave; vedolizumab, ustekinumab, risankizumab e iJAK.",
            ),
            (
                "SEGURIDAD / VIGILANCIA",
                "Tamizaje TB/VHB prebiológico y displasia colonoscópica",
                "Antes de biológicos/iJAK: IGRA/PPD + Rx tórax y serología completa VHB (HBsAg/anti-HBc/anti-HBs). Colonoscopía desde 8 años del diagnóstico (anual si CEP).",
            ),
        ],
        nota="Descartar siempre infección (C. difficile y CMV) antes de escalar inmunosupresión y jamás omitir tromboprofilaxis en el brote hospitalizado.",
    )
    write_clinical_svg(
        "mi-r2-b3-svg-masld-oh",
        "MASLD/MASH y hepatopatía asociada al alcohol (ALD)",
        "Nomenclatura SLD · FIB-4 -> FibroScan · Resmetirom/estatinas · Maddrey/Lille en HAA",
        [
            (
                "SLD / MASLD / MetALD",
                "Esteatosis + >=1 factor cardiometabólico y consumo de OH",
                "MASLD: <20 g/d mujeres o <30 g/d hombres. MetALD: 20–50 (M) / 30–60 (H) g/d. Principal causa de muerte en MASLD no cirrótica: enfermedad cardiovascular.",
            ),
            (
                "FIBROSIS EN 2 PASOS",
                "FIB-4 (<1.3 bajo, 1.3–2.67 intermedio) -> FibroScan (kPa)",
                "FIB-4 <1.3 (<2.0 si >=65 a) descarta fibrosis avanzada. Intermedio/alto -> elastografía: <8 kPa bajo riesgo; >=8–12 kPa fibrosis significativa/avanzada -> hepatología.",
            ),
            (
                "MANEJO MASLD/MASH",
                "Pérdida ponderal >=7–10 %, aGLP-1, resmetirom y estatinas",
                "Bajar >=7–10 % resuelve MASH y mejora fibrosis. Pioglitazona/aGLP-1/iSGLT2 en DM2; resmetirom en MASH F2–F3. Estatinas SEGURAS y recomendadas en cirrosis compensada.",
            ),
            (
                "HEPATITIS ALCOHÓLICA",
                "AST/ALT >2 (<300–400), Maddrey >=32 / MELD >20 y Lille",
                "Descartar infección activa primero -> prednisolona 40 mg/d × 28 d. Reevaluar día 7 con Lille: <0.45 continuar; >=0.45 suspender. Abstinencia y nutrición 35–40 kcal/kg/d.",
            ),
        ],
        nota="Las estatinas reducen eventos cardiovasculares y no están contraindicadas en MASLD; en hepatitis alcohólica grave el índice de Lille al día 7 decide si continuar esteroide.",
    )
    write_clinical_svg(
        "mi-r2-b3-svg-hepatitis-autoinmune",
        "Hepatitis virales crónicas (VHB/VHC) y hepatopatías autoinmunes",
        "Análogos VHB · Reactivación · AAD pangenotípicos VHC · HAI, CBP y CEP",
        [
            (
                "VHB CRÓNICA",
                "Fases HBeAg+/-, entecavir/TDF/TAF y profilaxis anti-CD20",
                "Tratar si cirrosis con ADN-VHB+ o hepatitis inmunoactiva. Antes de rituximab/inmunosupresión: tamizar HBsAg y anti-HBc; profilaxis antiviral evita reactivación mortal.",
            ),
            (
                "VHC CRÓNICA",
                "Tamizaje universal + ARN-VHC -> curación >95 % con AAD",
                "Sofosbuvir/velpatasvir (12 sem) o glecaprevir/pibrentasvir (8 sem; evitar IP en Child B/C). RVS12 = curación. Si F3/F4 previa, mantener vigilancia semestral de CHC.",
            ),
            (
                "HAI (AUTOINMUNE)",
                "IgG alta, ANA/ASMA (tipo 1) o LKM1 (tipo 2) + biopsia",
                "Biopsia: hepatitis de interfaz linfoplasmocitaria. Inducción con prednisona + azatioprina diferida (verificar TPMT/bilirrubina). Meta: normalizar ALT e IgG.",
            ),
            (
                "CBP vs CEP",
                "AMA+ en mujeres (AUDC) vs cuentas de rosario + CUCI",
                "CBP: mujeres, prurito, FA alta, AMA+ >95 % -> AUDC 13–15 mg/kg/d. CEP: varones con CUCI, colangio-RM 'cuentas de rosario', alto riesgo de colangiocarcinoma y CCR.",
            ),
        ],
        nota="Nunca inicies rituximab o quimioterapia inmunosupresora sin HBsAg y anti-HBc total; en VHC curada con cirrosis previa la vigilancia de CHC no se suspende.",
    )
    write_clinical_svg(
        "mi-r2-b3-svg-cirrosis-avanzada",
        "Complicaciones avanzadas de la cirrosis y trasplante hepático",
        "SHR-LRA (ICA 2024) · Hidrotórax · SHP vs HPP · CHC (LI-RADS/BCLC) · MELD 3.0",
        [
            (
                "SHR-LRA (ICA 2024)",
                "Exclusión sin respuesta a albúmina -> terlipresina/NE",
                "Cirrosis + ascitis + LRA sin choque, nefrotóxicos ni nefropatía estructural, refractaria a albúmina 1 g/kg/d. Terlipresina (vigilar edema pulmonar) o NE + albúmina IV.",
            ),
            (
                "HIDROTÓRAX HEPÁTICO",
                "Derrame derecho >80 %: NUNCA sonda endopleural",
                "Paso de ascitis por defectos diafragmáticos. Descartar empiema bacteriano espontáneo. Sonda pleural causa pérdida masiva proteica/electrolítica -> diuréticos, toracocentesis, TIPS.",
            ),
            (
                "SHP vs HPP",
                "Platipnea/shunt (burbujas) vs HT pulmonar precapilar",
                "SHP: vasodilatación intrapulmonar, ortodeoxia, burbujas tardías (3–6 ciclos) -> cura con trasplante. HPP: mPAP >20 + RVP >2 UW -> grave refractaria contraindica trasplante.",
            ),
            (
                "CHC Y TRASPLANTE",
                "USG+AFP c/6 m · LI-RADS 5 · BCLC · MELD 3.0 >=15 / Milán",
                "TC/RM trifásica: realce arterial + lavado portal = LI-RADS 5. Referir a trasplante con MELD-Na/MELD 3.0 >=15, descompensación o CHC en Milán (1 <=5 cm o <=3 <=3 cm).",
            ),
        ],
        nota="Dos prohibiciones absolutas en cirrosis avanzada: sonda endopleural en hidrotórax hepático no empiematoso y terlipresina ante hipoxemia o sobrecarga respiratoria.",
    )
    write_clinical_svg(
        "mi-r2-b3-svg-malabsorcion-pancreas",
        "Malabsorción, enfermedad celíaca, SIBO y pancreatitis crónica",
        "Esteatorrea · Anti-tTG sin suspender gluten · Aliento/rifaximina · TIGAR-O y PERT",
        [
            (
                "MALABSORCIÓN",
                "Grasa fecal, elastasa-1 y déficit topográfico de nutrientes",
                "Duodeno/yeyuno: hierro, folato, calcio y vitaminas A, D, E, K. Íleon terminal: B12 y sales biliares. Diferenciar maldigestión pancreática vs enteropatía mucosa.",
            ),
            (
                "ENFERMEDAD CELÍACA",
                "Anti-tTG IgA + IgA total SIN suspender gluten + Marsh",
                "Confirmar con >=4–6 biopsias duodenales (atrofia vellositaria Marsh 3). Dieta estricta sin gluten de por vida. Vigilar dermatitis herpetiforme y celíaca refractaria/EATL.",
            ),
            (
                "SIBO / IMO",
                "Hipomotilidad o cirugía -> aliento glucosa/lactulosa",
                "Aumento H2 >=20 ppm en <=90 min o CH4 >=10 ppm. Rifaximina 550 mg c/8 h × 14 días (+ neomicina si metano) y corregir causa anatómica o motora subyacente.",
            ),
            (
                "PANCREATITIS CRÓNICA",
                "TIGAR-O, calcificaciones, DM tipo 3c e IPE (PERT)",
                "Alcohol y tabaco sinérgicos. Elastasa fecal <200 mcg/g confirma IPE -> PERT 40,000–50,000 UI lipasa CON cada comida. DM 3c lábil (falta glucagón). Suspender OH y tabaco.",
            ),
        ],
        nota="Nunca indiques dieta sin gluten antes de tomar serología y biopsia duodenal; en pancreatitis crónica las enzimas se ingieren DURANTE cada comida y colación.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b3-enfermedad-inflamatoria-intestinal",
            "titulo": "Enfermedad inflamatoria intestinal (EII)",
            "anio": "R2",
            "bloque": 3,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Diferenciación clínico-endoscópica e histológica entre enfermedad de Crohn y CUCI, calprotectina fecal, Truelove-Witts y rescate en CUCI grave aguda, terapia escalonada con tamizaje prebiológico TB/VHB y vigilancia de displasia.",
            "minutos": 18,
            "preguntaInicial": "Ingresa un varón de 29 años con CUCI extensa que refiere 9 evacuaciones sanguinolentas al día, temperatura de 38.4 °C, FC 112 lpm, Hb 9.6 g/dL y PCR 68 mg/L: ¿qué paquete hospitalario inmediato debes activar y qué criterio al día 3 define el rescate con infliximab o colectomía?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La enfermedad inflamatoria intestinal (EII), que engloba a la colitis ulcerosa crónica idiopática (CUCI) y a la enfermedad de Crohn, representa un desafío diagnóstico y terapéutico de alta frecuencia en el piso y la consulta de Medicina Interna R2. Ambas entidades surgen de una respuesta inmune mucosa desregulada frente a la microbiota intestinal en huéspedes genéticamente susceptibles, pero muestran diferencias anatómicas, histológicas y evolutivas decisivas. Dominar la distinción entre Crohn y CUCI, interpretar biomarcadores como la calprotectina fecal, manejar sin demora la CUCI grave aguda, seleccionar la terapia escalonada moderna tras un tamizaje infeccioso riguroso y vigilar las complicaciones extraintestinales y neoplásicas define el estándar actual del internista.",
                "secciones": [
                    {
                        "titulo": "Diferenciación clínica, endoscópica e histológica entre enfermedad de Crohn y CUCI",
                        "rotulos": [
                            "Extensión anatómica y profundidad",
                            "Complicaciones murales y clínicas",
                            "Hallazgos endoscópicos e histología",
                            "Serología y efecto paradójico del tabaco",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-eii-crohn-cuci",
                            "Comparación anatómica, endoscópica e histológica entre enfermedad de Crohn (transmural salteada) y CUCI (mucosa continua desde el recto).",
                        ),
                        "puntos": [
                            "La enfermedad de Crohn afecta cualquier segmento desde la boca hasta el ano con predominio ileocecal, lesiones salteadas y respeto rectal frecuente; su inflamación es transmural y compromete todas las capas de la pared. La colitis ulcerosa crónica idiopática (CUCI) se limita al colon con afección mucosa y submucosa continua y simétrica que inicia siempre en el recto y asciende como proctitis, colitis izquierda o pancolitis.",
                            "La profundidad transmural explica que la enfermedad de Crohn genere estenosis fibrosantes con suboclusión, úlceras penetrantes, abscesos intraabdominales, fístulas enteroentéricas o enterocutáneas y enfermedad perianal compleja. En cambio, la inflamación superficial de la CUCI se manifiesta predominantemente con rectorragia, tenesmo, urgencia evacuatoria y diarrea mucosanguinolenta, con bajo riesgo de fístulas o estenosis.",
                            "En la ileocolonoscopía, Crohn muestra úlceras aftoides, fisuras longitudinales profundas y mucosa en empedrado alternando con zonas sanas; su histología presenta inflamación focal transmural y granulomas epitelioides no caseificantes en 25–30 % de las biopsias. La CUCI exhibe eritema confluente, pérdida del patrón vascular, friabilidad, microúlceras y pseudopólipos, con distorsión de criptas, plasmocitosis basal, criptitis y abscesos crípticos mucosos.",
                            "Los anticuerpos séricos no diagnostican la EII por sí solos, aunque p-ANCA suele asociarse a CUCI y ASCA a Crohn. Un contraste epidemiológico decisivo es el tabaquismo: fumar agrava notablemente los brotes, la necesidad de cirugía y la recurrencia posoperatoria en Crohn, mientras que en CUCI muestra un efecto paradójico y los brotes frecuentemente afloran tras suspender el cigarrillo.",
                        ],
                    },
                    {
                        "titulo": "Abordaje diagnóstico, exclusión de imitadores y papel de la calprotectina fecal",
                        "rotulos": [
                            "Ileocolonoscopía y exclusión de imitadores",
                            "Calprotectina fecal: diagnóstico y meta",
                            "Estudio de intestino delgado y pelvis",
                            "Clasificación fenotípica de Montreal",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-eii",
                            "Esquema diagnóstico y terapéutico de la EII: biomarcadores fecales, diferenciación fenotípica y decisiones clínicas prioritarias.",
                        ),
                        "puntos": [
                            "El diagnóstico de EII integra clínica crónica (>4 semanas), laboratorio, endoscopía, histología e imagen mediante ileocolonoscopía completa con biopsias escalonadas (o rectosigmoidoscopía sin preparación en brotes graves). Antes de confirmar EII o atribuir deterioro a un brote puro, descarta bacterias invasoras, amebiasis, Clostridioides difficile (algoritmo de dos pasos), sobreinfección por citomegalovirus (inmunohistoquímica en biopsia rectal), colitis isquémica, AINEs e inmunoterapia.",
                            "La calprotectina fecal es una proteína neutrofílica estable en heces y el biomarcador no invasivo de mayor rendimiento en EII. Valores <50 mcg/g descartan inflamación mucosa orgánica y diferencian síndrome de intestino irritable de EII con alta sensibilidad; durante el seguimiento bajo tratamiento (estrategia treat-to-target STRIDE-II), concentraciones <100–150 mcg/g correlacionan estrechamente con curación mucosa.",
                            "Porque la enfermedad de Crohn compromete con frecuencia segmentos proximales al alcance del colonoscopio, todo paciente requiere entero-resonancia magnética (entero-RM, preferida en jóvenes al evitar radiación) o entero-TC para mapear extensión, actividad transmural y estenosis. Ante sospecha de enfermedad perianal fistulizante o absceso, la resonancia magnética pélvica contrastada es el estudio anatómico de elección.",
                            "Estratificar desde el inicio con la clasificación de Montreal orienta pronóstico y terapia: en CUCI define extensión (E1 proctitis, E2 izquierda, E3 pancolitis) y gravedad; en Crohn clasifica edad al diagnóstico (A1–A3), localización (L1 ileal, L2 colónica, L3 ileocolónica, L4 alta) y comportamiento (B1 inflamatorio, B2 estenosante, B3 penetrante, con modificador p si existe enfermedad perianal).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 27 años con diarrea crónica no sanguinolenta de 5 meses de evolución, dolor en fosa iliaca derecha y pérdida de 5 kg presenta calprotectina fecal de 680 mcg/g, PCR elevada y anemia ferropénica. ¿Cuál es la interpretación de la calprotectina y el estudio diagnóstico inicial más apropiado?",
                            "respuesta": "Una calprotectina fecal de 680 mcg/g confirma inflamación mucosa intestinal orgánica y descarta un trastorno funcional como intestino irritable. Tras excluir infección en coprocultivo/C. difficile, el paso inicial de elección es la ileocolonoscopía con biopsias segmentarias complementada con entero-RM si se sospecha afección ileal o de intestino delgado por enfermedad de Crohn.",
                        },
                    },
                    {
                        "titulo": "Índices de actividad y urgencia hospitalaria: CUCI grave aguda",
                        "rotulos": [
                            "Criterios de Truelove-Witts en ASUC",
                            "Paquete hospitalario y prohibiciones",
                            "Criterios de Oxford al día 3",
                            "Rescate médico vs colectomía e índices",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-eii",
                            "Algoritmo de manejo intrahospitalario de la colitis ulcerosa grave aguda según Truelove-Witts y criterios de rescate al tercer día.",
                        ),
                        "puntos": [
                            "La colitis ulcerosa grave aguda (ASUC) es una urgencia que exige hospitalización inmediata y comanejo desde el día uno con gastroenterología y cirugía colorrectal. Se define por los criterios de Truelove-Witts: >=6 evacuaciones sanguinolentas diarias más al menos un dato de toxicidad sistémica —fiebre >37.8 °C, frecuencia cardiaca >90 lpm, hemoglobina <10.5 g/dL, o VSG >30 mm/h (PCR >30 mg/L).",
                            "Al ingreso inicia esteroides IV (hidrocortisona 100 mg c/6–8 h o metilprednisolona 60 mg/día), reposición hídrica y de K+/Mg2+, tromboprofilaxis obligatoria con HBPM (el brote grave multiplica el riesgo de TEV y la HBPM NO agrava la rectorragia), rectosigmoidoscopía temprana para CMV, descarte de C. difficile y radiografía abdominal para vigilar megacolon tóxico (colon transverso >6 cm). Prohíbe opioides, antidiarreicos, anticolinérgicos y AINEs.",
                            "La respuesta al esteroide IV se evalúa objetivamente al tercer día con los criterios de Oxford (Travis): >8 evacuaciones diarias, o 3–8 evacuaciones diarias con PCR >45 mg/L, predicen 85 % de fracaso al esteroide y necesidad de colectomía. Prolongar esteroides IV más de 5–7 días sin mejoría solo incrementa sepsis y mortalidad perioperatoria.",
                            "En pacientes refractarios al día 3 sin perforación, sangrado masivo ni megacolon refractario, indica rescate con infliximab (5 mg/kg IV, evaluando dosis acelerada si hipoalbuminemia grave) o ciclosporina IV (2 mg/kg/día; evitar si hipocolesterolemia o hipomagnesemia). Si falla el rescate en 5–7 días procede colectomía subtotal con ileostomía. En consulta, la actividad se cuantifica con el índice de Mayo en CUCI y con CDAI o Harvey-Bradshaw en Crohn.",
                        ],
                    },
                    {
                        "titulo": "Terapia escalonada: aminosalicilatos, esteroides e inmunomoduladores",
                        "rotulos": [
                            "5-ASA: pilar en CUCI leve a moderada",
                            "Esteroides: solo inducción y budesonida",
                            "Tiopurinas: TPMT/NUDT15 y seguridad",
                            "Metotrexato en enfermedad de Crohn",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-eii-crohn-cuci",
                            "Correlación entre localización anatómica de la EII y selección racional de 5-ASA, esteroides tópicos/sistémicos e inmunomoduladores.",
                        ),
                        "puntos": [
                            "Los aminosalicilatos (5-ASA, principalmente mesalazina) son primera línea para inducción y mantenimiento de la CUCI leve a moderada: supositorios en proctitis y combinación de mesalazina oral (2.4–4.8 g/día) con enemas en colitis izquierda o extensa. Por el contrario, los 5-ASA no han demostrado eficacia para mantener la remisión en la enfermedad de Crohn y nunca deben retrasar tratamientos efectivos.",
                            "Los corticosteroides sistémicos (prednisona 40 mg/día con descenso en 8 semanas o esteroide IV en brotes graves) se emplean EXCLUSIVAMENTE para inducir remisión y JAMÁS como mantenimiento; requerir dos o más ciclos anuales define corticodependencia. Como alternativa con alto primer paso hepático y menor toxicidad sistémica, la budesonida ileocecal (9 mg/día) sirve en Crohn ileocecal leve y la budesonida MMX colónica en CUCI refractaria a 5-ASA.",
                            "Las tiopurinas (azatioprina 2–2.5 mg/kg/día o 6-mercaptopurina 1–1.5 mg/kg/día) ahorran esteroides, mantienen remisión y reducen la inmunogenicidad combinadas con anti-TNF (ensayo SONIC), pero tardan 8–12 semanas y no sirven en agudo. Antes de iniciarlas evalúa TPMT y NUDT15 para evitar mielosupresión letal, y vigila biometría hemática, PFH, pancreatitis idiosincrásica y riesgo aumentado de linfoma y cáncer cutáneo no melanoma.",
                            "El metotrexato subcutáneo o intramuscular (25 mg/semana en inducción y 15 mg/semana en mantenimiento, siempre con ácido fólico) es un ahorrador de esteroides efectivo en enfermedad de Crohn, aunque no demostró superioridad para mantener CUCI. Es estrictamente teratogénico y requiere anticoncepción segura en mujeres en edad fértil.",
                        ],
                    },
                    {
                        "titulo": "Terapias biológicas, moléculas pequeñas y tamizaje infeccioso obligatorio",
                        "rotulos": [
                            "Anti-TNF y monitorización terapéutica",
                            "Vedolizumab y anti-IL-12/23 o IL-23",
                            "Inhibidores JAK y moduladores S1P",
                            "Tamizaje TB/VHB y vacunación segura",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-eii",
                            "Selección racional de terapias biológicas y moléculas pequeñas en EII junto con la lista de verificación de tamizaje infeccioso pretratamiento.",
                        ),
                        "puntos": [
                            "Los anticuerpos anti-TNF (infliximab IV, adalimumab SC) son terapia de elección en Crohn fistulizante o perianal (siempre tras drenaje quirúrgico y sedales en abscesos) y en el rescate de CUCI grave aguda. La monitorización terapéutica de niveles séricos y anticuerpos antifármaco diferencia pérdida de respuesta farmacocinética (niveles bajos sin anticuerpos -> intensificar dosis) de inmunogenicidad (anticuerpos altos -> cambiar de fármaco).",
                            "Entre los biológicos con perfil infeccioso sobresaliente destacan vedolizumab (anti-integrina alfa4-beta7 selectivo del tráfico linfocitario intestinal, ideal en adultos mayores o alto riesgo infeccioso) y los inhibidores de interleucinas ustekinumab (anti-IL-12/23 p40) o los agentes selectivos anti-IL-23 p19 (risankizumab, mirikizumab, guselkumab), muy efectivos en inducción y mantenimiento con baja inmunogenicidad.",
                            "Las moléculas pequeñas orales en CUCI moderada-grave y Crohn refractario incluyen inhibidores JAK (tofacitinib, upadacitinib), de inicio muy rápido y sin inmunogenicidad pero con riesgo de herpes zóster (indicar vacuna recombinante), dislipidemia y eventos cardiovasculares/TEV en >65 años o fumadores; los moduladores S1P (ozanimod, etrasimod) requieren ECG y evaluación oftalmológica basal.",
                            "Antes de iniciar cualquier biológico o iJAK es obligatorio tamizar: 1) tuberculosis latente con IGRA (preferido en vacunados con BCG) o PPD más Rx tórax (si positiva, dar quimioprofilaxis 3–4 semanas antes del biológico); y 2) VHB completa (HBsAg, anti-HBc total y anti-HBs; si HBsAg+ dar profilaxis con entecavir/tenofovir), además de VHC y VIH. Actualiza vacunas inactivadas (influenza, neumococo, VHB, VPH, zóster recombinante) y prohíbe vacunas vivas atenuadas bajo inmunosupresión.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 42 años con enfermedad de Crohn ileocolónica corticodependiente y fístula perianal compleja iniciará infliximab + azatioprina. Su serología muestra HBsAg positivo, anti-HBc positivo, ALT normal e IGRA negativo con radiografía de tórax normal. ¿Cuál es la conducta de seguridad obligatoria antes de administrar la primera infusión?",
                            "respuesta": "Al ser portador de VHB (HBsAg positivo), tiene alto riesgo de reactivación hepática potencialmente mortal bajo anti-TNF. Debes solicitar ADN-VHB basal e iniciar profilaxis antiviral con un análogo de alta barrera genética (entecavir, TDF o TAF) antes o al inicio de infliximab, manteniéndolo durante toda la terapia biológica y al menos 6–12 meses después de suspenderla.",
                        },
                    },
                    {
                        "titulo": "Manifestaciones extraintestinales, complicaciones quirúrgicas y vigilancia de displasia",
                        "rotulos": [
                            "Artropatías periféricas y axiales",
                            "Eritema nodoso vs pioderma gangrenoso",
                            "Afección ocular, CEP y riesgo de TEV",
                            "Vigilancia colonoscópica de displasia",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-hepatitis-autoinmune-biliar",
                            "Relación hepatobiliar extraintestinal de la EII, destacando la colangitis esclerosante primaria y su impacto en la vigilancia oncológica.",
                        ),
                        "puntos": [
                            "Hasta el 30–40 % de los pacientes con EII desarrollan manifestaciones extraintestinales. La artritis periférica tipo 1 (pauciarticular, grandes articulaciones) evoluciona paralela a la actividad intestinal, mientras que la tipo 2 (poliarticular, manos) y la espondiloartritis axial o sacroileítis siguen un curso independiente y responden mejor a terapia anti-TNF (evitando AINEs sistémicos que reactivan la EII).",
                            "En piel, el eritema nodoso (nódulos dolorosos pretibiales) acompaña al brote intestinal y remite al controlar la EII. En contraste, el pioderma gangrenoso (úlcera necrótica dolorosa con bordes violáceos socavados y fenómeno de patergia que empeora tras desbridamiento quirúrgico) evoluciona a menudo de manera independiente y requiere esteroides sistémicos o infliximab sin desbridamiento agresivo.",
                            "A nivel ocular, la epiescleritis es paralela al brote, mientras que la uveítis anterior y la escleritis son urgencias oftalmológicas independientes. En la esfera hepatobiliar destaca la colangitis esclerosante primaria (CEP, asociada sobre todo a pancolitis ulcerosa). Además, la EII duplica a triplica el riesgo de TEV (HBPM obligatoria al hospitalizar) y la afección ileal causa anemia ferropénica/B12, osteopenia y litiasis por oxalato.",
                            "La inflamación colónica prolongada eleva el riesgo de cáncer colorrectal asociado a colitis. Inicia colonoscopía de vigilancia con cromoendoscopía o alta definición a los 8 años del inicio de síntomas en CUCI izquierda o extensa y en Crohn con >=1/3 del colon afectado, repitiéndola cada 1–3 años según riesgo. Ante CEP concomitante, la vigilancia colonoscópica inicia desde el diagnóstico y se repite anualmente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferenciación operativa entre enfermedad de Crohn y CUCI",
                    "columnas": [
                        "Característica",
                        "Enfermedad de Crohn",
                        "CUCI",
                        "Implicación clínica clave",
                    ],
                    "filas": [
                        [
                            "Distribución y profundidad",
                            "Boca a ano, salteada, transmural (predominio ileocecal)",
                            "Continua desde recto, mucosa/submucosa colónica",
                            "Crohn causa fístulas/estenosis; CUCI causa rectorragia/tenesmo",
                        ],
                        [
                            "Endoscopía e histología",
                            "Úlceras aftoides/lineales, empedrado, granulomas no caseificantes",
                            "Eritema difuso, friabilidad, criptitis y abscesos crípticos",
                            "Siempre tomar biopsias escalonadas y descartar CMV/infecciones",
                        ],
                        [
                            "Tabaquismo y serología",
                            "Tabaquismo empeora gravemente; ASCA+",
                            "Efecto paradójico del tabaco; p-ANCA+",
                            "Suspensión de tabaco es intervención terapéutica obligatoria en Crohn",
                        ],
                        [
                            "Primera línea leve-moderada",
                            "Budesonida ileal (inducción) / escalar temprano si alto riesgo",
                            "5-ASA (mesalazina) oral + tópica en inducción y mantenimiento",
                            "5-ASA no mantiene Crohn; esteroides nunca son de mantenimiento",
                        ],
                        [
                            "Brote grave / terapia avanzada",
                            "Anti-TNF de elección en enfermedad fistulizante/perianal",
                            "Esteroide IV -> día 3 (Oxford): infliximab/ciclosporina o colectomía",
                            "Tamizaje obligatorio de TB latente (IGRA+Rx) y VHB antes de biológicos",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar biológicos anti-TNF o inhibidores JAK sin haber descartado tuberculosis latente (IGRA/PPD + Rx tórax) ni realizado serología completa de VHB (HBsAg y anti-HBc).",
                    "Omitir tromboprofilaxis farmacológica con HBPM en un paciente hospitalizado con brote grave de CUCI por temor infundado a empeorar la rectorragia.",
                    "Prolongar corticosteroides intravenosos más de 5–7 días en una CUCI grave aguda que cumple criterios de Oxford al día 3 sin pasar a terapia de rescate ni avisar a cirugía.",
                    "Mantener prednisona crónica como terapia de mantenimiento o desbridar quirúrgicamente un pioderma gangrenoso (riesgo de patergia severa).",
                ],
                "perlas": [
                    "Calprotectina fecal <50 mcg/g descarta inflamación mucosa orgánica frente a SII, y <100–150 mcg/g es meta no invasiva de remisión mucosa en EII.",
                    "En CUCI grave aguda (Truelove-Witts), la regla del día 3 de Oxford (>8 evacuaciones/d o 3–8 con PCR >45 mg/L) marca la decisión de rescate con infliximab/ciclosporina o colectomía.",
                    "Esteroides solo inducen remisión y jamás se usan como mantenimiento; los 5-ASA son pilar de CUCI pero no mantienen la remisión en enfermedad de Crohn.",
                    "Antes de iniciar biológicos o inhibidores JAK completa siempre IGRA/PPD + Rx tórax y serología VHB completa, y mantén HBPM en todo brote hospitalizado.",
                    "Si un paciente con EII desarrolla colangitis esclerosante primaria (CEP), la colonoscopía de vigilancia de displasia comienza al diagnóstico y se repite cada año.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al tercer bloque de Medicina Interna R2: Gastroenterología y Hepatología Intermedia. Iniciamos con la enfermedad inflamatoria intestinal, un campo donde la diferenciación precisa entre enfermedad de Crohn y CUCI, el manejo oportuno del brote grave hospitalizado y la seguridad de las terapias biológicas transforman el pronóstico de pacientes jóvenes.",
                "puentes": [
                    "Empecemos contrastando los sellos anatómicos, endoscópicos e histológicos que separan la inflamación transmural salteada de Crohn de la colitis mucosa continua de la CUCI.",
                    "Ahora integremos el abordaje diagnóstico práctico: cómo descartar infecciones imitadoras y aprovechar la calprotectina fecal como brújula no invasiva de inflamación mucosa.",
                    "Entremos al escenario hospitalario de mayor riesgo: la CUCI grave aguda, los criterios de Truelove-Witts, el paquete de ingreso y la decisión crítica del tercer día con criterios de Oxford.",
                    "Pasemos a la terapia escalonada convencional: dónde brillan los 5-ASA, por qué los esteroides nunca se usan de mantenimiento y cómo vigilar tiopurinas y metotrexato.",
                    "A continuación revisaremos biológicos anti-TNF, anti-integrinas, anti-interleucinas e inhibidores JAK, junto con el tamizaje obligatorio de tuberculosis latente y hepatitis B.",
                    "Cerraremos con las manifestaciones extraintestinales, la prevención de trombosis venosa y el calendario exacto de vigilancia colonoscópica de displasia colorrectal.",
                ],
                "cierre": "Consolida estas cuatro reglas de oro en EII: distingue siempre Crohn de CUCI y descarta infecciones; hospitaliza y rescata a tiempo la CUCI grave guiado por Truelove-Witts y Oxford; jamás uses esteroides de mantenimiento; y completa siempre el tamizaje de TB y VHB antes de cualquier biológico.",
            },
            "guias": [
                {
                    "nombre": "ACG Clinical Guideline Update: Ulcerative Colitis in Adults (Rubin et al., Am J Gastroenterol)",
                    "anio": 2025,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/40701556/",
                },
                {
                    "nombre": "ECCO Guidelines on Therapeutics in Ulcerative Colitis: Medical Treatment (Raine et al., J Crohns Colitis)",
                    "anio": 2022,
                    "url": "https://doi.org/10.1093/ecco-jcc/jjab178",
                },
                {
                    "nombre": "ACG Clinical Guideline: Management of Crohn's Disease in Adults (Lichtenstein et al., Am J Gastroenterol)",
                    "anio": 2018,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/29610756/",
                },
                {
                    "nombre": "ECCO Guidelines on Prevention, Diagnosis and Management of Infections in IBD (Kucharzik et al.)",
                    "anio": 2021,
                    "url": "https://www.ecco-ibd.eu/publications/ecco-guidelines-science.html",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué diferencias anatómicas e histológicas distinguen enfermedad de Crohn de CUCI?",
                    "Crohn: boca a ano, lesiones salteadas, inflamación transmural, granulomas no caseificantes y fístulas/estenosis. CUCI: continua desde recto, solo mucosa/submucosa, criptitis y abscesos crípticos.",
                ),
                card(
                    "¿Cuál es el efecto del tabaquismo sobre la enfermedad de Crohn vs la CUCI?",
                    "En Crohn el tabaquismo empeora los brotes, la necesidad de cirugía y las recurrencias; en CUCI ejerce un efecto paradójico y los brotes suelen aparecer tras dejar de fumar.",
                ),
                card(
                    "¿Qué utilidad clínica tiene la calprotectina fecal en la evaluación de diarrea crónica y EII?",
                    "Valores <50 mcg/g descartan inflamación orgánica (diferencian SII de EII) y valores <100–150 mcg/g en seguimiento correlacionan con curación mucosa.",
                ),
                card(
                    "¿Cómo se define la colitis ulcerosa grave aguda según los criterios de Truelove-Witts?",
                    ">=6 evacuaciones sanguinolentas/día más >=1 signo sistémico: fiebre >37.8 °C, FC >90 lpm, Hb <10.5 g/dL, o VSG >30 mm/h (PCR >30 mg/L).",
                ),
                card(
                    "¿Qué son los criterios de Oxford al día 3 de esteroide IV en CUCI grave aguda?",
                    ">8 evacuaciones/día o 3–8 evacuaciones/día con PCR >45 mg/L: predicen ~85 % de falla al esteroide e indican rescate (infliximab o ciclosporina) o colectomía.",
                ),
                card(
                    "¿Debe administrarse tromboprofilaxis con HBPM a un paciente hospitalizado con CUCI grave sanguinolenta?",
                    "Sí, es obligatoria. El brote inflamatorio eleva notablemente el riesgo de TEV y la HBPM profiláctica es segura sin incrementar la rectorragia mayor.",
                ),
                card(
                    "¿Cuál es el papel de los aminosalicilatos (5-ASA) en CUCI frente a enfermedad de Crohn?",
                    "Son primera línea en inducción y mantenimiento de CUCI leve a moderada (oral + tópico), pero no son eficaces para mantener la remisión en enfermedad de Crohn.",
                ),
                card(
                    "¿Cuándo deben utilizarse corticosteroides sistémicos como terapia de mantenimiento en EII?",
                    "Nunca. Los esteroides solo sirven para inducir remisión; su necesidad repetida define corticodependencia e indica escalar a inmunomoduladores o terapias avanzadas.",
                ),
                card(
                    "¿Qué biológicos son primera elección en enfermedad de Crohn fistulizante perianal?",
                    "Los anti-TNF (especialmente infliximab, o adalimumab), siempre tras drenar quirúrgicamente cualquier absceso perianal y colocar sedales si corresponde.",
                ),
                card(
                    "¿Qué tamizaje infeccioso es obligatorio antes de iniciar biológicos anti-TNF o inhibidores JAK?",
                    "Tuberculosis latente (IGRA o PPD + radiografía de tórax) y serología completa de hepatitis B (HBsAg, anti-HBc total y anti-HBs), además de VHC y VIH.",
                ),
                card(
                    "¿Qué manifestación dermatológica de la EII muestra fenómeno de patergia y no debe desbridarse?",
                    "El pioderma gangrenoso (úlcera dolorosa de bordes violáceos socavados); empeora con trauma o cirugía y se trata con esteroides sistémicos o anti-TNF.",
                ),
                card(
                    "¿Cuándo inicia y con qué frecuencia se realiza la vigilancia de displasia colorrectal en EII?",
                    "A los 8 años del inicio de síntomas en colitis izquierda/extensa o Crohn con >=1/3 del colon afectado (cada 1–3 años); si hay CEP concomitante, desde el diagnóstico y cada año.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 26 años fumador activo presenta diarrea crónica de 6 meses, dolor en cuadrante inferior derecho, pérdida de 7 kg y una fístula perianal secretora. La ileocolonoscopía muestra úlceras aftoides salteadas en íleon terminal y ciego con recto sano; la biopsia reporta inflamación transmural y granulomas no caseificantes. ¿Qué diagnóstico e intervención no farmacológica inicial son más apropiados?",
                    [
                        "Enfermedad de Crohn; suspender estrictamente el tabaquismo y estadificar con entero-RM y RM pélvica",
                        "CUCI extensa; iniciar mesalazina en supositorios y continuar el tabaquismo por efecto protector",
                        "Síndrome de intestino irritable posinfeccioso; dieta baja en FODMAP",
                        "Colitis microscópica linfocítica; budesonida sin estudios de imagen",
                    ],
                    0,
                    "Las lesiones salteadas con respeto rectal, compromiso ileal, enfermedad perianal fistulizante y granulomas no caseificantes definen enfermedad de Crohn; dejar de fumar es esencial y la entero-RM/RM pélvica mapean extensión y trayectos fistulosos.",
                ),
                preg(
                    "Una paciente de 32 años con pancolitis ulcerosa ingresa por 10 evacuaciones sanguinolentas al día, fiebre de 38.3 °C, FC 114 lpm, Hb 9.4 g/dL y PCR 76 mg/L. Se inicia metilprednisolona 60 mg IV/día, hidratación, despistaje de C. difficile/CMV y radiografía abdominal sin dilatación. ¿Qué otra medida hospitalaria es indispensable desde el primer día?",
                    [
                        "Administrar loperamida y morfina IV para reducir la frecuencia de evacuaciones",
                        "Iniciar tromboprofilaxis con heparina de bajo peso molecular (HBPM) y notificar tempranamente a cirugía colorrectal",
                        "Realizar colonoscopía completa con preparación de 4 litros de polietilenglicol de inmediato",
                        "Evitar la HBPM hasta que desaparezca completamente la sangre en heces",
                    ],
                    1,
                    "En la CUCI grave aguda la tromboprofilaxis con HBPM es obligatoria y segura, se debe coordinar comanejo precoz con cirugía y se prohíben opioides, antidiarreicos y colonoscopía completa preparada por riesgo de megacolon tóxico y perforación.",
                ),
                preg(
                    "En la paciente previa con CUCI grave aguda, al cumplirse 72 horas de metilprednisolona IV persiste con 7 evacuaciones sanguinolentas/día y PCR de 58 mg/L (C. difficile y CMV negativos, sin perforación ni megacolon). ¿Cuál es el siguiente paso correcto?",
                    [
                        "Continuar metilprednisolona IV otros 10 días y agregar mesalazina oral",
                        "Cambiar a prednisona oral y dar de alta con cita en 2 semanas",
                        "Iniciar terapia de rescate con infliximab IV (o ciclosporina IV) tras tamizaje acelerado, manteniendo valoración quirúrgica para colectomía si no responde",
                        "Iniciar azatioprina oral como terapia de rescate agudo",
                    ],
                    2,
                    "Al día 3 cumple criterios de Oxford (3–8 evacuaciones con PCR >45 mg/L), lo que predice fracaso al esteroide e indica rescate inmediato con infliximab o ciclosporina (o colectomía); la azatioprina tarda semanas y no sirve en agudo.",
                ),
                preg(
                    "Un hombre de 38 años con CUCI izquierda leve que presenta 3 evacuaciones blandas con trazas de sangre y sin datos sistémicos consulta por primera vez. ¿Cuál es el esquema terapéutico inicial de elección para inducción y mantenimiento?",
                    [
                        "Prednisona 40 mg/día de manera indefinida",
                        "Mesalazina oral combinada con mesalazina tópica en enemas rectales",
                        "Metotrexato subcutáneo en monoterapia",
                        "Colectomía profiláctica electiva",
                    ],
                    1,
                    "En la CUCI izquierda leve a moderada la terapia combinada con 5-ASA oral y tópico (enemas) es primera línea y supera a cada vía por separado tanto en inducción como en mantenimiento.",
                ),
                preg(
                    "Una mujer de 45 años con enfermedad de Crohn ileocolónica moderada va a iniciar adalimumab. Su radiografía de tórax es normal, HBsAg y anti-HBc negativos, pero su IGRA (QuantiFERON) resulta positivo y está asintomática respiratoria. ¿Cuál es la conducta correcta?",
                    [
                        "Iniciar adalimumab hoy mismo porque la radiografía de tórax es normal",
                        "Descartar enfermedad de Crohn y diagnosticar tuberculosis intestinal activa",
                        "Iniciar tratamiento para tuberculosis latente al menos 3 a 4 semanas antes de administrar la primera dosis de adalimumab",
                        "Cambiar a infliximab porque tiene menor riesgo de reactivar tuberculosis que adalimumab",
                    ],
                    2,
                    "Un IGRA positivo con Rx normal indica tuberculosis latente; todos los anti-TNF conllevan alto riesgo de reactivación tuberculosa diseminada y requieren iniciar quimioprofilaxis (p. ej., isoniazida o rifampicina) 3–4 semanas antes de arrancar el biológico.",
                ),
                preg(
                    "Antes de iniciar azatioprina como ahorrador de esteroides en un paciente con EII corticodependiente, ¿qué prueba farmacogenética y qué toxicidad temprana deben tenerse presentes?",
                    [
                        "Actividad o genotipo de TPMT/NUDT15 por riesgo de mielosupresión grave, además de vigilar pancreatitis aguda idiosincrásica y hepatotoxicidad",
                        "Niveles de calprotectina sérica por riesgo de nefrotoxicidad tubular",
                        "Prueba de aliento con glucosa por riesgo de sobrecrecimiento bacteriano",
                        "Electrocardiograma por bloqueo AV completo inducido por tiopurinas",
                    ],
                    0,
                    "La deficiencia de TPMT o variantes de NUDT15 predisponen a pancitopenia potencialmente letal con tiopurinas; además la azatioprina puede producir pancreatitis idiosincrásica (3–5 %) que obliga a suspenderla de manera definitiva.",
                ),
                preg(
                    "Un paciente de 34 años con CUCI controlada desarrolla en la pierna izquierda una úlcera dolorosa de 5 cm de rápida progresión, con bordes violáceos socavados y fondo purulento con cultivos repetidamente estériles. ¿Cuál es el diagnóstico y la medida que debe EVITARSE?",
                    [
                        "Eritema nodoso; evitar corticosteroides tópicos",
                        "Celulitis necrotizante por estreptococo; evitar antibióticos",
                        "Úlcera venosa crónica; evitar compresión elástica",
                        "Pioderma gangrenoso; evitar desbridamiento quirúrgico agresivo por fenómeno de patergia y tratar con esteroides sistémicos o anti-TNF",
                    ],
                    3,
                    "El pioderma gangrenoso es una dermatosis neutrofílica extraintestinal con patergia (el desbridamiento agrava la úlcera); requiere manejo inmunosupresor con corticosteroides sistémicos o infliximab.",
                ),
                preg(
                    "Un varón de 31 años recién diagnosticado con pancolitis ulcerosa leve presenta fosfatasa alcalina elevada tres veces el límite normal y una colangio-RM diagnóstica de colangitis esclerosante primaria (CEP). ¿Cuándo debe iniciar su vigilancia colonoscópica para displasia colorrectal?",
                    [
                        "A los 8 años del diagnóstico, cada 3 años",
                        "A partir de los 50 años como población general",
                        "Desde el momento del diagnóstico de CEP y posteriormente de forma anual",
                        "Únicamente si presenta hematoquecia franca o pérdida de peso",
                    ],
                    2,
                    "La coexistencia de CUCI y CEP multiplica de manera temprana el riesgo de carcinoma colorrectal; las guías indican colonoscopía de vigilancia anual desde el momento mismo del diagnóstico de CEP.",
                ),
            ],
            "caso": {
                "titulo": "Brote grave de colitis ulcerosa refractario al tercer día",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en hospitalización a una mujer de 28 años con antecedente de CUCI extensa que consulta por 9 evacuaciones diarias con sangre y moco desde hace 5 días, fiebre de 38.2 °C y mareo. A la exploración: FC 116 lpm, PA 102/64 mmHg, dolor abdominal difuso sin rebote; laboratorios: Hb 9.5 g/dL, leucocitos 13,200/mm³, albúmina 2.8 g/dL, PCR 82 mg/L, K+ 3.1 mEq/L. ¿Cuál es tu conducta inicial más adecuada?",
                        "opciones": [
                            {
                                "t": "Hospitalizar como CUCI grave aguda (Truelove-Witts): iniciar metilprednisolona 60 mg IV/d, cristaloides y reposición de potasio, HBPM profiláctica, descartar C. difficile, solicitar Rx de abdomen, rectosigmoidoscopía sin preparación (biopsia CMV) e interconsulta temprana a cirugía",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente abordaje integral. Cumple criterios de Truelove-Witts y activaste desde el día 1 esteroide IV, tromboprofilaxis segura con HBPM, exclusión infecciosa y vigilancia de megacolon tóxico.",
                            },
                            {
                                "t": "Egresar con prednisona 40 mg VO, mesalazina en enemas y loperamida para controlar el número de evacuaciones",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error grave. Una CUCI grave aguda requiere hospitalización inmediata y esteroide IV; además la loperamida está contraindicada porque precipita megacolon tóxico.",
                            },
                            {
                                "t": "Hospitalizar con hidrocortisona IV, pero omitir la heparina profiláctica por rectorragia y solicitar colonoscopía total preparada con polietilenglicol mañana",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Conducta insegura: la HBPM profiláctica es obligatoria en brote hospitalizado y la colonoscopía completa preparada conlleva alto riesgo de perforación en CUCI grave aguda.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La radiografía descartó megacolon tóxico; toxinas/PCR de C. difficile y biopsias de rectosigmoidoscopía para CMV resultaron negativas. Al cumplirse el día 3 de metilprednisolona IV, la paciente sigue con 8 evacuaciones sanguinolentas diarias, FC 102 lpm y PCR de 64 mg/L. ¿Qué decisión terapéutica corresponde ahora?",
                        "opciones": [
                            {
                                "t": "Reconocer fracaso a esteroides según criterios de Oxford y activar terapia de rescate con infliximab IV tras verificar tamizaje rápido de TB latente (IGRA + Rx tórax) y serología VHB, en coordinación estrecha con cirugía colorrectal",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Decisión impecable. Con 8 evacuaciones y PCR >45 mg/L al día 3 cumple criterios de Oxford; el rescate oportuno con infliximab (o ciclosporina) evita la morbilidad de prolongar esteroides ineficaces.",
                            },
                            {
                                "t": "Aumentar la metilprednisolona a 1 g IV diario por 7 días adicionales antes de plantear cualquier biológico",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto. Dosis mayores a 60 mg/día de metilprednisolona no mejoran la tasa de respuesta y prolongar esteroides refractarios incrementa infecciones graves y mortalidad operatoria.",
                            },
                            {
                                "t": "Iniciar azatioprina 150 mg VO/día y suspender el esteroide intravenoso",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Inadecuado: las tiopurinas requieren de 8 a 12 semanas para actuar y carecen de utilidad como terapia de rescate en un brote grave agudo.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "El tamizaje muestra IGRA negativo, Rx tórax normal, HBsAg negativo y anti-HBc negativo. Tras la primera infusión de infliximab la paciente mejora francamente en 72 horas (2 evacuaciones sin sangre, PCR 12 mg/L) y se prepara su egreso con esquema de inducción/mantenimiento con infliximab y descenso programado de prednisona. ¿Qué plan de seguimiento a largo plazo debes dejar establecido?",
                        "opciones": [
                            {
                                "t": "Completar retiro total de prednisona sin usarla de mantenimiento, monitorizar remisión objetiva con calprotectina fecal/endoscopía (treat-to-target), completar vacunas inactivadas (influenza, neumococo, VHB, zóster recombinante) y programar vigilancia colonoscópica a partir de los 8 años del diagnóstico",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Plan ejemplar acorde a ECCO/ACG: retiro definitivo de esteroides, seguimiento objetivo con calprotectina, inmunización segura sin vacunas vivas y vigilancia oncológica oportuna.",
                            },
                            {
                                "t": "Dejar prednisona 15 mg/día de por vida junto con infliximab y aplicar vacuna viva atenuada de varicela-zóster antes del alta",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Doble error crítico: los esteroides nunca se mantienen crónicamente y las vacunas de virus vivos atenuados están contraindicadas durante el tratamiento con anti-TNF.",
                            },
                            {
                                "t": "Suspender infliximab en cuanto se acabe la prednisona porque la paciente ya logró remisión clínica",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto. Suspender el biológico tras un brote grave agudo rescatado produce tasas altísimas de recaída precoz y pérdida de respuesta futura.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste el diagnóstico de CUCI grave aguda con Truelove-Witts, la profilaxis trombótica obligatoria, la evaluación al día 3 por Oxford, el tamizaje prebiológico TB/VHB y el seguimiento moderno orientado a metas.",
                    },
                },
            },
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b3-masld-hepatopatia-alcoholica",
            "titulo": "Enfermedad hepática esteatósica asociada a disfunción metabólica (MASLD/MASH) y hepatopatía alcohólica",
            "anio": "R2",
            "bloque": 3,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Nomenclatura vigente MASLD/MASH/MetALD, estratificación de fibrosis en dos pasos (FIB-4 y FibroScan), terapias basadas en evidencia (pérdida ponderal, aGLP-1, resmetirom, estatinas seguras) y manejo de hepatitis alcohólica grave (Maddrey, MELD, prednisolona e índice de Lille).",
            "minutos": 18,
            "preguntaInicial": "Un varón de 46 años con consumo diario de 120 g de alcohol llega con ictericia de 3 semanas, BT 14.2 mg/dL, AST 168 U/L, ALT 62 U/L, TP prolongado 9 segundos sobre el control (Maddrey = 55) y leucocitosis de 15,800/mm³: ¿qué evaluación obligatoria precede a la prednisolona y qué índice al día 7 decide si continuarla o suspenderla?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las enfermedades hepáticas esteatósicas constituyen hoy la primera causa global y nacional de hepatopatía crónica, cirrosis y trasplante hepático. La adopción internacional de la nomenclatura MASLD, MASH y MetALD eliminó el enfoque excluyente y estigmatizante del antiguo término NAFLD, reconociendo explícitamente la intersección entre disfunción cardiometabólica y consumo de alcohol. Como residente de segundo año de Medicina Interna, tu tarea central es doble: detectar de forma no invasiva a los pacientes con fibrosis hepática avanzada que requieren intervención agresiva antes de llegar a cirrosis, y dominar el manejo protocolizado de la hepatitis alcohólica grave, donde una evaluación rigurosa de infecciones, gravedad y respuesta temprana marca la frontera entre supervivencia y mortalidad.",
                "secciones": [
                    {
                        "titulo": "Nomenclatura vigente SLD/MASLD/MASH/MetALD y fisiopatología cardiometabólica",
                        "rotulos": [
                            "Paraguas SLD y cinco criterios MASLD",
                            "Frontera entre MASLD, MetALD y ALD",
                            "Progresión de MASL a MASH y fibrosis",
                            "Mortalidad cardiovascular predominante",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-masld-fibrosis-hepatica",
                            "Progresión desde la esteatosis metabólica (MASLD) y MetALD hacia MASH, fibrosis perisinusoidal y cirrosis hepática.",
                        ),
                        "puntos": [
                            "El consenso internacional multisociedad de 2023 adoptó el paraguas enfermedad hepática esteatósica (SLD) para agrupar toda acumulación grasa intrahepática superior al 5 % de los hepatocitos. La enfermedad hepática esteatósica asociada a disfunción metabólica (MASLD, antes NAFLD) se diagnostica afirmativamente ante esteatosis demostrada por imagen o biopsia más al menos uno de cinco criterios cardiometabólicos: IMC >=25 kg/m² o cintura >=94 cm en hombres / >=80 cm en mujeres, glucosa >=100 mg/dL o diabetes tipo 2, PA >=130/85 mmHg o antihipertensivos, triglicéridos >=150 mg/dL o hipolipemiantes, o HDL <=40/50 mg/dL.",
                            "La clasificación cuantifica la interacción con el alcohol: MASLD requiere consumo promedio <20 g/día en mujeres o <30 g/día en hombres. Se denomina MetALD cuando coexisten factores cardiometabólicos con consumo de 20–50 g/día en mujeres o 30–60 g/día en hombres; por encima de 50 g/día en mujeres o 60 g/día en hombres predomina la hepatopatía asociada al alcohol (ALD).",
                            "Histológicamente se distingue la esteatosis simple (MASL, evolución lenta) de la esteatohepatitis asociada a disfunción metabólica (MASH, antes NASH), definida por esteatosis, inflamación lobulillar y balonamiento hepatocelular con o sin fibrosis. La resistencia a la insulina impulsa lipotoxicidad, estrés oxidativo y activación de células estrelladas hepáticas hacia fibrosis progresiva (estadios F0 a F4).",
                            "Mientras que en la cirrosis (F4) predominan las muertes por descompensación hepática y carcinoma hepatocelular, en el espectro amplio de MASLD no cirrótica la primera causa de mortalidad es la enfermedad cardiovascular aterosclerótica, seguida de neoplasias extrahepáticas. Por ello, tratar MASLD implica gestionar integralmente el riesgo cardiometabólico y no solo vigilar las transaminasas.",
                        ],
                    },
                    {
                        "titulo": "Estratificación no invasiva de fibrosis en dos pasos: FIB-4 y elastografía",
                        "rotulos": [
                            "Fibrosis: principal predictor pronóstico",
                            "Paso 1: índice FIB-4 y cortes por edad",
                            "Paso 2: elastografía transitoria (FibroScan)",
                            "Confusores, alternativas y biopsia hepática",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-masld-oh",
                            "Algoritmo secuencial en dos pasos (FIB-4 seguido de elastografía transitoria) para estratificar fibrosis hepática en MASLD.",
                        ),
                        "puntos": [
                            "El estadio de fibrosis —y no el grado de esteatosis ni la ALT aislada, que puede permanecer normal incluso en cirrosis— es el predictor más robusto de mortalidad hepática y global en MASLD. El tamizaje sistemático con FIB-4 está indicado en todo paciente con diabetes tipo 2, obesidad con factores metabólicos adicionales o elevación persistente de transaminasas.",
                            "Las guías EASL-EASD-EASO 2024 y AASLD 2023 establecen un algoritmo en dos pasos iniciando con FIB-4 (edad, AST, ALT y plaquetas). Un FIB-4 <1.3 descarta fibrosis avanzada con valor predictivo negativo >90 % y permite manejo metabólico con reevaluación cada 1–3 años; en mayores de 65 años el umbral inferior se ajusta a 2.0 para reducir falsos positivos por edad.",
                            "Con FIB-4 intermedio (1.3–2.67) o alto (>2.67) corresponde el segundo paso: elastografía transitoria controlada por vibración (VCTE o FibroScan). Una rigidez <8.0 kPa descarta fibrosis avanzada; valores de 8.0–12.0 kPa sugieren fibrosis significativa (F2–F3) que requiere referencia a hepatología; y >12.0 kPa (especialmente >=15–20 kPa) indican alta probabilidad de enfermedad hepática crónica avanzada compensada (cACLD).",
                            "Recuerda que obesidad sin sonda XL, congestión venosa cardiaca, colestasis obstructiva, ingesta reciente (<3 h) o hepatitis aguda (ALT >5× LSN) elevan falsamente la rigidez en FibroScan; en esos escenarios se emplean el puntaje sérico ELF (<9.8 bajo vs >=9.8 alto riesgo) o la elastografía por resonancia magnética (MRE). La biopsia hepática se reserva para resultados discordantes o sospecha de hepatopatía concomitante.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 54 años con diabetes tipo 2, IMC 33 kg/m² e hígado graso por ultrasonido tiene AST 44 U/L, ALT 48 U/L y plaquetas 165,000/mm³, arrojando un FIB-4 de 2.08. ¿Qué estudio es el segundo paso indicado y qué umbral en kilopascales (kPa) te obliga a referirla a hepatología?",
                            "respuesta": "Con un FIB-4 intermedio (1.3–2.67), el segundo paso obligado es una elastografía transitoria (FibroScan/VCTE). Una rigidez hepática >=8.0 kPa (y especialmente >12 kPa) sugiere fibrosis significativa o avanzada y justifica referencia a hepatología para estadificación, valoración de terapia dirigida y vigilancia de cACLD.",
                        },
                    },
                    {
                        "titulo": "Manejo basado en evidencia de MASLD y MASH: estilo de vida y farmacoterapia",
                        "rotulos": [
                            "Metas de pérdida ponderal y dieta",
                            "Fármacos cardiometabólicos e incretinas",
                            "Resmetirom en MASH con fibrosis F2–F3",
                            "Seguridad de estatinas y cirugía metabólica",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-masld-oh",
                            "Pirámide terapéutica basada en evidencia para MASLD/MASH: metas de peso, incretinas, resmetirom y protección cardiovascular con estatinas.",
                        ),
                        "puntos": [
                            "La modificación del estilo de vida es la piedra angular universal y exhibe relación dosis-respuesta: bajar >=5 % del peso reduce esteatosis, >=7–10 % logra resolución de MASH y >=10 % sostenido promueve regresión real de la fibrosis. Se indica patrón mediterráneo, eliminación de fructosa y bebidas azucaradas, minimización o abstinencia de alcohol y >=150 minutos semanales de ejercicio aeróbico más resistencia.",
                            "En diabetes tipo 2 u obesidad con MASH, prioriza fármacos con beneficio hepático y cardiovascular comprobado: los agonistas GLP-1 (semaglutida) y duales GIP/GLP-1 (tirzepatida) logran altas tasas de resolución de MASH y mejoría de fibrosis; la pioglitazona mejora esteatohepatitis y fibrosis (vigilando peso, edema y fracturas); y los iSGLT2 reducen grasa hepática con sólida cardio-nefroprotección.",
                            "Resmetirom —agonista oral selectivo del receptor beta de hormona tiroidea (THR-beta) dirigido al hígado— es el primer fármaco aprobado específicamente para MASH no cirrótica con fibrosis moderada a avanzada (F2–F3). En MAESTRO-NASH demostró tasas superiores de resolución de MASH y regresión >=1 estadio de fibrosis sin empeorar inflamación, además de disminuir el colesterol LDL.",
                            "Las estatinas son SEGURAS y fuertemente recomendadas en todo paciente con MASLD/MASH o cirrosis compensada (Child-Pugh A) y alto riesgo cardiovascular, reduciendo eventos CV e incluso descompensación hepática; solo se evitan en cirrosis descompensada Child-Pugh C. La vitamina E (800 UI/d) puede considerarse selectivamente en no diabéticos sin cirrosis, y la cirugía bariátrica ofrece la mayor regresión sostenida de MASH/fibrosis en obesidad grado II–III sin hipertensión portal descompensada.",
                        ],
                    },
                    {
                        "titulo": "Espectro de hepatopatía asociada al alcohol y diagnóstico de hepatitis alcohólica",
                        "rotulos": [
                            "Espectro clínico-histológico de la ALD",
                            "Criterios clínicos NIAAA de HAA",
                            "Perfil bioquímico AST/ALT >2 y trampas",
                            "SIRS, descartes de imagen y biopsia",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-masld-fibrosis-hepatica",
                            "Transición desde la esteatosis alcohólica hacia esteatohepatitis con fibrosis perisinusoidal y descompensación ictérica en hepatitis alcohólica.",
                        ),
                        "puntos": [
                            "La hepatopatía asociada al alcohol (ALD) progresa desde esteatosis simple (>90 % de bebedores intensos, reversible con abstinencia) hasta esteatohepatitis alcohólica con fibrosis perisinusoidal en 'alambre de gallinero' (10–35 %) y cirrosis (10–20 %). Sobre cualquier estadio —frecuentemente cirrosis subyacente— puede sobrevenir la hepatitis alcohólica aguda (HAA).",
                            "Según el consorcio NIAAA, la hepatitis alcohólica probable se diagnostica clínicamente con: ictericia iniciada en las últimas 8 semanas, consumo sostenido de alcohol intenso (>40 g/día en mujeres o >60 g/día en hombres) por >=6 meses con <60 días de abstinencia, bilirrubina total >3.0 mg/dL, AST >50 U/L, relación AST/ALT >1.5 (clásicamente >2.0) y ambas transaminasas <400 U/L, sin otras causas alternativas.",
                            "La inversión AST/ALT >2 con niveles moderados (<300–400 U/L) deriva del daño mitocondrial por etanol y la deficiencia de piridoxal-fosfato (vitamina B6), cofactor necesario para sintetizar ALT. Transaminasas >500–1,000 U/L obligan a cuestionar HAA pura y buscar toxicidad por paracetamol (potenciada por CYP2E1), hepatitis isquémica o hepatitis viral aguda.",
                            "La HAA cursa con ictericia intensa, hepatomegalia dolorosa, desnutrición, fiebre baja y leucocitosis neutrofílica por citocinas (IL-8, TNF-alfa) que imita sepsis; nunca asumas inflamación estéril sin despistaje infeccioso. Realiza siempre USG Doppler para descartar obstrucción biliar y trombosis portal, serologías virales y revisión farmacológica; reserva la biopsia transyugular para casos diagnósticamente inciertos.",
                        ],
                    },
                    {
                        "titulo": "Gravedad en hepatitis alcohólica aguda: Maddrey, MELD, esteroides e índice de Lille",
                        "rotulos": [
                            "Gravedad: Maddrey >=32 y MELD >20",
                            "Despistaje infeccioso obligatorio previo",
                            "Prednisolona 40 mg/d y ensayo STOPAH",
                            "Índice de Lille al día 7 y NAC adyuvante",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-masld-oh",
                            "Flujo de decisión en hepatitis alcohólica grave: Maddrey >=32 / MELD >20, despistaje de sepsis, prednisolona 40 mg/d y regla del día 7 de Lille.",
                        ),
                        "puntos": [
                            "La estratificación en las primeras 24–48 horas define la indicación de terapia específica. La función discriminante de Maddrey modificada [mDF = 4.6 × (TP paciente − TP control) + BT mg/dL] >=32 puntos identifica HAA grave con mortalidad a 28 días de 30–50 % sin tratamiento; de forma complementaria, un MELD >20 (preferido por ACG 2024 por su calibración estandarizada) confirma gravedad.",
                            "Antes de la primera dosis de esteroide descarta contraindicaciones absolutas: sepsis o infección activa no controlada, hemorragia digestiva activa, VHB activa no tratada o tuberculosis activa. Toma siempre hemocultivos, urocultivo, Rx de tórax y paracentesis diagnóstica si existe ascitis; ante infección confirmada, trátala primero con antibióticos y reevalúa el esteroide una vez controlada.",
                            "Sin contraindicaciones, el tratamiento de elección es prednisolona 40 mg VO cada 24 h por 28 días (preferida a prednisona por no requerir activación hepática; si intolerancia oral, metilprednisolona 32 mg IV/día). El ensayo STOPAH demostró beneficio de supervivencia a 28 días con prednisolona y ausencia de eficacia de la pentoxifilina, hoy abandonada.",
                            "Al día 7 calcula obligatoriamente el índice de Lille (edad, albúmina, BT basal y día 7, creatinina y TP): un Lille <0.45 indica buena respuesta -> completar 28 días; un Lille >=0.45 indica falta de respuesta -> SUSPENDER inmediatamente el esteroide para evitar sepsis bacteriana o aspergilosis letal. Agregar N-acetilcisteína IV por 5 días puede reducir mortalidad al mes, SHR e infecciones; evita estrictamente nefrotóxicos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 49 años con hepatitis alcohólica grave (Maddrey 48, MELD 24) sin infección activa inicia prednisolona 40 mg/día. Al día 7 su bilirrubina aumentó de 13.5 a 15.8 mg/dL y el cálculo del índice de Lille resulta en 0.68. ¿Qué decisión terapéutica debes tomar hoy?",
                            "respuesta": "Debes suspender de inmediato la prednisolona. Un índice de Lille >=0.45 al día 7 identifica falta de respuesta a corticosteroides; prolongar el tratamiento hasta los 28 días carece de beneficio y expone al paciente a sepsis bacteriana o micótica fatal. Corresponde enfocar cuidados en soporte nutricional, vigilancia de infecciones/LRA y valoración temprana de trasplante hepático si es candidato.",
                        },
                    },
                    {
                        "titulo": "Abstinencia sostenida, soporte nutricional y trasplante hepático en ALD",
                        "rotulos": [
                            "Abstinencia: determinante a largo plazo",
                            "Abstinencia aguda: lorazepam y tiamina",
                            "Anticraving seguro en hepatopatía",
                            "Nutrición agresiva y trasplante precoz",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-masld-fibrosis-hepatica",
                            "Abordaje integral a largo plazo de la hepatopatía alcohólica: prevención de fibrosis progresiva, nutrición proteica y selección de trasplante.",
                        ),
                        "puntos": [
                            "El ensayo STOPAH demostró que ningún fármaco iguala el impacto de la abstinencia total sobre la supervivencia a 90 días y al año: recaer tras una HAA grave supera el 50 % de mortalidad a mediano plazo, mientras que la abstinencia sostenida logra notable recuperación funcional incluso en pacientes con ictericia severa y ascitis inicial.",
                            "Monitoriza el síndrome de abstinencia aguda con CIWA-Ar. En disfunción hepática avanzada o cirrosis las benzodiacepinas de elección son lorazepam u oxazepam (glucuronidación pura sin metabolitos activos acumulables), evitando diazepam o clordiazepóxido por riesgo de sedación prolongada y encefalopatía; administra siempre tiamina IV antes o junto a dextrosa para prevenir Wernicke.",
                            "Al egreso combina psicoterapia especializada con farmacoterapia anticraving segura en hepatopatía: baclofeno (eliminación renal) y acamprosato son las opciones preferidas en cirrosis o HAA reciente. Por el contrario, naltrexona y disulfiram están contraindicados en hepatitis alcohólica activa o cirrosis avanzada por riesgo de hepatotoxicidad grave.",
                            "Combate la sarcopenia aportando 35–40 kcal/kg/día y 1.2–1.5 g/kg/día de proteínas (sin restringir proteínas por encefalopatía), complejo B, folato y zinc, usando sonda nasoenteral temprana si la ingesta oral es <75 %. En un primer episodio de HAA grave no respondedora (Lille >=0.45) con evaluación psicosocial favorable, los centros actuales evalúan trasplante hepático temprano sin exigir la regla rígida de 6 meses de abstinencia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: MASLD/MASH vs hepatopatía alcohólica",
                    "columnas": [
                        "Entidad / escenario",
                        "Herramienta diagnóstica / riesgo",
                        "Terapia de primera línea",
                        "Trampa clínica a evitar",
                    ],
                    "filas": [
                        [
                            "MASLD bajo riesgo",
                            "Esteatosis + >=1 factor CV; FIB-4 <1.3 (<2.0 si >=65 a)",
                            "Dieta mediterránea, bajar >=5–10 % peso, estatinas si riesgo CV",
                            "Suspender estatinas por elevación leve de ALT/AST",
                        ],
                        [
                            "MASH fibrosis F2–F3",
                            "FIB-4 1.3–2.67 -> FibroScan >=8–12 kPa",
                            "Pérdida >=10 %, aGLP-1/pioglitazona en DM2, resmetirom (F2–F3)",
                            "Confiar en ALT normal para descartar fibrosis avanzada",
                        ],
                        [
                            "MetALD",
                            "Factores cardiometabólicos + OH 20–50 (M) / 30–60 (H) g/d",
                            "Abstinencia/reducción de alcohol + control metabólico integral",
                            "Subestimar el efecto sinérgico de alcohol y diabetes en fibrosis",
                        ],
                        [
                            "Hepatitis alcohólica grave",
                            "AST/ALT >2 (<400), BT >3; Maddrey >=32 o MELD >20",
                            "Descartar sepsis -> prednisolona 40 mg/d (+ NAC IV) y nutrición",
                            "Dar esteroides con sepsis activa o no calcular Lille al día 7",
                        ],
                        [
                            "HAA no respondedora (día 7)",
                            "Índice de Lille >=0.45 al día 7 de prednisolona",
                            "Suspender esteroide, soporte nutricional y evaluar trasplante precoz",
                            "Continuar prednisolona 28 días con Lille >=0.45 (sepsis letal)",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Suspender estatinas en un paciente con MASLD y riesgo cardiovascular alto por elevación discreta de transaminasas (<3× LSN): las estatinas son seguras y salvan vidas.",
                    "Iniciar prednisolona en hepatitis alcohólica grave sin haber descartado activamente infecciones ocultas (hemocultivos, urocultivo, Rx tórax y paracentesis diagnóstica).",
                    "Mantener prednisolona durante 28 días pese a un índice de Lille >=0.45 al día 7: no ofrece beneficio y dispara infecciones bacterianas y micóticas mortales.",
                    "Indicar diazepam para abstinencia alcohólica o naltrexona/disulfiram como anticraving en un paciente con hepatitis alcohólica activa o cirrosis avanzada.",
                ],
                "perlas": [
                    "En MASLD la fibrosis —estratificada con FIB-4 y luego FibroScan (<8 vs >=8–12 kPa)— marca el pronóstico hepático, pero la enfermedad cardiovascular es la principal causa global de muerte.",
                    "Perder >=7–10 % del peso resuelve MASH y >=10 % mejora fibrosis; resmetirom es la primera terapia específica aprobada para MASH no cirrótica F2–F3.",
                    "En hepatitis alcohólica la relación AST/ALT es >2 con ambos <300–400 U/L; si las transaminasas superan 500–1,000 U/L busca isquemia, paracetamol o hepatitis viral.",
                    "Maddrey >=32 o MELD >20 indican prednisolona 40 mg/día tras descartar infección, pero el índice de Lille al día 7 (<0.45 continuar, >=0.45 suspender) gobierna la seguridad del curso.",
                    "A largo plazo la abstinencia y nutrición (35–40 kcal/kg/d, 1.2–1.5 g/kg/d proteína) mandan: usa lorazepam/oxazepam + tiamina IV en abstinencia aguda y baclofeno/acamprosato como anticraving seguro.",
                ],
            },
            "guion": {
                "entrada": "Avancemos al segundo tema del bloque: la enfermedad hepática esteatósica asociada a disfunción metabólica (MASLD y MASH) y la hepatopatía alcohólica. En esta clase dominarás la nomenclatura moderna, el tamizaje no invasivo de fibrosis en dos pasos, los tratamientos que realmente revierten MASH y el protocolo de alta precisión para la hepatitis alcohólica grave.",
                "puentes": [
                    "Primero actualicemos el lenguaje clínico: qué cambió con SLD, MASLD, MASH y MetALD, y por qué el riesgo cardiovascular es tu prioridad en MASLD no cirrótica.",
                    "A continuación aplicaremos la estratificación no invasiva en dos pasos con FIB-4 y elastografía transitoria para identificar exactamente qué paciente tiene fibrosis significativa.",
                    "Revisemos ahora la evidencia terapéutica en MASLD y MASH: metas de pérdida de peso, fármacos metabólicos, resmetirom y por qué jamás debes temer a las estatinas.",
                    "Cambiemos hacia la hepatopatía asociada al alcohol, aprendiendo a reconocer el perfil bioquímico e inflamatorio característico de la hepatitis alcohólica aguda.",
                    "Entremos en la toma de decisiones críticas de la hepatitis alcohólica grave: Maddrey, MELD, despistaje infeccioso, prednisolona y la regla del día 7 con el índice de Lille.",
                    "Por último, integraremos los pilares que definen la supervivencia a largo plazo: abstinencia con fármacos seguros en hepatopatía, nutrición agresiva y criterios actuales de trasplante.",
                ],
                "cierre": "Lleva a tu práctica dos algoritmos imborrables: en MASLD estratifica siempre con FIB-4 seguido de FibroScan y protege el corazón con estatinas y control ponderal; en hepatitis alcohólica grave descarta sepsis antes de prednisolona, aplica Lille al día 7 y construye abstinencia y nutrición desde el ingreso.",
            },
            "guias": [
                {
                    "nombre": "EASL–EASD–EASO Clinical Practice Guidelines on the Management of Metabolic Dysfunction-Associated Steatotic Liver Disease (MASLD) (J Hepatol)",
                    "anio": 2024,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/38851341/",
                },
                {
                    "nombre": "ACG Clinical Guideline: Alcohol-Associated Liver Disease (Jophlin et al., Am J Gastroenterol)",
                    "anio": 2024,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/38174913/",
                },
                {
                    "nombre": "AASLD Practice Guidance on the Clinical Assessment and Management of Nonalcoholic Fatty Liver Disease (Rinella et al., Hepatology)",
                    "anio": 2023,
                    "url": "https://doi.org/10.1097/HEP.0000000000000323",
                },
                {
                    "nombre": "A Multisociety Delphi Consensus Statement on New Fatty Liver Disease Nomenclature (Rinella et al., Hepatology)",
                    "anio": 2023,
                    "url": "https://doi.org/10.1097/HEP.0000000000000520",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué criterios definen el diagnóstico actual de MASLD?",
                    "Esteatosis hepática demostrada (imagen o biopsia) más al menos 1 de 5 factores de riesgo cardiometabólico y consumo de alcohol <20 g/d en mujeres o <30 g/d en hombres.",
                ),
                card(
                    "¿Qué rango de consumo diario de alcohol define la categoría MetALD en presencia de riesgo cardiometabólico?",
                    "Consumo de 20 a 50 g/día en mujeres (140–350 g/semana) o de 30 a 60 g/día en hombres (210–420 g/semana) coexistiendo con factores cardiometabólicos.",
                ),
                card(
                    "¿Cuáles son los puntos de corte del índice FIB-4 en el primer paso de estratificación de fibrosis?",
                    "<1.3 bajo riesgo (<2.0 en >=65 años); 1.3–2.67 riesgo intermedio (requiere FibroScan); >2.67 alto riesgo de fibrosis avanzada.",
                ),
                card(
                    "¿Cómo se interpretan los valores de elastografía transitoria (FibroScan) en MASLD?",
                    "<8.0 kPa descarta fibrosis avanzada; 8.0–12.0 kPa sugiere fibrosis significativa/zona intermedia (referir); >12.0 kPa indica alta probabilidad de fibrosis avanzada/cACLD.",
                ),
                card(
                    "¿Qué porcentaje de pérdida ponderal sostenida se necesita para resolver MASH y mejorar fibrosis?",
                    ">=5 % reduce esteatosis, >=7–10 % resuelve la inflamación de MASH y >=10 % logra regresión real de la fibrosis hepática.",
                ),
                card(
                    "¿Cuál es la indicación aprobada y mecanismo de acción de resmetirom?",
                    "Agonista oral selectivo del receptor beta de hormona tiroidea (THR-beta) hepático, aprobado para adultos con MASH no cirrótica y fibrosis moderada a avanzada (F2–F3).",
                ),
                card(
                    "¿Deben prescribirse estatinas en un paciente con MASLD/MASH o cirrosis compensada y alto riesgo cardiovascular?",
                    "Sí: las estatinas son seguras, no dañan el hígado y reducen mortalidad cardiovascular y eventos hepáticos; solo se evitan en cirrosis descompensada Child-Pugh C.",
                ),
                card(
                    "¿Cuál es el perfil característico de transaminasas en la hepatitis alcohólica aguda?",
                    "AST >50 U/L con relación AST/ALT >1.5–2.0 y ambas transaminasas <300–400 U/L; valores >500–1,000 obligan a descartar isquemia, paracetamol o virus.",
                ),
                card(
                    "¿Qué puntajes definen hepatitis alcohólica grave candidata a tratamiento con corticosteroides?",
                    "Función discriminante de Maddrey modificada (mDF) >=32 puntos o puntaje MELD >20 puntos, siempre tras descartar infección activa u otra contraindicación.",
                ),
                card(
                    "¿Cuál es el esquema estándar de corticosteroides en hepatitis alcohólica grave?",
                    "Prednisolona 40 mg vía oral cada 24 horas durante 28 días (o metilprednisolona 32 mg IV/d si no tolera VO), evaluando respuesta obligatoria al día 7.",
                ),
                card(
                    "¿Cómo se aplica el índice de Lille al día 7 de prednisolona en hepatitis alcohólica grave?",
                    "Lille <0.45 indica respuesta favorable -> completar 28 días; Lille >=0.45 indica falta de respuesta -> SUSPENDER inmediatamente el esteroide para evitar sepsis fatal.",
                ),
                card(
                    "¿Qué fármacos para reducir el craving de alcohol son seguros en pacientes con cirrosis o HAA reciente?",
                    "Baclofeno y acamprosato son los más seguros; naltrexona y disulfiram están contraindicados en hepatitis alcohólica activa o cirrosis avanzada por hepatotoxicidad.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 58 años con diabetes mellitus tipo 2, hipertensión, IMC 31 kg/m² y consumo de 1 copa de vino a la semana presenta hígado graso en USG, AST 36 U/L, ALT 42 U/L y plaquetas 245,000/mm³ (FIB-4 = 1.21). ¿Cuál es el diagnóstico correcto y la conducta más apropiada?",
                    [
                        "MASLD con bajo riesgo de fibrosis avanzada; iniciar intervención intensiva de estilo de vida, optimizar control metabólico/estatinas y repetir FIB-4 en 1–3 años",
                        "MetALD de alto riesgo; realizar biopsia hepática inmediata",
                        "MASH cirrótica; iniciar resmetirom y vigilancia de várices ahora",
                        "Hepatopatía alcohólica pura; prescribir prednisolona por 28 días",
                    ],
                    0,
                    "Cumple criterios de MASLD (esteatosis + factores cardiometabólicos + alcohol <30 g/d) y su FIB-4 <1.3 descarta fibrosis avanzada, permitiendo manejo cardiometabólico y reevaluación periódica sin biopsia.",
                ),
                preg(
                    "Una mujer de 61 años con obesidad y diabetes tipo 2 tiene FIB-4 de 2.15 y una elastografía transitoria (FibroScan) de 10.6 kPa con transaminasas en 2 veces el límite normal y LDL de 154 mg/dL. ¿Cuál afirmación respecto a las estatinas es correcta?",
                    [
                        "Están estrictamente contraindicadas mientras la ALT permanezca por encima del valor normal",
                        "Deben suspenderse hasta confirmar ausencia de fibrosis por biopsia",
                        "Son seguras y están indicadas para reducir su elevado riesgo cardiovascular, además de referir a hepatología por fibrosis significativa",
                        "Deben sustituirse por ácido ursodesoxicólico para bajar el colesterol",
                    ],
                    2,
                    "Las guías EASL y AASLD confirman que las estatinas son seguras en MASLD/MASH y cirrosis compensada, reduciendo la principal causa de muerte (cardiovascular) sin empeorar la hepatopatía.",
                ),
                preg(
                    "¿Qué estrategia farmacológica demostró eficacia específica y aprobación regulatoria para adultos con MASH no cirrótica y fibrosis estadios F2–F3 al actuar sobre el receptor beta de hormona tiroidea hepático?",
                    [
                        "Pentoxifilina oral",
                        "Resmetirom oral",
                        "Ácido obeticólico en dosis altas",
                        "Azatioprina combinada con budesonida",
                    ],
                    1,
                    "Resmetirom es un agonista selectivo THR-beta que demostró en MAESTRO-NASH resolución de MASH y mejoría de fibrosis en pacientes no cirróticos con fibrosis F2–F3.",
                ),
                preg(
                    "Un varón de 52 años con hipertensión, cintura de 106 cm y diabetes tipo 2 refiere consumir diariamente 3 cervezas (aproximadamente 42 g de alcohol/día) desde hace años, con esteatosis hepática en ultrasonido. Según la nomenclatura internacional vigente, ¿cómo se clasifica?",
                    [
                        "MASLD pura",
                        "Hepatopatía criptogénica",
                        "MetALD (enfermedad hepática esteatósica metabólica con ingesta aumentada de alcohol)",
                        "Hepatitis autoinmune seronegativa",
                    ],
                    2,
                    "En hombres con factores cardiometabólicos, un consumo entre 30 y 60 g/día (20–50 g/día en mujeres) se clasifica específicamente como MetALD, reflejando un doble motor de daño hepático.",
                ),
                preg(
                    "Un hombre de 44 años con alcoholismo crónico activo llega por ictericia de 2 semanas y dolor sordo en hipocondrio derecho. Sus laboratorios muestran BT 11.4 mg/dL, AST 1,850 U/L, ALT 1,620 U/L e INR 1.9. ¿Qué interpretación clínica es más acertada?",
                    [
                        "Corresponde a una hepatitis alcohólica clásica típica y debe iniciar prednisolona de inmediato",
                        "Las transaminasas >1,000 U/L descartan alcohol como única causa y obligan a buscar toxicidad por paracetamol, hepatitis isquémica o hepatitis viral aguda",
                        "Indica enfermedad de Gilbert descompensada por etanol",
                        "Confirma colangitis biliar primaria aguda",
                    ],
                    1,
                    "En la hepatitis alcohólica aguda las transaminasas rara vez superan 300–400 U/L y predomina AST/ALT >2; elevaciones >1,000 U/L obligan a investigar paracetamol (toxicidad potenciada por alcohol), isquemia o virus.",
                ),
                preg(
                    "Un paciente de 50 años con diagnóstico clínico de hepatitis alcohólica aguda presenta BT 15 mg/dL, TP 21 segundos (control 12 s -> mDF = 56.4), MELD 25, ascitis moderada y fiebre de 38.1 °C. ¿Cuál es el paso OBLIGATORIO antes de iniciar prednisolona?",
                    [
                        "Iniciar prednisolona 40 mg VO hoy mismo porque la fiebre es propia de la hepatitis alcohólica",
                        "Realizar despistaje completo de infección (hemocultivos, urocultivo, Rx tórax y paracentesis diagnóstica) y tratar cualquier sepsis antes de considerar esteroides",
                        "Iniciar pentoxifilina 400 mg c/8 h como primera línea porque supera a los esteroides",
                        "Indicar naltrexona y alta a domicilio",
                    ],
                    1,
                    "La infección activa no controlada contraindica iniciar corticosteroides; todo paciente con HAA grave requiere despistaje infeccioso completo incluyendo paracentesis si hay ascitis antes de administrar prednisolona.",
                ),
                preg(
                    "Una mujer de 47 años con hepatitis alcohólica grave (MELD 23, despistaje infeccioso negativo) recibió 7 días de prednisolona 40 mg/día. Al recalcular su respuesta al día 7 obtiene un índice de Lille de 0.31. ¿Cuál es la conducta correcta?",
                    [
                        "Suspender de inmediato la prednisolona por falta de respuesta",
                        "Cambiar a pentoxifilina oral por 21 días",
                        "Duplicar la dosis de prednisolona a 80 mg/día",
                        "Continuar prednisolona 40 mg/día hasta completar el esquema de 28 días manteniendo soporte nutricional y vigilancia infecciosa",
                    ],
                    3,
                    "Un índice de Lille <0.45 al día 7 confirma respuesta favorable a corticosteroides y justifica completar el ciclo de 28 días de prednisolona.",
                ),
                preg(
                    "Un varón de 53 años recuperándose de una hepatitis alcohólica grave con cirrosis Child-Pugh B presenta taquicardia, temblor grueso y agitación por abstinencia aguda alcohólica (CIWA-Ar = 16). ¿Qué benzodiacepina y qué suplemento son de elección?",
                    [
                        "Lorazepam (u oxazepam) por metabolismo exclusivo de glucuronidación, más tiamina intravenosa",
                        "Diazepam en dosis altas diarias más disulfiram oral",
                        "Clordiazepóxido más naltrexona oral",
                        "Haloperidol en monoterapia sin tiamina",
                    ],
                    0,
                    "En hepatopatía avanzada se prefieren benzodiacepinas sin oxidación hepática ni metabolitos activos prolongados (lorazepam u oxazepam) junto con tiamina IV para prevenir encefalopatía de Wernicke.",
                ),
            ],
            "caso": {
                "titulo": "Ictericia intensa y fiebre en bebedor crónico: protocolo de hepatitis alcohólica grave",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa un hombre de 48 años con consumo de 100 g de alcohol diarios durante 8 años (última ingesta hace 4 días) por ictericia progresiva de 3 semanas, astenia y distensión abdominal. Signos vitales: T 37.9 °C, FC 104 lpm, PA 108/66 mmHg, sin encefalopatía. Laboratorios: BT 14.0 mg/dL, AST 174 U/L, ALT 64 U/L, GGT 420 U/L, leucocitos 14,900/mm³ (84 % neutrófilos), TP 20 s (control 12 s; mDF = 50.8), creatinina 0.9 mg/dL (MELD 23). El USG Doppler descarta dilatación biliar y trombosis portal, mostrando ascitis moderada. ¿Qué debes hacer primero?",
                        "opciones": [
                            {
                                "t": "Integrar hepatitis alcohólica grave (mDF >=32, MELD >20), realizar despistaje infeccioso completo (paracentesis diagnóstica, hemocultivos, urocultivo, Rx tórax), iniciar tiamina IV, soporte nutricional (35–40 kcal/kg/d) y protocolo CIWA-Ar con lorazepam si requiere",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente secuencia clínica. Reconociste los criterios NIAAA y de gravedad, pero priorizaste descartar infecciones ocultas (incluyendo PBE) antes de exponer al paciente a esteroides.",
                            },
                            {
                                "t": "Administrar inmediatamente prednisolona 40 mg VO y omitir la paracentesis porque no tiene dolor abdominal ni rebote",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error peligroso. La PBE puede cursar asintomática y administrar esteroides con infección no tratada eleva dramáticamente la mortalidad por choque séptico.",
                            },
                            {
                                "t": "Solicitar CPRE urgente para drenar la vía biliar y diferir la evaluación nutricional hasta que baje la bilirrubina",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Incorrecto. El ultrasonido ya descartó obstrucción biliar; una CPRE innecesaria conlleva alto riesgo en coagulopatía y la nutrición temprana es pilar terapéutico en HAA.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La paracentesis reporta 65 PMN/mm³ (sin PBE), el examen de orina y la radiografía de tórax son normales, los cultivos preliminares son negativos y las serologías VHB/VHC son no reactivas. El paciente permanece estable sin sangrado digestivo. ¿Qué esquema farmacológico específico inicias y cuándo reevalúas su continuidad?",
                        "opciones": [
                            {
                                "t": "Iniciar prednisolona 40 mg VO cada 24 horas (considerando N-acetilcisteína IV adyuvante 5 días) y programar evaluación obligatoria al día 7 con el índice de Lille",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Conducta basada en evidencia (STOPAH/ACG 2024). Sin contraindicaciones infecciosas ni hemorrágicas, la prednisolona es primera línea y el índice de Lille al día 7 guía la seguridad.",
                            },
                            {
                                "t": "Iniciar pentoxifilina 400 mg VO c/8 h por 28 días como monoterapia porque tiene mejor supervivencia que los esteroides",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Desactualizado. El ensayo STOPAH demostró que la pentoxifilina no reduce la mortalidad a 28 ni a 90 días y ya no se recomienda en guías actuales.",
                            },
                            {
                                "t": "Iniciar prednisolona 40 mg/d por 28 días fijos sin necesidad de medir bilirrubina ni creatinina antes de terminar el mes",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Riesgoso: sin calcular el índice de Lille al día 7 podrías mantener un esteroide ineficaz durante 3 semanas adicionales disparando el riesgo de sepsis fatal.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Al día 7 de prednisolona la bilirrubina total desciende de 14.0 a 8.9 mg/dL, la creatinina se mantiene en 0.8 mg/dL y el índice de Lille calculado es 0.24. El paciente tolera dieta hiperproteica (1.3 g/kg/d) y manifiesta deseo genuino de dejar el alcohol. ¿Qué plan de continuación y egreso corresponde?",
                        "opciones": [
                            {
                                "t": "Completar los 28 días de prednisolona (Lille <0.45), mantener soporte nutricional sin restringir proteínas, vincular a rehabilitación de adicciones y valorar baclofeno o acamprosato como apoyo anticraving seguro",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Manejo sobresaliente. Un Lille <0.45 confirma respuesta al esteroide, y la combinación de abstinencia estructurada, nutrición óptima y anticraving hepáticamente seguro maximiza la supervivencia al año.",
                            },
                            {
                                "t": "Suspender hoy la prednisolona por el Lille de 0.24 e iniciar disulfiram 250 mg diarios al egreso",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Doble error: un Lille <0.45 indica buena respuesta (se continúa hasta 28 días), y el disulfiram está contraindicado en hepatopatía grave por riesgo de hepatitis fulminante.",
                            },
                            {
                                "t": "Completar 28 días de prednisolona pero indicar dieta estricta baja en proteínas (<0.6 g/kg/d) y permitir consumo social de 2 cervezas los fines de semana",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Contraproducente: restringir proteínas agrava la sarcopenia y la mortalidad, y cualquier consumo de alcohol tras una HAA grave precipita recaída y descompensación fatal.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor clínico. Aplicaste los criterios NIAAA, priorizaste el despistaje de infecciones antes de corticosteroides, utilizaste el índice de Lille al día 7 y diseñaste un egreso seguro centrado en abstinencia y nutrición.",
                    },
                },
            },
        },

        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b3-hepatitis-virales-autoinmunes",
            "titulo": "Hepatitis virales crónicas (VHB y VHC) y hepatopatías autoinmunes",
            "anio": "R2",
            "bloque": 3,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Fases de VHB crónica, entecavir/TDF/TAF y profilaxis contra reactivación en anti-CD20; curación de VHC con AAD pangenotípicos y vigilancia residual de CHC; diagnóstico y manejo de hepatitis autoinmune, colangitis biliar primaria y colangitis esclerosante primaria.",
            "minutos": 18,
            "preguntaInicial": "Un varón de 56 años diagnosticado con linfoma difuso de células B grandes iniciará esquema R-CHOP con rituximab. Su serología basal muestra HBsAg negativo, anti-HBc total positivo y anti-HBs 45 mUI/mL con transaminasas normales: ¿existe riesgo real de reactivación de hepatitis B y qué conducta profiláctica obligatoria debes instituir?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las hepatitis virales crónicas (VHB y VHC) y las hepatopatías autoinmunes —hepatitis autoinmune (HAI), colangitis biliar primaria (CBP) y colangitis esclerosante primaria (CEP)— representan pilares esenciales de la hepatología del internista R2. En la última década su pronóstico cambió radicalmente gracias a los análogos de alta barrera genética, los antivirales de acción directa (AAD) pangenotípicos que curan >95 % de la VHC y las terapias dirigidas en colestasis autoinmune. Dominar la serología, prevenir reactivaciones virales letales bajo inmunosupresión y distinguir daño hepatocelular de colestásico evita cirrosis, falla fulminante y neoplasias hepatobiliares.",
                "secciones": [
                    {
                        "titulo": "Historia natural, serología y fases clínicas de la hepatitis B crónica",
                        "rotulos": [
                            "Cronicidad y panel serológico VHB",
                            "Infección crónica HBeAg+ vs hepatitis",
                            "Infección crónica HBeAg- y mutante precore",
                            "Infección resuelta y ADNccc persistente",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-hepatitis-autoinmune",
                            "Mapa diagnóstico y terapéutico de las hepatitis virales crónicas (VHB/VHC) y las hepatopatías autoinmunes.",
                        ),
                        "puntos": [
                            "La hepatitis B crónica se define por la persistencia del antígeno de superficie (HBsAg) durante más de seis meses. Todo adulto debe contar con el tamizaje serológico triple universal recomendado por CDC y AASLD: HBsAg, anticuerpo contra el antígeno de superficie (anti-HBs) y anticuerpo total contra el core (anti-HBc total). Esta tríada separa de forma inequívoca susceptibilidad vacunal, inmunidad tras vacunación (solo anti-HBs positivo), infección resuelta (HBsAg negativo con anti-HBc positivo) e infección crónica activa.",
                            "La historia natural de la VHB crónica es dinámica y se clasifica por estado de HBeAg, carga viral (ADN-VHB), actividad de ALT y grado de fibrosis. La infección crónica HBeAg positiva (antes fase inmunotolerante) muestra ADN-VHB muy elevado (>10⁷ UI/mL), ALT persistentemente normal y mínima inflamación, típica del contagio perinatal en adultos jóvenes. En contraste, la hepatitis crónica HBeAg positiva (inmunoactiva) cursa con ADN-VHB >20,000 UI/mL, ALT elevada (>1–2× LSN) y progresión acelerada de fibrosis.",
                            "Tras la seroconversión de HBeAg a anti-HBe muchos pacientes evolucionan a infección crónica HBeAg negativa (antes portador inactivo: ADN-VHB <2,000 UI/mL, ALT normal y bajo riesgo de cirrosis). Sin embargo, la selección de mutantes precore o del promotor del core origina hepatitis crónica HBeAg negativa (ADN-VHB >2,000 UI/mL con ALT fluctuante), un fenotipo con alto riesgo de cirrosis y carcinoma hepatocelular que exige monitorización periódica estrecha de ALT y carga viral.",
                            "Incluso tras la depuración espontánea de HBsAg (infección resuelta con anti-HBc total positivo y ADN-VHB sérico indetectable), el virus persiste de por vida en el núcleo de los hepatocitos en forma de ADN circular covalentemente cerrado (ADNccc) y genoma viral integrado. Por esta razón biológica no existe curación esterilizante completa y cualquier inmunosupresión intensa puede reactivar la replicación viral desde el reservorio hepático y desencadenar hepatitis fulminante.",
                        ],
                    },
                    {
                        "titulo": "Tratamiento de VHB, vigilancia de CHC y prevención de reactivación por inmunosupresión",
                        "rotulos": [
                            "Indicaciones de tratamiento antiviral",
                            "Análogos de alta barrera genética",
                            "Vigilancia de CHC incluso sin cirrosis",
                            "Profilaxis obligatoria en inmunosupresión",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-hepatitis-autoinmune",
                            "Criterios de inicio de entecavir/TDF/TAF en VHB crónica y algoritmo de profilaxis contra reactivación viral bajo anti-CD20 o quimioterapia.",
                        ),
                        "puntos": [
                            "El tratamiento antiviral de primera línea suprime de forma sostenida el ADN-VHB para frenar la progresión a cirrosis, revertir fibrosis y reducir la incidencia de carcinoma hepatocelular. Está indicado sin demora en todo paciente con cirrosis (compensada o descompensada) y ADN-VHB detectable independientemente de la ALT, en hepatitis crónica inmunoactiva (HBeAg+ con ADN >20,000 UI/mL o HBeAg- con ADN >2,000 UI/mL más ALT elevada o fibrosis >=F2) y en antecedentes familiares de CHC o vasculitis como poliarteritis nodosa.",
                            "Los análogos de nucleós(t)idos con alta barrera genética frente a resistencia son entecavir (0.5 mg/día en ayuno; 1 mg/día si exposición previa a lamivudina o cirrosis descompensada), fumarato de disoproxilo de tenofovir (TDF 300 mg/día) y tenofovir alafenamida (TAF 25 mg/día). En pacientes con enfermedad renal crónica, osteopenia u osteoporosis se prefieren entecavir o TAF sobre TDF; durante el embarazo con ADN-VHB >200,000 UI/mL en el tercer trimestre se elige TDF para bloquear la transmisión vertical.",
                            "Por integración directa del ADN viral en el genoma hepatocitario, la VHB puede originar carcinoma hepatocelular incluso en ausencia de cirrosis establecida. Las guías AASLD recomiendan vigilancia semestral con ultrasonido hepático más alfa-fetoproteína en todos los cirróticos por VHB y en portadores no cirróticos de alto riesgo: hombres asiáticos >=40 años, mujeres asiáticas >=50 años, personas de ascendencia africana subsahariana desde edad temprana y cualquier portador con familiar de primer grado con CHC.",
                            "Antes de iniciar quimioterapia, agentes depletores de linfocitos B anti-CD20 (rituximab, obinutuzumab), anti-TNF, inhibidores JAK o esteroides prolongados (>=10–20 mg/día de prednisona durante >=4 semanas) solicita siempre HBsAg y anti-HBc total. Los fármacos anti-CD20 confieren un riesgo muy elevado (>10 %) de reactivación viral potencialmente mortal incluso en pacientes HBsAg negativos con anti-HBc positivo, obligando a profilaxis con entecavir, TDF o TAF desde el inicio y hasta 12–18 meses tras concluir el anti-CD20.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 62 años con artritis reumatoide y cirrosis compensada iniciará rituximab. Su tamizaje basal reporta HBsAg negativo, anti-HBc total positivo, anti-HBs positivo en 120 mUI/mL y ADN-VHB indetectable. ¿La presencia de anti-HBs protege lo suficiente como para omitir profilaxis antiviral?",
                            "respuesta": "No. Aunque tenga anti-HBs positivo, la terapia anti-CD20 (rituximab) conlleva un riesgo muy alto (>10 %) de reactivación de VHB en cualquier paciente con anti-HBc total positivo debido al ADNccc intrahepático. Es obligatorio iniciar profilaxis antiviral con entecavir, TDF o TAF antes o al inicio de rituximab y mantenerla durante todo el tratamiento y al menos 12 a 18 meses tras la última dosis.",
                        },
                    },
                    {
                        "titulo": "Hepatitis C crónica: tamizaje universal, AAD pangenotípicos y seguimiento poscuración",
                        "rotulos": [
                            "Tamizaje universal y confirmación ARN-VHC",
                            "Evaluación basal de fibrosis e interacciones",
                            "Esquemas pangenotípicos y contraindicación de IP",
                            "RVS12 y vigilancia residual de CHC",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-hepatitis-autoinmune",
                            "Ruta simplificada de diagnóstico y curación de hepatitis C crónica con antivirales de acción directa pangenotípicos y seguimiento pos-RVS12.",
                        ),
                        "puntos": [
                            "Se recomienda tamizaje universal de hepatitis C con anti-VHC al menos una vez en todo adulto >=18 años y en cada embarazo. Un anti-VHC reactivo solo indica exposición y exige siempre confirmar infección activa mediante PCR cuantitativa (ARN-VHC), pues 20–30 % aclaran espontáneamente el virus y no requieren terapia.",
                            "Casi todo paciente con ARN-VHC detectable merece tratamiento curativo independientemente de su fibrosis o consumo de sustancias. La evaluación basal incluye fibrosis no invasiva (FIB-4/elastografía), Child-Pugh, serología obligatoria de VHB (riesgo de reactivación oculta al curar VHC) y VIH, más revisión estricta de interacciones (amiodarona con sofosbuvir por bradicardia grave, IBP o inductores CYP).",
                            "Dos esquemas orales pangenotípicos curan >95 %: sofosbuvir/velpatasvir (12 semanas) y glecaprevir/pibrentasvir (8 semanas en naïve, útil incluso en cirrosis Child A y diálisis). Regla absoluta: los inhibidores de proteasa ('-previr', como glecaprevir) están CONTRAINDICADOS en cirrosis descompensada Child-Pugh B o C por riesgo de descompensación fatal; allí se usa sofosbuvir/velpatasvir con ribavirina o por 24 semanas.",
                            "La curación se define por respuesta viral sostenida a 12 semanas postratamiento (RVS12: ARN-VHC indetectable). Pacientes F0–F2 logran alta hepatológica definitiva salvo riesgo de reinfección; en cambio, quienes tenían fibrosis avanzada o cirrosis (F3–F4) conservan riesgo residual de CHC y DEBEN mantener ultrasonido hepático semestral indefinidamente.",
                        ],
                    },
                    {
                        "titulo": "Hepatitis autoinmune (HAI): fenotipos, criterios diagnósticos y tratamiento",
                        "rotulos": [
                            "Presentación clínica y autoanticuerpos",
                            "Hipergammaglobulinemia IgG y biopsia obligatoria",
                            "Inducción con esteroides y azatioprina diferida",
                            "Metas de remisión bioquímica y recaída",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-hepatitis-autoinmune-biliar",
                            "Diferenciación serológica, histológica y terapéutica entre hepatitis autoinmune (hepatitis de interfaz linfoplasmocitaria), CBP y CEP.",
                        ),
                        "puntos": [
                            "La hepatitis autoinmune (HAI) predomina en mujeres (3–4:1), se asocia a otras autoinmunidades (tiroiditis, celíaca, LES) y va desde transaminasemia asintomática hasta falla hepática aguda. La HAI tipo 1 (predominante en adultos) presenta ANA y/o ASMA (anti-SLA/LP), mientras la tipo 2 (juvenil) cursa con anti-LKM1 o anti-LC1.",
                            "El perfil clásico es hepatocelular con elevación selectiva de IgG sérica (>1.1–1.5× LSN). Los criterios simplificados integran autoanticuerpos, IgG, exclusión viral e histología; la biopsia hepática es prácticamente obligatoria antes de inmunosuprimir a largo plazo y revela hepatitis de interfaz linfoplasmocitaria, rosetas hepatocitarias y emperipolesis.",
                            "La inducción de elección combina prednisona (40–60 mg/d; o budesonida 9 mg/d SOLO en no cirróticos sin cuadro agudo grave) con azatioprina (50–100 mg/d). Conviene diferir la azatioprina dos semanas para confirmar respuesta al esteroide, evitar hepatotoxicidad cuando la bilirrubina supera 6 mg/dL y verificar actividad o genotipo de TPMT.",
                            "La meta terapéutica es remisión bioquímica completa: normalización estricta tanto de ALT/AST como de IgG sérica, manteniendo con azatioprina (o micofenolato en intolerancia, nunca en embarazo). Las recaídas al suspender superan 50–80 %, por lo que el retiro solo se intenta tras >=2–3 años de remisión bioquímica sostenida e idealmente histología inactiva.",
                        ],
                    },
                    {
                        "titulo": "Colangitis biliar primaria (CBP) y colangitis esclerosante primaria (CEP)",
                        "rotulos": [
                            "CBP: perfil colestásico y anticuerpos AMA",
                            "Tratamiento de CBP: AUDC y segunda línea",
                            "CEP: varones con CUCI y colangio-RM",
                            "Complicaciones y vigilancia oncológica en CEP",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-hepatitis-autoinmune-biliar",
                            "Comparación de la colangiopatía autoinmune de pequeños conductos (CBP, AMA+) frente a las estenosis multifocales en cuentas de rosario de la CEP.",
                        ),
                        "puntos": [
                            "La colangitis biliar primaria (CBP) produce destrucción inmune progresiva de los conductos biliares intrahepáticos pequeños y predomina marcadamente en mujeres de mediana edad (9:1) con fatiga, prurito colestásico, xantelasmas y osteopenia. El diagnóstico se establece SIN biopsia hepática al reunir al menos dos de tres criterios: fosfatasa alcalina >=1.5× LSN de origen hepático (confirmada por GGT) sin obstrucción biliar, anticuerpos antimitocondriales (AMA) positivos (>95 %) o anti-sp100/gp210, o histología con colangitis destructiva no supurativa florida.",
                            "El tratamiento universal de primera línea en CBP es ácido ursodesoxicólico (AUDC) a 13–15 mg/kg/día de por vida, que retrasa la fibrosis y mejora la supervivencia libre de trasplante. Ante respuesta bioquímica incompleta al año (~30–40 %, criterios de París II o Toronto) se añade terapia de segunda línea: agonistas PPAR (elafibranor, seladelpar o bezafibrato) o ácido obeticólico (estrictamente contraindicado en cirrosis descompensada o con hipertensión portal clínicamente significativa). El prurito se maneja con colestiramina (separada 4 horas del AUDC), rifampicina o naltrexona.",
                            "La colangitis esclerosante primaria (CEP) causa estenosis fibrosantes multifocales intra y/o extrahepáticas; predomina en varones (2:1) y se asocia en 70–80 % a EII (especialmente pancolitis ulcerosa leve). El estudio diagnóstico de elección es la colangio-RM, que muestra patrón en 'cuentas de rosario'; la CPRE se reserva para estenosis dominantes sintomáticas, colangitis o cepillado citológico.",
                            "Ningún fármaco mejora de forma concluyente la supervivencia en CEP y dosis altas de AUDC (>28 mg/kg/d) son nocivas y están contraindicadas. La prioridad es la vigilancia oncológica estricta por riesgo muy elevado de colangiocarcinoma (colangio-RM/USG + CA 19-9 anuales), cáncer vesicular (colecistectomía ante pólipos >=8 mm) y cáncer colorrectal (colonoscopía anual desde el diagnóstico si hay EII).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 51 años acude por prurito vespertino y fatiga de 8 meses de evolución. Sus laboratorios muestran FA 390 U/L (LSN 120), GGT 310 U/L, ALT 48 U/L, bilirrubina total 1.1 mg/dL, USG abdominal sin dilatación biliar y AMA positivo 1:320. ¿Requiere biopsia hepática para confirmar el diagnóstico y cuál es el tratamiento de primera línea?",
                            "respuesta": "No requiere biopsia hepática: cumple dos de los tres criterios diagnósticos de colangitis biliar primaria (colestasis bioquímica con FA elevada de origen hepático + AMA positivo en ausencia de obstrucción biliar). El tratamiento de primera línea es ácido ursodesoxicólico (AUDC) 13–15 mg/kg/día de por vida, evaluando respuesta bioquímica a los 12 meses y vigilando densidad mineral ósea y vitaminas liposolubles.",
                        },
                    },
                    {
                        "titulo": "Síndromes de sobreposición, toxicidad farmacológica y vigilancia metabólica",
                        "rotulos": [
                            "Síndrome de sobreposición CBP-HAI (París)",
                            "Diferenciación frente a DILI autoinmune",
                            "Vigilancia ósea y vitaminas liposolubles",
                            "Indicaciones de trasplante en colestasis y HAI",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-hepatitis-autoinmune",
                            "Integración clínica de síndromes de sobreposición, soporte óseo-nutricional y criterios de referencia a trasplante en hepatopatías virales y autoinmunes.",
                        ),
                        "puntos": [
                            "Alrededor del 8–10 % de pacientes con CBP desarrollan síndrome de sobreposición CBP-HAI. Los criterios de París exigen >=2 criterios de CBP más >=2 de HAI (ALT >5× LSN, IgG >2× LSN o ASMA+, y hepatitis de interfaz moderada-grave en biopsia obligatoria), indicando terapia combinada con AUDC, esteroides y azatioprina.",
                            "Un imitador frecuente es la lesión hepática por fármacos con fenotipo autoinmune (DILI-AIH) causada por nitrofurantoína, minociclina, metildopa, hidralazina, anti-TNF o inhibidores de puntos de control inmunitario. Aunque la biopsia imita HAI clásica, suspender el fármaco permite habitualmente remisión sin inmunosupresión indefinida tras un curso corto de esteroides.",
                            "Las colestasis crónicas (CBP y CEP) predisponen a osteoporosis y déficit de vitaminas liposolubles (A, D, E, K) por escasas sales biliares intestinales. Realiza DEXA basal y cada 2 años, suplementa calcio y vitamina D, corrige INR con vitamina K parenteral cuando corresponde y vacuna contra VHA y VHB.",
                            "El trasplante hepático es la terapia definitiva ante cirrosis descompensada (MELD >=15), falla hepática aguda por HAI refractaria a esteroides, colangitis bacterianas recurrentes graves en CEP o prurito intratable. Aunque puede existir recurrencia en el injerto, la supervivencia postrasplante a 5 años supera el 80–85 %.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen comparativo de hepatitis virales crónicas y hepatopatías autoinmunes",
                    "columnas": [
                        "Entidad",
                        "Marcador / estándar diagnóstico",
                        "Tratamiento de primera línea",
                        "Vigilancia / precaución crítica",
                    ],
                    "filas": [
                        [
                            "VHB crónica",
                            "HBsAg >6 m, HBeAg, ADN-VHB, ALT y fibrosis",
                            "Entecavir, TDF o TAF (alta barrera genética)",
                            "Profilaxis obligatoria ante rituximab (incluso si HBsAg-/anti-HBc+)",
                        ],
                        [
                            "VHC crónica",
                            "Anti-VHC + confirmación con ARN-VHC cuantitativo",
                            "Sofosbuvir/velpatasvir (12 s) o glecaprevir/pibrentasvir (8 s)",
                            "NO usar IP ('-previr') en Child B/C; mantener USG CHC si F3/F4",
                        ],
                        [
                            "Hepatitis autoinmune",
                            "IgG alta, ANA/ASMA (T1) o LKM1 (T2) + biopsia",
                            "Prednisona + azatioprina diferida (verificar TPMT)",
                            "Meta: normalizar ALT e IgG; descartar DILI y recaída al retiro",
                        ],
                        [
                            "Colangitis biliar primaria",
                            "Mujeres, FA alta + AMA+ (>95 %); biopsia opcional",
                            "AUDC 13–15 mg/kg/d (2ª línea: agonistas PPAR / OCA)",
                            "Vigilar DEXA y vitaminas A/D/E/K; OCA contraindicado en cirrosis descomp.",
                        ],
                        [
                            "Colangitis esclerosante",
                            "Varones con CUCI; colangio-RM 'cuentas de rosario'",
                            "Sin terapia curativa (evitar AUDC >28 mg/kg/d); trasplante",
                            "Alto riesgo de colangiocarcinoma (RM+CA19-9 anual) y CCR (colonoscopía anual)",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Administrar rituximab (u otro anti-CD20) o quimioterapia inmunosupresora sin tamizar HBsAg y anti-HBc total ni dar profilaxis antiviral: riesgo de reactivación de VHB y falla hepática fulminante.",
                    "Prescribir esquemas de VHC que contengan inhibidores de proteasa (como glecaprevir/pibrentasvir) en pacientes con cirrosis descompensada Child-Pugh B o C.",
                    "Suspender la vigilancia semestral de carcinoma hepatocelular tras lograr RVS12 en un paciente con hepatitis C que ya presentaba fibrosis F3 o cirrosis previa.",
                    "Indicar dosis altas de ácido ursodesoxicólico (>28 mg/kg/día) en colangitis esclerosante primaria u omitir colonoscopía anual desde el diagnóstico si coexiste EII.",
                ],
                "perlas": [
                    "Todo paciente con anti-HBc total positivo —incluso con HBsAg negativo y anti-HBs positivo— conserva ADNccc intrahepático y requiere profilaxis con entecavir/TDF/TAF si recibe anti-CD20 (rituximab).",
                    "Un anti-VHC reactivo exige siempre confirmar con ARN-VHC; los AAD pangenotípicos curan >95 % (RVS12), pero jamás uses inhibidores de proteasa ('-previr') en Child-Pugh B/C.",
                    "En VHB puede aparecer CHC sin cirrosis por integración viral, y en VHC curada (RVS12) con F3/F4 previa la vigilancia semestral con USG debe mantenerse indefinidamente.",
                    "La hepatitis autoinmune requiere biopsia (hepatitis de interfaz linfoplasmocitaria) y normalización estricta tanto de ALT como de IgG con prednisona + azatioprina diferida.",
                    "CBP (mujeres, AMA+, FA alta) se trata con AUDC 13–15 mg/kg/d sin requerir biopsia; CEP (varones con CUCI, colangio-RM en 'cuentas de rosario') obliga a vigilancia oncológica de colangiocarcinoma y CCR.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al tercer tema del bloque: hepatitis virales crónicas (VHB y VHC) y hepatopatías autoinmunes. Esta sesión reúne decisiones de altísimo impacto clínico donde un tamizaje oportuno evita muertes por reactivación viral y el diagnóstico exacto entre daño hepatocelular y colestásico preserva el hígado por décadas.",
                "puentes": [
                    "Comencemos descifrando el panel serológico de la hepatitis B y las fases dinámicas que separan infección controlada de hepatitis inmunoactiva.",
                    "Pasemos ahora al tratamiento de VHB con análogos de alta barrera, los grupos que vigilan CHC sin cirrosis y la profilaxis obligatoria ante inmunosupresión como rituximab.",
                    "Enfoquémonos en la revolución curativa de la hepatitis C: tamizaje universal, esquemas pangenotípicos, la prohibición de inhibidores de proteasa en Child B/C y qué vigilar tras la RVS12.",
                    "Entremos al terreno autoinmune con la hepatitis autoinmune: cómo interpretar IgG, autoanticuerpos y biopsia para iniciar prednisona y azatioprina con seguridad.",
                    "Contrastemos las dos grandes colangiopatías autoinmunes: colangitis biliar primaria con AMA y AUDC frente a colangitis esclerosante primaria con cuentas de rosario y vigilancia oncológica.",
                    "Cerraremos integrando síndromes de sobreposición, DILI con fenotipo autoinmune, protección ósea y los momentos exactos para referir a trasplante hepático.",
                ],
                "cierre": "Llévate cuatro reglas inquebrantables de esta lección: tamiza siempre HBsAg y anti-HBc antes de inmunosuprimir; evita inhibidores de proteasa en VHC con Child B/C y conserva la vigilancia de CHC en F3/F4; busca normalizar ALT e IgG en HAI; y jamás descuides la vigilancia de colangiocarcinoma y colon en la CEP.",
            },
            "guias": [
                {
                    "nombre": "AASLD–IDSA HCV Guidance: Recommendations for Testing, Managing, and Treating Hepatitis C (Clin Infect Dis)",
                    "anio": 2023,
                    "url": "https://www.hcvguidelines.org/",
                },
                {
                    "nombre": "AASLD Practice Guidance on Prevention, Diagnosis, and Treatment of Chronic Hepatitis B (Terrault et al., Hepatology)",
                    "anio": 2018,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/29405329/",
                },
                {
                    "nombre": "AASLD Practice Guidance and Guidelines on Diagnosis and Management of Autoimmune Hepatitis (Mack et al., Hepatology)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/31863477/",
                },
                {
                    "nombre": "EASL Clinical Practice Guidelines on Sclerosing Cholangitis & PBC Management Updates (J Hepatol)",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/35738507/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué pruebas componen el tamizaje serológico triple universal recomendado para hepatitis B en adultos?",
                    "HBsAg, anti-HBs y anti-HBc total: permiten diferenciar susceptibilidad, inmunidad vacunal, infección resuelta (riesgo de reactivación) e infección crónica.",
                ),
                card(
                    "¿Por qué puede reactivarse la hepatitis B en un paciente con HBsAg negativo y anti-HBc total positivo?",
                    "Porque el VHB persiste indefinidamente en el núcleo hepatocitario en forma de ADN circular covalentemente cerrado (ADNccc) que replica bajo inmunosupresión intensa.",
                ),
                card(
                    "¿Cuál es la conducta ante un paciente HBsAg negativo / anti-HBc positivo que iniciará rituximab (anti-CD20)?",
                    "Iniciar profilaxis antiviral obligatoria con entecavir, TDF o TAF antes o al inicio de rituximab y mantenerla al menos 12–18 meses después de la última dosis.",
                ),
                card(
                    "¿Qué análogos de VHB se prefieren en pacientes con enfermedad renal crónica u osteoporosis, y cuál durante el embarazo?",
                    "En ERC u osteoporosis se prefieren entecavir o TAF sobre TDF; durante el embarazo con ADN-VHB >200,000 UI/mL el fármaco de elección es TDF.",
                ),
                card(
                    "¿Qué prueba debe solicitarse siempre tras un resultado reactivo de anticuerpos anti-VHC?",
                    "ARN-VHC cuantitativo por PCR para confirmar infección viral activa, ya que 20–30 % aclaran espontáneamente el virus y no requieren tratamiento.",
                ),
                card(
                    "¿Qué clase de antivirales de acción directa contra VHC está estrictamente contraindicada en cirrosis Child-Pugh B o C?",
                    "Los inhibidores de proteasa (fármacos terminados en '-previr', como glecaprevir/pibrentasvir) por riesgo de toxicidad hepática grave y descompensación fatal.",
                ),
                card(
                    "Tras lograr curación de VHC (RVS12), ¿qué pacientes deben mantener vigilancia semestral de carcinoma hepatocelular?",
                    "Todos los pacientes que tenían fibrosis avanzada (F3) o cirrosis (F4) antes del tratamiento deben continuar ultrasonido hepático semestral de por vida.",
                ),
                card(
                    "¿Qué autoanticuerpos distinguen la hepatitis autoinmune tipo 1 de la tipo 2 y qué hallazgo histológico es característico?",
                    "Tipo 1: ANA y/o ASMA (anti-SLA/LP); Tipo 2: anti-LKM1 o anti-LC1. La biopsia muestra hepatitis de interfaz con infiltrado denso linfoplasmocitario y rosetas.",
                ),
                card(
                    "¿Cuál es el esquema inicial estándar en hepatitis autoinmune y cuál es la meta bioquímica de remisión?",
                    "Prednisona + azatioprina introducida de forma diferida a las 2 semanas (tras verificar TPMT y bilirrubina); la meta es normalizar estrictamente ALT/AST e IgG.",
                ),
                card(
                    "¿Qué criterios permiten diagnosticar colangitis biliar primaria (CBP) sin biopsia y cuál es su primera línea terapéutica?",
                    "FA elevada de origen hepático (>=1.5× LSN) + AMA positivos (o anti-sp100/gp210) sin obstrucción biliar. Primera línea: ácido ursodesoxicólico (AUDC) 13–15 mg/kg/día.",
                ),
                card(
                    "¿Cuál es el estudio diagnóstico de elección en colangitis esclerosante primaria (CEP) y qué patrón muestra?",
                    "Colangiorresonancia magnética (colangio-RM), que demuestra estenosis multifocales alternando con dilataciones en patrón de 'cuentas de rosario'.",
                ),
                card(
                    "¿Qué dos neoplasias obligan a vigilancia estricta desde el diagnóstico en un paciente con CEP y colitis ulcerosa?",
                    "Colangiocarcinoma (colangio-RM/USG + CA 19-9 anuales) y cáncer colorrectal (colonoscopía de vigilancia anual desde el diagnóstico de CEP).",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 60 años con linfoma folicular iniciará esquema con rituximab. Su tamizaje basal reporta HBsAg negativo, anti-HBc total positivo, anti-HBs 80 mUI/mL, ALT normal y ADN-VHB indetectable. ¿Cuál es la conducta más segura?",
                    [
                        "No dar antiviral porque anti-HBs positivo garantiza inmunidad estéril completa",
                        "Iniciar profilaxis con entecavir, TDF o TAF al comenzar rituximab y mantenerla al menos 12–18 meses tras la última dosis",
                        "Repetir HBsAg solo si el paciente desarrolla ictericia clínica",
                        "Administrar una dosis de refuerzo de vacuna contra VHB en lugar de antiviral",
                    ],
                    1,
                    "La terapia anti-CD20 conlleva riesgo muy alto (>10 %) de reactivación letal en pacientes anti-HBc positivos independientemente del título de anti-HBs, requiriendo profilaxis antiviral prolongada.",
                ),
                preg(
                    "Una mujer de 48 años con cirrosis compensada por VHB tiene HBsAg positivo, HBeAg negativo, ADN-VHB de 4,200 UI/mL, ALT normal (26 U/L) y tasa de filtración glomerular de 38 mL/min/1.73 m² con osteopenia. ¿Cuál es la decisión terapéutica óptima?",
                    [
                        "Observar sin tratamiento porque la ALT está normal y es HBeAg negativa",
                        "Iniciar interferón pegilado semanal durante 48 semanas",
                        "Iniciar entecavir (ajustado a función renal) o tenofovir alafenamida (TAF) de manera indefinida",
                        "Iniciar lamivudina oral en monoterapia",
                    ],
                    2,
                    "Todo paciente con cirrosis y ADN-VHB detectable requiere tratamiento antiviral sin importar la ALT; ante ERC y osteopenia se prefieren entecavir o TAF sobre TDF, y el interferón está contraindicado o evitado en cirrosis.",
                ),
                preg(
                    "Un hombre de 57 años con infección crónica por VHC (ARN-VHC 2.4 millones UI/mL) y cirrosis descompensada Child-Pugh B (ascitis controlada, BT 2.6 mg/dL, albúmina 2.9 g/dL) acude para elegir terapia antiviral directa. ¿Qué esquema está CONTRAINDICADO y cuál es adecuado?",
                    [
                        "Glecaprevir/pibrentasvir está contraindicado por contener inhibidor de proteasa; indicar sofosbuvir/velpatasvir (con ribavirina o 24 semanas)",
                        "Sofosbuvir/velpatasvir está contraindicado; indicar glecaprevir/pibrentasvir por 8 semanas",
                        "Todos los AAD están contraindicados en Child B; esperar al trasplante sin tratar",
                        "Tratar solo con ácido ursodesoxicólico y ribavirina en monoterapia",
                    ],
                    0,
                    "Los inhibidores de proteasa ('-previr') como glecaprevir están contraindicados en cirrosis Child-Pugh B/C por hepatotoxicidad y descompensación fatal; sofosbuvir/velpatasvir es el régimen pangenotípico seguro.",
                ),
                preg(
                    "Una paciente de 63 años con cirrosis compensada por VHC (FibroScan previo 19 kPa) completó 12 semanas de sofosbuvir/velpatasvir y hoy tiene ARN-VHC indetectable a las 12 semanas postratamiento (RVS12) con ALT normal. ¿Qué seguimiento a largo plazo debes indicarle?",
                    [
                        "Alta definitiva de hepatología porque la curación del virus elimina el riesgo de carcinoma hepatocelular",
                        "Continuar vigilancia indefinida de carcinoma hepatocelular con ultrasonido abdominal (con o sin AFP) cada 6 meses",
                        "Repetir un segundo ciclo de AAD en 1 año como consolidación",
                        "Iniciar prednisona para prevenir hepatitis autoinmune posviral",
                    ],
                    1,
                    "Aunque la RVS12 reduce sustancialmente el riesgo de CHC, en pacientes con fibrosis avanzada (F3) o cirrosis (F4) previa persiste un riesgo residual que exige vigilancia semestral indefinida.",
                ),
                preg(
                    "Una mujer de 39 años con tiroiditis de Hashimoto presenta astenia, ALT 420 U/L, AST 360 U/L, FA 110 U/L, IgG sérica de 2,850 mg/dL (2× LSN), ANA 1:320, ASMA 1:160 y serologías virales negativas. ¿Qué estudio confirma el diagnóstico y cuál es el tratamiento inicial de elección?",
                    [
                        "Colangio-RM; iniciar ácido ursodesoxicólico en monoterapia",
                        "Biopsia hepática (buscando hepatitis de interfaz linfoplasmocitaria); inducir con prednisona y añadir azatioprina diferida a las 2 semanas",
                        "Elastografía transitoria; iniciar resmetirom oral",
                        "CPRE diagnóstica; iniciar antibiótico de amplio espectro",
                    ],
                    1,
                    "El patrón hepatocelular con IgG elevada y ANA/ASMA sugiere HAI tipo 1; la biopsia hepática es estándar para confirmar hepatitis de interfaz linfoplasmocitaria y el esquema inicial es prednisona más azatioprina diferida.",
                ),
                preg(
                    "En una paciente de 54 años con colangitis biliar primaria (FA 3.2× LSN, AMA positivo, sin cirrosis) tratada durante 12 meses con AUDC 14 mg/kg/día, la fosfatasa alcalina persiste en 2.4× LSN. ¿Cuál es la estrategia terapéutica adecuada?",
                    [
                        "Suspender el AUDC por completo porque fracasó",
                        "Mantener AUDC y agregar terapia de segunda línea (agonista PPAR como elafibranor/seladelpar/bezafibrato o ácido obeticólico si no hay cirrosis descompensada/HTP)",
                        "Iniciar prednisona 60 mg/día en monoterapia sin revisar histología",
                        "Aumentar AUDC a 35 mg/kg/día",
                    ],
                    1,
                    "En CBP con respuesta bioquímica incompleta al año de AUDC se mantiene el AUDC y se añade un agente de segunda línea (agonista PPAR u OCA en pacientes elegibles sin cirrosis descompensada/HTP).",
                ),
                preg(
                    "Un varón de 34 años con pancolitis ulcerosa presenta elevación persistente de fosfatasa alcalina (410 U/L) y GGT (380 U/L) con AMA negativo. La colangio-RM revela estenosis multifocales alternadas con dilataciones en la vía biliar intra y extrahepática ('cuentas de rosario'). ¿Qué diagnóstico y medida de vigilancia corresponden?",
                    [
                        "Colangitis biliar primaria AMA-negativa; dar AUDC 30 mg/kg/día sin vigilancia colónica",
                        "Colangitis esclerosante primaria (CEP); vigilancia anual de colangiocarcinoma (colangio-RM/USG + CA 19-9) y colonoscopía anual desde el diagnóstico",
                        "Coledocolitiasis residual simple; realizar colecistectomía sin seguimiento posterior",
                        "Hepatitis autoinmune tipo 2; iniciar micofenolato",
                    ],
                    1,
                    "La CEP se asocia estrechamente a CUCI, se diagnostica con colangio-RM ('cuentas de rosario') y obliga a vigilancia anual tanto de colangiocarcinoma como de neoplasia colorrectal.",
                ),
                preg(
                    "Una mujer de 67 años que tomó nitrofurantoína profiláctica durante 14 meses por infecciones urinarias recurrentes desarrolla ALT 520 U/L, IgG 2,200 mg/dL, ANA 1:160 y hepatitis de interfaz en la biopsia. ¿Qué entidad debes considerar prioritariamente en el diagnóstico diferencial?",
                    [
                        "Lesión hepática inducida por fármacos con fenotipo autoinmune (DILI-AIH) por nitrofurantoína: suspender el fármaco de inmediato y dar curso breve de esteroides con alta probabilidad de no requerir inmunosupresión indefinida",
                        "Colangitis esclerosante primaria inducida por antibióticos",
                        "Hepatitis C oculta seronegativa",
                        "Síndrome de Gilbert tardío",
                    ],
                    0,
                    "Nitrofurantoína y minociclina son causas clásicas de DILI con fenotipo autoinmune; identificar y retirar el agente causal permite habitualmente suspender el esteroide sin recaída crónica.",
                ),
            ],
            "caso": {
                "titulo": "Serología VHB oculta antes de rituximab y vigilancia de hepatopatía crónica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te interconsultan en hematología por un varón de 58 años recién diagnosticado con linfoma difuso de células B grandes que comenzará R-CHOP (con rituximab) en 48 horas. El residente de hematología solicitó únicamente HBsAg, que resultó negativo, con ALT 24 U/L y anti-VHC negativo. ¿Qué paso diagnóstico es indispensable ANTES de autorizar la primera infusión de rituximab?",
                        "opciones": [
                            {
                                "t": "Solicitar el panel completo de VHB incluyendo anti-HBc total y anti-HBs (y ADN-VHB si anti-HBc resulta positivo), pues un HBsAg negativo no descarta infección pasada con ADNccc reactivable por rituximab",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente criterio preventivo. Omitir anti-HBc total antes de terapias anti-CD20 es una de las causas evitables más frecuentes de hepatitis B fulminante hospitalaria.",
                            },
                            {
                                "t": "Autorizar rituximab de inmediato porque HBsAg negativo y ALT normal excluyen cualquier riesgo relacionado con VHB",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico de seguridad. En portadores de infección pasada (HBsAg-/anti-HBc+), el rituximab conlleva >10 % de riesgo de reactivación grave con alta mortalidad.",
                            },
                            {
                                "t": "Realizar biopsia hepática percutánea urgente antes de la quimioterapia",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Innecesario y riesgoso: el tamizaje serológico completo (HBsAg, anti-HBc total y anti-HBs) define el riesgo de reactivación sin requerir biopsia.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El panel ampliado reporta HBsAg negativo, anti-HBc total positivo, anti-HBs 62 mUI/mL y ADN-VHB basal indetectable. Su creatinina es 1.5 mg/dL (TFG 48 mL/min/1.73 m²) y tiene osteopenia previa. ¿Qué estrategia profiláctica debes indicar ahora?",
                        "opciones": [
                            {
                                "t": "Iniciar profilaxis antiviral con entecavir (ajustado a TFG) o tenofovir alafenamida (TAF) antes o al comienzo del rituximab, manteniéndola durante toda la quimioterapia y al menos 12–18 meses después de la última dosis",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Conducta impecable acorde a AASLD/EASL. Entecavir y TAF combinan alta barrera genética con seguridad renal y ósea, y la cobertura debe extenderse 12–18 meses pos-anti-CD20 por la reconstitución tardía de linfocitos B.",
                            },
                            {
                                "t": "No dar profilaxis antiviral porque tiene anti-HBs de 62 mUI/mL y ADN-VHB indetectable; solo repetir ALT cada 3 meses",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Insuficiente con anti-CD20: la terapia anticipada (solo vigilar) no se recomienda con rituximab por la rapidez y gravedad de la reactivación, aun con anti-HBs presente.",
                            },
                            {
                                "t": "Prescribir lamivudina por 30 días y suspenderla al terminar el primer ciclo de R-CHOP",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error: la lamivudina tiene baja barrera genética con altas tasas de resistencia, y suspender la profilaxis precozmente expone a reactivación tardía durante la recuperación inmunológica.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Durante la evaluación integral también detectas que su hermana de 52 años, quien lo acompaña a consulta, refiere prurito persistente, fatiga, FA en 3.4× LSN, GGT elevada, USG biliar normal y AMA positivo 1:640 (sin cirrosis). Te preguntan cuál es el manejo adecuado para ambos casos en seguimiento ambulatorio. ¿Cuál es la respuesta integral correcta?",
                        "opciones": [
                            {
                                "t": "En el paciente con linfoma mantener entecavir/TAF hasta 12–18 meses pos-rituximab vigilando ALT y ADN-VHB al suspender; en su hermana confirmar CBP sin requerir biopsia, iniciar AUDC 13–15 mg/kg/día, evaluar respuesta bioquímica al año y solicitar densitometría ósea",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Síntesis brillante de ambas ramas del tema: prevención sostenida de reactivación VHB y manejo basado en guías de colangitis biliar primaria con protección ósea.",
                            },
                            {
                                "t": "Suspender el antiviral del paciente al completar 6 ciclos de R-CHOP y biopsiar obligatoriamente a la hermana antes de iniciar prednisona 60 mg/día",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: el antiviral debe prolongarse 12–18 meses tras rituximab, y la CBP clásica con AMA positivo no necesita biopsia ni esteroides como primera línea sino AUDC.",
                            },
                            {
                                "t": "Iniciar interferón pegilado en el paciente con linfoma e indicar AUDC a 30 mg/kg/día en la hermana",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inadecuado: el interferón no se usa como profilaxis ante quimioterapia y la dosis correcta de AUDC en CBP es 13–15 mg/kg/día.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste el tamizaje completo VHB previo a anti-CD20, la selección renalmente segura de entecavir/TAF con duración adecuada post-rituximab y el abordaje diagnóstico-terapéutico moderno de la colangitis biliar primaria.",
                    },
                },
            },
        },

        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b3-cirrosis-complicaciones-avanzadas",
            "titulo": "Complicaciones avanzadas de la cirrosis",
            "anio": "R2",
            "bloque": 3,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Síndrome hepatorrenal-LRA según criterios ADQI/ICA 2024 y manejo con terlipresina/norepinefrina + albúmina, hidrotórax hepático y empiema bacteriano espontáneo, síndrome hepatopulmonar frente a hipertensión portopulmonar, carcinoma hepatocelular (LI-RADS y BCLC) y criterios de trasplante hepático (MELD 3.0 y Milán).",
            "minutos": 18,
            "preguntaInicial": "Ingresa un varón de 61 años con cirrosis descompensada y ascitis refractaria por aumento de creatinina de 0.9 a 2.5 mg/dL tras 48 horas de suspender diuréticos y recibir albúmina 1 g/kg/día sin respuesta, sin choque, sin nefrotóxicos ni proteinuria significativa, con SpO2 97 %: ¿cómo confirmas SHR-LRA, qué vasoconstrictor eliges y qué complicación pulmonar debes vigilar estrechamente?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Cuando la cirrosis avanza hacia hipertensión portal grave e insuficiencia hepatocelular, emergen síndromes multiorgánicos de alta mortalidad que definen el criterio del internista R2. En esta lección integrarás el síndrome hepatorrenal-lesión renal aguda (SHR-LRA) bajo el consenso ADQI-ICA 2024, las reglas de seguridad del hidrotórax hepático y del empiema bacteriano espontáneo, el contraste entre síndrome hepatopulmonar e hipertensión portopulmonar, el diagnóstico no invasivo del carcinoma hepatocelular (LI-RADS/BCLC) y la referencia oportuna a trasplante hepático con MELD 3.0 y criterios de Milán.",
                "secciones": [
                    {
                        "titulo": "Síndrome hepatorrenal-LRA (consenso ADQI-ICA 2024): fisiopatología y diagnóstico",
                        "rotulos": [
                            "Vasodilatación esplácnica e hipoperfusión",
                            "Criterios diagnósticos ADQI-ICA 2024",
                            "Algoritmo inicial ante LRA en cirrosis",
                            "Diferenciación entre SHR-LRA y NTA",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-shr-chc-celiaca",
                            "Mecanismos hemodinámicos del síndrome hepatorrenal-LRA y su diferenciación diagnóstica frente a lesión renal estructural y carcinoma hepatocelular.",
                        ),
                        "puntos": [
                            "El síndrome hepatorrenal-lesión renal aguda (SHR-LRA, antes SHR tipo 1) es una falla renal funcional grave y potencialmente reversible en pacientes con cirrosis y ascitis. La hipertensión portal desencadena vasodilatación arterial esplácnica mediada por óxido nítrico, disminuyendo el volumen arterial efectivo y activando intensamente el sistema renina-angiotensina-aldosterona, el sistema simpático y la vasopresina; esto produce vasoconstricción renal extrema precipitada frecuentemente por infecciones (especialmente PBE), hemorragia digestiva o paracentesis masivas sin reposición adecuada de albúmina.",
                            "Según el consenso internacional ADQI-ICA 2024, el SHR-LRA permanece como un diagnóstico de exclusión que exige: cirrosis con ascitis; LRA definida por criterios KDIGO (aumento de creatinina >=0.3 mg/dL en 48 horas o >=50 % respecto al basal en los últimos 7 días, u oliguria <=0.5 mL/kg/h durante >=6 horas); ausencia de respuesta tras 24 horas (antes 48 h) de retiro de diuréticos y expansión guiada de volumen con albúmina IV (1 g/kg/día, máximo 100 g/día) cuando existe depleción de volumen; ausencia de choque o exposición reciente a nefrotóxicos (AINEs, aminoglucósidos, contraste); y ausencia de nefropatía estructural (proteinuria <500 mg/día, <50 eritrocitos por campo y ultrasonido renal normal).",
                            "Ante toda elevación aguda de creatinina en un paciente cirrótico actúa con un paquete ordenado desde la primera hora: suspende diuréticos, vasodilatadores, IECA/ARA-II, betabloqueadores no selectivos (ante hipotensión o LRA estadio >=2) y cualquier fármaco nefrotóxico; realiza despistaje infeccioso completo incluyendo paracentesis diagnóstica obligatoria para descartar PBE; valora el estado de volemia con ultrasonido a la cabecera (POCUS de pulmón y vena cava inferior) para evitar sobrecarga; y administra albúmina IV durante 24–48 horas solo ante sospecha de hipovolemia.",
                            "Diferenciar SHR-LRA de necrosis tubular aguda (NTA) resulta decisivo porque únicamente el SHR responde a vasoconstrictores esplácnicos. El antecedente de choque séptico prolongado, la presencia de cilindros granulosos lodosos pardos o células epiteliales tubulares en el sedimento urinario y la elevación de biomarcadores tubulares como NGAL urinario apoyan NTA; en cambio, un sedimento urinario blando con fracción excretada de sodio muy baja (<0.1–0.2 %) y sin lesión estructural sustenta SHR-LRA.",
                        ],
                    },
                    {
                        "titulo": "Tratamiento vasoconstrictor del SHR-LRA: terlipresina, norepinefrina y seguridad respiratoria",
                        "rotulos": [
                            "Terlipresina + albúmina: primera línea",
                            "Alerta de insuficiencia respiratoria y ACLF",
                            "Norepinefrina en UCI y papel limitado de midodrina",
                            "Metas de respuesta, diálisis y trasplante",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-cirrosis-avanzada",
                            "Protocolo terapéutico del SHR-LRA con vasoconstrictores más albúmina, monitorización de sobrecarga pulmonar y terapia puente al trasplante.",
                        ),
                        "puntos": [
                            "Confirmado el SHR-LRA, inicia vasoconstrictor esplácnico más albúmina IV (20–40 g/d evitando sobrecarga). La primera línea (ensayo CONFIRM, AASLD/EASL) es terlipresina (agonista V1), preferentemente en infusión IV continua (2 mg/24 h titulando hasta 12 mg/d) o bolos (0.5–1 mg c/4–6 h), buscando elevar la PAM 10–15 mmHg.",
                            "El ensayo CONFIRM alertó sobre insuficiencia respiratoria aguda y edema pulmonar con terlipresina más exceso de albúmina, sobre todo en ACLF grado 3, hipoxemia basal (SpO2 <90 %) o creatinina >=5 mg/dL. Monitoriza saturación, congestión pulmonar clínica/POCUS e isquemia coronaria o mesentérica, suspendiendo terlipresina ante cualquier deterioro respiratorio o isquémico.",
                            "En UCI o sin terlipresina disponible, la norepinefrina en infusión continua por vía central (elevando PAM >=10 mmHg) logra tasas equivalentes de reversión del SHR-LRA a menor costo. La combinación oral de midodrina más octreótide es netamente inferior y solo sirve como recurso temporal cuando no existe vasoconstrictor IV.",
                            "La respuesta completa es el descenso de creatinina a <=0.3 mg/dL del basal (máximo 14 días; suspender al día 4 si no hay mejoría pese a dosis escalada). La terapia de reemplazo renal se reserva como puente en candidatos a trasplante hepático (o ante hiperkalemia/acidosis/edema refractario), pues solo el trasplante cura definitivamente el SHR.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 59 años con cirrosis alcohólica, ascitis refractaria y SHR-LRA confirmado (creatinina 2.9 mg/dL, MELD 27, ACLF grado 1) recibe terlipresina IV más albúmina 40 g/día. Al segundo día presenta disnea súbita, estertores crepitantes bilaterales y SpO2 86 % con líneas B difusas en POCUS pulmonar. ¿Cuál es la intervención inmediata?",
                            "respuesta": "Suspender de inmediato tanto la terlipresina como la infusión adicional de albúmina, iniciar oxigenoterapia y manejo de edema agudo pulmonar por sobrecarga de volumen inducida por vasoconstricción más albúmina (valorando diurético de asa o ultrafiltración/TRR si anúrico). La terlipresina está formalmente contraindicada ante hipoxemia o sobrecarga respiratoria activa.",
                        },
                    },
                    {
                        "titulo": "Hidrotórax hepático y empiema bacteriano espontáneo: reglas de seguridad pleural",
                        "rotulos": [
                            "Fisiopatología y predominio derecho",
                            "Análisis pleural y empiema espontáneo",
                            "Prohibición absoluta de sonda endopleural",
                            "Manejo médico escalonado, TIPS y trasplante",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-cirrosis-avanzada",
                            "Abordaje diagnóstico y terapéutico del hidrotórax hepático y del empiema bacteriano espontáneo evitando drenajes pleurales permanentes.",
                        ),
                        "puntos": [
                            "El hidrotórax hepático ocurre en 5–10 % de los cirróticos como un derrame trasudativo (>500 mL) sin cardiopatía ni neumopatía primaria. Se produce por paso de ascitis a través de defectos diafragmáticos hacia el tórax por presión pleural negativa; es derecho en >80–85 % de los casos y puede aparecer con mínima ascitis clínica.",
                            "Todo derrame nuevo o sintomático exige toracocentesis diagnóstica para confirmar trasudado (gradiente albúmina suero-pleura >1.1 g/dL) y descartar empiema bacteriano espontáneo (EBE): >=250 PMN/mm³ con cultivo positivo o >=500 PMN/mm³ con cultivo negativo sin neumonía. El EBE se trata como PBE con cefalosporina de tercera generación IV más albúmina, SIN tubo pleural.",
                            "Está ESTRICTAMENTE PROHIBIDO colocar sonda endopleural o drenaje permanente en el hidrotórax hepático no empiematoso ni en el EBE sin pus franco. La producción continua de ascitis provoca pérdidas masivas de litros diarios, depleción proteica, hipotensión, hiponatremia, LRA, sobreinfección y mortalidad hospitalaria >50 %.",
                            "El tratamiento inicial consiste en restricción de sodio (<2 g/d) y diuréticos (espironolactona más furosemida), más toracocentesis evacuadoras intermitentes (<=1.5–2 L por sesión para evitar edema por reexpansión) si hay disnea. En hidrotórax refractario, el TIPS actúa como puente eficaz hacia el trasplante hepático definitivo.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones vasculares pulmonares: síndrome hepatopulmonar vs hipertensión portopulmonar",
                        "rotulos": [
                            "SHP: dilatación intrapulmonar y ortodeoxia",
                            "Ecocardiograma con burbujas tardías en SHP",
                            "HPP: vasoconstricción pulmonar precapilar",
                            "Impacto opuesto sobre el trasplante hepático",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-cirrosis-avanzada",
                            "Comparación fisiopatológica, diagnóstica y pronóstica entre síndrome hepatopulmonar (SHP) e hipertensión portopulmonar (HPP).",
                        ),
                        "puntos": [
                            "El síndrome hepatopulmonar (SHP) reúne la tríada de hepatopatía crónica con hipertensión portal, dilataciones vasculares intrapulmonares (shunt funcional derecha-izquierda) e hipoxemia arterial (gradiente alveolo-arterial >=15 mmHg, o >=20 mmHg en >64 años, con PaO2 <80 mmHg). Clínicamente produce disnea progresiva, acropaquia, cianosis, abundantes arañas vasculares, platipnea (empeoramiento de la disnea al pasar a bipedestación) y ortodeoxia (caída de PaO2 >=4 mmHg o SpO2 >=5 % al ponerse de pie).",
                            "El estudio confirmatorio de elección para SHP es el ecocardiograma transtorácico contrastado con solución salina agitada (prueba de burbujas): la aparición TARDÍA de microburbujas en cavidades izquierdas entre el tercero y sexto ciclo cardiaco tras opacificar la aurícula derecha demuestra dilatación vascular intrapulmonar (en un foramen oval permeable aparecen antes del tercer ciclo). Sin farmacoterapia eficaz, el tratamiento consiste en oxígeno suplementario y trasplante hepático, que CURA completamente el SHP y otorga puntos de excepción MELD cuando PaO2 <60 mmHg.",
                            "La hipertensión portopulmonar (HPP) es fisiopatológicamente opuesta al SHP: se trata de hipertensión arterial pulmonar precapilar (grupo 1) secundaria a vasoconstricción y remodelado proliferativo arteriolar pulmonar en contexto de hipertensión portal. Su tamizaje inicia con ecocardiograma Doppler (velocidad pico de regurgitación tricuspídea >2.8–3.0 m/s) y requiere confirmación obligatoria por cateterismo cardiaco derecho: presión arterial pulmonar media (mPAP) >20 mmHg, PAWP <=15 mmHg y resistencia vascular pulmonar (RVP) >2 unidades Wood.",
                            "Sus implicaciones en trasplante son opuestas: mientras el SHP grave prioriza el trasplante, la HPP moderada-grave refractaria (mPAP >=45–50 mmHg) CONTRAINDICA el trasplante por falla ventricular derecha perioperatoria mortal. En HPP se suspenden betabloqueadores no selectivos y se administran vasodilatadores pulmonares (iPDE-5, ARE, prostaciclinas) para intentar reducir mPAP <35 mmHg.",
                        ],
                    },
                    {
                        "titulo": "Carcinoma hepatocelular (CHC): tamizaje semestral, criterios LI-RADS y sistema BCLC",
                        "rotulos": [
                            "Vigilancia semestral con USG y AFP",
                            "Diagnóstico no invasivo por imagen LI-RADS 5",
                            "Estadificación BCLC y terapias curativas",
                            "Quimioembolización e inmunoterapia sistémica",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-shr-chc-celiaca",
                            "Vigilancia de carcinoma hepatocelular, patrón vascular característico LI-RADS 5 (realce arterial y lavado venoso) y opciones terapéuticas BCLC.",
                        ),
                        "puntos": [
                            "Las guías AASLD 2023 recomiendan vigilancia semestral con ultrasonido abdominal más alfa-fetoproteína (AFP) en todo cirrótico (Child A–B, o Child C solo si candidato a trasplante) y en portadores no cirróticos de VHB de alto riesgo. Todo nódulo >=1 cm en USG o elevación sostenida de AFP (>20 ng/mL) indica TC o RM dinámica multifásica.",
                            "En cirrosis o VHB crónica el diagnóstico de CHC puede confirmarse SIN biopsia mediante criterios LI-RADS: una lesión >=1 cm con hiperrealce homogéneo en fase arterial (APHE) seguido de lavado ('washout') en fase venosa portal o tardía alcanza categoría LI-RADS 5 (>95–98 % de especificidad); solo las lesiones indeterminadas o atípicas (LI-RADS 4/M) requieren biopsia.",
                            "La estadificación BCLC guía la terapia integrando tumor, función hepática y ECOG. En estadios muy tempranos y tempranos (BCLC 0–A) se buscan terapias curativas: resección quirúrgica si lesión única sin HTP significativa, ablación térmica (radiofrecuencia/microondas) en tumores <=2–3 cm no resecables, o trasplante hepático si cumple criterios de Milán.",
                            "En estadio intermedio (BCLC B: multinodular sin invasión portal ni metástasis, Child A–B) se emplean quimioembolización (TACE) o radioembolización (TARE). En estadio avanzado (BCLC C: invasión portal o metástasis con Child A), la inmunoterapia combinada —atezolizumab más bevacizumab (exige endoscopía previa para tratar várices) o durvalumab más tremelimumab— desplazó a sorafenib como primera línea.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años con cirrosis compensada Child-Pugh A por MASLD presenta en su ultrasonido semestral un nódulo hepático de 2.8 cm y AFP de 110 ng/mL. La RM trifásica contrastada muestra hiperrealce intenso en fase arterial y lavado claro en fase venosa portal con cápsula periférica (LI-RADS 5), sin invasión portal ni metástasis. ¿Requiere biopsia hepática confirmatoria y qué modalidades curativas se valoran?",
                            "respuesta": "No requiere biopsia: en un paciente con cirrosis, una lesión >=1 cm clasificada como LI-RADS 5 (hiperrealce arterial + lavado portal) tiene especificidad >95 % para carcinoma hepatocelular. Al tratarse de un tumor único de 2.8 cm en estadio temprano (BCLC A dentro de criterios de Milán), las opciones curativas según hipertensión portal y comorbilidades son resección quirúrgica, trasplante hepático o ablación térmica.",
                        },
                    },
                    {
                        "titulo": "Evaluación para trasplante hepático: MELD 3.0, criterios de Milán, TIPS y contraindicaciones",
                        "rotulos": [
                            "Puntaje MELD-Na y actualización MELD 3.0",
                            "Cuándo referir y criterios de Milán",
                            "Indicaciones y límites del TIPS",
                            "Contraindicaciones y cuidado paliativo",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-cirrosis-avanzada",
                            "Criterios modernos de referencia y priorización para trasplante hepático (MELD 3.0, Milán, excepciones) y selección segura de TIPS.",
                        ),
                        "puntos": [
                            "La priorización para trasplante hepático estima la mortalidad a 90 días mediante MELD. El puntaje MELD 3.0 incorporó sexo femenino y albúmina sérica junto con bilirrubina, INR, creatinina (tope 3.0 mg/dL) y sodio, corrigiendo la desventaja histórica que padecían las mujeres por menor masa muscular.",
                            "Refiere a evaluación de trasplante desde MELD-Na o MELD 3.0 >=15, primera descompensación mayor (ascitis refractaria, PBE, encefalopatía recurrente, SHR, hemorragia refractaria) o CHC dentro de criterios de Milán: 1 lesión <=5 cm, o <=3 lesiones <=3 cm cada una, sin invasión vascular macroscópica ni metástasis. CHC en Milán y SHP con PaO2 <60 mmHg reciben puntos de excepción MELD.",
                            "El TIPS recubierto con PTFE es eficaz en hemorragia variceal de alto riesgo (TIPS temprano <=72 h en Child B con sangrado activo o Child C 10–13), ascitis refractaria e hidrotórax refractario. Precipita encefalopatía en 25–35 % y se contraindica en falla cardiaca grave, hipertensión pulmonar severa, sepsis activa, obstrucción biliar o disfunción hepática avanzada (MELD >18–20 electivo).",
                            "Son contraindicaciones absolutas de trasplante: cáncer extrahepático activo, CHC metastásico o con invasión vascular macroscópica, sepsis no controlada, enfermedad cardiopulmonar severa incorregible (HPP refractaria >=45–50 mmHg), consumo activo de sustancias sin apego a rehabilitación y ausencia de red de apoyo; en no candidatos integra precozmente cuidados paliativos.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Complicaciones avanzadas de la cirrosis: diagnóstico clave y decisiones críticas",
                    "columnas": [
                        "Complicación",
                        "Clave diagnóstica",
                        "Tratamiento de elección",
                        "Error grave / contraindicación",
                    ],
                    "filas": [
                        [
                            "SHR-LRA (ICA 2024)",
                            "Cirrosis+ascitis+LRA sin choque/nefrotóxicos, sin respuesta a albúmina",
                            "Terlipresina (o NE en UCI) + albúmina IV; trasplante definitivo",
                            "Usar terlipresina ante hipoxemia, edema pulmonar o ACLF-3 con sobrecarga",
                        ],
                        [
                            "Hidrotórax hepático / EBE",
                            "Derrame derecho >80 % trasudativo; EBE >=250 PMN+cultivo o >=500 PMN",
                            "Diuréticos, toracocentesis <=1.5–2 L, antibiótico en EBE, TIPS/trasplante",
                            "Colocar sonda endopleural (pérdida masiva proteica y mortalidad >50 %)",
                        ],
                        [
                            "Síndrome hepatopulmonar",
                            "Platipnea, ortodeoxia, burbujas tardías (3–6 ciclos) en ecocardiograma",
                            "Oxígeno suplementario y trasplante hepático (excepción si PaO2 <60)",
                            "Esperar respuesta a vasodilatadores pulmonares (no existen fármacos útiles)",
                        ],
                        [
                            "Hipertensión portopulmonar",
                            "Cateterismo derecho: mPAP >20 mmHg, PAWP <=15, RVP >2 UW",
                            "Vasodilatadores pulmonares (PDE-5, ARE, prostaciclinas); suspender BBNS",
                            "Trasplantar con mPAP >=45–50 mmHg refractaria (falla VD intraoperatoria)",
                        ],
                        [
                            "Carcinoma hepatocelular",
                            "USG+AFP c/6 m; TC/RM LI-RADS 5 (realce arterial + lavado portal)",
                            "BCLC 0–A: resección/ablación/trasplante (Milán); C: atezolizumab+bevacizumab",
                            "Biopsiar rutinariamente LI-RADS 5 o dar bevacizumab sin evaluar várices",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Colocar una sonda endopleural (toracostomía) en un paciente con hidrotórax hepático o empiema bacteriano espontáneo no purulento: desencadena depleción masiva de volumen, hiponatremia, LRA y muerte.",
                    "Mantener terlipresina e infusiones repetidas de albúmina en un paciente con SHR-LRA que desarrolla disnea, hipoxemia o signos de sobrecarga pulmonar (riesgo de edema agudo pulmonar mortal).",
                    "Enviar a trasplante hepático a un paciente con hipertensión portopulmonar grave no controlada (mPAP >=45–50 mmHg) o mantener betabloqueadores no selectivos en HPP establecida.",
                    "Omitir la endoscopía digestiva alta previa al inicio de atezolizumab más bevacizumab en CHC avanzado (alto riesgo de hemorragia variceal grave inducida por anti-VEGF).",
                ],
                "perlas": [
                    "El SHR-LRA es un diagnóstico de exclusión (sin choque, nefrotóxicos ni daño estructural y sin respuesta a albúmina); la terlipresina (o norepinefrina) + albúmina es primera línea vigilando siempre sobrecarga respiratoria.",
                    "En hidrotórax hepático (derecho >80 %) y en empiema bacteriano espontáneo JAMÁS coloques sonda endopleural: maneja con diuréticos, toracocentesis intermitente, antibióticos en EBE, TIPS y trasplante.",
                    "SHP (platipnea, ortodeoxia, burbujas tardías en 3–6 ciclos) se CURA con trasplante hepático; HPP (cateterismo mPAP >20, PAWP <=15, RVP >2 UW) en grado grave refractario CONTRAINDICA el trasplante.",
                    "La vigilancia de CHC (USG + AFP cada 6 meses) y la imagen trifásica LI-RADS 5 (hiperrealce arterial + lavado portal) permiten diagnosticar CHC en cirróticos sin necesidad de biopsia.",
                    "Refiere a trasplante hepático desde MELD-Na / MELD 3.0 >=15, primera descompensación mayor o CHC dentro de criterios de Milán (1 lesión <=5 cm o <=3 lesiones <=3 cm sin invasión vascular).",
                ],
            },
            "guion": {
                "entrada": "Avancemos al cuarto tema del bloque: complicaciones avanzadas de la cirrosis. Aquí abordarás las situaciones de mayor complejidad hemodinámica, pleural, pulmonar y oncológica de la hepatología hospitalaria, donde reconocer una sola contraindicación absoluta puede salvar directamente la vida del paciente.",
                "puentes": [
                    "Empecemos por el riñón del cirrótico: cómo aplicar los criterios ADQI-ICA 2024 para diagnosticar SHR-LRA y diferenciarlo de una necrosis tubular aguda.",
                    "Veamos ahora el tratamiento vasoconstrictor con terlipresina o norepinefrina más albúmina, poniendo foco especial en la alerta de sobrecarga respiratoria del ensayo CONFIRM.",
                    "Subamos al tórax para revisar el hidrotórax hepático y el empiema bacteriano espontáneo, y entender exactamente por qué la sonda endopleural está prohibida.",
                    "Contrastemos ahora dos complicaciones vasculares pulmonares opuestas en fisiopatología y trasplante: el síndrome hepatopulmonar y la hipertensión portopulmonar.",
                    "Entremos en la oncología del cirrótico con el carcinoma hepatocelular: vigilancia semestral, diagnóstico no invasivo LI-RADS 5 y estadificación terapéutica BCLC.",
                    "Cerraremos integrando MELD 3.0, los criterios de Milán, las indicaciones seguras de TIPS y cuándo referir tempranamente a trasplante hepático o cuidados paliativos.",
                ],
                "cierre": "Graba estas cuatro decisiones clave de cirrosis avanzada: trata SHR-LRA con terlipresina o norepinefrina vigilando el pulmón; jamás pongas sonda pleural en hidrotórax hepático; distingue SHP que se cura trasplantando de HPP grave que lo contraindica; y vigila el CHC cada seis meses aplicando LI-RADS y Milán.",
            },
            "guias": [
                {
                    "nombre": "Nadim MK et al. — Acute Kidney Injury and Hepatorenal Syndrome in Cirrhosis: ADQI-ICA Joint Consensus Report (J Hepatol)",
                    "anio": 2024,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/38556066/",
                },
                {
                    "nombre": "de Franchis R et al. — Baveno VII: Renewing Consensus in Portal Hypertension (J Hepatol)",
                    "anio": 2022,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/35120736/",
                },
                {
                    "nombre": "Singal AG et al. — AASLD Practice Guidance on Prevention, Diagnosis, and Treatment of Hepatocellular Carcinoma (Hepatology)",
                    "anio": 2023,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/37199193/",
                },
                {
                    "nombre": "Biggins SW et al. — Diagnosis, Evaluation, and Management of Ascites, Spontaneous Bacterial Peritonitis and Hepatorenal Syndrome: AASLD Practice Guidance (Hepatology)",
                    "anio": 2021,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/33942342/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué criterios definen el diagnóstico de exclusión del síndrome hepatorrenal-LRA (ADQI-ICA 2024)?",
                    "Cirrosis con ascitis + LRA (KDIGO) sin respuesta a retiro de diuréticos/albúmina (24 h), sin choque, sin nefrotóxicos recientes y sin nefropatía estructural (proteinuria <500 mg/d, <50 eritrocitos/campo, USG normal).",
                ),
                card(
                    "¿Cuál es la terapia farmacológica de primera línea en SHR-LRA y cuál es su alternativa equivalente en UCI?",
                    "Terlipresina IV (preferentemente en infusión continua) más albúmina IV; en terapia intensiva la norepinefrina IV más albúmina ofrece eficacia equivalente.",
                ),
                card(
                    "¿Qué complicación grave asociada a terlipresina más albúmina destacó el ensayo CONFIRM?",
                    "Insuficiencia respiratoria aguda y edema pulmonar por sobrecarga de volumen, especialmente en pacientes con ACLF grado 3, hipoxemia basal o creatinina >=5 mg/dL.",
                ),
                card(
                    "¿De qué lado ocurre >80 % de los casos de hidrotórax hepático y cuál es el procedimiento estrictamente proscrito?",
                    "Ocurre en el hemitórax derecho en >80–85 % por defectos diafragmáticos; la colocación de sonda endopleural está estrictamente prohibida por pérdida masiva proteica/hídrica y mortalidad >50 %.",
                ),
                card(
                    "¿Cómo se diagnostica y trata el empiema bacteriano espontáneo (EBE) en un paciente cirrótico?",
                    "Líquido pleural con >=250 PMN/mm³ + cultivo positivo (o >=500 PMN/mm³ con cultivo negativo) sin neumonía; se trata con cefalosporina de 3ª generación IV + albúmina SIN sonda pleural.",
                ),
                card(
                    "¿Qué signos clínicos y hallazgo ecocardiográfico confirman el síndrome hepatopulmonar (SHP)?",
                    "Platipnea y ortodeoxia con hipoxemia, confirmadas por aparición TARDÍA (3 a 6 ciclos cardiacos) de microburbujas en cavidades izquierdas tras solución salina agitada.",
                ),
                card(
                    "¿Qué parámetros en el cateterismo cardiaco derecho definen hipertensión portopulmonar (HPP)?",
                    "Hipertensión portal coexistente con mPAP >20 mmHg, PAWP <=15 mmHg y resistencia vascular pulmonar (RVP) >2 unidades Wood.",
                ),
                card(
                    "¿Cómo difiere la indicación de trasplante hepático entre el SHP grave y la HPP grave refractaria?",
                    "El SHP grave se CURA con trasplante hepático (excepción MELD si PaO2 <60 mmHg), mientras que la HPP grave refractaria (mPAP >=45–50 mmHg) CONTRAINDICA el trasplante.",
                ),
                card(
                    "¿Qué hallazgos en TC o RM trifásica definen un nódulo LI-RADS 5 diagnóstico de CHC sin requerir biopsia?",
                    "Lesión >=1 cm en paciente con cirrosis o VHB que presenta hiperrealce en fase arterial (APHE) seguido de lavado ('washout') en fase venosa portal o tardía.",
                ),
                card(
                    "¿Cuál es el esquema de vigilancia de CHC y la terapia sistémica de primera línea en CHC avanzado (BCLC C, Child A)?",
                    "Vigilancia con USG abdominal + AFP cada 6 meses. Primera línea en BCLC C: atezolizumab + bevacizumab (tras descartar/tratar várices por endoscopía) o durvalumab + tremelimumab.",
                ),
                card(
                    "¿Qué variables nuevas incorporó MELD 3.0 respecto a MELD-Na y a partir de qué puntaje se refiere a trasplante?",
                    "MELD 3.0 añadió sexo femenino y albúmina sérica (junto a BT, INR, creatinina y sodio); se refiere a evaluación de trasplante desde MELD >=15 o primera descompensación mayor.",
                ),
                card(
                    "¿Cuáles son los criterios de Milán para trasplante hepático en carcinoma hepatocelular?",
                    "Una lesión única <=5 cm, o hasta tres lesiones cada una <=3 cm, en ausencia de invasión vascular macroscópica y sin metástasis extrahepáticas.",
                ),
            ],
            "preguntas": [
                preg(
                    "Un varón de 60 años con cirrosis por VHC y ascitis ingresa con creatinina de 2.4 mg/dL (basal 0.9 mg/dL hace 5 días). Se suspenden diuréticos, se descarta PBE (30 PMN/mm³), no ha usado nefrotóxicos, está normotenso sin choque, el EGO carece de proteinuria o hematuria, el USG renal es normal y tras 24–48 horas de albúmina IV 1 g/kg/d la creatinina sube a 2.6 mg/dL (SpO2 97 %, sin congestión). ¿Cuál es el tratamiento de primera línea?",
                    [
                        "Iniciar terlipresina IV (preferentemente infusión continua) más albúmina IV vigilando saturación y sobrecarga pulmonar",
                        "Reiniciar furosemida y espironolactona a dosis dobles",
                        "Administrar ketorolaco IV para reducir inflamación renal",
                        "Iniciar hemodiálisis crónica definitiva inmediatamente sin vasoconstrictores",
                    ],
                    0,
                    "Cumple criterios ADQI-ICA 2024 de SHR-LRA; la terlipresina IV (o norepinefrina en UCI) combinada con albúmina es primera línea para revertir la vasoconstricción renal.",
                ),
                preg(
                    "Una mujer de 57 años con cirrosis descompensada ingresa por disnea progresiva y derrame pleural derecho masivo. La toracocentesis diagnóstica confirma trasudado (GASA pleural 1.7 g/dL) con 60 PMN/mm³ y cultivo negativo. ¿Qué procedimiento debes EVITAR estrictamente?",
                    [
                        "Toracocentesis evacuadora intermitente limitada a 1.5 litros",
                        "Colocación de sonda endopleural (toracostomía) para drenaje continuo",
                        "Restricción de sodio y ajuste de espironolactona más furosemida",
                        "Valoración de TIPS y evaluación para trasplante hepático si es refractario",
                    ],
                    1,
                    "La sonda endopleural está estrictamente proscrita en el hidrotórax hepático por pérdida continua masiva de líquido y proteínas, alteraciones electrolíticas, LRA, infección y mortalidad >50 %.",
                ),
                preg(
                    "Un cirrótico de 55 años con hidrotórax hepático derecho presenta fiebre de 38.4 °C y dolor pleurítico. La radiografía no muestra neumonía y la toracocentesis revela 640 PMN/mm³ en líquido pleural trasudativo. ¿Cuál es el diagnóstico y conducta terapéutica correcta?",
                    [
                        "Empiema paraneumónico complicado; colocar sonda endopleural gruesa de inmediato",
                        "Empiema bacteriano espontáneo (EBE); iniciar ceftriaxona o cefotaxima IV más albúmina SIN colocar sonda endopleural",
                        "Quilotórax traumático; iniciar nutrición parenteral exclusiva",
                        "Hidrotórax no infectado; aumentar dosis de furosemida",
                    ],
                    1,
                    "Un líquido pleural con >=500 PMN/mm³ (o >=250 PMN con cultivo positivo) sin neumonía define empiema bacteriano espontáneo; se trata como PBE con cefalosporina de 3ª generación IV + albúmina y sin sonda pleural.",
                ),
                preg(
                    "Un paciente de 53 años con cirrosis alcohólica consulta por disnea que empeora al ponerse de pie y mejora al acostarse; la oximetría cae de 95 % en decúbito supino a 86 % en bipedestación (PaO2 55 mmHg). El ecocardiograma con solución salina agitada muestra paso de burbujas a la aurícula izquierda en el quinto ciclo cardiaco. ¿Cuál es el diagnóstico y tratamiento curativo?",
                    [
                        "Hipertensión portopulmonar grave; sildenafil y contraindicación de trasplante",
                        "Foramen oval permeable congénito; cierre percutáneo con dispositivo",
                        "Síndrome hepatopulmonar (SHP); oxígeno suplementario y trasplante hepático con puntos de excepción MELD",
                        "Tromboembolia pulmonar crónica; tromboendarterectomía",
                    ],
                    2,
                    "Platipnea, ortodeoxia y aparición tardía (3–6 latidos) de burbujas en cavidades izquierdas confirman SHP; el trasplante hepático es curativo y otorga excepción MELD con PaO2 <60 mmHg.",
                ),
                preg(
                    "En un paciente de 58 años con cirrosis en evaluación para trasplante hepático, el ecocardiograma Doppler detecta PSAP estimada de 68 mmHg y el cateterismo cardiaco derecho confirma mPAP 48 mmHg, PAWP 10 mmHg y RVP 6.4 unidades Wood. ¿Qué conducta respecto al trasplante y a los betabloqueadores corresponde?",
                    [
                        "Trasplantar de urgencia esta semana porque la cirugía cura la hipertensión pulmonar",
                        "Diferir/contraindicar el trasplante mientras la mPAP sea refractaria >=45–50 mmHg, suspender betabloqueadores no selectivos e iniciar terapia vasodilatadora pulmonar específica",
                        "Aumentar propranolol a dosis máxima para bajar la presión portal y pulmonar",
                        "Colocar un TIPS urgente para reducir la presión arterial pulmonar",
                    ],
                    1,
                    "La HPP grave (mPAP >=45–50 mmHg) contraindica el trasplante por falla ventricular derecha mortal; se suspenden betabloqueadores no selectivos, se evita TIPS (aumenta precarga derecha) y se inicia terapia dirigida de HAP.",
                ),
                preg(
                    "Un varón de 66 años con cirrosis por VHB en vigilancia semestral presenta un nódulo hepático de 3.2 cm que en TC trifásica muestra hiperrealce intenso en fase arterial y lavado venoso portal claro (LI-RADS 5), sin otros nódulos ni invasión portal, con MELD 17 y ascitis moderada. ¿Qué afirmación es correcta?",
                    [
                        "Es obligatorio realizar biopsia percutánea antes de estadificar o planear tratamiento",
                        "El patrón LI-RADS 5 confirma CHC sin biopsia y, al cumplir criterios de Milán (único <=5 cm) con cirrosis descompensada, es excelente candidato a trasplante hepático",
                        "Supera criterios de Milán y solo califica para cuidados paliativos",
                        "Debe tratarse con prednisona y azatioprina",
                    ],
                    1,
                    "En cirrosis, LI-RADS 5 diagnostica CHC sin biopsia; una lesión única de 3.2 cm sin invasión vascular cumple holgadamente los criterios de Milán (<=5 cm) y con descompensación el trasplante es la terapia curativa óptima.",
                ),
                preg(
                    "Un paciente con cirrosis Child-Pugh A y carcinoma hepatocelular BCLC estadio C (trombosis tumoral de rama portal y nódulos pulmonares) iniciará terapia sistémica de primera línea con atezolizumab más bevacizumab. ¿Qué estudio es OBLIGATORIO realizar antes de la primera dosis?",
                    [
                        "Endoscopía digestiva alta (en los últimos 6 meses) para detectar y tratar várices esofágicas de alto riesgo antes de administrar bevacizumab",
                        "Biopsia renal percutánea",
                        "Prueba de aliento con lactulosa",
                        "Colangiopancreatografía retrógrada endoscópica (CPRE)",
                    ],
                    0,
                    "Bevacizumab (anti-VEGF) incrementa el riesgo de hemorragia variceal grave; por protocolo del ensayo IMbrave150 y guías AASLD es obligatorio evaluar y tratar várices mediante endoscopía previa.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones constituye una contraindicación para colocar un TIPS electivo por ascitis refractaria en un paciente cirrótico?",
                    [
                        "Paciente con MELD 11, bilirrubina 1.6 mg/dL y función cardiaca normal",
                        "Insuficiencia cardiaca grave, hipertensión pulmonar severa o encefalopatía hepática crónica refractaria / MELD muy elevado (>18–20)",
                        "Antecedente de una sola paracentesis evacuadora previa",
                        "Cirrosis de etiología metabólica (MASLD) compensada",
                    ],
                    1,
                    "El TIPS incrementa bruscamente el retorno venoso derecho y desvía sangre portal sin depurar amonio, por lo que está contraindicado en falla cardiaca grave, HTP pulmonar severa, encefalopatía refractaria o disfunción hepática avanzada.",
                ),
            ],
            "caso": {
                "titulo": "Lesión renal aguda, derrame pleural derecho y nódulo hepático en cirrosis avanzada",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en piso a un varón de 62 años con cirrosis descompensada por MASLD y ascitis que ingresa por oliguria y elevación de creatinina de 1.0 a 2.7 mg/dL en 4 días (PA 104/66 mmHg, FC 84 lpm, SpO2 96 %, sin estertores). Toma espironolactona 100 mg, furosemida 40 mg y carvedilol. ¿Cuál es tu paquete inicial prioritario?",
                        "opciones": [
                            {
                                "t": "Suspender diuréticos y carvedilol, descartar nefrotóxicos y PBE mediante paracentesis diagnóstica, tomar EGO/sedimento y USG renal, y administrar expansión controlada con albúmina IV (1 g/kg/d) evaluando volemia por POCUS durante 24 horas",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Algoritmo ADQI-ICA 2024 ejecutado a la perfección: retiro de precipitantes, exclusión obligatoria de infección oculta y nefropatía estructural, más prueba cuidadosa de volumen con albúmina.",
                            },
                            {
                                "t": "Aumentar furosemida a 80 mg IV cada 12 horas para forzar diuresis y solicitar TC abdominal con contraste yodado hoy",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error peligroso: los diuréticos empeoran la hipoperfusión renal y el contraste yodado innecesario añade nefrotoxicidad sobre una LRA en evolución.",
                            },
                            {
                                "t": "Iniciar terlipresina a dosis máxima inmediatamente sin suspender diuréticos ni hacer paracentesis ni EGO",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Prematuro e inseguro: el SHR-LRA es un diagnóstico de exclusión que exige descartar primero hipovolemia, PBE y lesión renal estructural.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La paracentesis muestra 40 PMN/mm³ (sin PBE), el EGO carece de proteinuria, hematuria y cilindros granulosos, el USG renal es normal y tras 24–48 horas de albúmina IV la creatinina subió a 2.9 mg/dL; además una Rx de tórax evidencia un derrame pleural derecho moderado sintomático (trasudado, 70 PMN/mm³). Permanece con SpO2 96 % y sin congestión alveolar. ¿Qué combinación terapéutica indicas?",
                        "opciones": [
                            {
                                "t": "Confirmar SHR-LRA e iniciar terlipresina IV (infusión continua preferente) más albúmina 20–40 g/d bajo estrecha vigilancia de SpO2/pulmón; para el hidrotórax hepático realizar toracocentesis evacuadora intermitente (<=1.5 L) evitando estrictamente colocar sonda endopleural",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo de excelencia: trataste el SHR-LRA con primera línea monitorizando sobrecarga pulmonar y evitaste la catástrofe iatrogénica de la sonda endopleural en hidrotórax hepático.",
                            },
                            {
                                "t": "Colocar sonda endopleural derecha para drenar continuamente el derrame e iniciar midodrina oral sola sin vasoconstrictor IV",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error grave: la sonda endopleural en hidrotórax hepático conlleva altísima mortalidad por depleción masiva y la midodrina es inferior a terlipresina/norepinefrina en SHR-LRA.",
                            },
                            {
                                "t": "Administrar 200 g diarios de albúmina sin vasoconstrictor durante 7 días y mantener en observación",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Inadecuado y riesgoso: el exceso de albúmina sin vasoconstrictor no revierte el SHR-LRA y precipita edema agudo pulmonar grave.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "El SHR-LRA revierte completamente a los 6 días (creatinina 1.1 mg/dL, MELD 3.0 = 21). Sin embargo, el USG abdominal de vigilancia detectó un nódulo de 2.4 cm en segmento VI; la RM trifásica confirma hiperrealce arterial y lavado venoso portal (LI-RADS 5) sin invasión vascular ni metástasis. Ecocardiograma sin HPP ni SHP. ¿Cuál es el paso definitivo en su plan de atención?",
                        "opciones": [
                            {
                                "t": "Confirmar diagnóstico no invasivo de CHC (LI-RADS 5) dentro de criterios de Milán y referir de forma prioritaria al programa de trasplante hepático (valorando terapia puente locorregional en lista de espera)",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Decisión magistral: integraste el diagnóstico no invasivo LI-RADS 5 sin biopsia innecesaria y la doble indicación de trasplante hepático (descompensación con MELD 3.0 >=15 tras SHR + CHC en criterios de Milán).",
                            },
                            {
                                "t": "Indicar biopsia percutánea obligatoria del nódulo y diferir la referencia a trasplante hasta que el MELD supere 30 puntos",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: LI-RADS 5 en cirrosis confirma CHC sin biopsia (evitando riesgo de sangrado/siembra) y la referencia a trasplante debe ocurrir desde MELD >=15 o CHC en Milán.",
                            },
                            {
                                "t": "Iniciar atezolizumab + bevacizumab como primera línea sin endoscopía previa y descartar trasplante por el antecedente de SHR",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Error de estadificación y seguridad: un tumor único de 2.4 cm en cirrosis descompensada es candidato a terapia curativa con trasplante, no a inmunoterapia paliativa de estadio avanzado.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor de hepatología avanzada. Aplicaste el consenso ADQI-ICA 2024 en SHR-LRA, evitaste la sonda pleural en hidrotórax hepático, diagnosticaste CHC por LI-RADS 5 y activaste oportunamente la ruta curativa de trasplante hepático.",
                    },
                },
            },
        },

        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b3-malabsorcion-pancreatitis-cronica",
            "titulo": "Síndromes de malabsorción y patología biliopancreática crónica",
            "anio": "R2",
            "bloque": 3,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Abordaje topográfico de la malabsorción y esteatorrea, enfermedad celíaca (anti-tTG sin suspender gluten, biopsia Marsh y celíaca refractaria), SIBO/IMO (prueba de aliento y rifaximina) y pancreatitis crónica (TIGAR-O, diabetes tipo 3c e insuficiencia pancreática exocrina con PERT).",
            "minutos": 18,
            "preguntaInicial": "Una mujer de 34 años con diarrea crónica de 8 meses, distensión posprandial, anemia ferropénica refractaria a hierro oral y pérdida de 6 kg acude preguntando si debe iniciar hoy una dieta libre de gluten antes de hacerse estudios: ¿por qué debes impedirlo antes del diagnóstico y qué par de pruebas iniciales solicitas?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Los síndromes de malabsorción y la patología biliopancreática crónica son causas frecuentes y subdiagnosticadas de diarrea crónica, pérdida ponderal, anemia refractaria y osteopenia en Medicina Interna R2. Separar una maldigestión luminal —insuficiencia pancreática exocrina o sobrecrecimiento bacteriano (SIBO)— de una enteropatía mucosa —paradigma de enfermedad celíaca— exige razonamiento topográfico y estudios en orden correcto. Dominar la regla de no suspender el gluten antes del diagnóstico, interpretar aliento y elastasa fecal, y prescribir terapia enzimática (PERT) y diabetes tipo 3c transforma el pronóstico.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología topográfica de la malabsorción y abordaje de la esteatorrea",
                        "rotulos": [
                            "Maldigestión luminal vs enteropatía mucosa",
                            "Mapa topográfico de absorción de nutrientes",
                            "Evaluación práctica de la esteatorrea",
                            "Pruebas discriminativas: elastasa y D-xilosa",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-malabsorcion-pancreas",
                            "Esquema topográfico e integrador de malabsorción intestinal, enfermedad celíaca, SIBO y pancreatitis crónica.",
                        ),
                        "puntos": [
                            "La asimilación normal de nutrientes integra tres fases secuenciales: fase luminal (hidrólisis mediante lipasa, proteasas y amilasa pancreáticas más emulsificación por sales biliares), fase mucosa (absorción por el borde en cepillo del enterocito) y fase postabsortiva o de transporte (linfáticos mesentéricos y circulación portal). Distinguir desde el interrogatorio entre maldigestión luminal (pancreatitis crónica, colestasis severa, SIBO) y enteropatía mucosa (enfermedad celíaca, enfermedad de Whipple, esprúe tropical, enfermedad de Crohn extensa) dirige racionalmente la selección de pruebas iniciales.",
                            "La topografía de las deficiencias nutricionales funciona como una brújula anatómica precisa: el duodeno y el yeyuno proximal absorben hierro, ácido fólico y calcio, de modo que una anemia ferropénica refractaria a hierro oral o una hipocalcemia con osteomalacia orientan fuertemente a enteropatía proximal como enfermedad celíaca. Por el contrario, el íleon terminal es el sitio exclusivo de absorción de vitamina B12 y recirculación de sales biliares; su enfermedad o resección (>100 cm) produce anemia megaloblástica, diarrea biliar y esteatorrea.",
                            "La esteatorrea —evacuaciones voluminosas, pálidas, oleosas, fétidas, flotantes y difíciles de arrastrar— traduce malabsorción lipídica y suele acompañarse de déficit de vitaminas liposolubles (A: ceguera nocturna; D: osteopenia/osteomalacia e hipocalcemia; E: ataxia y neuropatía periférica; K: prolongación de TP/INR y equimosis). Aunque la recolección de grasa fecal de 72 horas (>7 g/día bajo dieta de 100 g de grasa) sigue siendo el estándar de oro histórico, en la práctica clínica habitual se inicia con tinción cualitativa de Sudán III y elastasa-1 fecal.",
                            "La elastasa pancreática-1 fecal constituye la prueba indirecta no invasiva de elección para confirmar insuficiencia pancreática exocrina (IPE) porque no se degrada durante el tránsito intestinal ni se altera al ingerir enzimas porcinas: valores <200 mcg/g indican IPE y <100 mcg/g confirman IPE grave (siempre en heces formadas o semisólidas, pues la diarrea acuosa genera falsos positivos por dilución). La prueba de D-xilosa separaba clásicamente el daño mucoso del pancreático, pero hoy suele sustituirse por serología celíaca y biopsia duodenal.",
                        ],
                    },
                    {
                        "titulo": "Enfermedad celíaca: serología sin suspender gluten, biopsia Marsh y dieta estricta",
                        "rotulos": [
                            "Patogenia inmunológica HLA-DQ2/DQ8",
                            "Serología inicial: anti-tTG IgA + IgA total",
                            "Regla de oro: nunca suspender gluten antes",
                            "Biopsia duodenal (Marsh) y dieta vitalicia",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-shr-chc-celiaca",
                            "Lesión mucosa característica de la enfermedad celíaca (atrofia vellositaria, hiperplasia críptica y linfocitosis intraepitelial según Marsh).",
                        ),
                        "puntos": [
                            "La enfermedad celíaca es una enteropatía crónica autoinmune desencadenada por la ingesta de gluten (gliadina de trigo, cebada y centeno) en individuos genéticamente predispuestos portadores de HLA-DQ2 (90–95 %) o HLA-DQ8 (5–10 %). La ausencia de ambos haplotipos posee un valor predictivo negativo >99 % y prácticamente excluye el diagnóstico, resultando especialmente útil cuando el paciente suspendió el gluten por cuenta propia antes de consultar.",
                            "La prueba de tamizaje inicial de elección en adultos mayores de 2 años es la determinación combinada de anticuerpos antitransglutaminasa tisular IgA (anti-tTG IgA, sensibilidad y especificidad >95 %) JUNTO CON inmunoglobulina A sérica total. Cuantificar la IgA total es obligatorio porque la deficiencia selectiva de IgA es 10–15 veces más frecuente en pacientes celíacos y genera falsos negativos; ante déficit de IgA se solicitan anticuerpos basados en IgG (péptido de gliadina deaminada IgG y anti-tTG IgG).",
                            "Una regla cardinal e inquebrantable de las guías ACG 2023 es JAMÁS indicar una dieta libre de gluten antes de completar tanto la serología como las biopsias duodenales. Retirar el gluten normaliza los anticuerpos y regenera la mucosa causando falsos negativos que impiden confirmar el diagnóstico; si el paciente ya la inició empíricamente, se requiere prueba de reto con gluten (3–10 g/día durante 2–6 semanas) o tipificación genética HLA-DQ2/DQ8.",
                            "En adultos la confirmación diagnóstica exige endoscopía digestiva alta con al menos 4 a 6 biopsias duodenales (1–2 del bulbo duodenal y >=4 de la segunda porción) que demuestren la tríada clásica de Marsh 3: linfocitosis intraepitelial (>25 linfocitos por 100 enterocitos), hiperplasia de criptas y atrofia vellositaria. El único tratamiento efectivo es una dieta estricta sin gluten de por vida supervisada por nutrición, verificando normalización de anti-tTG IgA a los 6–12 meses, reponiendo déficits y vacunando contra neumococo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 36 años con diarrea crónica y ferropenia tiene anti-tTG IgA negativo, pero su IgA sérica total es indetectable (<7 mg/dL) mientras consume dieta habitual con gluten. ¿Cómo interpretas este resultado y cuál es el siguiente paso correcto?",
                            "respuesta": "El anti-tTG IgA negativo NO descarta enfermedad celíaca porque el paciente padece deficiencia selectiva de IgA, causa clásica de falso negativo. Sin suspender el gluten, debes solicitar serología basada en IgG (anticuerpos antipéptido de gliadina deaminada IgG y anti-tTG IgG) y/o proceder directamente a endoscopía con biopsias duodenales múltiples.",
                        },
                    },
                    {
                        "titulo": "Manifestaciones extraintestinales, celíaca refractaria y otros imitadores de atrofia vellositaria",
                        "rotulos": [
                            "Dermatitis herpetiforme y clínica atípica",
                            "Evaluación de enfermedad celíaca no respondedora",
                            "Celíaca refractaria tipo 1 vs tipo 2 y EATL",
                            "Imitadores no celíacos de atrofia vellositaria",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-malabsorcion-pancreas",
                            "Diagnóstico diferencial de la atrofia vellositaria duodenal y algoritmo ante síntomas persistentes pese a dieta sin gluten.",
                        ),
                        "puntos": [
                            "En adultos la celíaca debuta a menudo sin diarrea: ferropenia inexplicable, osteoporosis precoz, transaminasemia, infertilidad, ataxia o dermatitis herpetiforme. Esta dermatosis patognomónica (vesículas intensamente pruriginosas simétricas en codos, rodillas y glúteos con depósitos granulares de IgA dérmica) mejora con dapsona en agudo más dieta sin gluten vitalicia.",
                            "Si persisten síntomas tras 6–12 meses de dieta sin gluten (celíaca no respondedora), la primera causa (>40–50 %) es exposición inadvertida o contaminación cruzada con gluten (revisar dieta y títulos anti-tTG). También deben excluirse colitis microscópica, insuficiencia pancreática exocrina, SIBO e intolerancia secundaria a lactosa.",
                            "La enfermedad celíaca refractaria (ECR) —malabsorción y atrofia persistente >12 meses pese a dieta estricta verificada— se divide en tipo 1 (linfocitos policlonales -> buen pronóstico, responde a budesonida abierta/azatioprina) y tipo 2 (linfocitos intraepiteliales clonales aberrantes -> alto riesgo de progresión a linfoma intestinal de células T asociado a enteropatía, EATL).",
                            "Ante atrofia vellositaria con serología celíaca negativa descarta imitadores clave: enteropatía por fármacos (clásicamente olmesartán, micofenolato e inmunoterapia), inmunodeficiencia común variable (CVID sin células plasmáticas), giardiasis crónica, esprúe tropical, enfermedad de Whipple (Tropheryma whipplei, macrófagos PAS+ con artralgias/neurología) y Crohn duodenal.",
                        ],
                    },
                    {
                        "titulo": "Sobrecrecimiento bacteriano intestinal (SIBO) y sobrecrecimiento metanogénico (IMO)",
                        "rotulos": [
                            "Factores predisponentes anatómicos y motores",
                            "Fisiopatología del déficit nutricional en SIBO",
                            "Pruebas de aliento: glucosa y lactulosa",
                            "Tratamiento con rifaximina y prevención de recaída",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-malabsorcion-pancreas",
                            "Criterios diagnósticos por prueba de aliento (H2/CH4) y manejo dirigido de SIBO y sobrecrecimiento metanogénico intestinal.",
                        ),
                        "puntos": [
                            "El SIBO surge al fallar los frenos bacterianos del intestino delgado (ácido gástrico, motilidad interdigestiva, secreción biliopancreática, válvula ileocecal). Predisponen cirugías o asas ciegas (gastrectomía, resección ileocecal, estenosis de Crohn), hipomotilidad (esclerosis sistémica, neuropatía diabética, hipotiroidismo, opioides), pancreatitis crónica y uso prolongado de IBP.",
                            "Las bacterias en exceso fermentan carbohidratos (distensión, flatulencia, dolor), desconjugan sales biliares impidiendo micelas (esteatorrea y déficit A/D/E) y consumen vitamina B12 mientras sintetizan ácido fólico y vitamina K. Por ello un sello de laboratorio clásico del SIBO es vitamina B12 baja con folato sérico normal o elevado.",
                            "Aunque el aspirado yeyunal (>=10³ UFC/mL) es el estándar directo, en clínica se usa la prueba de aliento con glucosa o lactulosa: SIBO positivo (hidrógeno, diarrea) si H2 sube >=20 ppm en <=90 minutos; sobrecrecimiento metanogénico intestinal (IMO por arqueas, estreñimiento) si CH4 >=10 ppm en cualquier momento.",
                            "La primera línea en SIBO por hidrógeno es rifaximina 550 mg VO cada 8 horas por 14 días (no absorbible y segura); en IMO con metano se combina rifaximina más neomicina (o metronidazol). Dado que las recaídas superan 40 % al año, corrige la causa motora/anatómica, retira opioides y repón vitamina B12.",
                        ],
                    },
                    {
                        "titulo": "Pancreatitis crónica: etiología TIGAR-O, diagnóstico por imagen, dolor y diabetes tipo 3c",
                        "rotulos": [
                            "Sistema etiológico TIGAR-O y tabaco",
                            "Imagen diagnóstica: TC, RM/CPMR y USE",
                            "Manejo escalonado del dolor y cese tóxico",
                            "Diabetes pancreatogénica tipo 3c (lábil)",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-shr-chc-celiaca",
                            "Cambios estructurales de la pancreatitis crónica (calcificaciones ductales, dilatación pancreática y atrofia parenquimatosa) con repercusión exocrina y endocrina.",
                        ),
                        "puntos": [
                            "La pancreatitis crónica es un síndrome fibroinflamatorio progresivo e irreversible del páncreas que conduce a atrofia parenquimatosa, dolor abdominal crónico e insuficiencia exocrina y endocrina. Su etiología se organiza con el acrónimo TIGAR-O: Tóxico-metabólica (alcohol y tabaquismo —el tabaco es factor de riesgo independiente y altamente sinérgico con el alcohol—, hipercalcemia e hipertrigliceridemia), Idiopática, Genética (mutaciones PRSS1, SPINK1, CFTR), Autoinmune (enfermedad por IgG4, que responde espectacularmente a esteroides), Recurrente/grave y Obstructiva.",
                            "Las concentraciones séricas de amilasa y lipasa suelen ser normales o mínimamente elevadas en pancreatitis crónica avanzada por agotamiento acinar y NO sirven para descartar la enfermedad. El estudio diagnóstico inicial de elección es la tomografía computarizada abdominal contrastada con protocolo de páncreas, capaz de evidenciar calcificaciones parenquimatosas o intraductales, atrofia glandular y dilatación irregular del conducto de Wirsung ('cadena de lagos'); ante TC equívoca en etapas iniciales se escala a RM/CPMR o ultrasonido endoscópico (USE).",
                            "La intervención más eficaz sobre progresión, dolor y riesgo oncológico es el cese ABSOLUTO de alcohol y tabaco. El dolor se maneja escalonadamente con analgésicos no opioides y pregabalina, evitando opioides crónicos; ante obstrucción ductal distal con conducto dilatado, la descompresión endoscópica o quirúrgica temprana (Frey/Puestow) logra alivio duradero.",
                            "La fibrosis insular causa diabetes tipo 3c (pancreatogénica) con pérdida conjunta de células beta (insulina) y alfa (glucagón). Esta ausencia de contrarregulación provoca diabetes lábil con hipoglucemias graves inesperadas: se inicia metformina en formas leves o insulina titulada cautelosamente, evitando sulfonilureas por altísimo riesgo hipoglucémico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 54 años con antecedente de tabaquismo intenso y consumo crónico de alcohol presenta dolor epigástrico posprandial irradiado a espalda, pérdida de 11 kg, evacuaciones aceitosas y HbA1c de 8.4 % con episodios frecuentes de hipoglucemia grave al recibir glibenclamida; su TC muestra páncreas atrófico con múltiples calcificaciones y conducto de Wirsung dilatado. ¿Qué tipo de diabetes padece y por qué es tan propenso a hipoglucemias?",
                            "respuesta": "Padece diabetes pancreatogénica (tipo 3c) secundaria a pancreatitis crónica calcificante. Es extremadamente propenso a hipoglucemias graves porque la destrucción fibrosa de los islotes elimina no solo la secreción de insulina sino también la respuesta contrarreguladora de glucagón (células alfa), agravado por absorción errática de carbohidratos; debe suspenderse la sulfonilurea (glibenclamida), iniciar reemplazo enzimático (PERT) y titular manejo seguro con metformina o insulina basal-bolo cautelosa.",
                        },
                    },
                    {
                        "titulo": "Insuficiencia pancreática exocrina (IPE), terapia enzimática (PERT) y vigilancia integral",
                        "rotulos": [
                            "Diagnóstico de IPE y elastasa-1 fecal",
                            "Prescripción correcta de PERT con comidas",
                            "Optimización de respuesta y adición de IBP",
                            "Soporte nutricional, osteopatía y riesgo de cáncer",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b3-svg-malabsorcion-pancreas",
                            "Prescripción óptima de terapia de reemplazo enzimático pancreático (PERT), corrección nutricional y vigilancia de complicaciones en pancreatitis crónica.",
                        ),
                        "puntos": [
                            "La esteatorrea franca aparece tras perder >90 % de la reserva exocrina, aunque la malnutrición subclínica inicia antes. Toda pancreatitis crónica o resección pancreática obliga a buscar IPE mediante clínica nutricional y elastasa-1 fecal (<200 mcg/g confirma IPE; <100 mcg/g grave) en muestra formada o semisólida.",
                            "La terapia de reemplazo enzimático pancreático (PERT) con microesferas entéricas (pancrelipasa) inicia con 40,000–50,000 UI USP de lipasa en CADA comida principal y 20,000–25,000 UI en colaciones. Su regla esencial es ingerirlas DURANTE el alimento (primera cápsula con el primer bocado y el resto repartido) para mezclarse con el quimo.",
                            "Jamás prescribas dietas estrictas bajas en grasa que agravan la desnutrición; indica dieta normo o hipercalórica con grasa normal fraccionada en 5–6 tomas. Si persiste esteatorrea verifica horario con comidas, escala dosis (hasta 75,000–90,000 UI/comida), añade un IBP para evitar inactivación ácida y descarta SIBO asociado.",
                            "Realiza vigilancia periódica de vitaminas liposolubles (especialmente vitamina D), zinc, magnesio, B12 y densitometría ósea DEXA cada 2 años por altísima prevalencia de osteoporosis. Además, la pancreatitis crónica eleva el riesgo de cáncer pancreático (más aún en PRSS1 y fumadores), obligando a estudiar toda ictericia indolora, pérdida rápida de peso o descontrol glucémico súbito.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferenciación clínica y manejo de los síndromes de malabsorción y pancreatitis crónica",
                    "columnas": [
                        "Entidad",
                        "Perfil clínico / nutricional",
                        "Prueba diagnóstica clave",
                        "Tratamiento esencial y regla de oro",
                    ],
                    "filas": [
                        [
                            "Enfermedad celíaca",
                            "Diarrea, anemia ferropénica refractaria, osteopenia, dermatitis herpetiforme",
                            "Anti-tTG IgA + IgA total + >=4–6 biopsias duodenales (Marsh 3)",
                            "Dieta estricta sin gluten vitalicia; NUNCA retirar gluten antes de pruebas",
                        ],
                        [
                            "SIBO / IMO",
                            "Distensión marcada, diarrea (H2) o estreñimiento (CH4), B12 baja + folato normal/alto",
                            "Prueba de aliento glucosa/lactulosa (H2 >=20 ppm <=90 min o CH4 >=10 ppm)",
                            "Rifaximina 550 mg c/8 h × 14 d (+ neomicina si CH4) y corregir causa",
                        ],
                        [
                            "Pancreatitis crónica / IPE",
                            "Dolor epigástrico, esteatorrea, déficit A/D/E/K, DM tipo 3c lábil",
                            "TC páncreas (calcificaciones/Wirsung) + elastasa-1 fecal <200 mcg/g",
                            "Cesar alcohol y tabaco + PERT 40–50 mil UI lipasa DURANTE cada comida",
                        ],
                        [
                            "Imitadores de atrofia",
                            "Diarrea crónica y atrofia vellositaria con serología celíaca negativa",
                            "Revisión fármacos (olmesartán), Ig totales (CVID), PAS (Whipple), Giardia",
                            "Retirar olmesartán / tratar causa específica (antibióticos en Whipple)",
                        ],
                        [
                            "Afección de íleon terminal",
                            "Anemia megaloblástica (B12), diarrea biliar, cálculos renales de oxalato",
                            "Niveles B12/ácido metilmalónico, entero-RM / ileocolonoscopía",
                            "Vitamina B12 parenteral/alta dosis, colestiramina (si resección <100 cm)",
                        ],
                    ],
                },
                "banderas_rojas": [
                    "Recomendar dieta libre de gluten empírica antes de obtener anti-tTG IgA (+ IgA total) y biopsias duodenales: induce falsos negativos y bloquea el diagnóstico definitivo.",
                    "Interpretar un anti-tTG IgA negativo como exclusión de enfermedad celíaca sin haber verificado que la IgA sérica total sea normal.",
                    "Prescribir enzimas pancreáticas (PERT) en ayuno o 1 hora antes de comer, o restringir drásticamente las grasas dietéticas empeorando la desnutrición en IPE.",
                    "Tratar la diabetes pancreatogénica tipo 3c con sulfonilureas (alto riesgo de hipoglucemia grave por falta de glucagón) o ignorar un empeoramiento súbito del control glucémico/ictericia que oculte cáncer de páncreas.",
                ],
                "perlas": [
                    "La topografía orienta el diagnóstico: duodeno/yeyuno absorben hierro, folato y calcio (celíaca); el íleon terminal absorbe vitamina B12 y sales biliares.",
                    "En sospecha de enfermedad celíaca pide anti-tTG IgA + IgA total SIN suspender gluten y confirma en adultos con >=4–6 biopsias duodenales (Marsh 3); ante deficiencia de IgA usa pruebas basadas en IgG.",
                    "Un patrón de vitamina B12 baja con folato normal o alto y distensión tras cirugía o dismotilidad sugiere SIBO; confirma con prueba de aliento y trata con rifaximina 550 mg c/8 h × 14 días.",
                    "La pancreatitis crónica (TIGAR-O) se diagnostica por TC/CPMR/USE (las enzimas séricas suelen ser normales), exige cese absoluto de alcohol y tabaco y origina diabetes tipo 3c lábil por pérdida conjunta de insulina y glucagón.",
                    "En insuficiencia pancreática exocrina (elastasa fecal <200 mcg/g en heces formadas), administra PERT a 40,000–50,000 UI de lipasa DURANTE cada comida principal y vigila vitamina D y densitometría ósea.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque de Gastroenterología y Hepatología Intermedia con los síndromes de malabsorción y la patología biliopancreática crónica. En esta lección aprenderás a leer los déficits nutricionales como un mapa anatómico y a diagnosticar con precisión enfermedad celíaca, sobrecrecimiento bacteriano intestinal y pancreatitis crónica con insuficiencia exocrina.",
                "puentes": [
                    "Empecemos por la fisiología topográfica: qué nutrientes señalan el duodeno-yeyuno frente al íleon terminal y cómo distinguir maldigestión pancreática de enteropatía mucosa.",
                    "Profundicemos ahora en la enfermedad celíaca, revisando por qué nunca debes suspender el gluten antes de la serología y la biopsia, y por qué siempre se mide IgA total.",
                    "Revisemos los escenarios complejos de celíaca: dermatitis herpetiforme, enfermedad no respondedora o refractaria y los imitadores clave de atrofia vellositaria como olmesartán.",
                    "Pasemos al sobrecrecimiento bacteriano intestinal (SIBO) y metanogénico (IMO): cuándo sospecharlos, cómo leer las pruebas de aliento y cómo tratar con rifaximina.",
                    "Entremos en la pancreatitis crónica con el esquema etiológico TIGAR-O, los hallazgos de imagen, el manejo del dolor y la fragilidad de la diabetes pancreatogénica tipo 3c.",
                    "Concluiremos dominando la insuficiencia pancreática exocrina, la prescripción correcta de PERT durante las comidas y la vigilancia ósea y oncológica.",
                ],
                "cierre": "Lleva contigo estas cuatro llaves clínicas del tema: nunca retires el gluten antes de estudiar celíaca y pide siempre IgA total; reconoce la huella de SIBO en B12 baja con folato alto; suspende alcohol y tabaco en pancreatitis crónica evitando sulfonilureas en diabetes tipo 3c; y prescribe PERT en dosis plena durante cada comida.",
            },
            "guias": [
                {
                    "nombre": "Rubio-Tapia A et al. — American College of Gastroenterology Guidelines Update: Diagnosis and Management of Celiac Disease (Am J Gastroenterol)",
                    "anio": 2023,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/36602836/",
                },
                {
                    "nombre": "Pimentel M et al. — ACG Clinical Guideline: Small Intestinal Bacterial Overgrowth (Am J Gastroenterol)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32023228/",
                },
                {
                    "nombre": "Gardner TB et al. — ACG Clinical Guideline: Chronic Pancreatitis (Am J Gastroenterol)",
                    "anio": 2020,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/32022720/",
                },
                {
                    "nombre": "Whitcomb DC et al. — AGA Clinical Practice Update on the Epidemiology, Evaluation, and Management of Exocrine Pancreatic Insufficiency (Gastroenterology)",
                    "anio": 2023,
                    "url": "https://pubmed.ncbi.nlm.nih.gov/37737818/",
                },
            ],
            "tarjetas": [
                card(
                    "¿Qué nutrientes se absorben preferentemente en duodeno/yeyuno proximal frente al íleon terminal?",
                    "Duodeno y yeyuno proximal: hierro, ácido fólico y calcio. Íleon terminal: exclusivamente vitamina B12 y recirculación de sales biliares.",
                ),
                card(
                    "¿Cuál es la prueba serológica inicial de elección para sospecha de enfermedad celíaca en adultos y por qué debe acompañarse de IgA total?",
                    "Anticuerpos anti-tTG IgA más IgA sérica total; la deficiencia selectiva de IgA es frecuente en celíacos y produce falsos negativos (si existe, pedir pruebas basadas en IgG).",
                ),
                card(
                    "¿Por qué NO debe iniciarse una dieta sin gluten antes de completar la serología y las biopsias duodenales?",
                    "Porque retirar el gluten normaliza los anticuerpos y regenera la mucosa duodenal, generando falsos negativos que impiden confirmar enfermedad celíaca.",
                ),
                card(
                    "¿Qué hallazgos histológicos en biopsias duodenales definen la lesión clásica Marsh 3 de enfermedad celíaca?",
                    "Linfocitosis intraepitelial (>25 por 100 enterocitos), hiperplasia de criptas y atrofia vellositaria (tomar >=4–6 biopsias incluyendo bulbo y segunda porción).",
                ),
                card(
                    "¿Cuál es la manifestación cutánea patognomónica de la enfermedad celíaca y cuál es su tratamiento agudo y definitivo?",
                    "Dermatitis herpetiforme (vesículas pruriginosas simétricas en superficies extensoras con depósitos granulares de IgA); dapsona para control agudo y dieta estricta sin gluten de por vida.",
                ),
                card(
                    "¿Cuál es la causa más frecuente de enfermedad celíaca no respondedora y qué fármaco antihipertensivo imita atrofia vellositaria seronegativa?",
                    "La exposición inadvertida o contaminación con gluten es la primera causa de falta de respuesta; el olmesartán es el fármaco clásico que causa enteropatía con atrofia vellositaria seronegativa.",
                ),
                card(
                    "¿Qué patrón de micronutrientes sugiere SIBO y qué criterios positivos se emplean en la prueba de aliento?",
                    "Vitamina B12 baja con folato sérico normal o alto. Prueba de aliento positiva: aumento de H2 >=20 ppm en <=90 min (SIBO) o metano CH4 >=10 ppm (IMO).",
                ),
                card(
                    "¿Cuál es el antibiótico de primera línea para SIBO por hidrógeno y cómo se ajusta si hay sobrecrecimiento metanogénico (IMO)?",
                    "Rifaximina 550 mg VO cada 8 horas por 14 días; en IMO con metano positivo y estreñimiento se combina rifaximina más neomicina (o metronidazol).",
                ),
                card(
                    "¿Por qué la amilasa y lipasa séricas normales NO descartan pancreatitis crónica y cuál es el estudio de imagen inicial de elección?",
                    "Porque la fibrosis y atrofia acinar agotan la reserva enzimática; la TC abdominal contrastada con protocolo de páncreas (calcificaciones, atrofia, dilatación del Wirsung) es el estudio inicial de elección.",
                ),
                card(
                    "¿Por qué la diabetes mellitus tipo 3c (pancreatogénica) tiene riesgo tan elevado de hipoglucemias graves?",
                    "Porque la destrucción fibroinflamatoria de los islotes elimina simultáneamente las células beta (insulina) y las células alfa contrarreguladoras (glucagón), además de coexistir malabsorción.",
                ),
                card(
                    "¿Cómo se interpreta la elastasa pancreática-1 fecal y qué condición puede producir falsos positivos?",
                    "<200 mcg/g indica insuficiencia pancreática exocrina (<100 mcg/g grave); las heces líquidas acuosas generan falsos positivos por dilución, por lo que debe medirse en heces formadas o semisólidas.",
                ),
                card(
                    "¿Cuál es la dosis inicial y el horario exacto correcto para administrar la terapia de reemplazo enzimático pancreático (PERT)?",
                    "40,000–50,000 UI de lipasa con cada comida principal y 20,000–25,000 UI con colaciones, ingeridas DURANTE el alimento (no en ayuno ni 1 hora antes), sin restringir grasas.",
                ),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 32 años con anemia ferropénica refractaria a hierro oral, diarrea crónica intermitente y osteopenia acude por sospecha de enfermedad celíaca mientras consume una dieta normal con pan y pasta. ¿Cuál es la estrategia diagnóstica inicial más adecuada?",
                    [
                        "Iniciar inmediatamente dieta libre de gluten por 3 meses y medir anticuerpos después",
                        "Solicitar anticuerpos anti-tTG IgA junto con IgA sérica total sin suspender el gluten, y confirmar con >=4–6 biopsias duodenales por endoscopía",
                        "Solicitar únicamente amilasa y lipasa séricas",
                        "Prescribir rifaximina empírica antes de solicitar serología",
                    ],
                    1,
                    "En pacientes con dieta normal, la combinación de anti-tTG IgA + IgA total seguida de biopsias duodenales múltiples (Marsh) es el estándar; jamás se retira el gluten antes de las pruebas.",
                ),
                preg(
                    "Un hombre de 41 años con enfermedad celíaca diagnosticada hace 2 años regresa con diarrea y persistencia de atrofia vellositaria en biopsia de control y anti-tTG IgA todavía muy elevado. ¿Cuál es la causa más probable de su falta de respuesta?",
                    [
                        "Linfoma intestinal de células T asociado a enteropatía (EATL) como primera posibilidad",
                        "Exposición inadvertida o contaminación cruzada continua con gluten en la dieta o fármacos",
                        "Falta de suplementación con olmesartán",
                        "Exceso de enzimas pancreáticas",
                    ],
                    1,
                    "La causa más frecuente (>40–50 %) de enfermedad celíaca no respondedora —especialmente con serología aún positiva— es la ingestión inadvertida o contaminación cruzada con gluten.",
                ),
                preg(
                    "Un hipertenso de 66 años presenta diarrea acuosa severa de 6 meses y pérdida de 12 kg. Su biopsia duodenal muestra atrofia vellositaria marcada con linfocitosis intraepitelial, pero anti-tTG IgA, anti-DGP IgG, IgA total y HLA-DQ2/DQ8 resultan completamente negativos y no mejora con dieta sin gluten. ¿Qué medicamento de su lista debes suspender de inmediato?",
                    [
                        "Amlodipino",
                        "Olmesartán",
                        "Atorvastatina",
                        "Metformina",
                    ],
                    1,
                    "El olmesartán produce una enteropatía esprúe-like grave con atrofia vellositaria y serología celíaca negativa que revierte clínicamente e histológicamente al suspender el fármaco.",
                ),
                preg(
                    "Una mujer de 50 años con esclerosis sistémica presenta distensión abdominal posprandial severa, flatulencia, diarrea crónica, vitamina B12 sérica muy baja y ácido fólico sérico elevado. Una prueba de aliento con glucosa muestra un aumento de hidrógeno de 34 ppm a los 60 minutos. ¿Cuál es el diagnóstico y tratamiento de primera línea?",
                    [
                        "Enfermedad de Whipple; ceftriaxona IV por 2 semanas seguida de TMP-SMX por 1 año",
                        "Sobrecrecimiento bacteriano del intestino delgado (SIBO); rifaximina 550 mg VO cada 8 horas por 14 días y reposición de vitamina B12",
                        "Enfermedad celíaca refractaria tipo 2; quimioterapia sistémica",
                        "Pancreatitis autoinmune; prednisona 40 mg/día",
                    ],
                    1,
                    "La dismotilidad por esclerosis sistémica, B12 baja con folato elevado y aumento de H2 >=20 ppm en <=90 min confirman SIBO; rifaximina 550 mg c/8 h por 14 días es primera línea.",
                ),
                preg(
                    "Un varón de 56 años con alcoholismo y tabaquismo crónico refiere dolor epigástrico posprandial de 2 años, esteatorrea y pérdida de 9 kg; su amilasa y lipasa séricas son normales. La TC contrastada muestra atrofia pancreática, calcificaciones difusas y conducto de Wirsung dilatado. ¿Qué par de intervenciones son prioritarias desde hoy?",
                    [
                        "Suspender estrictamente tanto el alcohol como el tabaco e iniciar terapia de reemplazo enzimático pancreático (PERT) con cada comida",
                        "Mantener tabaquismo moderado porque no influye en el páncreas y dar dieta estricta sin grasas",
                        "Descartar pancreatitis crónica porque la lipasa sérica está normal",
                        "Iniciar prednisona 60 mg/día indefinidamente",
                    ],
                    0,
                    "El alcohol y el tabaco son sinérgicos en la progresión, dolor y riesgo de cáncer en pancreatitis crónica; el cese absoluto de ambos más PERT en dosis plenas durante las comidas son fundamentales.",
                ),
                preg(
                    "Un paciente con pancreatitis crónica e insuficiencia pancreática exocrina confirmada (elastasa fecal de 65 mcg/g) continúa con heces oleosas y pérdida de peso pese a que toma 50,000 UI de pancrelipasa tres veces al día una hora ANTES de cada comida y evita toda grasa dietética. ¿Cuál es el ajuste más correcto?",
                    [
                        "Suspender las enzimas porque demuestran ineficacia primaria",
                        "Indicar que ingiera las cápsulas DURANTE cada comida principal (y 20–25 mil UI con colaciones), restaurar una dieta con grasa normal fraccionada y valorar escalar dosis o añadir IBP",
                        "Cambiar a toma única nocturna antes de dormir",
                        "Indicar loperamida a dosis máxima sin modificar el horario de enzimas",
                    ],
                    1,
                    "La causa más frecuente de fracaso aparente de PERT es el horario erróneo (tomarla antes o después en vez de DURANTE la comida) o dosis insuficiente; nunca debe restringirse drásticamente la grasa.",
                ),
                preg(
                    "Un paciente de 59 años con pancreatitis crónica calcificante desarrolla diabetes mellitus tipo 3c (HbA1c 8.6 %). ¿Qué clase de hipoglucemiante debe EVITARSE especialmente y por qué mecanismo fisiopatológico?",
                    [
                        "Metformina, porque acelera el adenocarcinoma pancreático",
                        "Sulfonilureas (como glibenclamida), por altísimo riesgo de hipoglucemia grave ante la deficiencia concomitante de glucagón (células alfa) y malabsorción",
                        "Insulina basal a dosis bajas tituladas, porque está contraindicada en tipo 3c",
                        "Enzimas pancreáticas, porque elevan la glucosa incontrolablemente",
                    ],
                    1,
                    "En la diabetes tipo 3c la pérdida de glucagón contrarregulador multiplica las hipoglucemias graves inducidas por secretagogos como sulfonilureas; se prefiere metformina inicial o insulina cautelosa con PERT adecuada.",
                ),
                preg(
                    "Un hombre de 61 años con pancreatitis crónica estable desde hace 8 años consulta por ictericia indolora progresiva, pérdida abrupta de 8 kg en 2 meses y descontrol súbito de su glucemia. ¿Qué complicación debes descartar con prioridad máxima?",
                    [
                        "Adenocarcinoma ductal pancreático mediante TC con protocolo de páncreas y ultrasonido endoscópico (USE) con biopsia si procede",
                        "Enfermedad celíaca latente",
                        "Sobrecrecimiento metanogénico benigno",
                        "Intolerancia primaria a la lactosa",
                    ],
                    0,
                    "La pancreatitis crónica incrementa notablemente el riesgo de cáncer de páncreas; la ictericia indolora, pérdida ponderal acelerada o descompensación diabética súbita son signos de alarma oncológica.",
                ),
            ],
            "caso": {
                "titulo": "Esteatorrea, pérdida de peso y dolor posprandial: de la celíaca a la pancreatitis crónica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en consulta externa a un varón de 52 años, fumador de 25 paquetes-año con consumo previo de 80 g/día de alcohol durante 15 años, por diarrea crónica de 10 meses con evacuaciones voluminosas, aceitosas y fétidas que flotan, dolor epigástrico posprandial irradiado a la espalda y pérdida de 10 kg. Laboratorios: Hb 12.1 g/dL, VCM 86 fL, amilasa 42 U/L, lipasa 38 U/L, albúmina 3.1 g/dL, 25-OH vitamina D 11 ng/mL, glucosa en ayuno 168 mg/dL (HbA1c 8.1 %). ¿Cuál es el abordaje diagnóstico inicial más adecuado?",
                        "opciones": [
                            {
                                "t": "Solicitar TC abdominal contrastada con protocolo de páncreas, elastasa pancreática-1 fecal en muestra formada/semisólida y tamizaje de celíaca (anti-tTG IgA + IgA total) sin suspender el gluten",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Enfoque clínico de R2 impecable: no te dejaste engañar por la amilasa/lipasa normales, pediste imagen pancreática más elastasa fecal y mantuviste gluten mientras descartas celíaca.",
                            },
                            {
                                "t": "Descartar pancreatitis crónica porque la amilasa y la lipasa están normales e iniciar dieta estricta sin gluten empírica hoy mismo",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Doble error clásico: en pancreatitis crónica avanzada las enzimas séricas suelen ser normales por atrofia acinar, y nunca debe retirarse el gluten antes de realizar serología/biopsia.",
                            },
                            {
                                "t": "Indicar glibenclamida 5 mg cada 12 horas, dieta libre de grasas y loperamida sin estudios de imagen",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Conducta insegura: omitiría el diagnóstico de pancreatitis crónica/IPE y expondría al paciente a hipoglucemia grave por sulfonilurea en probable diabetes tipo 3c.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "La serología celíaca (anti-tTG IgA e IgA total) resulta normal. La TC muestra páncreas atrófico con múltiples calcificaciones parenquimatosas e intraductales y dilatación del conducto de Wirsung sin masa sospechosa; la elastasa-1 fecal es de 52 mcg/g. ¿Qué esquema terapéutico integral inicias hoy?",
                        "opciones": [
                            {
                                "t": "Indicar cese absoluto de alcohol y tabaco, iniciar PERT (pancrelipasa 40,000–50,000 UI lipasa DURANTE cada comida principal y 20,000–25,000 UI con colaciones) con dieta fraccionada sin restringir grasas, suplementar vitamina D/calcio con DEXA basal y manejar su diabetes tipo 3c con metformina/insulina cautelosa evitando sulfonilureas",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Prescripción magistral: cubriste la modificación etiológica, la dosificación y el horario exacto de PERT, la protección ósea y el manejo seguro de la diabetes tipo 3c.",
                            },
                            {
                                "t": "Indicar pancrelipasa 10,000 UI en ayuno cada mañana, dieta estricta cero grasas y glibenclamida para la HbA1c de 8.1 %",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Triple error: dosis insuficiente y horario equivocado de PERT (debe tomarse DURANTE cada comida), restricción de grasas que agrava la desnutrición y sulfonilurea riesgosa en DM 3c.",
                            },
                            {
                                "t": "Iniciar prednisona 40 mg/día por sospecha de pancreatitis autoinmune sin evaluar PERT ni suspender tabaco",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: el antecedente alcohólico-tabáquico con calcificaciones difusas corresponde a pancreatitis crónica calcificante (no autoinmune) y los esteroides empeoran su diabetes y hueso.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "A los 3 meses el paciente dejó alcohol y tabaco, subió 4 kg y desapareció la esteatorrea, pero en el seguimiento persiste con distensión abdominal intensa, flatulencia posprandial y descenso nuevo de vitamina B12 con ácido fólico elevado pese a excelente adherencia a PERT. ¿Qué complicación frecuente en pancreatitis crónica sospechas y cómo la confirmas y tratas?",
                        "opciones": [
                            {
                                "t": "Sospechar sobrecrecimiento bacteriano intestinal (SIBO) concomitante: confirmar con prueba de aliento con glucosa o lactulosa (H2 >=20 ppm en <=90 min), tratar con rifaximina 550 mg VO c/8 h por 14 días y reponer vitamina B12",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Cierre excelente: el SIBO coexiste en hasta 30–40 % de los pacientes con pancreatitis crónica y explica la distensión residual y el patrón clásico de B12 baja con folato elevado.",
                            },
                            {
                                "t": "Suspender de inmediato las enzimas pancreáticas y reiniciar dieta libre de gluten empírica",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: suspender PERT provocaría recaída inmediata de la esteatorrea y la enfermedad celíaca ya fue descartada con dieta habitual.",
                            },
                            {
                                "t": "Indicar cirugía de Whipple profiláctica por la distensión abdominal",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Desproporcionado e injustificado: la distensión con B12 baja y folato alto sin masa tumoral apunta a SIBO tratable médicamente.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con solidez clínica. Integraste el diagnóstico de pancreatitis crónica calcificante con IPE (sin dejarte engañar por enzimas séricas normales), la prescripción exacta de PERT, el manejo seguro de diabetes tipo 3c y la identificación de SIBO asociado.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(3, build_lessons(), anio="R2")
