"""Generador de Medicina Interna R3 Bloque 5: Oncología Clínica, Hematología Avanzada y Terapias Dirigidas.
Produce apps/study/galeria/mi-r3-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote mi-r3-b5 en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r3-b5-svg-principios-onco",
        "Principios de oncología médica para el internista (R3)",
        "TNM/RECIST 1.1 · ECOG/Karnofsky y G8 · Citotóxicos · Terapias blanco/ADC · Inmunoterapia",
        [
            ("1. Estadio y ECOG", "TNM (c/p/yp), biopsia diagnóstica y valoración funcional", "ECOG 3–4 contraindica quimioterapia paliativa en sólidos (excepción: tumores quimiosensibles o driver con TKI). Usar G8/CARG en adultos mayores."),
            ("2. Citotóxicos", "Mecanismos, toxicidad de órgano y farmacogenética", "Doxorrubicina (cardiotoxicidad), cisplatino (nefro/ototoxicidad), bleomicina (pulmón/O2), oxaliplatino (frío). Tamizar DPYD y UGT1A1."),
            ("3. Blanco y ADC", "TKI (ESCAT I), anti-VEGF y conjugados fármaco-anticuerpo", "Anti-EGFR: exantema acneiforme; anti-VEGF: HTA/proteinuria/fístulas; T-DXd (ADC): vigilar EPID/neumonitis grave y suspender si >=G2."),
            ("4. Inmuno y Cuidado", "PD-L1, MSI-H/dMMR, TMB-H y tamizaje VHB pre-terapia", "Distinguir pseudoprogresión (iRECIST). Revisar interacciones CYP3A4/P-gp e IBP con TKI; pedir HBsAg y anti-HBc antes de anti-CD20/quimio."),
        ],
        nota="La decisión oncológica integra biología tumoral, estado funcional real, comorbilidades y objetivos del paciente: nunca trates solo la imagen.",
    )
    write_clinical_svg(
        "mi-r3-b5-svg-iraes-crs",
        "Toxicidades por inmunoterapia (irAEs) y terapia celular (CRS/ICANS)",
        "Gradación CTCAE · Colitis/Hepatitis · Neumonitis · Tríada 3M · Endocrinopatías · ASTCT",
        [
            ("1. Principio irAE", "CTCAE G1 vigilar · G2 suspender + prednisona 0.5–1 mg/kg · G3–4 IV 1–2 mg/kg", "Descenso lento >=4–6 semanas con profilaxis PJP si >=20 mg >=4 sem. Bloqueo dual CTLA-4/PD-1 multiplica toxicidad G3–4 hasta ~55–60 %."),
            ("2. Órgano Blanco", "Colitis (infliximab/vedolizumab) vs Hepatitis (MMF; NO infliximab)", "Neumonitis: primera causa de muerte por anti-PD-1 -> LBA y metilprednisolona IV. En colitis refractaria 48–72 h escalar precozmente a biológico."),
            ("3. Tríada 3M y Endo", "Miocarditis + Miositis + Miastenia -> metilprednisolona 1 g/d inmediata", "Endocrinopatías suelen ser irreversibles: sustituir hormonas y continuar ICI. En hipofisitis dar SIEMPRE hidrocortisona ANTES de levotiroxina."),
            ("4. CAR-T / BiTEs", "CRS (ASTCT): tocilizumab 8 mg/kg IV · ICANS (ICE): dexametasona IV", "Tocilizumab NO cruza barrera hematoencefálica (no sirve en ICANS aislado). Descartar sepsis concomitante y vigilar levetiracetam + anakinra."),
        ],
        nota="En miocarditis por ICI los pulsos de metilprednisolona no esperan biopsia; en CRS el tocilizumab precoz y en ICANS los esteroides salvan vidas.",
    )
    write_clinical_svg(
        "mi-r3-b5-svg-anticoag-cancer",
        "Anticoagulación compleja, trombosis en cáncer y reversión de sangrado",
        "Khorana · ACOD vs HBPM en CAT · Trombocitopenia · Contraindicaciones ACOD · Reversión",
        [
            ("1. CAT y Khorana", "Khorana >=2 ambulatorio: profilaxis con apixabán/rivaroxabán si bajo sangrado", "Tratamiento CAT >=6 meses (o mientras cáncer activo): ACOD anti-Xa (apixabán/edoxabán/rivaroxabán) no inferior a HBPM; preferir HBPM en GI luminal."),
            ("2. Complejidad", "Plaquetas >=50k dosis plena · 25–50k reducir 50 % o transfundir · <25k suspender", "Prohibido ACOD en válvula mecánica, estenosis mitral reumática mod-grave, SAF triple positivo, embarazo y Child-Pugh C. No retirar CVC funcional."),
            ("3. Sangrado Mayor", "AVK -> CCP-4F + Vit K IV · Dabigatrán -> Idarucizumab · Anti-Xa -> Andexanet/CCP-4F", "HNF -> protamina (1 mg/100 UI, máx 50 mg); HBPM -> reversión parcial con protamina. Carbón activado si ingesta de ACOD <2–4 horas."),
            ("4. Perioperatorio", "Esquema PAUSE sin puenteo en ACOD (-1 d bajo riesgo, -2 d alto riesgo)", "Puenteo con HBPM en warfarina solo en válvulas mecánicas alto riesgo o TEV <3 meses. Reiniciar anticoagulación en 7–14 d tras HDA controlada."),
        ],
        nota="El mejor anticoagulante en cáncer balancea recurrencia trombótica, sitio tumoral luminal, función renal, plaquetas e interacciones CYP3A4/P-gp.",
    )
    write_clinical_svg(
        "mi-r3-b5-svg-pbm-transfusion",
        "Soporte transfusional avanzado, PBM y aféresis terapéutica",
        "3 Pilares PBM (OMS) · Umbrales AABB 2023 · TRALI vs TACO · Hemorragia Masiva · ASFA 2023",
        [
            ("1. PBM y Umbrales", "3 pilares: eritropoyesis, ahorro sanguíneo y umbral restrictivo (Hb <7 g/dL)", "AABB 2023: <7 g/dL estable, <7.5 cardiaca, <8 ortopedia/ECV previa. Plaquetas <10k profilaxis, <20k CVC, <50k cirugía/sangrado. Transfundir 1 CE."),
            ("2. Modificaciones", "Leucorreducción universal · Irradiación (TA-GVHD) · Lavado (déficit IgA)", "Irradiar SIEMPRE en TMO, análogos de purinas (fludarabina), linfoma de Hodgkin y donador familiar. En hemorragia masiva: 1:1:1 + Ca2+ + TXA."),
            ("3. Reacciones (<6 h)", "Detener transfusión + NaCl 0.9 % + verificar bolsa + notificar banco de sangre", "TRALI: no cardiogénico, hipotensión, fiebre, BNP bajo -> O2/VM sin diurético. TACO: hipertensión, IY, BNP alto -> furosemida IV. Anafilaxia -> adrenalina IM."),
            ("4. Aféresis (ASFA)", "Cat I: PTT (PFC), hiperviscosidad, crisis miasténica, GBS, Goodpasture, EVC falciforme", "1–1.5 vol plasmático remueve 63–78 %. Vigilar hipocalcemia por citrato, fibrinógeno y remoción de fármacos; suspender IECA 24–48 h antes."),
        ],
        nota="La transfusión más segura es la que se evita optimizando hierro y hemostasia; cuando se indica, transfunde una unidad y vigila cada síntoma.",
    )
    write_clinical_svg(
        "mi-r3-b5-svg-cuidados-paliativos",
        "Cuidados paliativos integrales en Medicina Interna (OMS / ESMO)",
        "Integración temprana · Opioides y rotación · Disnea refractaria · Sedación paliativa · SPIKES",
        [
            ("1. Integración", "Cuidados paliativos tempranos (SPICT/NECPAL/ESAS-r) + NOM-011-SSA3-2014", "Coexisten con tratamiento modificador en cáncer, IC, EPOC, cirrosis y ERC. La pregunta sorpresa identifica necesidades antes de la agonía."),
            ("2. Dolor y Opioides", "Horario fijo + rescate (10–15 % dosis/24 h) · Rotación: reducir 25–50 %", "En TFG <30 evitar morfina/codeína (M3G/M6G) -> usar fentanilo, buprenorfina o metadona. Laxante obligado día 1; naloxona titulada 0.04 mg IV."),
            ("3. Síntomas Clave", "Disnea refractaria: opioides dosis bajas + ventilador facial (O2 solo si SpO2 <90 %)", "Obstrucción maligna: dexametasona + hioscina/octreótido (sin metoclopramida). Estertores agónicos: reposicionar + butilhioscina SC sin aspirar."),
            ("4. Sedación y Ética", "Midazolam IV/SC (RASS-PAL) para síntoma refractario != eutanasia", "Mantener analgesia basal; nunca sedar solo con opioides. Protocolo SPIKES + NURSE para malas noticias y planificación anticipada (voluntad anticipada)."),
        ],
        nota="Aliviar el sufrimiento físico, emocional y espiritual es una competencia obligatoria del internista, no un recurso reservado a las últimas horas.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Principios de oncología médica para el internista
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b5-principios-oncologia-medica",
            "titulo": "Principios de oncología médica para el internista",
            "subtitulo": "Estadificación TNM/RECIST, evaluación funcional ECOG/Karnofsky y geriátrica, farmacología citotóxica, terapias blanco, ADC e inmunoterapia",
            "anio": "R3",
            "bloque": 5,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Estadificación TNM y RECIST 1.1, escalas ECOG/Karnofsky y valoración geriátrica, quimioterapia citotóxica, terapias blanco, ADC e inmunoterapia",
            "minutos": 20,
            "preguntaInicial": "Ingresa a piso una mujer de 69 años con adenocarcinoma pulmonar metastásico recién diagnosticado, ECOG 3 por disnea y dolor óseo, y reporte molecular pendiente de EGFR/ALK: ¿cómo integras la estadificación, la evaluación funcional y la biología molecular para decidir si contraindicar tratamiento sistémico o esperar una terapia blanco oral?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El internista moderno atiende diariamente a pacientes con cáncer desde el diagnóstico inicial hasta las complicaciones de terapias sistémicas de alta precisión y la vigilancia de sobrevivientes. Dominar la estadificación TNM, criterios de respuesta radiológica, evaluación funcional y geriátrica, farmacología de citotóxicos, inhibidores de tirosina cinasa (TKI), conjugados fármaco-anticuerpo (ADC) e inmunoterapia evita tanto negar tratamientos curativos por edad cronológica como someter a pacientes frágiles a toxicidades fútiles.",
                "secciones": [
                    {
                        "titulo": "Estadificación TNM, obtención de tejido y criterios de respuesta (RECIST 1.1 e iRECIST)",
                        "rotulos": [
                            "Prefijos del sistema TNM y biomarcadores pronósticos",
                            "Biopsia histológica frente a biopsia líquida (ctDNA)",
                            "Evaluación radiológica con RECIST 1.1 e iRECIST",
                            "Intención terapéutica: neoadyuvancia, adyuvancia y paliación",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-principios-onco",
                            "Mapa integrador de estadificación TNM, estado funcional ECOG, citotóxicos, terapias blanco e inmunoterapia en Medicina Interna.",
                        ),
                        "puntos": [
                            "El sistema TNM (AJCC) clasifica tumor primario (T), ganglios regionales (N) y metástasis a distancia (M) con prefijos decisivos: clínico (cTNM), patológico (pTNM), post-neoadyuvancia (ypTNM) y recurrencia (rTNM). Las ediciones actuales integran biomarcadores pronósticos obligatorios —grado histológico, receptores hormonales y HER2 en mama, PSA/Gleason en próstata o p16/VPH en orofaringe— que modifican el estadio anatómico.",
                            "Salvo emergencias vitales excepcionales, el tejido histológico es indispensable antes de tratar: se prefiere biopsia con aguja gruesa o excisional que preserve arquitectura para inmunohistoquímica y secuenciación genómica, evitando aspiración con aguja fina cuando se requieren paneles moleculares amplios. La biopsia líquida (ctDNA) complementa al tejido cuando es inaccesible o para mutaciones de resistencia (EGFR T790M, ESR1), pero un resultado negativo no descarta la mutación.",
                            "RECIST 1.1 cuantifica respuesta en hasta cinco lesiones diana (máximo dos por órgano): respuesta completa es desaparición total; respuesta parcial, reducción >=30 % en suma de diámetros; y progresión, incremento >=20 % (con >=5 mm absoluto) o lesiones nuevas. Con inmunoterapia se aplica iRECIST para evitar suspender un fármaco eficaz ante pseudoprogresión por infiltrado linfocitario, confirmando en 4–8 semanas si el paciente está estable.",
                            "Todo plan oncológico debe declarar explícitamente su intención terapéutica: la neoadyuvancia reduce volumen tumoral, facilita cirugía conservadora y evalúa respuesta patológica completa in vivo; la adyuvancia erradica micrometástasis tras resección curativa; la quimiorradioterapia definitiva persigue curación sin cirugía; y la terapia paliativa prolonga sobrevida y calidad de vida en enfermedad metastásica, integrando consolidación local en escenarios oligometastásicos.",
                        ],
                    },
                    {
                        "titulo": "Evaluación funcional (ECOG/Karnofsky), valoración geriátrica integral y reserva orgánica",
                        "rotulos": [
                            "Escalas ECOG y Karnofsky como predictores pronósticos",
                            "Regla operativa de ECOG 3–4 y excepciones críticas",
                            "Valoración geriátrica integral y calculadoras CARG/CRASH",
                            "Evaluación de reserva renal, hepática y cardiaca basal",
                        ],
                        "puntos": [
                            "El estado funcional constituye uno de los predictores independientes más sólidos de sobrevida global, tolerancia a quimioterapia y mortalidad intrahospitalaria. La escala ECOG (0 activo; 1 limitación en esfuerzo intenso; 2 ambulatorio >50 % del día pero incapaz de trabajar; 3 limitado a cama/silla >50 % del día; 4 totalmente encamado; 5 fallecido) y el índice de Karnofsky (KPS 60–70 % ≈ ECOG 2) deben documentarse siempre aclarando si el deterioro obedece al tumor reversible o a fragilidad crónica previa.",
                            "Como regla operativa en Medicina Interna, un estado funcional ECOG 3–4 contraindica quimioterapia citotóxica paliativa en la mayoría de tumores sólidos porque la toxicidad supera ampliamente el beneficio clínico. Existen dos excepciones críticas que debes reconocer antes de limitar tratamiento: neoplasias altamente quimiosensibles (linfomas agresivos, leucemias agudas, tumores germinales, cáncer pulmonar microcítico) y tumores con mutaciones impulsoras tratables con TKI orales eficaces (osimertinib en EGFR, alectinib en ALK), capaces de revertir ECOG 3 a ECOG 1 en semanas ('efecto Lázaro').",
                            "En adultos mayores de 65 años la edad cronológica aislada jamás dicta la conducta oncológica; las guías ASCO recomiendan realizar valoración geriátrica integral —o herramientas de tamizaje como G8 (<=14 sugiere vulnerabilidad) y VES-13— evaluando funcionalidad instrumental, caídas, cognición, polifarmacia, nutrición y red de apoyo. Las calculadoras validadas CARG y CRASH predicen quimiotoxicidad grado 3–5 mucho mejor que el ECOG aislado y permiten adaptar dosis iniciales reduciendo hospitalizaciones sin comprometer sobrevida.",
                            "Antes de administrar cualquier régimen sistémico certifica la reserva orgánica específica del esquema: calcula depuración de creatinina real para cisplatino (evitar si TFG <50–60 mL/min) o carboplatino mediante la fórmula de Calvert (dosis = AUC × [TFG + 25]); verifica bilirrubina y transaminasas para fármacos de depuración biliar (antraciclinas, taxanos, irinotecán, alcaloides de la vinca); y documenta la fracción de eyección ventricular izquierda (FEVI) basal ante agentes potencialmente cardiotóxicos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 74 años con adenocarcinoma de colon metastásico, ECOG 1, puntaje G8 de 11 y pérdida ponderal de 8 %. ¿Por qué el ECOG 1 aislado es insuficiente para decidir su esquema y qué recomienda ASCO?",
                            "respuesta": "El ECOG 1 subestima la fragilidad geriátrica oculta; un G8 <=14 indica vulnerabilidad y obliga a aplicar valoración geriátrica integral junto con la calculadora CARG (o CRASH) para estimar el riesgo de toxicidad G3–5, corregir déficits nutricionales/polifarmacia y ajustar la intensidad inicial.",
                        },
                    },
                    {
                        "titulo": "Principios farmacológicos de la quimioterapia citotóxica y toxicidades órgano-específicas",
                        "rotulos": [
                            "Clasificación por ciclo celular y mecanismos de acción",
                            "Toxicidades órgano-específicas de alto impacto clínico",
                            "Profilaxis antiemética estratificada por riesgo emetógeno",
                            "Farmacogenética obligatoria: DPYD, UGT1A1 y prevención urotoxica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Panorama visual de quimioterapia citotóxica, terapias dirigidas, conjugados fármaco-anticuerpo y puntos de control inmunitario.",
                        ),
                        "puntos": [
                            "Los fármacos citotóxicos destruyen células en proliferación rápida mediante mecanismos dependientes o independientes del ciclo celular: alquilantes y sales de platino (ciclofosfamida, ifosfamida, cisplatino, carboplatino, oxaliplatino) forman enlaces cruzados de ADN de manera ciclo-inespecífica; antimetabolitos (5-fluorouracilo, capecitabina, metotrexato, gemcitabina, pemetrexed) inhiben la síntesis de nucleótidos en fase S; inhibidores de topoisomerasa I y II (irinotecán, etopósido, antraciclinas) inducen rupturas de cadena; y venenos del huso mitótico (taxanos, alcaloides de la vinca) detienen la mitosis en fase M.",
                            "Reconoce toxicidades clásicas de órgano que motivan ingreso hospitalario: la cardiotoxicidad acumulada irreversible tipo I de antraciclinas (doxorrubicina con riesgo creciente >400–450 mg/m2, mitigable en seleccionados con dexrazoxano o formulaciones liposomales); la nefrotoxicidad tubular, hipomagnesemia y ototoxicidad del cisplatino; la neuropatía sensitiva desencadenada por frío con oxaliplatino; y la fibrosis pulmonar por bleomicina, donde administrar oxígeno suplementario innecesario (FiO2 >30 %) puede precipitar daño alveolar fulminante incluso años después.",
                            "La profilaxis preventiva de náusea y vómito inducidos por quimioterapia (NVIQ) transforma la tolerancia terapéutica y previene deshidratación y lesión renal aguda. En esquemas altamente emetógenos (cisplatino, antraciclina más ciclofosfamida, carboplatino AUC >=4), las guías ASCO y MASCC establecen como estándar profilaxis cuádruple desde el día 1 combinando un antagonista NK1 (aprepitant/fosaprepitant), un antagonista 5-HT3 (ondansetrón/palonosetrón), dexametasona y olanzapina nocturna en dosis baja (2.5–5 mg), reservando metoclopramida para rescates.",
                            "La farmacogenética previene toxicidades mortales evitables: la deficiencia parcial o completa de dihidropirimidina deshidrogenasa (DPYD) impide catabolizar 5-FU y capecitabina causando mucositis necrosante, diarrea grave y aplasia medular letal desde el ciclo 1 (rescate precoz específico: uridina triacetato). El polimorfismo UGT1A1*28 predispone a neutropenia y diarrea tardía severa por irinotecán (diferenciada de la diarrea colinérgica aguda tratada con atropina), y mesna más hidratación previenen obligatoriamente la cistitis hemorrágica por acroleína en ifosfamida o ciclofosfamida en altas dosis.",
                        ],
                    },
                    {
                        "titulo": "Oncología de precisión: terapias blanco, inhibidores de cinasas y conjugados (ADC)",
                        "rotulos": [
                            "Biomarcadores accionables y escala ESMO ESCAT",
                            "Toxicidades características de TKI y antiangiogénicos",
                            "Arquitectura y mecanismo bystander de los ADC",
                            "Alertas críticas con T-DXd, enfortumab y sacituzumab",
                        ],
                        "puntos": [
                            "Las terapias blanco bloquean alteraciones moleculares conductoras específicas (adicción oncogénica) como osimertinib en CPNM con EGFR mutado, alectinib/lorlatinib en fusiones ALK, dabrafenib más trametinib en BRAF V600E o larotrectinib/entrectinib con aprobación agnóstica en fusiones NTRK, logrando respuestas y sobrevida muy superiores a la quimioterapia. La escala ESMO ESCAT jerarquiza estas dianas desde Nivel I (listas para uso clínico rutinario con beneficio demostrado) hasta Nivel V o X (sin evidencia clínica).",
                            "Aunque evitan la mielosupresión profunda típica de citotóxicos, exhiben toxicidades distintivas de clase: los inhibidores de EGFR (cetuximab, panitumumab, erlotinib, osimertinib) causan exantema acneiforme papulopustuloso (correlacionado con mejor eficacia y manejado con doxiciclina, fotoprotección e hidrocortisona tópica) e hipomagnesemia; los anti-VEGF (bevacizumab, sunitinib, cabozantinib, lenvatinib) inducen hipertensión rápida, proteinuria/microangiopatía trombótica, mala cicatrización (suspender bevacizumab 4–6 semanas perioperatorias), perforación gastrointestinal y eventos tromboembólicos arteriales.",
                            "Los conjugados fármaco-anticuerpo (ADC) unen mediante un enlazador químico un anticuerpo monoclonal dirigido a un antígeno tumoral con una carga citotóxica potente (inhibidor de topoisomerasa I o agente antimicrotúbulo). ADC modernos como trastuzumab deruxtecán (T-DXd, en mama HER2-positivo y HER2-low) cuentan con enlazador escindible y carga permeable a membranas que genera un 'efecto espectador' (bystander), eliminando células tumorales vecinas con expresión heterogénea o baja del antígeno.",
                            "Domina las alertas potencialmente fatales de los ADC más prescritos: trastuzumab deruxtecán provoca enfermedad pulmonar intersticial/neumonitis en ~10–15 % (exige vigilancia activa de tos/disnea, TC precoz, corticosteroides inmediatos y suspensión DEFINITIVA desde grado >=2); enfortumab vedotín (urotelial) puede desencadenar cetoacidosis diabética fulminante incluso en no diabéticos, neuropatía periférica y farmacodermias graves tipo SJS/NET; y sacituzumab govitecán produce neutropenia severa y diarrea dependiente de UGT1A1.",
                        ],
                    },
                    {
                        "titulo": "Bases de la inmunoterapia oncológica, biomarcadores predictivos y redirección celular",
                        "rotulos": [
                            "Bloqueo de puntos de control: CTLA-4, PD-1/PD-L1 y LAG-3",
                            "Biomarcadores predictivos: PD-L1, MSI-H/dMMR y TMB-H",
                            "Cinética de respuesta, pseudoprogresión e hiperprogresión",
                            "Anticuerpos biespecíficos (BiTEs) y terapia CAR-T",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-principios-onco",
                            "Integración de biomarcadores moleculares, puntos de control inmunitario y toxicidades clave para el internista.",
                        ),
                        "puntos": [
                            "Los inhibidores de puntos de control inmunitario (ICI) liberan los frenos fisiológicos del linfocito T para restaurar la vigilancia antitumoral. Los anticuerpos anti-CTLA-4 (ipilimumab, tremelimumab) actúan en el cebado en órganos linfoides secundarios expandiendo clonas T; los anti-PD-1 (pembrolizumab, nivolumab, cemiplimab) y anti-PD-L1 (atezolizumab, durvalumab, avelumab) reactivan linfocitos exhaustos directamente en el microambiente tumoral; y el bloqueo anti-LAG-3 (relatlimab) amplía la sinergia con menor toxicidad que anti-CTLA-4.",
                            "Tres biomarcadores validados guían la selección racional: expresión inmunohistoquímica de PD-L1 por Tumor Proportion Score (TPS en pulmón) o Combined Positive Score (CPS en gástrico, esofágico, cabeza-cuello y mama triple negativo); deficiencia de proteínas reparadoras o inestabilidad microsatelital alta (dMMR/MSI-H), con aprobación agnóstica de tumor y respuestas excepcionales (incluso remisión clínica completa en cáncer rectal localizado); y carga mutacional tumoral alta (TMB-H >=10 mutaciones/Mb) generadora de neoantígenos.",
                            "A diferencia de citotóxicos o TKI, la inmunoterapia logra respuestas biológicas duraderas con meseta en curvas de sobrevida incluso tras suspenderse a los dos años. En 5–10 % ocurre pseudoprogresión (aumento transitorio lesional por edema e infiltración linfocitaria antes de la regresión), que debe diferenciarse cuidadosamente de progresión real e hiperprogresión (aceleración paradójica del crecimiento acompañada de deterioro clínico rápido), priorizando siempre la valoración clínica sobre un cambio radiológico aislado.",
                            "La inmunoterapia ha evolucionado hacia la redirección directa de células efectoras mediante anticuerpos biespecíficos acopladores de células T (BiTEs como blinatumomab en LLA, teclistamab en mieloma o tarlatamab en cáncer pulmonar microcítico) y linfocitos T con receptor antigénico quimérico (CAR-T autólogos anti-CD19 o anti-BCMA), logrando remisiones profundas en enfermedad refractaria a cambio de toxicidades hiperinflamatorias específicas (CRS e ICANS) que abordaremos en la siguiente lección.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con cáncer de mama HER2-low tratada con trastuzumab deruxtecán (T-DXd) acude por tos seca, disnea de esfuerzo, SpO2 91 % y vidrio despulido bilateral sin infección demostrada (EPID grado 2). ¿Cuál es la conducta obligatoria con el fármaco y el tratamiento?",
                            "respuesta": "Suspender DEFINITIVAMENTE trastuzumab deruxtecán (en T-DXd toda neumonitis sintomática >=G2 contraindica reiniciar el fármaco por riesgo de mortalidad) e iniciar inmediatamente corticosteroides sistémicos (prednisona >=1 mg/kg/día o equivalente IV) tras descartar infección.",
                        },
                    },
                    {
                        "titulo": "Rol transversal del internista: tamizaje viral, interacciones, cardio-oncología y supervivencia",
                        "rotulos": [
                            "Tamizaje y profilaxis obligatoria de reactivación de VHB",
                            "Interacciones CYP3A4, P-gp y efecto del pH gástrico con IBP",
                            "Cardio-oncología preventiva (guías ESC 2022)",
                            "Vigilancia de secuelas tardías en sobrevivientes de cáncer",
                        ],
                        "puntos": [
                            "Antes de quimioterapia citotóxica inmunosupresora o anticuerpos depletores de células B (rituximab, obinutuzumab, daratumumab), el internista debe solicitar obligatoriamente serología completa de hepatitis B (HBsAg, anti-HBc total y anti-HBs). Los pacientes con HBsAg positivo (y anti-HBc positivo que recibirán anti-CD20 o trasplante) requieren profilaxis antiviral con entecavir o tenofovir hasta 6–12 meses tras concluir quimioterapia (12–18 meses tras anti-CD20) para prevenir hepatitis fulminante mortal por reactivación viral.",
                            "La conciliación medicamentosa es crítica con TKI orales: muchos dependen de CYP3A4 o glucoproteína P, por lo que inductores potentes (carbamazepina, fenitoína, rifampicina) anulan su eficacia antitumoral mientras inhibidores potentes (claritromicina, voriconazol, ritonavir) elevan toxicidad y prolongan el QTc. Además, los inhibidores de bomba de protones bloquean la absorción dependiente de acidez gástrica de dasatinib, erlotinib, gefitinib, pazopanib y acalabrutinib en cápsula, causando fracaso terapéutico inadvertido.",
                            "Las guías ESC 2022 de cardio-oncología establecen estratificar el riesgo cardiovascular basal (HFA-ICOS) y controlar agresivamente hipertensión, dislipidemia y diabetes. Durante terapias de alto riesgo (antraciclinas, trastuzumab, carfilzomib, anti-VEGF e ibrutinib por fibrilación auricular), la vigilancia seriada mediante ecocardiografía con strain longitudinal global (una caída relativa de GLS >15 % precede al descenso de FEVI), troponina y péptidos natriuréticos permite iniciar cardioprotección temprana con IECA/ARA-II y betabloqueadores.",
                            "En sobrevivientes a largo plazo, el internista vigila toxicidades tardías y segundas neoplasias: LMA o síndromes mielodisplásicos relacionados con terapia (5–7 años tras alquilantes con anomalías de cromosomas 5/7; 1–3 años tras inhibidores de topoisomerasa II con KMT2A), coronariopatía y valvulopatía aceleradas posradiación torácica, hipotiroidismo posradiación cervical, infertilidad y osteoporosis acelerada por inhibidores de aromatasa o privación androgénica, donde densitometría y antirresortivos son indispensables.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Referencia rápida de principios de oncología médica para el internista",
                    "columnas": ["Categoría", "Herramienta / Agente clave", "Alerta operativa R3"],
                    "filas": [
                        ["Funcionalidad", "ECOG 0–4 / Karnofsky / G8 (<=14)", "ECOG 3–4 contraindica quimio paliativa sólida salvo tumor quimiosensible o mutación driver (TKI)"],
                        ["Citotóxicos", "5-FU (DPYD), Irinotecán (UGT1A1), Bleomicina", "Evitar FiO2 alta en expuestos a bleomicina; profilaxis antiemética cuádruple con cisplatino"],
                        ["Terapias blanco", "Anti-EGFR, Anti-VEGF, TKI orales", "Revisar CYP3A4, QTc y bloqueo de absorción por IBP (dasatinib, erlotinib, pazopanib)"],
                        ["ADC modernos", "Trastuzumab deruxtecán (T-DXd), Enfortumab", "T-DXd: neumonitis >=G2 obliga a suspensión definitiva + esteroide; enfortumab: CAD y SJS"],
                        ["Inmunoterapia", "PD-L1 (TPS/CPS), MSI-H/dMMR, TMB-H (>=10)", "Aplicar iRECIST ante sospecha de pseudoprogresión; tamizar siempre VHB pre-terapia sistémica"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar quimioterapia paliativa empírica en un paciente con tumor sólido sin confirmación histológica ni valoración funcional/geriátrica, o con ECOG 3–4 sin mutación driver ni quimiosensibilidad demostrada.",
                    "Administrar oxígeno suplementario a FiO2 alta sin necesidad estricta en pacientes con antecedente de bleomicina (riesgo de lesión pulmonar aguda fibrosante fulminante).",
                    "Reintroducir trastuzumab deruxtecán tras una neumonitis intersticial sintomática grado >=2 o minimizar tos seca nueva en usuarios de ADC.",
                    "Omitir el tamizaje de VHB (HBsAg y anti-HBc) antes de anticuerpos anti-CD20 o quimioterapia inmunosupresora, exponiendo a reactivación hepática fulminante.",
                    "Prescribir inhibidores de bomba de protones de rutina junto a TKI dependientes de acidez gástrica (dasatinib, erlotinib, pazopanib), causando fracaso terapéutico inadvertido.",
                ],
                "perlas": [
                    "Un paciente pulmonar en ECOG 3 con mutación EGFR o fusión ALK puede lograr recuperación dramática ('efecto Lázaro') con TKI oral dirigido.",
                    "En quimioterapia altamente emetógena (cisplatino o AC), añadir olanzapina nocturna al triplete NK1 + 5-HT3 + dexametasona maximiza el control de náusea tardía.",
                    "El exantema acneiforme por anti-EGFR no es alergia ni obliga a suspenderlo precozmente; al contrario, se correlaciona con mejor respuesta tumoral.",
                    "La inestabilidad microsatelital alta (MSI-H/dMMR) trasciende el órgano de origen y predice respuestas extraordinarias a anti-PD-1 en múltiples tumores.",
                    "En cardio-oncología (ESC 2022), una caída relativa >15 % del strain longitudinal global (GLS) detecta cardiotoxicidad subclínica antes que la FEVI.",
                    "La biopsia líquida (ctDNA) tiene alta especificidad cuando detecta una mutación accionable, pero un resultado negativo nunca descarta la mutación en tejido.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al bloque cinco de Medicina Interna R3. Hoy dominaremos los principios de la oncología médica moderna para el internista: cómo estadificar con rigor, evaluar la reserva funcional y geriátrica, anticipar toxicidades de citotóxicos, terapias blanco y conjugados fármaco-anticuerpo, y coordinar un cuidado transversal seguro.",
                "puentes": [
                    "Comencemos por la arquitectura diagnóstica: sistema TNM con biomarcadores, la supremacía del tejido frente a la biopsia líquida y la evaluación de respuesta RECIST e iRECIST.",
                    "Ahora pasemos al paciente detrás del tumor: cómo interpretar ECOG, Karnofsky y la valoración geriátrica integral para evitar tanto el infratratamiento como la futilidad.",
                    "Revisemos la farmacología esencial de la quimioterapia citotóxica, sus toxicidades órgano-específicas críticas, la profilaxis antiemética cuádruple y la farmacogenética DPYD/UGT1A1.",
                    "Entremos en la era de la oncología de precisión: escala ESCAT, inhibidores de tirosina cinasa, antiangiogénicos y las alertas vitales de los nuevos conjugados fármaco-anticuerpo.",
                    "Exploremos las bases biológicas de la inmunoterapia con inhibidores de puntos de control, biomarcadores como MSI-H y PD-L1, y la transición hacia BiTEs y células CAR-T.",
                    "Cerremos integrando el papel irremplazable del internista: tamizaje obligatorio de hepatitis B, interacciones CYP3A4 e IBP, cardio-oncología preventiva y cuidado del sobreviviente.",
                ],
                "cierre": "El internista que comprende la biología, la funcionalidad y las toxicidades de las terapias oncológicas modernas se convierte en el mejor aliado del paciente y del oncólogo, previniendo complicaciones graves y defendiendo siempre decisiones proporcionadas.",
            },
            "tarjetas": [
                card("¿En qué excepciones clínicas puede justificarse terapia sistémica en un paciente oncológico con ECOG 3–4?", "En neoplasias altamente quimiosensibles (linfomas agresivos, leucemias agudas, tumores germinales, CPCP) o tumores sólidos con mutaciones impulsoras tratables con TKI orales eficaces (ej. EGFR/ALK en CPNM)."),
                card("¿Cómo define RECIST 1.1 la respuesta parcial (RP) y la progresión de enfermedad (PE) en lesiones diana?", "RP: reducción >=30 % de la suma de diámetros máximos (hasta 5 lesiones, máx 2/órgano). PE: aumento >=20 % (y >=5 mm absoluto) respecto al nadir o aparición de nuevas lesiones."),
                card("¿Qué herramientas geriátricas recomienda ASCO para predecir toxicidad grado 3–5 por quimioterapia en adultos >=65 años más allá del ECOG?", "Tamizaje de vulnerabilidad (G8 <=14 o VES-13), valoración geriátrica integral y las calculadoras validadas de riesgo de quimiotoxicidad CARG o CRASH."),
                card("¿Qué cuatro clases farmacológicas integran la profilaxis antiemética estándar en quimioterapia altamente emetógena (ej. cisplatino o AC)?", "Antagonista NK1 (aprepitant/fosaprepitant) + antagonista 5-HT3 (ondansetrón/palonosetrón) + dexametasona + olanzapina en dosis baja."),
                card("¿Qué mutación farmacogenética predispone a toxicidad potencialmente letal por 5-FU o capecitabina y cuál es el antídoto en sobredosis/toxicidad precoz?", "Deficiencia de dihidropirimidina deshidrogenasa (DPYD); el antídoto específico de rescate precoz es uridina triacetato."),
                card("¿Por qué debe evitarse oxígeno suplementario a FiO2 alta sin hipoxemia estricta en pacientes tratados previamente con bleomicina?", "Porque la hiperoxia acelera la generación de radicales libres pulmonares y puede precipitar fibrosis intersticial y daño alveolar difuso potencialmente mortal."),
                card("¿Qué indica la aparición de exantema acneiforme en un paciente tratado con inhibidores de EGFR y cómo se maneja?", "No es alergia y se correlaciona con mejor respuesta tumoral; se maneja con fotoprotección, emolientes, doxiciclina oral e hidrocortisona tópica sin suspender precozmente en grados leves."),
                card("¿Cuál es la toxicidad más temida de trastuzumab deruxtecán (T-DXd) y la conducta obligatoria si se confirma grado >=2?", "Enfermedad pulmonar intersticial/neumonitis (~10–15 %); desde grado >=2 sintomático obliga a suspensión DEFINITIVA del fármaco e inicio inmediato de esteroides sistémicos."),
                card("¿Qué tres biomarcadores predicen respuesta a inhibidores de puntos de control inmunitario (anti-PD-1/PD-L1) en tumores sólidos?", "Expresión de PD-L1 (TPS o CPS), inestabilidad microsatelital alta/deficiencia de reparación (MSI-H/dMMR, agnóstico de tumor) y carga mutacional tumoral alta (TMB-H >=10 mut/Mb)."),
                card("¿Cómo afecta la administración simultánea de inhibidores de bomba de protones (IBP) a TKI como dasatinib, erlotinib o pazopanib?", "Al elevar el pH gástrico reducen drásticamente la solubilidad y absorción oral del TKI, provocando concentraciones subterapéuticas y fracaso oncológico."),
                card("¿Qué perfil serológico de hepatitis B es obligatorio antes de iniciar rituximab o quimioterapia inmunosupresora y qué profilaxis se indica si HBsAg es positivo?", "Solicitar HBsAg, anti-HBc total y anti-HBs; si HBsAg+ (o anti-HBc+ con anti-CD20) administrar profilaxis con entecavir o tenofovir hasta 6–18 meses después de concluir la terapia."),
                card("En vigilancia cardio-oncológica (ESC 2022), ¿qué parámetro ecocardiográfico detecta disfunción miocárdica subclínica antes de que caiga la FEVI?", "Una reducción relativa >15 % en la deformación longitudinal global (Global Longitudinal Strain, GLS) acompañada o no de elevación de troponina."),
            ],
            "preguntas": [
                preg(
                    "Mujer de 66 años no fumadora ingresa por disnea y derrame pleural maligno secundario a adenocarcinoma pulmonar estadio IV, con ECOG 3 por síntomas tumorales agudos. La secuenciación rápida reporta deleción del exón 19 de EGFR (ESCAT Nivel I). ¿Cuál es la conducta terapéutica más apropiada?",
                    [
                        "Contraindicar cualquier terapia dirigida y derivar exclusivamente a hospicio porque ECOG 3 excluye todo tratamiento oncológico",
                        "Iniciar osimertinib oral (TKI anti-EGFR de tercera generación) junto con soporte sintomático y drenaje pleural, dada la alta probabilidad de respuesta rápida y mejoría funcional",
                        "Iniciar quimioterapia doble con cisplatino y pemetrexed de forma inmediata ignorando el estado funcional",
                        "Administrar monoterapia con pembrolizumab porque es mejor tolerada que los TKI en tumores con mutación EGFR",
                    ],
                    1,
                    "Los tumores con mutación conductora accionable (EGFR/ALK) son una excepción clásica a la regla del ECOG 3: osimertinib tiene >75–80 % de respuesta y baja toxicidad, logrando rápida recuperación funcional; la inmunoterapia en monoterapia es ineficaz en EGFR mutado.",
                ),
                preg(
                    "Varón de 59 años con cáncer de colon operado inicia adyuvancia con capecitabina + oxaliplatino. A los 10 días del primer ciclo ingresa con mucositis grado 4, diarrea sanguinolenta profusa, neutropenia de 80/µL y fiebre. ¿Qué alteración farmacogenética explica con mayor probabilidad este cuadro?",
                    [
                        "Deficiencia de dihidropirimidina deshidrogenasa (DPYD)",
                        "Polimorfismo rápido de CYP2D6",
                        "Mutación activadora de KRAS G12C",
                        "Déficit de pseudocolinesterasa plasmática",
                    ],
                    0,
                    "La deficiencia parcial o completa de DPYD impide el catabolismo de 5-FU/capecitabina y desencadena toxicidad gastrointestinal y hematológica fulminante desde el primer ciclo.",
                ),
                preg(
                    "Un paciente de 34 años con antecedente de linfoma de Hodgkin curado hace 4 años con esquema ABVD (incluyendo bleomicina) requiere cirugía abdominal electiva. ¿Qué precaución transoperatoria y postoperatoria debes consignar obligatoriamente en tu nota de valoración médica?",
                    [
                        "Mantener FiO2 al 100 % durante toda la cirugía para evitar hipoxia tisular subclínica",
                        "Suspender toda hidratación intravenosa por riesgo de cistitis hemorrágica tardía",
                        "Titular oxígeno a la mínima FiO2 necesaria para mantener SpO2 de 88–92 %, evitando hiperoxia prolongada por riesgo de toxicidad pulmonar desencadenada por bleomicina",
                        "Administrar mesna profiláctico antes de la inducción anestésica",
                    ],
                    2,
                    "La exposición previa a bleomicina sensibiliza el parénquima pulmonar a la toxicidad por radicales libres inducidos por oxígeno elevado, pudiendo desencadenar neumonitis/SDRA letal años después.",
                ),
                preg(
                    "Una paciente de 62 años con cáncer gástrico metastásico recibe pembrolizumab + quimioterapia. En la TC de las 8 semanas una metástasis hepática aumentó 22 % de diámetro, pero la paciente refiere gran mejoría del dolor, recuperó 3 kg de peso y sus marcadores tumorales descendieron. Según criterios iRECIST, ¿qué conducta procede?",
                    [
                        "Suspender inmediatamente la inmunoterapia por progresión confirmada definitiva",
                        "Catalogar como progresión no confirmada (iUPD), continuar inmunoterapia al estar clínicamente estable/mejorando y repetir imagen en 4 a 8 semanas para descartar pseudoprogresión",
                        "Duplicar la dosis de pembrolizumab en el siguiente ciclo",
                        "Realizar ablación hepática urgente sin esperar reevaluación",
                    ],
                    1,
                    "En pacientes clínicamente estables o en mejoría bajo ICI, un crecimiento inicial aislado puede representar pseudoprogresión por infiltrado linfocitario (iUPD) y requiere reevaluación confirmatoria en 4–8 semanas (iRECIST).",
                ),
                preg(
                    "Un varón de 64 años con leucemia mieloide crónica en tratamiento con dasatinib oral pierde su respuesta molecular mayor tras 3 meses sin cambios en la adherencia. En la conciliación medicamentosa destaca el inicio reciente de omeprazol 40 mg cada 12 horas por dispepsia. ¿Cuál es la explicación farmacológica más probable?",
                    [
                        "El omeprazol induce la enzima CYP2C9 destruyendo al dasatinib en el hígado",
                        "El omeprazol desplaza al dasatinib de la albúmina sérica causando neurotoxicidad",
                        "El omeprazol antagoniza directamente al dominio tirosina cinasa de BCR::ABL1",
                        "La supresión ácida sostenida por IBP eleva el pH gástrico y bloquea la solubilidad y absorción oral de dasatinib, generando niveles subterapéuticos",
                    ],
                    3,
                    "Dasatinib (como erlotinib y pazopanib) requiere un medio gástrico ácido para disolverse y absorberse; los IBP reducen drásticamente su exposición sistémica y provocan pérdida de respuesta.",
                ),
                preg(
                    "Una mujer de 55 años con cáncer de mama metastásico HER2-positivo en tratamiento con trastuzumab deruxtecán (T-DXd) acude por tos no productiva de 7 días y disnea de esfuerzo leve (SpO2 92 %); la TC muestra opacidades bilaterales en vidrio despulido y el panel viral/cultivos son negativos. ¿Cuál es el manejo correcto?",
                    [
                        "Suspender DEFINITIVAMENTE T-DXd e iniciar corticosteroides sistémicos de inmediato (prednisona >=1 mg/kg/día o equivalente IV)",
                        "Continuar T-DXd a la misma dosis y añadir únicamente azitromicina por 5 días",
                        "Suspender T-DXd una semana y reanudarlo a dosis plena en cuanto mejore la saturación",
                        "Administrar furosemida IV y observar sin esteroides porque T-DXd solo causa congestión cardiaca",
                    ],
                    0,
                    "La neumonitis intersticial inducida por T-DXd tiene mortalidad significativa si se retrasa el esteroide o se reintroduce el fármaco: desde grado >=2 (sintomática) está indicada la suspensión permanente y corticoterapia inmediata.",
                ),
                preg(
                    "Un varón de 68 años con linfoma difuso de células B grandes iniciará R-CHOP (rituximab + quimioterapia). Su panel viral basal reporta HBsAg negativo, anti-HBc total POSITIVO y anti-HBs negativo, con transaminasas normales. ¿Cuál es la conducta correcta antes del primer ciclo?",
                    [
                        "No requiere ninguna medida antiviral porque el HBsAg negativo descarta por completo riesgo de reactivación",
                        "Vacunar contra hepatitis B y retrasar el R-CHOP 6 meses hasta seroconversión",
                        "Iniciar profilaxis antiviral con entecavir o tenofovir antes de rituximab y mantenerla hasta 12–18 meses después de concluir la terapia anti-CD20",
                        "Tratar solo si el paciente desarrolla ictericia y bilirrubina >5 mg/dL",
                    ],
                    2,
                    "Los pacientes con infección resuelta (HBsAg-/anti-HBc+) tratados con anticuerpos anti-CD20 (rituximab) tienen alto riesgo (>10–20 %) de reactivación fulminante de VHB y requieren profilaxis antiviral obligatoria prolongada.",
                ),
                preg(
                    "¿Cuál de los siguientes esquemas antieméticos cumple el estándar actual de las guías ASCO/MASCC para un paciente que iniciará quimioterapia con cisplatino en dosis alta (alto riesgo emetógeno)?",
                    [
                        "Metoclopramida 10 mg VO únicamente por razón necesaria si presenta vómito",
                        "Ondansetrón en monoterapia 30 minutos antes de la infusión",
                        "Dexametasona aislada por 3 días sin otros antieméticos",
                        "Esquema cuádruple: antagonista NK1 (aprepitant/fosaprepitant) + antagonista 5-HT3 + dexametasona + olanzapina",
                    ],
                    3,
                    "La quimioterapia altamente emetógena (cisplatino, antraciclina/ciclofosfamida) exige profilaxis cuádruple desde el día 1 integrando NK1, 5-HT3, dexametasona y olanzapina.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta R3: oncología de precisión y seguridad transversal en piso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te interconsultan por una mujer de 67 años ingresada por derrame pleural derecho maligno y dolor costal. La biopsia pleural confirma adenocarcinoma pulmonar con deleción del exón 19 de EGFR; su ECOG actual es 3 debido a la disnea y al dolor mal controlado, pero hace 3 semanas caminaba 30 minutos diarios (ECOG 0). ¿Cuál es tu enfoque inicial respecto al tratamiento sistémico?",
                        "opciones": [
                            {"t": "Descartar toda terapia oncológica porque un ECOG 3 contraindica de manera absoluta cualquier fármaco antineoplásico", "ok": False, "ir": "n1", "fb": "Error de cierre rígido: el deterioro es agudo y secundario a un tumor con mutación conductora accionable (EGFR), donde un TKI oral tiene alta probabilidad de rescate funcional."},
                            {"t": "Coordinar drenaje pleural y analgesia óptima mientras se inicia osimertinib oral (TKI anti-EGFR), explicando que las mutaciones driver son excepción clave a la regla de ECOG 3", "ok": True, "ir": "n2", "fb": "Excelente juicio clínico R3: distinguiste fragilidad basal de deterioro tumoral reversible y aplicaste medicina de precisión de alto impacto."},
                            {"t": "Iniciar quimioterapia intensiva con cisplatino + pemetrexed sin esperar control sintomático", "ok": False, "ir": "n1", "fb": "Incorrecto: la quimioterapia con platino en ECOG 3 conlleva alta toxicidad y es inferior a osimertinib como primera línea en CPNM con EGFR mutado."},
                        ],
                    },
                    "n2": {
                        "texto": "Al revisar sus medicamentos previos antes de iniciar osimertinib, observas que toma fenitoína por crisis epilépticas antiguas y presenta un QTc basal de 475 ms con potasio de 3.1 mEq/L y magnesio de 1.4 mg/dL. ¿Qué intervención farmacológica de Medicina Interna es prioritaria?",
                        "opciones": [
                            {"t": "Mantener fenitoína porque no interfiere con TKI orales e iniciar osimertinib sin corregir electrolitos", "ok": False, "ir": "n2", "fb": "Doble peligro: fenitoína es inductor potente de CYP3A4 (desploma niveles de osimertinib) y la hipokalemia/hipomagnesemia con QTc limítrofe predisponen a torsades de pointes."},
                            {"t": "Cambiar fenitoína a un anticonvulsivo sin inducción enzimática (ej. levetiracetam) en acuerdo con Neurología, reponer potasio y magnesio y vigilar ECG seriado", "ok": True, "ir": "n3", "fb": "Impecable conciliación farmacológica: evitaste el fracaso terapéutico por inducción de CYP3A4 y blindaste a la paciente contra arritmias por prolongación de QTc."},
                            {"t": "Suspender abruptamente fenitoína sin sustituto y añadir amiodarona profiláctica", "ok": False, "ir": "n2", "fb": "Peligroso: suspender bruscamente arriesga estatus epiléptico y amiodarona prolonga aún más el QTc e inhibe CYP3A4."},
                        ],
                    },
                    "n3": {
                        "texto": "Cuatro meses después la paciente está en ECOG 1 con respuesta parcial excelente, pero acude a consulta por exantema papulopustuloso grado 2 en cara y tórax superior sin fiebre ni afección mucosa. Ella teme ser 'alérgica' y quiere suspender definitivamente el osimertinib. ¿Cómo la orientas?",
                        "opciones": [
                            {"t": "Confirmar alergia grave y suspender definitivamente todos los inhibidores de EGFR", "ok": False, "ir": "n3", "fb": "Incorrecto: el exantema acneiforme es un efecto esperado de clase por bloqueo de EGFR en queratinocitos, no una hipersensibilidad alérgica."},
                            {"t": "Explicar que es una toxicidad dermatológica esperada de clase (no alergia), iniciar doxiciclina oral, hidrocortisona tópica, emolientes y fotoprotección, y mantener seguimiento estrecho sin suspender definitivamente el TKI", "ok": True, "ir": "fin", "fb": "Manejo experto de toxicidad dirigida: preservaste un tratamiento vital y controlaste efectivamente la calidad de vida dermatológica."},
                            {"t": "Indicar antihistamínico oral aislado y peróxido de benzoilo en gel irritante", "ok": False, "ir": "n3", "fb": "Los tópicos antiacné convencionales (retinoides/peróxido de benzoilo) agravan la xerosis e inflamación del exantema por anti-EGFR."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia. Integraste oncología de precisión, excepción funcional de TKI, conciliación de interacciones CYP3A4/QTc y manejo proactivo de toxicidades dirigidas.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCO — Practical Assessment and Management of Vulnerabilities in Older Patients Receiving Systemic Cancer Therapy (Dale W et al., JCO)", "anio": 2023, "url": "https://ascopubs.org/doi/10.1200/JCO.23.00933"},
                {"nombre": "ESMO — Scale for Clinical Actionability of Molecular Targets (ESCAT) & Precision Oncology Guidelines", "anio": 2024, "url": "https://www.esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-precision-medicine"},
                {"nombre": "ESC — 2022 Guidelines on Cardio-Oncology (Lyon AR et al., Eur Heart J)", "anio": 2022, "url": "https://academic.oup.com/eurheartj/article/43/41/4229/6673995"},
                {"nombre": "ASCO — Antiemetics Guideline Update (Hesketh PJ et al., JCO)", "anio": 2020, "url": "https://ascopubs.org/doi/10.1200/JCO.20.01296"},
                {"nombre": "ASCO — Hepatitis B Virus Screening and Management for Patients With Cancer Prior to Therapy (Hwang JP et al., JCO)", "anio": 2020, "url": "https://ascopubs.org/doi/10.1200/JCO.20.01757"},
            ],
        },
        # =====================================================================
        # TEMA 2: Toxicidades por inmunoterapia (irAEs) y terapia celular
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b5-toxicidades-inmunoterapia-crs",
            "titulo": "Toxicidades por inmunoterapia (irAEs) y terapia celular",
            "subtitulo": "Manejo con esteroides e inmunosupresión de colitis, hepatitis, neumonitis, miocarditis (3M), endocrinopatías, CRS e ICANS (ASTCT)",
            "anio": "R3",
            "bloque": 5,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Algoritmos de manejo de eventos adversos inmunomediados (colitis, hepatitis, neumonitis, miocarditis, endocrinopatías) y síndrome de liberación de citocinas/ICANS",
            "minutos": 20,
            "preguntaInicial": "Acude a urgencias un varón de 63 años en tratamiento con ipilimumab más nivolumab por melanoma metastásico con ptosis palpebral nueva, debilidad proximal, CPK de 4,800 U/L, troponina I de 1,420 ng/L y bloqueo AV de segundo grado: ¿qué síndrome mortal estás presenciando, qué fármaco debes infundir de inmediato y por qué no debes esperar la resonancia cardiaca?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La expansión de los inhibidores de puntos de control inmunitario (ICI), los anticuerpos biespecíficos y la terapia con células CAR-T transformó el pronóstico de neoplasias avanzadas, pero introdujo emergencias inmunoinflamatorias inéditas en Medicina Interna. Los eventos adversos inmunomediados (irAEs) imitan infecciones o progresión tumoral en cualquier órgano, y en miocarditis, neumonitis o síndrome de liberación de citocinas cada hora define la sobrevida del paciente.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología, cinética temporal y principios generales de gradación CTCAE en irAEs",
                        "rotulos": [
                            "Mecanismos inmunológicos y riesgo por combinación",
                            "Ventanas temporales típicas y toxicidades tardías",
                            "Algoritmo general de esteroides por grado CTCAE",
                            "Reglas de descenso, profilaxis y reexposición (rechallenge)",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-iraes-crs",
                            "Esquema de manejo de toxicidades inmunomediadas (irAEs) por órgano y protocolos ASTCT de CRS e ICANS.",
                        ),
                        "puntos": [
                            "Los eventos adversos inmunomediados surgen por pérdida de autotolerancia periférica con activación de linfocitos T autorreactivos, liberación de citocinas proinflamatorias (IFN-gamma, TNF-alfa, IL-6 e IL-17) y producción de autoanticuerpos contra antígenos compartidos entre tumor y tejido sano. La monoterapia anti-PD-1/PD-L1 provoca toxicidad grado 3–4 en 15–20 %, mientras que el bloqueo combinado anti-CTLA-4 más anti-PD-1 (ipilimumab/nivolumab) eleva la toxicidad grave al 55–60 % y acelera su aparición.",
                            "Aunque cada órgano exhibe ventanas temporales características —piel en semanas 2–4, colitis en semanas 6–8, hepatitis y endocrinopatías en semanas 6–12, neumonitis o nefritis en meses 2–6—, una regla de oro en Medicina Interna es que un irAE puede manifestarse tras la primera infusión o incluso meses después de haber suspendido el ICI por la ocupación prolongada del receptor PD-1 y la memoria inmunológica de células T.",
                            "Las guías ASCO, ESMO y NCCN estructuran el manejo por grado CTCAE v5.0: en grado 1 suele continuarse el ICI con vigilancia estrecha, EXCEPTUANDO toxicidades cardiacas, neurológicas y hematológicas graves que exigen suspensión inmediata desde la sospecha; en grado 2 se suspende temporalmente e inicia prednisona oral 0.5–1 mg/kg/día; en grados 3–4 se hospitaliza con metilprednisolona 1–2 mg/kg/día IV y se indica suspensión definitiva en grado 4.",
                            "Evita dos errores frecuentes en piso que precipitan recaídas o sepsis: primero, suspender esteroides demasiado rápido (el descenso debe durar mínimo 4–6 semanas tras mejorar a grado <=1 para evitar rebote inflamatorio); segundo, olvidar profilaxis contra Pneumocystis jirovecii (TMP-SMX) cuando se prevén >=20 mg/día de prednisona durante >=4 semanas, junto con gastroprotección, control glucémico y tamizaje de hepatitis B y tuberculosis latente (IGRA) antes de escalar a biológicos.",
                        ],
                    },
                    {
                        "titulo": "Colitis y hepatitis inmunomediadas: diagnóstico diferencial y rescate en refractarios",
                        "rotulos": [
                            "Abordaje diagnóstico y endoscópico de la colitis por ICI",
                            "Escalamiento precoz a infliximab o vedolizumab en colitis",
                            "Evaluación de la hepatitis inmunomediada y diagnóstico diferencial",
                            "Manejo de hepatitis refractaria y contraindicación de infliximab",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-inmunoterapia-iraes-crs",
                            "Flujograma clínico de colitis, neumonitis, miocarditis, endocrinopatías por ICI y manejo de CRS e ICANS en terapia celular.",
                        ),
                        "puntos": [
                            "La colitis inmunomediada (más frecuente y severa con anti-CTLA-4) se gradúa por evacuaciones sobre el basal: G1 (<4 adicionales), G2 (4–6 o dolor abdominal/moco) y G3–4 (>=7, incontinencia, sangrado, fiebre o riesgo de perforación). Descarta siempre Clostridioides difficile, coprocultivos y citomegalovirus; la calprotectina fecal apoya inflamación activa y la colonoscopia o sigmoidoscopia temprana en G>=2 detecta úlceras profundas que predicen resistencia a esteroides.",
                            "En colitis grado 2 suspende el ICI e inicia prednisona 1 mg/kg/día VO; en grados 3–4 hospitaliza con hidratación y metilprednisolona 1–2 mg/kg/día IV. Si no existe mejoría clínica clara dentro de las primeras 48–72 horas —o desde el inicio ante úlceras profundas extensas— escala precozmente a infliximab (5 mg/kg IV, descartando perforación, sepsis y TB latente) o vedolizumab (300 mg IV, anti-integrina alfa4-beta7 intestinal ideal si coexiste hepatitis o infección).",
                            "La hepatitis inmunomediada suele cursar asintomática y detectarse en laboratorios previos al ciclo (G2: AST/ALT 3–5x LSN o bilirrubina 1.5–3x; G3: 5–20x o bilirrubina 3–10x; G4: >20x o falla hepática). Es diagnóstico de exclusión frente a progresión metastásica, virus hepatotropos (VHA-VHE, CMV/VEB), trombosis portal, obstrucción biliar y lesión hepática por fármacos (DILI); en casos atípicos o refractarios, la biopsia muestra infiltrado lobulillar CD8+ y granulomas en anillo de fibrina.",
                            "En hepatitis grado 2 suspende el ICI e inicia prednisona 0.5–1 mg/kg/día; en grados 3–4 administra metilprednisolona 1–2 mg/kg/día IV (suspensión definitiva en grado 4). Si las transaminasas no descienden tras 48–72 horas, la segunda línea de elección es **micofenolato de mofetilo** (500–1,000 mg c/12 h), considerando tacrolimus o globulina antitimocítica en casos fulminantes; regla absoluta: **infliximab está CONTRAINDICADO en hepatitis por ICI** por riesgo de hepatotoxicidad idiosincrásica grave.",
                        ],
                    },
                    {
                        "titulo": "Neumonitis inmunomediada y toxicidades de órgano sólido (nefritis y piel grave)",
                        "rotulos": [
                            "Patrones tomográficos y diagnóstico diferencial de neumonitis",
                            "Manejo de neumonitis G2–G4 y rescate en casos refractarios",
                            "Nefritis tubulointersticial aguda (NTIA) y rol de los IBP",
                            "Farmacodermias ampollosas graves (SJS/NET y DRESS)",
                        ],
                        "puntos": [
                            "La neumonitis por ICI es responsable del mayor porcentaje (~35 %) de muertes asociadas a monoterapia anti-PD-1/PD-L1, especialmente en cáncer pulmonar, radiación torácica previa o EPID subyacente. Debuta con tos seca, disnea progresiva e hipoxemia; la tomografía de alta resolución revela patrones de neumonía organizada (consolidaciones periféricas), vidrio despulido difuso (NSIP), nódulos centrolobulillares (neumonitis por hipersensibilidad) o daño alveolar difuso/SDRA en presentaciones fulminantes.",
                            "Ante neumonitis grado >=2 suspende el ICI y descarta activamente neumonía bacteriana, oportunistas (PJP, CMV, hongos), linfangitis carcinomatosa y tromboembolia pulmonar mediante broncoscopia con lavado broncoalveolar si el estado respiratorio lo permite, sin retrasar antibióticos empíricos. Grado 2 recibe prednisona 1–2 mg/kg/día; grados 3–4 exigen suspensión definitiva y metilprednisolona 1–2 mg/kg/día IV, añadiendo infliximab, inmunoglobulina IV, micofenolato o tocilizumab si no responde en 48 horas.",
                            "La lesión renal aguda inmunomediada (2–5 %) corresponde en >80 % a nefritis tubulointersticial aguda (NTIA) y suele precipitarse por exposición concomitante a fármacos que rompen tolerancia tubular —especialmente **inhibidores de bomba de protones (IBP)**, AINEs y betalactámicos—. Cursa con elevación subaguda de creatinina, piuria estéril y cilindros leucocitarios; exige suspender el ICI y todo IBP/nefrotóxico e iniciar prednisona 0.5–1 mg/kg/día (o IV en G3–4), reservando biopsia para sospecha glomerular.",
                            "Aunque el prurito y el exantema maculopapular grado 1–2 responden a emolientes, antihistamínicos y esteroides tópicos, identifica de inmediato las banderas rojas cutáneas graves: afección de mucosas, dolor cutáneo intenso, vesículas o ampollas, signo de Nikolsky, eosinofilia o daño orgánico sistémico (síndrome de Stevens-Johnson/NET, DRESS o penfigoide ampolloso). Estas entidades obligan a suspensión definitiva inmediata del ICI, metilprednisolona 1–2 mg/kg/día IV y co-manejo dermatológico especializado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 58 años bajo nivolumab presenta hepatitis inmunomediada G3 (ALT 840 U/L, bilirrubina 3.8 mg/dL). Tras 72 h de metilprednisolona 2 mg/kg/día IV sube a 1,100 U/L. Tu residente propone infliximab. ¿Qué corriges y qué indicas?",
                            "respuesta": "Detienes infliximab porque está CONTRAINDICADO en hepatitis inmunomediada por riesgo de hepatotoxicidad idiosincrásica grave; en su lugar inicias micofenolato de mofetilo (500–1,000 mg c/12 h VO/IV) como inmunosupresor de segunda línea y consideras biopsia hepática.",
                        },
                    },
                    {
                        "titulo": "Miocarditis, toxicidades neurológicas y el síndrome de superposición '3M'",
                        "rotulos": [
                            "Presentación precoz y diagnóstico de miocarditis por ICI",
                            "Síndrome de superposición 3M: Miocarditis-Miositis-Miastenia",
                            "Pulsos de metilprednisolona y rescate con abatacept/ruxolitinib",
                            "Encefalitis autoinmune y polineuropatía tipo Guillain-Barré",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-iraes-crs",
                            "Protocolo de respuesta rápida ante la tríada 3M (miocarditis-miositis-miastenia) y toxicidades neurológicas graves por ICI.",
                        ),
                        "puntos": [
                            "La miocarditis por ICI tiene baja incidencia (0.5–1 %) pero la mayor letalidad de todos los irAEs (30–50 %). Debuta precozmente (mediana ~30 días, riesgo duplicado en terapia dual) con disnea, dolor torácico, fatiga extrema, bloqueos auriculoventriculares de alto grado, arritmias ventriculares o choque cardiogénico. Hasta el 50 % conserva **FEVI preservada inicialmente**, por lo que un ecocardiograma normal nunca la descarta ante troponina elevada (preferir troponina I frente a miositis) y alteraciones del ECG.",
                            "Hasta en 25–30 % coexiste el **síndrome de superposición '3M' (Miocarditis + Miositis + Miastenia gravis)** con mortalidad >50 % por falla ventilatoria y arritmias súbitas. Ante sospecha de cualquiera de los tres pilares en un usuario de ICI, busca activamente los otros dos mediante troponina I, ECG, CPK, anticuerpos anti-receptor de acetilcolina y medición seriada de capacidad vital forzada (CVF) y fuerza inspiratoria negativa (NIF) para anticipar intubación.",
                            "Ante sospecha clínica fundada de miocarditis —descartando síndrome coronario agudo sin demorar tratamiento— suspende DEFINITIVAMENTE la inmunoterapia, ingresa a telemetría/UCI e infunde **pulsos de metilprednisolona 1,000 mg IV/día durante 3 días** SIN esperar resonancia cardiaca ni biopsia endomiocárdica. Si no estabiliza en 24 horas escala a **abatacept** (proteína de fusión CTLA-4-Ig), ruxolitinib, micofenolato o ATG, sumando obligatoriamente IGIV o plasmaféresis desde el inicio si coexiste miastenia grave.",
                            "Las neurotoxicidades graves requieren suspensión precoz e inmunosupresión agresiva. La encefalitis inmunomediada cursa con confusión subaguda, amnesia o crisis convulsivas con pleocitosis linfocitaria en LCR: administra aciclovir empírico hasta PCR VHS negativa junto con pulsos de metilprednisolona +/- IGIV o rituximab. La polineuropatía desmielinizante tipo Guillain-Barré inducida por ICI se trata con IGIV o recambio plasmático **combinado con corticosteroides IV** (a diferencia del Guillain-Barré idiopático).",
                        ],
                    },
                    {
                        "titulo": "Endocrinopatías inmunomediadas: hipofisitis, tiroiditis, adrenalitis y diabetes fulminante",
                        "rotulos": [
                            "Regla de daño glandular permanente y sustitución hormonal",
                            "Hipofisitis e insuficiencia suprarrenal: orden de reposición",
                            "Tiroiditis bifásica destructiva frente a enfermedad de Graves",
                            "Diabetes mellitus tipo 1 fulminante inducida por ICI",
                        ],
                        "puntos": [
                            "Las endocrinopatías por ICI siguen un paradigma distinto al resto de los irAEs: la destrucción inflamatoria glandular suele ser **irreversible**, los corticosteroides en dosis altas generalmente NO restauran la función endocrina (salvo compresión del quiasma óptico o crisis suprarrenal), el tratamiento central es **sustitución hormonal fisiológica de por vida**, y en la mayoría de los casos puede continuarse o reanudarse el ICI tras estabilizar al paciente.",
                            "La hipofisitis es característica de anti-CTLA-4 (hasta 10 %) y debuta con cefalea intensa, astenia profunda, náusea, hipotensión e hiponatremia. Se confirma con cortisol matutino, ACTH, TSH, T4 libre, LH/FSH y RM hipofisaria, revelando déficit corticotropo y tirotropo. Norma inviolable de seguridad: ante insuficiencia suprarrenal e hipotiroidismo coexistentes, **inicia SIEMPRE hidrocortisona ANTES de levotiroxina**, porque la levotiroxina acelera el catabolismo del cortisol y precipita crisis suprarrenal letal.",
                            "La disfunción tiroidea (10–20 % con anti-PD-1/PD-L1) se presenta habitualmente como tiroiditis destructiva bifásica silenciosa: tirotoxicosis transitoria inicial (TSH suprimida, T4L alta, baja captación) controlada únicamente con betabloqueadores (propranolol; metimazol es ineficaz), seguida en 4–8 semanas por hipotiroidismo permanente tratado con levotiroxina (25–50 µg/día iniciales en ancianos/cardiópatas). La adrenalitis primaria (ACTH elevada, cortisol bajo, hiperkalemia) exige hidrocortisona más fludrocortisona.",
                            "La diabetes tipo 1 autoinmune por ICI (<1 %, anti-PD-1/PD-L1) es extraordinariamente fulminante: ~70 % debutan directamente en cetoacidosis diabética grave con hiperglucemia severa, **péptido C indetectable** y HbA1c llamativamente normal o limítrofe por la rapidez de destrucción de células beta. Se trata con protocolo estándar de CAD e insulinoterapia basal-bolo permanente; los esteroides están contraindicados porque no rescatan la célula beta y agravan la descompensación metabólica.",
                        ],
                    },
                    {
                        "titulo": "Terapia celular CAR-T y biespecíficos: manejo de CRS e ICANS según Consenso ASTCT",
                        "rotulos": [
                            "Fisiopatología y gradación ASTCT del CRS",
                            "Tratamiento dirigido del CRS: tocilizumab, esteroides y sepsis",
                            "Reconocimiento precoz y escala ICE en neurotoxicidad (ICANS)",
                            "Manejo de ICANS, barrera hematoencefálica y citopenias tardías",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-inmunoterapia-iraes-crs",
                            "Gradación ASTCT del síndrome de liberación de citocinas (CRS) y protocolo escalonado de tocilizumab y corticosteroides en ICANS.",
                        ),
                        "puntos": [
                            "El síndrome de liberación de citocinas (CRS) aparece entre los días 1 y 14 tras infusión CAR-T o dosis iniciales escalonadas de BiTEs por activación masiva de células T y macrófagos con liberación de IL-6, IFN-gamma e IL-1. El consenso ASTCT 2019 lo gradúa desde fiebre >=38 °C: G1 (solo fiebre), G2 (hipotensión sin vasopresor y/o O2 nasal <=6 L/min), G3 (1 vasopresor y/o alto flujo/mascarilla reservorio) y G4 (>=2 vasopresores y/o ventilación con presión positiva).",
                            "Como el CRS es clínicamente indistinguible de choque séptico neutropénico, todo paciente febril post-CAR-T requiere hemocultivos inmediatos y antibióticos antipseudomónicos IV empíricos. El pilar terapéutico es **tocilizumab** (anti-IL-6R, 8 mg/kg IV en 1 h, máx 800 mg, repetible c/8 h hasta 3–4 dosis) desde CRS G2 (o G1 persistente/frágil) sin afectar la eficacia antitumoral CAR-T; si no responde o es G3–4 se añade dexametasona IV (10 mg c/6–12 h), y en refractarios anakinra o siltuximab.",
                            "La neurotoxicidad asociada a células efectoras inmunes (ICANS, días 4–10) deriva de disfunción endotelial y disrupción de la barrera hematoencefálica. Debuta sutilmente con **disgrafía** (deterioro caligráfico), afasia expresiva, inatención y confusión, pudiendo progresar a crisis, coma y edema cerebral fulminante. Se vigila cada 8–12 h con la escala **ICE** (0–10 puntos: orientación 4, nominación 3, orden 1, escritura 1 y cuenta regresiva 1), donde <=6 o crisis/edema definen grados 2–4 ASTCT.",
                            "Clave farmacocinética crítica: **tocilizumab NO cruza la barrera hematoencefálica** y al elevar IL-6 libre puede empeorar el ICANS aislado. En ICANS sin CRS activo la primera línea son **corticosteroides** (dexametasona 10 mg IV c/6 h en G2–3; metilprednisolona 1 g/día en G4 o edema cerebral) más profilaxis anticonvulsiva con levetiracetam y anakinra en refractarios. Tras el alta vigila citopenias prolongadas (ICAHT), hipogammaglobulinemia, síndrome tipo HLH (IEC-HS) e infecciones oportunistas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 54 años al día +6 post-CAR-T anti-CD19 está afebril y normotenso (sin CRS activo), pero presenta afasia motora e incapacidad para escribir su nombre (ICE 5/10, ICANS G2). ¿Primera línea y por qué evitar tocilizumab aislado?",
                            "respuesta": "Iniciar dexametasona 10 mg IV cada 6 horas + levetiracetam con neurovigilancia estrecha. No administrar tocilizumab aislado porque no cruza la barrera hematoencefálica y puede elevar IL-6 libre agravando el ICANS sin CRS concurrente.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen terapéutico rápido de irAEs graves y toxicidades CAR-T",
                    "columnas": ["Toxicidad", "Diagnóstico / Escala clave", "1.ª línea inmediata", "Rescate refractario / Trampa crítica"],
                    "filas": [
                        ["Colitis por ICI", "Descartar C. difficile/CMV; colonoscopia si >=G2", "Prednisona 1 mg/kg o Metilpred 1–2 mg/kg IV", "Infliximab o Vedolizumab a las 48–72 h si sin respuesta"],
                        ["Hepatitis por ICI", "Excluir metástasis, virus (VHA-VHE) y DILI", "Metilprednisolona 1–2 mg/kg IV (G3–4)", "Micofenolato de mofetilo; PROHIBIDO infliximab"],
                        ["Neumonitis por ICI", "TCAR + LBA (excluir infección/TEP/progresión)", "Suspender ICI + Metilpred 1–2 mg/kg IV", "Infliximab, IGIV, MMF o tocilizumab a las 48 h"],
                        ["Miocarditis / 3M", "Troponina I, ECG, CPK, anti-AChR, CVF/NIF", "Metilprednisolona 1,000 mg IV/d x 3 d inmediata", "Abatacept/ruxolitinib (+ IGIV/RPT si miastenia)"],
                        ["CRS (CAR-T/BiTE)", "ASTCT (fiebre + hipotensión/hipoxia); descartar sepsis", "Tocilizumab 8 mg/kg IV (máx 800 mg) +/- Dexa", "Dexametasona IV escalonada, anakinra o siltuximab"],
                        ["ICANS (CAR-T)", "Escala ICE (0–10), disgrafía/afasia, crisis", "Dexametasona 10 mg IV c/6 h + levetiracetam", "Metilpred 1 g/d + anakinra; NO tocilizumab si sin CRS"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar infliximab en una hepatitis inmunomediada refractaria a esteroides (contraindicación estricta por hepatotoxicidad idiosincrásica grave).",
                    "Retrasar los pulsos de metilprednisolona 1,000 mg IV en sospecha de miocarditis por ICI esperando una resonancia cardiaca o creyendo que una FEVI normal descarta el diagnóstico.",
                    "Iniciar levotiroxina antes de sustituir hidrocortisona en un paciente con hipofisitis e insuficiencia suprarrenal secundaria (riesgo de crisis suprarrenal fatal).",
                    "Tratar un ICANS aislado sin CRS con tocilizumab en monoterapia en lugar de dexametasona IV.",
                    "Omitir antibióticos empíricos antipseudomónicos y hemocultivos en un paciente febril post-CAR-T asumiendo que se trata únicamente de CRS.",
                ],
                "perlas": [
                    "Todo síntoma nuevo inexplicado en un paciente expuesto a inmunoterapia en los últimos 6–12 meses es un irAE hasta demostrar lo contrario.",
                    "Ante sospecha de miocarditis por ICI busca siempre la tríada '3M' (miositis con CPK y miastenia con ptosis/diplopía/CVF).",
                    "El descenso esteroideo en irAEs moderados-graves debe durar mínimo 4–6 semanas con profilaxis PJP si >=20 mg/día durante >=4 semanas.",
                    "Las endocrinopatías por ICI suelen ser irreversibles, rara vez requieren esteroides inmunosupresores y permiten continuar el ICI tras sustitución hormonal.",
                    "La disgrafía suele ser el signo clínico más precoz de ICANS en terapia CAR-T y se detecta con la escala ICE.",
                    "En colitis refractaria por ICI con hepatitis concomitante, vedolizumab es el biológico ideal por su selectividad mucosa intestinal.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección del bloque abordaremos el talón de Aquiles de la oncología contemporánea: las toxicidades inmunomediadas por inhibidores de puntos de control y los síndromes hiperinflamatorios de la terapia celular CAR-T y biespecíficos, donde el internista suele ser la primera línea de salvamento.",
                "puentes": [
                    "Iniciemos con las bases inmunopatológicas, las ventanas temporales de los irAEs y el algoritmo general de corticoterapia con sus reglas de descenso y profilaxis.",
                    "A continuación contrastaremos las dos toxicidades digestivas más importantes: colitis y hepatitis inmunomediadas, enfatizando cuándo escalar a biológicos y por qué infliximab está prohibido en hígado.",
                    "Revisaremos después la neumonitis inmunomediada —primera causa de muerte por anti-PD-1—, la nefritis tubulointersticial ligada a IBP y las farmacodermias graves.",
                    "Nos detendremos en la emergencia más letal: la miocarditis por ICI y el síndrome de superposición 3M con miositis y miastenia, además de las neurotoxicidades graves.",
                    "Exploraremos el paradigma distinto de las endocrinopatías inmunomediadas: hipofisitis, tiroiditis bifásica y diabetes tipo 1 fulminante.",
                    "Finalizaremos dominando la gradación ASTCT y el manejo preciso de CRS con tocilizumab e ICANS con corticosteroides en terapia CAR-T y anticuerpos biespecíficos.",
                ],
                "cierre": "Reconocer precozmente un irAE o un síndrome post-CAR-T, excluir infecciones simuladoras y elegir el inmunomodulador exacto para cada órgano marca la diferencia entre la muerte prevenible y una remisión oncológica duradera.",
            },
            "tarjetas": [
                card("¿A partir de qué duración y dosis de esteroides en un irAE está indicada la profilaxis contra Pneumocystis jirovecii (PJP) y cuál es la duración mínima recomendada del descenso?", "Profilaxis PJP (ej. TMP-SMX) si se prevé >=20 mg/día de prednisona durante >=4 semanas; el descenso esteroideo debe durar mínimo 4–6 semanas tras mejorar a <=G1 para evitar rebote."),
                card("¿Qué dos biológicos de segunda línea se indican en colitis por ICI refractaria a esteroides en 48–72 horas y cuándo se prefiere vedolizumab?", "Infliximab (5 mg/kg IV) o vedolizumab (300 mg IV); vedolizumab se prefiere cuando coexiste hepatitis inmunomediada o alto riesgo infeccioso por ser selectivo de la mucosa intestinal."),
                card("¿Por qué está estrictamente CONTRAINDICADO infliximab en hepatitis inmunomediada refractaria a esteroides y qué fármaco se utiliza en su lugar?", "Por su riesgo intrínseco de hepatotoxicidad idiosincrásica y colestasis grave; la segunda línea de elección es micofenolato de mofetilo (500–1,000 mg c/12 h)."),
                card("¿Cuál es la toxicidad responsable del mayor porcentaje de muertes por monoterapia anti-PD-1/PD-L1 y cuál es su manejo en grado 3–4?", "La neumonitis inmunomediada (~35 % de muertes); en G3–4 exige suspensión definitiva del ICI, exclusión infecciosa (LBA si viable) y metilprednisolona 1–2 mg/kg/día IV."),
                card("¿Qué medicamentos concomitantes comunes en Medicina Interna disparan el riesgo de nefritis tubulointersticial aguda (NTIA) en pacientes que reciben ICI?", "Inhibidores de bomba de protones (IBP), AINEs y antibióticos betalactámicos; deben suspenderse de inmediato ante LRA junto con el inicio de esteroides."),
                card("¿Qué tres entidades conforman el síndrome de superposición '3M' asociado a ICI y cuál es su tratamiento inicial inmediato?", "Miocarditis + Miositis + Miastenia gravis; exige suspensión definitiva del ICI y pulsos inmediatos de metilprednisolona 1,000 mg IV/día x 3 días (añadiendo IGIV/plasmaféresis si miastenia y abatacept/ruxolitinib si refractaria)."),
                card("En miocarditis por ICI, ¿un ecocardiograma con FEVI normal descarta el diagnóstico y qué biomarcador cardiaco se prefiere ante miositis coexistente?", "NO descarta el diagnóstico (~50 % debutan con FEVI preservada); se prefiere troponina I sobre troponina T porque esta última puede elevarse falsamente por regeneración muscular esquelética en miositis."),
                card("En hipofisitis inducida por anti-CTLA-4 con déficit simultáneo de ejes corticotropo y tirotropo, ¿qué hormona debe sustituirse obligatoriamente primero y por qué?", "SIEMPRE hidrocortisona ANTES de levotiroxina, porque la levotiroxina acelera el catabolismo del cortisol y puede precipitar una crisis suprarrenal letal."),
                card("¿Cómo se maneja la fase tirotóxica inicial de una tiroiditis destructiva inducida por inhibidores de PD-1?", "Con manejo sintomático mediante betabloqueadores (ej. propranolol) sin antitiroideos (metimazol no sirve porque hay liberación destructiva, no síntesis excesiva), vigilando la transición a hipotiroidismo permanente."),
                card("¿Qué perfil de laboratorio caracteriza a la diabetes mellitus tipo 1 fulminante inducida por ICI y cuál es el papel de los corticosteroides?", "Debut frecuente en CAD grave con péptido C indetectable y HbA1c normal o poco elevada; los esteroides NO la revierten y empeoran la hiperglucemia (requiere insulina basal-bolo de por vida)."),
                card("Según el Consenso ASTCT, ¿qué define CRS grado 2 frente a grado 3 y cuál es el fármaco de primera línea?", "G2: fiebre >=38 °C + hipotensión sin vasopresor y/o O2 cánula <=6 L/min; G3: 1 vasopresor y/o O2 alto flujo/mascarilla. Primera línea: tocilizumab 8 mg/kg IV (máx 800 mg) descartando siempre sepsis."),
                card("¿Qué evalúa la escala ICE en terapia CAR-T y por qué el tratamiento de primera línea del ICANS aislado es dexametasona y NO tocilizumab?", "ICE (0–10 puntos) evalúa orientación, nominación, órdenes, escritura (disgrafía precoz) y atención; tocilizumab no cruza la barrera hematoencefálica y puede elevar IL-6 libre empeorando ICANS aislado."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 61 años en tratamiento con ipilimumab + nivolumab por carcinoma renal metastásico acude por 9 evacuaciones líquidas con sangre al día, fiebre de 38.2 °C y dolor abdominal intenso (colitis G3). La toxina de C. difficile y cultivos son negativos; la sigmoidoscopia muestra úlceras profundas difusas. Tras 72 horas de metilprednisolona 2 mg/kg/día IV persiste con 8 evacuaciones diarias. ¿Cuál es el siguiente paso indicado?",
                    [
                        "Mantener metilprednisolona por 14 días adicionales antes de considerar inmunosupresores",
                        "Agregar infliximab 5 mg/kg IV (o vedolizumab 300 mg IV) de forma precoz tras descartar perforación y tuberculosis latente",
                        "Iniciar loperamida en dosis altas y reiniciar inmunoterapia al día siguiente",
                        "Indicar colectomía subtotal inmediata antes de intentar terapia biológica",
                    ],
                    1,
                    "En colitis inmunomediada refractaria a esteroides IV a las 48–72 horas (y especialmente con úlceras endoscópicas), el escalamiento precoz a infliximab o vedolizumab mejora las tasas de remisión y reduce complicaciones.",
                ),
                preg(
                    "Mujer de 57 años con melanoma tratado con nivolumab presenta en control previo al ciclo 4 ALT de 620 U/L, AST de 540 U/L y bilirrubina total de 3.2 mg/dL, sin síntomas ni metástasis hepáticas nuevas; serologías virales negativas. No responde tras 72 horas de metilprednisolona 2 mg/kg/día IV. ¿Qué inmunosupresor debes agregar?",
                    [
                        "Infliximab 5 mg/kg IV en dosis única",
                        "Azatioprina oral 50 mg/día esperando respuesta en 8 semanas",
                        "Micofenolato de mofetilo 500–1,000 mg cada 12 horas",
                        "Tocilizumab subcutáneo semanal",
                    ],
                    2,
                    "En hepatitis inmunomediada refractaria a esteroides la segunda línea de elección es micofenolato de mofetilo; infliximab está contraindicado por riesgo de hepatotoxicidad idiosincrásica grave.",
                ),
                preg(
                    "Varón de 65 años recibe su segunda dosis de ipilimumab + nivolumab y acude por debilidad proximal de extremidades, ptosis izquierda progresiva y mareo. El ECG muestra bloqueo AV de segundo grado Mobitz II, CPK de 5,400 U/L, troponina I de 1,850 ng/L y ecocardiograma con FEVI de 58 %. ¿Cuál es la conducta inmediata más correcta?",
                    [
                        "Descartar miocarditis porque la FEVI está preservada y solicitar electromiografía ambulatoria",
                        "Suspender definitivamente los ICI, ingresar a telemetría/UCI, iniciar pulsos de metilprednisolona 1,000 mg IV/día de inmediato y evaluar mecánica ventilatoria (CVF/NIF) + IGIV/plasmaféresis por síndrome de superposición 3M",
                        "Iniciar piridostigmina oral aislada y esperar resultado de resonancia cardiaca en 72 horas",
                        "Administrar prednisona 20 mg VO y citar en consulta externa en una semana",
                    ],
                    1,
                    "Presenta la tríada letal '3M' (miocarditis + miositis + miastenia). La FEVI preservada no excluye miocarditis por ICI y los pulsos de metilprednisolona 1 g/d IV se inician de inmediato sin esperar RM ni biopsia.",
                ),
                preg(
                    "Mujer de 52 años tratada con ipilimumab presenta cefalea frontal, astenia severa, PA 86/54 mmHg y sodio de 124 mEq/L. Su laboratorio matutino reporta cortisol 1.8 µg/dL, ACTH <5 pg/mL, TSH 0.4 mUI/L y T4 libre 0.5 ng/dL (baja). ¿Qué diagnóstico integra y en qué orden administras el tratamiento hormonal?",
                    [
                        "Hipofisitis inmunomediada con insuficiencia suprarrenal e hipotiroidismo secundarios; iniciar SIEMPRE hidrocortisona IV/VO primero y añadir levotiroxina posteriormente",
                        "Tiroiditis destructiva aislada; iniciar levotiroxina 100 µg/día inmediatamente sin esteroides",
                        "SIADH paraneoplásico puro; restricción hídrica y tolvaptán sin sustitución hormonal",
                        "Enfermedad de Addison primaria; fludrocortisona sola y metimazol",
                    ],
                    0,
                    "ACTH/cortisol bajos con TSH inapropiadamente baja y T4L baja confirman hipofisitis con panhipopituitarismo parcial; sustituir levotiroxina antes que cortisol precipita crisis suprarrenal aguda.",
                ),
                preg(
                    "Un paciente de 68 años tratado con pembrolizumab por cáncer pulmonar desarrolla creatinina de 2.9 mg/dL (basal 0.9 mg/dL), leucocituria estéril sin bacterias y eosinofilia leve; toma omeprazol crónico. La ecografía descarta obstrucción. ¿Qué combinación de acciones es más adecuada?",
                    [
                        "Mantener pembrolizumab y omeprazol e hidratar con NaCl 0.9 % únicamente",
                        "Suspender pembrolizumab y omeprazol (fármaco disparador de NTIA), e iniciar corticosteroides sistémicos (prednisona 0.5–1 mg/kg/día o metilprednisolona IV)",
                        "Iniciar diálisis de urgencia de inmediato sin esteroides",
                        "Cambiar omeprazol por celecoxib para disminuir la inflamación renal",
                    ],
                    1,
                    "La nefritis tubulointersticial aguda por ICI se asocia fuertemente a exposición concomitante a IBP/AINEs; exige suspender el ICI y el IBP e iniciar corticosteroides sistémicos.",
                ),
                preg(
                    "Una mujer de 60 años en el día +4 tras infusión de células CAR-T anti-CD19 por linfoma refractario presenta fiebre de 39.1 °C, PA 82/48 mmHg que requiere infusión de norepinefrina tras 2 litros de cristaloides y SpO2 88 % que amerita cánula nasal de alto flujo a 40 L/min (sin déficits neurológicos, ICE 10/10). ¿Qué grado de CRS (ASTCT) tiene y cuál es su manejo inmediato?",
                    [
                        "CRS grado 1; solo paracetamol y observación en piso",
                        "CRS grado 2; esperar 48 horas antes de indicar tocilizumab",
                        "CRS grado 3; hemocultivos y antibiótico antipseudomónico IV empírico, tocilizumab 8 mg/kg IV y dexametasona IV en UCI",
                        "ICANS grado 3; levetiracetam solo sin tocilizumab",
                    ],
                    2,
                    "Requerir un vasopresor y/o oxígeno de alto flujo define CRS grado 3 ASTCT; requiere manejo en UCI con exclusión/cobertura de sepsis, tocilizumab 8 mg/kg IV y dexametasona IV.",
                ),
                preg(
                    "Un varón de 49 años al día +7 post-CAR-T ya resolvió su fiebre y está normotenso sin requerir oxígeno, pero enfermería nota que al realizar la prueba ICE escribe líneas ininteligibles (disgrafía), no nombra un bolígrafo ni un reloj y responde con monosílabos (ICE = 4/10). ¿Cuál es el diagnóstico y la primera línea farmacológica?",
                    [
                        "CRS tardío; administrar tocilizumab 8 mg/kg IV en monoterapia",
                        "ICANS grado 2; iniciar dexametasona 10 mg IV cada 6 horas más profilaxis anticonvulsiva con levetiracetam (evitando tocilizumab al no existir CRS concurrente)",
                        "Encefalopatía urémica; hemodiálisis urgente sin esteroides",
                        "Delirium hipoactivo benigno; haloperidol oral sin modificar vigilancia",
                    ],
                    1,
                    "Un puntaje ICE de 3–6 sin crisis ni edema define ICANS grado 2. El tratamiento de primera línea es dexametasona IV y levetiracetam; tocilizumab no cruza la BHE y no está indicado en ICANS aislado.",
                ),
                preg(
                    "Un varón de 64 años con carcinoma hepatocelular en tratamiento con atezolizumab + bevacizumab acude a urgencias por polidipsia súbita de 4 días, vómito, glucemia de 560 mg/dL, pH venoso 7.12, cetonemia elevada, péptido C <0.1 ng/mL y HbA1c de 6.1 %. ¿Qué afirmación es correcta respecto a su manejo?",
                    [
                        "Administrar pulsos de metilprednisolona 1 g/día para rescatar las células beta pancreáticas",
                        "Diagnosticar diabetes tipo 2 descompensada e iniciar metformina al alta",
                        "Suspender definitivamente el tratamiento oncológico porque los esteroides no funcionaron",
                        "Tratar la cetoacidosis diabética con hidratación, potasio e insulina IV e instaurar insulinoterapia basal-bolo permanente, sin administrar esteroides",
                    ],
                    3,
                    "Se trata de diabetes tipo 1 fulminante por anti-PD-L1 (péptido C indetectable y HbA1c baja por instauración aguda). Los esteroides no revierten el daño beta y empeoran la cetoacidosis; el tratamiento es insulina de por vida.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R3: tormenta inmune en piso de Medicina Interna y terapia celular",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te llaman a urgencias por un varón de 62 años con melanoma metastásico que recibió su 2.ª dosis de ipilimumab + nivolumab hace 12 días. Acude por fatiga severa, visión doble intermitente, mialgias en muslos y palpitaciones. PA 112/68 mmHg, FC 44 lpm, ECG con bloqueo AV de 2.º grado Mobitz II nuevo, troponina I de 980 ng/L, CPK 3,900 U/L y ecocardiograma rápido con FEVI 55 %. ¿Cuál es tu acción inmediata prioritaria?",
                        "opciones": [
                            {"t": "Descartar miocarditis porque la FEVI es de 55 % y programar resonancia cardiaca ambulatoria", "ok": False, "ir": "n1", "fb": "Error potencialmente letal: hasta la mitad de las miocarditis por ICI cursan con FEVI preservada al debut y progresan bruscamente a bloqueo completo o choque."},
                            {"t": "Reconocer sospecha de síndrome '3M' (miocarditis + miositis + miastenia), suspender ICI definitivamente, ingresar a telemetría/UCI e iniciar pulsos de metilprednisolona 1,000 mg IV/día de inmediato sin esperar biopsia ni RM", "ok": True, "ir": "n2", "fb": "Decisión que salva vidas: identificaste la tríada 3M, no te engañó la FEVI normal e iniciaste pulsos de esteroide en la primera hora."},
                            {"t": "Iniciar únicamente prednisona 0.5 mg/kg/día VO y dar de alta con marcapasos externo ambulatorio", "ok": False, "ir": "n1", "fb": "Totalmente insuficiente: la miocarditis por ICI requiere hospitalización monitorizada y pulsos IV de 1,000 mg/día de metilprednisolona."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 18 horas en UCI, el paciente desarrolla ptosis bilateral marcada, disfagia a líquidos y caída de su capacidad vital forzada (CVF) a 18 mL/kg, mientras la troponina I continúa ascendiendo a 1,640 ng/L con rachas de taquicardia ventricular no sostenida. ¿Qué combinación terapéutica debes escalar de inmediato?",
                        "opciones": [
                            {"t": "Escalar a abatacept (o ruxolitinib/micofenolato) para la miocarditis refractaria a esteroides, iniciar IGIV o plasmaféresis por la crisis miasténica asociada y asegurar soporte ventilatorio precoz", "ok": True, "ir": "n3", "fb": "Manejo experto de terapia de rescate en 3M refractario: atacaste simultáneamente la miocarditis fulminante y la crisis miasténica con protección de vía aérea."},
                            {"t": "Administrar infliximab 10 mg/kg IV como primera opción para la miocarditis", "ok": False, "ir": "n2", "fb": "Precaución: las dosis altas de infliximab están desaconsejadas en insuficiencia cardiaca/miocarditis grave por riesgo de empeoramiento hemodinámico; se prefiere abatacept, ruxolitinib o MMF."},
                            {"t": "Suspender los esteroides porque la troponina siguió subiendo y observar evolución", "ok": False, "ir": "n2", "fb": "Peligroso: la progresión bioquímica/eléctrica en 24 h exige escalar inmunosupresión, jamás suspenderla."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente te piden apoyo en hematología por otro paciente: mujer de 56 años al día +5 post-CAR-T anti-CD19 que tras resolver un CRS G2 tratado con tocilizumab está afebril y normotensa, pero despierta con afasia motora y disgrafía (ICE 4/10, ICANS G2). El residente de guardia pregunta si debe darle otra dosis de tocilizumab. ¿Qué indicas?",
                        "opciones": [
                            {"t": "Aplicar tocilizumab 8 mg/kg IV inmediatamente porque es el antídoto universal de toda toxicidad post-CAR-T", "ok": False, "ir": "n3", "fb": "Error farmacocinético clásico: tocilizumab no penetra la barrera hematoencefálica y puede elevar IL-6 libre agravando el ICANS aislado."},
                            {"t": "Indicar dexametasona 10 mg IV cada 6 horas + levetiracetam y vigilancia neurológica seriada con escala ICE, explicando que tocilizumab no está indicado en ICANS sin CRS activo", "ok": True, "ir": "fin", "fb": "Respuesta impecable basada en el Consenso ASTCT: protegiste el SNC con corticoterapia y profilaxis anticonvulsiva evitando empeoramiento por tocilizumab."},
                            {"t": "No indicar fármacos y repetir la escala ICE en 24 horas", "ok": False, "ir": "n3", "fb": "Demorar el esteroide en ICANS G2 permite la progresión rápida a estatus epiléptico o edema cerebral letal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Guardia superada con nivel experto. Controlaste una miocarditis/síndrome 3M fulminante con pulsos y rescate dirigido, y aplicaste el algoritmo exacto ASTCT para distinguir el manejo del CRS frente al ICANS.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCO — Management of Immune-Related Adverse Events in Patients Treated With Immune Checkpoint Inhibitor Therapy (Schneider BJ et al., JCO)", "anio": 2021, "url": "https://ascopubs.org/doi/10.1200/JCO.21.01440"},
                {"nombre": "ESMO — Management of Toxicities From Immunotherapy: ESMO Clinical Practice Guideline (Haanen J et al., Ann Oncol)", "anio": 2022, "url": "https://www.annalsofoncology.org/article/S0923-7534(22)04187-4/fulltext"},
                {"nombre": "ASTCT — Consensus Grading for Cytokine Release Syndrome and Neurologic Toxicity Associated With Immune Effector Cells (Lee DW et al., Biol Blood Marrow Transplant)", "anio": 2019, "url": "https://www.astctjournal.org/article/S1083-8791(18)31691-4/fulltext"},
                {"nombre": "ASCO — Management of Immune-Related Adverse Events in Patients Treated With Chimeric Antigen Receptor (CAR) T-Cell Therapy (Santomasso BD et al., JCO)", "anio": 2021, "url": "https://ascopubs.org/doi/10.1200/JCO.21.01992"},
            ],
        },
        # =====================================================================
        # TEMA 3: Anticoagulación compleja y trombosis asociada a cáncer
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b5-anticoagulacion-trombosis-cancer",
            "titulo": "Anticoagulación compleja y trombosis asociada a cáncer",
            "subtitulo": "Escala de Khorana, selección de ACOD frente a HBPM en CAT, escenarios de alta complejidad, reversión de sangrado mayor y medicina perioperatoria",
            "anio": "R3",
            "bloque": 5,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Profilaxis y tratamiento de trombosis asociada a cáncer (ACOD vs HBPM), manejo en trombocitopenia e insuficiencia renal, reversión específica y reinicio seguro",
            "minutos": 20,
            "preguntaInicial": "Un varón de 64 años con cáncer gástrico irresecable en quimioterapia desarrolla tromboembolia pulmonar segmentaria bilateral y plaquetas de 38,000/µL: ¿eliges ACOD o HBPM, cómo ajustas la intensidad de anticoagulación a su cifra plaquetaria y cuál sería tu protocolo de reversión si presentara hemorragia digestiva masiva?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La tromboembolia venosa constituye la segunda causa de muerte en cáncer después de la progresión tumoral, coexistiendo con el mayor riesgo hemorrágico de toda la Medicina Interna. Elegir con precisión entre ACOD y HBPM, navegar la trombocitopenia inducida por quimioterapia, reconocer contraindicaciones absolutas de los ACODs, ejecutar protocolos de reversión de sangrado mayor en minutos y definir el reinicio seguro son destrezas definitorias del residente R3.",
                "secciones": [
                    {
                        "titulo": "Epidemiología, fisiopatología y profilaxis primaria de TEV en cáncer (escala de Khorana)",
                        "rotulos": [
                            "Estado hipercoagulable tumoral y factores terapéuticos",
                            "Cálculo e interpretación de la escala de Khorana",
                            "Profilaxis primaria ambulatoria: ensayos AVERT y CASSINI",
                            "Tromboprofilaxis hospitalaria y posquirúrgica extendida",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-anticoag-cancer",
                            "Algoritmo integrado de profilaxis (Khorana), selección ACOD frente a HBPM en CAT y protocolos de reversión de sangrado mayor.",
                        ),
                        "puntos": [
                            "Las neoplasias malignas multiplican 4–7 veces el riesgo de TEV mediante expresión tumoral de factor tisular y micropartículas procoagulantes, activación plaquetaria directa, formación de trampas extracelulares de neutrófilos (NETs), compresión venosa extrínseca e inmovilidad. A ello se suman catéteres venosos centrales, cirugía mayor y agentes trombogénicos: cisplatino, inmunomoduladores en mieloma (talidomida, lenalidomida y pomalidomida con dexametasona), anti-VEGF, tamoxifeno y agentes estimulantes de eritropoyesis.",
                            "En pacientes ambulatorios con tumores sólidos o linfoma que inician quimioterapia sistémica, la **escala de Khorana** estratifica riesgo trombótico: sitio de muy alto riesgo (+2: estómago o páncreas) o alto riesgo (+1: pulmón, linfoma, ginecológico, vejiga o testículo), plaquetas prequimioterapia >=350,000/µL (+1), hemoglobina <10 g/dL o eritropoyetina (+1), leucocitos >11,000/µL (+1) e IMC >=35 kg/m2 (+1). Un puntaje >=2 predice ~9–11 % de TEV a seis meses.",
                            "Con base en los ensayos aleatorizados AVERT (apixabán 2.5 mg c/12 h) y CASSINI (rivaroxabán 10 mg/día), las guías ASCO 2023, ISTH y ASH sugieren ofrecer tromboprofilaxis primaria ambulatoria con ACOD (o HBPM) hasta 6 meses en pacientes con Khorana >=2 sin alto riesgo hemorrágico ni interacciones farmacológicas mayores. En mieloma tratado con inmunomoduladores se emplean IMPEDE VTE o SAVED (aspirina en riesgo bajo; HBPM o apixabán en alto riesgo).",
                            "Todo paciente oncológico hospitalizado por enfermedad médica aguda y movilidad reducida requiere tromboprofilaxis farmacológica (HBPM o fondaparinux) salvo sangrado activo o plaquetas <25,000–30,000/µL, donde se indica compresión neumática intermitente. Asimismo, tras cirugía oncológica mayor abdominal o pélvica, extender la tromboprofilaxis hasta 4 semanas posoperatorias con HBPM (o apixabán en seleccionados sin mala absorción) reduce significativamente la TEV tardía.",
                        ],
                    },
                    {
                        "titulo": "Tratamiento de la trombosis asociada a cáncer (CAT): ACOD frente a HBPM",
                        "rotulos": [
                            "Evidencia de ensayos pivotales: Hokusai, SELECT-D y CARAVAGGIO",
                            "Seguridad hemorrágica diferencial en tumores luminales",
                            "Criterios prácticos para preferir HBPM sobre ACOD",
                            "Duración terapéutica, TEP incidental y trombosis esplácnica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-trombosis-cancer-anticoag",
                            "Comparativa basada en ensayos clínicos entre ACOD anti-Xa y HBPM en trombosis asociada a cáncer y manejo de hemorragia mayor.",
                        ),
                        "puntos": [
                            "Durante más de una década la HBPM (ensayo CLOT con dalteparina sobre warfarina) fue el estándar absoluto de la trombosis asociada a cáncer (CAT). Posteriormente, tres grandes ensayos pivotales —Hokusai VTE Cancer (edoxabán tras 5 días de HBPM), SELECT-D (rivaroxabán) y CARAVAGGIO (apixabán)— demostraron que los inhibidores orales del factor Xa son no inferiores (y reducen recurrencia trombótica) frente a dalteparina, consolidándose como primera línea en la mayoría de CAT.",
                            "La diferencia crítica radica en el perfil hemorrágico por sitio tumoral: tanto edoxabán como rivaroxabán incrementaron significativamente el sangrado mayor gastrointestinal, concentrado en neoplasias GI luminales (esófago, estómago, colorrectal) o genitourinarias intactas. En el ensayo CARAVAGGIO, apixabán igualó a dalteparina en sangrado mayor global (3.8 % vs 4.0 %), aunque mantuvo mayor sangrado clínicamente relevante no mayor GI/GU, exigiendo cautela en lesiones ulceradas.",
                            "Las guías ASCO 2023, ESMO e ISTH prefieren **HBPM terapéutica** (enoxaparina 1 mg/kg c/12 h o 1.5 mg/kg/d, dalteparina) sobre ACOD en seis escenarios operativos: 1) tumores gastrointestinales luminales intactos (sobre todo gastroesofágicos) o uroteliales con hematuria; 2) alteración de absorción oral (gastrectomía total, vómito refractario); 3) interacciones potentes CYP3A4/P-gp; 4) insuficiencia renal grave (CrCl <15–30 mL/min); 5) trombocitopenia relevante; y 6) metástasis cerebrales de alto riesgo hemorrágico.",
                            "La anticoagulación terapéutica en CAT debe mantenerse mínimo **6 meses**, continuando indefinidamente con reevaluaciones periódicas mientras persista cáncer activo, metástasis o terapia sistémica (el ensayo API-CAT respalda apixabán 2.5 mg c/12 h tras 6 meses para reducir sangrado en terapia extendida). Recuerda que la TEP incidental segmentaria o proximal y la TVP incidental conllevan idéntica mortalidad y recurrencia que los eventos sintomáticos y exigen anticoagulación plena.",
                        ],
                    },
                    {
                        "titulo": "Escenarios complejos: trombocitopenia, ERC, obesidad extrema, CVC y TEV recurrente",
                        "rotulos": [
                            "Algoritmo ISTH de anticoagulación en trombocitopenia",
                            "Ajuste en enfermedad renal avanzada y obesidad extrema",
                            "Manejo de trombosis venosa asociada a catéter central",
                            "Abordaje de recurrencia bajo anticoagulación y filtro de VCI",
                        ],
                        "puntos": [
                            "La trombocitopenia inducida por quimioterapia no protege contra trombosis; el algoritmo ISTH estratifica por recuento y fase: con **plaquetas >=50,000/µL**, anticoagulación a dosis plena (HBPM o ACOD); entre **25,000 y 50,000/µL**, en TEV aguda de alto riesgo (<30 días, TEP proximal o TVP iliofemoral) mantener HBPM plena con transfusión plaquetaria (>40–50k), mientras en TEV >30 días o bajo riesgo reducir HBPM al 50 % o profiláctica (sin ACOD); con **<25,000/µL**, suspender temporalmente.",
                            "En insuficiencia renal grave (CrCl 15–29 mL/min), dabigatrán (~80 % renal) está contraindicado y enoxaparina se acumula requiriendo ajuste a 1 mg/kg c/24 h con monitoreo anti-Xa pico (4 h, meta 0.5–1.0 UI/mL), prefiriéndose a menudo HNF IV aguda; apixabán tiene menor depuración renal (~27 %) pero datos limitados en CAT con CrCl <15. En obesidad extrema (IMC >40 o >120 kg), ISTH 2021 avala dosis estándar de **apixabán o rivaroxabán**, evitando dabigatrán y edoxabán.",
                            "Ante trombosis venosa profunda asociada a catéter venoso central o puerto implantable (CVC), **NO retires el catéter** si permanece funcional, bien posicionado en la unión cavoatrial, sigue siendo necesario para quimioterapia y no presenta infección; inicia anticoagulación terapéutica por al menos 3 meses y mientras permanezca colocado. Si está infectado, disfuncional o ya no se requiere, anticoagula 3–5 días antes de extraerlo cuando sea clínicamente seguro.",
                            "La recurrencia de TEV bajo anticoagulación (6–9 % en cáncer) exige revisar cinco factores: adherencia real, infradosificación, interacciones farmacológicas, trombocitopenia inducida por heparina (HIT) y progresión tumoral/compresión mecánica. Si ocurre bajo ACOD o AVK, cambia a **HBPM terapéutica**; si ocurre bajo HBPM terapéutica con buena adherencia, escala la dosis de HBPM **20–25 %** (guía ISTH). El filtro de VCI no reduce mortalidad en recurrencia y solo se reserva a contraindicación absoluta a anticoagulación.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con linfoma y TVP iliofemoral aguda hace 8 días (bajo apixabán) cae a plaquetas de 32,000/µL sin sangrado. ¿Qué ajuste exacto indica el algoritmo ISTH?",
                            "respuesta": "Cambiar de apixabán a HBPM a dosis terapéutica plena asociada a transfusión de plaquetas para mantener >40,000–50,000/µL (TEV aguda <30 días de alto riesgo en ventana de 25,000–50,000/µL).",
                        },
                    },
                    {
                        "titulo": "Contraindicaciones absolutas de ACODs, hepatopatía, interacciones y terapia combinada",
                        "rotulos": [
                            "Cuatro escenarios donde los ACODs están estrictamente prohibidos",
                            "Selección anticoagulante según escala Child-Pugh en cirrosis",
                            "Interacciones farmacocinéticas CYP3A4 y glucoproteína P",
                            "Anticoagulación combinada con antiplaquetarios tras stent",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-anticoag-cancer",
                            "Mapa de contraindicaciones absolutas de ACODs, interacciones CYP3A4/P-gp y ajuste en cirrosis Child-Pugh.",
                        ),
                        "puntos": [
                            "Los ensayos clínicos demostraron daño o inferioridad absoluta de los ACODs en cuatro escenarios donde están prohibidos: 1) prótesis valvulares cardiacas mecánicas (RE-ALIGN y PROACT Xa detenidos por trombosis valvular -> solo AVK); 2) estenosis mitral reumática moderada-grave (INVICTUS -> superioridad de AVK en supervivencia); 3) síndrome antifosfolípido trombótico de alto riesgo / triple positivo (TRAPS y ASTRO-APS -> exceso trombótico arterial -> solo warfarina INR 2–3); y 4) embarazo y lactancia (HBPM).",
                            "La cirrosis hepática NO autoanticoagula: el INR basal prolongado coexiste con déficit de proteína C/antitrombina y elevación de factor VIII, manteniendo riesgo real de trombosis portal y TEV. En **Child-Pugh A** pueden usarse todos los ACODs o AVK; en **Child-Pugh B** pueden considerarse apixabán, dabigatrán o edoxabán con cautela pero **rivaroxabán está contraindicado** por acumulación hepática; en **Child-Pugh C** TODOS los ACODs están contraindicados (preferir HBPM o AVK supervisado).",
                            "Todos los ACODs son sustratos de la bomba de eflujo glucoproteína P (P-gp), y apixabán/rivaroxabán dependen además del citocromo **CYP3A4**. Los inductores potentes duales (rifampicina, carbamazepina, fenitoína, fenobarbital, enzalutamida, hierba de San Juan) desploman las concentraciones plasmáticas y contraindican los ACODs; los inhibidores potentes (ketoconazol, itraconazol, posaconazol, ritonavir, cobicistat, ceritinib) disparan el riesgo hemorrágico y exigen cambiar a HBPM.",
                            "En pacientes anticoagulados sometidos a intervención coronaria percutánea (ICP) con stent, la triple terapia prolongada multiplica hemorragias graves. Con base en los ensayos AUGUSTUS, PIONEER AF-PCI y RE-DUAL PCI, se limita la triple terapia (ACOD + aspirina + **clopidogrel**, evitando prasugrel y ticagrelor) a la hospitalización o máximo 1–4 semanas en muy alto riesgo isquémico, continuando **terapia doble (ACOD + clopidogrel)** hasta 6–12 meses y luego ACOD en monoterapia.",
                        ],
                    },
                    {
                        "titulo": "Manejo del sangrado mayor por anticoagulantes y protocolos de reversión específica",
                        "rotulos": [
                            "Definición ISTH de sangrado mayor y medidas universales",
                            "Reversión de warfarina: CCP de 4 factores + vitamina K IV",
                            "Reversión específica de dabigatrán (idarucizumab) y anti-Xa",
                            "Neutralización de heparina no fraccionada y HBPM con protamina",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-trombosis-cancer-anticoag",
                            "Protocolo paso a paso de reversión urgente de warfarina, dabigatrán, inhibidores del factor Xa y heparinas en hemorragia mayor.",
                        ),
                        "puntos": [
                            "Un sangrado es **mayor** (ISTH/ACC 2020) si compromete sitio anatómico crítico (intracraneal, intramedular, intraocular, pericárdico, retroperitoneal, vía aérea o compartimental), genera inestabilidad hemodinámica o caída de Hb >=2 g/dL o >=2 CE. Medidas universales inmediatas: suspender anticoagulante, control mecánico/endoscópico/quirúrgico de la fuente, reanimación hemostática, confirmar hora de última dosis, solicitar BH/TP/TTPa/fibrinógeno/creatinina y considerar **carbón activado** si la ingesta del ACOD ocurrió hace <2–4 horas.",
                            "En sangrado mayor o vital por warfarina o acenocumarol, la primera línea es **concentrado de complejo protrombínico de 4 factores (CCP-4F)** (25 UI/kg si INR 2–4; 35 UI/kg si 4–6; 50 UI/kg si >6; o dosis fija validada de 1,500–2,000 UI) administrado JUNTO con **vitamina K1 5–10 mg IV en infusión lenta** (30 min). El CCP-4F corrige el INR en <15 min sin sobrecarga hídrica y la vitamina K sostiene la síntesis evitando rebote tras 6 horas; usar PFC solo si falta CCP-4F.",
                            "Para hemorragia potencialmente mortal por **dabigatrán**, el antídoto específico es **idarucizumab 5 g IV** (dos bolos de 2.5 g), que neutraliza en minutos sin actividad protrombótica; si no está disponible, usar CCP-4F/aCCP y hemodiálisis urgente (~60 % dializable). Para inhibidores orales del factor Xa (apixabán, rivaroxabán, edoxabán) se emplea **andexanet alfa** (proteína señuelo recombinante FXa; vigilar ~10 % trombosis en ANNEXA-I) o **CCP-4F** (2,000 UI o 25–50 UI/kg, estándar pragmático ACC/ESICM).",
                            "La **heparina no fraccionada (HNF)** IV se revierte completamente con **sulfato de protamina** a razón de 1 mg por cada 100 UI administradas en las últimas 2–3 horas (dosis máxima 50 mg en infusión lenta >=10 min por riesgo anafilactoide e hipotensión). En **HBPM** (enoxaparina), protamina neutraliza solo ~60 % de actividad anti-Xa (1 mg/mg si <8 h; 0.5 mg/mg si 8–12 h); fondaparinux NO responde a protamina (valorar rFVIIa o aCCP en catástrofe).",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 71 años anticoagulado con dabigatrán 150 mg c/12 h (última dosis hace 3 h, CrCl 42 mL/min) ingresa por hemorragia intracraneal con TT >150 s. ¿Qué antídoto administras y qué recurso extracorpóreo existe si falta?",
                            "respuesta": "Administrar idarucizumab 5 g IV (dos bolos de 2.5 g) de inmediato. Si tu centro no dispone de idarucizumab, iniciar CCP-4F/aCCP y considerar hemodiálisis urgente porque dabigatrán es altamente dializable.",
                        },
                    },
                    {
                        "titulo": "Reinicio tras sangrado mayor, pruebas especializadas y medicina perioperatoria (PAUSE)",
                        "rotulos": [
                            "Balance riesgo-beneficio y ventanas de reinicio poshemorragia",
                            "Algoritmo perioperatorio PAUSE y CHEST 2022 sin puenteo",
                            "Cuándo sigue indicado el puenteo perioperatorio con heparina",
                            "Laboratorio especializado: tiempo de trombina, anti-Xa y TEG",
                        ],
                        "puntos": [
                            "Superada la hemorragia, suspender definitivamente la anticoagulación por temor suele provocar más EVC isquémico y mortalidad que reanudarla. Tras hemorragia digestiva controlada endoscópicamente, ACC 2020 sugiere reiniciar entre los **7 y 14 días** (considerando cambio a apixabán e IBP). Tras hemorragia intracraneal, diferencia HIC lobar (probable angiopatía amiloide con altísimo resangrado -> valorar cierre de orejuela izquierda) de HIC profunda hipertensiva controlada (posible reinicio multidisciplinario tras 4–8 semanas).",
                            "El protocolo prospectivo **PAUSE** y CHEST 2022 eliminaron el puenteo con heparina en usuarios de ACODs sometidos a cirugía electiva: suspender apixabán, rivaroxabán y edoxabán **1 día antes** en procedimientos de riesgo hemorrágico bajo-moderado y **2 días antes** en alto riesgo (neurocirugía, cirugía mayor oncológica, bloqueo neuroaxial); para dabigatrán con CrCl 30–49 mL/min se extiende a **2 y 4 días**. Reiniciar a las 24 h (bajo riesgo) o 48–72 h (alto riesgo) confirmando hemostasia.",
                            "En usuarios de warfarina (suspensión 5 días antes buscando INR <1.5), el ensayo BRIDGE demostró que el **puenteo rutinario con HBPM triplica sangrado mayor sin reducir eventos tromboembólicos**. Por ello, CHEST 2022 restringe el puenteo exclusivamente a muy alto riesgo trombótico: prótesis valvular mecánica mitral o aórtica antigua/con factores de riesgo, TEV reciente (<3 meses), trombofilia/SAF severo o FA con CHA2DS2-VASc >=7 o EVC/AIT <3 meses.",
                            "En urgencias o ante cirugías emergentes, un TP/INR o TTPa normal NO descarta niveles terapéuticos de ACODs (especialmente apixabán y rivaroxabán). Solicita pruebas específicas: un **tiempo de trombina (TT) completamente normal** excluye concentraciones clínicamente significativas de dabigatrán; una **actividad anti-Xa calibrada** (o anti-Xa para heparina por debajo del límite de detección) descarta niveles relevantes de apixabán, rivaroxabán o edoxabán.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía operativa de anticoagulación compleja, CAT y reversión urgente",
                    "columnas": ["Escenario clínico", "Elección preferente", "Contraindicación / Precaución crítica"],
                    "filas": [
                        ["CAT sin lesión GI luminal", "Apixabán, edoxabán o rivaroxabán (>=6 meses)", "Evaluar CYP3A4/P-gp y función renal; mantener mientras cáncer activo"],
                        ["CAT con cáncer GI/GU intacto", "HBPM terapéutica (enoxaparina/dalteparina)", "Edoxabán y rivaroxabán elevan sangrado mayor GI en tumores luminales"],
                        ["CAT + plaquetas 25–50k/µL", "TEV <30 d: HBPM plena + transfusión plaquetas; >30 d: 50 % HBPM", "Suspender anticoagulación si plaquetas <25,000/µL; evitar ACOD <50k"],
                        ["Sangrado mayor por AVK", "CCP-4F (25–50 UI/kg) + Vitamina K1 5–10 mg IV lenta", "PFC solo si no hay CCP-4F; vitamina K sola tarda 12–24 h"],
                        ["Sangrado mayor por Dabigatrán", "Idarucizumab 5 g IV (2 bolos de 2.5 g)", "Sin idarucizumab: CCP-4F/aCCP + hemodiálisis de emergencia"],
                        ["Sangrado mayor por Anti-Xa", "Andexanet alfa o CCP-4F (2,000 UI o 25–50 UI/kg)", "Vigilar riesgo trombótico posterior; carbón activado si ingesta <2–4 h"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir cualquier ACOD en pacientes con válvula cardiaca mecánica, estenosis mitral reumática moderada-grave, síndrome antifosfolípido triple positivo, embarazo o cirrosis Child-Pugh C.",
                    "Retirar inmediatamente un catéter venoso central funcional y no infectado por el simple hallazgo de trombosis venosa asociada a catéter.",
                    "Usar rivaroxabán o edoxabán como primera línea en pacientes con carcinoma gástrico o esofágico luminal no resecado con sangrado crónico (alto riesgo de hemorragia mayor GI).",
                    "Indicar puenteo perioperatorio con HBPM en pacientes anticoagulados con ACODs o con warfarina por FA de riesgo bajo-moderado (triplica sangrado sin beneficio).",
                    "Asumir que un TP/INR o TTPa normal descarta la presencia de niveles terapéuticos de apixabán o rivaroxabán antes de una neurocirugía o trombólisis urgente.",
                ],
                "perlas": [
                    "La TEP incidental segmentaria o proximal en cáncer conlleva idéntica mortalidad que la sintomática y exige anticoagulación plena.",
                    "Un tiempo de trombina (TT) completamente normal excluye de manera fiable efecto anticoagulante significativo de dabigatrán en urgencias.",
                    "En recurrencia de TEV bajo HBPM terapéutica con buena adherencia y sin HIT, la ISTH recomienda escalar la dosis 20–25 %.",
                    "En obesidad extrema (IMC >40 o >120 kg), ISTH 2021 avala dosis estándar de apixabán o rivaroxabán, evitando dabigatrán y edoxabán.",
                    "El CCP-4F en sangrado mayor por warfarina debe combinarse SIEMPRE con vitamina K1 IV para evitar rebote del INR a las 6 horas.",
                    "En cirrosis Child-Pugh B pueden considerarse apixabán, dabigatrán o edoxabán con cautela, pero rivaroxabán está contraindicado; en Child-Pugh C ninguno es seguro.",
                ],
            },
            "guion": {
                "entrada": "En esta tercera lección del bloque resolveremos los dilemas más complejos de la hemostasia clínica en el R3: trombosis asociada a cáncer, manejo en trombocitopenia y disfunción orgánica, contraindicaciones absolutas de los ACODs y protocolos cronometrados de reversión de sangrado mayor.",
                "puentes": [
                    "Empecemos por la biología procoagulante del cáncer y cómo identificar con la escala de Khorana qué pacientes ambulatorios se benefician de tromboprofilaxis primaria.",
                    "Analicemos la evidencia de los grandes ensayos clínicos Hokusai, SELECT-D y CARAVAGGIO para elegir con precisión entre ACODs y HBPM en la trombosis asociada a cáncer.",
                    "Abordemos ahora los escenarios que ponen a prueba al internista: trombocitopenia por quimioterapia, enfermedad renal avanzada, obesidad extrema, trombosis por catéter y recurrencia.",
                    "Repasemos los escenarios clínicos y farmacocinéticos donde los ACODs están estrictamente contraindicados, así como el manejo en cirrosis Child-Pugh y terapia antitrombótica tras stent.",
                    "Pasemos a la sala de urgencias para ejecutar paso a paso la reversión específica de sangrado mayor por warfarina, dabigatrán, inhibidores del factor Xa y heparinas.",
                    "Cerraremos con el arte del reinicio seguro poshemorragia, el protocolo perioperatorio PAUSE sin puenteo y la interpretación de pruebas especializadas como tiempo de trombina y anti-Xa.",
                ],
                "cierre": "Dominar la anticoagulación compleja significa navegar siempre en la frontera entre trombosis letal y hemorragia catastrófica con rigor de ensayos clínicos, precisión farmacocinética y serenidad en la emergencia.",
            },
            "tarjetas": [
                card("¿Qué variables y puntaje integran la escala de Khorana para tromboprofilaxis primaria ambulatoria en cáncer?", "Sitio muy alto riesgo +2 (estómago, páncreas) o alto +1 (pulmón, linfoma, ginecológico, vejiga, testículo), plaquetas >=350k (+1), Hb <10 o AEE (+1), leucocitos >11k (+1) e IMC >=35 (+1); >=2 sugiere profilaxis con apixabán/rivaroxabán si bajo sangrado."),
                card("¿Cuál fue el hallazgo diferencial de seguridad hemorrágica del ensayo CARAVAGGIO (apixabán) frente a Hokusai (edoxabán) y SELECT-D (rivaroxabán) en CAT?", "Mientras edoxabán y rivaroxabán elevaron el sangrado mayor gastrointestinal en tumores luminales, apixabán mostró tasas similares de sangrado mayor global frente a dalteparina (3.8 % vs 4.0 %), manteniendo cautela en lesiones GI ulceradas intactas."),
                card("¿Qué algoritmo recomienda la ISTH para anticoagular una CAT cuando las plaquetas oscilan entre 25,000 y 50,000/µL?", "En TEV aguda de alto riesgo (<30 d): HBPM dosis plena + soporte transfusional de plaquetas (>40–50k). En TEV subaguda/bajo riesgo (>30 d): reducir HBPM al 50 % o profiláctica. Suspender si <25,000/µL."),
                card("¿Cuál es la conducta recomendada ante una trombosis venosa asociada a un catéter venoso central o puerto en un paciente oncológico?", "NO retirar el catéter si está funcional, bien posicionado, sigue siendo necesario y no está infectado; anticoagular mínimo 3 meses y mientras permanezca el dispositivo."),
                card("¿Qué modificación terapéutica sugiere la ISTH ante recurrencia de TEV en un paciente oncológico que ya recibía HBPM a dosis terapéutica con buena adherencia?", "Descartar HIT, interacciones o compresión tumoral y escalar la dosis de HBPM en un 20–25 % (evitando colocar filtro de VCI de rutina)."),
                card("¿Qué ACOD está contraindicado desde cirrosis hepática Child-Pugh B y cuál es la regla en Child-Pugh C?", "Rivaroxabán está contraindicado desde Child-Pugh B por aumento marcado de exposición plasmática; en Child-Pugh C TODOS los ACODs están contraindicados."),
                card("¿Qué dos ACODs avalan las guías ISTH 2021 a dosis estándar en pacientes con obesidad extrema (IMC >40 kg/m2 o peso >120 kg)?", "Apixabán y rivaroxabán a dosis estándar (sin monitoreo rutinario); se desaconsejan dabigatrán y edoxabán por datos insuficientes/variabilidad farmacocinética."),
                card("¿Por qué el tratamiento de sangrado mayor por warfarina requiere administrar CCP de 4 factores JUNTO con vitamina K1 IV?", "Porque el CCP-4F corrige el INR en <15 minutos pero sus factores (especialmente FVII) decaen en ~6 horas; la vitamina K1 IV (5–10 mg) asegura síntesis hepática sostenida y evita rebote del INR."),
                card("¿Cuál es la dosis y mecanismo del antídoto específico de dabigatrán y qué alternativa extracorpórea existe si no está disponible?", "Idarucizumab 5 g IV (dos bolos de 2.5 g), fragmento de anticuerpo que neutraliza dabigatrán en minutos; sin él, usar CCP-4F/aCCP y hemodiálisis urgente (~60 % dializable)."),
                card("¿Cuáles son las dos estrategias de reversión recomendadas en sangrado potencialmente mortal por inhibidores orales del factor Xa (apixabán/rivaroxabán)?", "Andexanet alfa (señuelo recombinante del FXa) o concentrado de complejo protrombínico de 4 factores (CCP-4F, 2,000 UI dosis fija o 25–50 UI/kg), más carbón activado si ingesta <2–4 horas."),
                card("¿Cómo se dosifica el sulfato de protamina para revertir heparina no fraccionada y cuál es su eficacia sobre HBPM y fondaparinux?", "HNF: 1 mg de protamina por cada 100 UI recibidas en las últimas 2–3 h (máx 50 mg IV lento). HBPM: reversión parcial (~60 % anti-Xa si <8 h). Fondaparinux: NO se revierte con protamina."),
                card("En el protocolo perioperatorio PAUSE, ¿cuántos días antes de una cirugía electiva de bajo y alto riesgo hemorrágico se suspenden apixabán/rivaroxabán y se requiere puenteo?", "1 día antes en bajo-moderado riesgo y 2 días antes en alto riesgo hemorrágico (para dabigatrán con CrCl 30–49 mL/min: 2 y 4 días), SIN puenteo con heparina."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 60 años con adenocarcinoma de páncreas localmente avanzado iniciará quimioterapia ambulatoria con FOLFIRINOX. Sus laboratorios basales muestran Hb 9.4 g/dL, leucocitos 12,400/µL, plaquetas 390,000/µL, IMC 27 kg/m2, función renal normal y sin sangrado previo ni interacciones CYP3A4. ¿Cuál es su puntaje de Khorana y la recomendación de las guías ASCO/ISTH?",
                    [
                        "Khorana 1 punto; no requiere profilaxis ambulatoria",
                        "Khorana 5 puntos (muy alto riesgo); ofrecer tromboprofilaxis primaria ambulatoria con apixabán 2.5 mg c/12 h o rivaroxabán 10 mg/día durante hasta 6 meses",
                        "Khorana 3 puntos; iniciar aspirina 100 mg/día únicamente",
                        "Khorana 5 puntos; colocar filtro de vena cava inferior profiláctico",
                    ],
                    1,
                    "Páncreas (+2), Hb <10 (+1), leucocitos >11k (+1) y plaquetas >=350k (+1) suman 5 puntos (>=2). En pacientes ambulatorios con Khorana >=2 y bajo riesgo hemorrágico se sugiere apixabán o rivaroxabán profiláctico (AVERT/CASSINI).",
                ),
                preg(
                    "Una mujer de 67 años con carcinoma de esófago distal irresecable con hemorragia oculta intermitente desarrolla TVP poplítea sintomática. Tiene depuración de creatinina de 65 mL/min y plaquetas de 210,000/µL. ¿Cuál es el anticoagulante inicial de elección?",
                    [
                        "Rivaroxabán 15 mg cada 12 horas por 21 días",
                        "Warfarina oral con meta de INR 2.0–3.0 desde el día 1",
                        "Heparina de bajo peso molecular (HBPM) a dosis terapéutica (ej. enoxaparina o dalteparina)",
                        "Dabigatrán 150 mg cada 12 horas en monoterapia inicial",
                    ],
                    2,
                    "En neoplasias gastrointestinales luminales intactas (especialmente esófago y estómago) con riesgo hemorrágico, la HBPM terapéutica se prefiere sobre los ACODs por menor riesgo de hemorragia mayor GI.",
                ),
                preg(
                    "Un varón de 56 años con leucemia mieloide aguda tuvo una TEP lobar bilateral hace 12 días y recibía enoxaparina 1 mg/kg c/12 h. Hoy presenta nadir postquimioterapia con plaquetas de 34,000/µL, sin hemorragia activa. ¿Cuál es la conducta recomendada por las guías ISTH?",
                    [
                        "Mantener enoxaparina a dosis terapéutica plena asociada a transfusión de plaquetas para sostener recuento >40,000–50,000/µL",
                        "Suspender definitivamente toda anticoagulación y cambiar a aspirina",
                        "Cambiar inmediatamente a rivaroxabán a dosis plena para evitar inyecciones subcutáneas",
                        "Administrar sulfato de protamina y colocar filtro de VCI definitivo",
                    ],
                    0,
                    "En TEV aguda de alto riesgo (<30 días) con plaquetas entre 25,000 y 50,000/µL, la ISTH recomienda mantener HBPM terapéutica plena con soporte transfusional plaquetario (>40–50k).",
                ),
                preg(
                    "Una mujer de 48 años con cáncer de mama y puerto venoso subclavio derecho funcional desarrolla edema del brazo derecho; el ultrasonido confirma TVP subclavia asociada al catéter, sin fiebre ni datos de infección del bolsillo. Recibirá aún 4 ciclos de quimioterapia. ¿Cuál es el manejo correcto?",
                    [
                        "Retirar inmediatamente el puerto venoso sin anticoagular",
                        "Anticoagular solo 14 días y retirar el catéter al terminar la hospitalización",
                        "Mantener el puerto venoso al estar funcional, necesario y sin infección, e iniciar anticoagulación terapéutica por al menos 3 meses (y mientras permanezca el catéter)",
                        "Realizar trombólisis sistémica con alteplasa y recambio del puerto",
                    ],
                    2,
                    "Las guías contraindican retirar un CVC funcional, bien posicionado, necesario y no infectado por trombosis asociada; se anticoagula >=3 meses y durante toda la permanencia del catéter.",
                ),
                preg(
                    "Un paciente de 63 años con cirrosis hepática Child-Pugh B (bilirrubina 2.4 mg/dL, albúmina 3.1 g/dL, INR 1.5, ascitis leve) presenta fibrilación auricular no valvular con CHA2DS2-VASc de 4. ¿Qué afirmación farmacológica es correcta?",
                    [
                        "Su INR basal de 1.5 ya lo mantiene naturalmente anticoagulado y no requiere tratamiento",
                        "Rivaroxabán es el ACOD de primera elección en Child-Pugh B por su excreción renal",
                        "Rivaroxabán está contraindicado en Child-Pugh B; pueden considerarse apixabán, dabigatrán o edoxabán con cautela tras profilaxis de várices esofágicas",
                        "Todos los ACODs son igualmente seguros incluso si progresa a Child-Pugh C",
                    ],
                    2,
                    "La cirrosis no autoanticoagula. En Child-Pugh B rivaroxabán está contraindicado por acumulación hepática significativa, mientras apixabán/dabigatrán/edoxabán pueden usarse con precaución (todos contraindicados en Child-Pugh C).",
                ),
                preg(
                    "Una mujer de 74 años en tratamiento con warfarina por prótesis valvular mecánica ingresa a urgencias por hematoma subdural agudo con desviación de línea media e INR de 4.8. ¿Cuál es el protocolo de reversión urgente de primera línea?",
                    [
                        "Vitamina K1 10 mg vía oral y repetir INR en 24 horas",
                        "Concentrado de complejo protrombínico de 4 factores (CCP-4F) IV + vitamina K1 5–10 mg IV en infusión lenta",
                        "Plasma fresco congelado 4 unidades sin vitamina K para no trombosar la válvula",
                        "Sulfato de protamina 50 mg IV y ácido tranexámico",
                    ],
                    1,
                    "En sangrado intracraneal por warfarina, la combinación de CCP-4F IV (corrección inmediata en <15 min sin sobrecarga de volumen) + vitamina K1 IV (efecto sostenido) es el estándar absoluto.",
                ),
                preg(
                    "Un varón de 68 años que toma apixabán 5 mg c/12 h (última dosis hace 90 minutos) sufre un accidente con hemorragia retroperitoneal masiva e hipotensión (PA 78/46 mmHg). Tu hospital no cuenta con andexanet alfa. ¿Qué medidas de reversión están indicadas de inmediato junto con reanimación hemostática?",
                    [
                        "Idarucizumab 5 g IV y hemodiálisis urgente",
                        "Sulfato de protamina 50 mg IV y vitamina K 10 mg IV",
                        "Administrar concentrado de complejo protrombínico de 4 factores (CCP-4F, 2,000 UI o 25–50 UI/kg) y considerar carbón activado oral al haber transcurrido <2–4 horas de la ingesta",
                        "Transfundir exclusivamente crioprecipitados porque los ACODs consumen fibrinógeno",
                    ],
                    2,
                    "En sangrado potencialmente mortal por apixabán cuando no se dispone de andexanet alfa, el CCP-4F es el agente hemostático recomendado (ACC/ESICM), y el carbón activado reduce absorción si <2–4 h de la toma.",
                ),
                preg(
                    "Un varón de 66 años con fibrilación auricular (CHA2DS2-VASc 3, CrCl 72 mL/min) en tratamiento con apixabán 5 mg c/12 h será sometido a colectomía electiva por cáncer de colon (alto riesgo hemorrágico). Según el protocolo PAUSE y CHEST 2022, ¿cuál es el manejo perioperatorio correcto?",
                    [
                        "Suspender apixabán 5 días antes e iniciar puenteo terapéutico con enoxaparina",
                        "Suspender apixabán 2 días completos antes de la cirugía SIN puenteo con heparina, y reiniciar a las 48–72 horas posoperatorias una vez asegurada la hemostasia",
                        "Continuar apixabán hasta la mañana de la cirugía y revertir con CCP-4F en quirófano",
                        "Suspender apixabán 14 días antes y cambiar definitivamente a aspirina",
                    ],
                    1,
                    "El protocolo PAUSE establece suspender apixabán 2 días antes en cirugía de alto riesgo hemorrágico sin puenteo con heparina, retomando a las 48–72 h tras confirmar hemostasia quirúrgica.",
                ),
            ],
            "caso": {
                "titulo": "Consultoría hemato-oncológica: trombosis, sangrado y reversión en 24 horas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras a una mujer de 65 años con adenocarcinoma de colon metastásico (tumor primario ya resecado hace 1 año, sin sangrado activo), CrCl 62 mL/min, plaquetas 190,000/µL y sin fármacos inductores de CYP3A4, en quien la TC de seguimiento detecta una TEP incidental en ramas segmentarias bilaterales. ¿Cuál es tu decisión terapéutica inicial?",
                        "opciones": [
                            {"t": "Observar sin anticoagulación porque la TEP fue un hallazgo incidental asintomático", "ok": False, "ir": "n1", "fb": "Error de alto riesgo: la TEP incidental segmentaria o proximal en cáncer tiene la misma mortalidad y tasa de recurrencia que la sintomática y exige anticoagulación plena."},
                            {"t": "Iniciar anticoagulación terapéutica con apixabán (o HBPM) durante mínimo 6 meses y mientras persista enfermedad metastásica activa", "ok": True, "ir": "n2", "fb": "Decisión basada en CARAVAGGIO y ASCO 2023: sin tumor luminal intacto ni interacciones mayores, apixabán es primera línea segura y eficaz para TEP incidental en cáncer."},
                            {"t": "Colocar filtro de vena cava inferior profiláctico en lugar de anticoagular", "ok": False, "ir": "n1", "fb": "Los filtros de VCI aumentan TVP y no sustituyen a la anticoagulación salvo contraindicación absoluta a esta."},
                        ],
                    },
                    "n2": {
                        "texto": "Tres semanas después, tras su ciclo de quimioterapia, acude a urgencias por hematemesis abundante y melena con PA 84/52 mmHg, FC 124 lpm y caída de Hb de 11.4 a 7.9 g/dL (sangrado mayor). Refiere haber tomado su dosis de apixabán hace 2 horas. Tu hospital cuenta con CCP-4F pero no con andexanet alfa. ¿Cuál es tu orden inmediata?",
                        "opciones": [
                            {"t": "Suspender apixabán, reanimar volumen/CE, solicitar endoscopia urgente, administrar CCP-4F (2,000 UI o 25–50 UI/kg) y valorar carbón activado si la vía aérea está protegida", "ok": True, "ir": "n3", "fb": "Respuesta estructurada de urgencia conforme al consenso ACC 2020: hemostasia local/endoscópica + reversión pragmática con CCP-4F y reducción de absorción precoz."},
                            {"t": "Administrar vitamina K 10 mg IV e idarucizumab 5 g IV de inmediato", "ok": False, "ir": "n2", "fb": "Antídotos equivocados: vitamina K solo actúa en AVK e idarucizumab es exclusivo para dabigatrán (ninguno revierte apixabán)."},
                            {"t": "Esperar 24 horas a que se depure el apixabán antes de pasar hemoderivados o llamar a endoscopia", "ok": False, "ir": "n2", "fb": "Inaceptable ante inestabilidad hemodinámica y sangrado mayor activo."},
                        ],
                    },
                    "n3": {
                        "texto": "La endoscopia identifica y logra hemostasia exitosa de una úlcera duodenal aguda (Forrest IIa tratada con clips + infusión de IBP). A los 10 días la paciente está estable, sin resangrado, con Hb 9.6 g/dL y plaquetas 145,000/µL, pero su TEP aún tiene menos de un mes de evolución. ¿Cuál es la conducta recomendada respecto a la anticoagulación?",
                        "opciones": [
                            {"t": "Prohibir de por vida cualquier anticoagulante por el antecedente de úlcera", "ok": False, "ir": "n3", "fb": "Peligroso: suspender definitivamente la anticoagulación a menos de 30 días de una TEP en cáncer activo conlleva altísimo riesgo de embolia fatal."},
                            {"t": "Reiniciar anticoagulación terapéutica (ej. HBPM o apixabán manteniendo IBP continuo) una vez asegurada la hemostasia entre los días 7 y 14, vigilando Hb y datos de sangrado", "ok": True, "ir": "fin", "fb": "Criterio clínico R3 sobresaliente: controlaste la causa reversible (úlcera + IBP) y reanudaste protección antitrombótica en la ventana segura de 7–14 días."},
                            {"t": "Cambiar a rivaroxabán más aspirina por menor riesgo gastrointestinal", "ok": False, "ir": "n3", "fb": "Error: rivaroxabán conlleva mayor riesgo de hemorragia GI que apixabán/HBPM y añadir aspirina dispara el resangrado."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor clínico. Trataste adecuadamente una TEP incidental oncológica, ejecutaste el protocolo de reversión de sangrado mayor por anti-Xa y definiste el reinicio seguro tras hemostasia endoscópica.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCO — Venous Thromboembolism Prophylaxis and Treatment in Patients With Cancer: Guideline Update (Key NS et al., JCO)", "anio": 2023, "url": "https://ascopubs.org/doi/10.1200/JCO.23.00294"},
                {"nombre": "ESMO — Venous Thromboembolism in Cancer Patients: ESMO Clinical Practice Guideline (Falanga A et al., Ann Oncol)", "anio": 2023, "url": "https://www.annalsofoncology.org/article/S0923-7534(22)04788-3/fulltext"},
                {"nombre": "ASH — Guidelines for Management of Venous Thromboembolism: Prevention and Treatment in Patients With Cancer (Lyman GH et al., Blood Adv)", "anio": 2021, "url": "https://ashpublications.org/bloodadvances/article/5/4/927/475199/American-Society-of-Hematology-2021-guidelines-for"},
                {"nombre": "ACC — 2020 Expert Consensus Decision Pathway on Management of Bleeding in Patients on Oral Anticoagulants (Tomaselli GF et al., JACC)", "anio": 2020, "url": "https://www.jacc.org/doi/10.1016/j.jacc.2020.04.053"},
                {"nombre": "ISTH — Use of Direct Oral Anticoagulants in Patients With Obesity for Treatment and Prevention of VTE (Martin KA et al., JTH)", "anio": 2021, "url": "https://www.jthjournal.org/article/S1538-7836(22)01815-3/fulltext"},
            ],
        },
        # =====================================================================
        # TEMA 4: Soporte transfusional avanzado y medicina transfusional
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b5-soporte-medicina-transfusional",
            "titulo": "Soporte transfusional avanzado y medicina transfusional",
            "subtitulo": "Manejo de sangre del paciente (PBM), umbrales AABB 2023, modificaciones de componentes, reacciones transfusionales (TRALI/TACO/hemólisis) y aféresis terapéutica (ASFA 2023)",
            "anio": "R3",
            "bloque": 5,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Tres pilares de Patient Blood Management, umbrales transfusionales AABB 2023, diagnóstico diferencial TRALI/TACO/hemólisis, hemorragia masiva y aféresis terapéutica ASFA 2023",
            "minutos": 20,
            "preguntaInicial": "A los 90 minutos de iniciar la segunda unidad de concentrado eritrocitario en una mujer de 72 años con anemia crónica, desarrolla disnea súbita, SpO2 84 %, presión arterial de 178/98 mmHg, ingurgitación yugular, crepitantes bibasales y BNP de 1,450 pg/mL sin fiebre: ¿se trata de TRALI o TACO, cuáles son tus cuatro acciones inmediatas y cómo hubieras evitado este evento aplicando Patient Blood Management?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La transfusión de hemoderivados es el procedimiento hospitalario más frecuente y, paradójicamente, uno de los más sobreutilizados. En Medicina Interna R3 el enfoque evoluciona del viejo reflejo de 'corregir cifras' al estándar internacional de Manejo de Sangre del Paciente (Patient Blood Management, PBM), sustentado en umbrales restrictivos AABB 2023, modificaciones especializadas de componentes, reconocimiento instantáneo de TRALI, TACO y hemólisis aguda, y dominio de la aféresis terapéutica (ASFA 2023).",
                "secciones": [
                    {
                        "titulo": "Manejo de Sangre del Paciente (PBM): los tres pilares de la OMS y transfusión de unidad única",
                        "rotulos": [
                            "Cambio de paradigma: del producto al paciente (OMS 2021)",
                            "Pilar 1: optimización de la eritropoyesis y hierro IV",
                            "Pilar 2: ahorro sanguíneo, flebotomías y ácido tranexámico",
                            "Pilar 3: tolerancia fisiológica y política de unidad única",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-pbm-transfusion",
                            "Arquitectura clínica de Patient Blood Management (3 pilares OMS), umbrales AABB 2023, reacciones transfusionales y aféresis ASFA 2023.",
                        ),
                        "puntos": [
                            "La Organización Mundial de la Salud urgió implementar hospitalariamente el **Manejo de Sangre del Paciente (PBM)**, enfoque multidisciplinario centrado en preservar y optimizar la propia masa eritrocitaria y hemostasia del paciente para mejorar desenlaces clínicos. Se construye sobre tres pilares sinérgicos: 1) optimizar la eritropoyesis corrigiendo anemia y deficiencias hematínicas; 2) minimizar pérdidas sanguíneas y mejorar coagulación; y 3) aprovechar la tolerancia fisiológica a la anemia aplicando umbrales transfusionales restrictivos.",
                            "El Pilar 1 actúa semanas antes de cirugía electiva o desde el ingreso médico: diagnosticar y corregir anemia ferropénica (ferritina <30 ng/mL o <100 ng/mL con saturación de transferrina <20 % en inflamación, insuficiencia cardiaca o ERC), déficit de vitamina B12 y folatos. Cuando hay inflamación crónica (hepcidina alta que bloquea absorción oral) o premura preoperatoria (<4–6 semanas), las formulaciones modernas de **hierro intravenoso** (carboximaltosa, derisomaltosa o sacarosa férrica) restauran hemoglobina eficazmente y evitan transfusiones alogénicas.",
                            "El Pilar 2 combate pérdidas sanguíneas evitables médicas y quirúrgicas: en pisos de Medicina Interna y UCI, limitar extracciones diagnósticas rutinarias, agrupar solicitudes y usar tubos de microvolumen previene la anemia iatrogénica documentada. En cirugía mayor y hemorragia, el uso protocolizado de **ácido tranexámico** (respaldado por CRASH-2 en trauma, WOMAN en hemorragia posparto y POISE-3 en cirugía no cardiaca mayor), la recuperación celular intraoperatoria y la normotermia reducen sangrado y requerimientos transfusionales.",
                            "El Pilar 3 aplica la política internacional de **unidad única** ('¿Por qué transfundir dos cuando una basta?'): en adultos hospitalizados hemodinámicamente estables sin hemorragia masiva activa, la indicación correcta es transfundir **un solo concentrado eritrocitario** (eleva Hb ~1 g/dL y Hto ~3 %) y reevaluar síntomas y hemoglobina antes de ordenar una segunda unidad. Esta práctica simple reduce 20–30 % el consumo de sangre, TACO, aloinmunización y costos sin afectar mortalidad.",
                        ],
                    },
                    {
                        "titulo": "Umbrales transfusionales basados en evidencia (AABB 2023) y componentes especiales",
                        "rotulos": [
                            "Umbrales restrictivos de concentrados eritrocitarios (AABB 2023)",
                            "Indicaciones de plaquetas, plasma fresco y crioprecipitados",
                            "Leucorreducción universal e irradiación contra TA-GVHD",
                            "Lavado de componentes y fenotipado extendido en crónicos",
                        ],
                        "puntos": [
                            "Las guías internacionales AABB 2023 (basadas en >45 ensayos aleatorizados) reafirman la estrategia restrictiva como estándar: **Hb <7 g/dL** en adultos hospitalizados estables, UCI, sepsis, neoplasias hematológicas y hemorragia digestiva alta aguda (ensayo Villanueva); **Hb <7.5 g/dL** en cirugía cardiaca; y **Hb <8 g/dL** en cirugía ortopédica o enfermedad cardiovascular preexistente. En infarto agudo al miocardio activo, el ensayo MINT sugirió tendencia favorable con estrategia más liberal (9–10 g/dL), individualizando según isquemia activa.",
                            "En soporte plaquetario, el umbral profiláctico en falla medular hipoproliferativa estable es **<10,000/µL**; se eleva a **<20,000/µL** para catéter venoso central electivo o fiebre/sepsis grave; **<50,000/µL** para cirugía mayor, punción lumbar o sangrado no-SNC; y **<100,000/µL** en neurocirugía o hemorragia del SNC/ocular (evitando profilaxis en PTT o HIT salvo sangrado vital). El PFC (10–15 mL/kg) solo aplica en sangrado/procedimiento con INR >1.5–2.0 (no corrige INR 1.3–1.6); crioprecipitados si fibrinógeno <100–150 mg/dL (<200 en obstetricia).",
                            "Dos modificaciones de laboratorio salvan vidas en inmunocomprometidos: la **leucorreducción prealmacenamiento** (<5 × 10^6 leucocitos/unidad) es estándar universal porque previene reacciones febriles no hemolíticas, reduce aloinmunización HLA y ofrece 'seguridad equivalente a CMV-negativo'. La **irradiación gamma o con rayos X** inactiva linfocitos T del donador para prevenir **TA-GVHD** (>90 % mortal) y es obligatoria en trasplante de médula ósea, análogos de purinas (fludarabina, cladribina, bendamustina, alemtuzumab), linfoma de Hodgkin, inmunodeficiencias celulares y donador consanguíneo.",
                            "El **lavado de eritrocitos o plaquetas** con solución salina remueve >95 % de las proteínas plasmáticas remanentes y está indicado específicamente en **déficit severo de IgA con anticuerpos anti-IgA** o reacciones alérgicas/anafilácticas transfusionales graves recurrentes (acortando la vida útil del componente a 24 horas). En pacientes crónicamente dependientes de transfusiones (anemia falciforme, talasemia mayor, SMD) se exige **fenotipado eritrocitario extendido** (Rh C/c/E/e y Kell) para evitar aloinmunización múltiple y hemólisis tardía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 59 años con leucemia linfocítica crónica tratado hace 2 meses con fludarabina ingresa con Hb 6.4 g/dL sintomática. Además de leucorreducción, ¿qué modificación obligatoria exiges al banco de sangre y qué entidad letal previene?",
                            "respuesta": "Concentrado eritrocitario IRRADIADO (radiación gamma o rayos X). Los análogos de purinas (fludarabina, cladribina, bendamustina) producen inmunosupresión celular T profunda con alto riesgo de enfermedad injerto contra huésped asociada a transfusión (TA-GVHD), cuya mortalidad supera el 90 %.",
                        },
                    },
                    {
                        "titulo": "Reacciones transfusionales agudas graves: hemólisis aguda, TRALI, TACO, sepsis y anafilaxia",
                        "rotulos": [
                            "Protocolo universal inmediato ante sospecha de reacción",
                            "Reacción hemolítica aguda (incompatibilidad ABO)",
                            "Diferenciación fisiopatológica y clínica: TRALI frente a TACO",
                            "Contaminación bacteriana (sepsis) y reacción anafiláctica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Algoritmo diagnóstico diferencial de reacciones transfusionales agudas (TRALI, TACO, hemólisis, sepsis) e integración con medicina paliativa.",
                        ),
                        "puntos": [
                            "Ante cualquier síntoma o cambio vital durante o tras transfundir (fiebre >=1 °C, escalofríos, disnea, hipotensión, dolor lumbar o torácico, urticaria generalizada), ejecuta cuatro pasos reflejos innegociables: 1) **detener inmediatamente la transfusión**; 2) **mantener vía permeable con NaCl 0.9 % cambiando el equipo** (sin purgar la sangre restante); 3) **verificar identidad paciente-bolsa** buscando error administrativo ABO; y 4) **estabilizar y notificar al banco de sangre** remitiendo bolsa y muestras postransfusión (Coombs directo, hemólisis, cultivos).",
                            "La **reacción hemolítica transfusional aguda** (usualmente incompatibilidad ABO por error humano de identificación) induce hemólisis intravascular mediada por complemento con fiebre, escalofríos, dolor lumbar/flancos, hipotensión, hemoglobinuria ('orina color vino'), CID y lesión renal aguda. El laboratorio muestra plasma rosado, Coombs directo positivo, haptoglobina indetectable y elevación de LDH y bilirrubina indirecta; requiere hidratación vigorosa con cristaloides (meta diuresis >=1 mL/kg/h), vasopresores si choque y soporte de CID.",
                            "Las dos causas líderes de mortalidad transfusional cursan con disnea e infiltrados bilaterales en **<6 horas** y tienen manejo opuesto: **TRALI** (edema pulmonar **no cardiogénico** mediado por anticuerpos anti-HLA/anti-HNA) presenta PaO2/FiO2 <=300, fiebre, **hipotensión**, leucopenia transitoria y BNP normal/bajo -> soporte ventilatorio protector **SIN diuréticos** y diferir al donador. **TACO** (edema **cardiogénico** por sobrecarga hidrostática) presenta **hipertensión arterial**, ingurgitación yugular, balance positivo y **BNP/NT-proBNP muy elevados** -> oxígeno, posición erguida y **furosemida IV**.",
                            "La **contaminación bacteriana** es más frecuente en concentrados plaquetarios (almacenados a 20–24 °C en agitación continua) y se manifiesta con fiebre alta (>=39 °C), escalofríos intensos y choque séptico fulminante -> antibióticos IV de amplio espectro inmediatos tras tomar hemocultivos de paciente y bolsa. La **anafilaxia transfusional** debuta en segundos tras pocos mililitros con broncoespasmo, angioedema e hipotensión (típica en déficit de IgA) -> **adrenalina IM 0.3–0.5 mg** inmediata.",
                        ],
                    },
                    {
                        "titulo": "Reacciones transfusionales tardías, síndrome de hiperhemólisis y refractariedad plaquetaria",
                        "rotulos": [
                            "Reacción hemolítica tardía y síndrome de hiperhemólisis",
                            "Enfermedad injerto contra huésped (TA-GVHD) y aplasia",
                            "Abordaje diagnóstico de la refractariedad plaquetaria (CCI)",
                            "Sobrecarga transfusional de hierro y reacción urticariana leve",
                        ],
                        "puntos": [
                            "La **reacción hemolítica transfusional tardía** ocurre a los 3–14 días por respuesta anamnésica contra antígenos eritrocitarios menores (Kidd, Duffy, Kell, Rh), cursando con caída inesperada de Hb, ictericia, LDH alta y Coombs directo positivo. En anemia de células falciformes existe una variante catastrófica denominada **síndrome de hiperhemólisis** (destruye eritrocitos propios y transfundidos: Hb cae por debajo del basal con reticulocitopenia), donde debes **EVITAR nuevas transfusiones** e iniciar **IGIV + corticosteroides** (o eculizumab).",
                            "La **TA-GVHD** surge a las 1–4 semanas postransfusión cuando linfocitos T viables del donador injertan y destruyen tejidos del receptor junto con su propia médula ósea, provocando **pancitopenia aplásica profunda**, fiebre, eritrodermia maculopapular, diarrea profusa y hepatitis colestásica. Carece de tratamiento curativo eficaz (>90 % mortalidad por sepsis o sangrado), por lo que la irradiación profiláctica oportuna es insustituible.",
                            "La **refractariedad plaquetaria** se diagnostica por incremento corregido del recuento (CCI <5,000–7,500 a 10–60 min) tras dos transfusiones consecutivas de plaquetas ABO-compatibles frescas. Alrededor del 80 % es **no inmune** (fiebre, sepsis, esplenomegalia, CID, hemorragia activa, anfotericina B; suele subir parcialmente a 1 h y caer a 24 h), mientras el 20 % es **inmune** (anticuerpos anti-HLA clase I; falla ya a los 10–60 min) y requiere plaquetas compatibles por HLA.",
                            "Cada concentrado eritrocitario aporta ~200–250 mg de hierro elemental no excretable: pacientes con dependencia transfusional crónica (>=10–20 CE en SMD o talasemia) desarrollan hemosiderosis cardiaca y hepática requiriendo vigilancia de ferritina (>1,000 ng/mL), resonancia T2* y quelación (deferasirox). En contraste, la **reacción urticariana leve aislada** (habones sin broncoespasmo ni hipotensión) es la **ÚNICA reacción** que permite pausar, administrar antihistamínico y reanudar la misma bolsa si resuelve por completo.",
                        ],
                    },
                    {
                        "titulo": "Protocolos de hemorragia masiva, pruebas viscoelásticas y rechazo de hemoderivados",
                        "rotulos": [
                            "Resucitación hemostática balanceada 1:1:1 y sangre O",
                            "Prevención de la tétrada letal: el papel crítico del calcio",
                            "Terapia guiada por metas con tromboelastografía (TEG/ROTEM)",
                            "Abordaje ético y médico del paciente que rechaza transfusión",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-pbm-transfusion",
                            "Esquema de protocolo de transfusión masiva (1:1:1), corrección de hipocalcemia por citrato y terapia dirigida por TEG/ROTEM.",
                        ),
                        "puntos": [
                            "El **protocolo de transfusión masiva (PTM)** se activa precozmente ante hemorragia exsanguinante (>=4 CE en 1 hora o >=10 CE en 24 horas) sin esperar resultados demorados. Basado en el ensayo PROPPR, la resucitación hemostática balanceada **1:1:1** (CE:PFC:plaquetas) más crioprecipitados (fibrinógeno >150–200 mg/dL) y ácido tranexámico <3 h evita coagulopatía dilucional; sin tipificación se emplea sangre **O negativo** en mujeres en edad fértil y O positivo en varones o mujeres posmenopáusicas.",
                            "Intercepta activamente la **tétrada letal** de la transfusión masiva: hipotermia (<35 °C, calentadores de líquidos y mantas), acidosis metabólica (pH <7.2), coagulopatía e **hipocalcemia ionizada severa**. El citrato de los hemoderivados quela calcio sérico (agravado por hipoperfusión hepática) causando coagulopatía refractaria y falla miocárdica; monitoriza seriadamente el calcio ionizado y repón cloruro o gluconato de calcio IV manteniendo **Ca2+ ionizado >1.1–1.2 mmol/L**.",
                            "Las pruebas viscoelásticas al pie de cama (**TEG y ROTEM**) guían la resucitación dirigida por metas en tiempo real reduciendo plasma innecesario y mortalidad: tiempo R/CT prolongado -> déficit de factores -> PFC o CCP; ángulo alfa o amplitud fibtem disminuidos -> déficit de fibrinógeno -> crioprecipitados o concentrado de fibrinógeno; amplitud máxima baja (MA/MCF) con fibrinógeno normal -> plaquetas; y lisis acelerada (LY30 >3 % / ML >15 %) -> hiperfibrinólisis -> ácido tranexámico.",
                            "En adultos competentes que rechazan transfusiones por convicciones religiosas o personales (ej. Testigos de Jehová), respeta estrictamente su autonomía legal y ética mediante entrevista privada sin coerción, documentando qué componentes mayores rechaza (sangre total, CE, plaquetas, plasma) y qué fracciones menores o circuitos continuos de recuperación celular acepta. Optimiza plan 'sin sangre': hierro IV, AEE en dosis altas, vitamina B12/folatos, ácido tranexámico y mínimo muestreo.",
                        ],
                    },
                    {
                        "titulo": "Aféresis terapéutica en Medicina Interna: modalidades y guías ASFA 2023",
                        "rotulos": [
                            "Modalidades de aféresis y categorías de evidencia ASFA 2023",
                            "Indicaciones Categoría I de emergencia en Medicina Interna",
                            "Cinética de remoción (IgM frente a IgG) y líquidos de reposición",
                            "Complicaciones técnicas, citrato, fármacos y trampa de los IECA",
                        ],
                        "puntos": [
                            "La aféresis terapéutica separa extracorpóreamente componentes patológicos mediante centrifugación o filtración: **recambio plasmático terapéutico (RPT)** para autoanticuerpos, inmunocomplejos o paraproteínas (reponiendo albúmina 5 % o PFC); **eritrocitaféresis** en crisis drepanocítica grave; **leucocitaféresis** en leucostasis extrema; **trombocitaféresis** y fotoaféresis. Las guías **ASFA 2023 (9.ª edición)** clasifican cada entidad en Categoría I (primera línea), II (segunda línea), III (individualizar) y IV (ineficaz o perjudicial).",
                            "Domina las indicaciones **Categoría I** de emergencia: **púrpura trombocitopénica trombótica (PTT)** (reposición OBLIGATORIA con PFC para aportar ADAMTS13, jamás solo albúmina); **síndrome de hiperviscosidad sintomático** (Waldenström/mieloma); **crisis miasténica** y síndrome de Guillain-Barré moderado-grave; **enfermedad anti-MBG (Goodpasture)** con hemorragia alveolar o función renal recuperable; hemorragia alveolar/GNRP seleccionada en vasculitis ANCA; y **eritrocitaféresis** en EVC o síndrome torácico agudo grave falciforme (meta HbS <30 %).",
                            "Intercambiar **1.0 volumen plasmático** remueve ~**63 %** de macromoléculas intravasculares y 1.5 volúmenes ~78 % (por encima de 1.5 volúmenes baja el rendimiento y aumentan complicaciones). Como la **IgM** permanece ~80 % intravascular, la hiperviscosidad suele resolverse en 1–2 sesiones; en cambio, la **IgG** se distribuye ~55 % en espacio extravascular y se redistribuye en 24–48 h, requiriendo típicamente **5 sesiones en días alternos** en miastenia, Guillain-Barré o Goodpasture.",
                            "Previene complicaciones del RPT con vigilancia activa: infunde calcio IV ante **toxicidad por citrato** (parestesias periorales, calambres, QTc prolongado); vigila depleción de fibrinógeno (<100 mg/dL con albúmina repetida, usando PFC parcial si hemorragia alveolar); administra fármacos con alta unión proteica (antibióticos, anticonvulsivos, rituximab) **DESPUÉS** de la sesión; y suspende **IECA 24–48 horas antes** por riesgo de reacción anafilactoide severa mediada por bradicinina.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 68 años con macroglobulinemia de Waldenström (IgM 6,800 mg/dL) ingresa por síndrome de hiperviscosidad y toma enalapril. ¿Qué modalidad de aféresis indicas, cuántas sesiones suelen bastar y qué precaución farmacológica tomas?",
                            "respuesta": "Recambio plasmático terapéutico urgente (ASFA Categoría I). Por permanecer la IgM ~80 % intravascular suelen bastar 1–2 sesiones para resolver los síntomas. Debes suspender enalapril (IECA) por riesgo de reacción anafilactoide mediada por bradicinina y vigilar calcio ionizado.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de umbrales AABB 2023, reacciones transfusionales y aféresis",
                    "columnas": ["Área", "Criterio / Diagnóstico clave", "Intervención inmediata R3"],
                    "filas": [
                        ["Umbral CE (AABB 2023)", "Hb <7 estable · <7.5 cardiaca · <8 ortopedia/ECV", "Transfundir 1 unidad y reevaluar; individualizar si IAM activo (MINT)"],
                        ["Modificaciones CE/Plaq", "Irradiación (TA-GVHD) · Lavado (déficit IgA)", "Irradiar SIEMPRE en TMO, fludarabina/purinas, Hodgkin y donador familiar"],
                        ["TRALI vs TACO (<6 h)", "TRALI: hipotensión, fiebre, BNP bajo · TACO: HTA, IY, BNP alto", "Detener bolsa + NaCl 0.9 %; TRALI -> O2/VM sin diurético; TACO -> furosemida IV"],
                        ["Hemorragia masiva", ">=4 CE/1 h o >=10 CE/24 h", "PTM 1:1:1 + Ca2+ ionizado >1.1–1.2 mmol/L + normotermia + TXA/TEG"],
                        ["Aféresis (ASFA 2023)", "Cat I: PTT (PFC), hiperviscosidad, crisis miasténica, GBS, Goodpasture", "1–1.5 vol plasmático; suspender IECA 24–48 h; fármacos pos-sesión"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar diuréticos de asa agresivamente en un paciente hipotenso con TRALI asumiendo que toda disnea postransfusional es sobrecarga de volumen.",
                    "Transfundir hemoderivados NO irradiados a un paciente que recibió fludarabina, cladribina, bendamustina, trasplante de médula o presenta linfoma de Hodgkin (riesgo de TA-GVHD mortal).",
                    "Usar albúmina al 5 % en lugar de plasma fresco congelado como líquido de reposición en el recambio plasmático terapéutico de una PTT (no repone ADAMTS13).",
                    "Reanudar una transfusión detenida ante sospecha de reacción febril, hemolítica o respiratoria (únicamente la urticaria leve aislada que cede por completo permite reanudación).",
                    "Ignorar el monitoreo de calcio ionizado durante un protocolo de transfusión masiva o aféresis (la hipocalcemia por citrato perpetúa coagulopatía y choque).",
                ],
                "perlas": [
                    "La política de unidad única en adultos estables reduce TACO, aloinmunización y costos sin modificar mortalidad.",
                    "La contaminación bacteriana predomina en concentrados plaquetarios porque se almacenan a 20–24 °C en agitación.",
                    "En síndrome de hiperhemólisis falciforme evita nuevas transfusiones y trata con IGIV más corticosteroides o eculizumab.",
                    "El plasma fresco congelado no corrige INR leves (1.3–1.6) y expone innecesariamente a TRALI y TACO.",
                    "Un volumen plasmático remueve ~63 % intravascular: bastan 1–2 sesiones en hiperviscosidad IgM frente a ~5 en enfermedades IgG.",
                    "Solo la reacción urticariana leve aislada que resuelve tras antihistamínico permite reanudar la misma bolsa.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al cuarto tema de este bloque, dedicado a la medicina transfusional avanzada y la aféresis terapéutica. Hoy integraremos el estándar moderno de Patient Blood Management, los umbrales AABB 2023, el manejo preciso de reacciones graves y las indicaciones ASFA 2023 de aféresis.",
                "puentes": [
                    "Iniciemos cambiando el paradigma con los tres pilares de Patient Blood Management promovidos por la OMS y la regla de transfusión de unidad única.",
                    "A continuación precisaremos los umbrales transfusionales actualizados AABB 2023 y cuándo exigir modificaciones vitales como irradiación, lavado o fenotipado extendido.",
                    "En la tercera sección dominaremos el protocolo inmediato ante reacciones transfusionales agudas, distinguiendo con claridad TRALI, TACO, hemólisis aguda, sepsis y anafilaxia.",
                    "Después revisaremos complicaciones tardías críticas como el síndrome de hiperhemólisis, la TA-GVHD aplásica y el abordaje de la refractariedad plaquetaria.",
                    "Pasaremos al manejo cronometrado de la hemorragia masiva con proporción 1:1:1, reposición de calcio ionizado, pruebas viscoelásticas TEG/ROTEM y rechazo informado de sangre.",
                    "Concluiremos revisando las modalidades, categorías de evidencia ASFA 2023, cinética de IgM frente a IgG y medidas de seguridad de la aféresis terapéutica.",
                ],
                "cierre": "Cada bolsa de sangre es un trasplante líquido de tejido humano con riesgos reales: optimizar la sangre propia del paciente, respetar umbrales restrictivos y ejecutar aféresis y hemovigilancia rigurosas distingue al internista de excelencia.",
            },
            "tarjetas": [
                card("¿Cuáles son los tres pilares del Manejo de Sangre del Paciente (Patient Blood Management, PBM) promovidos por la OMS?", "1) Optimizar eritropoyesis (tratar anemia/ferropenia con hierro IV); 2) Minimizar pérdida sanguínea y optimizar coagulación (menos flebotomías, ácido tranexámico); 3) Optimizar tolerancia a anemia con umbrales restrictivos y unidad única."),
                card("Según las guías internacionales AABB 2023, ¿cuáles son los umbrales restrictivos de hemoglobina en hospitalizados estables, cirugía cardiaca y cirugía ortopédica/ECV previa?", "Hb <7 g/dL en hospitalizados estables/UCI/HDA; Hb <7.5 g/dL en cirugía cardiaca; Hb <8 g/dL en cirugía ortopédica o enfermedad cardiovascular preexistente (individualizar más liberal en IAM activo según MINT)."),
                card("¿Qué indicaciones obligan a prescribir hemoderivados IRRADIADOS y qué complicación letal previenen?", "Trasplante de médula ósea, análogos de purinas (fludarabina, cladribina, bendamustina), linfoma de Hodgkin, inmunodeficiencias celulares y donadores familiares; previenen TA-GVHD (>90 % mortal)."),
                card("¿Cuándo está indicado el LAVADO de concentrados eritrocitarios o plaquetas con solución salina?", "En pacientes con déficit severo de IgA y anticuerpos anti-IgA o con antecedente de reacciones anafilácticas/alérgicas transfusionales graves recurrentes (remueve proteínas plasmáticas)."),
                card("¿Qué hemoderivado conlleva el mayor riesgo de contaminación bacteriana y choque séptico transfusional, y por qué?", "Los concentrados plaquetarios, porque deben almacenarse a temperatura ambiente (20–24 °C) en agitación continua para preservar función plaquetaria, facilitando proliferación bacteriana."),
                card("¿Cuál es la única reacción transfusional que permite reanudar la infusión de la misma bolsa tras manejo sintomático y resolución completa?", "La reacción alérgica urticariana leve (habones aislados sin broncoespasmo, angioedema, hipotensión ni síntomas sistémicos) tras pausar y administrar antihistamínico."),
                card("¿Cómo se manifiesta y cómo se trata el síndrome de hiperhemólisis en un paciente con anemia de células falciformes?", "Caída de Hb por debajo del nivel pretransfusional con reticulocitopenia y destrucción de eritrocitos propios y transfundidos; exige EVITAR nuevas transfusiones y tratar con IGIV + corticosteroides (o eculizumab)."),
                card("En refractariedad plaquetaria (CCI <5,000–7,500 en 2 transfusiones), ¿cómo orienta el momento de la caída entre causa no inmune e inmune?", "La causa no inmune (80 %: sepsis, fiebre, esplenomegalia, CID) suele elevar parcialmente a 1 h y caer a 24 h; la inmune (20 %: anti-HLA clase I) falla ya a los 10–60 min y requiere plaquetas compatibles HLA."),
                card("En el protocolo de transfusión masiva (PTM 1:1:1), ¿por qué se produce hipocalcemia grave y cuál es la meta de calcio ionizado?", "El citrato de las bolsas quela el calcio sérico provocando coagulopatía y falla miocárdica; debe monitorizarse y reponerse calcio IV manteniendo Ca2+ ionizado >1.1–1.2 mmol/L."),
                card("En tromboelastografía (TEG), ¿qué alteración indica déficit de factores de coagulación, cuál indica déficit de fibrinógeno/plaquetas y cuál hiperfibrinólisis?", "Tiempo R prolongado -> déficit de factores (PFC/CCP); ángulo alfa o MA bajos -> fibrinógeno (crioprecipitados) o plaquetas; LY30 >3 % -> hiperfibrinólisis (ácido tranexámico)."),
                card("Según guías ASFA 2023, ¿qué líquido de reposición es OBLIGATORIO en recambio plasmático por PTT y qué fármaco antihipertensivo debe suspenderse 24–48 h antes de aféresis?", "Plasma fresco congelado (PFC) obligatorio en PTT para aportar ADAMTS13 (nunca solo albúmina); suspender IECA 24–48 h antes de aféresis por riesgo de reacción anafilactoide grave mediada por bradicinina."),
                card("¿Por qué el síndrome de hiperviscosidad por IgM (Waldenström) responde en 1–2 sesiones de plasmaféresis mientras enfermedades mediadas por IgG requieren ~5 sesiones en días alternos?", "Porque ~80 % de la IgM es intravascular (1 volumen plasmático remueve ~63 %), mientras ~55 % de la IgG reside en espacio extravascular y se redistribuye lentamente al plasma entre sesiones."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 64 años con linfoma de Hodgkin en quimioterapia ingresa por anemia sintomática (Hb 6.5 g/dL) sin sangrado activo. Su médico de guardia indica 2 concentrados eritrocitarios estándar leucorreducidos. ¿Qué dos correcciones basadas en PBM y medicina transfusional debes realizar antes de liberar la orden?",
                    [
                        "Cambiar a 1 solo concentrado eritrocitario (política de unidad única con reevaluación) y exigir componente IRRADIADO para prevenir TA-GVHD en linfoma de Hodgkin",
                        "Aumentar a 3 unidades estándar para alcanzar Hb >10 g/dL y agregar furosemida profiláctica",
                        "Solicitar sangre lavada y congelada sin necesidad de irradiación",
                        "Contraindicar toda transfusión porque Hb 6.5 g/dL está por encima del umbral AABB",
                    ],
                    0,
                    "En adultos estables sin sangrado masivo se indica una unidad a la vez (PBM) y el linfoma de Hodgkin es indicación obligatoria de hemoderivados irradiados para evitar TA-GVHD.",
                ),
                preg(
                    "Una mujer de 76 años con insuficiencia cardiaca con FEVI preservada y ERC estadio 4 recibe 2 concentrados eritrocitarios en 3 horas por Hb 7.2 g/dL. A los 45 minutos de terminar presenta ortopnea severa, SpO2 83 %, PA 186/104 mmHg, FC 118 lpm, ingurgitación yugular, estertores bilaterales, temperatura 36.6 °C y NT-proBNP de 9,200 pg/mL. ¿Cuál es el diagnóstico y tratamiento inmediato?",
                    [
                        "TRALI; intubación inmediata y evitar diuréticos por riesgo de colapso hemodinámico",
                        "TACO (sobrecarga circulatoria asociada a transfusión); oxígeno suplementario, posición sentada, furosemida IV y ventilación no invasiva si persiste dificultad respiratoria",
                        "Reacción hemolítica aguda; hidratación vigorosa con NaCl 0.9 % a 500 mL/h",
                        "Anafilaxia transfusional; adrenalina IM 0.5 mg y cristaloides rápidos",
                    ],
                    1,
                    "Hipertensión, ingurgitación yugular, ausencia de fiebre y elevación marcada de péptidos natriuréticos dentro de las 6 horas postransfusión confirman TACO, que responde a diuréticos de asa y reducción de precarga.",
                ),
                preg(
                    "Un paciente de 52 años con sangrado digestivo resuelto recibe una unidad de plasma fresco congelado y 2 horas después desarrolla hipoxemia súbita (PaO2/FiO2 160), infiltrados alveolares bilaterales en radiografía, fiebre de 38.5 °C, PA 84/50 mmHg, sin ingurgitación yugular, con presión venosa central baja y BNP normal. ¿Qué medida es correcta?",
                    [
                        "Administrar bolos repetidos de furosemida IV 80 mg para secar el edema pulmonar",
                        "Diagnosticar TRALI, suspender cualquier infusión pendiente, brindar soporte de oxígeno/ventilación mecánica protectora sin diuréticos agresivos y notificar al banco de sangre para diferir al donador",
                        "Reanudar el plasma a menor velocidad tras administrar difenhidramina",
                        "Administrar adrenalina IM y declarar el evento como urticaria leve",
                    ],
                    1,
                    "Edema pulmonar no cardiogénico agudo <6 h con hipotensión, fiebre y BNP normal define TRALI; el manejo es soporte ventilatorio protector evitando diuréticos que agraven la hipotensión y notificando al banco de sangre.",
                ),
                preg(
                    "A los 20 minutos de iniciar una transfusión de plaquetas por aféresis en un paciente neutropénico, presenta escalofríos intensos, fiebre de 39.8 °C (basal 36.8 °C), PA 76/44 mmHg y taquicardia de 136 lpm. La verificación de etiquetas paciente-bolsa es correcta. ¿Cuál es la causa más probable y conducta inmediata?",
                    [
                        "Reacción febril no hemolítica benigna; dar paracetamol y continuar la infusión",
                        "Contaminación bacteriana y sepsis transfusional (riesgo máximo en plaquetas almacenadas a 20–24 °C); detener transfusión, cambiar equipo con NaCl 0.9 %, tomar hemocultivos de paciente y bolsa e iniciar antibióticos empíricos de amplio espectro IV de inmediato",
                        "TACO inicial; administrar furosemida IV",
                        "Reacción hemolítica tardía por anticuerpo anti-Kidd",
                    ],
                    1,
                    "Fiebre >=39 °C con rigidez y choque séptico durante transfusión plaquetaria señala contaminación bacteriana hasta demostrar lo contrario y exige suspensión, cultivos pareados y antibióticos urgentes.",
                ),
                preg(
                    "Una mujer de 29 años con anemia de células falciformes recibió 2 CE hace 7 días (Hb pretransfusional 7.4 g/dL, postransfusional 9.3 g/dL). Hoy regresa con dolor óseo, ictericia intensa, orina oscura, Hb de 5.2 g/dL (menor a su basal), LDH 2,100 U/L y reticulocitos caídos a 0.8 %. ¿Cuál es el manejo correcto?",
                    [
                        "Transfundir de inmediato 3 CE adicionales para llevar la Hb nuevamente a >9 g/dL",
                        "Diagnosticar síndrome de hiperhemólisis, EVITAR nuevas transfusiones (que aceleran la hemólisis) e iniciar inmunoglobulina IV + corticosteroides IV (y considerar eculizumab si progresa)",
                        "Indicar recambio eritrocitario masivo de urgencia con 6 unidades O negativo",
                        "Realizar esplenectomía de urgencia en las siguientes 6 horas",
                    ],
                    1,
                    "Una caída de Hb por debajo del valor pretransfusional acompañada de hemólisis marcada y reticulocitopenia en anemia falciforme define síndrome de hiperhemólisis: transfundir empeora la destrucción y el tratamiento es inmunomodulación (IGIV + esteroide).",
                ),
                preg(
                    "Un paciente politraumatizado en protocolo de transfusión masiva ha recibido 8 CE, 8 PFC y 2 aféresis plaquetarias en 90 minutos. Persiste con sangrado difuso en capa e hipotensión refractaria a norepinefrina; el ECG muestra QTc de 540 ms y la gasometría reporta Ca2+ ionizado de 0.72 mmol/L. ¿Qué intervención inmediata revierte esta causa clave de la tétrada letal?",
                    [
                        "Administrar cloruro o gluconato de calcio IV para llevar el Ca2+ ionizado >1.1–1.2 mmol/L, revertir la toxicidad por citrato y restaurar hemostasia y contractilidad",
                        "Administrar bicarbonato de sodio en bolo para bajar aún más el calcio libre",
                        "Infundir únicamente 4 unidades adicionales de PFC sin electrolitos",
                        "Administrar sulfato de magnesio 4 g IV en bolo rápido",
                    ],
                    0,
                    "La hipocalcemia ionizada por quelación con citrato de los hemoderivados deteriora simultáneamente la cascada de coagulación y el inotropismo cardiaco; requiere reposición inmediata de calcio IV.",
                ),
                preg(
                    "Un varón de 61 años con deficiencia confirmada severa de IgA y antecedente de anafilaxia transfusional grave ingresa por hemorragia digestiva con Hb de 6.3 g/dL. ¿Qué especificación del banco de sangre previene la recurrencia de anafilaxia?",
                    [
                        "Concentrados eritrocitarios irradiados únicamente",
                        "Concentrados eritrocitarios LAVADOS con solución salina (o de donador deficiente de IgA) para eliminar las proteínas plasmáticas remanentes",
                        "Premedicación con paracetamol y difenhidramina con bolsa estándar",
                        "Transfusión de sangre total fresca sin filtrar",
                    ],
                    1,
                    "En déficit severo de IgA con anticuerpos anti-IgA, los eritrocitos lavados eliminan >95 % del plasma residual (IgA) previniendo anafilaxia mortal.",
                ),
                preg(
                    "Un varón de 46 años con púrpura trombocitopénica trombótica (PTT) inmune confirmada (PLASMIC 7, esquistocitos 6 %, plaquetas 12,000/µL) iniciará recambio plasmático terapéutico urgente (ASFA Categoría I). ¿Cuál es el líquido de reposición obligatorio y qué medicamento antihipertensivo previo debe suspenderse?",
                    [
                        "Albúmina al 5 % exclusiva y mantener lisinopril para controlar presión arterial",
                        "Plasma fresco congelado (PFC) obligatorio para aportar ADAMTS13, y suspender IECA (ej. lisinopril/enalapril) por riesgo de reacción anafilactoide grave mediada por bradicinina",
                        "Solución salina 0.9 % alternada con hidroxietilalmidón y continuar captopril",
                        "Concentrado de complejo protrombínico sin plasma y suspender betabloqueadores",
                    ],
                    1,
                    "En PTT el RPT remueve autoanticuerpos anti-ADAMTS13 y DEBE reponer con PFC para aportar la metaloproteasa funcional; los IECA deben suspenderse antes de aféresis por acumulación de bradicinina.",
                ),
            ],
            "caso": {
                "titulo": "Piso de Hematología y Banco de Sangre: PBM, reacción aguda y aféresis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a un varón de 68 años con cirrosis compensada y hernia inguinal programada para cirugía en 5 semanas, con Hb de 9.8 g/dL, VCM 74 fL, ferritina 18 ng/mL y saturación de transferrina de 9 %, sin intolerancia a esfuerzo. Un residente sugiere transfundir 2 CE dos días antes de la cirugía 'para que entre con Hb >11'. ¿Qué estrategia PBM indicas?",
                        "opciones": [
                            {"t": "Aprobar los 2 CE preoperatorios porque todo paciente quirúrgico necesita Hb >11 g/dL", "ok": False, "ir": "n1", "fb": "Contradice por completo el PBM y AABB 2023: transfundir profilácticamente una ferropenia tratable expone sin beneficio a TACO, TRALI y aloinmunización."},
                            {"t": "Aplicar el Pilar 1 de PBM: estudiar la causa de ferropenia y administrar hierro intravenoso ahora (5 semanas antes) para optimizar su eritropoyesis endógena sin transfusiones innecesarias", "ok": True, "ir": "n2", "fb": "Excelente aplicación de Patient Blood Management: trataste la raíz fisiopatológica a tiempo y evitaste exponer al paciente a sangre alogénica."},
                            {"t": "Indicar plasma fresco congelado preoperatorio para corregir su INR de 1.4", "ok": False, "ir": "n1", "fb": "El PFC no corrige INR leves (1.3–1.6) y eleva la presión portal y el riesgo de sangrado/TACO en cirrosis."},
                        ],
                    },
                    "n2": {
                        "texto": "Esa misma tarde te llaman de emergencia por otra paciente: mujer de 62 años con LMA que a los 30 minutos de iniciar un concentrado eritrocitario presenta escalofríos súbitos, dolor lumbar intenso, disnea, PA 82/48 mmHg, FC 128 lpm, T 38.9 °C y orina rojiza en la sonda Foley. ¿Cuál es tu secuencia inmediata?",
                        "opciones": [
                            {"t": "Bajar el goteo a la mitad, dar paracetamol e hidrocortisona y terminar la unidad en 4 horas", "ok": False, "ir": "n2", "fb": "Error catastrófico: continuar infundiendo sangre incompatible dispara la hemólisis intravascular, la CID y la mortalidad."},
                            {"t": "Detener la transfusión de inmediato, cambiar el equipo manteniendo vía con NaCl 0.9 %, verificar identidad paciente-bolsa, iniciar reanimación hídrica vigorosa (meta diuresis >=1 mL/kg/h) y notificar al banco de sangre enviando bolsa + pruebas de hemólisis y Coombs directo", "ok": True, "ir": "n3", "fb": "Respuesta impecable ante sospecha de reacción hemolítica aguda: interrumpiste la exposición, protegiste el riñón y activaste el protocolo de hemovigilancia."},
                            {"t": "Administrar furosemida 80 mg IV sin líquidos asumiendo TACO", "ok": False, "ir": "n2", "fb": "Incorrecto: el dolor lumbar, fiebre alta, hipotensión y hemoglobinuria señalan hemólisis aguda, donde la hipovolemia por diurético precipita necrosis tubular aguda."},
                        ],
                    },
                    "n3": {
                        "texto": "Finalmente, en UCI interconsultan por una mujer de 34 años con fiebre, petequias, confusión, Hb 7.1 g/dL, plaquetas 14,000/µL, creatinina 1.6 mg/dL, Coombs negativo y 7 % de esquistocitos (PLASMIC 7). El residente propone transfundir 2 aféresis plaquetarias antes de colocar el catéter de aféresis y programar RPT con albúmina 5 %. ¿Qué dos órdenes corriges?",
                        "opciones": [
                            {"t": "Aprobar ambas órdenes porque las plaquetas <20,000 siempre se transfunden antes de catéter y la albúmina es más segura que el plasma", "ok": False, "ir": "n3", "fb": "Doble trampa clásica de PTT: transfundir plaquetas alimenta la microtrombosis letal y la albúmina NO aporta ADAMTS13."},
                            {"t": "Evitar transfusión profiláctica de plaquetas (no hay hemorragia vital activa; colocar catéter guiado por USG por experto) e iniciar RPT urgente con PLASMA FRESCO CONGELADO como reposición + esteroide +/- caplacizumab", "ok": True, "ir": "fin", "fb": "Maestría en medicina transfusional y aféresis ASFA Categoría I: salvaste a la paciente de trombosis agravada por plaquetas y garantizaste reposición real de ADAMTS13."},
                            {"t": "Esperar 5 días el resultado de actividad de ADAMTS13 antes de iniciar aféresis", "ok": False, "ir": "n3", "fb": "Inaceptable: sin RPT inmediato la mortalidad de la PTT supera el 80–90 %."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominio integral de medicina transfusional. Aplicaste PBM preoperatorio, neutralizaste una reacción hemolítica aguda con protocolo completo y guiaste un recambio plasmático Categoría I en PTT sin caer en trampas fatales.",
                    },
                },
            },
            "guias": [
                {"nombre": "AABB — Red Blood Cell Transfusion: 2023 AABB International Guidelines (Carson JL et al., JAMA)", "anio": 2023, "url": "https://jamanetwork.com/journals/jama/fullarticle/2810675"},
                {"nombre": "ASFA — Guidelines on the Use of Therapeutic Apheresis in Clinical Practice: Ninth Special Issue (Connelly-Smith L et al., J Clin Apher)", "anio": 2023, "url": "https://onlinelibrary.wiley.com/doi/10.1002/jca.22043"},
                {"nombre": "WHO — The Urgent Need to Implement Patient Blood Management: Policy Brief", "anio": 2021, "url": "https://www.who.int/publications/i/item/9789240035744"},
                {"nombre": "ISBT / IHN — Consensus Redefinition of Transfusion-Related Acute Lung Injury (TRALI) (Vlaar APJ et al., Transfusion)", "anio": 2019, "url": "https://onlinelibrary.wiley.com/doi/10.1111/trf.15311"},
            ],
        },
        # =====================================================================
        # TEMA 5: Cuidados paliativos integrales en Medicina Interna
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b5-cuidados-paliativos-integrales",
            "titulo": "Cuidados paliativos integrales en Medicina Interna",
            "subtitulo": "Integración temprana (OMS/ASCO/NOM-011), dolor oncológico y no oncológico con opioides, disnea refractaria, sedación paliativa y planificación anticipada",
            "anio": "R3",
            "bloque": 5,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Integración temprana de cuidados paliativos, titulación y rotación segura de opioides, control de disnea refractaria, sedación paliativa con midazolam y comunicación SPIKES",
            "minutos": 20,
            "preguntaInicial": "Un varón de 71 años con adenocarcinoma pancreático metastásico y TFG de 22 mL/min ingresa por dolor visceral intenso (EVA 9/10), mioclonías difusas y somnolencia tras recibir morfina oral en aumento durante 10 días: ¿qué síndrome explica su deterioro neurológico, qué opioide seguro eliges y cómo calculas la rotación sin desencadenar sobredosis ni abstinencia?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Aliviar el sufrimiento físico, emocional, social y espiritual es una competencia clínica obligatoria del internista, jamás un recurso reservado a las últimas horas de vida. Desde la integración temprana en cáncer, insuficiencia cardiaca, EPOC, cirrosis o ERC avanzada hasta la prescripción y rotación segura de opioides, el control de la disnea refractaria, la sedación paliativa proporcionada y la comunicación de malas noticias (SPIKES), esta lección consolida el estándar paliativo R3.",
                "secciones": [
                    {
                        "titulo": "Integración temprana, identificación de necesidades (SPICT/NECPAL) y marco normativo",
                        "rotulos": [
                            "Cuidados paliativos tempranos en enfermedades oncológicas y no oncológicas",
                            "Identificación proactiva: pregunta sorpresa, SPICT, NECPAL y PPS",
                            "Evaluación sistemática de síntomas con escala ESAS-r",
                            "Marco legal en México: NOM-011-SSA3-2014 y Ley General de Salud",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-cuidados-paliativos",
                            "Mapa integrador de cuidados paliativos tempranos, manejo seguro de opioides, control de disnea refractaria, sedación paliativa y protocolo SPIKES.",
                        ),
                        "puntos": [
                            "Los cuidados paliativos modernos (OMS y guía ASCO 2024) coexisten activamente con tratamientos modificadores de enfermedad desde el diagnóstico de una patología grave o amenazante para la vida, superando el modelo dicotómico curativo-terminal. El ensayo pivotal de Temel demostró que integrarlos tempranamente en cáncer pulmonar metastásico mejora calidad de vida, reduce depresión, evita quimioterapia agresiva fútil terminal e incluso prolonga la sobrevida; idéntico impacto sintomático aplica en insuficiencia cardiaca avanzada, EPOC GOLD IV, cirrosis Child-Pugh C, ERC terminal y demencia avanzada.",
                            "Para intervenir oportunamente antes de la fase agónica, el internista combina la **pregunta sorpresa** ('¿Me sorprendería si este paciente falleciera en los próximos 12 meses?') con instrumentos estructurados como **SPICT** o **NECPAL** —que evalúan hospitalizaciones no programadas repetidas, pérdida ponderal >10 %, deterioro funcional progresivo, hipoalbuminemia <2.5 g/dL o falla orgánica refractaria— junto con la escala **PPS (Palliative Performance Scale, 100 % a 0 %)**, predictor objetivo de sobrevida.",
                            "La carga sintomática en enfermedades crónicas avanzadas suele subestimarse gravemente si el médico solo pregunta de forma abierta '¿cómo se siente?'. La escala **ESAS-r** (Edmonton Symptom Assessment System revisada) cuantifica sistemáticamente de 0 a 10 nueve dominios cardinales —dolor, cansancio, somnolencia, náusea, falta de apetito, disnea, depresión, ansiedad y bienestar global— permitiendo priorizar intervenciones, monitorizar respuesta terapéutica y detectar clústeres de síntomas con rigor.",
                            "En México, los cuidados paliativos constituyen un derecho exigible regulado por la Ley General de Salud (artículos 166 Bis) y la **NOM-011-SSA3-2014**, que obliga al médico tratante a garantizar control efectivo del dolor y síntomas, evitar la obstinación terapéutica (encarnizamiento diagnóstico o terapéutico), respetar las decisiones de adecuación del esfuerzo terapéutico y documentar el plan paliativo y el documento de voluntad anticipada en el expediente clínico.",
                        ],
                    },
                    {
                        "titulo": "Control del dolor oncológico y no oncológico: escalera analgésica, opioides y coadyuvantes",
                        "rotulos": [
                            "Evaluación multidimensional del dolor y concepto de 'dolor total'",
                            "Principios de prescripción y titulación de opioides fuertes",
                            "Reglas de dosis de rescate y rotación segura de opioides",
                            "Coadyuvantes en dolor neuropático, óseo y visceral",
                        ],
                        "puntos": [
                            "El dolor en Medicina Interna exige un abordaje multidimensional —Cicely Saunders definió el **'dolor total'** integrando sufrimiento físico, psicológico, social y espiritual— y la clasificación fisiopatológica de su mecanismo predominante: nociceptivo somático (localizado, punzante, típico de metástasis óseas), visceral (difuso, profundo o cólico por distensión capsular u obstrucción) o neuropático (urente, eléctrico, alodinia por invasión neural o quimioterapia), orientando tanto el opioide como los coadyuvantes específicos.",
                            "La prescripción racional sigue la escalera analgésica de la OMS actualizada ('ascensor analgésico', iniciando directamente opioides fuertes en dolor moderado-intenso EVA >=7/10 sin perder tiempo en opioides débiles ineficaces): preferir la vía oral mientras sea viable, indicar SIEMPRE **a horario fijo (por reloj)** y jamás únicamente 'por razón necesaria', titular gradualmente según respuesta y evitar combinaciones irracionales de dos opioides prolongados o agonistas-antagonistas mixtos.",
                            "Todo paciente con opioide basal requiere prescripción simultánea de **dosis de rescate** para dolor irruptivo equivalente al **10–15 % de la dosis diaria total de 24 horas** (ofrecida cada 1–2 h VO o cada 30–60 min IV/SC); si precisa >=3–4 rescates al día, se suman al esquema basal. Al realizar **rotación de opioides** por analgesia insuficiente o toxicidad (ej. morfina VO:IV = 3:1; morfina VO:oxicodona VO ≈ 1.5–2:1), **reduce obligatoriamente 25–50 %** la dosis equianalgésica por tolerancia cruzada incompleta (75–90 % al rotar a metadona).",
                            "Los coadyuvantes potencian el control analgésico y reducen el consumo de opioides: en dolor neuropático son primera línea gabapentina, pregabalina, duloxetina o amitriptilina (vigilando efecto anticolinérgico en ancianos); en metástasis óseas dolorosas se combinan **dexametasona** (4–8 mg/día en ciclos cortos o 16 mg ante compresión medular), AINEs si no hay contraindicación renal/GI, antirresortivos (ácido zoledrónico o denosumab) y **radioterapia paliativa** en fracción única (8 Gy), el analgésico focal más eficaz.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con cáncer de mama y metástasis óseas recibe 60 mg/día de morfina oral con dolor basal controlado pero 2 episodios diarios de dolor irruptivo EVA 8/10. ¿Qué dosis exacta de rescate indicas y cómo rotas a oxicodona oral (razón 1.5:1)?",
                            "respuesta": "Rescate: 10–15 % de 60 mg/24 h = 6 a 9 mg (5–10 mg) de morfina oral de liberación inmediata c/1–2 h PRN. Rotación a oxicodona: dosis equianalgésica = 40 mg/día menos 25–50 % por tolerancia cruzada incompleta -> iniciar 20–30 mg/día divididos más rescates.",
                        },
                    },
                    {
                        "titulo": "Seguridad farmacológica de opioides en falla orgánica y manejo de efectos adversos",
                        "rotulos": [
                            "Selección segura de opioides en ERC (TFG <30) y cirrosis",
                            "Prevención obligatoria del estreñimiento inducido por opioides",
                            "Reconocimiento y manejo de neurotoxicidad inducida por opioides",
                            "Reversión titulada de depresión respiratoria con naloxona",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Selección segura de opioides en insuficiencia renal, manejo de efectos adversos y control de síntomas refractarios al final de la vida.",
                        ),
                        "puntos": [
                            "En insuficiencia renal avanzada (TFG <30 mL/min), la **morfina** acumula metabolitos renales activos (**morfina-3-glucurónido [M3G]** neurotóxico y **morfina-6-glucurónido [M6G]** sedante/depresor respiratorio), mientras codeína, tramadol y meperidina (normeperidina convulsivante) también deben **EVITARSE**. Los opioides más seguros en ERC avanzada o diálisis son **fentanilo** (sin metabolitos renales activos), **buprenorfina** (excreción biliar) y **metadona** (excreción fecal, vigilando QTc y vida media prolongada); en cirrosis descompensada reduce dosis y espacia intervalos para evitar encefalopatía.",
                            "A diferencia de la náusea y la somnolencia inicial (que generan tolerancia en 3–7 días), el **estreñimiento inducido por opioides NUNCA desarrolla tolerancia**. Por regla absoluta, todo paciente que inicia un opioide debe recibir desde el día 1 un **laxante estimulante** (senósidos o bisacodilo) combinado o no con un **osmótico** (polietilenglicol o lactulosa), evitando fibra formadora de volumen en pacientes deshidratados o encamados; en estreñimiento refractario se emplean PAMORAs (metilnaltrexona SC o naloxegol VO) que no revierten analgesia central.",
                            "La **neurotoxicidad inducida por opioides (NIO)** suele confundirse con metástasis cerebrales o progresión tumoral: debuta con somnolencia progresiva, delirium, alucinaciones visuales, **mioclonías multifocales**, hiperalgesia paradójica y alodinia (habitualmente disparada por deshidratación, lesión renal aguda o escalada rápida de morfina). Su manejo consiste en **rotar el opioide** a un agente seguro (fentanilo o buprenorfina) reduciendo 25–50 % la dosis equianalgésica, corregir deshidratación/sedantes concomitantes y añadir haloperidol si hay agitación.",
                            "La verdadera **depresión respiratoria** clínicamente significativa (frecuencia respiratoria <8 rpm con sedación profunda e hipoxemia/hipercapnia) exige rescate preciso: jamás administres un bolo completo de 0.4–2 mg de naloxona en usuarios crónicos de opioides oncológicos porque precipita abstinencia fulminante, edema pulmonar y dolor intratable; diluye 0.4 mg en 10 mL de NaCl 0.9 % y titula **0.04 mg IV cada 2–3 minutos** únicamente hasta restablecer una ventilación segura.",
                        ],
                    },
                    {
                        "titulo": "Manejo de disnea refractaria, obstrucción intestinal maligna, delirium y agonía",
                        "rotulos": [
                            "Tratamiento basado en evidencia de la disnea refractaria",
                            "Obstrucción intestinal maligna inoperable: farmacología dirigida",
                            "Abordaje del delirium terminal y síntomas digestivos",
                            "Manejo compasivo de estertores agónicos (secreciones premortem)",
                        ],
                        "puntos": [
                            "En **disnea refractaria** (cáncer pulmonar, EPOC terminal, fibrosis pulmonar o insuficiencia cardiaca avanzada), tras optimizar causas reversibles, la primera línea farmacológica avalada por ATS/ERS y ESMO son los **opioides sistémicos en dosis bajas** (morfina 2.5–5 mg VO o 1–2 mg IV/SC c/4 h en vírgenes, o incremento del 25 % si ya los usan), que atenúan la percepción cortical de ahogo sin causar depresión respiratoria ni acortar vida; combínalos con **ventilador facial de aire fresco** (estímulo del trigémino), reservando oxígeno solo si SpO2 <90 % y benzodiacepinas si predomina el pánico.",
                            "En la **obstrucción intestinal maligna (OIM) inoperable** (frecuente en cáncer de ovario, colon y gástrico), el manejo médico evita sondas nasogástricas crónicas en la mayoría de los casos combinando **dexametasona** (8–16 mg/día IV/SC por 3–5 días para reducir edema tumoral), antisecretores y antiespasmódicos (**butilhioscina** 60–120 mg/24 h SC u **octreótido** 300–600 µg/día SC), opioide parenteral y **haloperidol** (u olanzapina) antiemético; en obstrucción completa está **CONTRAINDICADA la metoclopramida** por agravar el cólico y riesgo de perforación.",
                            "El **delirium** afecta hasta al 80 % de los pacientes en sus últimos días. En fases no agónicas deben buscarse y corregirse causas reversibles (retención urinaria, impactación fecal, neurotoxicidad por opioides, hipercalcemia, hiponatremia, infecciones o fármacos anticolinérgicos/sedantes), aplicar medidas ambientales tranquilizadoras y reservar antipsicóticos en dosis bajas (haloperidol 0.5–1 mg IV/SC u olanzapina) para agitación grave o alucinaciones angustiantes.",
                            "Los **estertores agónicos** (ruido por secreciones faríngeas al perderse el reflejo deglutorio en el paciente inconsciente) angustian profundamente a la familia aunque rara vez incomodan al enfermo. El manejo compasivo combina educación empática familiar, **reposición en decúbito lateral**, retiro de hidratación IV excesiva y anticolinérgicos periféricos precoces (**butilhioscina** 20 mg SC c/4–6 h o glucopirrolato, que no cruzan BHE ni causan delirium), **EVITANDO la aspiración traqueal profunda** traumática.",
                        ],
                    },
                    {
                        "titulo": "Sedación paliativa: indicaciones, protocolo farmacológico (RASS-PAL) y bioética",
                        "rotulos": [
                            "Definición de síntoma refractario y criterios de indicación (ESMO 2023)",
                            "Protocolo farmacológico: midazolam, levomepromazina y RASS-PAL",
                            "Regla de oro: nunca sedar con opioides y mantener analgesia",
                            "Distinción ética y legal entre sedación paliativa y eutanasia",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b5-svg-cuidados-paliativos",
                            "Protocolo clínico y bioético de sedación paliativa (midazolam, RASS-PAL) frente a síntomas refractarios en enfermedad terminal.",
                        ),
                        "puntos": [
                            "La **sedación paliativa** (guía ESMO 2023) es la administración monitoreada y proporcional de fármacos sedantes para disminuir el nivel de conciencia lo estrictamente necesario para aliviar un **síntoma refractario** (delirium agitado intratable, disnea sofocante, dolor insoportable, estatus convulsivo o hemorragia catastrófica) en un paciente con enfermedad avanzada terminal (pronóstico de horas o días) tras el fracaso de terapias específicas dirigidas.",
                            "El sedante de primera línea es **midazolam** IV o subcutáneo por su inicio rápido y facilidad de titulación (bolo inicial 1–2.5 mg seguido de infusión continua de 0.5–1 mg/h ajustada según respuesta); ante delirium refractario o tolerancia se asocia o rota a **levomepromazina** (neuroléptico sedante) o, en tercer escalón, fenobarbital o propofol monitorizado. La profundidad se vigila periódicamente con la escala **RASS-PAL**, buscando siempre la dosis mínima que asegure confort.",
                            "Dos reglas farmacológicas son innegociables durante la sedación paliativa: primero, **NUNCA intentar sedar escalando opioides en monoterapia** (no son sedantes; escalarlos induce mioclonías, neurotoxicidad y depresión respiratoria sin garantizar confort); segundo, **MANTENER siempre la analgesia opioide basal** porque midazolam carece de acción analgésica y retirar el opioide provoca dolor oculto y síndrome de abstinencia.",
                            "El internista debe explicar con absoluta claridad a la familia que la **sedación paliativa NO es eutanasia** y cuenta con respaldo ético y legal pleno (principio del doble efecto y NOM-011-SSA3-2014): su **intención** es aliviar sufrimiento refractario (jamás provocar la muerte), emplea dosis de sedantes tituladas proporcionalmente al síntoma, el resultado esperado es el confort y estudios multicéntricos confirman que **no acorta la supervivencia**.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente terminal con cáncer pulmonar sufre disnea sofocante refractaria a morfina titulada y ventilador (RASS +3), habiendo consentido sedación paliativa. ¿Qué sedante inicias, qué haces con su morfina basal y con qué escala titulas?",
                            "respuesta": "Iniciar midazolam IV/SC en bolo e infusión continua (primera línea ESMO 2023), MANTENER obligatoriamente la infusión basal de morfina (nunca sedar solo con opioides ni suspender analgesia) y titular a confort mínimo efectivo con la escala RASS-PAL.",
                        },
                    },
                    {
                        "titulo": "Comunicación de malas noticias (SPIKES), planificación anticipada y cuidado en la agonía",
                        "rotulos": [
                            "Protocolo SPIKES y respuestas empáticas NURSE",
                            "Objetivos de cuidado, adecuación terapéutica y desactivación de DAI",
                            "Planificación anticipada de decisiones y voluntad anticipada",
                            "Atención clínica en las últimas horas: desprescripción y vía subcutánea",
                        ],
                        "puntos": [
                            "Comunicar pronóstico adverso es una habilidad entrenable estructurada por el protocolo **SPIKES**: **S**etting (entorno privado, sentado, sin prisas), **P**erception (explorar qué entiende el paciente antes de hablar), **I**nvitation (preguntar cuánta información desea), **K**nowledge (entregar información clara sin jerga tras frase de advertencia), **E**motions (responder empáticamente con **NURSE**: Nombrar, Entender, Respetar, Soportar, Explorar) y **S**trategy/Summary (acordar plan concreto de acompañamiento).",
                            "Las conversaciones de **objetivos de cuidado (goals of care)** alinean tratamientos con los valores del paciente y fundamentan la **adecuación del esfuerzo terapéutico** (no iniciar o retirar medidas desproporcionadas como ventilación mecánica, RCP fútil, hemodiálisis o vasopresores cuando solo prolongan la agonía). En cardiópatas terminales conversa proactivamente la **desactivación de las terapias de choque del DAI** (manteniendo función de marcapasos), evitando descargas dolorosas fútiles al morir.",
                            "La **planificación anticipada de decisiones** inicia tempranamente mientras el paciente conserva competencia, documentando sus preferencias sobre reanimación, intubación, lugar preferido de cuidado y representante subrogado en un **Documento de Voluntad Anticipada**. Asimismo, en fase terminal avanzada la evidencia demuestra que la nutrición enteral/parenteral invasiva y la hidratación intravenosa agresiva no prolongan la vida ni mejoran bienestar, y sí agravan edema, ascitis y secreciones.",
                            "Al reconocer clínicamente la **fase agónica** (días u horas finales: encamamiento total, somnolencia profunda, disfagia, piel moteada periférica y respiración de Cheyne-Stokes), lidera la **desprescripción racional** (retirar estatinas, hipoglucemiantes, antihipertensivos, anticoagulantes preventivos y laboratorios innecesarios), conserva solo medicación de confort por **vía subcutánea** (hipodermoclisis o infusor elastomérico con morfina, midazolam, haloperidol y butilhioscina) y acompaña a la familia en el duelo temprano.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de cuidados paliativos, opioides y síntomas refractarios en Medicina Interna",
                    "columnas": ["Escenario clínico", "Conducta / Fármaco de elección", "Alerta / Regla de seguridad R3"],
                    "filas": [
                        ["Dolor y rotación opioide", "Horario fijo + rescate 10–15 % dosis/24 h", "Al rotar opioide reducir dosis equianalgésica 25–50 % (75–90 % a metadona)"],
                        ["Opioide en ERC (TFG <30)", "Fentanilo, buprenorfina o metadona", "EVITAR morfina (M3G/M6G), codeína, tramadol y meperidina por neurotoxicidad"],
                        ["Estreñimiento y NIO", "Senósidos + PEG/lactulosa desde día 1; PAMORA si refractario", "El estreñimiento nunca desarrolla tolerancia; en mioclonías/delirium -> rotar opioide"],
                        ["Disnea refractaria", "Opioides dosis bajas + ventilador facial manual", "Oxígeno solo si SpO2 <90 %; los opioides titulados NO acortan la sobrevida"],
                        ["Obstrucción maligna / Estertores", "OIM: dexametasona + butilhioscina/octreótido; Estertores: lateral + butilhioscina", "PROHIBIDA metoclopramida en OIM completa; NO aspirar tráquea en estertores agónicos"],
                        ["Sedación paliativa", "Midazolam IV/SC (titular con RASS-PAL) + mantener opioide basal", "NUNCA sedar solo con opioides; intención de alivio proporcional != eutanasia"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir morfina, codeína, tramadol o meperidina en pacientes con TFG <30 mL/min, precipitando neurotoxicidad por opioides (mioclonías, delirium y depresión respiratoria).",
                    "Iniciar un opioide sin profilaxis laxante desde el día 1 o indicar únicamente analgesia 'por razón necesaria' en dolor crónico intenso.",
                    "Administrar bolos completos de 0.4–2 mg de naloxona IV en pacientes con dolor crónico oncológico en lugar de titular 0.04 mg IV cada 2–3 minutos.",
                    "Indicar metoclopramida en una obstrucción intestinal maligna completa o realizar aspiración traqueal traumática repetida en estertores agónicos.",
                    "Intentar lograr sedación paliativa escalando morfina en monoterapia o suspender el opioide basal al iniciar midazolam.",
                ],
                "perlas": [
                    "Los cuidados paliativos tempranos integrados al manejo oncológico o de insuficiencia orgánica mejoran calidad de vida y no acortan la supervivencia.",
                    "Al rotar opioides reduce SIEMPRE la dosis equianalgésica calculada en 25–50 % por tolerancia cruzada incompleta (y 75–90 % al pasar a metadona).",
                    "El estreñimiento inducido por opioides jamás genera tolerancia: todo opioide requiere laxante estimulante/osmótico desde la primera receta.",
                    "En disnea refractaria avanzada, el ventilador facial manual y dosis bajas de opioides son superiores al oxígeno en pacientes normoxémicos.",
                    "La sedación paliativa titulada con midazolam bajo escala RASS-PAL alivia síntomas refractarios con pleno respaldo ético-legal y es distinta a la eutanasia.",
                    "En pacientes terminales portadores de desfibrilador automático implantable (DAI), conversa proactivamente la desactivación de descargas para evitar choques dolorosos en la agonía.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque cinco de Medicina Interna R3 con una competencia transversal insustituible: los cuidados paliativos integrales. Hoy dominaremos la integración temprana en cáncer y falla orgánica avanzada, el uso experto y seguro de opioides, el control de síntomas refractarios, la sedación paliativa ética y la comunicación clínica de alto nivel.",
                "puentes": [
                    "Comencemos derribando el mito de que los cuidados paliativos son solo para las últimas horas: veremos integración temprana, herramientas SPICT y NECPAL, escala ESAS-r y la NOM-011-SSA3-2014.",
                    "Entremos en el manejo del dolor multidimensional con el uso correcto de la escalera OMS, dosis de rescate del 10 al 15 %, reglas de rotación segura y coadyuvantes clave.",
                    "A continuación blinda tu práctica contra las trampas farmacológicas más frecuentes: selección de opioides en insuficiencia renal, profilaxis laxante obligatoria, neurotoxicidad y titulación de naloxona.",
                    "Abordaremos después cuatro síntomas complejos de piso: disnea refractaria, obstrucción intestinal maligna inoperable, delirium terminal y manejo compasivo de estertores agónicos.",
                    "Profundizaremos en la sedación paliativa según las guías ESMO 2023: definición de síntoma refractario, protocolo con midazolam y RASS-PAL, y su clara distinción bioética frente a la eutanasia.",
                    "Finalizaremos entrenando el protocolo SPIKES para malas noticias, las decisiones de adecuación terapéutica, la desactivación del DAI y la desprescripción compasiva en la agonía.",
                ],
                "cierre": "Cuando ya no es posible curar, la Medicina Interna alcanza su máxima expresión científica y humana al aliviar el sufrimiento con precisión farmacológica, ética irreprochable y presencia compasiva.",
            },
            "tarjetas": [
                card("¿Qué herramientas clínicas permiten identificar tempranamente necesidades paliativas en pacientes oncológicos y no oncológicos antes de la agonía?", "La pregunta sorpresa ('¿Me sorprendería si falleciera en 12 meses?'), criterios estructurados SPICT o NECPAL, escala funcional PPS y evaluación sistemática de síntomas ESAS-r."),
                card("¿Qué porcentaje de la dosis diaria total de opioide corresponde a cada dosis de rescate para dolor irruptivo y qué ajuste se aplica al rotar a otro opioide?", "Rescate: 10–15 % de la dosis total de 24 horas (c/1–2 h VO o c/30–60 min IV/SC). Al rotar a otro opioide reducir la dosis equianalgésica 25–50 % por tolerancia cruzada incompleta (75–90 % a metadona)."),
                card("¿Qué opioides deben EVITARSE en insuficiencia renal avanzada (TFG <30 mL/min) y cuáles son las alternativas más seguras?", "Evitar morfina (acumula metabolitos M3G/M6G), codeína, tramadol y meperidina. Opciones más seguras en TFG <30 mL/min: fentanilo, buprenorfina y metadona (con vigilancia de QTc)."),
                card("¿Por qué todo paciente que inicia opioides debe recibir laxante desde el día 1 y qué fármacos se utilizan en estreñimiento refractario?", "Porque el estreñimiento inducido por opioides NUNCA desarrolla tolerancia; iniciar senósidos/bisacodilo +/- polietilenglicol o lactulosa desde día 1, y PAMORAs (metilnaltrexona/naloxegol) en refractario."),
                card("¿Qué signos clínicos caracterizan a la neurotoxicidad inducida por opioides (NIO) y cuál es su manejo inmediato?", "Somnolencia progresiva, delirium, alucinaciones visuales, mioclonías multifocales, hiperalgesia y alodinia (típica por acumulación de M3G/M6G); se trata rotando el opioide con reducción de 25–50 % e hidratación."),
                card("¿Cómo debe administrarse naloxona ante depresión respiratoria por opioides en un paciente con dolor crónico oncológico para evitar abstinencia fulminante?", "Diluir 0.4 mg de naloxona en 10 mL de NaCl 0.9 % y administrar bolos titulados de 0.04 mg (1 mL) IV cada 2–3 minutos únicamente hasta restaurar ventilación segura."),
                card("¿Cuál es el manejo basado en evidencia de la disnea refractaria en enfermedad avanzada (cáncer, EPOC, IC) y cuándo está indicado el oxígeno?", "Opioides sistémicos en dosis bajas (primera línea farmacológica) + ventilador facial manual; el oxígeno suplementario solo aporta beneficio sintomático si existe hipoxemia (SpO2 <90 %)."),
                card("¿Qué combinación farmacológica es de elección en obstrucción intestinal maligna inoperable y qué fármaco está estrictamente contraindicado en obstrucción completa?", "Dexametasona + antisecretores (butilhioscina u octreótido) + opioide parenteral + haloperidol; la metoclopramida (procinético) está CONTRAINDICADA en obstrucción completa por cólico severo y riesgo de perforación."),
                card("¿Cómo se manejan los estertores agónicos (secreciones premortem) en un paciente inconsciente en sus últimas horas?", "Explicación empática a la familia, posicionamiento en decúbito lateral, evitar sobrecarga hídrica y butilhioscina SC (o glucopirrolato) precoz; EVITAR aspiración traqueal profunda traumática."),
                card("Según las guías ESMO 2023, ¿cuál es el sedante de primera línea en sedación paliativa, con qué escala se titula y qué error crítico debe evitarse con los opioides?", "Midazolam IV/SC (segunda línea levomepromazina), titulado con escala RASS-PAL. NUNCA sedar escalando opioides solos, y MANTENER siempre la analgesia basal opioide durante la sedación."),
                card("¿En qué se diferencia éticamente y legalmente la sedación paliativa de la eutanasia?", "La sedación paliativa busca aliviar sufrimiento refractario (no causar muerte), utiliza dosis proporcionales de sedantes tituladas al confort, respeta el principio del doble efecto y no acorta la sobrevida."),
                card("¿Qué significan los seis pasos del protocolo SPIKES para comunicar malas noticias y qué dispositivo cardiaco conviene evaluar para desactivar en fase terminal?", "Setting, Perception, Invitation, Knowledge, Emotions (NURSE) y Strategy/Summary. En pacientes terminales con DAI debe conversarse la desactivación de descargas de choque manteniendo marcapasos."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 72 años con cáncer de próstata metastásico y enfermedad renal crónica (TFG 19 mL/min) recibe morfina oral 60 mg/día desde hace 8 días. Ingresa con somnolencia intensa, alucinaciones visuales, sacudidas mioclónicas en extremidades e hiperalgesia cutánea difusa. ¿Cuál es la explicación más probable y la conducta correcta?",
                    [
                        "Progresión leptomeníngea aguda; duplicar la dosis de morfina IV y solicitar radioterapia holocraneal",
                        "Neurotoxicidad inducida por opioides debida a acumulación renal de metabolitos activos de morfina (M3G/M6G); suspender morfina, hidratar cuidadosamente y rotar a fentanilo o buprenorfina reduciendo la dosis equianalgésica 25–50 %",
                        "Abstinencia aguda por opioides; administrar meperidina 100 mg IV cada 4 horas",
                        "Intoxicación por gabapentina; administrar naloxona 2 mg IV en bolo único rápido",
                    ],
                    1,
                    "En TFG <30 mL/min los metabolitos activos M3G y M6G de la morfina se acumulan generando mioclonías, delirium e hiperalgesia; se debe rotar a un opioide sin metabolitos renales (fentanilo/buprenorfina) con reducción por tolerancia cruzada incompleta.",
                ),
                preg(
                    "Una mujer de 61 años con cáncer de colon metastásico tiene dolor abdominal bien controlado con 80 mg/día de morfina oral de liberación prolongada (40 mg c/12 h), pero presenta 2 episodios al día de dolor irruptivo intenso. ¿Cuál es la prescripción correcta de rescate?",
                    [
                        "Morfina oral de liberación inmediata 8–12 mg (prácticamente 10 mg, 10–15 % de la dosis diaria) cada 1–2 horas por razón necesaria",
                        "Aumentar la morfina de liberación prolongada a 40 mg cada 4 horas por razón necesaria",
                        "Administrar tramadol 50 mg vía oral únicamente si el dolor supera 9/10",
                        "Añadir un parche de fentanilo 25 µg/h únicamente cuando aparezca el pico de dolor",
                    ],
                    0,
                    "La dosis de rescate estándar para dolor irruptivo es el 10–15 % de la dosis total diaria de 24 horas en formulación de liberación inmediata; los parches transdérmicos y tabletas prolongadas jamás se usan para rescates agudos.",
                ),
                preg(
                    "Un varón de 68 años con cáncer pulmonar estadio IV y dolor crónico tratado con oxicodona crónica llega a urgencias tras duplicar accidentalmente su dosis: tiene frecuencia respiratoria de 6 rpm, cianosis, SpO2 84 % y responde solo a estímulo doloroso intenso. ¿Cuál es la forma correcta de administrar naloxona?",
                    [
                        "Administrar naloxona 2 mg IV en bolo rápido único para despertarlo completamente de inmediato",
                        "Asegurar ventilación/oxigenación y administrar naloxona diluida en bolos titulados de 0.04 mg IV cada 2–3 minutos hasta lograr FR >=10–12 rpm y ventilación segura",
                        "Contraindicar naloxona por completo y observar sin soporte ventilatorio",
                        "Administrar flumazenil 0.5 mg IV como antídoto específico de opioides",
                    ],
                    1,
                    "En usuarios crónicos de opioides oncológicos, bolos altos de naloxona desencadenan abstinencia severa, descarga adrenérgica y dolor refractario; se titulan microdosis de 0.04 mg IV c/2–3 min hasta restablecer la ventilación.",
                ),
                preg(
                    "Un paciente de 75 años con EPOC GOLD IV y fibrosis pulmonar terminal en cuidados paliativos presenta disnea basal refractaria (EVA 8/10) pese a broncodilatadores óptimos y rehabilitación; su saturación en reposo al aire ambiente es de 94 % (sin hipoxemia). ¿Qué intervención tiene mayor respaldo de evidencia para aliviar su disnea?",
                    [
                        "Oxígeno suplementario a 6 L/min continuo como única medida porque la disnea siempre responde al oxígeno",
                        "Opioides sistémicos en dosis bajas tituladas (ej. morfina oral 2.5–5 mg c/4 h) más ventilador facial de aire fresco",
                        "Suspender broncodilatadores e iniciar lorazepam 4 mg IV cada 6 horas como primera línea aislada",
                        "Administrar salbutamol nebulizado cada 30 minutos indefinidamente",
                    ],
                    1,
                    "En disnea refractaria normoxémica (SpO2 >=90 %), el oxígeno no supera al aire ambiente; los opioides en dosis bajas y el ventilador facial manual cuentan con la evidencia más sólida para reducir la sensación de ahogo.",
                ),
                preg(
                    "Una mujer de 59 años con carcinomatosis peritoneal por cáncer de ovario desarrolla obstrucción intestinal maligna completa inoperable con dolor cólico severo y vómitos fecaloides frecuentes. ¿Qué esquema farmacológico es apropiado y qué fármaco debes EVITAR estrictamente?",
                    [
                        "Iniciar metoclopramida 10 mg IV c/6 h en infusión continua para forzar el tránsito intestinal",
                        "Indicar dexametasona IV/SC + butilhioscina (u octreótido) + opioide parenteral + haloperidol, EVITANDO estrictamente metoclopramida por riesgo de cólico intenso y perforación",
                        "Administrar laxantes estimulantes en dosis altas por vía oral",
                        "Colocar nutrición parenteral total indefinida sin control sintomático",
                    ],
                    1,
                    "En obstrucción intestinal maligna completa inoperable, dexametasona, antisecretores (butilhioscina/octreótido), analgesia opioide y haloperidol controlan síntomas eficazmente; los procinéticos como metoclopramida están contraindicados.",
                ),
                preg(
                    "Un paciente de 79 años con insuficiencia cardiaca terminal en fase agónica (inconsciente, últimos días de vida) desarrolla ruido respiratorio húmedo en garganta (estertores agónicos) que angustia severamente a sus hijos, quienes piden que 'le aspiren los pulmones'. ¿Cuál es el manejo correcto?",
                    [
                        "Realizar aspiración endotraqueal profunda cada hora para eliminar completamente el ruido",
                        "Explicar con empatía que el ruido no suele causar sufrimiento al paciente inconsciente, colocarlo en decúbito lateral, suspender líquidos IV innecesarios e iniciar butilhioscina SC evitando aspiración profunda traumática",
                        "Administrar 2 litros de cristaloides IV para fluidificar las secreciones",
                        "Intubar al paciente en fase agónica solo para aspirar secreciones",
                    ],
                    1,
                    "Los estertores agónicos se abordan con educación familiar, cambio postural lateral, retiro de hidratación excesiva y anticolinérgicos periféricos (butilhioscina/glucopirrolato SC); la aspiración profunda genera trauma y mayor hipersecreción.",
                ),
                preg(
                    "Un varón de 64 años con carcinoma hepatocelular terminal y pronóstico de días presenta delirium hiperactivo refractario severo (RASS +3) pese a corrección de causas reversibles y haloperidol escalado. Tras deliberación ética y consentimiento del representante, decides iniciar sedación paliativa. ¿Qué indicación sigue las guías ESMO 2023?",
                    [
                        "Triplicar su dosis de morfina IV en monoterapia hasta que pierda la conciencia",
                        "Suspender su morfina basal e iniciar únicamente midazolam IV",
                        "Iniciar midazolam IV/SC en bolo y perfusión continua titulado según escala RASS-PAL para confort, MANTENIENDO su analgesia opioide basal",
                        "Administrar cloruro de potasio en infusión para abreviar el proceso",
                    ],
                    2,
                    "La sedación paliativa de primera línea emplea midazolam titulado por RASS-PAL manteniendo siempre la analgesia basal; nunca se seda con opioides solos y jamás se administran sustancias con intención letal.",
                ),
                preg(
                    "Un varón de 73 años con miocardiopatía isquémica terminal (FEVI 15 %, NYHA IV refractaria) y portador de desfibrilador automático implantable (DAI) expresa en una conversación de planificación anticipada que su prioridad es morir en paz sin reanimación ni maniobras invasivas. ¿Qué aspecto específico de su dispositivo debe abordarse proactivamente?",
                    [
                        "Mantener activas las descargas de desfibrilación porque apagar un DAI equivale legalmente a eutanasia",
                        "Conversar e implementar mediante consentimiento informado la desactivación programada de las terapias de choque del DAI (manteniendo función de marcapasos) para evitar descargas dolorosas e inútiles en la agonía",
                        "Extraer quirúrgicamente el generador del DAI de urgencia en quirófano",
                        "Esperar a que ocurra una tormenta eléctrica en agonía antes de informar a la familia",
                    ],
                    1,
                    "La desactivación consentida de descargas del DAI en un paciente terminal es una adecuación ética y legalmente respaldada del esfuerzo terapéutico que evita choques dolorosos fútiles en las últimas horas.",
                ),
            ],
            "caso": {
                "titulo": "Piso de Medicina Interna: dolor complejo, síntomas refractarios y transición paliativa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 67 años con adenocarcinoma de páncreas metastásico y ERC secundaria a nefropatía obstructiva (TFG 21 mL/min). Recibe morfina oral 90 mg/día desde hace 12 días por dolor abdominal, pero hoy ingresa somnolienta, desorientada, con sacudidas mioclónicas en brazos y dolor EVA 8/10 al mínimo roce. ¿Cuál es tu diagnóstico y acción terapéutica prioritaria?",
                        "opciones": [
                            {"t": "Aumentar morfina a 150 mg/día porque el dolor al roce indica dosis insuficiente", "ok": False, "ir": "n1", "fb": "Peligroso: la somnolencia, mioclonías e hiperalgesia en TFG 21 mL/min son signos clásicos de neurotoxicidad inducida por opioides (acumulación de M3G/M6G); escalar morfina empeorará el cuadro."},
                            {"t": "Diagnosticar neurotoxicidad inducida por opioides en ERC avanzada, suspender morfina, hidratar juiciosamente y rotar a fentanilo IV/SC o buprenorfina reduciendo la dosis equianalgésica 25–50 %, manteniendo profilaxis laxante", "ok": True, "ir": "n2", "fb": "Excelente juicio farmacológico R3: reconociste la NIO por metabolitos renales de morfina y ejecutaste una rotación segura hacia un opioide libre de acumulación renal."},
                            {"t": "Administrar naloxona 2 mg IV en bolo único y sustituir por meperidina IV", "ok": False, "ir": "n1", "fb": "Doble error: naloxona 2 mg precipita dolor y abstinencia brutales, y meperidina acumula normeperidina convulsivante en falla renal."},
                        ],
                    },
                    "n2": {
                        "texto": "Tres semanas después la paciente reingresa en fase terminal avanzada (PPS 20 %) con disnea refractaria severa por linfangitis carcinomatosa y derrame pleural recidivante ya drenado, angustiada (SpO2 92 % al aire ambiente) y sin respuesta tras optimizar dosis de fentanilo y ventilador facial. Su familia entra en pánico y pregunta si debes intubarla o ponerle nutrición parenteral. ¿Cómo conduces la reunión familiar?",
                        "opciones": [
                            {"t": "Aplicar el protocolo SPIKES con respuestas empáticas NURSE, explorar los valores previos de la paciente, explicar con claridad que la intubación y la nutrición parenteral son desproporcionadas y no mejoran sobrevida ni confort, y acordar un plan de adecuación terapéutica enfocado en alivio sintomático", "ok": True, "ir": "n3", "fb": "Comunicación clínica magistral: combinaste técnica estructurada (SPIKES/NURSE), honestidad pronóstica y protección contra la obstinación terapéutica."},
                            {"t": "Intubar de inmediato sin hablar con la familia y colocar nutrición parenteral total por protocolo", "ok": False, "ir": "n2", "fb": "Constituye obstinación terapéutica (encarnizamiento) contraria a la NOM-011-SSA3-2014 y a la evidencia paliativa en fase terminal."},
                            {"t": "Decir brevemente en el pasillo que 'ya no hay nada que hacer' y suspender toda medicación sintomática", "ok": False, "ir": "n2", "fb": "Inaceptable: siempre hay mucho por hacer para aliviar sufrimiento; nunca abandones al paciente ni comuniques noticias críticas sin privacidad ni plan de confort."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día siguiente la paciente entra en agonía con disnea sofocante refractaria y agitación severa (RASS +3) que no cede pese a ajustes de fentanilo y haloperidol. La familia otorga consentimiento informado para sedación paliativa, pero pregunta con temor si eso significa 'aplicar la eutanasia'. ¿Qué pauta farmacológica y aclaración ética ofreces?",
                        "opciones": [
                            {"t": "Explicar que la sedación paliativa busca aliviar sufrimiento refractario de forma proporcional (distinta a la eutanasia y sin acortar la vida), iniciar midazolam IV/SC titulado por escala RASS-PAL, MANTENER la infusión basal de fentanilo y desprescribir fármacos/monitoreos fútiles", "ok": True, "ir": "fin", "fb": "Desempeño paliativo sobresaliente: aplicaste el protocolo ESMO 2023 con rigor farmacológico y claridad bioética compasiva."},
                            {"t": "Suspender el fentanilo basal y sedar únicamente con bolos crecientes de morfina IV", "ok": False, "ir": "n3", "fb": "Error doble: nunca se seda con opioides solos y nunca debe retirarse la analgesia basal durante la sedación."},
                            {"t": "Negar la sedación paliativa porque en México sería ilegal sedar a un paciente terminal", "ok": False, "ir": "n3", "fb": "Falso: la sedación paliativa ante síntomas refractarios está plenamente respaldada por la NOM-011-SSA3-2014 y la bioética clínica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia clínica y humana. Resolviste una neurotoxicidad por opioides en ERC, condujiste una conversación SPIKES de adecuación terapéutica y ejecutaste una sedación paliativa ética y proporcionada.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASCO — Palliative Care for Patients With Cancer: ASCO Guideline Update (Sanders JJ et al., JCO)", "anio": 2024, "url": "https://ascopubs.org/doi/10.1200/JCO.24.00542"},
                {"nombre": "ESMO — Palliative Sedation: ESMO Clinical Practice Guidelines (Surges SM et al., Ann Oncol)", "anio": 2023, "url": "https://www.annalsofoncology.org/article/S0923-7534(23)00124-2/fulltext"},
                {"nombre": "ESMO — Management of Cancer Pain in Adult Patients: ESMO Clinical Practice Guidelines (Fallon M et al., Ann Oncol)", "anio": 2018, "url": "https://www.annalsofoncology.org/article/S0923-7534(19)31667-9/fulltext"},
                {"nombre": "WHO — Guidelines for the Pharmacological and Radiotherapeutic Management of Cancer Pain in Adults and Adolescents", "anio": 2018, "url": "https://www.who.int/publications/i/item/9789241550390"},
                {"nombre": "Secretaría de Salud (México) — NOM-011-SSA3-2014, Criterios para la atención de enfermos en situación terminal a través de cuidados paliativos (DOF)", "anio": 2014, "url": "https://www.dof.gob.mx/nota_detalle.php?codigo=5375019&fecha=09/12/2014"},
            ],
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(5, build_lessons(), anio="R3")

