"""Generador de Medicina Interna R2 Bloque 2: Neumología y Medicina del Sueño (Nivel R2).
Produce apps/study/galeria/mi-r2-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r2-b2-svg-epid",
        "Enfermedades pulmonares intersticiales difusas (EPID)",
        "TCAR (NIU vs NINE) · FPI y antifibróticos · NHS · Sarcoidosis · EPID-ETC y FPP",
        [
            (
                "PATRÓN NIU / FPI",
                "Subpleural basal, reticulación, panalización y tracción",
                "NIU definitivo o probable en contexto idiopático permite diagnosticar FPI sin biopsia. Tratar con nintedanib o pirfenidona; evitar inmunosupresión crónica.",
            ),
            (
                "NHS (EXPOSICIÓN)",
                "Atenuación en mosaico, signo de 3 densidades y LBA >30 % linf.",
                "Buscar aves, moho, jacuzzis y fármacos. Evitar el antígeno es pilar absoluto; NHS no fibrótica responde a esteroides y la fibrótica progresiva a antifibrótico.",
            ),
            (
                "SARCOIDOSIS",
                "Estadios Scadding I–IV, adenopatía hiliar bilateral y Ca/ECA",
                "Granulomas no caseificantes de exclusión. Tratar SOLO si afectación orgánica amenaza función (pulmón sintomático, corazón, SNC, ojo, hipercalcemia).",
            ),
            (
                "EPID-ETC y FPP",
                "NINE en esclerosis sistémica; NIU frecuente en AR",
                "Primera línea inmunosupresora (micofenolato, rituximab, tocilizumab en ES). Si cumple criterios de fibrosis pulmonar progresiva (FPP), añadir nintedanib.",
            ),
        ],
        nota="Toda EPID exige historia ocupacional/farmacológica, panel autoinmune, PFR con DLCO, TCAR inspiratoria-espiratoria y discusión multidisciplinaria (DMD).",
    )
    write_clinical_svg(
        "mi-r2-b2-svg-cancer-nodulo",
        "Cáncer de pulmón y nódulo pulmonar solitario (NPS)",
        "Tamizaje LDCT · Fleischner 2017 · EBUS/biopsia · Biomarcadores · Paraneoplásicos",
        [
            (
                "TAMIZAJE LDCT",
                "USPSTF 2021: 50–80 años, >=20 paq-año, activo o <15 a",
                "TC de tórax de baja dosis anual reduce mortalidad ~20 %. Clasificación Lung-RADS estandariza seguimiento; siempre integrar consejería intensiva antitabaco.",
            ),
            (
                "FLEISCHNER 2017",
                "Nódulos incidentales >=35 años SIN cáncer ni inmunosupresión",
                "Sólido <6 mm bajo riesgo: sin seguimiento. 6–8 mm: TC 6–12 m. >8 mm: TC 3 m, PET-TC o biopsia. Vidrio deslustrado >=6 mm: TC 6–12 m y luego c/2 años × 5 a.",
            ),
            (
                "ESTADIFICACIÓN/BIO",
                "PET-TC + RM cerebral + EBUS-TBNA + panel molecular",
                "Confirmar N2/N3 por EBUS antes de cirugía. En CPCNP no escamoso avanzado pedir obligatoriamente EGFR, ALK, ROS1, BRAF, MET, RET, KRAS G12C y PD-L1.",
            ),
            (
                "PARANEOPLÁSICOS",
                "CPCP (SIADH, ACTH, Lambert-Eaton) vs Escamoso (PTHrP)",
                "Hiponatremia euvolémica y debilidad proximal que mejora con ejercicio sugieren CPCP; hipercalcemia con PTH suprimida sugiere carcinoma epidermoide.",
            ),
        ],
        nota="No apliques Fleischner en menores de 35 años, pacientes con neoplasia activa, inmunocomprometidos ni en estudios de tamizaje (donde rige Lung-RADS).",
    )
    write_clinical_svg(
        "mi-r2-b2-svg-bronquiectasias-hongos",
        "Bronquiectasias, aspergilosis pulmonar y micobacterias (MNT)",
        "TCAR anillo de sello · Pseudomonas · ABPA/Aspergiloma/API · Criterios MNT",
        [
            (
                "BRONQUIECTASIAS",
                "Relación bronquio/arteria >1, sin afinamiento, vórtice vicioso",
                "Estudio mínimo: BH, IgG/IgA/IgM, IgE total + específica Aspergillus y cultivos (bacterias + BAAR). Pilar: fisioterapia respiratoria y erradicar P. aeruginosa.",
            ),
            (
                "ABPA (ISHAM 2024)",
                "Asma o FQ + sensibilización Aspergillus + IgE >=500 UI/mL",
                "Bronquiectasias centrales, tapones mucosos hiperdensos y eosinofilia >=500. Primera línea: prednisona o itraconazol × 4 meses; vigilar caída de IgE >=20–35 %.",
            ),
            (
                "ASPERGILOMA / API",
                "Signo media luna aérea (cavidad) vs signo del halo (neutropenia)",
                "Aspergiloma sintomático/hemoptisis: embolización arterial bronquial o resección. API en neutropenia/UCI: galactomanano LBA/suero + voriconazol o isavuconazol.",
            ),
            (
                "MNT (MAC/ABSCESSUS)",
                "Clínica + TCAR nodular-bronquiectásica + >=2 esputos o 1 LBA",
                "Nunca monoterapia con macrólido en bronquiectasias sin descartar MNT. MAC nodular: azitromicina + etambutol + rifampicina 3×/sem hasta 12 m cultivo negativo.",
            ),
        ],
        nota="Antes de iniciar azitromicina profiláctica a largo plazo en bronquiectasias, solicita SIEMPRE cultivos seriados de esputo para micobacterias no tuberculosas.",
    )
    write_clinical_svg(
        "mi-r2-b2-svg-saos-sho",
        "Trastornos respiratorios del sueño: SAOS, PSG y SHO",
        "STOP-BANG/Epworth · Polisomnografía (IAH) · CPAP · Hipoventilación por obesidad",
        [
            (
                "SAOS Y RIESGO CV",
                "Colapso faríngeo -> hipoxemia intermitente + hiperactividad simpática",
                "Asocia HTA resistente, FA recurrente, IC, EVC y DM2. STOP-BANG >=3 detecta alto riesgo con alta sensibilidad; Epworth >=11 cuantifica somnolencia diurna.",
            ),
            (
                "PSG vs HSAT",
                "IAH >=15/h (o >=5/h + síntomas/comorbilidad CV) confirma SAOS",
                "Apnea: caída flujo >=90 % por >=10 s; hipopnea: caída >=30 % con desaturación >=3 % o microdespertar. HSAT solo en alta sospecha SIN EPOC, IC, opioides ni SHO.",
            ),
            (
                "TERAPIA SAOS",
                "CPAP es primera línea + descenso ponderal y control de fugas",
                "Adherencia terapéutica: >=4 h/noche en >=70 % de noches. Humidificación, ajuste de mascarilla y manejo nasal mejoran apego; tirzepatida reduce IAH en obesidad.",
            ),
            (
                "SHO (PICKWICK)",
                "IMC >=30 + PaCO2 diurna >=45 mmHg sin otra causa restrictiva",
                "HCO3 venoso >=27 mEq/L en paciente obeso obliga a gasometría arterial. Ambulatorio con SAOS grave -> CPAP inicial; hospitalizado con acidosis -> BiPAP.",
            ),
        ],
        nota="Una poligrafía domiciliaria (HSAT) negativa en un paciente sintomático o con comorbilidad cardiopulmonar NO descarta SAOS: exige polisomnografía formal.",
    )
    write_clinical_svg(
        "mi-r2-b2-svg-vmni-piso",
        "VMNI y soporte respiratorio no invasivo en piso de Medicina Interna",
        "EPOC hipercápnico · EAP cardiogénico · Programación BiPAP/CPAP · Falla 1–2 h",
        [
            (
                "INDICACIONES TOP",
                "Evidencia fuerte ERS/ATS: EPOC acidótico y EAP cardiogénico",
                "EPOC: pH 7.25–7.35 + PaCO2 >45 mmHg pese a manejo médico -> BiPAP (baja IOT y mortalidad). EAP: CPAP 8–10 cmH2O o BiPAP (reduce precarga y poscarga VI).",
            ),
            (
                "CONTRAINDICACIONES",
                "Paro, coma/Glasgow bajo, secreciones copiosas, choque refractario",
                "La encefalopatía hipercápnica pura en EPOC puede recibir prueba vigilada si protege vía aérea; aspiración activa, trauma facial o hemoptisis masiva -> intubar.",
            ),
            (
                "PROGRAMACIÓN",
                "BiPAP inicial: IPAP 10–12, EPAP 4–5 cmH2O (PS >=6) y SpO2 meta",
                "Subir IPAP de 2 en 2 (hasta 18–22) para aumentar volumen corriente y lavar CO2; subir EPAP para mejorar oxigenación o vencer auto-PEEP. EPOC meta SpO2 88–92 %.",
            ),
            (
                "FALLA 1–2 HORAS",
                "Gasometría control 1–2 h + vigilancia estrecha (no diferir IOT)",
                "Signos de falla: pH <7.25 o descenso progresivo, empeoramiento de PaCO2, FR >35, asincronía severa, deterioro neurológico o inestabilidad -> intubación temprana.",
            ),
        ],
        nota="La VMNI jamás debe retrasar una intubación necesaria: reevalúa clínica y gasométricamente a los 60–120 minutos y define techo terapéutico al inicio.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b2-epid-fibrosis",
            "numero": 1,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Enfermedades pulmonares intersticiales difusas (EPID)",
            "subtitulo": "Abordaje diagnóstico por TCAR y DMD, fibrosis pulmonar idiopática, neumonitis por hipersensibilidad, sarcoidosis y EPID asociadas a tejido conectivo",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Abordaje de EPID con TCAR y PFR, patrón NIU en FPI y antifibróticos, neumonitis por hipersensibilidad, sarcoidosis y EPID-ETC con fenotipo fibrosante progresivo.",
            "preguntaInicial": "Acude a tu consulta de Medicina Interna un varón de 68 años exfumador con disnea de esfuerzo progresiva de 14 meses, tos seca, estertores crepitantes tipo velcro bibasales, acropaquia y TCAR con reticulación subpleural basal, bronquiectasias por tracción y panalización sin vidrio deslustrado extenso: ¿necesita biopsia quirúrgica pulmonar para diagnosticar fibrosis pulmonar idiopática y qué tratamiento modifica su progresión?",
            "resumen": {
                "intro": "Las enfermedades pulmonares intersticiales difusas (EPID) abarcan más de doscientas entidades con grados variables de inflamación y fibrosis del parénquima alveolar y del intersticio capilar. En Medicina Interna R2, el reto diagnóstico consiste en diferenciar con rigor clínico, serológico y tomográfico los cuatro grandes pilares del piso y la consulta: fibrosis pulmonar idiopática (FPI), neumonitis por hipersensibilidad (NHS), sarcoidosis y EPID asociadas a enfermedades del tejido conectivo (EPID-ETC), cuyas decisiones terapéuticas oscilan de forma opuesta entre antifibróticos e inmunosupresores.",
                "secciones": [
                    {
                        "titulo": "Abordaje sistemático de las EPID: historia exposicional, fisiología restrictiva y TCAR",
                        "rotulos": [
                            "Historia clínica y semiología",
                            "Pruebas de función respiratoria",
                            "Serología y lavado broncoalveolar",
                            "Discusión multidisciplinaria (DMD)",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-epid",
                            "Mapa integrador de las EPID: diferenciación tomográfica, serológica y terapéutica entre FPI, NHS, sarcoidosis y EPID-ETC.",
                        ),
                        "puntos": [
                            "El abordaje de toda EPID comienza con anamnesis dirigida de exposiciones domésticas y laborales (aves, plumas, mohos, jacuzzis, sílice, asbesto), lista completa de fármacos neumotóxicos (amiodarona, metotrexato, nitrofurantoína, bleomicina, inhibidores de puntos de control inmunitario), radioterapia, tabaquismo y estigmas autoinmunes (Raynaud, manos de mecánico, artritis, miositis). En la exploración, los crepitantes teleinspiratorios secos tipo velcro bibasales son sensibles para fibrosis temprana y la acropaquia sugiere enfermedad avanzada.",
                            "Las pruebas de función respiratoria (PFR) cuantifican la gravedad basal y monitorizan progresión cada 3–6 meses. El patrón clásico es restrictivo con reducción de CVF y CPT (<80 % predicho), relación VEF1/CVF normal o elevada y caída precoz de DLCO. La caminata de 6 minutos detecta desaturación de esfuerzo (<88 %) y predice mortalidad; en fibrosis y enfisema combinados (CPFE) los volúmenes parecen preservados pero la DLCO está gravemente abatida.",
                            "Todo paciente con EPID nueva requiere batería serológica basal: BH, química sanguínea, ANA por inmunofluorescencia, factor reumatoide, anti-CCP, anticuerpos de esclerosis sistémica (anti-Scl-70, anti-centrómero) y panel de miositis ante sospecha inflamatoria. El lavado broncoalveolar (LBA) rara vez confirma FPI por sí solo, pero aporta gran valor discriminativo: linfocitosis >30–40 % orienta a NHS o sarcoidosis, eosinofilia >25 % a neumonía eosinofílica y hemosiderófagos a hemorragia alveolar.",
                            "La TCAR con cortes finos (<=1.5 mm) en inspiración máxima, espiración forzada (atrapamiento aéreo) y prono (descartar atelectasias gravitacionales) es la piedra angular diagnóstica. Las guías ATS/ERS/JRS/ALAT establecen que la discusión multidisciplinaria (DMD) entre neumólogo, radiólogo torácico, reumatólogo y patólogo maximiza la precisión diagnóstica y evita biopsias pulmonares quirúrgicas innecesarias, que acarrean morbimortalidad relevante en pacientes ancianos o con baja reserva funcional.",
                        ],
                    },
                    {
                        "titulo": "Fibrosis pulmonar idiopática (FPI): patrón NIU, criterios 2022 y terapia antifibrótica",
                        "rotulos": [
                            "Criterios TCAR de patrón NIU",
                            "Cuándo evitar o indicar biopsia",
                            "Nintedanib y pirfenidona",
                            "Proscripción de inmunosupresión",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b2-epid-fibrosis",
                            "Correlación radiopatológica de los patrones intersticiales principales: NIU con panalización subpleural basal frente a NINE y distribución broncocéntrica.",
                        ),
                        "puntos": [
                            "La fibrosis pulmonar idiopática (FPI) es una neumonía intersticial fibrosante crónica, progresiva y limitada al pulmón, típica de mayores de 60 años con predominio masculino y antecedente de tabaquismo. Su sello es el patrón de neumonía intersticial usual (NIU): en la TCAR, el NIU definitivo exige distribución subpleural y basal, reticulación, bronquiectasias por tracción y panalización (quistes subpleurales agrupados de 3–10 mm) sin rasgos sugerentes de diagnóstico alternativo.",
                            "Según las guías ATS/ERS/JRS/ALAT 2022, cuando un paciente con perfil clínico compatible y sin causas secundarias exhibe en la TCAR un patrón de NIU definitivo o de NIU probable (reticulación subpleural basal y tracción sin panalización franca), la FPI se diagnostica directamente en DMD sin biopsia quirúrgica. La biopsia (o criobiopsia transbronquial en centros expertos) se reserva para patrones indeterminados o alternativos cuando cambiará el tratamiento.",
                            "Nintedanib y pirfenidona enlentecen ~50 % la tasa anual de pérdida de CVF y reducen exacerbaciones agudas (ensayos INPULSIS, ASCEND), sin revertir la fibrosis existente. Nintedanib (150 mg c/12 h) es inhibidor múltiple de tirosina cinasas cuyo efecto adverso típico es diarrea manejable con loperamida y elevación de transaminasas; pirfenidona (801 mg c/8 h tras titulación) modula TGF-beta y exige fotoprotección estricta por fotosensibilidad y vigilancia hepática.",
                            "El ensayo PANTHER-IPF demostró que la inmunosupresión triple (prednisona, azatioprina y N-acetilcisteína) incrementa mortalidad y hospitalizaciones en FPI frente a placebo. Por ello, los esteroides sistémicos crónicos, la azatioprina y el ambrisentán están contraindicados en la FPI estable. La actualización 2022 también retiró el uso rutinario de antiácidos o cirugía antirreflujo con fines exclusivamente antifibróticos en pacientes asintomáticos de reflujo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 70 años exfumador sin exposiciones ambientales ni autoinmunidad presenta en TCAR reticulación subpleural bibasal con bronquiectasias por tracción, sin vidrio deslustrado ni panalización franca. ¿Cómo se clasifica el patrón y qué conducta dictan las guías 2022?",
                            "respuesta": "Es un patrón de NIU probable. En el contexto clínico adecuado sin causas secundarias y tras DMD, permite diagnosticar FPI sin biopsia quirúrgica e iniciar nintedanib o pirfenidona.",
                        },
                    },
                    {
                        "titulo": "Neumonitis por hipersensibilidad (NHS): antígenos, fenotipos y signo de tres densidades",
                        "rotulos": [
                            "Clasificación fibrótica vs no fibrótica",
                            "Hallazgos característicos en TCAR",
                            "LBA y precisión de precipitinas",
                            "Evitación antigénica y tratamiento",
                        ],
                        "puntos": [
                            "La neumonitis por hipersensibilidad (NHS) es una EPID inmunomediada por inhalación repetida de antígenos orgánicos o químicos (proteínas aviarias de palomas, pericos o plumas, mohos domésticos, jacuzzis contaminados con MAC e isocianatos). Las guías ATS/JRS/ALAT 2020 clasifican la NHS en dos fenotipos operativos por pronóstico y TCAR: no fibrótica (inflamatoria, habitualmente reversible) y fibrótica (fibrosis consolidada que puede imitar FPI).",
                            "En la TCAR, la NHS no fibrótica combina vidrio deslustrado difuso, micronódulos centrolobulillares mal definidos en campos medios/superiores y atenuación en mosaico con atrapamiento aéreo espiratorio. La NHS fibrótica superpone fibrosis peribroncovascular (respetando con frecuencia bases extremas) y el signo más específico frente a FPI: el signo de las tres densidades (headcheese), yuxtaponiendo pulmón normal, vidrio deslustrado hiperdenso y lobulillos radiolúcidos por atrapamiento aéreo.",
                            "Aunque hasta 40–50 % de las NHS fibróticas no revelan el antígeno tras interrogatorio exhaustivo, buscarlo minuciosamente es obligatorio. Las IgG específicas séricas (precipitinas) demuestran exposición pero tienen sensibilidad y especificidad limitadas, por lo que un negativo nunca descarta NHS. En cambio, una linfocitosis en LBA (>30 %, o >20 % si fibrosis) eleva potentemente la probabilidad de NHS sobre FPI.",
                            "La erradicación absoluta y permanente del antígeno es la medida con mayor impacto en supervivencia. En NHS no fibrótica sintomática o con caída funcional, un curso de prednisona (0.5 mg/kg/día en descenso gradual) suele lograr mejoría notable. En NHS fibrótica el beneficio esteroideo es modesto y se emplean ahorradores inmunosupresores (micofenolato o azatioprina), añadiendo nintedanib cuando evoluciona hacia fibrosis pulmonar progresiva.",
                        ],
                    },
                    {
                        "titulo": "Sarcoidosis pulmonar y sistémica: estadios de Scadding y criterios de inmunosupresión",
                        "rotulos": [
                            "Granulomatosis multisistémica",
                            "Estadios de Scadding y Löfgren",
                            "Evaluación extrapulmonar obligatoria",
                            "Indicaciones de tratamiento escalonado",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-epid",
                            "Enfoque diagnóstico y terapéutico de la sarcoidosis y las EPID secundarias dentro del espectro intersticial del adulto.",
                        ),
                        "puntos": [
                            "La sarcoidosis es una enfermedad granulomatosa multisistémica que compromete pulmones y ganglios intratorácicos en >90 % de los casos. Es siempre un diagnóstico de exclusión: requiere clínica-radiología compatible, granulomas epitelioides no caseificantes (habitualmente por EBUS-TBNA) y exclusión estricta de tuberculosis, micosis endémicas, beriliosis y linfoma mediante tinciones y cultivos. La ECA sérica carece de precisión diagnóstica suficiente para confirmar o descartar sarcoidosis.",
                            "La radiografía clasifica la enfermedad en estadios de Scadding: 0 (normal), I (adenopatía hiliar bilateral sin infiltrados; remisión espontánea 60–80 %), II (adenopatías + infiltrados micronodulares perilinfáticos superiores), III (infiltrados sin adenopatías) y IV (fibrosis irreversible con retracción hiliar). El síndrome de Löfgren —eritema nodoso, adenopatía hiliar bilateral y poliartritis de tobillos— posee tan alta especificidad que permite diagnosticar sin biopsia y predice remisión espontánea.",
                            "Ante toda sarcoidosis recién diagnosticada, las guías ATS 2020 exigen tamizaje basal extrapulmonar: lámpara de hendidura oftalmológica (uveítis), calcio sérico y urinario (hipercalcemia por calcitriol granulomatoso con riesgo de nefrolitiasis), creatinina, fosfatasa alcalina y ECG de 12 derivaciones. Ante síncope, palpitaciones o bloqueos de conducción se indica resonancia magnética cardiaca o PET-FDG para descartar sarcoidosis cardiaca potencialmente fatal.",
                            "Más de la mitad de los estadios I y II asintomáticos estables remiten sin fármacos y solo requieren vigilancia cada 3–6 meses. La inmunosupresión se indica únicamente ante síntomas discapacitantes o amenaza orgánica (caída de CVF/DLCO, fibrosis incipiente, corazón, SNC, uveítis refractaria, hipercalcemia). La primera línea es prednisona (20–40 mg/día con descenso en 6–12 meses), escalando a metotrexato (segunda línea preferida), azatioprina o anti-TNF (infliximab).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 años presenta fiebre, eritema nodoso pretibial, artritis bilateral de tobillos y adenopatías hiliares bilaterales simétricas sin infiltrados parenquimatosos. ¿Qué síndrome integra y requiere biopsia o esteroides sistémicos iniciales?",
                            "respuesta": "Integra síndrome de Löfgren (sarcoidosis aguda). Por su alta especificidad no requiere biopsia rutinaria tras excluir infecciones; tiene alta remisión espontánea y se maneja con AINEs, tamizaje extrapulmonar basal (ECG, calcio, oftalmología) y vigilancia.",
                        },
                    },
                    {
                        "titulo": "EPID asociadas a enfermedades del tejido conectivo (EPID-ETC) y fenotipo FPP",
                        "rotulos": [
                            "Patrones por colagenopatía",
                            "Esclerosis sistémica y miopatías",
                            "Terapia inmunosupresora dirigida",
                            "Criterios de fibrosis progresiva (FPP)",
                        ],
                        "puntos": [
                            "Las colagenopatías son la principal causa identificable de EPID secundaria en hospitales de tercer nivel y predominan en mujeres más jóvenes que la FPI. El patrón tomográfico más habitual es la neumonía intersticial no específica (NINE: vidrio deslustrado basal simétrico y reticulación con respeto subpleural). La gran excepción es la artritis reumatoide, donde predomina el patrón NIU con peor pronóstico; el síndrome de Sjögren asocia además neumonía intersticial linfoidea (NIL) quística.",
                            "La esclerosis sistémica (ES) y las miopatías inflamatorias (antisintetasa anti-Jo-1 y dermatomiositis anti-MDA5) exigen tamizaje activo con TCAR y PFR desde el diagnóstico, pues la EPID es la primera causa de muerte en ES. Los casos anti-MDA5 pueden cursar con EPID rápidamente progresiva fulminante con escasa debilidad muscular. En ES, las guías ACR/CHEST desaconsejan glucocorticoides >15 mg/día por riesgo de crisis renal esclerodérmica.",
                            "Según las guías ACR/CHEST para EPID-ETC, el micofenolato de mofetilo (MMF, hasta 1,500 mg c/12 h) es el inmunosupresor de primera línea preferido en la mayoría de entidades (en ES mostró igual eficacia y menor toxicidad que ciclofosfamida en SLS-II). Como alternativas de primera línea o rescate destacan rituximab (AR, miositis, ES), azatioprina, inhibidores de calcineurina (antisintetasa) y tocilizumab en ES temprana con reactantes elevados.",
                            "Las guías ATS/ERS/JRS/ALAT 2022 definieron la fibrosis pulmonar progresiva (FPP) para cualquier EPID fibrosante no-FPI que cumpla >=2 de 3 criterios en 12 meses sin causa alternativa: empeoramiento sintomático, progresión fisiológica (caída absoluta >=5 % de CVF o >=10 % de DLCO) o progresión fibrótica en TCAR. Basado en el ensayo INBUILD, nintedanib frena significativamente el declive de CVF en FPP pese a terapia estándar óptima.",
                        ],
                    },
                    {
                        "titulo": "Exacerbación aguda de EPID, hipertensión pulmonar del grupo 3 y trasplante pulmonar",
                        "rotulos": [
                            "Diagnóstico de exacerbación aguda",
                            "Manejo en piso y soporte ventilatorio",
                            "Hipertensión pulmonar grupo 3",
                            "Criterios de referencia a trasplante",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b2-epid-fibrosis",
                            "Evolución natural de las EPID fibrosantes: prevención de descompensaciones, hipertensión pulmonar precapilar y ventana de referencia a trasplante.",
                        ),
                        "puntos": [
                            "La exacerbación aguda de FPI u otra EPID fibrosante consiste en deterioro respiratorio agudo (<1 mes) con nuevas opacidades bilaterales en vidrio deslustrado o consolidación sobre el patrón fibrótico basal en TCAR, no explicado totalmente por falla cardiaca o sobrecarga hídrica. Antes de catalogarla como idiopática deben descartarse causas tratables mediante angio-TC (TEP), péptidos natriuréticos/ecocardiografía (edema pulmonar) y panel infeccioso viral, bacteriano y oportunista.",
                            "Su mortalidad intrahospitalaria supera el 50 % y sobrepasa el 80 % bajo ventilación mecánica invasiva; por ello, las guías desaconsejan intubar pacientes con FPI avanzada salvo que sean candidatos activos a trasplante o exista una causa reversible. El manejo en piso prioriza oxígeno/CNAF para confort, antibióticos empíricos mientras se excluye infección, valoración de glucocorticoides y definición temprana de objetivos de cuidado y alivio paliativo de la disnea.",
                            "La hipertensión pulmonar del grupo 3 complica al 30–50 % de las EPID avanzadas y dispara la mortalidad; sospecharla ante DLCO <40 % desproporcionada, desaturación profunda o sobrecarga derecha ecocardiográfica. Se indica oxígeno domiciliario si PaO2 <=55 mmHg (o <=59 con cor pulmonale/policitemia). Ambrisentán y riociguat están contraindicados (empeoran hipoxemia y mortalidad), mientras que treprostinil inhalado (ensayo INCREASE) mejoró la capacidad de ejercicio en HP-EPID confirmada.",
                            "Dada la progresión impredecible de FPI y EPID fibrosantes graves, las guías ISHLT recomiendan referencia temprana a trasplante pulmonar (idealmente al diagnóstico en FPI o ante cualquier progresión): CVF <80 % o DLCO <40 % en NIU, caída de CVF >=10 % o DLCO >=15 % en dos años, requerimiento de oxígeno, hospitalización por exacerbación o hipertensión pulmonar. Todos los pacientes requieren vacunación respiratoria completa y rehabilitación pulmonar.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferenciación operativa de las cuatro grandes EPID en Medicina Interna R2",
                    "columnas": ["Entidad", "Hallazgo clave en TCAR / LBA", "Estudio complementario prioritario", "Tratamiento de primera línea"],
                    "filas": [
                        ["Fibrosis pulmonar idiopática (FPI)", "NIU subpleural basal con panalización y tracción; LBA inespecífico", "Exclusión de exposiciones, fármacos y serología autoinmune; DMD", "Nintedanib o pirfenidona (NO esteroides crónicos ni azatioprina)"],
                        ["Neumonitis por hipersensibilidad (NHS)", "Vidrio deslustrado, micronódulos, signo 3 densidades; LBA >30 % linfocitos", "Cuestionario de exposición (aves, moho); evitar precipitinas aisladas", "Erradicación estricta del antígeno + esteroide (no fibrótica) / MMF ± nintedanib"],
                        ["Sarcoidosis pulmonar", "Adenopatías hiliares bilaterales, nódulos perilinfáticos superiores (Scadding)", "Biopsia (EBUS) excluyendo TB/hongos + tamizaje Ca, ECG y oftalmología", "Vigilancia si asintomática; prednisona -> MTX -> infliximab si amenaza órgano"],
                        ["EPID-ETC (ES, AR, miositis)", "NINE basal con respeto subpleural (ES/miositis) o NIU (AR)", "ANA, anti-CCP, Scl-70, panel de miositis (Jo-1, MDA5) y DMD", "Micofenolato / rituximab / tocilizumab (evitar esteroide alto en ES); + nintedanib si FPP"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir corticosteroides crónicos o azatioprina a un paciente con FPI confirmada (el ensayo PANTHER-IPF demostró incremento significativo de mortalidad y hospitalizaciones).",
                    "Administrar prednisona en dosis altas (>15 mg/día) en una paciente con esclerosis sistémica y EPID por alto riesgo de precipitar crisis renal esclerodérmica.",
                    "Diagnosticar sarcoidosis sin realizar tamizaje basal de calcio sérico/urinario, electrocardiograma y evaluación oftalmológica, o sin excluir tuberculosis/micosis endémicas en las biopsias.",
                    "Indicar biopsia pulmonar quirúrgica abierta en un paciente mayor con patrón TCAR de NIU definitivo o probable, o intubar innecesariamente una exacerbación aguda de FPI terminal sin plan de trasplante.",
                ],
                "perlas": [
                    "En un adulto mayor sin causas secundarias, el patrón NIU definitivo o probable en TCAR permite diagnosticar FPI en DMD sin biopsia quirúrgica (ATS/ERS 2022).",
                    "El signo de las tres densidades (pulmón normal + vidrio deslustrado + atrapamiento aéreo espiratorio) y una linfocitosis en LBA >30 % son sellos de neumonitis por hipersensibilidad.",
                    "La sarcoidosis en estadio I asintomática y el síndrome de Löfgren tienen alta tasa de remisión espontánea y no requieren esteroides sistémicos rutinarios.",
                    "En artritis reumatoide el patrón más ominoso es NIU, mientras que en esclerosis sistémica predomina NINE y el fármaco de primera línea es micofenolato evitando esteroides altos.",
                    "Cumplir 2 de 3 criterios en 12 meses (síntomas, caída absoluta CVF >=5 % o DLCO >=10 %, o progresión en TCAR) define fibrosis pulmonar progresiva (FPP) tributaria de nintedanib.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al segundo bloque de Medicina Interna R2: Neumología y Medicina del Sueño. Iniciaremos con uno de los territorios más intelectualmente exigentes del internista: las enfermedades pulmonares intersticiales difusas, donde distinguir fibrosis idiopática de procesos inmunomediados define la diferencia entre prolongar la vida o precipitar daño iatrogénico.",
                "puentes": [
                    "Comencemos construyendo el método diagnóstico sistemático: historia exposicional, pruebas de función respiratoria con DLCO, TCAR inspiratoria-espiratoria y discusión multidisciplinaria.",
                    "Entremos de lleno a la fibrosis pulmonar idiopática, los criterios TCAR 2022 que evitan biopsias innecesarias y el papel de nintedanib y pirfenidona.",
                    "Ahora contrastemos la FPI con su gran simuladora ambiental: la neumonitis por hipersensibilidad, su signo de tres densidades y la prioridad absoluta de retirar el antígeno.",
                    "Pasemos a la sarcoidosis pulmonar y sistémica: estadios de Scadding, síndrome de Löfgren, tamizaje extrapulmonar obligatorio y criterios exactos para iniciar inmunosupresión.",
                    "Revisaremos después las EPID asociadas a enfermedades del tejido conectivo y el concepto moderno de fibrosis pulmonar progresiva (FPP).",
                    "Cerraremos con las urgencias y fases avanzadas: exacerbación aguda de EPID, hipertensión pulmonar del grupo 3 y criterios tempranos de referencia a trasplante pulmonar.",
                ],
                "cierre": "Recuerda siempre el eje decisorio de las EPID: antes de llamar idiopática a una fibrosis busca antígenos, fármacos y autoinmunidad; usa la TCAR y la discusión multidisciplinaria para evitar biopsias riesgosas; y distingue cuándo frenar con antifibróticos frente a cuándo inmunomodular.",
            },
            "guias": [
                {"nombre": "ATS/ERS/JRS/ALAT Clinical Practice Guideline: Idiopathic Pulmonary Fibrosis and Progressive Pulmonary Fibrosis in Adults (Raghu G et al.)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35486072/"},
                {"nombre": "ATS/JRS/ALAT Clinical Practice Guideline: Diagnosis of Hypersensitivity Pneumonitis in Adults (Raghu G et al.)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32706311/"},
                {"nombre": "ATS Clinical Practice Guideline: Diagnosis and Detection of Sarcoidosis (Crouser ED et al.)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32293205/"},
                {"nombre": "ACR/CHEST Guideline for the Screening, Monitoring, and Treatment of Interstitial Lung Disease in People with Systemic Autoimmune Rheumatic Diseases (Johnson SR et al.)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38977368/"},
            ],
            "tarjetas": [
                card("¿Qué cuatro hallazgos tomográficos definen un patrón de NIU definitivo en la TCAR de tórax?", "Distribución subpleural y basal predominante, reticulación, bronquiectasias/bronquiolectasias por tracción y panalización, sin datos sugerentes de otro diagnóstico."),
                card("Según las guías ATS/ERS/JRS/ALAT 2022, ¿cuándo NO se requiere biopsia pulmonar para diagnosticar FPI?", "Cuando un paciente con clínica compatible y sin causas secundarias presenta patrón de NIU definitivo o NIU probable en la TCAR evaluada en discusión multidisciplinaria."),
                card("¿Qué dos antifibróticos enlentecen la caída de la CVF en la FPI y cuál es el efecto adverso distintivo de cada uno?", "Nintedanib (diarrea y elevación de transaminasas) y pirfenidona (fotosensibilidad/erupción cutánea, intolerancia gastrointestinal y elevación de transaminasas)."),
                card("¿Por qué está contraindicada la inmunosupresión crónica (prednisona + azatioprina) en la FPI estable?", "Porque el ensayo PANTHER-IPF demostró que la terapia inmunosupresora triple incrementa significativamente la mortalidad y las hospitalizaciones frente a placebo."),
                card("¿Qué es el 'signo de las tres densidades' en la TCAR y qué EPID sugiere con alta especificidad?", "Coexistencia en un mismo lóbulo de parénquima normal, vidrio deslustrado hiperdenso y lobulillos radiolúcidos por atrapamiento aéreo espiratorio; es altamente específico de neumonitis por hipersensibilidad fibrótica."),
                card("¿Cuál es la medida terapéutica más importante para frenar la progresión de una neumonitis por hipersensibilidad?", "La identificación y erradicación completa y definitiva de la exposición al antígeno desencadenante (aves, mohos, humedad u ocupacional)."),
                card("¿Qué tríada clínica define al síndrome de Löfgren en sarcoidosis y qué implicación diagnóstica tiene?", "Eritema nodoso, adenopatía hiliar bilateral simétrica y poliartritis de tobillos (con fiebre); por su altísima especificidad permite diagnosticar sarcoidosis sin biopsia y conlleva alto porcentaje de remisión espontánea."),
                card("¿Qué cuatro estudios de tamizaje extrapulmonar basal exige toda sarcoidosis recién diagnosticada (ATS 2020)?", "Evaluación oftalmológica con lámpara de hendidura, calcio sérico (y urinario si procede), creatinina/fosfatasa alcalina y electrocardiograma de 12 derivaciones."),
                card("¿Qué patrón de EPID predomina en esclerosis sistémica frente a artritis reumatoide y qué fármaco debe evitarse en dosis altas en esclerosis sistémica?", "En esclerosis sistémica predomina NINE (y deben evitarse prednisona >15 mg/día por riesgo de crisis renal esclerodérmica); en artritis reumatoide es muy frecuente el patrón NIU."),
                card("¿Cuál es el inmunosupresor de primera línea preferido en la mayoría de las EPID asociadas a tejido conectivo (ACR/CHEST)?", "Micofenolato de mofetilo (MMF), con alternativas dirigidas como rituximab, azatioprina o tocilizumab según la enfermedad autoinmune subyacente."),
                card("¿Qué criterios definen la fibrosis pulmonar progresiva (FPP) en una EPID distinta de la FPI?", "Al menos 2 de 3 en 12 meses sin otra causa: empeoramiento sintomático, caída absoluta >=5 % de CVF o >=10 % de DLCO, o progresión radiológica de fibrosis en TCAR."),
                card("En hipertensión pulmonar del grupo 3 asociada a EPID, ¿qué vasodilatadores pulmonares están contraindicados y cuál mostró beneficio en el ensayo INCREASE?", "Ambrisentán y riociguat están contraindicados (empeoran hipoxemia/mortalidad); treprostinil inhalado mejoró la capacidad de ejercicio en HP-EPID confirmada hemodinámicamente."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 69 años exfumador de 40 paquetes-año consulta por disnea de esfuerzo de 2 años, tos seca y crepitantes tipo velcro bibasales. Niega exposición a aves, moho o fármacos; ANA, FR, anti-CCP y panel de miositis son negativos. La TCAR muestra reticulación subpleural basal, bronquiectasias por tracción y panalización sin vidrio deslustrado ni atrapamiento aéreo. ¿Cuál es la conducta diagnóstica y terapéutica correcta?",
                    [
                        "Realizar biopsia pulmonar quirúrgica por videotoracoscopía antes de decidir tratamiento",
                        "Establecer diagnóstico de FPI en discusión multidisciplinaria sin biopsia e iniciar nintedanib o pirfenidona",
                        "Iniciar prednisona 1 mg/kg/día más azatioprina 150 mg/día por 12 meses",
                        "Solicitar enzima convertidora de angiotensina e iniciar metrotexato semanal",
                    ],
                    1,
                    "Un patrón NIU definitivo en TCAR en contexto clínico compatible y tras excluir causas secundarias diagnostica FPI sin biopsia (ATS/ERS 2022); los antifibróticos frenan la caída de CVF y la inmunosupresión crónica aumenta la mortalidad.",
                ),
                preg(
                    "Una mujer de 54 años que cría 15 pericos en su domicilio presenta disnea progresiva de 8 meses y tos seca. La TCAR en inspiración y espiración evidencia vidrio deslustrado parcheado, micronódulos centrolobulillares, reticulación peribroncovascular y atrapamiento aéreo en mosaico (signo de las tres densidades). El LBA reporta 46 % de linfocitos sin patógenos. ¿Cuál es el diagnóstico más probable y la intervención prioritaria?",
                    [
                        "Fibrosis pulmonar idiopática; iniciar pirfenidona y permitir que conserve las aves en otra habitación",
                        "Sarcoidosis estadio IV; iniciar infliximab inmediato",
                        "Neumonitis por hipersensibilidad; erradicación absoluta de la exposición aviaria más valoración de esteroide/inmunosupresor",
                        "Aspergilosis pulmonar invasiva; voriconazol intravenoso",
                    ],
                    2,
                    "La exposición aviaria, el signo de las tres densidades en TCAR y la linfocitosis en LBA >30 % integran NHS; retirar completamente el antígeno es la intervención con mayor impacto pronóstico.",
                ),
                preg(
                    "Una mujer de 46 años con esclerosis sistémica cutánea difusa (anti-Scl-70 positiva) presenta disnea reciente, crepitantes bibasales, CVF 71 % (previa 83 %), DLCO 54 % y patrón NINE fibrosante en TCAR. ¿Qué esquema terapéutico de primera línea recomiendan las guías ACR/CHEST?",
                    [
                        "Micofenolato de mofetilo (con opción de tocilizumab o rituximab) evitando prednisona en dosis altas",
                        "Prednisona 60 mg/día por 3 meses como monoterapia inicial",
                        "N-acetilcisteína inhalada más teofilina",
                        "Observación sin tratamiento hasta que la CVF caiga por debajo de 40 %",
                    ],
                    0,
                    "El micofenolato de mofetilo es primera línea en EPID por esclerosis sistémica; los glucocorticoides en dosis altas (>15 mg/día) deben evitarse porque precipitan crisis renal esclerodérmica.",
                ),
                preg(
                    "Un varón de 38 años asintomático se realiza una radiografía de tórax por chequeo laboral y muestra adenopatías hiliares bilaterales simétricas sin infiltrados parenquimatosos (estadio I de Scadding). La biopsia por EBUS confirma granulomas no caseificantes con tinciones y cultivos negativos para TB y hongos. Su espirometría, DLCO, calcio sérico, ECG y revisión oftalmológica son normales. ¿Cuál es la conducta indicada?",
                    [
                        "Iniciar prednisona 40 mg/día durante 12 meses para prevenir fibrosis",
                        "Iniciar metotrexato 15 mg semanales de forma profiláctica",
                        "Iniciar tratamiento antituberculoso empírico de cuatro fármacos",
                        "Vigilancia clínica y funcional periódica sin tratamiento farmacológico inmunosupresor",
                    ],
                    3,
                    "La sarcoidosis estadio I asintomática con función pulmonar normal y sin daño extrapulmonar tiene 60–80 % de remisión espontánea y solo requiere seguimiento estrecho.",
                ),
                preg(
                    "Un paciente de 62 años con diagnóstico previo de sarcoidosis pulmonar en seguimiento refiere episodios breves de mareo y presíncope. Su ECG en consulta muestra bloqueo auriculoventricular de segundo grado Mobitz II nuevo. ¿Cuál es la prioridad diagnóstica inmediata?",
                    [
                        "Evaluar afectación por sarcoidosis cardiaca mediante resonancia magnética cardiaca o PET-TC con FDG y valoración electrofisiológica urgente",
                        "Solicitar únicamente niveles séricos de enzima convertidora de angiotensina",
                        "Atribuir el bloqueo a edad avanzada y repetir ECG en 6 meses",
                        "Suspender el seguimiento neumológico y realizar broncoscopía con LBA",
                    ],
                    0,
                    "Los trastornos de la conducción AV o arritmias ventriculares en sarcoidosis son una bandera roja de sarcoidosis cardiaca con alto riesgo de muerte súbita; requieren RM cardiaca/PET-FDG, inmunosupresión y valoración de marcapasos/DAI.",
                ),
                preg(
                    "Una mujer de 61 años con EPID asociada a artritis reumatoide en manejo con micofenolato y rituximab presenta en los últimos 10 meses empeoramiento de la disnea, caída absoluta de la CVF de 74 % a 67 % (descenso de 7 %) y extensión de bronquiectasias por tracción en la TCAR, descartándose infección o falla cardiaca. ¿Qué criterio cumple y qué adición terapéutica está respaldada por evidencia?",
                    [
                        "Cumple criterios de fibrosis pulmonar progresiva (FPP); añadir nintedanib",
                        "Cumple criterios de curación; suspender inmunosupresión",
                        "Cumple criterios de hipertensión pulmonar idiopática; iniciar ambrisentán",
                        "Cumple criterios de exacerbación infecciosa viral; indicar solo azitromicina",
                    ],
                    0,
                    "Presenta los 3 criterios de FPP (síntomas, caída absoluta >=5 % de CVF y progresión en TCAR en 12 meses); con base en el estudio INBUILD, añadir nintedanib reduce la pérdida posterior de CVF.",
                ),
                preg(
                    "Un varón de 73 años con FPI avanzada (CVF 46 %, usuario de oxígeno domiciliario, no candidato a trasplante) ingresa con empeoramiento agudo de la disnea en 10 días, SpO2 81 % y TCAR con nuevas opacidades bilaterales en vidrio deslustrado sobre su panalización basal; angio-TC sin TEP y BNP/ecocardiograma sin falla cardiaca. ¿Cuál de las siguientes afirmaciones es correcta respecto a su manejo?",
                    [
                        "Debe intubarse de forma temprana y rutinaria porque la ventilación invasiva reduce la mortalidad por debajo del 10 %",
                        "Se trata de una exacerbación aguda de FPI de muy alta mortalidad; priorizar soporte no invasivo/CNAF, descartar infección, valorar esteroide y evitar intubación fútil tras acordar objetivos de cuidado",
                        "Debe iniciarse riociguat oral inmediato para revertir el vidrio deslustrado",
                        "Debe realizarse biopsia pulmonar quirúrgica urgente para confirmar la exacerbación",
                    ],
                    1,
                    "La exacerbación aguda de FPI tiene mortalidad >80 % si se conecta a ventilación mecánica invasiva; en no candidatos a trasplante se evita la intubación y se prioriza CNAF, exclusión de infección, valoración de esteroides y confort.",
                ),
                preg(
                    "Un paciente de 52 años fumador con disnea progresiva presenta en las PFR una espirometría casi normal (CVF 94 %, VEF1 88 %, VEF1/CVF 0.74) pero una DLCO gravemente reducida en 31 % del predicho y desaturación a 84 % al caminar 150 metros. ¿Qué entidad intersticial explica mejor esta disociación funcional?",
                    [
                        "Asma intermitente leve mal controlada",
                        "Bronquitis aguda viral en resolución",
                        "Síndrome de fibrosis pulmonar y enfisema combinados (CPFE) con probable hipertensión pulmonar asociada",
                        "Síndrome de Löfgren estadio I",
                    ],
                    2,
                    "En el CPFE las fuerzas opuestas de hiperinsuflación del enfisema (lóbulos superiores) y retracción de la fibrosis (bases) preservan falsamente los volúmenes espirométricos mientras destruyen el lecho capilar (DLCO muy baja y alto riesgo de HP).",
                ),
            ],
            "caso": {
                "titulo": "Disnea crónica fibrosante en piso: desenmascarando la causa antes de etiquetar FPI",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en consulta externa de Medicina Interna a una mujer de 59 años con 16 meses de disnea de esfuerzo progresiva y tos seca. La exploración muestra estertores crepitantes tipo velcro bibasales, SpO2 93 % en reposo que cae a 86 % al caminar y ausencia de fiebre. Trae una radiografía con patrón reticular basal y una nota que sugiere 'probable FPI, iniciar prednisona'. ¿Cuál es tu conducta inicial más apropiada?",
                        "opciones": [
                            {"t": "Confirmar FPI con la radiografía simple e iniciar prednisona 50 mg/día de inmediato", "ok": False, "ir": "n1", "fb": "Error doble: la radiografía simple no diagnostica FPI y los esteroides crónicos aumentan la mortalidad si realmente fuera FPI."},
                            {"t": "Realizar anamnesis dirigida de exposiciones/fármacos/autoinmunidad, solicitar TCAR inspiratoria-espiratoria, PFR con DLCO y panel autoinmune basal", "ok": True, "ir": "n2", "fb": "Excelente abordaje R2: antes de clasificar cualquier EPID como idiopática debes investigar causas secundarias y definir el patrón exacto en TCAR y PFR."},
                            {"t": "Programar biopsia pulmonar quirúrgica abierta antes de solicitar tomografía o laboratorios", "ok": False, "ir": "n1", "fb": "Innecesario y riesgoso: la mayoría de las EPID se diagnostican sin cirugía mediante TCAR, serología, LBA y discusión multidisciplinaria."},
                        ],
                    },
                    "n2": {
                        "texto": "En el interrogatorio dirigido revela que desde hace 4 años tiene 8 palomas en el patio contiguo a su recámara y humedad crónica en la pared; niega síntomas reumatológicos y sus ANA, FR y anti-CCP son negativos. La TCAR muestra reticulación peribroncovascular en lóbulos medios y superiores con vidrio deslustrado y atrapamiento aéreo en mosaico en espiración (signo de las tres densidades). La CVF es 68 % y la DLCO 52 %. El LBA arroja 42 % de linfocitos sin infecciones. ¿Cuál es el diagnóstico y el primer paso terapéutico?",
                        "opciones": [
                            {"t": "Neumonitis por hipersensibilidad fibrótica; indicar erradicación absoluta de las aves/humedad y discutir inicio de esteroide/micofenolato en DMD", "ok": True, "ir": "n3", "fb": "Diagnóstico impecable: exposición aviaria + signo de tres densidades + linfocitosis >30 % en LBA confirman NHS. Retirar el antígeno es insustituible."},
                            {"t": "Fibrosis pulmonar idiopática pura; permitirle conservar las palomas porque no influyen en la evolución", "ok": False, "ir": "n2", "fb": "Incorrecto: el signo de tres densidades, la distribución peribroncovascular y el LBA con 42 % linfocitos descartan FPI clásica, y mantener el antígeno acelera la muerte."},
                            {"t": "Sarcoidosis estadio I; no requiere retirar aves ni ningún seguimiento adicional", "ok": False, "ir": "n2", "fb": "No corresponde: no presenta adenopatías hiliares bilaterales y tiene datos típicos de NHS con deterioro funcional moderado."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente retiró definitivamente las aves y saneó la vivienda, recibiendo prednisona en descenso y micofenolato de mofetilo durante un año. Sin embargo, al control de los 12 meses refiere mayor disnea, su CVF descendió de 68 % a 60 % (caída absoluta de 8 %) y la nueva TCAR muestra incremento de bronquiectasias por tracción y panalización incipiente sin infección ni falla cardiaca. ¿Qué decisión terapéutica actualiza su manejo según las guías 2022?",
                        "opciones": [
                            {"t": "Aumentar prednisona a 80 mg/día de manera indefinida y suspender micofenolato", "ok": False, "ir": "n3", "fb": "Dosis altas prolongadas de esteroides no frenan la fibrosis establecida y disparan complicaciones infecciosas y metabólicas."},
                            {"t": "Catalogarla como fibrosis pulmonar progresiva (FPP), añadir nintedanib para frenar el declive de CVF y valorar referencia temprana a evaluación de trasplante y rehabilitación pulmonar", "ok": True, "ir": "fin", "fb": "Conducta de excelencia: cumple los 3 criterios de FPP, se beneficia de nintedanib (INBUILD) y requiere rehabilitación pulmonar y evaluación oportuna de trasplante."},
                            {"t": "Iniciar ambrisentán oral profiláctico para prevenir hipertensión pulmonar", "ok": False, "ir": "n3", "fb": "Contraindicado: ambrisentán empeora la hipoxemia y aumenta eventos adversos graves en fibrosis pulmonar."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con criterio de neumólogo-internista. Evitaste un cierre prematuro hacia FPI, identificaste una NHS mediante TCAR espiratoria y LBA, actuaste sobre el antígeno ambiental y reconociste a tiempo la evolución a fibrosis pulmonar progresiva para añadir terapia antifibrótica.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b2-cancer-pulmon-nodulo",
            "numero": 2,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Cáncer de pulmón y nódulo pulmonar solitario",
            "subtitulo": "Tamizaje con TC de baja dosis, criterios de Fleischner 2017, estadificación mediastinal (PET/EBUS), biomarcadores moleculares y síndromes paraneoplásicos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Tamizaje USPSTF con LDCT y Lung-RADS, criterios de Fleischner 2017 en nódulos sólidos/subsólidos, estadificación EBUS/PET, perfil molecular y síndromes paraneoplásicos.",
            "preguntaInicial": "Un paciente de 63 años fumador activo (35 paquetes-año) se realiza una TC de tórax por dolor torácico no cardiaco que descubre de forma incidental un nódulo pulmonar sólido espiculado de 11 mm en el lóbulo superior derecho: ¿qué guía aplica (Fleischner o Lung-RADS), qué pasos ordenas para estadificarlo y qué pruebas moleculares jamás pueden faltar si resulta un adenocarcinoma avanzado?",
            "resumen": {
                "intro": "El cáncer de pulmón sigue siendo la primera causa de mortalidad oncológica mundial, porque más de dos tercios de los casos se diagnostican en estadios avanzados. Para el residente de Medicina Interna R2, dominar el continuo diagnóstico desde el tamizaje con TC de baja dosis y el manejo de nódulos incidentales hasta la estadificación mediastinal, la medicina de precisión molecular y el reconocimiento de síndromes paraneoplásicos y urgencias torácicas marca la diferencia entre curación y oportunidad perdida.",
                "secciones": [
                    {
                        "titulo": "Epidemiología, tamizaje con TC de baja dosis (LDCT) y sistema Lung-RADS",
                        "rotulos": [
                            "Criterios USPSTF 2021 de tamizaje",
                            "Evidencia de reducción de mortalidad",
                            "Clasificación Lung-RADS vs Fleischner",
                            "Factores no tabáquicos y cesación",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-cancer-nodulo",
                            "Ruta clínica del nódulo pulmonar y cáncer de pulmón: tamizaje LDCT, criterios de Fleischner 2017, estadificación invasiva y síndromes paraneoplásicos.",
                        ),
                        "puntos": [
                            "El tamizaje anual con tomografía de tórax de baja dosis sin contraste (LDCT) es el único cribado que reduce la mortalidad por cáncer de pulmón (20 % en NLST; 24 % en varones y 33 % en mujeres en NELSON) al detectar estadios tempranos IA–IB resecables. La radiografía simple de tórax y la citología de esputo no reducen la mortalidad y jamás deben utilizarse como tamizaje.",
                            "La USPSTF 2021 (y NCCN categoría 1) recomienda LDCT anual en adultos de 50 a 80 años con índice tabáquico >=20 paquetes-año que fuman actualmente o dejaron de fumar en los últimos 15 años. El cribado se suspende al cumplir 15 años de abstinencia, superar los 80 años o cuando existan comorbilidades que impidan una resección pulmonar curativa.",
                            "No deben confundirse los sistemas de vigilancia: todo nódulo detectado en tamizaje se clasifica mediante Lung-RADS (categorías 1–2 control anual; 3 LDCT a 6 meses; 4A LDCT a 3 meses o PET-TC; 4B/4X estudio tisular, PET-TC o discusión multidisciplinaria). Los criterios de Fleischner aplican exclusivamente a nódulos incidentales fuera de cribado.",
                            "En Latinoamérica una proporción relevante de adenocarcinomas ocurre en nunca fumadores (especialmente mujeres) expuestos a humo de leña/biomasa, tabaco pasivo o contaminación, con alta frecuencia de mutaciones accionables (EGFR, ALK). Todo fumador activo evaluado requiere además consejería breve y farmacoterapia de cesación tabáquica (vareniclina o terapia combinada de nicotina), que multiplica el beneficio en supervivencia.",
                        ],
                    },
                    {
                        "titulo": "Nódulo pulmonar solitario (NPS): estimación de riesgo y criterios de Fleischner 2017",
                        "rotulos": [
                            "Definición y rasgos de benignidad",
                            "Modelos predictivos Brock y Mayo",
                            "Fleischner 2017 en nódulos sólidos",
                            "Nódulos subsólidos (vidrio y mixto)",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b2-nodulo-cancer-pulmon",
                            "Estratificación visual del nódulo pulmonar solitario: morfología de riesgo, algoritmos de Fleischner 2017 y ruta hacia PET-TC o biopsia.",
                        ),
                        "puntos": [
                            "Un nódulo pulmonar solitario es una opacidad redondeada <=30 mm rodeada de parénquima aireado sin adenopatías ni derrame; las lesiones >30 mm son masas malignas hasta demostrar lo contrario. El primer paso obligatorio es recuperar imágenes previas: estabilidad de un nódulo sólido por >=2 años, grasa intralesional o calcificación difusa, central, laminar o en palomita de maíz (hamartoma) confirman benignidad.",
                            "Modelos como Mayo y Brock estiman probabilidad clínica de malignidad ponderando edad, tabaquismo, historia oncológica, diámetro, localización en lóbulos superiores, bordes espiculados y enfisema. Fleischner 2017 aplica SOLO a nódulos incidentales en adultos >=35 años inmunocompetentes sin cáncer conocido; quedan excluidos menores de 35 años, pacientes oncológicos (sospecha de metástasis) e inmunocomprometidos (infecciones oportunistas).",
                            "En nódulos sólidos únicos (Fleischner 2017): <6 mm no requieren seguimiento en bajo riesgo (opcional TC a 12 meses en alto riesgo); 6–8 mm exigen TC a 6–12 meses (y segundo control a 18–24 meses en alto riesgo); >8 mm ameritan valorar directamente TC a 3 meses, PET-TC (probabilidad intermedia 5–65 %) o biopsia/cirugía (probabilidad alta >65 %).",
                            "Los nódulos subsólidos (vidrio deslustrado puro y parcialmente sólidos) crecen más lento y requieren seguimiento hasta por 5 años. Un vidrio deslustrado <6 mm no exige vigilancia; >=6 mm se controla a 6–12 meses (para descartar resolución inflamatoria) y luego cada 2 años hasta 5 años. Un parcialmente sólido >=6 mm se repite a 3–6 meses; si persiste componente sólido >=6 mm es muy sospechoso de adenocarcinoma invasivo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 58 años fumadora de 25 paquetes-año sin cáncer previo tiene un nódulo sólido incidental único de 7 mm, bordes lisos y sin imágenes previas. ¿Qué vigilancia marca Fleischner 2017?",
                            "respuesta": "Al medir 6–8 mm en paciente de alto riesgo (>=35 años, inmunocompetente, sin neoplasia), Fleischner 2017 indica TC sin contraste a 6–12 meses y confirmación de estabilidad a 18–24 meses, sin PET-TC ni biopsia inmediata.",
                        },
                    },
                    {
                        "titulo": "Abordaje diagnóstico tisular y estadificación mediastinal: PET-TC, EBUS y biopsia",
                        "rotulos": [
                            "Principio de biopsiar el sitio más alto",
                            "PET-TC y RM cerebral de estadificación",
                            "EBUS-TBNA como estándar mediastinal",
                            "Biopsia guiada por TC vs broncoscopía",
                        ],
                        "puntos": [
                            "Un principio central en oncología torácica es biopsiar primero el sitio que simultáneamente confirme histología y establezca el estadio TNM más alto con menor riesgo para el paciente. Ante masa pulmonar acompañada de derrame pleural ipsilateral, lesión hepática accesible, nódulo suprarrenal sospechoso o adenopatía supraclavicular palpable, puncionar el sitio metastásico o practicar toracocentesis citológica ahorra broncoscopías invasivas redundantes y confirma estadio IV en un solo paso.",
                            "En cáncer potencialmente resecable o localmente avanzado (estadios I–III), la estadificación exige TC contrastada de tórax y abdomen superior (hígado y glándulas suprarrenales) más PET-TC corporal con 18F-FDG para detectar enfermedad ganglionar mediastinal y metástasis a distancia ocultas. Se agrega resonancia magnética cerebral contrastada en todo CPCP y en CPCNP desde estadio II en adelante (o en cualquier estadio con síntomas neurológicos), dada la elevada frecuencia de metástasis cerebrales silentes.",
                            "La ultrasonografía endobronquial con aspiración (EBUS-TBNA, sumada a EUS esofágico para estaciones inferiores y posteriores) reemplazó a la mediastinoscopía quirúrgica como estadificación mediastinal inicial por su alta sensibilidad (>90 %) y mínima morbilidad. Todo ganglio N2/N3 hipermetabólico en PET-TC exige confirmación histológica (para descartar falsos positivos por granulomas, antracosis o tuberculosis), y también se indica EBUS con PET negativo en tumores centrales, mayores de 3 cm o con ganglios hiliares N1 positivos.",
                            "La elección del método para abordar el tumor primario depende de su topografía anatómica: lesiones centrales o endobronquiales se diagnostican por broncoscopía flexible con cepillado, lavado y biopsias directas, mientras que los nódulos periféricos se abordan por biopsia transtorácica guiada por TC (rendimiento >90 %, pero riesgo de neumotórax 15–25 %) o broncoscopía navegacional/robótica en enfisema grave. Siempre debe obtenerse tejido suficiente para inmunohistoquímica y secuenciación molecular amplia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 64 años con masa periférica de 3.5 cm en el lóbulo superior izquierdo presenta en el PET-TC captación en el tumor primario y en un ganglio paratraqueal inferior ipsilateral (4L), sin metástasis a distancia. ¿Se debe descartar la cirugía directamente con ese PET-TC?",
                            "respuesta": "No. Un ganglio mediastinal N2 hipermetabólico en PET-TC puede ser un falso positivo inflamatorio o granulomatoso; es obligatorio confirmarlo histológicamente mediante EBUS-TBNA antes de excluir una resección pulmonar curativa.",
                        },
                    },
                    {
                        "titulo": "Histología, estadificación TNM y medicina de precisión (biomarcadores moleculares)",
                        "rotulos": [
                            "CPCNP frente a CPCP",
                            "Inmunohistoquímica discriminativa",
                            "Panel molecular NGS y PD-L1",
                            "Principios de manejo por estadio",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-cancer-nodulo",
                            "Integración diagnóstica del cáncer de pulmón: subtipos histológicos, biomarcadores accionables obligatorios y decisiones por estadio.",
                        ),
                        "puntos": [
                            "Clínicamente se distinguen dos grandes estirpes: cáncer de pulmón de células no pequeñas (CPCNP, ~85 %), dominado por adenocarcinoma (periférico, frecuente en no fumadores) y carcinoma epidermoide (central, cavitado, tabaquismo intenso); y cáncer de células pequeñas (CPCP, ~15 %), neoplasia neuroendocrina central hiperproliferativa ligada al tabaco, con diseminación precoz y sensibilidad inicial a platino-etopósido.",
                            "En biopsias pequeñas el patólogo aplica un panel de inmunohistoquímica acotado para conservar muestra para estudios moleculares: TTF-1 y napsina A identifican adenocarcinoma; p40 y CK5/6 confirman carcinoma epidermoide; y sinaptofisina, cromogranina A, CD56 y Ki-67 >70–80 % confirman CPCP.",
                            "En todo CPCNP avanzado no escamoso (y escamoso en no fumadores), NCCN exige secuenciación molecular amplia (NGS) antes de iniciar terapia sistémica, cubriendo EGFR, ALK, ROS1, BRAF V600E, KRAS G12C, MET exón 14, RET, NTRK, HER2 y expresión de PD-L1. Si el tejido es escaso o demora, la biopsia líquida (ADN tumoral circulante) permite actuar si sale positiva (si sale negativa, confirmar en tejido).",
                            "En CPCNP estadios I–II el tratamiento es cirugía curativa (lobectomía tras evaluar VEF1 y DLCO posoperatorios predichos) o SBRT en inoperables, añadiendo quimioinmunoterapia perioperatoria o osimertinib adyuvante si EGFR+. En estadio III irresecable se usa quimiorradioterapia + durvalumab (u osimertinib si EGFR+). En estadio IV, las mutaciones conductoras reciben TKI orales (NUNCA inmunoterapia sola de entrada en EGFR/ALK); sin mutación, se indica inmunoterapia sola (PD-L1 >=50 %) o quimioinmunoterapia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 54 años nunca fumadora tiene adenocarcinoma pulmonar estadio IV con PD-L1 de 75 % y deleción en exón 19 de EGFR. ¿Se inicia pembrolizumab en monoterapia o un TKI dirigido?",
                            "respuesta": "Se inicia un TKI de tercera generación anti-EGFR (osimertinib). Aunque PD-L1 sea >=50 %, los tumores EGFR/ALK responden mal a inmunoterapia sola y su uso previo eleva gravemente el riesgo de neumonitis tóxica con osimertinib.",
                        },
                    },
                    {
                        "titulo": "Síndromes paraneoplásicos pulmonares: endocrinos, neurológicos y osteoarticulares",
                        "rotulos": [
                            "SIADH y ACTH ectópica (CPCP)",
                            "Hipercalcemia humoral (PTHrP)",
                            "Lambert-Eaton y degeneración cerebelosa",
                            "Osteoartropatía hipertrófica y coagulación",
                        ],
                        "puntos": [
                            "El cáncer de pulmón —especialmente el CPCP— es el mayor generador de síndromes paraneoplásicos, que a menudo preceden al diagnóstico radiológico. El SIADH por CPCP causa hiponatremia hipotónica euvolémica con osmolaridad urinaria >100 mOsm/kg y Na+ urinario >30–40 mEq/L, tratándose con restricción hídrica, urea o tolvaptán y control tumoral (respetando el límite seguro <=6–8 mEq/L/24 h).",
                            "La secreción ectópica de ACTH (CPCP y carcinoides) produce un Cushing catabólico fulminante con hipokalemia severa refractaria, alcalosis metabólica, hiperglucemia, hipertensión y debilidad proximal con escasa obesidad centrípeta, confirmado por cortisol no suprimible y ACTH muy alta. En contraste, el carcinoma epidermoide origina hipercalcemia humoral maligna por PTHrP con calcio elevado, fósforo bajo y PTH intacta suprimida.",
                            "En el plano neurológico, el síndrome miasténico de Lambert-Eaton (anticuerpos anti-canales de calcio P/Q presinápticos, ligado a CPCP) produce debilidad proximal de piernas, hiporreflexia y boca seca que MEJORAN transitoriamente tras contracción repetida (incremento >60–100 % en estimulación nerviosa de alta frecuencia), a diferencia de la miastenia gravis. Los anticuerpos anti-Hu también exigen búsqueda exhaustiva de CPCP oculto.",
                            "La osteoartropatía hipertrófica pulmonar (síndrome de Pierre Marie-Bamberger, típica de adenocarcinoma) combina acropaquia dolorosa, poliartritis simétrica y periostitis de huesos largos que resuelve al resecar el tumor. Finalmente, la tromboembolia venosa recurrente, la tromboflebitis migratoria (Trousseau) y la endocarditis marántica exigen anticoagulación terapéutica con HBPM o ACODs seleccionados.",
                        ],
                    },
                    {
                        "titulo": "Urgencias oncológicas torácicas en piso: SVCS, derrame pleural maligno y hemoptisis",
                        "rotulos": [
                            "Síndrome de vena cava superior (SVCS)",
                            "Derrame pleural maligno (DPM)",
                            "Hemoptisis masiva y protección vía aérea",
                            "Cuidados paliativos integrados precoces",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b2-nodulo-cancer-pulmon",
                            "Identificación temprana y estabilización de urgencias torácicas del cáncer de pulmón en piso: obstrucción de vena cava, derrame maligno y hemoptisis.",
                        ),
                        "puntos": [
                            "El síndrome de vena cava superior (CPCP, CPCNP, linfoma) cursa con edema facial y cervical en esclavina, plétora yugular y circulación colateral torácica. La mayoría de casos estables NO justifican radioterapia ni esteroides empíricos antes de biopsiar (pueden borrar un linfoma curable); el stent endovascular urgente se reserva solo para compromiso vital inmediato (estridor laríngeo, edema cerebral o inestabilidad hemodinámica).",
                            "El derrame pleural maligno (estadio IVA) es un exudado frecuentemente hemático con citología positiva en ~60 % en la primera muestra. En pacientes sintomáticos se practica toracocentesis evacuadora (sin exceder 1.5 L sin manometría por riesgo de edema de reexpansión): si el pulmón reexpande se elige pleurodesis con talco o catéter pleural tunelizado; si existe pulmón atrapado, la única opción definitiva eficaz es el catéter tunelizado permanente.",
                            "La hemoptisis masiva (>100–200 mL/24 h o con compromiso respiratorio/hemodinámico) mata por asfixia más que por exanguinación. Las medidas inmediatas en piso son colocar al paciente en decúbito lateral SOBRE EL LADO SANGRANTE para proteger el pulmón sano contralateral, asegurar vía aérea y oxigenación, revertir coagulopatías y activar angio-TC con embolización arterial bronquial o broncoscopía rígida urgente.",
                            "Integrar cuidados paliativos tempranos desde el diagnóstico de cáncer de pulmón metastásico mejora calidad de vida, reduce síntomas depresivos, evita quimioterapia fútil al final de la vida y prolonga la supervivencia global (ensayo de Temel). El internista R2 coordina control de dolor, disnea, trombosis y directrices anticipadas junto a oncología.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de Fleischner 2017 y síndromes paraneoplásicos en cáncer de pulmón",
                    "columnas": ["Escenario clínico", "Hallazgo / Umbral", "Conducta estándar R2", "Error crítico a evitar"],
                    "filas": [
                        ["Tamizaje LDCT (USPSTF)", "50–80 años, >=20 paq-año, activo o <15 años", "LDCT anual + sistema Lung-RADS + cesación tabáquica", "Usar Rx de tórax o aplicar Fleischner en tamizaje"],
                        ["NPS sólido 6–8 mm incidental", "Paciente >=35 a, sin cáncer ni inmunosupresión", "TC a 6–12 m (y 18–24 m en alto riesgo)", "Indicar PET-TC o biopsia inmediata en nódulo <8 mm"],
                        ["NPS sólido >8 mm incidental", "Probabilidad intermedia vs alta", "TC 3 m, PET-TC (si riesgo 5–65 %) o biopsia/cirugía (>65 %)", "Asumir benignidad sin imágenes previas de 2 años"],
                        ["CPCP paraneoplásico", "SIADH, ACTH ectópica o Lambert-Eaton", "Tratar urgencia metabólica + estadificar y quimio/inmuno", "Corregir Na+ >8 mEq/L/24 h o dar RT sin histología en SVCS estable"],
                        ["Adenocarcinoma estadio IV", "Biopsia confirmada no escamosa", "NGS amplio (EGFR, ALK, ROS1, KRAS, etc.) + PD-L1", "Dar inmunoterapia sola en EGFR/ALK mutado"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar radioterapia o esteroides empíricos antes de obtener histología en un síndrome de vena cava superior sin estridor ni deterioro neurológico (puede borrar el diagnóstico de un linfoma curable).",
                    "Iniciar inmunoterapia en monoterapia en un adenocarcinoma metastásico con mutación EGFR o fusión ALK antes de esperar el perfil molecular, incluso si PD-L1 es alto.",
                    "Colocar a un paciente con hemoptisis masiva en decúbito lateral sobre el pulmón SANO (inunda el pulmón sano y provoca asfixia inmediata; siempre acostar sobre el lado sangrante).",
                    "Aplicar los criterios de Fleischner en un paciente con cáncer activo conocido o inmunosupresión grave, o practicar pleurodesis con talco sobre un pulmón atrapado que no reexpande.",
                ],
                "perlas": [
                    "La estabilidad radiológica de un nódulo sólido durante >=2 años y las calcificaciones centrales, difusas, laminares o en palomita de maíz son signos seguros de benignidad.",
                    "Los nódulos en vidrio deslustrado y parcialmente sólidos crecen más lento que los sólidos y requieren vigilancia hasta por 5 años; un componente sólido >=6 mm persistente sugiere adenocarcinoma invasivo.",
                    "En la estadificación mediastinal, un PET-TC positivo en ganglios N2/N3 SIEMPRE exige confirmación tisular con EBUS-TBNA antes de descartar cirugía curativa.",
                    "En el síndrome de Lambert-Eaton (CPCP), a diferencia de la miastenia gravis, la fuerza muscular proximal y los reflejos mejoran transitoriamente tras el ejercicio repetido.",
                    "En derrame pleural maligno con pulmón atrapado (sin reexpansión tras evacuación), el catéter pleural tunelizado permanente es el tratamiento de elección frente a la pleurodesis.",
                    "Ante hemoptisis masiva de localización conocida, coloca de inmediato al paciente en decúbito lateral sobre el pulmón sangrante para evitar la asfixia por inundación del pulmón sano.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección del bloque de Neumología R2 abordaremos el cáncer de pulmón y el nódulo pulmonar solitario: desde detectar tumores curables mediante tamizaje con LDCT y criterios de Fleischner hasta dominar la estadificación mediastinal, los biomarcadores moleculares y los síndromes paraneoplásicos que a menudo llegan primero a piso de Medicina Interna.",
                "puentes": [
                    "Arranquemos con la prevención secundaria basada en evidencia: a quién realizar TC de baja dosis anual y por qué separar Lung-RADS de Fleischner.",
                    "A continuación sistematizaremos el abordaje del nódulo pulmonar solitario, los predictores de riesgo y las tablas exactas de Fleischner 2017 para nódulos sólidos y subsólidos.",
                    "Luego trazaremos la ruta diagnóstica y de estadificación más eficiente: biopsiar el sitio más alto, PET-TC, RM cerebral y EBUS-TBNA mediastinal.",
                    "Entraremos después en la era de la medicina de precisión: histología, inmunohistoquímica conservadora y el panel molecular obligatorio antes de tratar un CPCNP avanzado.",
                    "Repasaremos los síndromes paraneoplásicos más preguntados y frecuentes en piso: SIADH, ACTH ectópica, hipercalcemia por PTHrP y síndrome de Lambert-Eaton.",
                    "Finalizaremos resolviendo las tres grandes urgencias torácicas oncológicas: síndrome de vena cava superior, derrame pleural maligno y hemoptisis masiva.",
                ],
                "cierre": "Cuando evalúes un nódulo o una masa pulmonar, piensa en cuatro pasos secuenciales: clasifica el contexto (tamizaje vs incidental), estadifica antes de operar confirmando el mediastino por EBUS, exige perfil molecular completo en CPCNP avanzado y actúa con precisión ante síndromes paraneoplásicos y urgencias torácicas.",
            },
            "guias": [
                {"nombre": "Fleischner Society Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images (MacMahon H et al., Radiology)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28240562/"},
                {"nombre": "USPSTF Recommendation Statement: Screening for Lung Cancer (JAMA)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33687470/"},
                {"nombre": "NCCN Clinical Practice Guidelines in Oncology: Non-Small Cell Lung Cancer (Version 2025)", "anio": 2025, "url": "https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1450"},
                {"nombre": "ATS/STS/STR Clinical Practice Guideline: Management of Malignant Pleural Effusions (Feller-Kopman DJ et al.)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/30272503/"},
            ],
            "tarjetas": [
                card("¿Qué población cumple criterios USPSTF 2021 para tamizaje anual de cáncer de pulmón con TC de baja dosis (LDCT)?", "Adultos de 50 a 80 años con índice tabáquico >=20 paquetes-año que fuman actualmente o dejaron de fumar en los últimos 15 años, candidatos a tratamiento curativo."),
                card("¿En qué escenarios clínicos está PROHIBIDO aplicar los criterios de Fleischner 2017 para un nódulo pulmonar?", "En programas de tamizaje (donde rige Lung-RADS), menores de 35 años, pacientes con antecedente de cáncer conocido y pacientes inmunocomprometidos."),
                card("Según Fleischner 2017, ¿qué manejo corresponde a un nódulo sólido incidental único de <6 mm, 6–8 mm y >8 mm?", "<6 mm: sin seguimiento en bajo riesgo (opcional 12 m en alto riesgo); 6–8 mm: TC a 6–12 m (y 18–24 m si alto riesgo); >8 mm: TC 3 m, PET-TC o biopsia/resección."),
                card("¿Cómo se vigila según Fleischner 2017 un nódulo en vidrio deslustrado puro >=6 mm frente a uno parcialmente sólido >=6 mm?", "Vidrio deslustrado >=6 mm: TC a 6–12 m y luego cada 2 años hasta 5 años. Parcialmente sólido >=6 mm: TC a 3–6 m; si persiste componente sólido >=6 mm es altamente sospechoso y requiere PET-TC, biopsia o cirugía."),
                card("¿Por qué un ganglio mediastinal N2 hipermetabólico en PET-TC requiere confirmación histológica por EBUS-TBNA?", "Porque procesos benignos inflamatorios o infecciosos (granulomas, TB, antracosis) generan falsos positivos en PET; se debe confirmar N2/N3 antes de negar cirugía potencialmente curativa."),
                card("¿Qué marcadores de inmunohistoquímica diferencian adenocarcinoma, carcinoma epidermoide y cáncer de células pequeñas (CPCP)?", "Adenocarcinoma: TTF-1 y napsina A. Epidermoide: p40 y CK5/6. CPCP: sinaptofisina, cromogranina A, CD56 y Ki-67 muy alto."),
                card("¿Qué biomarcadores moleculares son obligatorios antes de iniciar terapia sistémica en adenocarcinoma pulmonar estadio IV?", "Panel NGS amplio incluyendo EGFR, ALK, ROS1, BRAF V600E, KRAS G12C, MET exón 14, RET, NTRK, ERBB2 (HER2) y expresión inmunohistoquímica de PD-L1."),
                card("¿Qué síndromes paraneoplásicos endocrinos se asocian característicamente al CPCP frente al carcinoma epidermoide de pulmón?", "CPCP: SIADH (hiponatremia euvolémica) y síndrome de Cushing por ACTH ectópica (hipokalemia severa). Epidermoide: hipercalcemia humoral mediada por PTHrP con PTH suprimida."),
                card("¿Qué hallazgo clínico y electrofisiológico distingue al síndrome de Lambert-Eaton (CPCP) de la miastenia gravis?", "Debilidad proximal de miembros inferiores, hiporreflexia y disautonomía (boca seca) que MEJORAN transitoriamente con el ejercicio repetido; incremento >60–100 % en estimulación repetitiva de alta frecuencia."),
                card("¿Cuándo está indicado colocar un stent endovascular urgente en el síndrome de vena cava superior antes de obtener biopsia?", "Solo ante compromiso vital inmediato: obstrucción de vía aérea con estridor, edema cerebral con deterioro neurológico o inestabilidad hemodinámica; en los casos estables se obtiene primero histología."),
                card("En un derrame pleural maligno sintomático con pulmón atrapado (sin reexpansión tras evacuación), ¿qué procedimiento definitivo se indica?", "Colocación de un catéter pleural tunelizado permanente (indwelling), ya que la pleurodesis química con talco fracasa si las pleuras visceral y parietal no logran adosarse."),
                card("Ante una hemoptisis masiva de un tumor conocido en el pulmón derecho, ¿en qué decúbito lateral inmediato debes colocar al paciente?", "En decúbito lateral DERECHO (sobre el lado sangrante) para proteger por gravedad el pulmón sano izquierdo de la inundación hemática y la asfixia."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 64 años fumador activo de 30 paquetes-año, asintomático y sin comorbilidades mayores, acude a chequeo anual y pregunta cómo prevenir una muerte por cáncer de pulmón. ¿Qué intervención está respaldada por la USPSTF 2021?",
                    [
                        "Radiografía de tórax posteroanterior y lateral cada 6 meses",
                        "TC de tórax de baja dosis sin contraste anual combinada con consejería y farmacoterapia de cesación tabáquica",
                        "PET-TC corporal total cada 2 años",
                        "Determinación anual de antígeno carcinoembrionario (CEA) y citología de esputo",
                    ],
                    1,
                    "Cumple criterios USPSTF 2021 (50–80 años, >=20 paquetes-año, fumador activo o <15 años de haber dejado); la LDCT anual más cesación tabáquica reduce la mortalidad por cáncer de pulmón.",
                ),
                preg(
                    "En un varón de 67 años fumador de 40 paquetes-año sin antecedente de cáncer se detecta incidentalmente un nódulo sólido único de 12 mm espiculado en el lóbulo superior derecho (probabilidad clínica intermedia-alta de malignidad) sin estudios previos. Según Fleischner 2017, ¿cuál es el paso más apropiado?",
                    [
                        "Dar de alta sin seguimiento porque mide menos de 30 mm",
                        "Repetir TC de tórax hasta dentro de 24 meses",
                        "Realizar evaluación inmediata con PET-TC con FDG y/o toma de biopsia tisular (o resección quirúrgica según riesgo quirúrgico)",
                        "Administrar un ciclo de prednisona oral 4 semanas y repetir radiografía simple",
                    ],
                    2,
                    "Un nódulo sólido incidental >8 mm en paciente de alto riesgo con bordes espiculados en lóbulo superior amerita valoración activa inmediata (PET-TC, biopsia o resección) y no vigilancia prolongada.",
                ),
                preg(
                    "Una mujer de 61 años con diagnóstico reciente de carcinoma de mama en tratamiento con quimioterapia presenta un nódulo pulmonar sólido de 5 mm en una TC de control. ¿Cómo debe abordarse respecto a los criterios de Fleischner 2017?",
                    [
                        "Aplicar Fleischner y no hacer ningún seguimiento por ser <6 mm",
                        "No aplicar Fleischner, pues los pacientes con neoplasia conocida están excluidos de dicha guía y el nódulo requiere valoración oncológica como probable metástasis",
                        "Aplicar Lung-RADS categoría 1",
                        "Indicar broncoscopía rígida urgente hoy mismo",
                    ],
                    1,
                    "Los criterios de Fleischner 2017 excluyen explícitamente a pacientes con cáncer conocido, inmunocomprometidos y menores de 35 años.",
                ),
                preg(
                    "Un paciente de 65 años con adenocarcinoma pulmonar periférico de 3.2 cm en el lóbulo superior izquierdo presenta en el PET-TC captación intensa en el tumor primario y en un ganglio paratraqueal inferior ipsilateral (estación 4L), sin metástasis a distancia. ¿Cuál es el siguiente paso indispensable antes de decidir cirugía frente a quimiorradioterapia?",
                    [
                        "Descartar cirugía de inmediato asumiendo enfermedad N2 definitiva por el PET-TC",
                        "Operar directamente sin muestrear el mediastino",
                        "Realizar confirmación histológica del ganglio 4L mediante EBUS-TBNA",
                        "Iniciar quimioterapia paliativa como estadio IV",
                    ],
                    2,
                    "El PET-TC tiene falsos positivos en ganglios mediastinales por inflamación o granulomas; toda sospecha de N2/N3 debe confirmarse histológicamente mediante EBUS-TBNA.",
                ),
                preg(
                    "Un varón de 68 años fumador intenso ingresa por debilidad generalizada, confusión leve y Na+ sérico de 116 mEq/L, K+ 4.1 mEq/L, osmolaridad plasmática 245 mOsm/kg, osmolaridad urinaria 520 mOsm/kg, sodio urinario 68 mEq/L, TSH y cortisol normales; la radiografía muestra una masa hiliar central izquierda. ¿Qué estirpe tumoral y mecanismo explican este cuadro?",
                    [
                        "Cáncer de pulmón de células pequeñas (CPCP) con síndrome de secreción inapropiada de ADH (SIADH)",
                        "Carcinoma epidermoide con producción de PTHrP",
                        "Adenocarcinoma con secreción de eritropoyetina",
                        "Hamartoma pulmonar con insuficiencia suprarrenal primaria",
                    ],
                    0,
                    "La hiponatremia hipotónica euvolémica con orina inapropiadamente concentrada y natriuresis >30 mEq/L en presencia de masa hiliar central es el sello de SIADH secundario a CPCP.",
                ),
                preg(
                    "Un paciente de 66 años fumador acude por edema facial matutino progresivo, plétora yugular y circulación venosa colateral en tórax de 3 semanas de evolución. Está eupneico en reposo (SpO2 95 %), sin estridor, consciente y hemodinámicamente estable; la TC muestra masa mediastinal derecha que comprime la vena cava superior. ¿Cuál es la conducta inmediata más correcta?",
                    [
                        "Administrar radioterapia torácica de urgencia y dexametasona alta antes de tomar biopsia",
                        "Elevar cabecera, evitar accesos venosos en extremidades superiores y obtener diagnóstico histológico urgente (EBUS/biopsia) antes de iniciar terapia específica",
                        "Iniciar trombólisis sistémica con alteplasa de inmediato",
                        "Indicar traqueostomía preventiva en las primeras 2 horas",
                    ],
                    1,
                    "En un SVCS estable sin estridor ni edema cerebral no es emergencia de radioterapia/stent previo a histología; confirmar si es CPCP, CPCNP o linfoma dirige el tratamiento óptimo.",
                ),
                preg(
                    "Un hombre de 71 años fumador presenta hipercalcemia de 13.4 mg/dL, fosfato bajo, PTH intacta suprimida (<5 pg/mL), 1,25-(OH)2-vitamina D normal-baja y una masa cavitada central en el bronquio principal derecho. ¿Qué estirpe histológica y mediador humoral son los más probables?",
                    [
                        "Carcinoma epidermoide (escamoso) mediado por PTHrP",
                        "Adenocarcinoma mediado por calcitriol",
                        "Tumor carcinoide típico mediado por serotonina",
                        "CPCP mediado por anticuerpos anti-canales de calcio",
                    ],
                    0,
                    "El carcinoma epidermoide pulmonar suele ser central, tiende a cavitarse y es la causa clásica de hipercalcemia humoral maligna mediada por PTHrP con PTH endógena suprimida.",
                ),
                preg(
                    "Una paciente de 60 años con adenocarcinoma pulmonar y derrame pleural maligno derecho sintomático se somete a toracocentesis evacuadora; la radiografía posterior muestra persistencia de cámara hidroneumotórax basal con pleura visceral engrosada y el pulmón no logra reexpandir hacia la pared torácica. ¿Qué manejo definitivo ofrece mejor alivio sintomático ambulatorio?",
                    [
                        "Instilación de talco en suspensión por sonda para intentar pleurodesis química",
                        "Colocación de catéter pleural tunelizado permanente (indwelling)",
                        "Repetir toracocentesis de 2.5 litros cada 48 horas en urgencias",
                        "Prescribir furosemida intravenosa en infusión continua",
                    ],
                    1,
                    "Cuando existe pulmón atrapado que no reexpande, las hojas pleurales no se adosan y la pleurodesis con talco fracasa; el catéter pleural tunelizado permanente es la elección estándar.",
                ),
            ],
            "caso": {
                "titulo": "Masa hiliar, hiponatremia grave y estadificación sin errores en Medicina Interna",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a piso un varón de 64 años fumador de 45 paquetes-año por 3 semanas de astenia, tos con estrías hemáticas, edema facial leve sin estridor y náusea. En urgencias reportan Na+ 118 mEq/L, K+ 4.0 mEq/L, Cr 0.8 mg/dL, osmolaridad plasmática 248 mOsm/kg, osmolaridad urinaria 540 mOsm/kg y Na+ urinario 72 mEq/L. La TC contrastada muestra masa pulmonar de 4.2 cm en lóbulo superior derecho con adenopatía paratraqueal 4R de 2.4 cm que comprime parcialmente la vena cava superior, sin estridor ni cefalea. ¿Qué plan inicial eliges?",
                        "opciones": [
                            {"t": "Solicitar radioterapia urgente inmediata antes de biopsiar y pasar bolo de NaCl 3 % para subir el sodio a 132 mEq/L hoy mismo", "ok": False, "ir": "n1", "fb": "Doble error grave: el SVCS está estable (no irradiar sin histología) y corregir >8 mEq/L en 24 h expone a síndrome de desmielinización osmótica."},
                            {"t": "Manejar el SIADH con corrección controlada (<=6–8 mEq/L/24 h), elevar cabecera y coordinar EBUS-TBNA de la estación 4R y toma de tejido antes de terapias empíricas", "ok": True, "ir": "n2", "fb": "Manejo impecable: proteges al cerebro de una corrección rápida de sodio y obtienes diagnóstico histológico más estadificación mediastinal en un solo procedimiento."},
                            {"t": "Aplicar criterios de Fleischner y citarlo a nueva TC en 6 meses", "ok": False, "ir": "n1", "fb": "Incorrecto: una lesión de 4.2 cm es una masa sintomática con adenopatía mediastinal y SVCS, jamás un nódulo incidental para vigilancia."},
                        ],
                    },
                    "n2": {
                        "texto": "El sodio asciende de forma segura a 124 mEq/L en 24 horas y el paciente está asintomático. La biopsia por EBUS-TBNA de la estación 4R confirma adenocarcinoma pulmonar (TTF-1+, napsina A+, p40-). El PET-TC y la RM cerebral revelan además dos metástasis óseas vertebrales asintomáticas (estadio IVB). El reporte preliminar de inmunohistoquímica indica PD-L1 de 60 %, pero el panel molecular NGS aún está en proceso (resultado en 5 días). ¿Cuál es la conducta oncológica correcta mientras se espera el NGS?",
                        "opciones": [
                            {"t": "Iniciar pembrolizumab en monoterapia hoy mismo porque el PD-L1 es >50 %", "ok": False, "ir": "n2", "fb": "Error frecuente de gran impacto: si resulta portador de mutación EGFR o ALK, iniciar inmunoterapia previa empeora la respuesta y aumenta severamente la neumonitis tóxica al cambiar a TKI."},
                            {"t": "Aguardar el resultado del panel NGS completo (y/o enviar biopsia líquida) antes de elegir entre inhibidor de tirosina cinasa dirigido o quimioinmunoterapia, manteniendo soporte clínico y analgesia", "ok": True, "ir": "n3", "fb": "Decisión de estándar internacional NCCN: en un paciente estable, esperar unos días el panel molecular evita tratamientos subóptimos y toxicidad grave."},
                            {"t": "Referir a lobectomía pulmonar curativa inmediata", "ok": False, "ir": "n2", "fb": "No procede: con metástasis óseas (estadio IVB) la resección quirúrgica pulmonar no es curativa."},
                        ],
                    },
                    "n3": {
                        "texto": "A los 5 días, el panel NGS resulta negativo para alteraciones accionables (EGFR/ALK/ROS1/KRAS/RET/MET wild-type) y se programa inicio de quimioinmunoterapia más cuidados paliativos tempranos. Sin embargo, esa madrugada el paciente presenta expectoración súbita de 180 mL de sangre roja rutilante proveniente de su tumor derecho, con SpO2 87 % y taquicardia de 116 lpm. ¿Qué acción inmediata en la cama del paciente salva su vida mientras llega el equipo intervencionista?",
                        "opciones": [
                            {"t": "Acostarlo en decúbito lateral izquierdo para que descanse sobre el pulmón sano", "ok": False, "ir": "n3", "fb": "Fatal: poner el lado sangrante arriba permite que la sangre inunde por gravedad el pulmón sano izquierdo y cause asfixia."},
                            {"t": "Colocarlo en decúbito lateral DERECHO (lado sangrante hacia abajo), aportar oxígeno alto flujo, asegurar accesos venosos, revertir coagulopatía y activar angio-TC/embolización arterial bronquial o broncoscopía rígida", "ok": True, "ir": "fin", "fb": "Actuación salvavidas perfecta: proteges el pulmón sano izquierdo de la aspiración hemática y diriges la hemostasia definitiva mediante embolización bronquial o broncoscopía rígida."},
                            {"t": "Indicar fisioterapia respiratoria percutoria y drenaje postural en Trendelenburg", "ok": False, "ir": "n3", "fb": "Contraindicado absolutamente en hemoptisis masiva; desaloja el coágulo y empeora el sangrado y la asfixia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con solidez de R2. Evitaste irradiar un SVCS estable sin histología, corregiste un SIADH dentro de límites seguros, respetaste el tiempo del perfil molecular antes de inmunoterapia y aplicaste el decúbito lateral protector ante una hemoptisis masiva.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b2-bronquiectasias-micoticas-mnt",
            "numero": 3,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Bronquiectasias, infecciones micóticas y micobacterias no tuberculosas",
            "subtitulo": "Vórtice vicioso, colonización crónica por Pseudomonas, espectro de aspergilosis pulmonar (ABPA, aspergiloma, API) y enfermedad pulmonar por MNT",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Diagnóstico TCAR y manejo de bronquiectasias no-FQ, erradicación de Pseudomonas, espectro de aspergilosis (ABPA, CCPA/aspergiloma, API) y criterios ATS/IDSA de MNT.",
            "preguntaInicial": "Una mujer de 61 años con tos productiva crónica y tres exacerbaciones respiratorias en el último año muestra bronquiectasias cilíndricas bilaterales con nódulos centrolobulillares en árbol en gemación en lóbulo medio y língula: ¿por qué está prohibido iniciarle azitromicina profiláctica sin solicitar primero cultivos de micobacterias no tuberculosas y qué estudios basales exige toda bronquiectasia?",
            "resumen": {
                "intro": "Las bronquiectasias no fibrosis quística, el espectro de las aspergilosis pulmonares y las micobacterias no tuberculosas (MNT) conforman un triángulo fisiopatológico recurrente en Medicina Interna. El daño estructural irreversible de la vía aérea favorece la colonización persistente por Pseudomonas aeruginosa, Aspergillus fumigatus y el complejo Mycobacterium avium (MAC), perpetuando inflamación y destrucción bronquial. En esta lección dominarás el estudio etiológico de las bronquiectasias, el control de colonización crónica, la diferenciación entre ABPA, aspergiloma y API, y los criterios ATS/IDSA para MNT.",
                "secciones": [
                    {
                        "titulo": "Bronquiectasias no fibrosis quística: fisiopatología, TCAR y estudio etiológico mínimo",
                        "rotulos": [
                            "Vórtice vicioso de Flume",
                            "Criterios diagnósticos en TCAR",
                            "Batería etiológica obligatoria",
                            "Distribución anatómica orientadora",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-bronquiectasias-hongos",
                            "Arquitectura diagnóstica integrada de bronquiectasias, espectro de aspergilosis pulmonar (ABPA, aspergiloma, API) y micobacterias no tuberculosas.",
                        ),
                        "puntos": [
                            "Las bronquiectasias son dilataciones bronquiales irreversibles acompañadas de engrosamiento mural, retención mucosa e infecciones recurrentes. Su patogenia se explica por el 'vórtice vicioso' (Flume), donde cuatro ejes se retroalimentan simultáneamente: alteración del aclaramiento mucociliar, inflamación neutrofílica crónica mediada por elastasa, infección bacteriana persistente y destrucción estructural progresiva de la pared bronquial.",
                            "La TCAR es el estándar de oro y define tres criterios: relación diámetro interno bronquial / arteria pulmonar acompañante >1.0 (signo del anillo de sello), ausencia del afinamiento bronquial progresivo hacia la periferia (vías de tranvía) y visualización de bronquios a <1 cm de la pleura. Se clasifican en cilíndricas, varicosas y quísticas (asociadas a mayor gravedad y Pseudomonas).",
                            "Aunque 30–40 % son idiopáticas o posinfecciosas (secuela frecuente de TB en México), las guías ERS/BTS exigen un paquete etiológico mínimo en TODO paciente nuevo: BH completa, inmunoglobulinas cuantitativas (IgG, IgA, IgM), IgE total más IgE/IgG específicas contra Aspergillus fumigatus (tamizaje de ABPA), espirometría y cultivos seriados de esputo para bacterias y micobacterias (BAAR/MNT).",
                            "La distribución anatómica orienta estudios dirigidos: bronquiectasias centrales sugieren ABPA; lóbulos superiores orientan a fibrosis quística (cloro en sudor/CFTR en jóvenes con sinusitis, insuficiencia pancreática o azoospermia) o secuela tuberculosa; lóbulo medio y língula en mujeres mayores delgadas evocan MAC (Lady Windermere); y sinusitis crónica con situs inversus o infertilidad orientan a discinesia ciliar primaria (Kartagener). Valorar también AR, EII y déficit de alfa-1 antitripsina.",
                        ],
                    },
                    {
                        "titulo": "Manejo integral de bronquiectasias: higiene bronquial, Pseudomonas y macrólidos",
                        "rotulos": [
                            "Fisioterapia respiratoria y mucoactivos",
                            "Erradicación de P. aeruginosa",
                            "Exacerbaciones y antibióticos inhalados",
                            "Macrólidos inmunomoduladores seguros",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b2-bronquiectasias-aspergiloma",
                            "Fisiopatología del vórtice vicioso en bronquiectasias, colonización crónica por Pseudomonas aeruginosa y formación intracavitaria de aspergiloma.",
                        ),
                        "puntos": [
                            "El pilar terapéutico universal es la fisioterapia respiratoria diaria (ciclo activo, drenaje autógeno, dispositivos PEP oscilantes como Flutter o Acapella), ejercicio regular y vacunación (influenza, neumococo, COVID-19, VRS). En esputo viscoso ayuda la solución salina hipertónica nebulizada al 3–7 %; por el contrario, la alfa-dornasa recombinante (DNasa) está CONTRAINDICADA en bronquiectasias no-FQ porque aumenta exacerbaciones y caída del VEF1.",
                            "La colonización crónica por Pseudomonas aeruginosa triplica el riesgo de hospitalización y mortalidad. Ante el PRIMER aislamiento de P. aeruginosa en esputo, las guías ERS recomiendan intentar erradicación formal con ciprofloxacino oral 14 días (o antipseudomónico IV si grave), frecuentemente seguido de un antibiótico inhalado (colistina o tobramicina) hasta por 3 meses, verificando erradicación con nuevos cultivos.",
                            "Las exacerbaciones agudas (empeoramiento de esputo, tos, disnea o hemoptisis >=48 h) se tratan durante 14 días guiadas por el cultivo previo (amoxicilina-clavulanato o doxiciclina en H. influenzae; ciprofloxacino o betalactámico antipseudomónico IV en P. aeruginosa). En pacientes con >=3 exacerbaciones/año y colonización crónica por Pseudomonas se indican antibióticos inhalados a largo plazo (colistina, tobramicina o aztreonam).",
                            "En pacientes sin Pseudomonas con >=3 exacerbaciones anuales (o si fracasan inhalados en colonizados), los macrólidos inmunomoduladores crónicos (azitromicina 250–500 mg 3 veces/semana) reducen casi 50 % las exacerbaciones (EMBRACE, BAT). Antes de iniciar azitromicina crónica son OBLIGATORIOS tres candados: cultivos seriados negativos para MNT (evitar resistencia irreversible), ECG basal con QTc normal y evaluación auditiva/hepática.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 66 años con bronquiectasias no-FQ y 4 exacerbaciones/año (sin Pseudomonas) recibe propuesta de alfa-dornasa nebulizada y azitromicina 500 mg 3 veces/semana hoy mismo. ¿Qué dos correcciones críticas debes hacer?",
                            "respuesta": "Suspender la alfa-dornasa por estar contraindicada en bronquiectasias no-FQ (preferir fisioterapia + salina hipertónica), y diferir azitromicina hasta confirmar cultivos seriados negativos para MNT y un ECG basal con QTc normal.",
                        },
                    },
                    {
                        "titulo": "Aspergilosis broncopulmonar alérgica (ABPA): criterios ISHAM 2024 y manejo",
                        "rotulos": [
                            "Hipereactividad Th2 y huésped clásico",
                            "Criterios diagnósticos ISHAM 2024",
                            "Bronquiectasias centrales y moco hiperdenso",
                            "Prednisona, itraconazol y biológicos",
                        ],
                        "puntos": [
                            "La aspergilosis broncopulmonar alérgica (ABPA) no es una infección invasiva, sino una hipersensibilidad compleja Th2 (IgE/IgG) contra Aspergillus fumigatus que coloniza el moco viscoso en asma de difícil control o fibrosis quística. El diagnóstico temprano frena la destrucción bronquial hacia bronquiectasias centrales irreversibles y fibrosis.",
                            "Los criterios ISHAM 2024 exigen condición predisponente (asma o FQ), DOS criterios obligatorios —sensibilización a A. fumigatus (IgE específica >0.35 kUA/L o prueba cutánea positiva) Y una IgE sérica total >=500 UI/mL— más al menos DOS de tres adicionales: IgG anti-Aspergillus elevada, eosinofilia periférica >=500/µL o hallazgos radiológicos compatibles en TCAR.",
                            "En la TCAR destacan bronquiectasias centrales en lóbulos superiores, infiltrados fugaces e impactación mucoide en 'dedo de guante'. El signo casi patognomónico (~100 % especificidad) es la impactación mucoide hiperdensa (HAM), donde el moco intrabronquial supera la densidad tomográfica del músculo paravertebral por depósito de sales de calcio y metales.",
                            "Según ISHAM 2024, la primera línea en ABPA aguda es monoterapia por 4 meses con prednisona oral (0.5 mg/kg/día en descenso gradual) O itraconazol (200 mg c/12 h, vigilando niveles y evitando interacción CYP3A4 con budesonida/fluticasona inhaladas por riesgo de Cushing iatrogénico). La respuesta se evalúa con clínica, imagen y descenso de IgE total >=20–35 % a las 8 semanas; en recaídas se combina azol y se valoran biológicos (dupilumab, mepolizumab, omalizumab).",
                        ],
                    },
                    {
                        "titulo": "Aspergilosis pulmonar crónica (aspergiloma y CCPA) y manejo de la hemoptisis",
                        "rotulos": [
                            "Aspergiloma simple vs CCPA",
                            "Signo de la media luna aérea",
                            "IgG anti-Aspergillus y cultivos",
                            "Embolización, cirugía y azoles prolongados",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-bronquiectasias-hongos",
                            "Espectro clínico-radiológico de la aspergilosis pulmonar según el estado inmunológico: de la hipersensibilidad (ABPA) a la cavidad crónica (CCPA) y la angioinvasión (API).",
                        ),
                        "puntos": [
                            "La aspergilosis pulmonar crónica (APC) afecta a pacientes inmunocompetentes con cavidades previas (cavernas residuales de TB, sarcoidosis estadio IV, bullas). Incluye el aspergiloma simple (bola fúngica intracavitaria estable y asintomática) y la aspergilosis pulmonar cavitaria crónica (CCPA), caracterizada por cavidades de pared gruesa, engrosamiento pleural, pérdida ponderal, tos crónica y hemoptisis >=3 meses.",
                            "El sello tomográfico del aspergiloma es una masa intracavitaria redondeada separada de la pared por un borde radiolúcido semicircular: el signo de la media luna aérea (signo de Monod). Al comparar cortes en supino y prono, el aspergiloma se desplaza por gravedad dentro de la caverna, diferenciándose de una neoplasia cavitada o un coágulo adherido.",
                            "La prueba más sensible (>90 %) para confirmar CCPA y aspergiloma es la IgG sérica específica contra Aspergillus fumigatus, pues los cultivos de esputo son negativos en >50 % y el galactomanano sérico suele ser negativo. Ante toda caverna progresiva debe excluirse siempre tuberculosis activa (GeneXpert/cultivos), cáncer pulmonar y MNT.",
                            "El aspergiloma simple asintomático y estable solo requiere vigilancia sin antifúngicos. Ante hemoptisis recurrente o significativa, la resección quirúrgica es curativa si hay reserva pulmonar adecuada, mientras que la embolización arterial bronquial controla de urgencia el sangrado activo o a pacientes inoperables. En la CCPA sintomática o progresiva se administra itraconazol o voriconazol oral >=6 meses.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 57 años con secuela cavitaria de TB presenta tos, pérdida de 6 kg y hemoptisis leve de 5 meses; la TC muestra caverna de pared gruesa con masa móvil y media luna aérea (GeneXpert MTB negativo). ¿Qué prueba serológica confirma el diagnóstico y cuál es el manejo?",
                            "respuesta": "La IgG sérica específica contra Aspergillus fumigatus (>90 % sensibilidad) confirma CCPA con aspergiloma. Requiere itraconazol o voriconazol oral >=6 meses, valoración quirúrgica si es candidato y embolización arterial bronquial ante hemoptisis moderada-grave.",
                        },
                    },
                    {
                        "titulo": "Aspergilosis pulmonar invasiva (API): huésped vulnerable, galactomanano y terapia dirigida",
                        "rotulos": [
                            "Factores de riesgo clásicos y en UCI",
                            "Signo del halo y criterios EORTC/MSGERC",
                            "Galactomanano y beta-D-glucano",
                            "Voriconazol, isavuconazol y posaconazol",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b2-bronquiectasias-aspergiloma",
                            "Diagnóstico precoz de la aspergilosis invasiva: invasión angioinvasiva, biomarcadores fúngicos en suero/LBA y antifúngicos triazólicos de primera línea.",
                        ),
                        "puntos": [
                            "La aspergilosis pulmonar invasiva (API) es la manifestación más letal del espectro de Aspergillus y ocurre por invasión directa de las hifas en parénquima y vasos pulmonares (angioinvasión con trombosis e infarto hemorrágico). Los huéspedes clásicos presentan neutropenia profunda y prolongada (<500/µL por >10 días en leucemia aguda), trasplante alogénico hematopoyético o de órgano sólido, o esteroides prolongados; además ha crecido marcadamente en pacientes no neutropénicos graves en UCI: EPOC severo tratado con esteroides, cirrosis descompensada y coinfecciones graves tras influenza (IAPA) o COVID-19 (CAPA).",
                            "En el paciente neutropénico febril refractario a antibióticos de amplio espectro, el signo tomográfico precoz de mayor valor es el 'signo del halo' (nódulo parenquimatoso rodeado de vidrio deslustrado por hemorragia perilesional angioinvasiva), que durante la recuperación de neutrófilos evoluciona hacia cavitación y signo de la media luna aérea. En huéspedes no neutropénicos predominan consolidaciones parcheadas inespecíficas, nódulos centrolobulillares o traqueobronquitis ulcerativa.",
                            "Dado que la biopsia suele estar contraindicada por trombocitopenia e hipoxemia, los criterios EORTC/MSGERC definen API probable combinando factor de huésped + imagen compatible + evidencia micológica: detección del antígeno galactomanano en lavado broncoalveolar (sensibilidad y especificidad >85 %, punto de corte índice >=1.0) o en suero (más sensible en neutropénicos que en no neutropénicos), PCR específica o cultivo en LBA. El 1,3-beta-D-glucano sérico es panfúngico (positivo en Candida, Pneumocystis y Aspergillus, negativo en Mucorales y Cryptococcus) y sirve como apoyo complementario.",
                            "La terapia antifúngica de primera línea (IDSA/ECIL) es voriconazol o isavuconazol (o posaconazol) iniciado precozmente ante sospecha fundada durante al menos 6–12 semanas según recuperación inmune. Voriconazol exige monitorización de niveles séricos valle (meta 1–5.5 mcg/mL), vigilar interacciones CYP450, fotopsias visuales transitorias, hepatotoxicidad y prolongación del QTc; isavuconazol ofrece eficacia equivalente con menor hepatotoxicidad, menos interacciones y discreto acortamiento del QTc. Ante sospecha de mucormicosis (intrínsecamente resistente a voriconazol), emplear anfotericina B liposomal o isavuconazol.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente neutropénico febril de 15 días con leucemia mieloide aguda presenta nódulos pulmonares con signo del halo en TCAR y galactomanano en LBA de 2.6, además de QTc basal de 490 ms e interacción con ciclosporina. ¿Por qué isavuconazol es una alternativa de primera línea particularmente ventajosa frente a voriconazol?",
                            "respuesta": "Porque isavuconazol ofrece eficacia equivalente a voriconazol en API con significativamente menos interacciones CYP450, menor hepatotoxicidad, ausencia de prolongación del QTc (incluso lo acorta ligeramente) y actividad adicional frente a Mucorales.",
                        },
                    },
                    {
                        "titulo": "Micobacterias no tuberculosas (MNT): criterios ATS/ERS/IDSA 2020 y manejo de MAC y M. abscessus",
                        "rotulos": [
                            "Fenotipos fibrocavitario y nodular",
                            "Criterios diagnósticos ATS/IDSA 2020",
                            "Esquemas en complejo M. avium (MAC)",
                            "M. abscessus y riesgo de resistencia",
                        ],
                        "puntos": [
                            "Las micobacterias no tuberculosas (MNT) son gérmenes ambientales de agua y suelo (no contagiosos habitualmente entre personas) en ascenso en bronquiectasias y EPOC. El complejo Mycobacterium avium (MAC) predomina en dos fenotipos: fibrocavitario en varones fumadores con EPOC/cavernas (progresivo) y nodular-bronquiectásico en mujeres mayores delgadas en lóbulo medio y língula (Lady Windermere).",
                            "Porque un aislamiento aislado puede ser contaminación, las guías ATS/ERS/ESCMID/IDSA 2020 exigen cumplir simultáneamente tres criterios: CLÍNICO (síntomas excluyendo otras causas), RADIOLÓGICO (nódulos/cavernas o bronquiectasias multifocales con nódulos en TCAR) y MICROBIOLÓGICO (>=2 esputos separados positivos de la misma especie, O 1 LBA/cepillado positivo, O biopsia granulomatosa con cultivo/PCR).",
                            "Mientras un MAC nodular leve estable puede vigilarse con fisioterapia, el patrón fibrocavitario o progresivo exige terapia triple inmediata: azitromicina (preferida sobre claritromicina) + etambutol (vigilar neuritis óptica) + rifampicina, tres veces por semana en enfermedad nodular no cavitaria o DIARIA (± amikacina inicial) en forma fibrocavitaria, continuando hasta completar 12 meses consecutivos de cultivos negativos.",
                            "Mycobacterium abscessus (crecimiento rápido) suele portar un gen erm(41) funcional que provoca resistencia inducible a macrólidos tras pocos días de exposición; exige identificación de subespecie, susceptibilidad a 14 días y regímenes combinados parenterales/orales especializados (amikacina, imipenem/cefoxitina, tigeciclina, clofazimina, linezolid). Regla absoluta: JAMAÍS usar monoterapia con macrólido ni fluoroquinolona ante MNT.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diferenciación diagnóstica y terapéutica del espectro de aspergilosis y MNT",
                    "columnas": ["Entidad", "Huésped y TCAR característica", "Prueba diagnóstica clave", "Tratamiento de primera línea"],
                    "filas": [
                        ["ABPA (ISHAM 2024)", "Asma/FQ; bronquiectasias centrales y moco hiperdenso (HAM)", "IgE específica A. fumigatus + IgE total >=500 UI/mL + IgG/eosinófilos", "Prednisona oral O itraconazol × 4 meses (vigilar caída IgE >=20–35 %)"],
                        ["Aspergiloma / CCPA", "Inmunocompetente con caverna previa (TB); media luna aérea móvil", "IgG sérica específica contra Aspergillus (>90 % sensibilidad)", "Asintomático: vigilar; hemoptisis: embolización/cirugía; CCPA: itraconazol/voriconazol >=6 m"],
                        ["Aspergilosis invasiva (API)", "Neutropenia, trasplante, UCI/EPOC grave; signo del halo", "Galactomanano en LBA (>=1.0) o suero + PCR/cultivo LBA", "Voriconazol o isavuconazol (anfotericina B liposomal si duda de Mucor)"],
                        ["MAC pulmonar (MNT)", "Bronquiectasias lóbulo medio/língula o cavernas en EPOC", ">=2 esputos positivos o 1 LBA + clínica + TCAR (ATS/IDSA 2020)", "Azitromicina + etambutol + rifampicina (3×/sem nodular; diario si cavitario) hasta 12 m cultivo (-)"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar azitromicina profiláctica crónica en monoterapia en un paciente con bronquiectasias sin haber descartado previamente MNT con cultivos seriados (induce resistencia irreversible a macrólidos).",
                    "Prescribir alfa-dornasa recombinante (DNasa) nebulizada en bronquiectasias no fibrosis quística (demostrado aumento de exacerbaciones y caída de VEF1).",
                    "Combinar itraconazol oral con budesonida o fluticasona inhaladas sin ajustar el corticoide inhalado (inhibición potente de CYP3A4 que induce síndrome de Cushing y supresión suprarrenal grave).",
                    "Tratar con voriconazol en monoterapia a un paciente neutropénico o cetoacidótico con sospecha de mucormicosis (Mucorales son intrínsecamente resistentes a voriconazol).",
                ],
                "perlas": [
                    "La relación bronquio/arteria >1 (signo del anillo de sello) y la ausencia de afinamiento bronquial periférico en TCAR establecen el diagnóstico de bronquiectasias.",
                    "Ante el primer aislamiento de Pseudomonas aeruginosa en bronquiectasias se debe intentar erradicación formal (ciprofloxacino 14 días ± antibiótico inhalado) por su fuerte impacto en mortalidad.",
                    "La impactación mucoide hiperdensa (más densa que el músculo paravertebral) en TCAR es prácticamente patognomónica de ABPA.",
                    "La IgG específica contra Aspergillus diagnostica la forma crónica/aspergiloma, mientras que el galactomanano en LBA/suero diagnostica la forma invasiva (API).",
                    "Un solo esputo positivo para MAC no confirma enfermedad por MNT: se exigen >=2 esputos separados o 1 LBA positivo junto con clínica y TCAR compatibles, y el esquema se mantiene hasta 12 meses de negativización del cultivo.",
                    "En M. abscessus el gen erm(41) funcional induce resistencia a macrólidos tras exposición (detectable solo al día 14), por lo que jamás debe tratarse empíricamente con macrólido solo.",
                ],
            },
            "guion": {
                "entrada": "En la tercera clase de Neumología R2 exploraremos el complejo cruce entre bronquiectasias estructurales, el espectro completo de las aspergilosis pulmonares y las micobacterias no tuberculosas: patologías donde un antibiótico mal elegido puede inducir resistencia permanente y donde la inmunidad del huésped dicta por completo el cuadro clínico.",
                "puentes": [
                    "Empecemos por las bronquiectasias no fibrosis quística: el vórtice vicioso, los criterios tomográficos en anillo de sello y la batería etiológica mínima que nunca debes omitir.",
                    "Ahora pasemos al manejo práctico diario: higiene bronquial, erradicación temprana de Pseudomonas aeruginosa y los tres candados obligatorios antes de prescribir macrólidos crónicos.",
                    "A continuación revisaremos la aspergilosis broncopulmonar alérgica bajo los criterios actualizados ISHAM 2024, el moco hiperdenso y la elección entre prednisona e itraconazol.",
                    "Contrastaremos luego la aspergilosis pulmonar crónica y el aspergiloma: cómo distinguir la media luna aérea, la utilidad de la IgG específica y cuándo embolizar u operar.",
                    "Entraremos después en la urgencia micológica del inmunocomprometido y de UCI: aspergilosis pulmonar invasiva, signo del halo, galactomanano y triazoles de primera línea.",
                    "Cerraremos dominando los criterios diagnósticos ATS/IDSA 2020 y los esquemas combinados para el complejo Mycobacterium avium y Mycobacterium abscessus.",
                ],
                "cierre": "Graba estas tres reglas de oro de la infección broncopulmonar compleja: busca siempre la etiología y descarta MNT antes de iniciar azitromicina profiláctica; reconoce qué polo de la aspergilosis enfrentas (alérgico, cavitario crónico o angioinvasivo); y jamás trates una MNT con monoterapia.",
            },
            "guias": [
                {"nombre": "ERS Guidelines for the Management of Adult Bronchiectasis (Polverino E et al., Eur Respir J)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28889110/"},
                {"nombre": "Revised ISHAM-ABPA Working Group Clinical Practice Guidelines for Diagnosing, Classifying and Treating Allergic Bronchopulmonary Aspergillosis (Agarwal R et al., Eur Respir J)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38423624/"},
                {"nombre": "IDSA Practice Guidelines for the Diagnosis and Management of Aspergillosis (Patterson TF et al., Clin Infect Dis)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27365388/"},
                {"nombre": "ATS/ERS/ESCMID/IDSA Clinical Practice Guideline: Treatment of Nontuberculous Mycobacterial Pulmonary Disease (Daley CL et al., Clin Infect Dis)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32628747/"},
            ],
            "tarjetas": [
                card("¿Qué hallazgos en TCAR definen bronquiectasias y qué estudios constituyen la batería etiológica mínima recomendada?", "TCAR: relación bronquio/arteria >1 (anillo de sello), falta de afinamiento periférico y bronquios <1 cm de la pleura. Estudio mínimo: BH, IgG/IgA/IgM, IgE total + específica Aspergillus, espirometría y cultivos (bacterias + MNT)."),
                card("¿Por qué está contraindicada la alfa-dornasa recombinante (DNasa) en bronquiectasias no debidas a fibrosis quística?", "Porque en ensayos aleatorizados empeoró la tasa de exacerbaciones y aceleró la caída del VEF1 en bronquiectasias no-FQ; su uso se restringe a fibrosis quística."),
                card("¿Qué tres verificaciones de seguridad son obligatorias ANTES de iniciar azitromicina profiláctica a largo plazo en bronquiectasias?", "1) Cultivos seriados de esputo negativos para MNT (evitar resistencia irreversible), 2) ECG basal con QTc normal (<450–470 ms) y 3) evaluación basal de audición y pruebas hepáticas."),
                card("¿Cuál es la conducta recomendada ante el primer aislamiento de Pseudomonas aeruginosa en un paciente con bronquiectasias?", "Intentar un esquema formal de erradicación (ciprofloxacino oral 14 días o antipseudomónico IV si grave, frecuentemente seguido de antibiótico inhalado hasta 3 meses) porque la colonización crónica triplica la mortalidad."),
                card("Según los criterios ISHAM 2024, ¿qué dos criterios inmunológicos son obligatorios para diagnosticar ABPA en un paciente con asma o FQ?", "Sensibilización a Aspergillus fumigatus (IgE específica >0.35 kUA/L o prueba cutánea positiva) Y concentración sérica de IgE total >=500 UI/mL, más >=2 criterios adicionales (IgG específica, eosinófilos >=500 o TCAR compatible)."),
                card("¿Qué signo tomográfico es prácticamente patognomónico de ABPA y cómo se monitoriza la respuesta al tratamiento?", "La impactación mucoide hiperdensa (moco intrabronquial más denso que el músculo paravertebral) junto a bronquiectasias centrales; la respuesta se monitoriza por clínica, imagen y descenso de IgE total >=20–35 % a las 8 semanas."),
                card("¿Qué interacción medicamentosa peligrosa ocurre al prescribir itraconazol oral en un asmático con ABPA que usa budesonida o fluticasona inhaladas?", "Itraconazol inhibe potentemente el CYP3A4 y bloquea el metabolismo de budesonida y fluticasona inhaladas, pudiendo precipitar síndrome de Cushing iatrogénico y supresión suprarrenal severa."),
                card("¿Qué prueba diagnóstica tiene mayor sensibilidad (>90 %) para confirmar aspergilosis pulmonar crónica (CCPA) o aspergiloma?", "La detección sérica de anticuerpos IgG específicos contra Aspergillus fumigatus, ya que los cultivos de esputo son negativos en >50 % y el galactomanano sérico suele ser negativo."),
                card("¿Cómo se distingue en TCAR el signo del halo (API) del signo de la media luna aérea móvil (aspergiloma)?", "El signo del halo es un nódulo rodeado de vidrio deslustrado por hemorragia angioinvasiva precoz en neutropenia (API); la media luna aérea es un borde de aire rodeando una bola fúngica móvil dentro de una caverna preexistente (aspergiloma)."),
                card("¿Cuáles son los antifúngicos triazólicos de primera línea en aspergilosis pulmonar invasiva y qué ventaja distintiva ofrece isavuconazol sobre voriconazol?", "Voriconazol o isavuconazol (o posaconazol). Isavuconazol ofrece igual eficacia con menos hepatotoxicidad, menos fotopsias/interacciones CYP, sin necesidad rutinaria de niveles y con cobertura adicional frente a Mucorales."),
                card("¿Qué tres dominios simultáneos exigen las guías ATS/ERS/IDSA 2020 para diagnosticar enfermedad pulmonar por micobacterias no tuberculosas (MNT)?", "Clínico (síntomas + exclusión de otros diagnósticos), radiológico (nódulos/cavernas o bronquiectasias con nódulos en TCAR) y microbiológico (>=2 esputos separados positivos o 1 LBA positivo o biopsia compatible con cultivo/PCR)."),
                card("¿Cuál es el esquema antibiótico estándar para enfermedad pulmonar por MAC sensible a macrólidos y cuánto tiempo debe mantenerse?", "Azitromicina + etambutol + rifampicina (3 veces/semana en forma nodular-bronquiectásica no cavitaria; diario ± amikacina en forma fibrocavitaria/grave), mantenido hasta completar 12 meses consecutivos de cultivos negativos."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 64 años con bronquiectasias no fibrosis quística presenta 4 exacerbaciones en el último año con cultivos repetidos positivos únicamente para Haemophilus influenzae; ya realiza fisioterapia respiratoria diaria correcta. Antes de iniciar azitromicina 500 mg tres veces por semana, ¿qué estudio es IMPRESCINDIBLE obtener?",
                    [
                        "Niveles séricos de enzima convertidora de angiotensina",
                        "Cultivos seriados de esputo para micobacterias no tuberculosas (BAAR/MNT) y un ECG basal para medir QTc",
                        "Biopsia pulmonar quirúrgica",
                        "Galactomanano sérico diario durante una semana",
                    ],
                    1,
                    "Iniciar macrólido en monoterapia ante una MNT oculta genera resistencia irreversible a macrólidos (peor pronóstico); además debe verificarse QTc basal para evitar torsades de pointes.",
                ),
                preg(
                    "Un varón de 52 años con asma mal controlada de 15 años de evolución presenta exacerbaciones frecuentes con expectoración de tapones mucosos marrones. Su BH muestra 820 eosinófilos/µL, IgE total de 1,450 UI/mL, IgE específica positiva para A. fumigatus, IgG anti-Aspergillus positiva y TCAR con bronquiectasias centrales e impactación mucoide hiperdensa. ¿Cuál es el diagnóstico y tratamiento de primera línea según ISHAM 2024?",
                    [
                        "Aspergilosis pulmonar invasiva; anfotericina B liposomal IV por 6 semanas",
                        "Aspergiloma simple; vigilancia sin fármacos",
                        "Aspergilosis broncopulmonar alérgica (ABPA); prednisona oral en descenso O itraconazol oral durante 4 meses",
                        "Tuberculosis pulmonar miliar; RIPE por 6 meses",
                    ],
                    2,
                    "Cumple criterios ISHAM 2024 (asma + sensibilización a Aspergillus + IgE total >=500 + eosinofilia/IgG/moco hiperdenso); la primera línea es monoterapia por 4 meses con prednisona o itraconazol.",
                ),
                preg(
                    "Una mujer de 69 años delgada, no fumadora, con tos productiva de 18 meses presenta en TCAR bronquiectasias en lóbulo medio y língula con múltiples micronódulos en árbol en gemación sin cavernas; dos muestras separadas de esputo crecieron Mycobacterium avium sensible a macrólidos. ¿Qué esquema antibiótico corresponde si se decide iniciar tratamiento?",
                    [
                        "Azitromicina 500 mg diarios como monoterapia durante 6 meses",
                        "Isoniazida + pirazinamida por 4 meses",
                        "Azitromicina + etambutol + rifampicina tres veces por semana hasta completar 12 meses consecutivos de cultivos negativos",
                        "Ciprofloxacino oral 14 días y suspender",
                    ],
                    2,
                    "El MAC nodular-bronquiectásico no cavitario sensible a macrólidos se trata con terapia triple (azitromicina + etambutol + rifampicina) 3 veces/semana hasta lograr 12 meses de cultivos negativos; nunca monoterapia.",
                ),
                preg(
                    "Un paciente de 48 años con leucemia mieloide aguda en neutropenia profunda de 14 días (<100 neutrófilos/µL) persiste con fiebre de 38.8 °C pese a meropenem y vancomicina por 5 días, además de dolor pleurítico. La TCAR muestra dos nódulos pulmonares periféricos rodeados por un halo de vidrio deslustrado y el galactomanano en LBA resulta en índice 2.8. ¿Cuál es la terapia antifúngica de primera línea?",
                    [
                        "Fluconazol intravenoso 400 mg diarios",
                        "Voriconazol o isavuconazol",
                        "Caspofungina en monoterapia como primera opción universal",
                        "Nistatina oral suspendida",
                    ],
                    1,
                    "Se trata de aspergilosis pulmonar invasiva probable (neutropenia + signo del halo + galactomanano LBA alto); voriconazol o isavuconazol son primera línea (fluconazol carece de actividad frente a Aspergillus).",
                ),
                preg(
                    "Un hombre de 58 años con antecedente de tuberculosis pulmonar hace 10 años acude por un hallazgo incidental en TC de una caverna residual estable en el lóbulo superior izquierdo que contiene una masa redondeada móvil con signo de la media luna aérea. Está completamente asintomático, sin hemoptisis ni pérdida de peso, y su caverna no ha cambiado en 2 años. ¿Cuál es la conducta más adecuada?",
                    [
                        "Vigilancia clínica y radiológica periódica sin cirugía ni antifúngicos sistémicos",
                        "Iniciar voriconazol IV inmediato por 12 meses",
                        "Realizar embolización arterial bronquial profiláctica urgente",
                        "Indicar prednisona 40 mg/día por 4 meses",
                    ],
                    0,
                    "Un aspergiloma simple estrictamente asintomático y radiológicamente estable no requiere resección ni antifúngicos; los esteroides están contraindicados por riesgo de progresión invasiva.",
                ),
                preg(
                    "Un paciente de 62 años con bronquiectasias posinfecciosas presenta por PRIMERA VEZ en su historia un cultivo de esputo positivo para Pseudomonas aeruginosa sensible a quinolonas y betalactámicos, con discreto incremento del esputo. ¿Cuál es la estrategia recomendada por las guías ERS?",
                    [
                        "Observar sin antibióticos porque Pseudomonas siempre es un comensal benigno",
                        "Intentar un esquema de erradicación con ciprofloxacino oral durante 14 días (seguido frecuentemente de antibiótico inhalado) y repetir cultivos",
                        "Iniciar alfa-dornasa nebulizada diaria",
                        "Iniciar prednisona oral crónica para reducir la inflamación bronquial",
                    ],
                    1,
                    "La colonización crónica por P. aeruginosa triplica la mortalidad en bronquiectasias; ante el primer aislamiento se recomienda erradicación temprana formal.",
                ),
                preg(
                    "En un paciente con enfermedad pulmonar por Mycobacterium abscessus, ¿por qué frecuentemente fracasan los esquemas basados en claritromicina pese a que la susceptibilidad inicial a las 72 horas aparenta sensibilidad?",
                    [
                        "Porque M. abscessus carece de pared celular",
                        "Porque la presencia de un gen erm(41) funcional confiere resistencia inducible a macrólidos tras exposición (detectable solo incubando hasta el día 14)",
                        "Porque la claritromicina no penetra en el tejido pulmonar",
                        "Porque M. abscessus es un hongo filamentoso dimórfico",
                    ],
                    1,
                    "Muchas cepas de M. abscessus subsp. abscessus poseen el gen erm(41) funcional que induce resistencia a macrólidos tras exposición, exigiendo lectura prolongada (14 días) y secuenciación de subespecie.",
                ),
                preg(
                    "Un paciente de 55 años tratado con voriconazol oral por aspergilosis pulmonar invasiva refiere visión borrosa con destellos coloreados transitorios tras las tomas y en el laboratorio de control presenta elevación de ALT 4 veces el límite superior y QTc de 505 ms. ¿Qué acción clínica es prioritaria?",
                    [
                        "Duplicar la dosis de voriconazol porque la toxicidad visual indica eficacia óptima",
                        "Medir niveles valle de voriconazol, revisar interacciones CYP450/electrolitos y valorar ajuste o cambio a isavuconazol",
                        "Cambiar inmediatamente a fluconazol oral",
                        "Suspender todo antifúngico definitivamente tras solo 10 días de tratamiento",
                    ],
                    1,
                    "Voriconazol tiene farmacocinética no lineal con toxicidad neurológica/visual, hepática y prolongación de QTc ligada a niveles elevados; medir niveles valle y considerar cambio a isavuconazol resuelve la toxicidad manteniendo cobertura.",
                ),
            ],
            "caso": {
                "titulo": "Bronquiectasias con esputo purulento, moco hiperdenso y trampa de macrólidos",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude a consulta de Neumología/MI una mujer de 56 años con asma de inicio adulto mal controlada pese a budesonida/formoterol dosis altas, tos productiva diaria con tapones mucosos pardos y 3 ciclos de antibiótico en el último año. Su TCAR muestra bronquiectasias centrales en lóbulos superiores con tapones mucosos hiperdensos y nódulos centrolobulillares periféricos. ¿Qué paquete diagnóstico inicial es más rentable y seguro?",
                        "opciones": [
                            {"t": "Iniciar azitromicina 500 mg lunes-miércoles-viernes de inmediato y dar alfa-dornasa nebulizada", "ok": False, "ir": "n1", "fb": "Error doble: nunca inicies azitromicina sin descartar MNT y la alfa-dornasa está contraindicada en bronquiectasias no-FQ."},
                            {"t": "Solicitar BH (eosinófilos), inmunoglobulinas (IgG/IgA/IgM), IgE total, IgE e IgG específicas para A. fumigatus, y cultivos seriados de esputo para bacterias y MNT", "ok": True, "ir": "n2", "fb": "Excelente paquete diagnóstico ERS + ISHAM: investiga simultáneamente ABPA (sospecha principal por asma + moco hiperdenso), inmunodeficiencia y colonización por bacterias/MNT."},
                            {"t": "Solicitar únicamente radiografía de tórax y cambiar a teofilina oral", "ok": False, "ir": "n1", "fb": "Insuficiente: deja sin diagnóstico la etiología de las bronquiectasias y permite la progresión destructiva de la vía aérea."},
                        ],
                    },
                    "n2": {
                        "texto": "Los resultados muestran eosinófilos de 760/µL, IgG/IgA/IgM normales, IgE total de 1,620 UI/mL, IgE específica de A. fumigatus muy positiva e IgG anti-Aspergillus elevada. Los cultivos de esputo para bacterias y los tres cultivos seriados para MNT resultaron negativos. La paciente sigue usando budesonida/formoterol inhalado en dosis altas. ¿Qué tratamiento de primera línea ISHAM 2024 y precaución farmacológica eliges?",
                        "opciones": [
                            {"t": "Diagnosticar ABPA e iniciar prednisona oral 0.5 mg/kg/día en descenso gradual durante 4 meses (o itraconazol cambiando/ajustando el esteroide inhalado para evitar Cushing por inhibición CYP3A4), monitorizando descenso de IgE total a las 8 semanas", "ok": True, "ir": "n3", "fb": "Manejo sobresaliente: aplicas criterios ISHAM 2024, eliges terapia de primera línea y anticipas la grave interacción CYP3A4 entre itraconazol y budesonida inhalada."},
                            {"t": "Iniciar voriconazol intravenoso por 12 semanas por tratarse de aspergilosis invasiva", "ok": False, "ir": "n2", "fb": "Confusión de polos: la paciente es inmunocompetente asmática con ABPA (hipersensibilidad), no tiene aspergilosis pulmonar invasiva."},
                            {"t": "Agregar itraconazol 200 mg c/12 h manteniendo dosis máximas de budesonida inhalada sin vigilancia", "ok": False, "ir": "n2", "fb": "Riesgo alto de síndrome de Cushing iatrogénico y supresión del eje HPA por bloqueo potente del CYP3A4 sobre budesonida."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras completar 4 meses de tratamiento la ABPA entra en remisión (IgE total descendió 45 % y mejoró el asma). Sin embargo, 8 meses después acude con aumento de esputo verdoso y su cultivo de esputo reporta POR PRIMERA VEZ Pseudomonas aeruginosa multisensible (BAAR/MNT nuevamente negativos). ¿Cuál es la conducta de mayor impacto en su pronóstico a largo plazo?",
                        "opciones": [
                            {"t": "No dar antibiótico porque ya está estable del asma y solo observar", "ok": False, "ir": "n3", "fb": "Error pronóstico: permitir que P. aeruginosa establezca colonización crónica triplica hospitalizaciones y mortalidad en bronquiectasias."},
                            {"t": "Indicar esquema de erradicación formal con ciprofloxacino oral por 14 días (valorando antibiótico inhalado posterior), reforzar fisioterapia respiratoria diaria y confirmar erradicación con nuevo cultivo", "ok": True, "ir": "fin", "fb": "Decisión de experto: actúas en la ventana única de erradicación del primer aislamiento de Pseudomonas y mantienes el pilar de higiene bronquial."},
                            {"t": "Reiniciar pulsos de metilprednisolona intravenosa por sospecha de recaída de ABPA sin tratar la bacteria", "ok": False, "ir": "n3", "fb": "Peligroso: inmunosuprimir ante una infección bacteriana nueva por Pseudomonas sin antibiótico agrava la infección."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor clínico de R2. Evitaste la trampa de los macrólidos sin cultivos de MNT, diagnosticaste y trataste una ABPA con criterios ISHAM 2024 cuidando interacciones CYP3A4, y aprovechaste la ventana de erradicación ante el primer aislamiento de Pseudomonas aeruginosa.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b2-trastornos-sueno-saos",
            "numero": 4,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Trastornos respiratorios del sueño",
            "subtitulo": "Apnea obstructiva del sueño (SAOS), escalas de tamizaje, interpretación de polisomnografía, CPAP, síndrome de hipoventilación por obesidad (SHO) y apnea central",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Fisiopatología cardiovascular del SAOS, STOP-BANG y Epworth, interpretación de polisomnografía vs HSAT, terapia CPAP/tirzepatida, criterios de SHO y apnea central.",
            "preguntaInicial": "Un paciente de 54 años con IMC de 41 kg/m², hipertensión arterial resistente a tres fármacos, ronquido intenso y somnolencia diurna presenta un bicarbonato venoso de 31 mEq/L en consulta externa: ¿por qué una poligrafía domiciliaria (HSAT) sería insuficiente en este caso y qué gasometría debes solicitar para descartar síndrome de hipoventilación por obesidad?",
            "resumen": {
                "intro": "Los trastornos respiratorios del sueño constituyen una pandemia silenciosa con fuerte impacto cardiovascular, metabólico y de accidentabilidad en Medicina Interna. La apnea obstructiva del sueño (SAOS) y el síndrome de hipoventilación por obesidad (SHO) son causas secundarias tratables de hipertensión resistente, fibrilación auricular recurrente, hipertensión pulmonar e insuficiencia respiratoria hipercápnica. En esta clase integrarás el tamizaje clínico, la interpretación básica de la polisomnografía, la optimización del CPAP, el diagnóstico precoz del SHO y el manejo de la apnea central y del síndrome de superposición.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología, epidemiología y repercusión cardiometabólica del SAOS",
                        "rotulos": [
                            "Colapso faríngeo y mecanismos",
                            "Hipertensión resistente y arritmias",
                            "Enfermedad coronaria, EVC e IC",
                            "Impacto metabólico y neurocognitivo",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-saos-sho",
                            "Esquema clínico de los trastornos respiratorios del sueño: tamizaje STOP-BANG, criterios de polisomnografía, manejo con CPAP y diferenciación del SHO.",
                        ),
                        "puntos": [
                            "La apnea obstructiva del sueño (SAOS) obedece al colapso repetitivo completo (apnea) o parcial (hipopnea) de la faringe durante el sueño pese al esfuerzo toracoabdominal persistente. Combina estrechez anatómica (obesidad visceral/cervical, retrognatia, hipertrofia amigdalina) con mecanismos no anatómicos como menor tono del geniogloso, bajo umbral de despertar e inestabilidad ventilatoria (loop gain alto).",
                            "Cada obstrucción provoca hipoxemia intermitente con estrés oxidativo, hipercapnia y oscilaciones intratorácicas negativas extremas cerradas por un microdespertar y descarga simpática intensa. Esta hiperactividad adrenérgica convierte al SAOS en la primera causa secundaria de hipertensión arterial resistente (>60–70 % de los casos), con patrón tensional nocturno non-dipper o riser.",
                            "En cardiología, el estrés transmural auricular y la inflamación duplican la incidencia de fibrilación auricular y disparan su recurrencia tras cardioversión o ablación si no se trata el SAOS. El SAOS moderado-grave se asocia además a hipertensión pulmonar, disfunción diastólica, infarto, EVC y mayor riesgo cardiovascular global cuando falta adherencia terapéutica.",
                            "La fragmentación del sueño profundo y REM produce somnolencia diurna excesiva, deterioro ejecutivo, irritabilidad y duplica o triplica los accidentes vehiculares y laborales. Metabólicamente, la hipoxemia intermitente y el exceso nocturno de catecolaminas y cortisol agravan la resistencia a la insulina, la diabetes tipo 2 y la progresión de MASLD.",
                        ],
                    },
                    {
                        "titulo": "Evaluación clínica, escalas de tamizaje (STOP-BANG, Epworth) y diagnóstico diferencial",
                        "rotulos": [
                            "Síntomas nocturnos y diurnos clave",
                            "Escala STOP-BANG de alto riesgo",
                            "Escala de somnolencia de Epworth",
                            "Diagnóstico diferencial de hipersomnia",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b2-saos-vmni",
                            "Correlación clínica entre obstrucción de la vía aérea superior, fragmentación del sueño y transición hacia insuficiencia respiratoria hipercápnica.",
                        ),
                        "puntos": [
                            "El interrogatorio (idealmente con el compañero de cama) busca ronquido habitual, pausas respiratorias presenciadas, despertares con ahogo, nicturia frecuente (liberación de péptido natriurético auricular), boca seca, cefalea matutina y sueño no reparador. En la exploración destacan obesidad, cuello ancho (>43 cm varones, >41 cm mujeres), Mallampati III–IV y retrognatia.",
                            "El cuestionario STOP-BANG (8 ítems: ronquido fuerte, fatiga, apneas observadas, hipertensión, IMC >35, edad >50, cuello >40 cm y sexo masculino) estratifica bajo riesgo (0–2), intermedio (3–4) y alto riesgo (5–8, o >=2 de STOP + hombre/IMC>35/cuello>40) con sensibilidad >90 % para SAOS moderado-grave, aunque sin sustituir nunca un estudio objetivo.",
                            "La Escala de Somnolencia de Epworth (ESS, 0–24 puntos) cuantifica la propensión a dormirse en ocho situaciones cotidianas, definiendo somnolencia patológica con >=11 puntos. Es excelente para monitorizar respuesta al CPAP, pero tiene baja sensibilidad como tamizaje aislado, pues muchos hipertensos resistentes con SAOS grave puntúan <10.",
                            "Ante hipersomnia diurna deben descartarse siempre otras causas o comorbilidades: privación crónica de sueño (causa más común en jóvenes), depresión, hipotiroidismo, anemia, fármacos sedantes (benzodiacepinas, opioides, gabapentinoides), síndrome de piernas inquietas y, si existe somnolencia incoercible con cataplejía o parálisis del sueño, narcolepsia (PSG + prueba de latencias múltiples).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 52 años, IMC 36, cuello 43 cm, hipertenso resistente con ronquido fuerte y fatiga (sin apneas observadas) tiene Epworth de 8. ¿Cuál es su STOP-BANG y excluye el Epworth normal un SAOS grave?",
                            "respuesta": "STOP-BANG = 7/8 (riesgo muy alto). Un Epworth <11 NO descarta SAOS grave, ya que muchos pacientes con HTA resistente no perciben somnolencia severa; requiere estudio objetivo del sueño.",
                        },
                    },
                    {
                        "titulo": "Interpretación básica de polisomnografía (PSG) y poligrafía domiciliaria (HSAT)",
                        "rotulos": [
                            "Definición de apnea, hipopnea y RERA",
                            "Criterios diagnósticos e índice IAH",
                            "PSG supervisada frente a HSAT",
                            "Lectura del hipnograma y oximetría",
                        ],
                        "puntos": [
                            "La polisomnografía (PSG) en laboratorio (tipo I) es el estándar de oro al registrar EEG/EOG/EMG (estadios del sueño y microdespertares), flujo aéreo oronasal, esfuerzo toracoabdominal, oximetría y ECG. Según AASM, una apnea es caída del flujo >=90 % por >=10 s (obstructiva con esfuerzo; central sin esfuerzo); una hipopnea es caída >=30 % por >=10 s con desaturación >=3 % O microdespertar EEG; y un RERA es esfuerzo con microdespertar sin hipopnea.",
                            "El Índice de Apnea-Hipopnea (IAH = eventos / horas de sueño) confirma SAOS en adultos cuando es >=15/h (aunque asintomático) O >=5/h acompañado de síntomas o comorbilidades (HTA, FA, DM2, cardiopatía, EVC o trastorno del ánimo). Se clasifica en leve (5–14.9), moderado (15–29.9) y grave (>=30 eventos/hora).",
                            "La poligrafía domiciliaria (HSAT, tipo III, sin EEG) está avalada por la AASM ÚNICAMENTE en sospecha alta de SAOS moderado-grave NO COMPLICADO. Está contraindicada —exigiendo PSG en laboratorio— ante EPOC moderado-grave, insuficiencia cardiaca sintomática, sospecha de SHO, opioides crónicos, enfermedad neuromuscular, EVC previo o narcolepsia. Además, una HSAT negativa en paciente sintomático exige PSG formal porque subestima el IAH.",
                            "Al interpretar una PSG, además del IAH revisa el nadir de SpO2 y el tiempo con SpO2 <90 % (T90, marcador robusto de carga hipóxica e hipoventilación), el predominio obstructivo frente a central, el empeoramiento en supino o sueño REM (por atonía muscular), la eficiencia del sueño y los movimientos periódicos de piernas.",
                        ],
                    },
                    {
                        "titulo": "Tratamiento integral del SAOS: CPAP, adherencia, pérdida ponderal y terapias alternativas",
                        "rotulos": [
                            "CPAP y presión autoajustable (APAP)",
                            "Adherencia y solución de problemas",
                            "Pérdida ponderal y tirzepatida",
                            "Dispositivos orales y cirugía",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-saos-sho",
                            "Ruta terapéutica personalizada del SAOS: titulación de CPAP/APAP, resolución práctica de barreras de adherencia e intervenciones metabólicas coadyuvantes.",
                        ),
                        "puntos": [
                            "El CPAP actúa como férula neumática que mantiene permeable la faringe y es el tratamiento de primera línea en todo SAOS moderado-grave (IAH >=15) y leve sintomático o con riesgo cardiovascular. En SAOS no complicado sin sospecha de hipoventilación, la AASM avala iniciar APAP autoajustable domiciliario con telemonitorización de fugas e IAH residual (<5/h).",
                            "La adherencia terapéutica se define como >=4 h/noche en >=70 % de noches (mejor beneficio con >=6–7 h) y exige revisión temprana a las 2–4 semanas. La congestión nasal mejora con esteroide intranasal y humidificador térmico; la boca seca por fuga oral se corrige con mascarilla oronasal o mentonera; y la intolerancia inicial a la presión cede activando rampa gradual y alivio espiratorio (EPR/Flex).",
                            "Las medidas coadyuvantes incluyen bajar de peso (perder 10 % reduce el IAH ~25–30 %), evitar alcohol y benzodiacepinas nocturnas (relajan la faringe) y terapia posicional si predomina en supino. Tras los ensayos SURMOUNT-OSA (2024), tirzepatida (agonista dual GIP/GLP-1) fue aprobada para SAOS moderado-grave en obesidad, reduciendo el IAH >50–60 % junto a caída tensional y ponderal.",
                            "En SAOS leve-moderado con rechazo o intolerancia al CPAP tras optimización, los dispositivos de avance mandibular (DAM) a medida por odontólogo de sueño son la principal alternativa no quirúrgica. En SAOS moderado-grave intolerante al CPAP sin obesidad extrema y sin colapso concéntrico en DISE destaca la estimulación del nervio hipogloso, o cirugía anatómica si existe hipertrofia amigdalina/retrognatia severa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón con SAOS grave (IAH 38/h) retira su APAP nasal a las 2 horas por boca seca, sensación de presión fuerte al acostarse y fugas >40 L/min. ¿Qué tres ajustes resuelven su intolerancia?",
                            "respuesta": "1) Tratar congestión nasal, añadir humidificador térmico y corregir fuga oral (mascarilla oronasal o mentonera); 2) activar rampa inicial y alivio de presión espiratoria (EPR/Flex); 3) reajustar talla y sellado del arnés.",
                        },
                    },
                    {
                        "titulo": "Síndrome de hipoventilación por obesidad (SHO): diagnóstico, tamizaje y terapia PAP",
                        "rotulos": [
                            "Tríada diagnóstica del SHO",
                            "Tamizaje con bicarbonato >=27 mEq/L",
                            "CPAP ambulatorio vs BiPAP hospitalario",
                            "Peligro de oxígeno aislado sin soporte",
                        ],
                        "puntos": [
                            "El síndrome de hipoventilación por obesidad (SHO, históricamente síndrome de Pickwick) conlleva muy alta morbimortalidad por hipertensión pulmonar, cor pulmonale, hospitalizaciones repetidas e insuficiencia respiratoria hipercápnica. Se define estrictamente por tres criterios simultáneos: obesidad (IMC >=30 kg/m², habitualmente >35–40), hipercapnia arterial diurna en vigilia (PaCO2 >=45 mmHg al nivel del mar) y exclusión de otras causas que expliquen la hipoventilación (EPOC grave, cifoescoliosis severa, enfermedad neuromuscular, hipotiroidismo grave o uso de opioides). Cerca del 90 % de los pacientes con SHO presentan además SAOS grave coexistente.",
                            "Las guías de práctica clínica de la ATS 2019 establecieron una estrategia sumamente eficiente para tamizar SHO en pacientes obesos evaluados por sospecha de SAOS: medir el bicarbonato venoso (HCO3-) en química sanguínea de rutina. Un bicarbonato venoso <27 mEq/L posee un valor predictivo negativo superior al 97 % y prácticamente descarta SHO ahorrando punciones arteriales innecesarias; por el contrario, un HCO3- >=27 mEq/L refleja compensación renal de hipercapnia crónica y obliga a realizar una gasometría arterial diurna confirmatoria.",
                            "La elección entre CPAP y ventilación binivel (BiPAP) en el SHO depende estrictamente del escenario clínico según ATS 2019. En el paciente AMBULATORIO estable con SHO y SAOS grave coexistente (~70–90 % de los casos), la primera línea es CPAP (demostró eficacia equivalente a BiPAP en los ensayos Pickwick en descenso de PaCO2, hipertensión pulmonar y hospitalizaciones, con menor costo y mayor simplicidad). El BiPAP ambulatorio se reserva para el 10–30 % sin SAOS grave (hipoventilación nocturna pura) o ante persistencia de hipercapnia/hipoxemia tras 1–3 meses de CPAP bien adherido.",
                            "En contraste, cuando un paciente con SHO ingresa HOSPITALIZADO por insuficiencia respiratoria aguda sobre crónica con acidosis respiratoria (pH <7.35 y PaCO2 elevada), el tratamiento inicial obligatorio es VMNI BiPAP y debe egresarse con BiPAP domiciliario hasta ser reevaluado en laboratorio de sueño a los 2–3 meses. Jamás administrar oxígeno suplementario de alto flujo aislado sin soporte ventilatorio (desencadena narcosis hipercápnica y paro respiratorio) y siempre priorizar pérdida ponderal intensiva (cirugía bariátrica o farmacoterapia incretínica), única vía de resolución definitiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 55 años con IMC 44 kg/m², edema maleolar y somnolencia ingresa a piso con pH 7.29, PaCO2 65 mmHg y espirometría previa sin obstrucción. ¿Debe iniciarse CPAP o BiPAP intrahospitalario, y con qué equipo se egresa?",
                            "respuesta": "Al tratarse de un SHO hospitalizado con acidosis respiratoria aguda sobre crónica, la indicación obligatoria es BiPAP intrahospitalario (evitando oxígeno alto aislado) y egreso con BiPAP domiciliario hasta completar su reevaluación en polisomnografía en 2–3 meses.",
                        },
                    },
                    {
                        "titulo": "Apnea central del sueño (ACS) y síndrome de superposición EPOC-SAOS",
                        "rotulos": [
                            "ACS en IC: respiración Cheyne-Stokes",
                            "Contraindicación de ASV en ICFEr",
                            "ACS por opioides y altitud",
                            "Síndrome de superposición EPOC-SAOS",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-vmni-piso",
                            "Cruce clínico entre trastornos del sueño complejos y ventilación no invasiva: manejo seguro de la apnea central, el SHO descompensado y el síndrome de superposición.",
                        ),
                        "puntos": [
                            "La apnea central del sueño (ACS) presenta pausas >=10 s con AUSENCIA de esfuerzo toracoabdominal por cese transitorio del impulso ventilatorio central. En Medicina Interna destaca la respiración de Cheyne-Stokes (crescendo-decrescendo con apnea central) en insuficiencia cardiaca con FEVI reducida (ICFEr), debida a hiperventilación congestiva, hipocapnia cercana al umbral apneico y retardo circulatorio.",
                            "El pilar en Cheyne-Stokes por ICFEr es optimizar al máximo la terapia médica dirigida por guías de IC (ARNI/IECA, betabloqueador, ARM, iSGLT2, diuréticos y resincronización). Una bandera roja absoluta del estudio SERVE-HF es que la servoventilación adaptativa (ASV) está CONTRAINDICADA en ICFEr (FEVI <=45 %) con apnea central predominante porque incrementó la mortalidad cardiovascular.",
                            "El uso crónico de opioides (potenciado por benzodiacepinas) deprime los receptores mu bulbares generando respiración atáxica de Biot, apneas centrales e hipoventilación; la prioridad es reducir/retirar depresores y, si persiste (con FEVI >45 %), valorar BiPAP con frecuencia de respaldo o ASV. La apnea central emergente al iniciar CPAP suele autolimitarse en semanas.",
                            "El síndrome de superposición (overlap) combina EPOC y SAOS, causando desaturaciones nocturnas profundas, hipertensión pulmonar, cor pulmonale y mayor mortalidad. Todo EPOC con sospecha de SAOS requiere PSG en laboratorio (nunca HSAT) y manejo con CPAP (o BiPAP si persiste hipercapnia diurna crónica >52 mmHg), reduciendo drásticamente hospitalizaciones y muerte.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía comparativa de SAOS, síndrome de hipoventilación por obesidad (SHO) y apnea central",
                    "columnas": ["Trastorno del sueño", "Criterio diagnóstico clave", "Prueba diagnóstica indicada", "Terapia de primera línea"],
                    "filas": [
                        ["SAOS no complicado", "IAH >=15/h (o >=5/h + síntomas/comorbilidad CV)", "HSAT si alta probabilidad sin comorbilidad; si no, PSG", "CPAP/APAP + pérdida ponderal (tirzepatida en obesidad)"],
                        ["SHO ambulatorio + SAOS grave", "IMC >=30 + PaCO2 diurna >=45 mmHg (tamizaje HCO3- >=27)", "Gasometría arterial diurna + PSG en laboratorio", "CPAP inicial (ATS 2019) + pérdida ponderal intensiva"],
                        ["SHO agudo hospitalizado", "IMC >=30 + acidosis respiratoria aguda/crónica", "Gasometría arterial inmediata (NO dar O2 alto aislado)", "VMNI BiPAP intrahospitalaria y egreso con BiPAP hasta PSG"],
                        ["ACS + Cheyne-Stokes en ICFEr", "Apneas sin esfuerzo toracoabdominal, FEVI <=45 %", "PSG completa en laboratorio", "Optimizar TMGD de IC (ASV CONTRAINDICADA si FEVI <=45 %)"],
                        ["Superposición EPOC-SAOS", "EPOC (VEF1/CVF <0.7) + SAOS confirmado", "PSG en laboratorio (HSAT no recomendada) + GSA", "CPAP (o BiPAP si hipercapnia diurna crónica persistente)"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar servoventilación adaptativa (ASV) en un paciente con insuficiencia cardiaca con FEVI <=45 % y apnea central predominante (el ensayo SERVE-HF demostró aumento significativo de mortalidad cardiovascular).",
                    "Administrar oxígeno suplementario de alto flujo aislado sin soporte ventilatorio no invasivo (BiPAP) a un paciente con SHO en insuficiencia respiratoria aguda hipercápnica (riesgo de narcosis por CO2 y paro respiratorio).",
                    "Descartar SAOS en un paciente sintomático o con EPOC/IC/SHO apoyándose en una poligrafía domiciliaria (HSAT) negativa o en una escala de Epworth menor a 11 puntos.",
                    "Omitir la medición de bicarbonato sérico (y gasometría arterial si HCO3- >=27 mEq/L) en pacientes con obesidad mórbida evaluados por ronquido o somnolencia.",
                ],
                "perlas": [
                    "El SAOS es la causa secundaria más frecuente de hipertensión arterial resistente (>60 %) y favorece la recurrencia de fibrilación auricular tras cardioversión o ablación.",
                    "En obesos evaluados por SAOS, un bicarbonato venoso <27 mEq/L prácticamente descarta SHO (>97 % VPN), mientras que >=27 mEq/L exige gasometría arterial diurna.",
                    "La HSAT domiciliaria solo se indica en sospecha alta de SAOS no complicado; EPOC, IC, SHO, opioides y enfermedades neuromusculares exigen polisomnografía completa en laboratorio.",
                    "En SHO ambulatorio con SAOS grave coexistente, CPAP es primera línea (ATS 2019); en SHO hospitalizado con acidosis respiratoria o sin SAOS grave, se indica BiPAP.",
                    "Las fugas orales, la congestión nasal y la intolerancia inicial a la presión se resuelven con humidificación térmica, esteroide nasal, rampa/EPR y ajuste de mascarilla en las primeras 2–4 semanas.",
                    "La servoventilación adaptativa (ASV) está contraindicada en pacientes con ICFEr (FEVI <=45 %) y apnea central predominante por incremento demostrado de mortalidad cardiovascular (SERVE-HF).",
                ],
            },
            "guion": {
                "entrada": "En esta cuarta lección abordaremos los trastornos respiratorios del sueño desde el enfoque del internista R2: aprenderás a detectar el SAOS oculto detrás de la hipertensión resistente y la fibrilación auricular, interpretar con soltura una polisomnografía, rescatar la adherencia al CPAP y manejar sin errores el síndrome de hipoventilación por obesidad y la apnea central.",
                "puentes": [
                    "Comencemos entendiendo cómo los ciclos nocturnos de hipoxemia intermitente y descargas simpáticas conectan al SAOS con hipertensión resistente, arritmias y riesgo metabólico.",
                    "Ahora afinemos el tamizaje clínico con STOP-BANG y Epworth, sabiendo exactamente qué mide cada escala y qué diagnósticos diferenciales considerar ante hipersomnia.",
                    "Entremos luego al reporte del laboratorio de sueño: definiciones AASM de apnea, hipopnea e IAH, y cuándo basta una poligrafía domiciliaria frente a una polisomnografía completa.",
                    "Revisaremos a continuación el tratamiento integral del SAOS: CPAP/APAP, solución práctica de barreras de adherencia, tirzepatida en obesidad y dispositivos de avance mandibular.",
                    "Dedicaremos la quinta sección al gran subdiagnosticado de piso: el síndrome de hipoventilación por obesidad, el punto de corte del bicarbonato en 27 mEq/L y la elección entre CPAP y BiPAP.",
                    "Cerraremos contrastando la apnea central del sueño en insuficiencia cardiaca u opioides —incluyendo la contraindicación de ASV en ICFEr— y el síndrome de superposición EPOC-SAOS.",
                ],
                "cierre": "Consolida estas claves prácticas en medicina del sueño: piensa en SAOS ante toda HTA resistente o FA recurrente; utiliza el bicarbonato >=27 mEq/L para cazar el SHO oculto; exige PSG formal ante comorbilidad cardiopulmonar; y evita siempre ASV en ICFEr y oxígeno aislado en SHO acidótico.",
            },
            "guias": [
                {"nombre": "AASM Clinical Practice Guideline for Diagnostic Testing for Adult Obstructive Sleep Apnea (Kapur VK et al., J Clin Sleep Med)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28162150/"},
                {"nombre": "AASM Clinical Practice Guideline: Treatment of Adult Obstructive Sleep Apnea with Positive Airway Pressure (Patil SP et al., J Clin Sleep Med)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30736887/"},
                {"nombre": "ATS Clinical Practice Guideline: Evaluation and Management of Obesity Hypoventilation Syndrome (Mokhlesi B et al., Am J Respir Crit Care Med)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31368798/"},
                {"nombre": "SURMOUNT-OSA Investigators — Tirzepatide for the Treatment of Obstructive Sleep Apnea and Obesity (Malhotra A et al., N Engl J Med)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38912654/"},
            ],
            "tarjetas": [
                card("¿Qué tres mecanismos fisiológicos durante el SAOS desencadenan hipertensión arterial resistente y recurrencia de fibrilación auricular?", "Hipoxemia intermitente con estrés oxidativo, hiperactividad simpática sostenida por microdespertares y oscilaciones intratorácicas negativas extremas que aumentan el estrés transmural auricular."),
                card("¿Qué significan las 8 letras del cuestionario de tamizaje STOP-BANG y qué puntuación indica alto riesgo de SAOS?", "Snoring (ronquido), Tired (fatiga), Observed (apneas), Pressure (HTA), BMI >35, Age >50, Neck >40 cm y Gender (masculino); >=5 puntos (o >=2 STOP + hombre/IMC>35/cuello>40) indica alto riesgo."),
                card("Según la AASM, ¿qué diferencia a una apnea obstructiva de una apnea central y cómo se define una hipopnea?", "Apnea: caída de flujo >=90 % por >=10 s (con esfuerzo toracoabdominal en obstructiva; sin esfuerzo en central). Hipopnea: caída de flujo >=30 % por >=10 s con desaturación >=3 % o microdespertar EEG."),
                card("¿Qué valores del Índice de Apnea-Hipopnea (IAH) diagnostican y clasifican la gravedad del SAOS en adultos?", "Diagnóstico: IAH >=15/h (aunque asintomático) o IAH >=5/h con síntomas o comorbilidades CV/metabólicas. Gravedad: leve 5–14.9, moderado 15–29.9, grave >=30 eventos/hora."),
                card("¿En qué pacientes está contraindicado usar una poligrafía domiciliaria (HSAT) y se exige polisomnografía (PSG) completa en laboratorio?", "Pacientes con EPOC moderado-grave, insuficiencia cardiaca sintomática, sospecha de SHO, uso crónico de opioides, enfermedad neuromuscular, EVC previo o sospecha de narcolepsia/parasomnias."),
                card("¿Cuál es el criterio estándar de adherencia terapéutica al CPAP y qué medidas corrigen la sequedad oral y la intolerancia inicial a la presión?", "Adherencia: >=4 horas/noche en >=70 % de las noches. Sequedad/fuga oral: humidificador térmico, esteroide nasal y mascarilla oronasal/mentonera; intolerancia inicial: activar rampa y alivio espiratorio (EPR/Flex)."),
                card("¿Qué demostró el ensayo SURMOUNT-OSA (NEJM 2024) respecto al tratamiento farmacológico del SAOS moderado-grave en pacientes con obesidad?", "Tirzepatida (agonista dual GIP/GLP-1) redujo el IAH en más de 50–60 %, mejoró la carga hipóxica, disminuyó la presión arterial sistólica y redujo significativamente el peso corporal frente a placebo."),
                card("¿Qué tres criterios simultáneos definen el síndrome de hipoventilación por obesidad (SHO)?", "1) Obesidad (IMC >=30 kg/m²), 2) hipercapnia arterial diurna en vigilia (PaCO2 >=45 mmHg) y 3) exclusión de otras causas pulmonares, neuromusculares, torácicas o farmacológicas de hipoventilación."),
                card("¿Qué umbral de bicarbonato venoso sérico recomiendan las guías ATS 2019 para tamizar SHO en pacientes obesos con sospecha de SAOS?", "HCO3- venoso <27 mEq/L prácticamente descarta SHO (>97 % VPN); un HCO3- >=27 mEq/L indica realizar una gasometría arterial diurna confirmatoria."),
                card("En el síndrome de hipoventilación por obesidad (SHO), ¿cuándo se elige CPAP frente a BiPAP como terapia de primera línea (ATS 2019)?", "CPAP en SHO ambulatorio estable con SAOS grave coexistente; BiPAP en SHO hospitalizado con insuficiencia respiratoria aguda/acidosis, en SHO sin SAOS grave (hipoventilación pura) o si falla CPAP."),
                card("¿Qué dispositivo de presión positiva está CONTRAINDICADO en pacientes con ICFEr (FEVI <=45 %) y apnea central predominante (Cheyne-Stokes) y por qué?", "La servoventilación adaptativa (ASV), porque el ensayo SERVE-HF demostró un incremento significativo en la mortalidad cardiovascular y súbita frente al tratamiento médico óptimo."),
                card("¿Qué caracteriza al síndrome de superposición (overlap syndrome) EPOC-SAOS y cómo modifica el pronóstico su tratamiento con PAP?", "La coexistencia de EPOC y SAOS provoca hipoxemia nocturna profunda, hipertensión pulmonar y cor pulmonale; el tratamiento con CPAP (o BiPAP si hipercapnia crónica) reduce hospitalizaciones y mortalidad."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 57 años con IMC de 43 kg/m², hipertensión arterial de difícil control, edema maleolar y somnolencia diurna (Epworth 15) acude a consulta externa; sus laboratorios revelan hemoglobina de 16.8 g/dL y bicarbonato venoso de 32 mEq/L. ¿Cuál es el siguiente paso diagnóstico más apropiado?",
                    [
                        "Solicitar únicamente una poligrafía domiciliaria (HSAT) y descartar estudios arteriales",
                        "Realizar gasometría arterial diurna en reposo (por HCO3- >=27 mEq/L que sugiere SHO), espirometría para descartar EPOC y polisomnografía completa en laboratorio",
                        "Iniciar oxígeno domiciliario 4 L/min por puntas nasales durante la noche sin realizar estudios de sueño",
                        "Prescribir acetazolamida y dar de alta sin seguimiento",
                    ],
                    1,
                    "En obesidad con HCO3- >=27 mEq/L (y policitemia/edema) existe altísima sospecha de SHO: requiere gasometría arterial diurna para confirmar PaCO2 >=45 mmHg y PSG formal (HSAT contraindicada en sospecha de SHO).",
                ),
                preg(
                    "A la paciente anterior se le confirma SHO ambulatorio estable (PaCO2 diurna 50 mmHg, pH 7.38, espirometría normal) y la polisomnografía en laboratorio demuestra un SAOS grave coexistente (IAH 52 eventos/hora). De acuerdo con las guías ATS 2019, ¿cuál es la modalidad de presión positiva de primera línea?",
                    [
                        "CPAP (combinado con intervención estructurada para pérdida ponderal) y reevaluación gasométrica en 1–3 meses",
                        "Servoventilación adaptativa (ASV) obligatoria",
                        "Oxigenoterapia aislada sin presión positiva",
                        "Traqueostomía permanente inmediata",
                    ],
                    0,
                    "Las guías ATS 2019 recomiendan CPAP como primera línea en pacientes ambulatorios estables con SHO y SAOS grave coexistente (igual eficacia que BiPAP con menor costo y mayor sencillez).",
                ),
                preg(
                    "Un varón de 64 años con insuficiencia cardiaca crónica (FEVI 28 %, NYHA III) en terapia médica subóptima presenta despertares nocturnos y la polisomnografía revela IAH de 34 eventos/hora con 85 % de apneas centrales en patrón crescendo-decrescendo (respiración de Cheyne-Stokes). ¿Cuál de las siguientes conductas está FORMALMENTE CONTRAINDICADA?",
                    [
                        "Titular al máximo su terapia médica dirigida por guías de insuficiencia cardiaca (ARNI, betabloqueador, ARM, iSGLT2 y descongestión)",
                        "Iniciar servoventilación adaptativa (ASV)",
                        "Evaluar criterios para terapia de resincronización cardiaca si QRS ancho",
                        "Corregir sobrecarga de volumen con diuréticos de asa",
                    ],
                    1,
                    "El ensayo SERVE-HF demostró que la ASV aumenta la mortalidad cardiovascular en pacientes con ICFEr (FEVI <=45 %) y apnea central predominante.",
                ),
                preg(
                    "Un varón de 48 años con IMC 31 kg/m², sin EPOC ni insuficiencia cardiaca, presenta ronquido intenso, apneas presenciadas y somnolencia severa (Epworth 16). Se realiza una poligrafía domiciliaria (HSAT) que reporta un índice de eventos respiratorios de 3.2/hora con 2 horas de mala señal del sensor nasal. ¿Cuál es la interpretación correcta?",
                    [
                        "Queda descartado definitivamente el SAOS y debe tratarse como depresión",
                        "Una HSAT negativa o técnicamente limitada en un paciente con alta probabilidad clínica NO descarta SAOS y exige realizar una polisomnografía completa en laboratorio",
                        "Debe iniciarse inmediatamente BiPAP de respaldo sin repetir pruebas",
                        "Debe indicarse cirugía de uvulopalatofaringoplastia sin más estudios",
                    ],
                    1,
                    "La HSAT subestima el IAH al carecer de EEG (divide por tiempo de registro y no por tiempo real de sueño) y pierde microdespertares; ante sospecha clínica alta con HSAT negativa se exige PSG formal.",
                ),
                preg(
                    "Un paciente de 55 años con EPOC GOLD 3 (VEF1 44 %) y obesidad (IMC 34 kg/m²) refiere ronquido intenso, cefalea matutina y edema de piernas; su PaO2 diurna es 62 mmHg pero durante la noche presenta desaturaciones repetidas hasta 76 %. ¿Qué estudio diagnóstico y qué síndrome debes integrar?",
                    [
                        "Síndrome de superposición (overlap) EPOC-SAOS; evaluar mediante polisomnografía completa en laboratorio y gasometría arterial (evitar HSAT)",
                        "Asma ocupacional; realizar solo espirometría con metacolina",
                        "Narcolepsia tipo 1; solicitar punción lumbar para hipocretina",
                        "SAOS leve benigno; realizar HSAT domiciliaria",
                    ],
                    0,
                    "La coexistencia de EPOC y SAOS (síndrome de superposición) produce hipoxemia nocturna grave y cor pulmonale; la EPOC moderada-grave invalida la HSAT y exige PSG supervisada.",
                ),
                preg(
                    "Un paciente de 45 años con SAOS leve-moderado (IAH 18/h), IMC 26 kg/m² y retrognatia leve intentó durante 3 meses terapia con CPAP con optimización de mascarilla, humidificación y rampa, pero mantiene claustrofobia severa y rechaza continuar usándolo. ¿Cuál es la alternativa terapéutica mejor respaldada por la AASM?",
                    [
                        "Suspender todo tratamiento porque un IAH de 18/h no conlleva riesgo",
                        "Dispositivo de avance mandibular (DAM) confeccionado a medida por odontólogo especialista en sueño con seguimiento objetivo",
                        "Prescribir alprazolam nocturno para vencer la claustrofobia",
                        "Oxigenoterapia domiciliaria nocturna a 2 L/min en monoterapia",
                    ],
                    1,
                    "En SAOS leve a moderado con intolerancia o rechazo al CPAP, el dispositivo de avance mandibular a medida es la alternativa recomendada por la AASM; las benzodiacepinas empeoran el SAOS.",
                ),
                preg(
                    "Durante la revisión de un trazo de polisomnografía observas un episodio de 18 segundos donde la señal de flujo aéreo nasal cae un 45 % respecto a la línea basal, persisten oscilaciones en las bandas torácica y abdominal, la SpO2 cae de 95 % a 91 % y aparece una aceleración breve en el EEG. ¿Cómo se clasifica exactamente este evento?",
                    [
                        "Apnea central pura",
                        "Hipopnea obstructiva",
                        "Respiración normal de sueño REM",
                        "Artefacto de movimiento de piernas",
                    ],
                    1,
                    "Una reducción del flujo >=30 % (sin llegar a >=90 %) durante >=10 segundos acompañada de desaturación >=3 % y/o microdespertar con persistencia de esfuerzo toracoabdominal define una hipopnea obstructiva.",
                ),
                preg(
                    "Una mujer de 51 años con dolor lumbar crónico en tratamiento con morfina oral 120 mg/día y clonazepam nocturno es hospitalizada por somnolencia diurna severa y pausas respiratorias presenciadas por enfermería. La polisomnografía muestra ritmo respiratorio irregular atáxico con IAH de 41/h, siendo 80 % apneas centrales sin esfuerzo toracoabdominal, y su ecocardiograma muestra FEVI de 62 %. ¿Cuál es el paso terapéutico más importante?",
                    [
                        "Aumentar clonazepam para consolidar el sueño profundo",
                        "Desescalar/suspender progresivamente opioides y retirar benzodiacepinas, valorando soporte ventilatorio (BiPAP con frecuencia de respaldo o ASV dado FEVI normal) si persiste",
                        "Indicar amigdalectomía bilateral urgente",
                        "Prescribir zolpidem 10 mg cada noche",
                    ],
                    1,
                    "Los opioides (potenciados por benzodiacepinas) deprimen el centro respiratorio causando respiración atáxica y apnea central; reducir/retirar depresores es la prioridad y si persiste (con FEVI >45 %) se valora BiPAP-ST o ASV.",
                ),
            ],
            "caso": {
                "titulo": "Hipertensión resistente, somnolencia y bicarbonato elevado: del SAOS al SHO",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude a tu consulta de Medicina Interna un varón de 53 años con IMC de 42 kg/m², cuello de 45 cm e hipertensión arterial mal controlada (158/96 mmHg) pese a losartán, amlodipino, clortalidona y espironolactona. Su esposa relata ronquido estruendoso y pausas respiratorias de 25 segundos; él refiere somnolencia al conducir (Epworth 14) y edema maleolar vespertino. Su química sanguínea muestra Cr 0.9 mg/dL, K+ 4.2 mEq/L y HCO3- venoso de 31 mEq/L. ¿Cuál es tu sospecha principal y el paso diagnóstico correcto?",
                        "opciones": [
                            {"t": "Sospechar SAOS simple y solicitar una poligrafía domiciliaria (HSAT) sin realizar gasometría arterial", "ok": False, "ir": "n1", "fb": "Error importante: un HCO3- venoso >=27 mEq/L en un paciente obeso señala probable SHO y contraindica el uso de HSAT domiciliaria."},
                            {"t": "Sospechar síndrome de hipoventilación por obesidad (SHO) + SAOS grave; solicitar gasometría arterial diurna en reposo, espirometría y polisomnografía completa en laboratorio", "ok": True, "ir": "n2", "fb": "Razonamiento impecable basado en guías ATS 2019: el bicarbonato venoso >=27 mEq/L dispara la toma de gasometría arterial diurna y exige PSG en laboratorio."},
                            {"t": "Iniciar oxígeno nocturno a 3 L/min de manera empírica mientras baja de peso", "ok": False, "ir": "n1", "fb": "Peligroso: el oxígeno aislado en un paciente con hipercapnia crónica puede agravar la retención de CO2 y precipitar encefalopatía hipercápnica."},
                        ],
                    },
                    "n2": {
                        "texto": "La gasometría arterial diurna al aire ambiente reporta pH 7.38, PaCO2 51 mmHg, PaO2 66 mmHg y HCO3- 30 mEq/L (espirometría con patrón restrictivo leve sin obstrucción). La polisomnografía supervisada confirma SAOS muy grave concomitante con IAH de 58 eventos/hora y nadir de SpO2 de 71 %. El paciente está estable en forma ambulatoria. Según las guías ATS 2019, ¿qué terapia inicial prescribimos?",
                        "opciones": [
                            {"t": "Iniciar CPAP titulado como primera línea junto con programa intensivo de reducción ponderal (valorando tirzepatida o cirugía bariátrica) y reevaluar gasometría en 1–3 meses", "ok": True, "ir": "n3", "fb": "Conducta de estándar internacional ATS 2019: en SHO ambulatorio estable con SAOS grave coexistente, el CPAP tiene eficacia equivalente a BiPAP con menor costo y complejidad."},
                            {"t": "Iniciar servoventilación adaptativa (ASV) inmediata como única medida", "ok": False, "ir": "n2", "fb": "Incorrecto: la ASV no está indicada para hipoventilación por obesidad ni para SAOS obstructivo clásico."},
                            {"t": "Diferir cualquier dispositivo de presión positiva hasta que logre bajar 30 kg por dieta", "ok": False, "ir": "n2", "fb": "Peligroso: dejar sin tratamiento un SHO con SAOS grave y somnolencia al conducir expone a accidentes mortales, cor pulmonale y hospitalización por acidosis."},
                        ],
                    },
                    "n3": {
                        "texto": "Al mes de seguimiento con CPAP, la tarjeta del equipo muestra adherencia excelente de 6.5 horas/noche sin fugas, IAH residual de 2.4/h y desaparición de la somnolencia diurna (Epworth 5), aunque refiere leve congestión nasal matutina. Su presión arterial bajó a 132/82 mmHg y la nueva gasometría arterial reporta pH 7.40, PaCO2 42 mmHg y PaO2 81 mmHg. ¿Qué ajuste corresponde?",
                        "opciones": [
                            {"t": "Suspender el CPAP porque ya normalizó la PaCO2 diurna", "ok": False, "ir": "n3", "fb": "Error: suspender el CPAP hará reaparecer de inmediato las apneas, la hipoventilación y la hipertensión arterial."},
                            {"t": "Cambiar obligatoriamente a BiPAP porque todo SHO requiere BiPAP de por vida", "ok": False, "ir": "n3", "fb": "Innecesario: normalizó completamente la PaCO2 y el IAH con CPAP bien tolerado; el BiPAP solo se indica si fracasa el CPAP o en descompensación aguda."},
                            {"t": "Mantener el CPAP, añadir humidificación térmica y esteroide intranasal para la congestión nasal, y continuar el plan sostenido de pérdida ponderal y seguimiento cardiovascular", "ok": True, "ir": "fin", "fb": "Excelente manejo integral: proteges la excelente adherencia aliviando la rinitis por flujo y consolidas el control metabólico y hemodinámico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con brillantez clínica. Detectaste un SHO oculto gracias al umbral del bicarbonato venoso >=27 mEq/L, elegiste el estudio de sueño adecuado, aplicaste la recomendación ATS 2019 de CPAP inicial en SHO ambulatorio con SAOS grave y optimizaste la adherencia.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r2-b2-vmni-soporte-respiratorio",
            "numero": 5,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Ventilación mecánica no invasiva (VMNI) y soporte respiratorio en piso",
            "subtitulo": "Fisiología de CPAP vs BiPAP, indicaciones en EPOC acidótico y edema agudo pulmonar, programación práctica, CNAF (índice ROX) y criterios tempranos de falla",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mecánica de CPAP vs BiPAP, evidencia ERS/ATS en EPOC agudizado y edema pulmonar, selección frente a CNAF, programación IPAP/EPAP, gasometría a 1–2 h y criterios de falla.",
            "preguntaInicial": "A las 3:00 a. m. en piso de Medicina Interna evalúas a un paciente de 69 años con EPOC agudizado somnoliento pero despertable al llamado, FR 30 rpm, uso de músculos accesorios, SpO2 87 % con puntas a 2 L/min, pH 7.28 y PaCO2 64 mmHg: ¿qué parámetros exactos de BiPAP programas desde el minuto cero y qué resultados en la gasometría de las 2 horas te obligan a intubarlo sin demora?",
            "resumen": {
                "intro": "La ventilación mecánica no invasiva (VMNI) y la cánula nasal de alto flujo (CNAF) transformaron el manejo de la insuficiencia respiratoria aguda en urgencias y pisos de Medicina Interna, evitando intubaciones, infecciones asociadas a ventilador y mortalidad. Su éxito exige criterio riguroso del R2: elegir las indicaciones con evidencia fuerte, descartar contraindicaciones peligrosas, programar con precisión IPAP, EPAP y metas de SpO2, y reconocer sin titubeo los criterios de falla durante las primeras una a dos horas.",
                "secciones": [
                    {
                        "titulo": "Fundamentos fisiológicos de CPAP vs BiPAP/PSV e interfases clínicas en piso",
                        "rotulos": [
                            "CPAP: reclutamiento y poscarga",
                            "BiPAP: soporte inspiratorio y CO2",
                            "Auto-PEEP y descarga diafragmática",
                            "Elección y sellado de interfases",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-vmni-piso",
                            "Guía rápida de VMNI en piso: indicaciones de evidencia fuerte, contraindicaciones, programación inicial IPAP/EPAP y ventana de reevaluación de 1–2 horas.",
                        ),
                        "puntos": [
                            "El CPAP aplica una presión positiva constante durante todo el ciclo respiratorio sin asistencia inspiratoria adicional. Recluta alvéolos inundados o colapsados (aumentando la capacidad residual funcional y mejorando V/Q) y, en la falla cardiaca aguda, disminuye simultáneamente precarga venosa y poscarga transmural del ventrículo izquierdo, mejorando el gasto cardiaco.",
                            "El BiPAP (presión de soporte + PEEP) combina una presión inspiratoria (IPAP) que asiste cada respiración con una presión espiratoria (EPAP) que mantiene los alvéolos abiertos. La diferencia (IPAP menos EPAP) equivale a la presión de soporte (PS), responsable de elevar el volumen corriente, incrementar la ventilación alveolar minuto, lavar CO2 y descargar los músculos respiratorios.",
                            "En el EPOC exacerbado, el vaciamiento lento genera atrapamiento aéreo y auto-PEEP. Antes de iniciar el flujo inspiratorio, el diafragma fatigado debe superar esa auto-PEEP en cada respiración. Programar una EPAP externa moderada (4–6 cmH2O, ~75–85 % de la auto-PEEP) neutraliza el umbral de disparo, elimina esfuerzos inefectivos y alivia de inmediato la fatiga muscular.",
                            "La interfase de elección en insuficiencia respiratoria aguda es la mascarilla oronasal, ya que el paciente disneico respira por la boca y una mascarilla nasal pura causaría fugas masivas. Ante intolerancia o lesiones cutáneas destacan la facial total o el casco (helmet); siempre dejar margen de dos dedos en el arnés y verificar el puerto espiratorio permeable.",
                        ],
                    },
                    {
                        "titulo": "Indicaciones de alto nivel de evidencia (ERS/ATS): EPOC agudizado y edema pulmonar",
                        "rotulos": [
                            "EPOC con acidosis respiratoria",
                            "Edema agudo pulmonar cardiogénico",
                            "Otros escenarios con beneficio real",
                            "Indicaciones de baja evidencia / riesgo",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b2-saos-vmni",
                            "Integración del soporte respiratorio no invasivo: respuesta fisiológica de BiPAP en la acidosis hipercápnica del EPOC y de CPAP/BiPAP en el edema agudo pulmonar.",
                        ),
                        "puntos": [
                            "La indicación más sólida de la VMNI (recomendación fuerte ERS/ATS) es el EPOC exacerbado con acidosis respiratoria (pH 7.25–7.35 y PaCO2 >45 mmHg pese a terapia médica óptima): el BiPAP precoz reduce la intubación >50 % y la mortalidad hospitalaria ~40 %. En contraste, no se recomienda VMNI rutinaria en EPOC con pH normal (>=7.35) sin fatiga respiratoria.",
                            "La segunda indicación fuerte ERS/ATS es el edema agudo pulmonar cardiogénico (EAP), donde CPAP (8–10 cmH2O) o BiPAP sumados a nitratos y diuréticos disminuyen disnea, intubación y mortalidad. CPAP y BiPAP muestran eficacia equivalente en EAP no hipercápnico; suele preferirse CPAP por sencillez y menor hipotensión, reservando BiPAP ante hipercapnia (pH <7.35) o fatiga.",
                            "Otros escenarios respaldados incluyen insuficiencia respiratoria en inmunocomprometidos (reduce neumonía nosocomial e intubación), prevención de falla posextubación en alto riesgo (EPOC, falla cardiaca, hipercapnia), SHO hospitalizado con acidosis, traumatismo torácico controlado y pacientes con orden de no intubar (DNI) para revertir EPOC/EAP o paliar disnea.",
                            "Las guías desaconsejan insistir en VMNI en insuficiencia respiratoria hipoxémica de novo severa (neumonía grave o SDRA con PaO2/FiO2 <150) y en crisis asmática grave: la tasa de fracaso excede 50 %, los volúmenes corrientes altos generan lesión pulmonar autoinfligida (P-SILI) y diferir la intubación dispara la mortalidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Evalúas dos pacientes con EPOC exacerbado: Paciente A con pH 7.30, PaCO2 58 mmHg y taquipnea; Paciente B con pH 7.38, PaCO2 43 mmHg y SpO2 91 % tranquilo. ¿En cuál procede VMNI?",
                            "respuesta": "Únicamente en el Paciente A, por presentar acidosis respiratoria manifiesta (pH 7.25–7.35, PaCO2 >45 mmHg), indicación fuerte ERS/ATS para BiPAP; el Paciente B no tiene acidosis ni fatiga y no requiere VMNI.",
                        },
                    },
                    {
                        "titulo": "Contraindicaciones y elección entre VMNI, cánula nasal de alto flujo (CNAF) y O2 convencional",
                        "rotulos": [
                            "Contraindicaciones absolutas de VMNI",
                            "Encefalopatía hipercápnica vigilada",
                            "Fisiología e indicaciones de CNAF",
                            "Algoritmo de selección en piso",
                        ],
                        "puntos": [
                            "Exigen intubación inmediata y contraindican la VMNI: paro cardiorrespiratorio, coma sin protección de vía aérea, vómito activo o hemorragia digestiva alta masiva (alto riesgo de broncoaspiración), secreciones copiosas inmanejables, trauma o cirugía craneofacial/esofágica reciente, neumotórax no drenado e inestabilidad hemodinámica o arritmia maligna refractaria.",
                            "Una distinción clave para el R2 es la encefalopatía hipercápnica leve-moderada en EPOC: si el paciente conserva reflejos protectores y vía aérea permeable, NO es contraindicación absoluta y admite una prueba vigilada de BiPAP a pie de cama; suele despertar en 1–2 horas al bajar la PaCO2, pero si empeora el Glasgow debe intubarse sin demora.",
                            "La cánula nasal de alto flujo (CNAF) entrega gas calentado/humidificado a 30–60 L/min con FiO2 precisa (0.21–1.0), lavando el espacio muerto nasofaríngeo y aportando 2–5 cmH2O de presión espiratoria con excelente confort. Según ERS 2022, es el soporte preferido frente al oxígeno convencional en insuficiencia respiratoria hipoxémica aguda no hipercápnica (neumonía, COVID-19), reduciendo intubación (ensayo FLORALI).",
                            "En piso: usa oxígeno convencional (puntas o Venturi) en hipoxemia leve sin trabajo respiratorio; CNAF en hipoxemia aguda moderada no hipercápnica (vigilada con índice ROX); y VMNI (BiPAP/CPAP) en EPOC acidótico, EAP cardiogénico y SHO descompensado. En EPOC exacerbado mantén estrictamente SpO2 88–92 % con cualquier dispositivo.",
                        ],
                    },
                    {
                        "titulo": "Programación inicial práctica de BiPAP/CPAP, titulación y prevención de asincronías",
                        "rotulos": [
                            "Parámetros iniciales de BiPAP y CPAP",
                            "Reglas de titulación de IPAP y EPAP",
                            "Metas de volumen corriente y SpO2",
                            "Manejo de fugas y asincronías",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-vmni-piso",
                            "Algoritmo práctico de programación inicial de BiPAP en EPOC agudizado y de CPAP en edema agudo pulmonar, con ajustes dirigidos por gasometría.",
                        ),
                        "puntos": [
                            "En EPOC hipercápnico, el BiPAP S/T se programa inicialmente con: EPAP 4–5 cmH2O, IPAP 10–12 cmH2O (presión de soporte >=6–8 cmH2O), respaldo 10–14 rpm, tiempo inspiratorio máximo 0.8–1.2 s (favorecer espiración) y FiO2 para SpO2 88–92 %. En EAP cardiogénico sin hipercapnia, el CPAP se inicia en 5–8 cmH2O titulando a 8–10 cmH2O (vigilando presión arterial).",
                            "Titula cada 10–15 minutos según el objetivo fisiológico: si persiste hipercapnia, pH ácido o volumen corriente espirado bajo (<6 mL/kg peso predicho), sube la IPAP de 2 en 2 cmH2O (hasta 16–20, máx ~22–24 cmH2O vigilando fugas/aerofagia). Si predomina hipoxemia o edema alveolar, sube la EPAP de 2 en 2 (ajustando IPAP para mantener la presión de soporte) y titula FiO2.",
                            "La adaptación inicial define el apego: explica el proceso con calma, eleva la cabecera a 30–45°, sostén la mascarilla con la mano 2–3 minutos antes de fijar las correas y monitoriza volumen corriente meta (6–8 mL/kg peso predicho; evitar >9–10 mL/kg en hipoxemia), fugas (<25–30 L/min) y frecuencia respiratoria.",
                            "Corrige asincronías antes de declarar falla: los esfuerzos inefectivos en EPOC responden a subir ligeramente la EPAP (vencer auto-PEEP) y sellar fugas; el ciclado tardío mejora reduciendo fugas y ajustando el porcentaje de ciclado espiratorio; y la ansiedad severa puede modularse con optimización de presiones o dosis mínimas vigiladas de morfina/dexmedetomidina.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras 45 min de BiPAP en EPOC exacerbado (IPAP 12, EPAP 5 cmH2O, sin fugas), la SpO2 es 91 %, pero el volumen corriente es 310 mL (peso predicho 70 kg), FR 28, pH 7.29 y PaCO2 66 mmHg. ¿Qué parámetro ajustas primero?",
                            "respuesta": "Subir la IPAP de 12 a 14–16 cmH2O manteniendo EPAP en 5 cmH2O, incrementando la presión de soporte para elevar el volumen corriente hacia 420–500 mL, mejorar la ventilación alveolar y lavar el CO2.",
                        },
                    },
                    {
                        "titulo": "Monitorización en las primeras 1–2 horas, índice ROX en CNAF y criterios de falla",
                        "rotulos": [
                            "Ventana crítica de 60–120 minutos",
                            "Criterios objetivos de falla a VMNI",
                            "Escala HACOR y factores pronósticos",
                            "Índice ROX en vigilancia de CNAF",
                        ],
                        "puntos": [
                            "La regla de seguridad cardinal de la VMNI es que jamás debe convertirse en una excusa para diferir una intubación necesaria, ya que intubar tardíamente tras horas de agotamiento muscular aumenta drásticamente la mortalidad y el riesgo de paro perintubación. Todo paciente iniciado en VMNI requiere monitorización continua de ECG, SpO2 y presión arterial, valoración médica directa a los 15, 30 y 60 minutos y una gasometría arterial de control obligatoria entre los 60 y 120 minutos.",
                            "Una respuesta exitosa temprana en las primeras 1–2 horas se manifiesta por descenso de la frecuencia respiratoria (<25 rpm), disminución visible del uso de músculos accesorios, mejoría del estado de alerta y ascenso del pH arterial (>=0.03–0.05) con descenso o estabilización de la PaCO2. Constituyen criterios objetivos de FALLA que indican intubación inmediata (salvo orden previa de no intubar): pH <7.25 o en descenso tras 1–2 horas optimizadas, aumento de PaCO2, FR >35 rpm con fatiga o respiración paradójica, hipoxemia refractaria (SpO2 <88 % con FiO2 alta), caída de Glasgow, secreciones inmanejables o inestabilidad hemodinámica.",
                            "La escala HACOR (Heart rate, Acidosis/pH, Consciousness/Glasgow, Oxygenation PaO2/FiO2 y Respiratory rate) calculada a la primera hora de VMNI constituye una herramienta validada y objetiva para predecir desenlace: una puntuación HACOR >5 puntos a la hora conlleva un riesgo de fracaso superior al 80 % y alerta de inmediato para preparar intubación orotraqueal y traslado a UCI. También debe vigilarse la falla tardía (>48 h de éxito inicial), que conlleva peor pronóstico por neumonía nosocomial o retención de secreciones.",
                            "Cuando el paciente recibe soporte con cánula nasal de alto flujo (CNAF) por insuficiencia respiratoria hipoxémica aguda, la vigilancia objetiva se realiza mediante el índice ROX = (SpO2 / FiO2) / frecuencia respiratoria, calculado a las 2, 6 y 12 horas. Un índice ROX >=4.88 predice alto éxito sin intubación, mientras que valores <2.85 a las 2 horas, <3.47 a las 6 horas o <3.85 a las 12 horas —o una tendencia descendente entre controles— predicen alto riesgo de fracaso e indican intubación temprana.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 60 años con neumonía grave hipoxémica recibe CNAF a 60 L/min con FiO2 0.70; a las 2 horas mantiene SpO2 89 % y frecuencia respiratoria de 36 rpm. ¿Cuál es su índice ROX y qué conducta obliga a tomar?",
                            "respuesta": "ROX = (89 / 0.70) / 36 = 127.1 / 36 = 3.53; aunque supera 2.85 a las 2 horas, está lejos de 4.88 y en zona gris de riesgo intermedio-alto, por lo que exige reevaluación estricta a la hora siguiente, preparar equipo de vía aérea y proceder a intubación temprana si desciende o cae <3.47 a las 6 horas.",
                        },
                    },
                    {
                        "titulo": "Destete de VMNI, complicaciones frecuentes y transición a ventilación domiciliaria o paliación",
                        "rotulos": [
                            "Retiro progresivo y prevención de recaída",
                            "Complicaciones locales y sistémicas",
                            "BiPAP domiciliario en EPOC hipercápnico",
                            "Techo terapéutico y manejo paliativo",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b2-svg-saos-sho",
                            "Continuidad asistencial tras la fase aguda: criterios de destete de VMNI en piso y transición a terapia domiciliaria crónica en EPOC hipercápnico y SHO.",
                        ),
                        "puntos": [
                            "Al normalizarse el pH (>=7.35 sostenido), bajar la FR (<24 rpm), controlarse el desencadenante y mantenerse estable >=24 h, inicia el destete progresivo: descansos diurnos crecientes con oxígeno controlado (para comer y movilizarse) conservando soporte nocturno 24–48 h para evitar recaída hipercápnica durante el sueño.",
                            "Las complicaciones en piso se previenen activamente: apósito hidrocoloide en el puente nasal desde el inicio contra úlceras por presión (y rotación de mascarillas), humidificación térmica contra secreciones espesas, ajuste del sello superior contra conjuntivitis, evitar IPAP >20–25 cmH2O contra distensión gástrica y vigilancia inmediata de hipotensión o neumotórax.",
                            "Tras una exacerbación grave de EPOC, no se indica BiPAP domiciliario de rutina el día del alta porque muchos normalizan el CO2. Según ERS/ATS (ensayo HOT-HMV), se reevalúa al paciente estable a las 2–4 semanas: si persiste PaCO2 diurna >52–53 mmHg, el BiPAP domiciliario reduce reingresos y mortalidad al año (en SHO hospitalizado sí se egresa con BiPAP hasta su PSG).",
                            "Antes de iniciar VMNI en pacientes frágiles o con enfermedad avanzada, documenta claramente el techo terapéutico: soporte total (intubar si falla), techo de VMNI con orden de no intubar (DNI en EPOC/EAP reversibles) o VMNI puramente paliativa para disnea; si causa angustia sin alivio al final de la vida, retírala y prioriza analgesia/sedación paliativa.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía operativa de VMNI y CNAF en el piso de Medicina Interna",
                    "columnas": ["Escenario clínico", "Modalidad y programación inicial", "Meta fisiológica / monitoreo", "Criterio clave de falla / alerta"],
                    "filas": [
                        ["EPOC acidótico (pH 7.25–7.35)", "BiPAP S/T: IPAP 10–12, EPAP 4–5 cmH2O, FiO2 a SpO2 88–92 %", "Subir IPAP c/2 para lavar CO2; GSA a 1–2 h", "pH <7.25 o descenso, FR >35, HACOR >5 -> intubar"],
                        ["EAP cardiogénico", "CPAP 8–10 cmH2O (o BiPAP si hipercapnia) + nitratos/diurético", "Alivio rápido de disnea y SpO2 >92–94 %", "Choque refractario, agotamiento o arritmia maligna"],
                        ["Hipoxemia aguda no hipercápnica", "CNAF 40–60 L/min, FiO2 titulada a SpO2 92–96 %", "Índice ROX a 2, 6 y 12 h (éxito >=4.88)", "ROX <2.85 (2 h), <3.47 (6 h) o <3.85 (12 h) -> intubar"],
                        ["SHO hospitalizado acidótico", "BiPAP S/T con EPAP suficiente para vía aérea (6–10) + PS >=6", "Reversión de acidosis; evitar O2 alto aislado", "Egresar con BiPAP domiciliario hasta PSG a 2–3 meses"],
                    ],
                },
                "banderas_rojas": [
                    "Mantener en VMNI durante horas a un paciente con empeoramiento del pH (<7.25), HACOR >5, respiración paradójica o deterioro neurológico progresivo en lugar de intubar tempranamente.",
                    "Iniciar VMNI en un paciente con vómito activo, hemorragia digestiva alta, neumotórax no drenado o incapacidad para proteger la vía aérea y manejar secreciones copiosas.",
                    "Mantener saturaciones de oxígeno >95–98 % con FiO2 alta en una exacerbación hipercápnica de EPOC (la meta estricta es SpO2 88–92 % para evitar agravamiento de la acidosis respiratoria).",
                    "Indicar VMNI de rutina en un SDRA moderado-grave o neumonía hipoxémica severa retrasando la intubación ante volúmenes corrientes excesivos (riesgo de P-SILI y paro perintubación).",
                ],
                "perlas": [
                    "En BiPAP, la diferencia (IPAP menos EPAP) es la presión de soporte que aumenta el volumen corriente y lava el CO2; la EPAP recluta alvéolos, mejora oxigenación y contrabalancea la auto-PEEP.",
                    "Las dos indicaciones con evidencia fuerte ERS/ATS para VMNI son el EPOC exacerbado con acidosis respiratoria (pH 7.25–7.35) y el edema agudo pulmonar cardiogénico.",
                    "La reevaluación clínica y gasométrica obligatoria a los 60–120 minutos define éxito o falla: si el pH no sube o el puntaje HACOR es >5 a la hora, prepara intubación sin demora.",
                    "En insuficiencia respiratoria hipoxémica aguda no hipercápnica, la CNAF es el soporte no invasivo preferido (ERS 2022) y se vigila objetivamente con el índice ROX.",
                    "La indicación de BiPAP domiciliario tras una exacerbación de EPOC se confirma midiendo hipercapnia persistente (PaCO2 >52 mmHg) a las 2–4 semanas de la resolución aguda, no el día del alta.",
                    "Ante esfuerzos inspiratorios inefectivos en EPOC bajo BiPAP, sube moderadamente la EPAP para contrabalancear la auto-PEEP y sella las fugas de la mascarilla antes de sedar al paciente.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque de Neumología y Medicina del Sueño R2 con una destreza indispensable de guardia y piso: la ventilación mecánica no invasiva y la cánula nasal de alto flujo. Hoy convertirás conceptos fisiológicos en órdenes precisas al pie de la cama para salvar pacientes con EPOC acidótico y edema pulmonar sin caer jamás en el peligro de una intubación tardía.",
                "puentes": [
                    "Empecemos aclarando la fisiología práctica que separa al CPAP del BiPAP, cómo vencer la auto-PEEP y por qué la elección de la mascarilla decide la mitad del éxito.",
                    "Revisemos ahora las indicaciones respaldadas por guías ERS/ATS con mayor impacto en mortalidad: EPOC agudizado acidótico y edema agudo pulmonar cardiogénico.",
                    "A continuación contrastaremos las contraindicaciones absolutas con el papel de la cánula nasal de alto flujo (CNAF) para seleccionar con seguridad el dispositivo correcto.",
                    "Pasemos a la cabecera del paciente: cómo programar desde cero IPAP, EPAP y FiO2, cómo titular según la gasometría y cómo corregir fugas y asincronías.",
                    "Entraremos después en la ventana crítica de las primeras una a dos horas: qué mirar en la gasometría de control, cómo usar HACOR en VMNI y el índice ROX en CNAF.",
                    "Concluiremos dominando el destete progresivo en piso, la prevención de úlceras y barotrauma, los criterios de BiPAP domiciliario pos-EPOC y el uso ético en techo terapéutico.",
                ],
                "cierre": "Lleva contigo esta brújula para tu próxima guardia: selecciona bien (EPOC acidótico y EAP brillan con VMNI; hipoxemia de novo prefiere CNAF vigilada), titula IPAP para CO2 y EPAP para oxigenación/auto-PEEP, reevalúa con gasometría a las 1–2 horas y jamás difieras una intubación ante criterios claros de falla.",
            },
            "guias": [
                {"nombre": "Official ERS/ATS Clinical Practice Guidelines: Noninvasive Ventilation for Acute Respiratory Failure (Rochwerg B et al., Eur Respir J)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28860265/"},
                {"nombre": "ERS Clinical Practice Guidelines: High-Flow Nasal Cannula in Acute Respiratory Failure (Oczkowski S et al., Eur Respir J)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/34649974/"},
                {"nombre": "ERS Guidelines on Long-Term Home Non-Invasive Ventilation for Management of COPD (Ergan B et al., Eur Respir J)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31467119/"},
                {"nombre": "GOLD 2025 Global Strategy for the Diagnosis, Management, and Prevention of Chronic Obstructive Pulmonary Disease", "anio": 2025, "url": "https://goldcopd.org/2025-gold-report/"},
            ],
            "tarjetas": [
                card("En ventilación binivel (BiPAP), ¿qué función fisiológica cumple la presión de soporte (IPAP - EPAP) frente a la EPAP?", "IPAP - EPAP (presión de soporte) aumenta el volumen corriente, mejora la ventilación alveolar y lava el CO2; la EPAP recluta alvéolos, mejora la oxigenación y contrabalancea la auto-PEEP."),
                card("¿Cuáles son las dos indicaciones agudas con recomendación FUERTE de las guías ERS/ATS para iniciar VMNI?", "1) Exacerbación aguda de EPOC con acidosis respiratoria (pH 7.25–7.35 y PaCO2 >45 mmHg) y 2) edema agudo pulmonar cardiogénico (CPAP o BiPAP)."),
                card("¿Cómo beneficia hemodinámicamente el CPAP (8–10 cmH2O) a un paciente con edema agudo pulmonar cardiogénico?", "Aumenta la presión intratorácica reduciendo el retorno venoso (precarga) y disminuyendo la presión transmural del ventrículo izquierdo (poscarga), a la vez que recluta alvéolos inundados."),
                card("¿Qué parámetros iniciales de BiPAP S/T y qué meta de SpO2 se programan en una exacerbación hipercápnica de EPOC?", "IPAP 10–12 cmH2O, EPAP 4–5 cmH2O (PS >=6 cmH2O), frecuencia de respaldo 10–14 rpm, mascarilla oronasal y FiO2 titulada a meta estricta de SpO2 88–92 %."),
                card("Si un paciente en BiPAP por EPOC persiste con PaCO2 elevada y volumen corriente bajo tras 30 minutos sin fugas, ¿qué ajuste debes realizar?", "Incrementar la IPAP de 2 en 2 cmH2O (manteniendo la EPAP estable) para aumentar la presión de soporte, elevar el volumen corriente y mejorar la eliminación de CO2."),
                card("¿Cuál es la diferencia en la conducta ante coma profundo frente a encefalopatía hipercápnica leve-moderada en EPOC respecto a la VMNI?", "El coma profundo sin protección de vía aérea es contraindicación absoluta (intubar); la somnolencia por narcosis de CO2 en EPOC con vía aérea protegida admite una prueba breve y vigilada de BiPAP."),
                card("¿Cuándo debe tomarse la gasometría arterial de control tras iniciar VMNI y qué hallazgos indican FALLA que exige intubación?", "Entre los 60 y 120 minutos. Falla: pH <7.25 o en descenso, PaCO2 en aumento, FR >35 rpm con fatiga, hipoxemia refractaria, deterioro neurológico, secreciones inmanejables o inestabilidad hemodinámica."),
                card("¿Qué cinco variables integra la escala HACOR en VMNI y qué puntuación a la primera hora predice un riesgo de falla >80 %?", "Heart rate (FC), Acidosis (pH), Consciousness (Glasgow), Oxygenation (PaO2/FiO2) y Respiratory rate (FR); una puntuación HACOR >5 a la hora predice falla >80 %."),
                card("¿Cuál es la fórmula del índice ROX para vigilar CNAF y qué puntos de corte predicen éxito frente a necesidad de intubación?", "ROX = (SpO2 / FiO2) / frecuencia respiratoria. >=4.88 a las 2, 6 y 12 h predice éxito; <2.85 (2 h), <3.47 (6 h) o <3.85 (12 h) predice alto riesgo de falla e intubación."),
                card("¿Por qué está desaconsejada la VMNI prolongada en SDRA moderado-grave o neumonía hipoxémica severa (PaO2/FiO2 <150)?", "Porque conlleva falla >50 %, induce volúmenes corrientes altos y lesión pulmonar autoinfligida (P-SILI), y retrasa la intubación orotraqueal incrementando significativamente la mortalidad."),
                card("¿Cómo se previenen las dos complicaciones locales más frecuentes de la VMNI en piso (úlceras nasales y sequedad/conjuntivitis)?", "Aplicando apósitos hidrocoloides protectores en el puente nasal (y rotando interfases), usando humidificación térmica activa y ajustando la mascarilla para evitar fugas hacia los ojos."),
                card("¿En qué momento exacto y con qué umbral de PaCO2 se indica BiPAP domiciliario a largo plazo tras una exacerbación grave de EPOC?", "Se reevalúa a las 2–4 semanas tras resolver la exacerbación aguda (no al alta); si persiste hipercapnia en vigilia con PaCO2 >52–53 mmHg, el BiPAP domiciliario reduce reingresos y mortalidad."),
            ],
            "preguntas": [
                preg(
                    "Ingresa a urgencias un varón de 71 años con EPOC GOLD 3 por aumento de disnea y esputo purulento. Tras nebulizaciones con salbutamol/ipratropio, hidrocortisona IV y puntas nasales a 2 L/min presenta FR 31 rpm, uso marcado de músculos accesorios, somnolencia leve (despierta fácil al llamado y tose bien), TA 136/82 mmHg, SpO2 89 % y gasometría arterial: pH 7.28, PaCO2 66 mmHg, HCO3- 30 mEq/L, PaO2 60 mmHg. ¿Cuál es la intervención inicial de elección?",
                    [
                        "Intubación orotraqueal inmediata sin intentar soporte no invasivo",
                        "Subir puntas nasales a 8 L/min para llevar la SpO2 a 99 % y observar",
                        "Iniciar VMNI en modo BiPAP con mascarilla oronasal (IPAP 12, EPAP 5 cmH2O, FiO2 titulada a SpO2 88–92 %) y reevaluar clínica y gasométricamente en 1–2 horas",
                        "Iniciar CPAP fijo de 12 cmH2O sin presión de soporte",
                    ],
                    2,
                    "EPOC agudizado con acidosis respiratoria (pH 7.25–7.35) y vía aérea protegida es la indicación número uno de BiPAP (reduce intubación >50 % y mortalidad ~40 %), manteniendo SpO2 88–92 %.",
                ),
                preg(
                    "Al paciente del caso previo se le realiza una gasometría arterial a los 90 minutos tras titular la IPAP hasta 18 cmH2O y optimizar la mascarilla sin fugas. El reporte muestra pH 7.22, PaCO2 76 mmHg, FR 36 rpm con respiración paradójica abdominal y mayor somnolencia (Glasgow bajó de 14 a 10). ¿Cuál es la conducta obligatoria?",
                    [
                        "Subir IPAP a 28 cmH2O y esperar otras 4 horas en piso",
                        "Cambiar a cánula nasal de alto flujo (CNAF) a 60 L/min",
                        "Declarar falla a VMNI y proceder de inmediato a intubación orotraqueal y ventilación mecánica invasiva",
                        "Administrar bicarbonato de sodio intravenoso y continuar exactamente igual",
                    ],
                    2,
                    "Empeoramiento del pH (<7.25), ascenso de PaCO2, taquipnea con respiración paradójica y caída neurológica a los 90 minutos constituyen criterios absolutos de falla a VMNI que exigen intubación inmediata.",
                ),
                preg(
                    "Una mujer de 74 años con cardiopatía hipertensiva llega con disnea súbita intensa, estertores crepitantes bilaterales hasta ápices, TA 192/106 mmHg, FC 118 lpm, FR 34 rpm, SpO2 84 % aire ambiente, pH 7.39 y PaCO2 34 mmHg. Además de nitroglicerina y furosemida IV, ¿qué soporte respiratorio no invasivo tiene recomendación fuerte ERS/ATS?",
                    [
                        "CPAP (iniciando 5–8 cmH2O y titulando a 8–10 cmH2O) o BiPAP con mascarilla oronasal",
                        "Únicamente puntas nasales a 2 L/min",
                        "Intubación orotraqueal profiláctica inmediata antes de probar presión positiva",
                        "Mascarilla sin reservorio con aire comprimido",
                    ],
                    0,
                    "El edema agudo pulmonar cardiogénico hipertensivo es la segunda indicación fuerte ERS/ATS de VMNI: CPAP 8–10 cmH2O reduce precarga, poscarga VI, disnea, intubación y mortalidad.",
                ),
                preg(
                    "Un paciente de 59 años con neumonía bilateral grave por influenza y sin antecedente de EPOC recibe cánula nasal de alto flujo (CNAF) a 60 L/min con FiO2 0.80. A las 6 horas de evolución presenta SpO2 90 % y frecuencia respiratoria de 36 rpm. ¿Cuál es su índice ROX y qué conducta sugiere?",
                    [
                        "ROX = 5.4; continuar CNAF sin preocupación",
                        "ROX = 3.12 (<3.47 a las 6 horas); indica alto riesgo de falla a CNAF y obliga a preparar intubación orotraqueal temprana",
                        "ROX = 8.0; bajar el flujo a 20 L/min",
                        "El índice ROX no puede calcularse sin capnografía arterial",
                    ],
                    1,
                    "ROX = (90 / 0.80) / 36 = 112.5 / 36 = 3.125. Un ROX <3.47 a las 6 horas predice fracaso inminente de CNAF e indica escalamiento temprano a ventilación invasiva.",
                ),
                preg(
                    "Durante una guardia te piden iniciar BiPAP en un varón de 64 años con EPOC exacerbado y pH 7.27, pero al evaluarlo presenta hematemesis abundante reciente con vómito activo en los últimos 10 minutos y taquicardia de 126 lpm con TA 84/50 mmHg. ¿Cuál es tu decisión?",
                    [
                        "Colocar mascarilla oronasal bien apretada para evitar que vomite fuera",
                        "Contraindicar la VMNI por vómito activo/HDA masiva e inestabilidad hemodinámica, y proceder a protección definitiva de la vía aérea con intubación orotraqueal",
                        "Utilizar únicamente mascarilla nasal para dejar la boca libre",
                        "Iniciar CNAF a 60 L/min con el paciente en decúbito supino",
                    ],
                    1,
                    "El vómito activo/hemorragia digestiva alta y la inestabilidad hemodinámica son contraindicaciones absolutas de VMNI por riesgo extremo de broncoaspiración masiva y paro.",
                ),
                preg(
                    "Un paciente de 68 años conectado a BiPAP por EPOC agudizado (IPAP 14, EPAP 4 cmH2O) realiza evidentes esfuerzos inspiratorios abdominales cada 2 segundos que el ventilador NO logra disparar (esfuerzos inefectivos en la curva de flujo). ¿Qué fenómeno fisiológico lo explica y cómo se corrige?",
                    [
                        "Presencia de auto-PEEP significativa por atrapamiento aéreo; incrementar moderadamente la EPAP (ej. a 6 cmH2O) y controlar fugas para reducir el umbral de disparo",
                        "Falta de sedación profunda; administrar midazolam 10 mg IV en bolo",
                        "Exceso de EPAP; bajar la EPAP a 0 cmH2O",
                        "Hiperventilación psicógena; bajar la IPAP a 6 cmH2O",
                    ],
                    0,
                    "Los esfuerzos inefectivos en EPOC suelen deberse a auto-PEEP no compensada: subir moderadamente la EPAP contrabalancea la presión intrínseca y restaura el disparo sincrónico.",
                ),
                preg(
                    "Un varón de 66 años con EPOC grave se recupera exitosamente de una exacerbación acidótica manejada con BiPAP en piso y hoy será egresado con pH 7.40 y PaCO2 de 49 mmHg. ¿Cuál es la conducta correcta respecto a prescribir BiPAP domiciliario a largo plazo (ERS/ATS)?",
                    [
                        "Indicar hoy mismo BiPAP domiciliario permanente a todo paciente con EPOC que alguna vez usó VMNI",
                        "Reevaluar al paciente en consulta estable de 2 a 4 semanas tras el alta con gasometría arterial; indicar BiPAP domiciliario si persiste hipercapnia crónica con PaCO2 >52–53 mmHg",
                        "Nunca indicar BiPAP domiciliario en EPOC porque no modifica reingresos ni mortalidad",
                        "Prescribir oxígeno a 6 L/min continuo nocturno en lugar de valorar hipercapnia",
                    ],
                    1,
                    "Muchos pacientes normalizan su PaCO2 tras resolverse la exacerbación; las guías ERS recomiendan reevaluar a las 2–4 semanas en fase estable e iniciar BiPAP domiciliario si persiste PaCO2 >52–53 mmHg.",
                ),
                preg(
                    "¿Por qué se prefiere la mascarilla oronasal sobre la mascarilla nasal pura al iniciar VMNI en la insuficiencia respiratoria aguda en piso?",
                    [
                        "Porque los pacientes con disnea aguda respiran predominantemente por la boca y una mascarilla nasal pura genera fugas masivas que impiden entregar la presión programada",
                        "Porque las mascarillas oronasales jamás producen lesiones en el puente nasal",
                        "Porque la mascarilla nasal está prohibida en todo trastorno del sueño",
                        "Porque la mascarilla oronasal elimina completamente el espacio muerto anatómico",
                    ],
                    0,
                    "En insuficiencia respiratoria aguda la respiración bucal es la regla; la mascarilla oronasal controla fugas orales y garantiza la entrega efectiva de IPAP/EPAP (protegiendo el puente nasal con hidrocoloide).",
                ),
            ],
            "caso": {
                "titulo": "Guardia de las 3 a. m.: titulando BiPAP en EPOC acidótico y detectando la respuesta real",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 3:00 a. m. enfermería te llama por un varón de 70 años hospitalizado por exacerbación de EPOC que tras 2 horas de broncodilatadores y esteroide IV presenta FR 32 rpm, uso de esternocleidomastoideos, somnolencia leve (despierta rápido al hablarle, obedece órdenes y tose con fuerza), TA 142/84 mmHg, SpO2 87 % con puntas a 2 L/min y gasometría arterial: pH 7.27, PaCO2 68 mmHg, HCO3- 30 mEq/L, PaO2 57 mmHg. No tiene vómito ni neumotórax y su orden es reanimación completa. ¿Qué haces de inmediato?",
                        "opciones": [
                            {"t": "Subir el oxígeno a mascarilla con reservorio a 15 L/min para llevar la SpO2 a 100 % y repetir gases mañana", "ok": False, "ir": "n1", "fb": "Error grave: la hiperoxia descontrolada en EPOC hipercápnico empeora el desequilibrio V/Q y el efecto Haldane, agravando la acidosis y el coma."},
                            {"t": "Iniciar VMNI en modo BiPAP S/T con mascarilla oronasal (protección nasal con hidrocoloide), IPAP 12 cmH2O, EPAP 5 cmH2O, respaldo 12 rpm, FiO2 titulada a SpO2 88–92 % y monitorización estrecha", "ok": True, "ir": "n2", "fb": "Inicio impecable: cumple indicación fuerte ERS/ATS, conserva vía aérea protegida pese a somnolencia leve, y arrancas con parámetros seguros y meta de SpO2 correcta."},
                            {"t": "Intubar inmediatamente sin probar VMNI porque está ligeramente somnoliento", "ok": False, "ir": "n1", "fb": "Prematuro: la encefalopatía hipercápnica leve con vía aérea protegida no contraindica una prueba vigilada de BiPAP, que evita intubación en >50 % de estos casos."},
                        ],
                    },
                    "n2": {
                        "texto": "A los 40 minutos de BiPAP el paciente tolera bien la mascarilla, está más despierto y sin fugas relevantes, pero mantiene FR 28 rpm, volumen corriente espirado bajo (320 mL para peso predicho de 68 kg) y SpO2 90 %; además notas ocasionales esfuerzos inspiratorios sin disparo. Una gasometría intermedia reporta pH 7.29 y PaCO2 64 mmHg. ¿Qué ajuste optimiza la ventilación antes del control definitivo de las 2 horas?",
                        "opciones": [
                            {"t": "Aumentar la IPAP a 16 cmH2O (subiendo presión de soporte para elevar el volumen corriente y lavar CO2) y subir la EPAP a 6 cmH2O si persisten esfuerzos inefectivos por auto-PEEP", "ok": True, "ir": "n3", "fb": "Titulación fisiológica maestra: elevas la presión de soporte para corregir la hipoventilación alveolar y ajustas la EPAP frente a la auto-PEEP."},
                            {"t": "Bajar la IPAP a 8 cmH2O para que el aire entre más suave y aumentar FiO2 a 80 %", "ok": False, "ir": "n2", "fb": "Contraproducente: bajar IPAP reduce la presión de soporte y empeora la retención de CO2, mientras que FiO2 80 % induce hiperoxia perjudicial."},
                            {"t": "Administrar diazepam 10 mg IV para quitarle la taquipnea", "ok": False, "ir": "n2", "fb": "Peligroso: las benzodiacepinas deprimen el centro respiratorio y precipitan paro respiratorio en un EPOC hipercápnico."},
                        ],
                    },
                    "n3": {
                        "texto": "Con IPAP 16 / EPAP 6 cmH2O, a las 2 horas el paciente está completamente alerta, tranquilo, FR 21 rpm, volumen corriente 460 mL, SpO2 91 % con FiO2 30 %, pH 7.35 y PaCO2 54 mmHg. Tras 36 horas de evolución favorable mantiene pH 7.39 y FR 19 rpm. ¿Cómo conduces el destete en piso y el seguimiento al egreso?",
                        "opciones": [
                            {"t": "Retirar definitivamente la VMNI de golpe sin periodos de descanso y egresar con oxígeno a 5 L/min sin revalorar gases", "ok": False, "ir": "n3", "fb": "Riesgoso: el retiro abrupto sin soporte nocturno de transición favorece recaída hipercápnica nocturna, y el oxígeno sin titulación es nocivo."},
                            {"t": "Realizar destete progresivo con descansos diurnos crecientes con O2 controlado (88–92 %) manteniendo VMNI nocturna 24–48 h, y programar control ambulatorio con gasometría a las 2–4 semanas para valorar BiPAP domiciliario si persiste PaCO2 >52 mmHg", "ok": True, "ir": "fin", "fb": "Manejo integral sobresaliente de R2: destete seguro que previene re-acidosis y aplicación exacta del criterio ERS para BiPAP domiciliario pos-exacerbación."},
                            {"t": "Mantenerlo en BiPAP 24 horas al día durante 2 semanas completas hasta lograr PaCO2 de 35 mmHg", "ok": False, "ir": "n3", "fb": "Incorrecto: en un retenedor crónico de CO2 la meta es normalizar el pH hacia su basal compensado, no forzar PaCO2 de 35 mmHg ni prolongar innecesariamente la hospitalización."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Guardia superada con excelencia clínica. Evitaste una intubación innecesaria aplicando BiPAP precoz con meta de SpO2 88–92 %, titulaste IPAP/EPAP según mecánica ventilatoria y gasometría, y diseñaste un destete y seguimiento domiciliario apegados a las guías ERS/ATS.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(2, build_lessons(), anio="R2")
