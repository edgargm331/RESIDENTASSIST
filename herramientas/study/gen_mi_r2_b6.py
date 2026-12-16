"""Generador de Medicina Interna R2 Bloque 6: Hematología, Oncología Médica e Infectología Compleja.
Produce apps/study/galeria/mi-r2-b6.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote mi-r2-b6 en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r2-b6-svg-leucemias-nmp",
        "Leucemias agudas y crónicas, SMD y neoplasias mieloproliferativas",
        "Frotis y citometría · Urgencia LPA (ATRA) · SMD/IPSS-M · LMC (BCR::ABL1) · PV/TE/MFP",
        [
            ("1. LMA y LPA", "Urgencia absoluta en LPA t(15;17): ATRA inmediato ante sospecha + soporte CID", "En LMA >=20 % blastos (o mutaciones definitorias); en LPA iniciar ATRA antes de confirmar FISH/PCR, mantener fibrinógeno >150 y vigilar síndrome de diferenciación."),
            ("2. LLA y LLC", "LLA: inmunofenotipo, t(9;22) y profilaxis SNC · LLC: >=5,000 B clonales CD5+/CD23+", "En LLC asintomática: vigilancia (watch-and-wait). Con criterios iwCLL o del(17p)/TP53 usar inhibidores BTK (acalabrutinib/zanubrutinib) o venetoclax+obinutuzumab."),
            ("3. SMD y LMC", "SMD: displasia >=10 %, del(5q) -> lenalidomida, SF3B1 -> luspatercept, alto riesgo -> HMA", "LMC t(9;22) BCR::ABL1: ITC (imatinib/dasatinib/nilotinib; ponatinib si T315I). Metas ELN: <=10 % a 3 m, <=1 % a 6 m, <=0.1 % (RMM) a 12 m."),
            ("4. NMP Ph-", "JAK2 V617F (95 % PV, 55 % TE/MFP), CALR y MPL · Meta Hto <45 % en PV", "PV: flebotomía + AAS + citorreducción si >=60 a o trombosis. TE: descartar EvW adquirida si plaquetas >1,000k antes de AAS. MFP: dacriocitos, ruxolitinib."),
        ],
        nota="Nunca retrases el ATRA ante sospecha morfológica de LPA y recuerda revisar el frotis de sangre periférica en toda citopenia o leucocitosis inexplicada.",
    )
    write_clinical_svg(
        "mi-r2-b6-svg-linfoma-mieloma",
        "Linfomas y discrasias de células plasmáticas: diagnóstico y manejo",
        "Biopsia excisional y Lugano · LH vs LNH · Mieloma (SLiM-CRAB) · MGUS · Amiloidosis AL",
        [
            ("1. Linfomas: Base", "Biopsia excisional obligatoria (NO BAAF) · Estadificación Lugano (PET-TC Deauville 1–5)", "LH clásico: células Reed-Sternberg CD15+/CD30+, diseminación contigua, ABVD/BV-AVD. Tamizar SIEMPRE VHB (HBsAg y anti-HBc) antes de rituximab."),
            ("2. LNH Clave", "LDCBG (CD20+, R-CHOP/Pola-R-CHP) · Burkitt t(8;14) · Manto t(11;14) · Folicular t(14;18)", "Burkitt tiene Ki-67 ~100 % y máximo riesgo de lisis tumoral. En folicular indolente aplicar criterios GELF; en MALT gástrico erradicar H. pylori."),
            ("3. Mieloma IMWG", ">=10 % plasmáticas clonales + SLiM-CRAB · TC baja dosis o PET/RM (NO gammagrama óseo)", "CRAB: Ca >11, Cr >2/TFG <40, Hb <10, lesiones líticas. SLiM: >=60 % plasmáticas, CLL ratio >=100 (>=100 mg/L), >1 lesión focal >=5 mm en RM."),
            ("4. MGUS y AL", "MGUS: M <3 g/dL, <10 % plasmáticas, sin SLiM-CRAB -> solo vigilancia periódica", "Amiloidosis AL: rojo Congo + espectrometría de masas obligatoria (descartar AL antes de PYP por ATTR). En Waldenström con hiperviscosidad -> plasmaféresis."),
        ],
        nota="Un gammagrama óseo normal nunca descarta mieloma múltiple; y antes de diagnosticar amiloidosis ATTR por gammagrama PYP debes excluir siempre proteína monoclonal.",
    )
    write_clinical_svg(
        "mi-r2-b6-svg-cid-ptt-hit",
        "Trastornos complejos de coagulación: CID, PTT/SHU, HIT y trombofilias",
        "ISTH en CID · PLASMIC y recambio en PTT · 4Ts en HIT · Reglas transfusionales",
        [
            ("1. CID (ISTH >=5)", "Consumo plaquetas/fibrinógeno + TP largo + dímero D muy alto · Tratar causa subyacente", "Diferencia con cirrosis: factor VIII normal/alto en hepatopatía y bajo en CID. Transfundir hemoderivados solo ante sangrado activo o alto riesgo invasivo."),
            ("2. PTT vs SHU", "MAHA (esquistocitos, Coombs -, LDH alta) + trombocitopenia · PLASMIC >=6 predice ADAMTS13 <10 %", "PTT: emergencia -> recambio plasmático + esteroide + caplacizumab SIN esperar ADAMTS13 y SIN transfundir plaquetas. STEC-SHU: soporte sin antibióticos; SHUa: eculizumab."),
            ("3. HIT (4Ts >=4)", "IgG anti-FP4/heparina -> estado PROTROMBÓTICO (caída plaquetas >50 % días 5–10)", "Suspender TODA heparina e iniciar argatrobán/bivalirudina/fondaparinux/ACOD. PROHIBIDO iniciar warfarina en agudo (gangrena venosa) hasta plaquetas >=150k."),
            ("4. Trombofilias", "No pedir panel en trombosis aguda ni provocada · Estudiar fuera de anticoagulación activa", "Anticoagulación y consumo alteran PC, PS, AT y AL. En SAF triple positivo usar WARFARINA (ACODs contraindicados). En transfusión: distinguir TRALI de TACO."),
        ],
        nota="En PTT el recambio plasmático inmediato salva la vida; en HIT la heparina y la warfarina aguda matan por trombosis y necrosis cutánea.",
    )
    write_clinical_svg(
        "mi-r2-b6-svg-urgencias-onco",
        "Urgencias oncológicas en Medicina Interna: respuesta en la primera hora",
        "Neutropenia febril · Lisis tumoral · Compresión medular · SVCS · Hipercalcemia maligna",
        [
            ("1. Neutrop. Febril", "T >=38.3 °C (o >=38.0 x 1 h) + RAN <500 -> antipseudomónico IV <60 min (cefepime/pip-tazo/mero)", "Hemocultivos previos, SIN tacto rectal. Vancomicina solo por indicación específica (choque, CVC, piel, neumonía, SARM). MASCC >=21 permite manejo ambulatorio."),
            ("2. Lisis Tumoral", "Cairo-Bishop: ↑Úrico, ↑K+, ↑P, ↓Ca2+ -> hidratación IV vigorosa + alopurinol o rasburicasa", "Rasburicasa degrada urato ya formado en alto riesgo/SLT establecido (descartar déficit G6PD!). No alcalinizar orina ni reponer calcio en hipocalcemia asintomática."),
            ("3. Comp. Medular", "Dolor dorsal nuevo + debilidad/esfínteres -> dexametasona IV inmediata + RM columna COMPLETA", "La capacidad de deambular al diagnóstico define el pronóstico. Cirugía descompresiva + RT supera a RT sola en metástasis única con expectativa >3 meses."),
            ("4. SVCS y Ca2+", "SVCS: biopsia antes de RT/esteroide, salvo Yu grado 4 (estridor/coma) -> stent urgente", "Hipercalcemia maligna (PTHrP/osteólisis/calcitriol): NaCl 0.9 % vigoroso -> calcitonina (rápida) -> zoledrónico o denosumab (preferido si TFG <30)."),
        ],
        nota="En urgencias oncológicas el tiempo es órgano y sobrevida: antibiótico <60 min en neutropenia febril, dexametasona inmediata en compresión medular e hidratación precoz en SLT e hipercalcemia.",
    )
    write_clinical_svg(
        "mi-r2-b6-svg-vih-oportunistas",
        "VIH/SIDA avanzado e infecciones oportunistas: umbrales CD4 y tiempos TAR",
        "TAR basado en INSTI · PJP y esteroides · Toxoplasmosis · Criptococo · CMV/MAC · SIRI",
        [
            ("1. CD4 y Profilaxis", "TAR 1.ª línea: BIC/TAF/FTC o DTG + TDF/FTC (o 3TC) · CD4 <200 PJP · <100 Toxo/CrAg sérico", "TMP-SMX protege simultáneamente contra PJP (<200) y toxoplasmosis (<100 IgG+). Con inicio inmediato de TAR ya NO se indica profilaxis primaria para MAC."),
            ("2. PJP y Toxo", "PJP: hipoxemia + LDH alta + vidrio despulido -> TMP-SMX 21 d + PREDNISONA si PaO2 <70 o A-a >=35", "Toxoplasmosis cerebral (<100): anillos en ganglios basales -> pirimetamina+sulfadiazina+folínico (o TMP-SMX). Sin respuesta en 14 d sospechar linfoma SNC."),
            ("3. Criptococosis", "CD4 <100: CrAg LCR/suero + presión apertura -> AMBITION (AnfoB liposomal 10 mg/kg + 5FC + fluconazol)", "PL evacuadoras diarias si presión >=25 cmH2O (NO esteroides de rutina). DIFERIR TAR 4–6 semanas por alto riesgo de SIRI intracraneal letal."),
            ("4. CMV, TB y SIRI", "CMV (<50): retinitis 'queso y tomate'/colitis -> valganciclovir · MAC: macrólido + etambutol", "TB: iniciar TAR <=2 sem si CD4 <50 (2–8 sem si >=50), pero diferir 4–8 sem en meningitis TB. Con rifampicina duplicar dolutegravir a 50 mg c/12 h."),
        ],
        nota="Iniciar TAR temprano salva vidas en casi todas las oportunistas, EXCEPTO en meningitis criptocócica (diferir 4–6 sem) y meningitis tuberculosa (diferir 4–8 sem).",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Leucemias agudas y crónicas, síndromes mielodisplásicos y neoplasias mieloproliferativas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b6-leucemias-smd-nmp",
            "titulo": "Leucemias agudas y crónicas, síndromes mielodisplásicos y neoplasias mieloproliferativas",
            "anio": "R2",
            "bloque": 6,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Abordaje diagnóstico inicial de leucemias agudas y crónicas, urgencia de LPA con ATRA, SMD (IPSS-M), LMC (BCR::ABL1) y NMP Ph negativas (PV, TE y MFP)",
            "minutos": 18,
            "preguntaInicial": "Ingresa a urgencias un varón de 43 años con equimosis extensas, gingivorragia, leucocitos de 3,200/µL, plaquetas de 18,000/µL, fibrinógeno de 75 mg/dL, dímero D muy elevado y promielocitos hipergranulares con múltiples bastones de Auer en el frotis de sangre periférica: ¿qué fármaco debes iniciar de inmediato sin esperar el reporte de FISH o PCR, cómo sostienes su coagulopatía y qué complicación vigilas tras comenzar el tratamiento?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las neoplasias hematológicas mieloides y linfoides representan un reto cotidiano para el residente de Medicina Interna. Aunque el tratamiento definitivo se coordina con Hematología, es el internista quien reconoce la urgencia hemorrágica de una leucemia promielocítica aguda, diferencia la leucemia mieloide crónica de una reacción leucemoide, descarta causas reversibles antes de etiquetar un síndrome mielodisplásico y previene trombosis letales en policitemia vera o trombocitemia esencial. Aquí integrarás criterios diagnósticos OMS/ICC, estratificación pronóstica y decisiones inmediatas.",
                "secciones": [
                    {
                        "titulo": "Abordaje diagnóstico inicial de citopenias, leucocitosis y blastos circulantes",
                        "rotulos": [
                            "Valor irreemplazable del frotis periférico",
                            "Criterios OMS 5.ª edición e ICC para leucemia aguda",
                            "Inmunofenotipo, citogenética y secuenciación NGS",
                            "Diferenciación frente a imitadores reactivos",
                        ],
                        "puntos": [
                            "El estudio de toda citopenia, linfocitosis persistente o leucocitosis inexplicada inicia SIEMPRE con una revisión cuidadosa del frotis de sangre periférica, cuenta de reticulocitos corregida y marcadores de hemólisis o recambio celular (LDH, ácido úrico, haptoglobina y bilirrubina indirecta). El frotis aporta claves inmediatas que acotan el diagnóstico antes de la médula ósea: mieloblastos con bastones de Auer en LMA, promielocitos hipergranulares con haces de bastones en LPA, sombras de Gumprecht en LLC, desviación izquierda completa con basofilia marcada en LMC o dacriocitos con reacción leucoeritroblástica en mielofibrosis e infiltración medular.",
                            "Aunque históricamente el diagnóstico de leucemia aguda exigía al menos 20 % de blastos en médula ósea o sangre periférica, la 5.ª edición de la OMS (2022) y la Clasificación de Consenso Internacional (ICC) establecen que ciertas alteraciones genéticas definitorias —t(15;17)/PML::RARA, t(8;21)/RUNX1::RUNX1T1, inv(16)/CBFB::MYH11 y mutaciones de NPM1— confirman leucemia mieloide aguda independientemente de que los blastos sean inferiores al 20 %, priorizando la biología molecular sobre el conteo morfológico aislado y mejorando la oportunidad terapéutica.",
                            "La caracterización completa de toda neoplasia hematológica en aspirado y biopsia medular requiere cuatro pilares complementarios: morfología y citoquímica, inmunofenotipo por citometría de flujo multiparamétrica (linaje mieloide CD13/CD33/CD117/MPO frente a linfoide B CD19/CD20/CD22 o T CD3/CD7), citogenética convencional con FISH y paneles de secuenciación de nueva generación (NGS) que identifican mutaciones accionables y pronósticas como FLT3, IDH1, IDH2, TP53, BCR::ABL1, JAK2, CALR y MPL.",
                            "Antes de etiquetar una neoplasia clonal es indispensable descartar imitadores reactivos frecuentes en Medicina Interna: la reacción leucemoide por sepsis grave, abscesos ocultos o corticosteroides eleva neutrófilos con fosfatasa alcalina leucocitaria alta, sin basofilia ni cromosoma Filadelfia; de forma similar, las deficiencias de vitamina B12, ácido fólico o cobre, el consumo crónico de alcohol, la infección por VIH y fármacos mielotóxicos pueden simular displasia medular y pancitopenia completamente reversibles.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b6-svg-leucemias-nmp",
                            "Mapa integrador de leucemias agudas y crónicas, síndromes mielodisplásicos y neoplasias mieloproliferativas Filadelfia negativas.",
                        ),
                    },
                    {
                        "titulo": "Leucemia mieloide aguda (LMA) y urgencia absoluta en leucemia promielocítica aguda",
                        "rotulos": [
                            "Presentación clínica y estratificación ELN 2022",
                            "Inducción intensiva vs terapia dirigida en no candidatos",
                            "LPA t(15;17): ATRA inmediato y soporte de coagulopatía",
                            "Síndrome de diferenciación y su manejo urgente",
                        ],
                        "puntos": [
                            "La leucemia mieloide aguda (LMA) es la leucemia aguda más frecuente del adulto (mediana 68 años) y cursa con insuficiencia medular aguda (anemia, infecciones por neutropenia y sangrado por trombocitopenia), hiperplasia gingival (variantes monocíticas) o leucostasis. La estratificación ELN 2022 divide el riesgo en favorable (t(8;21), inv(16), NPM1 sin FLT3-ITD), intermedio y adverso (cariotipo complejo, del(5q)/-7, TP53, RUNX1, ASXL1) para guiar la consolidación o trasplante alogénico.",
                            "En adultos aptos sin comorbilidades graves la inducción estándar es el esquema 7+3 (citarabina 7 días más antraciclina 3 días), añadiendo inhibidores de FLT3 (midostaurina o quizartinib) si hay mutación FLT3. En adultos mayores o no candidatos a terapia intensiva, la combinación de un agente hipometilante (azacitidina o decitabina) más venetoclax (inhibidor de BCL-2) es el estándar moderno con altas tasas de remisión.",
                            "La leucemia promielocítica aguda (LPA), por translocación t(15;17)/PML::RARA, es una emergencia absoluta porque desencadena CID fulminante con hiperfibrinólisis y hemorragia intracraneal precoz. Ante la mera sospecha morfológica —SIN esperar FISH ni PCR— debe iniciarse de inmediato ácido holo-transretinoico (ATRA 45 mg/m2/día VO) con soporte transfusional agresivo manteniendo plaquetas >30,000–50,000/µL y fibrinógeno >150 mg/dL mediante crioprecipitados.",
                            "El régimen curativo ATRA más trióxido de arsénico (ATO, sumando antraciclina o gemtuzumab si leucocitos >10,000/µL) logra >90 % de curación, pero exige vigilar el síndrome de diferenciación (fiebre, aumento ponderal, edema pulmonar, derrames serosos, hipotensión y falla renal). Ante su aparición inicia de inmediato dexametasona 10 mg IV cada 12 horas y monitoriza QTc, potasio y magnesio por el ATO.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-leucemias-nmp",
                            "Algoritmo visual de leucemias agudas y crónicas destacando la emergencia de LPA con ATRA, las fases de LMC y las NMP.",
                        ),
                        "ejercicio": {
                            "pregunta": "Varón de 38 años con gingivorragia, Hb 7.8 g/dL, leucocitos 4,100/µL, plaquetas 14,000/µL, fibrinógeno 80 mg/dL y promielocitos con bastones de Auer; la PCR PML::RARA tarda 48 h. ¿Cuáles son tus dos primeras órdenes?",
                            "respuesta": "1) Iniciar ATRA oral (45 mg/m2/día) de inmediato sin esperar la confirmación molecular; 2) Transfundir crioprecipitados y plaquetas con metas de fibrinógeno >150 mg/dL y plaquetas >30,000–50,000/µL, evitando procedimientos invasivos innecesarios.",
                        },
                    },
                    {
                        "titulo": "Leucemia linfoblástica aguda (LLA) y leucemia linfocítica crónica (LLC)",
                        "rotulos": [
                            "LLA del adulto, cromosoma Filadelfia y santuario SNC",
                            "Diagnóstico de LLC y vigilancia en estadios iniciales",
                            "Criterios iwCLL de tratamiento y terapias dirigidas",
                            "Complicaciones inmunes y transformación de Richter",
                        ],
                        "puntos": [
                            "La leucemia linfoblástica aguda (LLA) representa ~20 % de las leucemias agudas adultas (75 % estirpe B y 25 % estirpe T, frecuentemente con masa mediastinal). Hasta 25–30 % de los adultos portan t(9;22) (LLA Ph+), tratada con inhibidores de tirosina cinasa (dasatinib o ponatinib) e inmunoterapia (blinatumomab anti-CD19/CD3 o inotuzumab anti-CD22). Toda LLA exige profilaxis intratecal del sistema nervioso central.",
                            "La leucemia linfocítica crónica (LLC) es la leucemia más frecuente en adultos mayores occidentales y suele detectarse de forma incidental. Su diagnóstico exige >=5,000 linfocitos B monoclonales/µL por citometría con inmunofenotipo CD5+, CD19+, CD23+ y expresión débil de CD20 (acompañados de sombras de Gumprecht en frotis); cifras <5,000/µL sin adenopatías ni citopenias definen linfocitosis B monoclonal.",
                            "La estadificación clínica emplea Rai (0–IV) o Binet (A–C) con una regla cardinal: observación activa (watch-and-wait) en estadios tempranos asintomáticos porque el tratamiento precoz no prolonga la sobrevida. Se trata solo ante criterios iwCLL: falla medular (Hb <10 o plaquetas <100k), organomegalia masiva/sintomática, síntomas B, duplicación linfocitaria <6 meses o citopenias autoinmunes refractarias.",
                            "Antes de tratar evalúa siempre del(17p), TP53 y estado mutacional IGHV. Las terapias dirigidas —inhibidores BTK de segunda generación (acalabrutinib o zanubrutinib) o esquemas finitos de venetoclax más obinutuzumab— desplazaron a la quimioterapia clásica. En el seguimiento vigila infecciones por hipogammaglobulinemia, anemia hemolítica autoinmune (Coombs+), trombocitopenia inmune y transformación de Richter a linfoma agresivo.",
                        ],
                    },
                    {
                        "titulo": "Síndromes mielodisplásicos (SMD): diagnóstico, pronóstico IPSS-M y manejo dirigido",
                        "rotulos": [
                            "Hematopoyesis ineficaz y criterios morfológicos",
                            "Alteraciones citogenéticas y moleculares con diana",
                            "Estratificación de riesgo IPSS-R e IPSS-M",
                            "Terapia de bajo riesgo vs alto riesgo y quelación",
                        ],
                        "puntos": [
                            "Los síndromes mielodisplásicos (SMD) son neoplasias clonales del adulto mayor (>70 años) definidas por hematopoyesis ineficaz: médula normo o hipercelular con citopenias periféricas persistentes (típicamente anemia macrocítica hiporregenerativa). El diagnóstico exige displasia morfológica >=10 % en al menos un linaje, <20 % blastos y/o alteraciones citogenéticas o clonales, tras excluir déficits de B12, folato, cobre, alcohol y fármacos.",
                            "Dos subtipos biológicos tienen terapias específicas de gran eficacia: el síndrome del(5q) aislado (mujeres mayores con anemia macrocítica y plaquetas normales o elevadas) alcanza independencia transfusional prolongada con lenalidomida; y el SMD con mutación SF3B1 o sideroblastos en anillo (>=15 %) tiene curso indolente y excelente respuesta al agente madurador eritroide luspatercept.",
                            "Las escalas pronósticas IPSS-R (citopenias, blastos y cariotipo) y su actualización molecular IPSS-M (31 genes incluyendo TP53 multihit, ASXL1, RUNX1 y SF3B1) dividen el abordaje en bajo riesgo —enfocado en mejorar calidad de vida y dependencia transfusional— frente a alto riesgo —orientado a modificar la historia natural y retrasar la progresión a LMA.",
                            "En bajo riesgo se utilizan eritropoyetina (si EPO sérica <500 mUI/mL), luspatercept, lenalidomida en del(5q) y soporte transfusional con quelación de hierro (deferasirox) si ferritina >1,000 ng/mL tras >20 unidades en pacientes con sobrevida prolongada. En alto riesgo el estándar son hipometilantes (azacitidina o decitabina), siendo el trasplante alogénico la única terapia curativa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 73 años con anemia macrocítica persistente (Hb 8.2 g/dL, VCM 105 fL), reticulocitos bajos, B12/folato/cobre normales, 2 % de blastos medulares, displasia megacariocítica típica y deleción aislada del(5q). ¿Cuál es el tratamiento de elección y qué complicación vigilas si recibe >20 transfusiones con ferritina >1,000 ng/mL?",
                            "respuesta": "El tratamiento de primera línea en el síndrome mielodisplásico del(5q) de bajo riesgo es lenalidomida, que logra altas tasas de independencia transfusional; ante sobrecarga férrica secundaria (>20 unidades y ferritina >1,000 ng/mL) en pacientes con expectativa de vida prolongada se valora quelación con deferasirox.",
                        },
                        "figura": fig_svg(
                            "mi-r2-b6-svg-leucemias-nmp",
                            "Estratificación terapéutica de los SMD (bajo vs alto riesgo) y monitoreo molecular en leucemia mieloide crónica.",
                        ),
                    },
                    {
                        "titulo": "Leucemia mieloide crónica (LMC): BCR::ABL1, inhibidores de tirosina cinasa y metas ELN",
                        "rotulos": [
                            "Biología t(9;22) y presentación clínica en fase crónica",
                            "Elección del ITC según riesgo y comorbilidades",
                            "Toxicidades específicas de clase y mutación T315I",
                            "Hitos de respuesta molecular y remisión libre de tratamiento",
                        ],
                        "puntos": [
                            "La leucemia mieloide crónica (LMC) surge de la translocación t(9;22)(q34;q11) —cromosoma Filadelfia— que genera la tirosina cinasa constitutiva BCR::ABL1 (p210). Más del 90 % se diagnostica en fase crónica con esplenomegalia, saciedad precoz o asintomáticos; la biometría muestra leucocitosis marcada con todo el espectro madurativo mieloide (mielocitos, metamielocitos, bandas), basofilia prominente y eosinofilia.",
                            "La confirmación requiere RT-PCR cuantitativa de BCR::ABL1 en sangre periférica más cariotipo/FISH medular para descartar alteraciones cromosómicas adicionales de alto riesgo. El tratamiento de primera línea emplea inhibidores de tirosina cinasa (ITC): imatinib o ITC de segunda generación (dasatinib, nilotinib, bosutinib), preferidos en riesgo ELTS intermedio-alto o cuando se persigue una respuesta molecular profunda rápida.",
                            "Cada ITC tiene toxicidades distintivas que el internista debe reconocer: imatinib produce edema periorbitario y calambres; dasatinib ocasiona derrame pleural exudativo linfocítico e hipertensión pulmonar; nilotinib eleva eventos vasculares arteriales oclusivos, hiperglucemia y pancreatitis; y bosutinib causa diarrea y transaminitis. Ante falla terapéutica se estudia el dominio cinasa de ABL1: la mutación pan-resistente T315I exige ponatinib o asciminib.",
                            "El seguimiento trimestral de transcritos BCR::ABL1 en escala internacional (IS) evalúa los hitos óptimos ELN: <=10 % a los 3 meses, <=1 % a los 6 meses y <=0.1 % (respuesta molecular mayor, RMM) a los 12 meses. Quienes sostienen respuesta molecular profunda (RM4/RM4.5 durante >=2–3 años) pueden aspirar a remisión libre de tratamiento supervisada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 64 años con LMC tratado con dasatinib desde hace 14 meses consulta por disnea sin fiebre y derrame pleural derecho moderado con exudado linfocítico y citología negativa. ¿Cuál es la conducta?",
                            "respuesta": "Reconocer derrame pleural inducido por dasatinib: suspender temporalmente el fármaco, indicar un curso corto de corticosteroides y diurético (toracocentesis solo si compromiso ventilatorio) y reducir dosis o rotar a otro ITC con menor toxicidad pleural.",
                        },
                    },
                    {
                        "titulo": "Neoplasias mieloproliferativas Filadelfia negativas: policitemia vera, trombocitemia esencial y mielofibrosis",
                        "rotulos": [
                            "Mutaciones impulsoras JAK2, CALR y MPL",
                            "Policitemia vera: diagnóstico, Hto <45 % y citorreducción",
                            "Trombocitemia esencial y von Willebrand adquirido",
                            "Mielofibrosis primaria: esplenomegalia y ruxolitinib",
                        ],
                        "puntos": [
                            "Las neoplasias mieloproliferativas BCR::ABL1 negativas activan constitutivamente la vía JAK-STAT con alto riesgo de trombosis arteriales, venosas (incluidas venas esplácnicas o síndrome de Budd-Chiari) y progresión tardía a mielofibrosis o LMA. JAK2 V617F está presente en >95 % de las policitemias veras (el resto en exón 12) y en 50–60 % de trombocitemias esenciales y mielofibrosis, mientras CALR y MPL explican la mayoría de los casos JAK2 negativos.",
                            "La policitemia vera (PV) combina eritrocitosis clonal (Hb >16.5 H / >16.0 M; Hto >49 % / >48 %), médula panmielósica, mutación JAK2, eritropoyetina sérica SUBNORMAL (clave frente a eritrocitosis secundaria por hipoxia o SAOS), prurito acuagénico y eritromelalgia. Todos requieren flebotomías con meta estricta de Hto <45 % (CYTO-PV) y aspirina 75–100 mg/día; en alto riesgo (>=60 años o trombosis previa) se agrega hidroxiurea o peginterferón (ruxolitinib en resistencia).",
                            "La trombocitemia esencial (TE) exige plaquetas sostenidas >=450,000/µL, megacariocitos maduros grandes en biopsia, exclusión de trombocitosis reactiva (ferropenia, inflamación, infección, asplenia) y mutación JAK2, CALR o MPL. El manejo sigue IPSET-trombosis (observación, AAS o citorreducción con hidroxiurea/peginterferón). Con plaquetas >1,000,000–1,500,000/µL descarta enfermedad de von Willebrand adquirida (consumo de multímeros grandes) antes de prescribir aspirina.",
                            "La mielofibrosis primaria (MFP) cursa con esplenomegalia masiva, síntomas constitucionales, anemia, frotis leucoeritroblástico con dacriocitos y aspirado medular 'en seco' con fibrosis reticulínica/colágena. Según DIPSS-Plus o MIPSS70+, el trasplante alogénico es la única opción curativa en candidatos de alto riesgo, mientras los inhibidores de JAK (ruxolitinib, fedratinib o momelotinib si predomina anemia) controlan eficazmente esplenomegalia y síntomas.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-leucemias-nmp",
                            "Comparación diagnóstica y metas terapéuticas entre policitemia vera, trombocitemia esencial y mielofibrosis primaria.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Claves diagnósticas y primera línea en neoplasias hematológicas mieloides y linfoides",
                    "columnas": ["Entidad", "Hallazgo / biomarcador clave", "Primera decisión terapéutica / regla crítica"],
                    "filas": [
                        ["LPA — t(15;17)", "Promielocitos con bastones de Auer + CID grave", "ATRA inmediato SIN esperar PCR/FISH + fibrinógeno >150 y plaquetas >30–50k"],
                        ["LMA no LPA", ">=20 % blastos (o mutaciones definitorias); ELN 2022", "7+3 (+ inhibidor FLT3 si aplica) en aptos; azacitidina + venetoclax en no aptos"],
                        ["LLC", ">=5,000 linfocitos B clonales CD5+/CD19+/CD23+", "Watch-and-wait si asintomática; BTKi o venetoclax+obinutuzumab si criterios iwCLL"],
                        ["SMD", "Citopenias + displasia >=10 %; IPSS-R / IPSS-M", "Bajo riesgo: AEE, luspatercept (SF3B1), lenalidomida (del5q). Alto riesgo: HMA / TPH"],
                        ["LMC", "t(9;22) BCR::ABL1 + leucocitosis con basofilia", "ITC (imatinib/dasatinib/nilotinib; ponatinib en T315I); meta RMM <=0.1 % a 12 m"],
                        ["PV / TE / MFP", "JAK2 V617F (PV >95 % + EPO baja), CALR, MPL", "PV: Hto <45 % + AAS +/- citorreducción. TE >1,000k: descartar EvW antes de AAS"],
                    ],
                },
                "banderas_rojas": [
                    "Retrasar el inicio de ácido holo-transretinoico (ATRA) esperando la confirmación citogenética o por PCR en una sospecha de leucemia promielocítica aguda con coagulopatía activa.",
                    "Prescribir ácido acetilsalicílico a un paciente con trombocitemia esencial y plaquetas >1,000,000–1,500,000/µL sin evaluar previamente actividad de cofactor de ristocetina para descartar enfermedad de von Willebrand adquirida.",
                    "Iniciar quimioterapia o terapia dirigida en una LLC asintomática en estadio Rai 0 / Binet A solo por una cifra elevada de linfocitos sin criterios iwCLL de enfermedad activa.",
                    "Diagnosticar un síndrome mielodisplásico sin haber excluido deficiencias reversibles de vitamina B12, ácido fólico, cobre, toxicidad farmacológica o infección por VIH.",
                    "Mantener dasatinib en un paciente con LMC que desarrolla derrame pleural exudativo recurrente o hipertensión pulmonar sin suspenderlo y reevaluar cambio de ITC.",
                ],
                "perlas": [
                    "En leucemia promielocítica aguda, iniciar ATRA en urgencias ante la mera sospecha morfológica reduce drásticamente la muerte temprana por hemorragia intracraneal.",
                    "Ante fiebre, ganancia de peso e infiltrados pulmonares durante el tratamiento con ATRA/ATO sospecha síndrome de diferenciación y administra dexametasona 10 mg IV cada 12 horas de inmediato.",
                    "Una eritropoyetina sérica suprimida junto con mutación JAK2 V617F distingue la policitemia vera de todas las eritrocitosis secundarias; mantener el hematocrito <45 % reduce cuatro veces la mortalidad cardiovascular.",
                    "En trombocitosis inexplicada siempre descarta primero ferropenia y procesos inflamatorios crónicos antes de solicitar estudios clonales de trombocitemia esencial.",
                    "El hallazgo de trombosis en venas esplácnicas o suprahepáticas (síndrome de Budd-Chiari) sin cirrosis obliga a buscar mutación JAK2 V617F incluso con biometría hemática normal por esplenomegalia e hipervolemia.",
                    "Ante una LLC con fiebre nueva, crecimiento ganglionar súbito asimétrico y elevación marcada de LDH sospecha transformación de Richter a linfoma difuso agresivo y solicita PET-TC para dirigir biopsia excisional.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al sexto bloque de Medicina Interna R2. Hoy arrancamos Hematología maligna cubriendo desde las leucemias agudas y crónicas hasta los síndromes mielodisplásicos y las neoplasias mieloproliferativas, con énfasis en las decisiones que salvan vidas desde urgencias y piso.",
                "puentes": [
                    "Comencemos por el abordaje diagnóstico inicial: cómo exprimir al máximo el frotis de sangre periférica y qué cambió con las clasificaciones moleculares OMS e ICC.",
                    "Entremos ahora a la leucemia mieloide aguda y a la mayor urgencia hematológica del bloque: la leucemia promielocítica aguda, el inicio inmediato de ATRA y el síndrome de diferenciación.",
                    "Pasemos a las leucemias linfoides: la leucemia linfoblástica aguda del adulto y la leucemia linfocítica crónica, donde saber cuándo NO tratar es tan importante como elegir la terapia dirigida.",
                    "Revisemos después los síndromes mielodisplásicos, excluyendo imitadores reversibles y aplicando el enfoque moderno del riesgo IPSS-M para del(5q), SF3B1 y alto riesgo.",
                    "Ahora abordemos la leucemia mieloide crónica: el cromosoma Filadelfia, los inhibidores de tirosina cinasa, sus toxicidades de clase y los hitos moleculares ELN.",
                    "Cerraremos con las neoplasias mieloproliferativas Filadelfia negativas —policitemia vera, trombocitemia esencial y mielofibrosis— afinando metas de hematocrito y prevención de sangrado paradójico.",
                ],
                "cierre": "Llévate cuatro reflejos automáticos para tus guardias: ATRA inmediato en sospecha de LPA, vigilancia activa en LLC asintomática, hematocrito estrictamente menor a 45 % en policitemia vera y búsqueda de von Willebrand adquirido en trombocitosis extremas. Ponlo a prueba en el caso clínico.",
            },
            "guias": [
                {"nombre": "Döhner H et al. — Diagnosis and Management of AML in Adults: 2022 Recommendations from an International Expert Panel on behalf of the ELN (Blood 2022)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35797463/"},
                {"nombre": "Hochhaus A et al. — European LeukemiaNet 2020 Recommendations for Treating Chronic Myeloid Leukemia (Leukemia 2020)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32127639/"},
                {"nombre": "Khoury JD et al. — The 5th Edition of the World Health Organization Classification of Haematolymphoid Tumours: Myeloid and Histiocytic/Dendritic Neoplasms (Leukemia 2022)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35732831/"},
                {"nombre": "NCCN Clinical Practice Guidelines in Oncology — Myeloproliferative Neoplasms & Myelodysplastic Syndromes", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "tarjetas": [
                card("¿Cuál es la conducta inmediata ante la sospecha clínica y morfológica de leucemia promielocítica aguda (LPA) antes de recibir FISH o PCR?", "Iniciar ATRA oral de inmediato (45 mg/m2/día) y brindar soporte transfusional agresivo (fibrinógeno >150 mg/dL y plaquetas >30,000–50,000/µL) para evitar hemorragia cerebral mortal."),
                card("¿Cómo se reconoce y trata el síndrome de diferenciación durante la inducción de LPA con ATRA o trióxido de arsénico?", "Fiebre, ganancia de peso, edema pulmonar, derrames serosos, hipotensión o LRA; se trata de inmediato con dexametasona 10 mg IV cada 12 horas."),
                card("En un adulto mayor no candidato a quimioterapia intensiva 7+3 por LMA, ¿qué combinación es el estándar de primera línea?", "Agente hipometilante (azacitidina o decitabina) combinado con venetoclax (inhibidor oral de BCL-2)."),
                card("¿Cuál es el inmunofenotipo diagnóstico y el umbral de linfocitos B clonales en sangre periférica para diagnosticar LLC?", ">=5,000 linfocitos B monoclonales/µL con expresión de CD5+, CD19+, CD23+ y expresión débil de CD20/Ig de superficie."),
                card("¿Cuándo se inicia tratamiento en un paciente con leucemia linfocítica crónica (criterios iwCLL)?", "Solo ante enfermedad activa: falla medular (Hb <10 o plaquetas <100k), organomegalia masiva/sintomática, síntomas B, duplicación linfocitaria <6 meses o citopenias autoinmunes refractarias."),
                card("¿Qué terapia específica ofrece independencia transfusional en el síndrome mielodisplásico con del(5q) aislada y cuál en SMD con SF3B1/sideroblastos en anillo?", "Lenalidomida en el síndrome del(5q) aislada; luspatercept (agente madurador eritroide) en SMD de bajo riesgo con sideroblastos en anillo o mutación SF3B1."),
                card("¿Cuáles son los hitos óptimos de respuesta molecular BCR::ABL1 (IS) en LMC según la ELN a los 3, 6 y 12 meses?", "<=10 % a los 3 meses, <=1 % a los 6 meses y <=0.1 % (respuesta molecular mayor, RMM) a los 12 meses."),
                card("¿Qué inhibidor de tirosina cinasa está específicamente indicado en LMC con mutación de resistencia T315I?", "Ponatinib (o asciminib a dosis específicas), ya que T315I confiere resistencia a imatinib, dasatinib, nilotinib y bosutinib."),
                card("¿Qué efecto adverso característico limita el uso de dasatinib frente a nilotinib en LMC?", "Dasatinib causa derrame pleural exudativo linfocítico e hipertensión pulmonar; nilotinib aumenta eventos vasculares arteriales oclusivos e hiperglucemia."),
                card("¿Cuál es la meta estricta de hematocrito en policitemia vera y qué estudio demostró que reduce mortalidad cardiovascular?", "Hematocrito estrictamente <45 % mediante flebotomías (ensayo CYTO-PV), sumado a ácido acetilsalicílico en dosis bajas y citorreducción en alto riesgo (>=60 años o trombosis previa)."),
                card("¿Por qué está contraindicado iniciar aspirina sin estudio previo en una trombocitemia esencial con plaquetas >1,000,000–1,500,000/µL?", "Porque la trombocitosis extrema consume multímeros grandes del factor de von Willebrand causando enfermedad de von Willebrand adquirida y alto riesgo de hemorragia grave."),
                card("¿Qué hallazgos en el frotis y aspirado medular caracterizan a la mielofibrosis primaria y qué fármaco alivia la esplenomegalia sintomática?", "Reacción leucoeritroblástica con dacriocitos (eritrocitos en lágrima) y aspirado medular en seco; los inhibidores de JAK (ruxolitinib, fedratinib, momelotinib) reducen esplenomegalia y síntomas B."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 41 años acude por epistaxis profusa y equimosis generalizadas. Tiene Hb 8.1 g/dL, leucocitos 2,800/µL, plaquetas 16,000/µL, TP prolongado, fibrinógeno 78 mg/dL, dímero D >10,000 ng/mL y frotis con células inmaduras bilobuladas hipergranulares con haces de bastones de Auer. ¿Cuál es la acción prioritaria inmediata?",
                    [
                        "Esperar 48 horas el resultado de FISH t(15;17) antes de prescribir terapia específica",
                        "Iniciar ATRA oral inmediatamente junto con soporte agresivo con crioprecipitados y plaquetas para mantener fibrinógeno >150 mg/dL y plaquetas >30,000–50,000/µL",
                        "Iniciar esquema intensivo 7+3 con citarabina y daunorrubicina sin ATRA",
                        "Anticoagular con heparina no fraccionada en infusión continua por el dímero D elevado",
                    ],
                    1,
                    "La LPA es una urgencia hemorrágica letal: el ATRA debe administrarse ante la mera sospecha morfológica sin esperar confirmación molecular, junto con reposición agresiva de fibrinógeno y plaquetas.",
                ),
                preg(
                    "Al cuarto día de iniciar ATRA y trióxido de arsénico en el paciente del caso anterior, los leucocitos suben a 24,000/µL y presenta fiebre de 38.7 °C, ganancia de 4 kg, disnea, estertores bilaterales y derrame pleural nuevo en radiografía. ¿Cuál es el manejo específico de emergencia?",
                    [
                        "Administrar dexametasona 10 mg IV cada 12 horas por síndrome de diferenciación y soporte hemodinámico/respiratorio",
                        "Duplicar la dosis de ATRA para acelerar la maduración",
                        "Administrar únicamente antipiréticos y observación por 72 horas",
                        "Suspender definitivamente el tratamiento curativo de LPA y cambiar a hidroxiurea crónica",
                    ],
                    0,
                    "Fiebre, aumento ponderal, edema pulmonar y derrames serosos bajo ATRA/ATO definen el síndrome de diferenciación; la dexametasona 10 mg IV c/12 h es el tratamiento salvador inmediato.",
                ),
                preg(
                    "Un hombre de 72 años asintomático consulta por hallazgo incidental en examen anual de 28,000 leucocitos/µL con 82 % linfocitos maduros y sombras de Gumprecht. La citometría confirma linfocitos B clonales CD5+/CD19+/CD23+; Hb 13.8 g/dL, plaquetas 210,000/µL y sin adenopatías ni esplenomegalia. ¿Cuál es la conducta recomendada?",
                    [
                        "Iniciar inmediatamente quimioterapia R-CHOP por riesgo de progresión",
                        "Iniciar ibrutinib de forma indefinida para normalizar la cuenta linfocitaria",
                        "Vigilancia clínica y hematológica periódica (watch-and-wait) sin iniciar tratamiento antineoplásico",
                        "Realizar esplenectomía profiláctica",
                    ],
                    2,
                    "En LLC en estadio temprano (Rai 0 / Binet A) sin criterios iwCLL de enfermedad activa, el tratamiento temprano no mejora la sobrevida; el estándar es vigilancia activa.",
                ),
                preg(
                    "Una mujer de 74 años presenta anemia macrocítica dependiente de transfusiones (Hb 7.9 g/dL, VCM 106 fL), leucocitos 4,800/µL y plaquetas 420,000/µL; B12, folato y cobre son normales. La médula ósea muestra hipolobulación de megacariocitos, 3 % de blastos y deleción aislada del(5q) en el cariotipo. ¿Qué fármaco ofrece la mayor tasa de independencia transfusional?",
                    [
                        "Lenalidomida",
                        "Imatinib",
                        "Rituximab en monoterapia",
                        "Clorambucilo oral",
                    ],
                    0,
                    "El síndrome mielodisplásico de bajo riesgo con del(5q) aislada tiene una respuesta hematológica y citogenética sobresaliente a la lenalidomida.",
                ),
                preg(
                    "Un paciente de 52 años con leucemia mieloide crónica en fase crónica lleva 12 meses con imatinib 400 mg/día con excelente adherencia, pero su RT-PCR de BCR::ABL1 subió a 18 % y el estudio de mutaciones del dominio cinasa detecta la mutación T315I. ¿Qué fármaco está indicado?",
                    [
                        "Cambiar a dasatinib 100 mg/día",
                        "Cambiar a nilotinib 400 mg cada 12 horas",
                        "Aumentar imatinib a 600 mg/día",
                        "Cambiar a ponatinib (o asciminib según disponibilidad y perfil cardiovascular)",
                    ],
                    3,
                    "La mutación gatekeeper T315I confiere resistencia completa a imatinib, dasatinib, nilotinib y bosutinib; requiere ponatinib o asciminib.",
                ),
                preg(
                    "Un varón de 56 años fumador ocasional refiere prurito intenso tras duchas calientes y rubicundez facial. Su biometría muestra Hb 18.8 g/dL, Hto 57 %, leucocitos 12,400/µL, plaquetas 510,000/µL, SpO2 97 % al aire ambiente, eritropoyetina sérica de 1.8 mUI/mL (suprimida) y JAK2 V617F positivo. No ha tenido trombosis. ¿Cuál es el manejo de primera línea?",
                    [
                        "Hidratación oral y mantener hematocrito entre 48 y 52 %",
                        "Flebotomías seriadas hasta meta estricta de hematocrito <45 % más ácido acetilsalicílico 75–100 mg/día",
                        "Suspender cualquier antiagregante y dar eritropoyetina recombinante",
                        "Anticoagulación plena indefinida con warfarina sin flebotomías",
                    ],
                    1,
                    "En policitemia vera de bajo riesgo (<60 años y sin trombosis previa), el pilar es mantener Hto <45 % con flebotomías (CYTO-PV) más AAS en dosis bajas.",
                ),
                preg(
                    "Una mujer de 48 años con diagnóstico reciente de trombocitemia esencial (CALR positiva, sin trombosis previas) acude por gingivorragia y equimosis espontáneas; su cuenta plaquetaria actual es de 1,680,000/µL. ¿Qué fenómeno explica su sangrado y qué conducta es correcta?",
                    [
                        "Déficit congénito de factor VIII; administrar ácido acetilsalicílico 325 mg/día",
                        "Transformación inmediata a leucemia linfoblástica aguda",
                        "Trombocitosis extrema con enfermedad de von Willebrand adquirida; evitar aspirina hasta estudiar actividad de cofactor de ristocetina y considerar citorreducción",
                        "Respuesta terapéutica normal a la mutación CALR; iniciar clopidogrel doble",
                    ],
                    2,
                    "Con plaquetas >1,000,000–1,500,000/µL ocurre adsorción y proteólisis de multímeros grandes del FvW (EvW adquirida), provocando sangrado que empeora gravemente si se administra aspirina sin citorreducir.",
                ),
                preg(
                    "Un hombre de 66 años acude por pérdida de 10 kg en 6 meses, sudoración nocturna profusa y saciedad precoz por esplenomegalia masiva a 14 cm bajo el reborde costal. Su Hb es 9.2 g/dL, el frotis muestra abundantes dacriocitos y eritroblastos circulantes, el aspirado de médula ósea resulta 'en seco' y la biopsia confirma fibrosis grado 3 con mutación JAK2 V617F. ¿Qué terapia médica mejora de forma más eficaz su esplenomegalia y síntomas constitucionales?",
                    [
                        "Flebotomías semanales hasta hematocrito <45 %",
                        "Ácido holo-transretinoico (ATRA)",
                        "Rituximab semanal por cuatro dosis",
                        "Inhibidor de JAK como ruxolitinib (o momelotinib si la anemia es el problema dominante)",
                    ],
                    3,
                    "En mielofibrosis primaria sintomática con esplenomegalia masiva, los inhibidores de JAK (ruxolitinib, fedratinib, momelotinib) logran reducción marcada del bazo y alivio de síntomas constitucionales.",
                ),
            ],
            "caso": {
                "titulo": "Guardia hematológica: coagulopatía aguda, ATRA inmediato y síndrome de diferenciación",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a una mujer de 34 años con 5 días de gingivorragia, hematomas en muslos y cefalea leve. Laboratorios: Hb 8.4 g/dL, leucocitos 3,400/µL, plaquetas 15,000/µL, INR 1.7, TTPa 44 s, fibrinógeno 72 mg/dL y dímero D 14,500 ng/mL. En el frotis observas promielocitos anormales con núcleos bilobulados y múltiples bastones de Auer en empalizada. Hematología confirma que el resultado de FISH/PCR PML::RARA saldrá mañana. ¿Cuál es tu decisión inmediata?",
                        "opciones": [
                            {"t": "Iniciar de inmediato ATRA oral (45 mg/m2/día) sin esperar el reporte genético, administrar crioprecipitados y plaquetas (metas: fibrinógeno >150 mg/dL, plaquetas >30,000–50,000/µL) y evitar procedimientos invasivos", "ok": True, "ir": "n2", "fb": "Decisión que salva vidas: en LPA el retraso del ATRA por esperar confirmación molecular es la principal causa evitable de hemorragia intracraneal letal."},
                            {"t": "Esperar 24 horas al reporte confirmatorio de t(15;17) y colocar hoy un catéter venoso central subclavio para hidratación", "ok": False, "ir": "n1", "fb": "Doble error catastrófico: esperar la PCR prolonga la hiperfibrinólisis y una punción subclavia en coagulopatía severa puede provocar hemotórax mortal."},
                            {"t": "Administrar heparina de bajo peso molecular por la elevación del dímero D y transfundir únicamente paquetes globulares", "ok": False, "ir": "n1", "fb": "Contraindicado: la anticoagulación agravaría la hemorragia fatal y omitir ATRA más fibrinógeno/plaquetas deja activa la causa primaria."},
                        ],
                    },
                    "n2": {
                        "texto": "Al día siguiente la PCR confirma PML::RARA (LPA de riesgo bajo-intermedio porque los leucocitos basales eran <10,000/µL), la coagulopatía está controlada y Hematología agrega trióxido de arsénico (ATO) al ATRA. Al quinto día la paciente desarrolla fiebre de 38.6 °C sin foco claro, sube 3.5 kg de peso, satura 89 % al aire ambiente y la radiografía de tórax muestra infiltrados alveolares bilaterales con pequeño derrame pleural; leucocitos ahora en 19,000/µL. ¿Qué complicación sospechas y cuál es tu intervención prioritaria?",
                        "opciones": [
                            {"t": "Síndrome de diferenciación inducido por ATRA/ATO: iniciar inmediatamente dexametasona 10 mg IV cada 12 horas, oxígeno suplementario, diurético juicioso y descartar infección concomitante", "ok": True, "ir": "n3", "fb": "Diagnóstico e intervención magistrales: el síndrome de diferenciación es rápidamente reversible si se administra dexametasona IV sin demora."},
                            {"t": "Sobrecarga hídrica simple: administrar solo furosemida y suspender permanentemente el ATRA y el ATO", "ok": False, "ir": "n2", "fb": "Insuficiente y erróneo: omitir dexametasona permite progresión a SDRA y falla multiorgánica, y suspender definitivamente ATRA/ATO arruina la curación."},
                            {"t": "Recaída leucémica resistente: iniciar esquema 7+3 con citarabina inmediatamente sin esteroides", "ok": False, "ir": "n2", "fb": "Incorrecto: el alza de leucocitos bajo ATRA/ATO refleja diferenciación mieloide (puede requerir hidroxiurea), no resistencia, y el esteroide IV es mandatorio."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente responde espectacularmente a la dexametasona IV y mejora su oxigenación en 48 horas. Mientras continúa su tratamiento combinado con trióxido de arsénico (ATO), ¿qué monitoreo diario de seguridad es OBLIGATORIO para prevenir una muerte súbita arrítmica por ATO?",
                        "opciones": [
                            {"t": "ECG seriados vigilando prolongación del intervalo QTc y reposición estricta de potasio (>4.0 mEq/L) y magnesio (>2.0 mg/dL), evitando otros fármacos que prolonguen el QT", "ok": True, "ir": "fin", "fb": "Prevención impecable: el trióxido de arsénico prolonga el QTc y predispone a torsades de pointes si K+ o Mg2+ descienden."},
                            {"t": "Únicamente biometría hemática semanal porque el ATO no tiene toxicidad cardiaca ni electrolítica", "ok": False, "ir": "n3", "fb": "Peligroso: el ATO prolonga significativamente el QTc y requiere control estrecho de ECG, K+ y Mg2+."},
                            {"t": "Amiodarona profiláctica intravenosa durante toda la fase de inducción", "ok": False, "ir": "n3", "fb": "Contraproducente: la amiodarona prolonga aún más el intervalo QT y dispara el riesgo de arritmias ventriculares malignas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con dominio de R2 senior. Salvaste a la paciente iniciando ATRA inmediato con metas estrictas de fibrinógeno y plaquetas, resolviste a tiempo un síndrome de diferenciación con dexametasona IV y preveniste arritmias por ATO vigilando QTc, potasio y magnesio.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Linfomas y discrasias de células plasmáticas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b6-linfomas-mieloma-amiloidosis",
            "titulo": "Linfomas y discrasias de células plasmáticas",
            "anio": "R2",
            "bloque": 6,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Abordaje de adenopatías y estadificación Lugano, linfoma de Hodgkin y no Hodgkin, mieloma múltiple (SLiM-CRAB), MGUS y amiloidosis AL",
            "minutos": 18,
            "preguntaInicial": "Un varón de 67 años ingresa por dolor lumbar mecánico, creatinina de 2.4 mg/dL, hemoglobina de 9.1 g/dL, calcio corregido de 11.4 mg/dL, proteínas totales de 9.8 g/dL con albúmina de 3.0 g/dL y radiografía simple normal: ¿qué estudios establecen el diagnóstico de mieloma múltiple según los criterios SLiM-CRAB del IMWG, por qué un gammagrama óseo sería un error diagnóstico y cómo descartarías una amiloidosis AL concomitante?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Los linfomas y las discrasias de células plasmáticas figuran entre las neoplasias hematológicas que el médico internista diagnostica con mayor frecuencia en urgencias, pisos de hospitalización y consulta externa. Con frecuencia se camuflan detrás de síndromes médicos clásicos —fiebre de origen desconocido, adenopatías persistentes, hipercalcemia, lesión renal aguda inexplicada, dolor óseo, síndrome nefrótico o cardiopatía restrictiva— donde un abordaje metódico evita retrasos irreversibles. En esta lección dominarás la biopsia ganglionar y estadificación Lugano, linfoma de Hodgkin y no Hodgkin, criterios SLiM-CRAB del mieloma múltiple, vigilancia de MGUS y diagnóstico preciso de amiloidosis AL y macroglobulinemia de Waldenström.",
                "secciones": [
                    {
                        "titulo": "Abordaje diagnóstico de adenopatías, biopsia excisional y estadificación Lugano",
                        "rotulos": [
                            "Signos de alarma en linfadenopatía y síntomas B",
                            "Biopsia excisional obligatoria frente a BAAF",
                            "Estadificación Lugano y escala PET Deauville",
                            "Evaluación pretratamiento y tamizaje viral obligatorio",
                        ],
                        "puntos": [
                            "Ante una linfadenopatía persistente >4 semanas, firme, indolora, adherida a planos profundos, >1.5–2 cm o ubicada en región supraclavicular (ganglio de Virchow) o epitroclear, debe descartarse neoplasia hematológica o metastásica. Los síntomas B clásicos —fiebre >38 °C no explicada por infección, sudoración nocturna profusa que obliga a cambiar ropa de cama y pérdida ponderal involuntaria >10 % en 6 meses— orientan hacia linfoma activo y definen pronóstico.",
                            "Una regla inquebrantable de Medicina Interna es que la biopsia por aspiración con aguja fina (BAAF) NO diagnostica ni clasifica linfomas porque destruye la arquitectura ganglionar (folicular frente a difusa) e impide realizar inmunohistoquímica completa y citogenética. El estándar es la biopsia excisional íntegra del ganglio representativo, aceptando biopsia con aguja gruesa (tru-cut guiada por imagen) únicamente en masas retroperitoneales o mediastinales inaccesibles.",
                            "La estadificación vigente emplea la clasificación de Lugano mediante PET-TC con 18F-FDG: estadio I (una región ganglionar), II (>=2 regiones del mismo lado del diafragma), III (ambos lados del diafragma) y IV (afectación extraganglionar difusa como médula ósea o hígado), agregando el sufijo 'X' ante masa voluminosa (bulky). La respuesta metabólica se evalúa con la escala Deauville de 5 puntos (1–3 equivalen a remisión metabólica completa).",
                            "Antes de iniciar cualquier quimioinmunoterapia son obligatorios tres candados de seguridad: 1) serología completa de hepatitis B (HBsAg, anti-HBc total y anti-HBs), VHC y VIH, porque los anticuerpos anti-CD20 (rituximab) provocan reactivación hepática fulminante incluso en portadores ocultos (anti-HBc+/HBsAg-), exigiendo profilaxis antiviral con entecavir o tenofovir; 2) ecocardiograma basal previo a antraciclinas; y 3) evaluación de fertilidad y profilaxis de síndrome de lisis tumoral.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b6-svg-linfoma-mieloma",
                            "Arquitectura diagnóstica integrada de linfomas (Lugano/Deauville), mieloma múltiple (SLiM-CRAB), MGUS y amiloidosis AL.",
                        ),
                    },
                    {
                        "titulo": "Linfoma de Hodgkin clásico: biología, pronóstico y terapia adaptada por PET",
                        "rotulos": [
                            "Células de Reed-Sternberg y subtipos histológicos",
                            "Diseminación contigua y evaluación pronóstica",
                            "Esquemas ABVD, BV-AVD y estrategia guiada por PET",
                            "Toxicidad por bleomicina y secuelas tardías",
                        ],
                        "puntos": [
                            "El linfoma de Hodgkin (LH) presenta distribución bimodal (20–35 años y >55–60 años) y asociación variable con virus de Epstein-Barr. El LH clásico (95 %) se define por células binucleadas o multinucleadas de Reed-Sternberg en un fondo inflamatorio abundante, con inmunofenotipo característico CD15+, CD30+ y CD45/CD20 negativos.",
                            "Se disemina de manera contigua por cadenas ganglionares cervicales, supraclaviculares y mediastinales, ocasionalmente con prurito o dolor ganglionar tras ingerir alcohol. Sus subtipos son esclerosis nodular (más frecuente, típico en mujeres jóvenes con masa mediastinal), celularidad mixta (VIH/VEB), rico en linfocitos y depleción linfocitaria; el riesgo avanzado se evalúa con el puntaje IPS de Hasenclever.",
                            "El LH clásico supera 80–90 % de curación en estadios tempranos y >75 % en avanzados mediante terapia adaptada por PET-TC tras 2 ciclos. En estadios tempranos se usa ABVD +/- radioterapia; en enfermedad avanzada, si el PET-2 es negativo (Deauville 1–3), la estrategia RATHL omite bleomicina (AVD). Destacan también regímenes con brentuximab vedotina + AVD o nivolumab + AVD.",
                            "El internista vigila toxicidades agudas y tardías: la bleomicina causa neumonitis intersticial y fibrosis pulmonar agravada por hiperoxia (suspender ante caída de DLCO o infiltrados y evitar O2 alto innecesario); además, la irradiación mediastinal y antraciclinas elevan a largo plazo el riesgo de hipotiroidismo, cardiopatía isquémica precoz y cáncer de mama secundario.",
                        ],
                    },
                    {
                        "titulo": "Linfomas no Hodgkin agresivos e indolentes de mayor impacto clínico",
                        "rotulos": [
                            "Linfoma difuso de células B grandes (LDCBG) e IPI",
                            "Linfoma de Burkitt y linfoma de células del manto",
                            "Linfoma folicular y criterios GELF de tratamiento",
                            "Linfoma MALT gástrico y otros subtipos especiales",
                        ],
                        "puntos": [
                            "El linfoma difuso de células B grandes (LDCBG) es el LNH más común (~30–40 %), cursa como masa agresiva CD20+ y se estratifica con el IPI (edad >60, estadio III–IV, LDH alta, ECOG >=2, >1 sitio extraganglionar). Su estándar curativo es R-CHOP o Pola-R-CHP (IPI >=2); los linfomas de alto grado 'doble golpe' (reordenamiento MYC + BCL2/BCL6) requieren regímenes intensivos como DA-EPOCH-R.",
                            "El linfoma de Burkitt (t(8;14)/MYC, patrón en 'cielo estrellado', Ki-67 ~100 %) demanda quimioterapia intensiva con profilaxis de SNC y máxima vigilancia de síndrome de lisis tumoral. El linfoma de células del manto se define por t(11;14) con sobreexpresión de ciclina D1 (SOX11+), suele afectar médula ósea y tubo digestivo y combina quimioinmunoterapia e inhibidores BTK.",
                            "El linfoma folicular es el LNH indolente más frecuente, asociado a t(14;18) (sobreexpresión de BCL-2). En pacientes asintomáticos de baja carga tumoral se indica vigilancia activa; se inicia tratamiento (bendamustina + rituximab u obinutuzumab) solo ante criterios GELF (masa >=7 cm, >=3 sitios >=3 cm, síntomas B, esplenomegalia sintomática, compresión o citopenias), vigilando transformación a LDCBG.",
                            "El linfoma gástrico de zona marginal tipo MALT se asocia a Helicobacter pylori: en estadio IE sin t(11;18), la erradicación antibiótica logra remisión completa en >75 % sin quimioterapia. Recuerda también el linfoma linfoblástico T (masas mediastinales voluminosas) y el linfoma NK/T extranodal nasal asociado a VEB.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-linfoma-mieloma",
                            "Mapa comparativo de linfoma de Hodgkin, principales LNH (LDCBG, Burkitt, folicular, manto) y criterios SLiM-CRAB del mieloma múltiple.",
                        ),
                        "ejercicio": {
                            "pregunta": "Varón de 62 años con LDCBG estadio III iniciará R-CHOP. Su panel basal reporta HBsAg negativo, anti-HBc total POSITIVO, anti-HBs negativo y DNA-VHB indetectable. ¿Qué medida es obligatoria antes de rituximab?",
                            "respuesta": "Tiene infección oculta/resuelta por VHB con alto riesgo de reactivación hepática fulminante bajo rituximab. Es OBLIGATORIO iniciar profilaxis antiviral con entecavir o tenofovir antes o al inicio de R-CHOP y mantenerla >=12–18 meses tras suspender el anti-CD20.",
                        },
                    },
                    {
                        "titulo": "Mieloma múltiple: criterios diagnósticos IMWG (SLiM-CRAB), imagen y pronóstico",
                        "rotulos": [
                            "Sospecha clínica y electroforesis/inmunofijación",
                            "Criterios CRAB de daño a órgano blanco",
                            "Biomarcadores de malignidad SLiM del IMWG",
                            "Imagen ósea moderna y citogenética de alto riesgo",
                        ],
                        "puntos": [
                            "El mieloma múltiple (MM) es una neoplasia clonal de células plasmáticas medulares productora de IgG (~50 %), IgA (~20 %) o cadenas ligeras libres kappa/lambda (~20 %). Se sospecha ante dolor óseo, anemia normocítica inexplicada, lesión renal aguda, hipercalcemia, infecciones recurrentes o brecha proteica elevada; el tamizaje completo exige electroforesis con inmunofijación en suero y orina de 24 horas más cadenas ligeras libres séricas (>97 % sensibilidad combinada).",
                            "Conforme al International Myeloma Working Group (IMWG), el diagnóstico exige >=10 % de células plasmáticas clonales en médula ósea (o un plasmocitoma demostrado por biopsia) más al menos un evento definitorio de mieloma. Los cuatro criterios clásicos CRAB de daño a órgano blanco son: hiperCalcemia (>11 mg/dL o >1 mg/dL sobre el límite normal), falla Renal (Cr >2 mg/dL o TFG <40 mL/min por nefropatía por cilindros), Anemia (Hb <10 g/dL o caída >=2) y lesiones óseas Líticas.",
                            "Los tres biomarcadores de malignidad SLiM permiten diagnosticar y tratar el mieloma antes de que ocurra fractura o falla renal irreversible, pues predicen >=80 % de progresión en 2 años: S (Sixty: >=60 % de plasmáticas clonales medulares), Li (Light chains: cociente de cadenas ligeras libres involucrada/no involucrada >=100 con involucrada >=100 mg/L) y M (MRI: más de una lesión focal >=5 mm en resonancia magnética corporal o axial).",
                            "La imagen ósea de elección es la tomografía computarizada de cuerpo entero de baja dosis, PET-TC o RM corporal; recuerda SIEMPRE que el gammagrama óseo con tecnecio-99m es FALSAMENTE NEGATIVO porque el mieloma inhibe la actividad osteoblástica. El pronóstico R-ISS / R2-ISS integra beta-2 microglobulina, albúmina, LDH y citogenética por FISH en células CD138+ con marcadores de alto riesgo: del(17p), t(4;14), t(14;16) y ganancia/amplificación 1q.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 62 años sin anemia, calcio normal, creatinina 0.9 mg/dL y TC de baja dosis sin lesiones líticas presenta 38 % de células plasmáticas clonales en médula ósea y cadenas ligeras libres kappa de 520 mg/L con lambda de 4.0 mg/L (cociente 130). ¿Clasifica como mieloma quiescente o mieloma activo?",
                            "respuesta": "Clasifica como mieloma múltiple ACTIVO que requiere inicio de tratamiento antimieloma, ya que cumple el criterio SLiM de cadenas ligeras libres (cociente involucrada/no involucrada >=100 con cadena involucrada >=100 mg/L) aunque no tenga daño orgánico CRAB.",
                        },
                        "figura": fig_svg(
                            "mi-r2-b6-svg-linfoma-mieloma",
                            "Criterios IMWG SLiM-CRAB, espectro MGUS-smoldering-mieloma y abordaje del riñón de mieloma.",
                        ),
                    },
                    {
                        "titulo": "MGUS, mieloma quiescente y pilares terapéuticos del mieloma múltiple",
                        "rotulos": [
                            "Diferenciación entre MGUS y mieloma quiescente",
                            "Terapia moderna cuádruple y trasplante autólogo",
                            "Manejo de urgencia del riñón de mieloma",
                            "Soporte óseo, infeccioso y tromboprofilaxis",
                        ],
                        "puntos": [
                            "La gammapatía monoclonal de significado incierto (MGUS) se define por proteína M <3 g/dL, <10 % plasmáticas clonales y ausencia de SLiM-CRAB o amiloidosis; progresa solo ~1 % anual y requiere únicamente vigilancia sin quimioterapia. El mieloma quiescente (smoldering) tiene M >=3 g/dL o 10–59 % plasmáticas sin SLiM-CRAB, estratificándose con el modelo 2/20/20.",
                            "La terapia moderna de primera línea combina anti-CD38 (daratumumab/isatuximab), inhibidor de proteasoma (bortezomib), inmunomodulador (lenalidomida) y dexametasona. En candidatos a trasplante, la inducción cuádruple (Dara-VRd, PERSEUS) seguida de trasplante autólogo y mantenimiento con lenalidomida es el estándar; en no candidatos destacan Dara-Rd (MAIA) o Dara-VRd.",
                            "El 'riñón de mieloma' (nefropatía por cilindros de cadenas ligeras) cursa con proteinuria elevada en 24 h pero tira reactiva negativa (la tira solo mide albúmina). Exige urgencia renal: hidratación IV vigorosa, corregir hipercalcemia, prohibir AINEs/nefrotóxicos e iniciar de inmediato dexametasona a dosis altas más terapia basada en bortezomib (no requiere ajuste renal) +/- daratumumab.",
                            "El soporte obligatorio comprende: 1) ácido zoledrónico (evitar si TFG <30) o denosumab (seguro en falla renal) previa revisión dental para evitar osteonecrosis mandibular; 2) aciclovir o valaciclovir obligatorio contra herpes zóster con bortezomib o anti-CD38; 3) tromboprofilaxis (AAS o HBPM/ACOD) con inmunomoduladores; y 4) vacunación neumocócica e influenza.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 69 años con dolor lumbar, creatinina 3.2 mg/dL, Hb 9.4 g/dL y tira reactiva urinaria negativa para proteínas, pero proteinuria de 24 horas de 4.8 g/día. ¿Qué explica esta discordancia y cuál es el diagnóstico?",
                            "respuesta": "La tira reactiva detecta solo albúmina, mientras la recolección de 24 h cuantifica también cadenas ligeras libres (Bence-Jones). Esta brecha apunta a riñón de mieloma (nefropatía por cilindros), a diferencia de la amiloidosis AL que cursa con albuminuria masiva (tira +++).",
                        },
                    },
                    {
                        "titulo": "Amiloidosis de cadenas ligeras (AL) y macroglobulinemia de Waldenström",
                        "rotulos": [
                            "Claves clínicas multisistémicas de amiloidosis AL",
                            "Confirmación histológica y tipificación obligatoria",
                            "Distinción crítica entre amiloidosis AL y ATTR",
                            "Macroglobulinemia de Waldenström e hiperviscosidad",
                        ],
                        "puntos": [
                            "La amiloidosis AL deriva de cadenas ligeras clonales mal plegadas (frecuentemente lambda con clon <10 %). Sospecharla ante síndrome nefrótico (albuminuria franca), cardiopatía restrictiva con hipertrofia ventricular en ecocardiograma pero QRS de bajo voltaje en ECG, hepatomegalia con fosfatasa alcalina elevada, neuropatía autonómica, túnel del carpo bilateral, macroglosia o púrpura periorbitaria.",
                            "El tamizaje monoclonal (inmunofijación suero/orina + cadenas ligeras libres) resulta positivo en >98 %, y la confirmación exige demostrar depósitos amiloides con tinción rojo Congo (birrefringencia verde manzana bajo luz polarizada) mediante aspirado de grasa subcutánea abdominal y biopsia medular (~85 % sensibilidad) o biopsia del órgano comprometido.",
                            "El rojo Congo positivo NO basta para diagnosticar AL: toda biopsia debe tipificarse (idealmente por espectrometría de masas) para distinguir AL de ATTR o AA, pues hasta 20–40 % de ancianos con ATTR portan MGUS incidental. Jamás diagnostiques ATTR por gammagrama PYP sin descartar primero proteína monoclonal (la AL puede dar falso positivo). El esquema estándar de AL es Dara-CyBorD (ANDROMEDA).",
                            "La macroglobulinemia de Waldenström es un linfoma linfoplasmocítico productor de IgM monoclonal con mutación MYD88 L265P (>90 %). La IgM pentamérica puede precipitar síndrome de hiperviscosidad (hemorragia mucosa, visión borrosa con venas retinianas en salchicha y síntomas neurológicos), que exige plasmaféresis urgente antes de transfundir eritrocitos y terapia posterior con inhibidores BTK (zanubrutinib) o bendamustina-rituximab.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-linfoma-mieloma",
                            "Contraste clínico y diagnóstico entre mieloma múltiple, amiloidosis AL (rojo Congo y tipificación) y macroglobulinemia de Waldenström.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de linfomas y gammapatías monoclonales en Medicina Interna",
                    "columnas": ["Entidad", "Estudio confirmatorio / marcador", "Tratamiento estándar y candado de seguridad"],
                    "filas": [
                        ["Linfoma de Hodgkin", "Biopsia excisional: Reed-Sternberg CD15+/CD30+", "ABVD / BV-AVD adaptado por PET-2; vigilar neumonitis por bleomicina"],
                        ["LDCBG (LNH agresivo)", "Biopsia excisional: CD20+; Lugano PET-TC", "R-CHOP / Pola-R-CHP; SIEMPRE tamizar VHB antes de rituximab"],
                        ["Linfoma folicular", "t(14;18) BCL2; curso indolente", "Observación si asintomático; tratar solo con criterios GELF"],
                        ["MGUS", "M <3 g/dL, <10 % plasmáticas, sin SLiM-CRAB", "NO tratar; seguimiento periódico clínico y con laboratorios"],
                        ["Mieloma múltiple", ">=10 % plasmáticas + SLiM-CRAB; TC baja dosis/RM", "Dara-VRd +/- TPH autólogo; aciclovir con bortezomib; NO gammagrama óseo"],
                        ["Amiloidosis AL", "CLL/inmunofijación + rojo Congo + espectrometría", "Dara-CyBorD; excluir proteína monoclonal antes de gammagrama PYP por ATTR"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar únicamente una biopsia por aspiración con aguja fina (BAAF) para diagnosticar un linfoma sospechado, perdiendo la arquitectura ganglionar y retrasando el tratamiento correcto.",
                    "Iniciar rituximab o cualquier anticuerpo anti-CD20 sin haber solicitado HBsAg y anti-HBc total, precipitando reactivación fulminante de hepatitis B en portadores ocultos.",
                    "Solicitar un gammagrama óseo con tecnecio-99m para descartar enfermedad ósea en mieloma múltiple (es falsamente negativo por ausencia de respuesta osteoblástica).",
                    "Diagnosticar amiloidosis cardiaca ATTR basándose únicamente en un gammagrama con pirofosfato (PYP) sin haber descartado antes una proteína monoclonal sérica/urinaria (riesgo de pasar por alto una amiloidosis AL mortal).",
                    "Transfundir múltiples concentrados eritrocitarios en un paciente con macroglobulinemia de Waldenström y síndrome de hiperviscosidad sin realizar primero plasmaféresis terapéutica.",
                ],
                "perlas": [
                    "Ante una proteinuria masiva en recolección de 24 horas con tira reactiva negativa piensa inmediatamente en cadenas ligeras (riñón de mieloma); si la tira reactiva muestra albuminuria masiva sospecha amiloidosis AL.",
                    "Los criterios SLiM (>=60 % plasmáticas, cociente CLL >=100 o >1 lesión focal en RM) definen mieloma múltiple activo aunque todavía no exista anemia, hipercalcemia ni falla renal.",
                    "Todo paciente con mieloma tratado con bortezomib o daratumumab debe recibir profilaxis obligatoria con aciclovir o valaciclovir contra herpes zóster.",
                    "En el linfoma gástrico MALT estadio temprano sin t(11;18), la erradicación antibiótica de Helicobacter pylori logra remisiones completas duraderas sin quimioterapia.",
                    "Un ecocardiograma con hipertrofia ventricular concéntrica severa acompañado de complejos QRS de bajo voltaje en el ECG es la firma clásica de la amiloidosis cardiaca.",
                    "Ante una neuropatía periférica sensitivomotora con paraproteína IgM o un síndrome de hiperviscosidad retiniana con sangrado mucoso, busca macroglobulinemia de Waldenström y evita transfundir eritrocitos antes de la plasmaféresis.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección del bloque seis abordaremos dos grandes familias que el internista enfrenta cada semana: los linfomas y las discrasias de células plasmáticas. Aprenderás a pedir la biopsia correcta, blindar a tus pacientes antes de rituximab, aplicar los criterios SLiM-CRAB sin caer en trampas de imagen y reconocer la amiloidosis AL a tiempo.",
                "puentes": [
                    "Empecemos por las bases del estudio de adenopatías: por qué la biopsia excisional es insustituible, cómo funciona la estadificación Lugano con PET-TC y qué serologías son obligatorias.",
                    "Revisemos ahora el linfoma de Hodgkin clásico, su biología de células de Reed-Sternberg, la estrategia adaptada por PET interino y la prevención de toxicidad pulmonar por bleomicina.",
                    "Pasemos a los linfomas no Hodgkin más relevantes en hospitalización: LDCBG, Burkitt, manto, folicular y el singular linfoma MALT gástrico.",
                    "Entremos de lleno al mieloma múltiple dominando el tamizaje completo con cadenas ligeras libres, los criterios SLiM-CRAB y la elección correcta de la imagen ósea.",
                    "Diferenciemos después la MGUS y el mieloma quiescente del mieloma activo, y repasemos la terapia cuádruple moderna junto con el manejo urgente del riñón de mieloma.",
                    "Cerraremos integrando la amiloidosis AL —con su distinción crítica frente a la amiloidosis ATTR— y la macroglobulinemia de Waldenström con síndrome de hiperviscosidad.",
                ],
                "cierre": "Recuerda estas cinco reglas de oro: biopsia excisional en linfoma, tamizaje de hepatitis B antes de rituximab, TC de baja dosis o RM (jamás gammagrama óseo) en mieloma, vigilancia sin quimioterapia en MGUS y exclusión obligatoria de proteína monoclonal antes de interpretar un gammagrama PYP en sospecha de amiloidosis.",
            },
            "guias": [
                {"nombre": "Rajkumar SV et al. — International Myeloma Working Group Updated Criteria for the Diagnosis of Multiple Myeloma (Lancet Oncol 2014)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/25439696/"},
                {"nombre": "Dimopoulos MA et al. — Multiple Myeloma: EHA-ESMO Clinical Practice Guidelines for Diagnosis, Treatment and Follow-up (Ann Oncol 2021)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33549387/"},
                {"nombre": "Cheson BD et al. — Recommendations for Initial Evaluation, Staging, and Response Assessment of Hodgkin and Non-Hodgkin Lymphoma: The Lugano Classification (J Clin Oncol 2014)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/25113753/"},
                {"nombre": "Kastritis E et al. — Daratumumab-Based Treatment for Immunoglobulin Light-Chain Amyloidosis (ANDROMEDA Trial, NEJM 2021)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34192431/"},
            ],
            "tarjetas": [
                card("¿Por qué la biopsia por aspiración con aguja fina (BAAF) es inadecuada para diagnosticar un linfoma?", "Porque destruye la arquitectura ganglionar (folicular vs difusa) y aporta material insuficiente para inmunohistoquímica y citogenética; se requiere biopsia excisional completa."),
                card("¿Qué tamizaje infeccioso es OBLIGATORIO antes de administrar rituximab (anti-CD20) incluso con pruebas hepáticas normales?", "Panel completo de hepatitis B (HBsAg, anti-HBc total y anti-HBs); los portadores ocultos (anti-HBc+/HBsAg-) requieren profilaxis con entecavir o tenofovir para evitar reactivación fulminante."),
                card("¿Cuál es el inmunofenotipo característico de las células de Reed-Sternberg en el linfoma de Hodgkin clásico?", "CD15 positivo, CD30 positivo y CD45/CD20 negativos en un fondo inflamatorio abundante."),
                card("¿Qué translocaciones definen respectivamente al linfoma de Burkitt, al linfoma del manto y al linfoma folicular?", "Burkitt: t(8;14) MYC; Manto: t(11;14) ciclina D1; Folicular: t(14;18) BCL-2."),
                card("¿Cuál es el tratamiento inicial de elección en un linfoma MALT gástrico localizado (estadio IE) sin translocación t(11;18)?", "Terapia de erradicación antibiótica contra Helicobacter pylori, que induce remisión completa duradera en >75 % de los pacientes."),
                card("¿Qué definen los tres biomarcadores SLiM del IMWG para diagnosticar mieloma múltiple sin esperar daño orgánico CRAB?", "Sixty: >=60 % de células plasmáticas clonales; Light chains: cociente CLL involucrada/no involucrada >=100 (con involucrada >=100 mg/L); MRI: >1 lesión focal >=5 mm en resonancia magnética."),
                card("¿Por qué el gammagrama óseo con tecnecio-99m es inútil y falsamente negativo en el mieloma múltiple?", "Porque el mieloma produce osteólisis pura inhibiendo la actividad osteoblástica, que es la responsable de captar el radiotrazador; debe solicitarse TC de cuerpo entero de baja dosis, PET-TC o RM."),
                card("¿Qué diferencia a la MGUS del mieloma múltiple quiescente (smoldering) y cuál es la conducta en MGUS?", "MGUS tiene proteína M <3 g/dL y <10 % plasmáticas sin SLiM-CRAB (riesgo ~1 %/año -> solo vigilancia); smoldering tiene M >=3 g/dL o 10–59 % plasmáticas sin SLiM-CRAB."),
                card("¿Qué profilaxis infecciosa es obligatoria en pacientes con mieloma múltiple tratados con bortezomib o daratumumab?", "Profilaxis antiviral con aciclovir o valaciclovir para prevenir reactivación de herpes zóster."),
                card("¿Qué hallazgo urinario distingue clínicamente el riñón de mieloma (cilindros de cadenas ligeras) de la nefropatía por amiloidosis AL?", "El riñón de mieloma cursa con proteinuria alta en 24 h pero tira reactiva negativa (cadenas ligeras no detectadas por tira); la amiloidosis AL causa albuminuria nefrótica con tira +++."),
                card("¿Qué dos requisitos diagnósticos confirman una amiloidosis AL y por qué no debe hacerse gammagrama PYP aislado?", "Biopsia rojo Congo positiva (birrefringencia verde manzana) + tipificación obligatoria por espectrometría de masas; un gammagrama PYP sin descartar proteína monoclonal da falsos positivos para ATTR en pacientes con AL."),
                card("¿Cuál es la urgencia terapéutica inmediata ante un síndrome de hiperviscosidad en macroglobulinemia de Waldenström?", "Plasmaféresis terapéutica urgente para remover rápidamente la IgM pentamérica, evitando transfundir concentrados eritrocitarios antes de reducir la viscosidad."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 27 años acude por adenopatía supraclavicular derecha de 3 cm, indurada e indolora de 6 semanas, acompañada de sudoración nocturna profusa y prurito. La radiografía muestra ensanchamiento mediastinal. ¿Cuál es el procedimiento diagnóstico de elección?",
                    [
                        "Biopsia por aspiración con aguja fina (BAAF) en consultorio",
                        "Biopsia excisional completa del ganglio supraclavicular para evaluación histopatológica e inmunohistoquímica",
                        "Inicio empírico de prednisona oral 60 mg/día por 2 semanas y reevaluar tamaño",
                        "Solo medición de LDH y beta-2 microglobulina séricas",
                    ],
                    1,
                    "La biopsia excisional completa es obligatoria para preservar la arquitectura ganglionar y diagnosticar con certeza un linfoma; la BAAF es insuficiente y los esteroides empíricos distorsionan la histología.",
                ),
                preg(
                    "Un varón de 64 años con linfoma folicular estadio IV cumple criterios GELF por masa retroperitoneal de 9 cm y esplenomegalia sintomática. Se planea iniciar bendamustina más rituximab. Su serología basal reporta HBsAg negativo, anti-HBc total positivo y anti-HBs positivo bajo. ¿Cuál es la medida de seguridad obligatoria?",
                    [
                        "Iniciar profilaxis antiviral con entecavir o tenofovir antes de rituximab y continuarla al menos 12–18 meses tras suspender el anti-CD20",
                        "No se requiere ninguna medida porque el HBsAg es negativo",
                        "Aplicar una dosis de refuerzo de vacuna contra hepatitis B y retrasar 6 meses el tratamiento del linfoma",
                        "Contraindicar permanentemente el rituximab y administrar solo prednisona",
                    ],
                    0,
                    "Los pacientes anti-HBc positivos tienen ADN viral hepático oculto (cccDNA) con alto riesgo de reactivación fulminante bajo anti-CD20; la profilaxis con entecavir o tenofovir es mandatoria.",
                ),
                preg(
                    "Un joven de 29 años sometido a quimioterapia ABVD por linfoma de Hodgkin desarrolla al cuarto ciclo tos seca, disnea de medianos esfuerzos, estertores finos bibasales e infiltrados reticulares en TC de tórax con cultivos negativos y caída de 30 % en la DLCO. ¿Qué fármaco es responsable y qué precaución adicional es crítica?",
                    [
                        "Doxorrubicina; administrar oxígeno al 100 % continuo",
                        "Vinblastina; iniciar antibióticos antifúngicos",
                        "Bleomicina (neumonitis intersticial); suspender bleomicina, iniciar corticosteroides y evitar concentraciones altas innecesarias de oxígeno",
                        "Dacarbazina; agregar factor estimulante de colonias",
                    ],
                    2,
                    "La bleomicina induce neumonitis y fibrosis pulmonar que se agrava por estrés oxidativo ante hiperoxia; debe suspenderse de inmediato, tratar con esteroides y titular oxígeno al mínimo necesario.",
                ),
                preg(
                    "Un hombre de 68 años asintomático consulta con hallazgo de pico monoclonal IgG kappa de 1.9 g/dL. Su Hb es 14.1 g/dL, creatinina 0.9 mg/dL, calcio 9.4 mg/dL, cociente de cadenas ligeras libres kappa/lambda de 4.2, TC de baja dosis sin lesiones líticas y médula ósea con 6 % de células plasmáticas clonales. ¿Cuál es el diagnóstico y conducta?",
                    [
                        "Mieloma múltiple activo; iniciar daratumumab + VRd",
                        "Gammapatía monoclonal de significado incierto (MGUS); vigilancia periódica sin quimioterapia",
                        "Mieloma quiescente de alto riesgo; programar trasplante autólogo",
                        "Amiloidosis AL primaria; iniciar ciclofosfamida y bortezomib",
                    ],
                    1,
                    "Cumple los tres criterios de MGUS: proteína M <3 g/dL, <10 % de plasmáticas clonales y ausencia de eventos SLiM-CRAB. La conducta es únicamente seguimiento periódico.",
                ),
                preg(
                    "Una mujer de 61 años sin anemia (Hb 12.2 g/dL), sin hipercalcemia (Ca 9.5 mg/dL), con creatinina normal (0.8 mg/dL) y TC sin lesiones líticas presenta proteína M IgA lambda de 3.8 g/dL, 35 % de células plasmáticas clonales en médula ósea y una concentración de cadena ligera lambda libre de 680 mg/L con kappa de 4.5 mg/L (cociente lambda/kappa = 151). Según los criterios IMWG, ¿cuál es su diagnóstico?",
                    [
                        "Mieloma múltiple activo por cumplir criterio SLiM (cociente de cadenas ligeras libres involucrada/no involucrada >=100 con involucrada >=100 mg/L)",
                        "Mieloma quiescente (smoldering) que solo requiere observación por ausencia de criterios CRAB",
                        "Gammapatía monoclonal de significado incierto",
                        "Macroglobulinemia de Waldenström",
                    ],
                    0,
                    "Un cociente de cadenas ligeras libres involucrada/no involucrada >=100 con cadena involucrada >=100 mg/L constituye un biomarcador SLiM definitorio de mieloma múltiple que requiere tratamiento inmediato.",
                ),
                preg(
                    "Un varón de 70 años con sospecha de mieloma múltiple presenta dolor dorsal intenso. ¿Qué estudio de imagen está CONTRAINDICADO por su alta tasa de falsos negativos para detectar lesiones óseas líticas de mieloma?",
                    [
                        "Tomografía computarizada de cuerpo entero de baja dosis",
                        "Resonancia magnética de columna completa o cuerpo entero",
                        "PET-TC con 18F-FDG",
                        "Gammagrama óseo con tecnecio-99m",
                    ],
                    3,
                    "El gammagrama óseo depende de la actividad osteoblástica; dado que el mieloma causa osteólisis pura con supresión osteoblástica, el gammagrama suele ser falsamente normal.",
                ),
                preg(
                    "Un paciente de 65 años presenta síndrome nefrótico (proteinuria 7 g/día con tira reactiva +++), insuficiencia cardiaca con FEVI 58 % y septum interventricular de 17 mm en ecocardiograma, pero complejos QRS de bajo voltaje en el ECG y púrpura periorbitaria. Su inmunofijación detecta cadena ligera lambda libre elevada (ratio alterado). Antes de plantear un gammagrama cardiaco con pirofosfato (PYP) para descartar amiloidosis ATTR, ¿qué conducta es correcta?",
                    [
                        "No basar el diagnóstico en gammagrama PYP por existir proteína monoclonal; confirmar amiloidosis AL mediante biopsia rojo Congo con tipificación por espectrometría de masas",
                        "Realizar únicamente gammagrama PYP y, si capta grado 3, iniciar tafamidis para ATTR",
                        "Iniciar warfarina y observar 12 meses sin biopsia",
                        "Descartar amiloidosis porque la FEVI está preservada",
                    ],
                    0,
                    "La presencia de proteína monoclonal prohíbe diagnosticar ATTR por gammagrama PYP (riesgo de falso positivo en AL); es obligatorio biopsiar, teñir con rojo Congo y tipificar por espectrometría de masas.",
                ),
                preg(
                    "Un varón de 73 años con macroglobulinemia de Waldenström (IgM sérica 6.4 g/dL) ingresa con epistaxis persistente, visión borrosa, venas retinianas dilatadas y tortuosas 'en ristra de salchichas', confusión y Hb de 7.4 g/dL. ¿Cuál es la intervención terapéutica inmediata prioritaria?",
                    [
                        "Transfundir inmediatamente 3 concentrados eritrocitarios rápidos",
                        "Realizar plasmaféresis terapéutica urgente para disminuir rápidamente la hiperviscosidad por IgM",
                        "Administrar vitamina K intravenosa y ácido tranexámico aislado",
                        "Iniciar únicamente ácido acetilsalicílico y observación",
                    ],
                    1,
                    "El síndrome de hiperviscosidad por IgM es una urgencia que exige plasmaféresis inmediata; transfundir eritrocitos antes de reducir la viscosidad empeora dramáticamente la perfusión cerebral y retiniana.",
                ),
            ],
            "caso": {
                "titulo": "Insuficiencia renal oculta, brecha proteica y amiloidosis en la mira",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en piso a un hombre de 66 años remitido por lesión renal aguda (creatinina 2.9 mg/dL, basal 1.0 hace 3 meses), lumbalgia persistente, Hb 9.2 g/dL y calcio corregido de 11.3 mg/dL. Sus proteínas totales son 10.1 g/dL con albúmina de 3.1 g/dL; el EGO muestra tira reactiva NEGATIVA para proteínas, pero la relación proteína/creatinina urinaria estima 5.2 g/día. ¿Qué paquete diagnóstico inicial ordenas hoy?",
                        "opciones": [
                            {"t": "Electroforesis e inmunofijación de proteínas en suero y orina de 24 h, cadenas ligeras libres séricas, biopsia/aspirado de médula ósea con FISH y TC de cuerpo entero de baja dosis (evitando contraste yodado)", "ok": True, "ir": "n2", "fb": "Abordaje de libro: la brecha proteica, CRAB y proteinuria no-albúmina apuntan a mieloma múltiple con nefropatía por cilindros; la TC de baja dosis es el estándar óseo."},
                            {"t": "Gammagrama óseo con tecnecio-99m, biopsia renal urgente sin perfil monoclonal y AINEs IV para la lumbalgia", "ok": False, "ir": "n1", "fb": "Triple error grave: el gammagrama óseo es falsamente negativo en mieloma y los AINEs empeoran catastróficamente el riñón de mieloma."},
                            {"t": "Únicamente electroforesis sérica sin cadenas ligeras libres y diferir estudios 3 meses hasta que baje la creatinina", "ok": False, "ir": "n1", "fb": "Peligroso: la electroforesis sérica sola pierde ~20 % de mielomas de cadenas ligeras puras y retrasar el diagnóstico condena al paciente a diálisis definitiva."},
                        ],
                    },
                    "n2": {
                        "texto": "Se confirma mieloma múltiple IgG kappa con 48 % de plasmáticas clonales en médula ósea, cadena kappa libre de 2,400 mg/L y múltiples lesiones líticas vertebrales sin compresión medular. La creatinina sube a 3.4 mg/dL por nefropatía por cilindros de cadenas ligeras. ¿Cuál es la intervención prioritaria para rescatar la función renal?",
                        "opciones": [
                            {"t": "Hidratación IV vigorosa, corrección de hipercalcemia, suspensión de nefrotóxicos e inicio inmediato de terapia antimieloma basada en bortezomib + dexametasona (con daratumumab) sin esperar ajuste renal de bortezomib", "ok": True, "ir": "n3", "fb": "Excelente: desplomar rápidamente las cadenas ligeras con bortezomib + dexametasona (más hidratación y control del calcio) es lo único que revierte el daño tubular."},
                            {"t": "Iniciar únicamente ácido zoledrónico IV dosis plena 4 mg y esperar recuperación renal antes de dar quimioterapia", "ok": False, "ir": "n2", "fb": "Doble error: el ácido zoledrónico es nefrotóxico y contraindicado si TFG <30 mL/min, y retrasar la terapia antimieloma consolida la insuficiencia renal irreversible."},
                            {"t": "Iniciar exclusivamente lenalidomida a dosis plena sin esteroides ni hidratación", "ok": False, "ir": "n2", "fb": "Incorrecto: la lenalidomida se elimina por vía renal y requiere ajuste estricto; el ancla en falla renal aguda es bortezomib + dexametasona."},
                        ],
                    },
                    "n3": {
                        "texto": "Con hidratación, dexametasona y el primer ciclo de daratumumab + bortezomib + ciclofosfamida, las cadenas ligeras caen 75 % y la creatinina baja a 1.7 mg/dL (TFG 42 mL/min). Antes de su egreso de piso, ¿qué medidas de soporte profiláctico OBLIGATORIAS debes incluir en su receta?",
                        "opciones": [
                            {"t": "Aciclovir o valaciclovir diario (profilaxis obligatoria de herpes zóster con bortezomib/daratumumab), evaluación dental previa para terapia antirresortiva ósea (denosumab o zoledrónico ajustado) y plan de vacunación", "ok": True, "ir": "fin", "fb": "Cuidado integral ejemplar: previenes reactivación grave de herpes zóster y fracturas patológicas evitando osteonecrosis mandibular."},
                            {"t": "Solo omeprazol y diclofenaco diario para el dolor óseo lumbar", "ok": False, "ir": "n3", "fb": "Peligroso: omites la profilaxis antiviral obligatoria y los AINEs están estrictamente prohibidos en mieloma por nefrotoxicidad."},
                            {"t": "Suspender profilaxis antiviral y administrar rifampicina profiláctica", "ok": False, "ir": "n3", "fb": "Incorrecto: la infección viral definitoria bajo inhibidores de proteasoma es el virus varicela-zóster, que requiere aciclovir/valaciclovir."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manejo sobresaliente de mieloma múltiple con riñón de mieloma. Diagnosticaste correctamente con SLiM-CRAB y TC de baja dosis, rescataste la función renal con hidratación y terapia basada en bortezomib, y aseguraste profilaxis antiviral y protección ósea.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Trastornos complejos de coagulación y transfusión
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b6-coagulacion-cid-ptt-hit",
            "titulo": "Trastornos complejos de coagulación y transfusión",
            "anio": "R2",
            "bloque": 6,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Coagulopatías complejas: pruebas de mezcla, medicina transfusional, CID (ISTH), PTT/SHU (PLASMIC y ADAMTS13), HIT (4Ts) y trombofilias",
            "minutos": 18,
            "preguntaInicial": "Un varón de 59 años hospitalizado desde hace 7 días tras cirugía de cadera con profilaxis de heparina no fraccionada presenta un descenso súbito de plaquetas de 260,000 a 92,000/µL y desarrolla edema doloroso de la pierna derecha con ultrasonido positivo para trombosis venosa profunda proximal: ¿cómo aplicas la escala 4Ts, qué anticoagulante debes iniciar de inmediato y por qué la warfarina está estrictamente prohibida en esta fase aguda?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "En la práctica hospitalaria de Medicina Interna, los trastornos complejos de la hemostasia constituyen escenarios de alto riesgo donde una decisión refleja equivocada —como transfundir plaquetas profilácticas en una púrpura trombocitopénica trombótica o iniciar warfarina en una trombocitopenia inducida por heparina aguda— resulta potencialmente mortal. Asimismo, la medicina transfusional moderna exige umbrales restrictivos basados en evidencia y reconocimiento inmediato de reacciones graves como TRALI, TACO o hemólisis ABO. En esta lección integrarás pruebas de mezcla, CID, microangiopatías trombóticas (PTT y SHU), HIT y el estudio racional de trombofilias.",
                "secciones": [
                    {
                        "titulo": "Interpretación avanzada de coagulación, pruebas de mezcla y soporte transfusional seguro",
                        "rotulos": [
                            "Vías de coagulación y pruebas de mezcla 1:1",
                            "Umbrales transfusionales basados en evidencia (AABB)",
                            "Manejo de plasma fresco y crioprecipitado",
                            "Reacciones transfusionales graves: TRALI vs TACO",
                        ],
                        "puntos": [
                            "El TP/INR evalúa las vías extrínseca y común (muy sensible al factor VII de vida media corta), mientras el TTPa explora las vías intrínseca y común (factores XII, XI, IX y VIII). Ante un TTPa prolongado aislado sin heparina (confirmado con tiempo de trombina/reptilasa), la prueba de mezcla 1:1 con plasma normal define el mecanismo: si CORRIGE indica deficiencia de factor (hemofilia A/B o déficit de factor XI); si NO CORRIGE revela un inhibidor circulante, sea anticoagulante lúpico (protrombótico) o inhibidor adquirido contra factor VIII (hemofilia adquirida con hematomas profundos).",
                            "Las guías AABB/ICTMG recomiendan transfusión restrictiva de concentrados eritrocitarios en la mayoría de adultos hospitalizados estables con umbral Hb <7 g/dL (considerando 7.5–8 g/dL en cirugía cardiaca/ortopédica o síndrome coronario agudo activo). Para plaquetas los umbrales operativos son: <10,000/µL profiláctico en falla medular estable, <20,000/µL para colocar catéter venoso central, <50,000/µL para sangrado activo mayor, punción lumbar o cirugía mayor y <100,000/µL en neurocirugía o sangrado del sistema nervioso central.",
                            "El plasma fresco congelado (PFC) NO debe transfundirse para 'corregir' un INR levemente prolongado (<=1.5–1.8) en pacientes cirróticos sin sangrado ni procedimiento de alto riesgo, pues no reduce el sangrado y precipita sobrecarga circulatoria; se reserva para hemorragia masiva o deficiencias múltiples con sangrado activo. El crioprecipitado concentra fibrinógeno, factor VIII, factor XIII y FvW, indicándose fundamentalmente ante hipofibrinogenemia grave (<100–150 mg/dL) con hemorragia activa.",
                            "Dentro de las primeras 6 horas postransfusión es vital diferenciar TRALI de TACO: TRALI (anticuerpos antileucocitarios del donador) causa edema pulmonar NO cardiogénico con hipoxemia, fiebre, hipotensión y BNP normal/bajo (evitar diuréticos agresivos si hay choque); TACO produce hipertensión, ingurgitación yugular, BNP muy elevado y respuesta rápida a furosemida IV. Ante sospecha de reacción hemolítica aguda ABO (fiebre, dolor lumbar, hemoglobinuria, hipotensión y CID), suspende la transfusión al instante, conserva vía con salino y notifica al banco de sangre.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b6-svg-cid-ptt-hit",
                            "Mapa integrador de coagulopatías complejas: CID (ISTH), microangiopatías trombóticas (PTT/SHU), HIT (4Ts) y trombofilias.",
                        ),
                    },
                    {
                        "titulo": "Coagulación intravascular diseminada (CID): fisiopatología, puntaje ISTH y manejo",
                        "rotulos": [
                            "Desencadenantes críticos y mecanismo de consumo",
                            "Puntaje ISTH para CID manifiesta (>=5 puntos)",
                            "Diferenciación frente a coagulopatía hepática",
                            "Tratamiento etiológico y soporte dirigido",
                        ],
                        "puntos": [
                            "La coagulación intravascular diseminada (CID) nunca es una enfermedad primaria, sino un síndrome secundario de activación masiva y sistémica de trombina por exposición de factor tisular, con depósito microvascular de fibrina, disfunción orgánica isquémica y consumo simultáneo de plaquetas y factores con fibrinólisis secundaria. Sus cuatro grandes disparadores son sepsis/infecciones graves, traumatismo mayor/quemaduras, complicaciones obstétricas (abruptio placentae, embolia de líquido amniótico, preeclampsia) y neoplasias (LPA y adenocarcinomas secretores de mucina).",
                            "El puntaje ISTH de CID manifiesta (aplicable únicamente en presencia de un trastorno causal subyacente conocido) suma cuatro parámetros de laboratorio: plaquetas (<100,000 = 1 pt; <50,000 = 2 pts), dímero D/PDF (aumento moderado = 2 pts; marcado = 3 pts), prolongación del TP sobre el control (3–6 s = 1 pt; >6 s = 2 pts) y fibrinógeno (<100 mg/dL = 1 pt). Una puntuación >=5 define CID manifiesta y exige repetir el perfil de forma seriada.",
                            "Para diferenciar la CID de la coagulopatía crónica del paciente cirrótico (ambos presentan trombocitopenia, TP prolongado y fibrinógeno disminuido), la clave fisiológica es la actividad del factor VIII: al sintetizarse en el endotelio vascular y no en el hepatocito, el factor VIII permanece NORMAL o ELEVADO en la cirrosis pero desciende francamente por consumo en la CID; además, la CID evoluciona de forma aguda con alza desproporcionada de dímero D.",
                            "El pilar terapéutico insustituible es erradicar la causa subyacente (antibióticos y drenaje del foco séptico, resolución obstétrica o ATRA en LPA). Los hemoderivados NO se transfunden por cifras aisladas sino ante sangrado activo o procedimientos invasivos: plaquetas si <50,000/µL con sangrado (<20,000 en alto riesgo hemorrágico), crioprecipitado si fibrinógeno <100–150 mg/dL y PFC si TP/TTPa >1.5× con hemorragia. Los antifibrinolíticos se evitan por riesgo trombótico salvo hiperfibrinólisis extrema refractaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Paciente cirrótico Child-Pugh B ingresa por colangitis séptica con plaquetas de 42,000/µL, TP prolongado 6 segundos, fibrinógeno 95 mg/dL y dímero D muy elevado. ¿Qué determinación de laboratorio diferencia de manera más confiable una CID séptica superpuesta de su coagulopatía hepática basal?",
                            "respuesta": "La actividad del factor VIII (sintetizado por el endotelio vascular): en la cirrosis compensada o descompensada suele estar normal o elevada, mientras que en la CID séptica superpuesta desciende marcadamente por consumo intravascular activo, junto con el deterioro agudo seriado de plaquetas y fibrinógeno.",
                        },
                        "figura": fig_png(
                            "mi-r2-nb3-b6-microangiopatia-cid",
                            "Algoritmo diferencial entre CID, púrpura trombocitopénica trombótica (PTT), SHU y trombocitopenia inducida por heparina (HIT).",
                        ),
                    },
                    {
                        "titulo": "Púrpura trombocitopénica trombótica (PTT): puntaje PLASMIC y emergencia terapéutica",
                        "rotulos": [
                            "Anemia hemolítica microangiopática y trombocitopenia",
                            "Deficiencia de ADAMTS13 y cálculo del puntaje PLASMIC",
                            "Recambio plasmático, esteroides y caplacizumab",
                            "Contraindicación de transfusión profiláctica de plaquetas",
                        ],
                        "puntos": [
                            "La púrpura trombocitopénica trombótica (PTT) posee mortalidad >90 % sin tratamiento que baja a <10–15 % con intervención inmediata. Nunca esperes la péntada completa (<10 % de casos): basta la DÍADA de anemia hemolítica microangiopática (esquistocitos, LDH muy elevada, haptoglobina indetectable, Coombs directo NEGATIVO) más trombocitopenia severa con TP/TTPa normales para sospecharla.",
                            "La PTT inmune adquirida (95 %) obedece a autoanticuerpos IgG contra ADAMTS13 (actividad <10 %), dejando multímeros ultralargos de FvW que ocluyen la microvasculatura cerebral y cardiaca. Mientras llega el ensayo de ADAMTS13, el puntaje PLASMIC (plaquetas <30k, hemólisis, sin cáncer, sin trasplante, VCM <90 fL, INR <1.5, Cr <2.0 mg/dL) predice deficiencia severa con altísima probabilidad al sumar 6–7 puntos.",
                            "Con PLASMIC intermedio-alto (5–7), extrae muestra basal de ADAMTS13 e inicia DE INMEDIATO recambio plasmático terapéutico diario (o infusión de PFC como puente si se retrasa horas) más corticosteroides sistémicos. En PTT inmune las guías ISTH añaden caplacizumab (nanocuerpo anti-FvW que frena la microtrombosis al instante) y rituximab contra el clon productor.",
                            "Regla crítica de supervivencia: EVITA transfundir plaquetas de forma profiláctica en PTT (incluso con <10,000/µL o para colocar el catéter de aféresis), porque aportan sustrato a la microtrombosis y precipitan infartos cerebrales o paro cardiaco; resérvalas solo para hemorragia amenazante de la vida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 36 años con confusión, Hb 7.2 g/dL (VCM 86), plaquetas 14,000/µL, LDH 1,640 U/L, haptoglobina indetectable, Coombs negativo, esquistocitos, INR 1.05, Cr 1.1 y sin cáncer ni trasplante. ¿Cuál es su puntaje PLASMIC y qué dos reglas aplicas?",
                            "respuesta": "PLASMIC = 7/7 (alta probabilidad de PTT con ADAMTS13 <10 %). Reglas: 1) Tomar muestra basal de ADAMTS13 e iniciar recambio plasmático + esteroide (+ caplacizumab/rituximab) SIN esperar el resultado; 2) NO transfundir plaquetas profilácticas.",
                        },
                    },
                    {
                        "titulo": "Síndrome hemolítico urémico (STEC-SHU y SHU atípico) y otras microangiopatías",
                        "rotulos": [
                            "STEC-SHU por toxina Shiga y regla anti-antibióticos",
                            "SHU atípico mediado por vía alterna del complemento",
                            "Terapia anti-C5 (eculizumab/ravulizumab) y vacunas",
                            "MAT secundarias en Medicina Interna",
                        ],
                        "puntos": [
                            "El SHU típico (STEC-SHU) por Escherichia coli O157:H7 o Shigella productora de toxina Shiga debuta tras 3–7 días de diarrea sanguinolenta con MAHA, trombocitopenia y lesión renal aguda severa. Su manejo es exclusivamente de soporte (hidratación, control tensional y diálisis si precisa), PROHIBIENDO antibióticos y antidiarreicos antimotilidad porque incrementan la liberación de toxina Shiga.",
                            "El SHU atípico (SHUa) deriva de desregulación genética o autoinmune de la vía alterna del complemento (factor H, factor I, MCP, C3 o anti-factor H), detonado por infecciones, cirugía o embarazo. Se diagnostica por exclusión en una MAT con daño renal prominente tras confirmar ADAMTS13 >10 % y descartar toxina Shiga y causas secundarias.",
                            "El tratamiento específico del SHUa son inhibidores terminales anti-C5 (eculizumab o ravulizumab), que bloquean el complejo de ataque a la membrana (C5b-9). Dado que multiplican >1,000 veces el riesgo de sepsis fulminante por Neisseria meningitidis, es obligatoria la vacunación antimeningocócica (MenACWY y MenB) más profilaxis antibiótica inicial si se administran de urgencia.",
                            "En toda MAT descarta causas secundarias cuyo tratamiento es corregir el detonante: hipertensión maligna, síndrome HELLP (resolución obstétrica), crisis renal esclerodérmica (IECA inmediato), fármacos (tacrolimus, ciclosporina, gemcitabina, quinina), cáncer diseminado, VIH y déficit severo de vitamina B12 (pseudomicroangiopatía).",
                        ],
                    },
                    {
                        "titulo": "Trombocitopenia inducida por heparina (HIT): fisiopatología, 4Ts y anticoagulación alternativa",
                        "rotulos": [
                            "Mecanismo inmunomediado paradójicamente protrombótico",
                            "Cálculo e interpretación operativa del puntaje 4Ts",
                            "Suspensión de heparina y anticoagulantes no heparínicos",
                            "Prohibición absoluta de warfarina en fase aguda",
                        ],
                        "puntos": [
                            "La HIT tipo II se produce por anticuerpos IgG anti-factor plaquetario 4 (FP4)-heparina que activan plaquetas vía FcγRIIa generando explosión de trombina. Es un estado intensamente PROTROMBÓTICO (30–50 % riesgo de trombosis venosa o arterial) que rara vez sangra; es mucho más frecuente con HNF que con HBPM y excepcional con fondaparinux.",
                            "El algoritmo ASH inicia con la escala 4Ts (0–8 puntos): Trombocitopenia (caída >50 % con nadir >=20k = 2), Tiempo (días 5–10, o <=1 día si exposición previa en últimos 30 días = 2), Trombosis nueva/necrosis cutánea (= 2) y oTras causas (ninguna = 2). Un 4Ts de 0–3 descarta HIT (>99 % VPN) sin requerir laboratorio.",
                            "Ante 4Ts >=4 actúa SIN esperar laboratorio: 1) suspende TODA fuente de heparina (incluidas HBPM y lavados de catéter); 2) inicia anticoagulación terapéutica no heparínica —argatrobán IV (ideal en falla renal por metabolismo hepático), bivalirudina, fondaparinux o ACOD (apixabán/rivaroxabán en estables)—; y 3) solicita ELISA anti-FP4 seguido de ensayo funcional confirmatorio (SRA).",
                            "Dos prohibiciones salvan extremidades en HIT: PRIMERO, jamás inicies warfarina en fase aguda trombocitopénica (si la tomaba, revierte con vitamina K) porque deprime rápidamente la proteína C causando necrosis cutánea y gangrena venosa; solo puede iniciarse en dosis bajas tras recuperar plaquetas >=150,000/µL con traslape >=5 días. SEGUNDO, evita transfusión profiláctica de plaquetas y realiza Doppler venoso.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b6-svg-cid-ptt-hit",
                            "Algoritmo clínico ASH de la trombocitopenia inducida por heparina (HIT): escala 4Ts, sustitución inmediata y regla de warfarina.",
                        ),
                        "ejercicio": {
                            "pregunta": "Paciente posoperado con 4Ts de 7 (plaquetas de 280k a 84k al día 7 de HNF + TVP) y TFG de 18 mL/min. ¿Qué anticoagulante inicias de inmediato y cuándo puedes introducir warfarina?",
                            "respuesta": "Suspender toda heparina e iniciar argatrobán IV (metabolismo hepático, ideal en falla renal severa). La warfarina está prohibida en fase aguda y solo puede iniciarse a dosis bajas cuando las plaquetas superen >=150,000/µL con traslape mínimo de 5 días.",
                        },
                    },
                    {
                        "titulo": "Trombofilias hereditarias y adquiridas: indicaciones racionales y selección terapéutica",
                        "rotulos": [
                            "Trombofilias hereditarias de alto y bajo riesgo",
                            "Trombofilias adquiridas clave y SAF de alto riesgo",
                            "Cuándo NO solicitar panel de trombofilias (ASH)",
                            "Momento correcto de muestreo e interpretación",
                        ],
                        "puntos": [
                            "Las trombofilias hereditarias de ganancia de función —factor V Leiden (la más común) y protrombina G20210A— confieren riesgo moderado en heterocigotos, mientras que las deficiencias de anticoagulantes naturales —antitrombina, proteína C y proteína S— conllevan alto riesgo de recurrencia y necrosis cutánea por cumarínicos.",
                            "Las trombofilias adquiridas clave incluyen cáncer activo, síndrome antifosfolípido (SAF), neoplasias mieloproliferativas (JAK2) y hemoglobinuria paroxística nocturna (HPN: hemólisis intravascular Coombs negativa + trombosis en sitios inusuales + déficit CD55/CD59 por FLAER). En SAF de alto riesgo (triple positivo) es obligatoria la WARFARINA porque los ACODs aumentan trombosis arteriales (TRAPS).",
                            "Según ASH 2023 y Choosing Wisely, NO solicites panel de trombofilias tras una TEV provocada por factor transitorio mayor (cirugía, trauma, inmovilización o cáncer), ni cuando no cambiará la conducta. Considéralo solo en TEV no provocada en jóvenes (<45–50 años), sitios inusuales (esplácnica o senos venosos), historia familiar fuerte o sospecha de SAF.",
                            "Nunca pidas pruebas funcionales durante trombosis aguda (consumo de proteínas C/S y antitrombina) ni bajo anticoagulación activa (heparina altera antitrombina/AL, warfarina deprime PC/PS y ACODs dan falsos positivos de anticoagulante lúpico); diferirlas hasta estar libre de anticoagulación. En contraste, las pruebas genéticas PCR (factor V Leiden, G20210A, JAK2) y ELISA anti-cardiolipina/anti-β2GPI pueden tomarse en cualquier momento.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-microangiopatia-cid",
                            "Esquema de decisión para pruebas de trombofilia hereditaria y adquirida, interferencias farmacológicas y elección de anticoagulante.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diagnóstico diferencial rápido de trombocitopenia y coagulopatía grave en hospitalización",
                    "columnas": ["Síndrome", "Perfil de laboratorio pivote", "Intervención salvadora / prohibición crítica"],
                    "filas": [
                        ["CID manifiesta (ISTH >=5)", "Plaquetas ↓, TP/TTPa ↑, fibrinógeno ↓, dímero D ↑↑↑, FVIII ↓", "Tratar causa subyacente; hemoderivados solo si sangrado o procedimiento"],
                        ["PTT (PLASMIC >=6)", "MAHA (esquistocitos, Coombs -, LDH ↑↑), plaquetas <30k, TP/TTPa normales", "Recambio plasmático + esteroide + caplacizumab YA; NO transfundir plaquetas"],
                        ["STEC-SHU / SHU atípico", "MAHA + trombocitopenia + LRA severa; ADAMTS13 >10 %", "STEC: soporte sin antibióticos. SHUa: eculizumab/ravulizumab + vacuna meningococo"],
                        ["HIT (4Ts >=4)", "Caída plaquetas >50 % días 5–10 + trombosis; anti-FP4 / SRA +", "Suspender toda heparina -> argatrobán/fondaparinux/ACOD; NO warfarina en agudo"],
                        ["Hemofilia adquirida", "TTPa aislado muy largo que NO corrige con mezcla 1:1 + sangrado", "Agentes puente (rFVIIa / FEIBA / FVIII porcino) + inmunosupresión"],
                    ],
                },
                "banderas_rojas": [
                    "Transfundir plaquetas de forma profiláctica en una sospecha de PTT (incluso para colocar el catéter de aféresis), precipitando eventos trombóticos cerebrales o coronarios letales.",
                    "Esperar el resultado de actividad de ADAMTS13 antes de iniciar recambio plasmático terapéutico en un paciente con MAHA, trombocitopenia severa y puntaje PLASMIC >=5–6.",
                    "Iniciar warfarina en fase aguda de trombocitopenia inducida por heparina (HIT) antes de la recuperación plaquetaria >=150,000/µL, provocando gangrena venosa de extremidades o necrosis cutánea.",
                    "Prescribir antibióticos o agentes antimotilidad en una colitis hemorrágica sospechosa de E. coli productora de toxina Shiga (STEC-SHU).",
                    "Solicitar proteína C, proteína S, antitrombina o anticoagulante lúpico durante una trombosis aguda o bajo anticoagulación activa (warfarina, heparina o ACODs), generando diagnósticos falsamente positivos.",
                ],
                "perlas": [
                    "Una prueba de mezcla 1:1 que corrige un TTPa prolongado demuestra deficiencia de factor; si no corrige, identifica un inhibidor (anticoagulante lúpico si trombosa o anti-factor VIII si sangra).",
                    "El factor VIII es normal o elevado en la cirrosis hepática porque lo sintetiza el endotelio, mientras que desciende en la CID por consumo activo.",
                    "La tríada operativa para activar alarma de PTT no es la péntada histórica, sino MAHA (esquistocitos + Coombs negativo) + trombocitopenia severa + TP/TTPa normales.",
                    "En HIT el principal peligro mortal no es el sangrado sino la trombosis masiva; suspender la heparina sola es insuficiente y exige sustituirla de inmediato por un anticoagulante no heparínico.",
                    "Diferencia TRALI de TACO en las primeras 6 horas postransfusión: TRALI cursa con hipotensión, fiebre y BNP bajo (edema pulmonar no cardiogénico), mientras TACO muestra hipertensión, congestión venosa y BNP alto.",
                    "Antes de iniciar eculizumab o ravulizumab en SHU atípico garantiza vacunación antimeningocócica (MenACWY y MenB) y profilaxis antibiótica inicial para prevenir sepsis fulminante por Neisseria meningitidis.",
                ],
            },
            "guion": {
                "entrada": "En esta tercera lección del bloque seis enfrentarás los trastornos más complejos de la hemostasia y la transfusión hospitalaria. Aquí las decisiones contraintuitivas salvan vidas: sabrás cuándo NO transfundir plaquetas, cuándo NO iniciar warfarina y cómo distinguir en minutos CID, PTT, SHU e HIT.",
                "puentes": [
                    "Empecemos dominando las pruebas de mezcla 1:1, los umbrales transfusionales basados en evidencia y el diagnóstico rápido entre TRALI y TACO.",
                    "Pasemos ahora a la coagulación intravascular diseminada, aplicando el puntaje ISTH y diferenciándola con precisión de la coagulopatía cirrótica.",
                    "Abordemos después una de las urgencias más letales de la Medicina Interna: la púrpura trombocitopénica trombótica, el puntaje PLASMIC y el recambio plasmático inmediato.",
                    "Contrasteremos la PTT frente al síndrome hemolítico urémico típico por toxina Shiga, el SHU atípico mediado por complemento y las microangiopatías secundarias.",
                    "Entremos luego a la trombocitopenia inducida por heparina: escala 4Ts, sustitución inmediata con anticoagulantes no heparínicos y la prohibición de warfarina aguda.",
                    "Cerraremos aplicando medicina basada en valor al estudio de trombofilias hereditarias y adquiridas para saber a quién estudiar, en qué momento y qué anticoagulante prescribir.",
                ],
                "cierre": "Grábate estas tres reglas de oro para cualquier guardia: en PTT recambio plasmático inmediato y cero plaquetas profilácticas; en HIT cero heparina, anticoagulante alternativo inmediato y cero warfarina aguda; y en trombofilias no pidas paneles funcionales durante trombosis aguda ni bajo anticoagulación.",
            },
            "guias": [
                {"nombre": "Cuker A et al. — American Society of Hematology 2018 Guidelines for Management of Venous Thromboembolism: Heparin-Induced Thrombocytopenia (Blood Adv 2018)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/30482768/"},
                {"nombre": "Zheng XL et al. — ISTH Guidelines for Treatment of Thrombotic Thrombocytopenic Purpura (J Thromb Haemost 2020)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32914526/"},
                {"nombre": "Wada H et al. — Guidance for Diagnosis and Treatment of Disseminated Intravascular Coagulation from Harmonization of ISTH/JMHLW/BCSH (J Thromb Haemost 2013)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23379279/"},
                {"nombre": "Middeldorp S et al. — American Society of Hematology 2023 Guidelines for Management of Venous Thromboembolism: Thrombophilia Testing (Blood Adv 2023)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37195076/"},
            ],
            "tarjetas": [
                card("¿Cómo se interpreta una prueba de mezcla 1:1 con plasma normal ante un TTPa prolongado aislado?", "Si el TTPa corrige indica deficiencia de un factor de coagulación (ej. factor VIII o IX); si NO corrige demuestra un inhibidor circulante (anticoagulante lúpico o inhibidor adquirido de factor VIII)."),
                card("¿Cuál es el umbral transfusional restrictivo estándar de concentrados eritrocitarios en adultos hospitalizados estables según AABB?", "Hemoglobina <7 g/dL (considerando 7.5–8 g/dL en cirugía cardiaca/ortopédica o síndrome coronario agudo activo)."),
                card("¿Qué hallazgos clínicos distinguen TRALI de TACO dentro de las primeras 6 horas postransfusión?", "TRALI: edema pulmonar no cardiogénico con hipotensión, fiebre y BNP normal/bajo (evitar diuréticos agresivos); TACO: sobrecarga de volumen con hipertensión, ingurgitación yugular, BNP elevado y respuesta a diuréticos."),
                card("¿Qué parámetro de coagulación diferencia de forma más fiable la CID aguda de la coagulopatía por cirrosis hepática?", "La actividad del factor VIII (sintetizado por el endotelio): está normal o elevada en la cirrosis hepática y descendida por consumo en la CID."),
                card("¿Qué cuatro variables integran el puntaje ISTH para CID manifiesta y qué puntaje la define?", "Plaquetas, dímero D/PDF, prolongación del TP y fibrinógeno; un puntaje >=5 (en presencia de enfermedad subyacente causal) define CID manifiesta."),
                card("¿Qué siete variables suma el puntaje PLASMIC y qué significa obtener 6 o 7 puntos?", "Plaquetas <30k, hemólisis, sin cáncer activo, sin trasplante, VCM <90 fL, INR <1.5 y creatinina <2.0 mg/dL; 6–7 puntos predicen alta probabilidad de PTT con ADAMTS13 <10 %."),
                card("¿Cuáles son los pilares terapéuticos inmediatos de la PTT inmune adquirida y qué intervención está contraindicada?", "Recambio plasmático terapéutico inmediato + corticosteroides + caplacizumab (+ rituximab), sin esperar ADAMTS13; está contraindicada la transfusión profiláctica de plaquetas."),
                card("¿Por qué están contraindicados los antibióticos y antidiarreicos en el SHU típico causado por E. coli productora de toxina Shiga (STEC)?", "Porque la lisis bacteriana y el enlentecimiento del tránsito aumentan la liberación y absorción de toxina Shiga, agravando el daño endotelial y renal."),
                card("¿Cuál es el tratamiento específico del SHU atípico mediado por complemento y qué profilaxis infecciosa es obligatoria?", "Inhibidores de C5 (eculizumab o ravulizumab), junto con vacunación antimeningocócica obligatoria (MenACWY y MenB) y profilaxis antibiótica inicial contra Neisseria meningitidis."),
                card("¿Qué puntaje 4Ts descarta HIT de forma segura y qué acción inmediata exige un 4Ts >=4?", "4Ts de 0–3 descarta HIT (>99 % VPN); 4Ts >=4 obliga a suspender TODA fuente de heparina e iniciar de inmediato un anticoagulante no heparínico (argatrobán, bivalirudina, fondaparinux o ACOD)."),
                card("¿Por qué está prohibido iniciar warfarina durante la fase aguda trombocitopénica de la HIT?", "Porque reduce rápidamente la proteína C generando hipercoagulabilidad paradójica con necrosis cutánea y gangrena venosa de extremidades; debe esperarse recuperación plaquetaria >=150,000/µL y traslapar >=5 días."),
                card("¿Cuándo deben evitarse las pruebas funcionales de trombofilia (proteína C, proteína S, antitrombina y anticoagulante lúpico)?", "Durante una trombosis aguda (consumo), en TEV claramente provocada por factor transitorio mayor y bajo anticoagulación activa con warfarina, heparina o ACODs."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 74 años sin antecedentes hemorrágicos ingresa por hematomas subcutáneos extensos espontáneos en brazos y glúteos. Tiene plaquetas 290,000/µL, TP/INR 1.0 y TTPa de 88 segundos (control 30 s). La prueba de mezcla 1:1 con plasma normal a las 2 horas resulta en TTPa de 82 segundos (no corrige). ¿Cuál es el diagnóstico más probable?",
                    [
                        "Deficiencia hereditaria leve de factor XI",
                        "Hemofilia adquirida por autoanticuerpos inhibidores contra el factor VIII",
                        "Coagulación intravascular diseminada",
                        "Trombocitopenia inducida por heparina",
                    ],
                    1,
                    "Sangrado mucocutáneo/muscular grave de inicio tardío con TTPa aislado muy prolongado que NO corrige con mezcla 1:1 es el sello de la hemofilia adquirida por inhibidor de factor VIII.",
                ),
                preg(
                    "Un paciente de 68 años con cirrosis Child-Pugh C e insuficiencia cardiaca recibe dos concentrados eritrocitarios rápidos en 2 horas. A los 90 minutos desarrolla disnea aguda, SpO2 85 %, PA 176/98 mmHg, ingurgitación yugular, estertores bilaterales y NT-proBNP muy elevado sin fiebre. ¿Cuál es el diagnóstico y manejo inicial?",
                    [
                        "TRALI; suspender transfusión e iniciar bolos de cristaloides",
                        "TACO (sobrecarga circulatoria asociada a transfusión); detener/reducir infusión, incorporar al paciente, administrar oxígeno y furosemida IV",
                        "Reacción anafiláctica por deficiencia de IgA; administrar adrenalina IM",
                        "Sepsis bacteriana por contaminación del paquete; iniciar solo vancomicina",
                    ],
                    1,
                    "Hipertensión, ingurgitación yugular, cardiopatía previa y BNP muy elevado tras transfusión rápida definen TACO, que responde a oxígeno y diuréticos de asa.",
                ),
                preg(
                    "Una mujer de 54 años con choque séptico por pielonefritis enfisematosa presenta plaquetas de 38,000/µL, TP prolongado 7 segundos sobre el control, fibrinógeno de 82 mg/dL y dímero D de 9,800 ng/mL (puntaje ISTH = 8), con sangrado en capa por sitios de venopunción. Además de antibióticos y drenaje urgente, ¿cuál es el soporte hemostático más apropiado?",
                    [
                        "Transfundir crioprecipitados (para subir fibrinógeno >100–150 mg/dL), concentrados plaquetarios y plasma fresco congelado guiados por el sangrado activo",
                        "Administrar ácido tranexámico IV en bolo e infusión continua como monoterapia",
                        "Iniciar warfarina para bloquear la generación de trombina",
                        "No administrar hemoderivados aunque sangre activamente",
                    ],
                    0,
                    "En CID manifiesta con sangrado activo, además de tratar la sepsis de base, está indicada la reposición dirigida con crioprecipitados, plaquetas y PFC.",
                ),
                preg(
                    "Una mujer de 39 años acude por cefalea, confusión leve y petequias. Tiene Hb 7.5 g/dL, VCM 88 fL, plaquetas 11,000/µL, LDH 1,820 U/L, haptoglobina indetectable, Coombs directo negativo, abundantes esquistocitos, INR 1.0, fibrinógeno 310 mg/dL y creatinina 1.2 mg/dL (PLASMIC = 7). ¿Qué intervención debe evitarse estrictamente mientras se prepara el recambio plasmático?",
                    [
                        "Extraer la muestra basal de ADAMTS13 antes del primer recambio",
                        "Administrar metilprednisolona o prednisona sistémica",
                        "Transfundir concentrados plaquetarios de forma profiláctica para elevar plaquetas antes de colocar el catéter de aféresis",
                        "Infundir plasma fresco congelado como puente si el recambio se demora varias horas",
                    ],
                    2,
                    "En PTT la transfusión profiláctica de plaquetas aporta sustrato a la microtrombosis mediada por multímeros de FvW y se asocia a eventos trombóticos cerebrales/cardiacos fatales.",
                ),
                preg(
                    "Un varón de 26 años acude por diarrea sanguinolenta severa de 5 días tras comer carne mal cocida y desarrolla Hb 8.2 g/dL con esquistocitos, plaquetas 42,000/µL y creatinina de 4.8 mg/dL; ADAMTS13 resulta en 72 % y la PCR fecal detecta E. coli productora de toxina Shiga. ¿Cuál es la conducta terapéutica correcta?",
                    [
                        "Iniciar ciprofloxacino y loperamida inmediatamente",
                        "Manejo de soporte estricto (líquidos, control tensional y terapia de reemplazo renal si precisa), evitando antibióticos y antidiarreicos",
                        "Realizar recambio plasmático diario durante 14 días",
                        "Administrar ciclofosfamida y azatioprina",
                    ],
                    1,
                    "El STEC-SHU se trata con soporte intensivo; los antibióticos y agentes antimotilidad aumentan la liberación de toxina Shiga y empeoran el pronóstico renal.",
                ),
                preg(
                    "Un hombre de 63 años hospitalizado por fractura de cadera recibe heparina no fraccionada profiláctica desde hace 8 días. Sus plaquetas caen de 240,000 a 78,000/µL (caída 67 %), desarrolla TVP iliofemoral derecha aguda y no existen otras causas evidentes de trombocitopenia (4Ts = 7). ¿Cuál es el paso inmediato correcto antes de recibir el ELISA anti-FP4?",
                    [
                        "Cambiar heparina no fraccionada por enoxaparina terapéutica",
                        "Suspender toda heparina e iniciar warfarina 10 mg diarios hoy mismo",
                        "Suspender toda exposición a heparina e iniciar anticoagulación terapéutica no heparínica (argatrobán, bivalirudina, fondaparinux o ACOD)",
                        "Continuar heparina no fraccionada hasta confirmar el ensayo SRA en 5 días",
                    ],
                    2,
                    "Ante 4Ts >=4 se suspende toda heparina (incluida HBPM por reactividad cruzada) y se anticoagula de inmediato con un fármaco no heparínico sin esperar confirmatorios.",
                ),
                preg(
                    "Una mujer de 34 años con antecedente de dos pérdidas fetales tardías y una trombosis arterial cerebral presenta positividad persistente a las 12 semanas para anticoagulante lúpico, anticardiolipina IgG y anti-beta-2 glucoproteína I IgG (SAF triple positivo). ¿Cuál es el esquema anticoagulante de elección a largo plazo?",
                    [
                        "Rivaroxabán 20 mg diarios por mayor comodidad",
                        "Apixabán 5 mg cada 12 horas",
                        "Warfarina (antagonista de la vitamina K) con meta de INR 2.0–3.0",
                        "Ácido acetilsalicílico en monoterapia sin anticoagulación",
                    ],
                    2,
                    "En SAF de alto riesgo (especialmente triple positivo o con eventos arteriales), los ACODs aumentan eventos trombóticos recurrentes frente a warfarina (ensayo TRAPS); warfarina es obligatoria.",
                ),
                preg(
                    "Un varón de 62 años desarrolla una TVP femoral derecha 10 días después de una prótesis total de rodilla (evento claramente provocado) y está en su segundo día de apixabán. Su familia solicita un 'perfil completo de trombofilias'. ¿Cuál es la conducta basada en guías ASH?",
                    [
                        "No solicitar panel de trombofilias porque fue una trombosis provocada por cirugía mayor y además la trombosis aguda y el ACOD invalidan las pruebas funcionales",
                        "Solicitar hoy proteína C, proteína S, antitrombina y anticoagulante lúpico",
                        "Suspender apixabán 24 horas para tomar todo el panel en urgencias",
                        "Indicar anticoagulación de por vida independientemente del evento quirúrgico",
                    ],
                    0,
                    "Las guías ASH recomiendan no realizar paneles de trombofilia en TEV provocada por un factor transitorio mayor, y además las pruebas funcionales carecen de validez durante fase aguda o anticoagulación.",
                ),
            ],
            "caso": {
                "titulo": "Trombocitopenia paradójica en piso: aplicando 4Ts y evitando la trampa de warfarina",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Evalúas en interconsulta a un varón de 61 años hospitalizado hace 7 días por reemplazo quirúrgico de válvula aórtica biológica, quien ha recibido heparina no fraccionada profiláctica (y lavados con heparina en su línea arterial). Sus plaquetas descendieron de 255,000/µL en el posoperatorio a 86,000/µL hoy (caída de 66 %), y refiere dolor y aumento de volumen en la pantorrilla izquierda; un Doppler confirma TVP poplíteo-femoral. No tiene fiebre ni sepsis (creatinina 1.1 mg/dL, TFG 72 mL/min). Calculas un puntaje 4Ts de 7 puntos. ¿Cuál es tu orden inmediata?",
                        "opciones": [
                            {"t": "Suspender TODA fuente de heparina (subcutánea y lavados de catéter), solicitar ELISA anti-FP4 (con reflejo a SRA) e iniciar anticoagulación terapéutica no heparínica de inmediato (ej. argatrobán IV o fondaparinux/ACOD)", "ok": True, "ir": "n2", "fb": "Excelente: un 4Ts alto exige suspender toda heparina e iniciar anticoagulación alternativa al instante sin esperar el resultado serológico."},
                            {"t": "Cambiar heparina no fraccionada por enoxaparina 1 mg/kg cada 12 horas porque tiene menos riesgo de HIT", "ok": False, "ir": "n1", "fb": "Error peligroso: los anticuerpos anti-FP4 ya formados presentan altísima reactividad cruzada con las HBPM como enoxaparina, perpetuando la trombosis."},
                            {"t": "Suspender la heparina y vigilar sin ningún anticoagulante hasta que las plaquetas suban >150,000/µL", "ok": False, "ir": "n1", "fb": "Inaceptable: suspender la heparina sin sustituirla deja un riesgo de 30–50 % de trombosis letal nueva (TEP masiva, EVC o isquemia de extremidad)."},
                        ],
                    },
                    "n2": {
                        "texto": "Inicias argatrobán IV en infusión continua ajustado por TTPa; el ELISA anti-FP4 resulta fuertemente positivo (DO 2.4) y se envía SRA confirmatorio. A las 24 horas las plaquetas están en 74,000/µL y un colega sugiere iniciar hoy mismo warfarina 5 mg/día para acelerar el egreso hospitalario. ¿Qué respondes?",
                        "opciones": [
                            {"t": "Rechazar categóricamente la warfarina en fase aguda porque deprime rápidamente la proteína C y puede causar gangrena venosa de la extremidad con TVP; esperar recuperación plaquetaria >=150,000/µL antes de iniciar warfarina (o considerar transición a ACOD tras estabilización)", "ok": True, "ir": "n3", "fb": "Decisión de experto: evitar warfarina mientras el paciente sigue trombocitopénico previene una de las complicaciones iatrogénicas más devastadoras de la hematología."},
                            {"t": "Aceptar warfarina 10 mg de dosis de carga hoy mismo y suspender argatrobán en 24 horas", "ok": False, "ir": "n2", "fb": "Catastrófico: la dosis de carga de warfarina en HIT aguda precipita necrosis cutánea y gangrena venosa del miembro inferior."},
                            {"t": "Transfundir 2 aféresis plaquetarias para subir artificialmente las plaquetas a 150,000/µL y así dar warfarina hoy", "ok": False, "ir": "n2", "fb": "Doble error grave: las plaquetas transfundidas en HIT alimentan la trombosis mediada por anti-FP4 y no resuelven el estado hipercoagulable."},
                        ],
                    },
                    "n3": {
                        "texto": "Al sexto día con argatrobán las plaquetas ascienden a 172,000/µL, el SRA se confirma positivo y decides transicionar a warfarina oral (meta INR 2.0–3.0) por un mínimo de 3 meses al existir TVP confirmada. ¿Qué regla de traslape es obligatoria?",
                        "opciones": [
                            {"t": "Iniciar warfarina en dosis bajas (<=5 mg/día) manteniendo argatrobán en traslape durante al menos 5 días y hasta lograr INR terapéutico estable (considerando que argatrobán eleva per se el INR)", "ok": True, "ir": "fin", "fb": "Manejo impecable: el traslape >=5 días y el conocimiento de la interferencia de argatrobán sobre el INR garantizan una transición segura sin rebote trombótico."},
                            {"t": "Suspender argatrobán la misma mañana en que toma la primera tableta de warfarina", "ok": False, "ir": "n3", "fb": "Error crítico: la warfarina requiere al menos 5 días para alcanzar efecto antitrombótico real (caída de protrombina/factor II)."},
                            {"t": "Anotar que puede volver a recibir heparina no fraccionada en futuras cirugías porque las plaquetas ya se normalizaron", "ok": False, "ir": "n3", "fb": "Incorrecto: el antecedente de HIT debe registrarse como alergia/contraindicación crítica en el expediente para evitar reexposiciones de alto riesgo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso superado con precisión de especialista. Aplicaste 4Ts, suspendiste toda heparina e iniciaste argatrobán a tiempo, evitaste la gangrena venosa por warfarina aguda y ejecutaste un traslape impecable.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Urgencias oncológicas en Medicina Interna
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b6-urgencias-oncologicas",
            "titulo": "Urgencias oncológicas en Medicina Interna",
            "anio": "R2",
            "bloque": 6,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Manejo de la primera hora en neutropenia febril, síndrome de lisis tumoral (Cairo-Bishop), compresión medular maligna, síndrome de vena cava superior e hipercalcemia maligna",
            "minutos": 18,
            "preguntaInicial": "En tu guardia de urgencias recibes simultáneamente a una paciente con cáncer de mama posquimioterapia con fiebre de 38.6 °C y 180 neutrófilos/µL, a un varón con carcinoma pulmonar y debilidad progresiva en piernas con incontinencia urinaria, y a un joven con linfoma de Burkitt iniciando quimioterapia cuyo ácido úrico es de 13 mg/dL y potasio de 6.1 mEq/L: ¿qué intervención inmediata salva la vida o la función en la primera hora de cada una de estas urgencias oncológicas?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las urgencias oncológicas son emergencias tiempo-dependientes manejadas desde la primera línea por el médico internista en urgencias y pisos de hospitalización. Demorar sesenta minutos el antibiótico antipseudomónico en la neutropenia febril eleva significativamente la mortalidad; omitir dexametasona mientras llega la resonancia en la compresión medular maligna condena al paciente a paraplejía irreversible; e ignorar la profilaxis de lisis tumoral precipita arritmias letales y falla renal aguda. En esta lección dominarás los protocolos vigentes de las cinco urgencias oncológicas mayores además de la leucostasis, el taponamiento maligno y el edema cerebral metastásico.",
                "secciones": [
                    {
                        "titulo": "Neutropenia febril: antibiótico en la primera hora, escalas de riesgo y escalamiento",
                        "rotulos": [
                            "Definición operativa IDSA/NCCN y evaluación rápida",
                            "Cobertura antipseudomónica empírica en <60 minutos",
                            "Indicaciones precisas de vancomicina y MASCC/CISNE",
                            "Fiebre persistente >4–7 días y terapia antifúngica",
                        ],
                        "puntos": [
                            "La neutropenia febril (IDSA/NCCN) se define por temperatura oral única >=38.3 °C (o >=38.0 °C sostenida por >=1 hora) más recuento absoluto de neutrófilos (RAN) <500 células/µL (o <1,000 con descenso esperado <500 en 48 horas). Inspecciona meticulosamente cavidad oral, faringe, sitios de catéteres venosos, pulmones, piel y región perianal —PROHIBIDO el tacto rectal por riesgo de translocación bacteriana y sepsis anaerobia— y toma dos pares de hemocultivos (periférico y de cada lumen del catéter) sin retrasar nunca el antibiótico.",
                            "La regla de oro que define la supervivencia es administrar monoterapia intravenosa empírica con actividad antipseudomónica dentro de los primeros 60 minutos desde el triage: cefepime (2 g IV c/8 h), piperacilina-tazobactam (4.5 g IV c/6 h) o meropenem (1 g IV c/8 h, preferido en choque séptico o sospecha de enterobacterias productoras de BLEE). En alergia grave anafiláctica a betalactámicos se utiliza aztreonam o ciprofloxacino combinado con vancomicina.",
                            "La vancomicina NO debe indicarse de forma rutinaria en toda neutropenia febril y se reserva exclusivamente para indicaciones precisas de IDSA: inestabilidad hemodinámica o choque séptico, infección sospechada de catéter venoso, infección de piel y tejidos blandos, neumonía radiológica, mucositis severa tras profilaxis con fluoroquinolonas o colonización previa por SARM (suspendiéndola a las 48–72 h si los cultivos resultan negativos). En pacientes seleccionados de bajo riesgo (MASCC >=21 puntos y CISNE bajo, neutropenia esperada <7 días) se admite manejo ambulatorio vigilado con amoxicilina-clavulanato más ciprofloxacino oral.",
                            "Cuando un paciente de alto riesgo (leucemia aguda o trasplante de progenitores hematopoyéticos) permanece febril después de 4 a 7 días de antibióticos de amplio espectro con neutropenia profunda persistente y sin foco bacteriano aclarado, aumenta drásticamente el riesgo de micosis invasiva (Candida o Aspergillus). Debe realizarse TC de tórax de alta resolución (signo del halo, nódulos o cavitaciones) junto con galactomanano sérico e iniciar terapia antifúngica empírica o anticipada con una equinocandina, voriconazol o anfotericina B liposomal.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b6-svg-urgencias-onco",
                            "Protocolos de primera hora en urgencias oncológicas: neutropenia febril, lisis tumoral, compresión medular, SVCS e hipercalcemia.",
                        ),
                    },
                    {
                        "titulo": "Síndrome de lisis tumoral (SLT): criterios Cairo-Bishop, rasburicasa y trampas metabólicas",
                        "rotulos": [
                            "Tumores de alto riesgo y criterios Cairo-Bishop",
                            "Fisiopatología de la nefropatía por cristales",
                            "Hidratación vigorosa, alopurinol vs rasburicasa",
                            "Errores prohibidos: alcalinización, G6PD y calcio",
                        ],
                        "puntos": [
                            "El síndrome de lisis tumoral (SLT) ocurre espontáneamente o entre 12 y 72 horas tras iniciar quimioterapia, corticosteroides o venetoclax en neoplasias altamente proliferativas con gran carga tumoral (linfoma de Burkitt, LLA, LMA hiperleucocitaria y LDCBG voluminoso). El criterio de laboratorio de Cairo-Bishop exige >=2 alteraciones entre los días -3 y +7: ácido úrico >=8 mg/dL, potasio >=6.0 mEq/L, fósforo >=4.5 mg/dL o calcio <=7.0 mg/dL (o cambio >=25 % respecto al basal); el SLT clínico suma lesión renal aguda (Cr >=1.5× LSN), arritmia/muerte súbita o convulsión.",
                            "La liberación intracelular masiva de ácidos nucleicos (convertidos a ácido úrico), potasio y fosfato satura la capacidad excretora tubular: precipitan cristales de urato y fosfato cálcico generando nefropatía obstructiva aguda, mientras la quelación del calcio circulante por el exceso de fósforo desencadena hipocalcemia secundaria sintomática (tetania, QTc largo, convulsiones) y la hiperkalemia amenaza con paro cardiaco inmediato.",
                            "El pilar profiláctico y terapéutico insustituible es la hidratación intravenosa vigorosa (2–3 L/m2/día con cristaloides sin potasio ni calcio buscando gasto urinario >=100 mL/h) con vigilancia de electrolitos, creatinina y ácido úrico cada 4–6 horas. En riesgo intermedio se indica alopurinol (inhibe xantina oxidasa evitando síntesis de nuevo ácido úrico, pero NO degrada el ya formado); en alto riesgo o SLT establecido el fármaco de elección es rasburicasa (urato oxidasa recombinante que transforma el urato en alantoína soluble en pocas horas).",
                            "Evita rigurosamente tres errores clásicos: 1) NO alcalinices la orina con bicarbonato de sodio porque promueve la precipitación intrarrenal de fosfato cálcico y empeora la hipocalcemia; 2) descarta siempre deficiencia de glucosa-6-fosfato deshidrogenasa (G6PD) antes de rasburicasa por riesgo de hemólisis intravascular aguda y metahemoglobinemia; y 3) NO infundas calcio IV en hipocalcemia asintomática (trata solo ante tetania, convulsiones o arritmia) para evitar calcificación renal y tisular.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-urgencias-onco-vih",
                            "Algoritmo visual de urgencias oncológicas críticas destacando el manejo metabólico de la lisis tumoral y las medidas de la primera hora.",
                        ),
                        "ejercicio": {
                            "pregunta": "Varón de 31 años con Burkitt presenta a las 24 h de quimioterapia úrico 14.2 mg/dL, K+ 5.9, fósforo 7.4, Ca2+ 6.7 (asintomático, ECG normal) y Cr 2.1. ¿Qué tres medidas indicas y qué evitas?",
                            "respuesta": "Indicar: 1) hidratación IV vigorosa sin K+/Ca2+ (diuresis >=100 mL/h); 2) rasburicasa IV tras descartar déficit de G6PD; 3) manejo activo de hiperkalemia e hiperfosfatemia (diálisis si oliguria). Evitar gluconato de calcio para hipocalcemia asintomática y bicarbonato urinario.",
                        },
                    },
                    {
                        "titulo": "Compresión medular maligna (CMM): esteroides inmediatos, RM completa y descompresión",
                        "rotulos": [
                            "Presentación clínica precoz y pronóstico neurológico",
                            "RM de columna completa urgente como estándar",
                            "Dexametasona intravenosa sin demora",
                            "Cirugía descompresiva + RT vs radioterapia aislada",
                        ],
                        "puntos": [
                            "La compresión medular maligna (CMM) complica metástasis epidurales de cáncer pulmonar, mama, próstata, mieloma múltiple, linfoma y carcinoma renal, afectando la columna torácica en 60–70 % de los casos. El síntoma centinela (>90 %) es dolor dorsal o lumbar nuevo que empeora característicamente en decúbito supino o con maniobras de Valsalva, precediendo semanas a paraparesia, nivel sensitivo y falla esfinteriana. La capacidad de caminar al diagnóstico es el predictor más poderoso de pronóstico funcional.",
                            "La resonancia magnética contrastada de la columna COMPLETA (cervical, torácica y lumbosacra) realizada de urgencia (<24 horas, o inmediatamente ante déficit motor progresivo) es el estudio definitivo, ya que cerca del 30 % de los pacientes presenta lesiones compresivas sincrónicas en otros niveles vertebrales. Las radiografías simples o la TC aislada nunca descartan invasión epidural.",
                            "Ante sospecha clínica fundada de compresión medular con déficit neurológico administra INMEDIATAMENTE dexametasona intravenosa incluso antes de completar la RM: bolo de 10 mg IV seguido de 4 mg cada 6 horas (las megadosis de 96 mg no mejoran la recuperación neurológica y disparan perforaciones gastrointestinales, psicosis e infecciones), junto con protección gástrica y vigilancia glucémica.",
                            "El ensayo clínico de Patchell demostró que en metástasis de tumor sólido con compresión única, inestabilidad espinal y expectativa de vida >3 meses, la cirugía descompresiva circunferencial seguida de radioterapia supera ampliamente a la radioterapia sola en recuperación y preservación de la marcha. En tumores altamente radiosensibles (linfoma, mieloma múltiple, cáncer pulmonar microcítico) o enfermedad multinivel la radioterapia urgente es la primera opción.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 68 años con cáncer prostático metastásico presenta dolor torácico progresivo que empeora al acostarse y debilidad reciente en ambas piernas (3/5) con globo vesical. ¿Por qué no basta una RM lumbar y qué medicamento administras antes del estudio?",
                            "respuesta": "Se requiere dexametasona IV inmediata (bolo 10 mg seguido de 4 mg c/6 h) sin esperar la imagen y una RM contrastada de columna COMPLETA (cervical, torácica y lumbosacra), porque la compresión más frecuente es torácica y hasta 30 % tiene lesiones sincrónicas en múltiples niveles.",
                        },
                    },
                    {
                        "titulo": "Síndrome de vena cava superior (SVCS): clasificación de Yu, biopsia y stent endovascular",
                        "rotulos": [
                            "Etiología maligna y trombosis asociada a catéteres",
                            "Semiología clásica y signo de Pemberton",
                            "Clasificación clínica de Yu y necesidad de histología",
                            "Stent endovascular urgente en obstrucción grado 4",
                        ],
                        "puntos": [
                            "El síndrome de vena cava superior (SVCS) obedece en 70–80 % a malignidad —cáncer pulmonar de células no pequeñas (~50 %), microcítico (~20 %) y linfomas mediastinales (~10–15 %)— y en 20–30 % a trombosis benigna por catéteres venosos centrales o electrodos de marcapasos.",
                            "Produce edema facial y cervical ('en esclavina'), plétora, ingurgitación yugular no pulsátil, circulación colateral torácica y disnea/cefalea posicionales; elevar los brazos provoca congestión y estridor (signo de Pemberton). La TC torácica contrastada define el nivel obstructivo, la masa y la presencia de trombo.",
                            "Según la clasificación de Yu, la mayoría de los casos estables (grados 1–3) NO requieren radioterapia de emergencia inmediata: es prioritario OBTENER BIOPSIA HISTOLÓGICA (TC, EBUS o ganglio) ANTES de administrar radioterapia o esteroides empíricos que puedan necrosar y enmascarar un linfoma curable.",
                            "En obstrucción amenazante de la vida grado 4 de Yu (estridor laríngeo, compromiso de vía aérea, confusión por edema cerebral o choque), la colocación endovascular urgente de un stent en VCS alivia los síntomas en 24–72 h sin impedir la biopsia posterior; añade anticoagulación si existe trombosis intraluminal.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b6-svg-urgencias-onco",
                            "Estratificación de gravedad en compresión medular maligna y síndrome de vena cava superior (clasificación de Yu).",
                        ),
                    },
                    {
                        "titulo": "Hipercalcemia maligna: mecanismos fisiopatológicos y escalera terapéutica",
                        "rotulos": [
                            "Mecanismos: PTHrP, osteólisis y calcitriol",
                            "Calcio corregido, calcio ionizado y síntomas",
                            "Expansión salina, calcitonina y bifosfonatos",
                            "Denosumab en falla renal y esteroides en linfomas",
                        ],
                        "puntos": [
                            "La hipercalcemia maligna (20–30 % del cáncer avanzado, siempre con PTH intacta SUPRIMIDA) responde a tres mecanismos: 1) humoral por PTHrP (~80 %, carcinomas escamosos, renal, mama); 2) osteólisis local (~20 %, mieloma y metástasis de mama); y 3) exceso ectópico de calcitriol (<1 %, linfomas).",
                            "Corrige siempre por albúmina [Ca + 0.8×(4 - alb)] o mide calcio ionizado. Valores >12–14 mg/dL producen poliuria por diabetes insípida nefrogénica, deshidratación grave, LRA, estreñimiento, confusión o coma y acortamiento del intervalo QT.",
                            "La secuencia terapéutica (Endocrine Society 2023) es: 1) expansión salina vigorosa con NaCl 0.9 % (200–300 mL/h buscando diuresis 100–150 mL/h; SIN furosemida rutinaria salvo sobrecarga); 2) calcitonina SC/IM c/12 h (efecto en 4–6 h, taquifilaxia a 48 h); y 3) ácido zoledrónico IV (efecto 48–72 h; evitar/ajustar si TFG <30–35 mL/min).",
                            "En insuficiencia renal severa (TFG <30 mL/min) o refractariedad a bifosfonatos, el agente de elección es denosumab 120 mg SC (sin nefrotoxicidad; vigilar hipocalcemia tardía grave). En hipercalcemia mediada por calcitriol (linfomas) los corticosteroides inhiben la 1-alfa-hidroxilasa; en falla renal anúrica o Ca >18 mg/dL procede hemodiálisis.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 66 años con mieloma llega somnolienta con Ca corregido 15.8 mg/dL y TFG 22 mL/min sin sobrecarga hídrica. ¿Qué secuencia farmacológica indicas y por qué evitas zoledrónico?",
                            "respuesta": "1) Hidratación cautelosa con NaCl 0.9 %; 2) calcitonina SC/IM c/12 h × 48 h para descenso rápido; 3) denosumab 120 mg SC en lugar de ácido zoledrónico (contraindicado por nefrotoxicidad con TFG <30), vigilando hipocalcemia posdosis, junto con esteroides antimieloma.",
                        },
                    },
                    {
                        "titulo": "Hiperleucocitosis con leucostasis y otras emergencias oncológicas críticas en piso",
                        "rotulos": [
                            "Leucostasis en LMA: clínica pulmonar y neurológica",
                            "Citorreducción urgente y precaución transfusional",
                            "Taponamiento pericárdico maligno",
                            "Edema cerebral por metástasis e hipertensión intracraneal",
                        ],
                        "puntos": [
                            "La hiperleucocitosis (>100,000/µL, o desde >50,000/µL en LMA por el gran tamaño y rigidez de mieloblastos) desencadena leucostasis con hipoxemia, infiltrados pulmonares difusos, confusión, focalización y hemorragia intracraneal; recuerda la 'hipoxemia espuria' (PaO2 baja en gasometría por consumo leucocitario in vitro con oximetría normal).",
                            "La leucostasis exige hidratación IV, profilaxis de SLT y citorreducción inmediata con quimioterapia o hidroxiurea (50–100 mg/kg/día VO), añadiendo leucaféresis selectiva en cuadros graves (evitarla en LPA). Regla clave: EVITA transfundir eritrocitos salvo inestabilidad vital porque elevan drásticamente la viscosidad sanguínea.",
                            "El taponamiento pericárdico maligno (pulmón, mama, linfomas) cursa con hipotensión, taquicardia, ingurgitación yugular, pulso paradójico >10 mmHg y alternancia eléctrica. Confirmado por POCUS/ecocardiografía (colapso diastólico VD/sistólico AD), exige pericardiocentesis urgente guiada por ultrasonido y valoración posterior de ventana pericárdica.",
                            "Las metástasis cerebrales con edema vasogénico sintomático (cefalea matutina, vómito, focalización o deterioro de alerta) se manejan con elevación cefálica a 30°, dexametasona IV inmediata (bolo 10 mg seguido de 4 mg c/6 h; evitar en metástasis asintomáticas), terapia hiperosmolar si herniación inminente y manejo neuroquirúrgico o radiocirugía.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-urgencias-onco-vih",
                            "Síntesis visual de emergencias oncológicas adicionales: leucostasis, hipercalcemia maligna, taponamiento y edema cerebral metastásico.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz de respuesta de la primera hora en urgencias oncológicas",
                    "columnas": ["Urgencia oncológica", "Criterio / bandera clínica pivote", "Acción prioritaria inmediata (<60 min) y trampa a evitar"],
                    "filas": [
                        ["Neutropenia febril", "T >=38.3 °C (o >=38.0 x 1 h) + RAN <500", "Cefepime / pip-tazo / meropenem IV <60 min; SIN tacto rectal ni vancomicina rutinaria"],
                        ["Síndrome de lisis tumoral", "Cairo-Bishop: ↑Úrico, ↑K+, ↑P, ↓Ca2+ (+/- LRA)", "Hidratación IV + rasburicasa (descartar G6PD!); NO bicarbonato ni Ca2+ si asintomático"],
                        ["Compresión medular", "Dolor dorsal nuevo + debilidad/nivel sensitivo/esfínteres", "Dexametasona 10 mg IV inmediata + RM columna COMPLETA urgente"],
                        ["Síndrome de VCS", "Edema facial/esclavina, ingurgitación yugular, Pemberton", "Biopsia antes de RT/esteroides; si Yu grado 4 (estridor/coma) -> stent VCS urgente"],
                        ["Hipercalcemia maligna", "Ca corregido >12–14 mg/dL, deshidratación, confusión", "NaCl 0.9 % vigoroso -> calcitonina -> zoledrónico (o denosumab si TFG <30)"],
                        ["Leucostasis (LMA)", "Blastos >50–100k + disnea/hipoxemia o confusión", "Hidratación + hidroxiurea/QT (+/- leucaféresis); EVITAR transfundir eritrocitos"],
                    ],
                },
                "banderas_rojas": [
                    "Demorar más de 60 minutos la primera dosis de antibiótico antipseudomónico IV en neutropenia febril esperando resultados de radiografías, cultivos o biometría diferencial.",
                    "Administrar rasburicasa sin descartar deficiencia de G6PD, o infundir gluconato de calcio en hipocalcemia asintomática del síndrome de lisis tumoral.",
                    "Solicitar únicamente resonancia magnética del segmento doloroso (en lugar de columna completa) o diferir la dexametasona IV hasta obtener la imagen en sospecha de compresión medular maligna.",
                    "Iniciar radioterapia empírica o esteroides en un síndrome de vena cava superior estable (grados 1–3 de Yu) antes de obtener biopsia diagnóstica, borrando un posible linfoma curable.",
                    "Administrar ácido zoledrónico en hipercalcemia maligna con TFG <30 mL/min o prescribir furosemida en bolo antes de haber rehidratado al paciente con solución salina isotónica.",
                ],
                "perlas": [
                    "En neutropenia febril el tacto rectal está proscrito; la monoterapia antipseudomónica (cefepime, piperacilina-tazobactam o meropenem) dentro de los primeros 60 minutos es la intervención que salva vidas.",
                    "El alopurinol previene la formación de nuevo ácido úrico, pero solo la rasburicasa destruye el ácido úrico ya formado en un síndrome de lisis tumoral establecido o de alto riesgo.",
                    "La capacidad de caminar al momento de diagnosticar una compresión medular maligna determina el pronóstico funcional: trata el dolor dorsal oncológico antes de que aparezca debilidad.",
                    "En el síndrome de vena cava superior grado 4 de Yu (estridor, edema cerebral o choque), el stent endovascular descomprime en horas sin impedir la biopsia definitiva.",
                    "Si un paciente con LMA e hiperleucocitosis tiene PaO2 muy baja en gasometría pero oximetría de pulso normal y sin disnea, sospecha hipoxemia espuria por consumo leucocitario in vitro.",
                    "En hipercalcemia maligna por linfomas mediada por calcitriol los corticosteroides son particularmente efectivos, mientras que en falla renal con TFG <30 mL/min denosumab reemplaza al ácido zoledrónico.",
                ],
            },
            "guion": {
                "entrada": "Las urgencias oncológicas ponen a prueba la velocidad y la precisión clínica del R2 de Medicina Interna. En esta cuarta lección recorreremos paso a paso qué hacer —y qué errores fatales evitar— en la primera hora de la neutropenia febril, el síndrome de lisis tumoral, la compresión medular maligna, el síndrome de vena cava superior, la hipercalcemia maligna y la leucostasis.",
                "puentes": [
                    "Comencemos por la neutropenia febril: criterios diagnósticos, antibiótico antipseudomónico en menos de sesenta minutos, indicaciones estrictas de vancomicina y manejo de la fiebre persistente.",
                    "Pasemos ahora al síndrome de lisis tumoral, revisando los criterios de Cairo-Bishop, cuándo elegir rasburicasa sobre alopurinol y por qué el bicarbonato y el calcio rutinario dañan al paciente.",
                    "Abordemos después la compresión medular maligna, donde la dexametasona inmediata y la resonancia de columna completa definen si el paciente volverá a caminar.",
                    "Revisemos el síndrome de vena cava superior bajo el paradigma moderno de Yu: cuándo priorizar la biopsia diagnóstica y cuándo rescatar la vía aérea con un stent endovascular.",
                    "Entremos luego a la hipercalcemia maligna, articulando la expansión salina, la calcitonina rápida y la elección entre ácido zoledrónico, denosumab y corticosteroides.",
                    "Cerraremos repasando la leucostasis en leucemia mieloide aguda, el taponamiento pericárdico maligno y el manejo inicial del edema cerebral metastásico.",
                ],
                "cierre": "Cada minuto cuenta en urgencias oncológicas: antibiótico en la primera hora en neutropenia febril, hidratación y rasburicasa en lisis tumoral de alto riesgo, dexametasona y RM completa en compresión medular, biopsia antes de radioterapia en SVCS estable y denosumab cuando la hipercalcemia cursa con falla renal severa.",
            },
            "guias": [
                {"nombre": "Taplitz RA et al. — Outpatient Management of Fever and Neutropenia in Adults Treated for Malignancy: ASCO/IDSA Clinical Practice Guideline Update (J Clin Oncol 2018)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29461916/"},
                {"nombre": "El-Hajj Fuleihan G et al. — Treatment of Hypercalcemia of Malignancy in Adults: An Endocrine Society Clinical Practice Guideline (J Clin Endocrinol Metab 2023)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/36545746/"},
                {"nombre": "Patchell RA et al. — Direct Decompressive Surgical Resection in the Treatment of Spinal Cord Compression Caused by Metastatic Cancer (Lancet 2005)", "anio": 2005, "url": "https://pubmed.ncbi.nlm.nih.gov/16112300/"},
                {"nombre": "NCCN Clinical Practice Guidelines in Oncology — Prevention and Treatment of Cancer-Related Infections & Oncologic Emergencies", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_3"},
            ],
            "tarjetas": [
                card("¿Cómo se define la neutropenia febril según las guías IDSA/NCCN?", "Temperatura oral única >=38.3 °C (o >=38.0 °C sostenida >=1 hora) más recuento absoluto de neutrófilos <500/µL (o <1,000 con caída esperada <500 en 48 h)."),
                card("¿Qué tres antibióticos IV en monoterapia son primera línea en neutropenia febril y en qué plazo deben administrarse?", "Cefepime, piperacilina-tazobactam o meropenem dentro de los primeros 60 minutos desde el triage (tras tomar 2 pares de hemocultivos)."),
                card("¿Cuáles son las indicaciones específicas para añadir vancomicina empírica en neutropenia febril?", "Choque/inestabilidad hemodinámica, infección sospechada de catéter, piel/tejidos blandos, neumonía, mucositis grave tras profilaxis con quinolona o colonización/historia de SARM."),
                card("¿Qué cuatro alteraciones componen el criterio de laboratorio de Cairo-Bishop del síndrome de lisis tumoral?", "Ácido úrico >=8 mg/dL, potasio >=6.0 mEq/L, fósforo >=4.5 mg/dL y calcio <=7.0 mg/dL (o cambio >=25 % respecto al basal; se requieren >=2 entre día -3 y +7)."),
                card("¿Cuál es la diferencia mecanística entre alopurinol y rasburicasa en el síndrome de lisis tumoral y qué deficiencia contraindica rasburicasa?", "Alopurinol inhibe la síntesis de nuevo ácido úrico; rasburicasa degrada el urato ya formado a alantoína. La rasburicasa está contraindicada en deficiencia de G6PD (riesgo de hemólisis/metahemoglobinemia)."),
                card("¿Por qué está contraindicado administrar calcio IV en la hipocalcemia asintomática del síndrome de lisis tumoral?", "Porque el exceso de fósforo circulante precipita fosfato cálcico en los túbulos renales y tejidos blandos, agravando la lesión renal aguda."),
                card("¿Cuál es el estudio de imagen obligatorio y el fármaco inmediato ante sospecha de compresión medular maligna?", "Dexametasona IV inmediata (bolo 10 mg seguido de 4 mg c/6 h) antes incluso de la imagen, más resonancia magnética contrastada de columna COMPLETA urgente."),
                card("¿Cuándo se prefiere cirugía descompresiva seguida de radioterapia frente a radioterapia sola en compresión medular maligna?", "En metástasis de tumor sólido con compresión de un solo nivel, inestabilidad espinal y expectativa de vida >3 meses (ensayo Patchell); los tumores radiosensibles (linfoma/mieloma) van a RT."),
                card("¿En qué situación del síndrome de vena cava superior está indicado colocar un stent endovascular de emergencia antes de completar la histología?", "En compromiso vital inmediato grado 4 de Yu: estridor/edema laríngeo, alteración del estado de conciencia por edema cerebral o inestabilidad hemodinámica."),
                card("¿Por qué se evita administrar radioterapia o esteroides empíricos antes de la biopsia en un SVCS estable (grados 1–3 de Yu)?", "Porque pueden destruir rápidamente la arquitectura histológica de un linfoma subyacente e impedir un diagnóstico y tratamiento curativo correctos."),
                card("¿Cuál es la secuencia terapéutica de urgencia en hipercalcemia maligna severa y qué antirresortivo se prefiere si TFG <30 mL/min?", "1) Hidratación vigorosa con NaCl 0.9 %, 2) calcitonina SC/IM por 48 h para efecto rápido, 3) ácido zoledrónico IV; si TFG <30 mL/min se prefiere denosumab SC (sin nefrotoxicidad)."),
                card("¿Por qué debe evitarse transfundir concentrados eritrocitarios de rutina en un paciente con LMA e hiperleucocitosis con leucostasis?", "Porque aumentar el hematocrito dispara bruscamente la viscosidad sanguínea y agrava la obstrucción microvascular pulmonar y cerebral."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 58 años que recibió quimioterapia por cáncer de mama hace 11 días acude a urgencias con temperatura de 38.7 °C, PA 112/70 mmHg, FC 104 lpm, sin focos en piel, catéter ni pulmones y RAN de 190/µL. Tras tomar dos pares de hemocultivos, ¿cuál es el esquema antimicrobiano inicial más apropiado dentro de la primera hora?",
                    [
                        "Cefepime 2 g IV cada 8 horas (o piperacilina-tazobactam 4.5 g IV c/6 h) en monoterapia antipseudomónica",
                        "Ceftriaxona 1 g IV cada 24 horas más metronidazol",
                        "Cefepime más vancomicina más voriconazol desde la primera hora en todos los casos",
                        "Esperar 6 horas a los resultados de procalcitonina y radiografía antes de indicar antibiótico",
                    ],
                    0,
                    "Sin choque, infección de catéter, piel, neumonía ni SARM, la monoterapia IV antipseudomónica (cefepime, piperacilina-tazobactam o meropenem) en <60 minutos es el estándar IDSA/NCCN.",
                ),
                preg(
                    "Un varón de 49 años en inducción por LMA permanece con fiebre de 38.5 °C al sexto día de cefepime empírico con RAN de 40/µL, hemocultivos negativos y sin foco bacteriano claro. ¿Cuál es el siguiente paso diagnóstico y terapéutico prioritario?",
                    [
                        "Suspender cefepime y dar solo paracetamol porque los hemocultivos son negativos",
                        "Solicitar TC de tórax de alta resolución y galactomanano sérico, e iniciar cobertura antifúngica empírica (equinocandina, voriconazol o anfotericina B liposomal)",
                        "Realizar tacto rectal para buscar absceso perianal oculto",
                        "Cambiar a amoxicilina-clavulanato oral",
                    ],
                    1,
                    "Fiebre persistente >4–7 días en neutropenia profunda de alto riesgo obliga a buscar infección fúngica invasiva (TC tórax + galactomanano) e iniciar terapia antifúngica empírica.",
                ),
                preg(
                    "Un paciente con LLA hiperleucocitaria desarrolla SLT clínico 36 horas tras iniciar esteroides: ácido úrico 15.1 mg/dL, potasio 6.2 mEq/L, fósforo 8.0 mg/dL, calcio 6.6 mg/dL (sin tetania y QTc normal) y creatinina 2.4 mg/dL. Se administra hidratación IV, medidas antihiperkalémicas y se planea rasburicasa. ¿Qué antecedente o prueba es crítico verificar antes de infundir rasburicasa?",
                    [
                        "Descartar deficiencia de glucosa-6-fosfato deshidrogenasa (G6PD) por riesgo de hemólisis intravascular aguda y metahemoglobinemia",
                        "Medir niveles basales de factor VIII",
                        "Confirmar positividad de HLA-B*5701",
                        "Asegurar alcalinización urinaria con pH >7.5 mediante bicarbonato IV",
                    ],
                    0,
                    "La rasburicasa genera peróxido de hidrógeno al convertir ácido úrico en alantoína, provocando crisis hemolítica grave y metahemoglobinemia en pacientes con déficit de G6PD.",
                ),
                preg(
                    "Un hombre de 67 años con carcinoma prostático metastásico óseo consulta por dolor dorsal torácico de 3 semanas que empeora al acostarse, debilidad progresiva en ambas piernas desde ayer e incapacidad para orinar desde hace 6 horas. La RM podrá realizarse en 4 horas. ¿Cuál es la intervención inmediata obligatoria en urgencias?",
                    [
                        "Esperar el reporte oficial de la RM antes de administrar cualquier fármaco",
                        "Administrar dexametasona IV de inmediato (bolo 10 mg IV seguido de 4 mg c/6 h), colocar sonda vesical y solicitar RM contrastada de columna COMPLETA urgente",
                        "Solicitar únicamente radiografía simple de columna torácica y analgésicos orales",
                        "Iniciar enoxaparina terapéutica y diferir la RM para consulta externa",
                    ],
                    1,
                    "Ante alta sospecha de compresión medular con déficit neurológico, la dexametasona IV inmediata y la RM de columna completa urgente (buscando niveles múltiples) son obligatorias.",
                ),
                preg(
                    "Un varón de 59 años fumador intenso consulta por edema facial y de cuello de 2 semanas, venas dilatadas en tórax anterior y disnea leve en decúbito, pero habla frases completas, SpO2 95 %, sin estridor ni confusión (grado 2 de Yu). La TC contrastada muestra masa mediastinal derecha de 7 cm comprimiendo la vena cava superior, sin diagnóstico previo de cáncer. ¿Cuál es la conducta más adecuada?",
                    [
                        "Administrar radioterapia mediastinal de emergencia hoy mismo sin biopsia",
                        "Iniciar dexametasona 40 mg/día durante 7 días antes de consultar oncología",
                        "Mantener medidas de soporte (cabecera elevada) y obtener urgentemente diagnóstico histológico mediante biopsia guiada o broncoscopía/EBUS antes de iniciar tratamiento definitivo",
                        "Indicar trombólisis sistémica con alteplasa",
                    ],
                    2,
                    "En SVCS hemodinámica y respiratoriamente estable (grados 1–3 de Yu), obtener diagnóstico histológico antes de RT o esteroides es indispensable para no enmascarar un linfoma o tumor quimiosensible.",
                ),
                preg(
                    "En contraste con el caso anterior, un paciente con cáncer pulmonar conocido y síndrome de vena cava superior llega a urgencias con edema facial extremo, estridor inspiratorio progresivo y desaturación a 86 % (grado 4 de Yu). ¿Qué procedimiento logra el alivio más rápido de la obstrucción?",
                    [
                        "Furosemida oral y observación 72 horas",
                        "Quimioterapia oral diferida en consulta externa",
                        "Anticoagulación profiláctica con heparina subcutánea",
                        "Colocación endovascular urgente de stent en vena cava superior",
                    ],
                    3,
                    "En obstrucción amenazante de la vida (grado 4 de Yu: estridor o edema cerebral), el stent endovascular descomprime la VCS en horas con alivio rápido de los síntomas.",
                ),
                preg(
                    "Una mujer de 64 años con linfoma difuso de células B grandes desarrolla hipercalcemia de 13.8 mg/dL (corregido 14.4 mg/dL) con PTH suprimida, PTHrP normal y 1,25-dihidroxivitamina D (calcitriol) muy elevada. Además de hidratación con NaCl 0.9 %, ¿qué fármaco ataca directamente el mecanismo fisiopatológico de esta hipercalcemia?",
                    [
                        "Vitamina D3 50,000 UI semanales",
                        "Corticosteroides sistémicos (prednisona o hidrocortisona), que inhiben la enzima 1-alfa-hidroxilasa y la absorción intestinal de calcio",
                        "Tiazidas orales para forzar calciuresis",
                        "Furosemida en bolo previo a hidratación",
                    ],
                    1,
                    "La hipercalcemia mediada por calcitriol en linfomas (y granulomatosis) responde de manera sobresaliente a corticosteroides, que bloquean la conversión extrarrenal a calcitriol activo.",
                ),
                preg(
                    "Un varón de 53 años ingresa con diagnóstico reciente de LMA y leucocitos de 145,000/µL (92 % mieloblastos), Hb 7.8 g/dL, disnea con SpO2 87 % y confusión aguda por leucostasis. ¿Cuál de las siguientes órdenes es INCORRECTA y potencialmente perjudicial?",
                    [
                        "Iniciar hidratación IV vigorosa y profilaxis de síndrome de lisis tumoral",
                        "Iniciar citorreducción inmediata con hidroxiurea en dosis altas o quimioterapia (y evaluar leucaféresis)",
                        "Transfundir de inmediato 2 concentrados eritrocitarios para elevar la hemoglobina a 10 g/dL",
                        "Monitorizar electrolitos, ácido úrico y coagulación cada 4–6 horas",
                    ],
                    2,
                    "Con Hb 7.8 g/dL y leucostasis activa, transfundir concentrados eritrocitarios incrementa drásticamente la viscosidad sanguínea y empeora la hipoxemia cerebral y pulmonar.",
                ),
            ],
            "caso": {
                "titulo": "Doble guardia oncológica: neutropenia febril y compresión medular maligna",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 2:00 am recibes en urgencias a un varón de 63 años con cáncer de pulmón de células no pequeñas metastásico que recibió quimioterapia hace 10 días. Ingresa por fiebre de 38.9 °C, escalofríos, PA 94/58 mmHg, FC 118 lpm y un catéter venoso puerto subcutáneo con eritema y secreción purulenta en el sitio de punción; la BH rápida reporta leucocitos 450/µL con RAN de 110/µL. ¿Cuál es tu acción inmediata dentro de los primeros 60 minutos?",
                        "opciones": [
                            {"t": "Tomar 2 pares de hemocultivos (periférico y del puerto), iniciar reanimación con cristaloides y administrar en <60 min meropenem (o cefepime/pip-tazo) MÁS vancomicina IV por inestabilidad hemodinámica e infección clínica del catéter", "ok": True, "ir": "n2", "fb": "Ejecución impecable: cumples el plazo <60 min con cobertura antipseudomónica y agregas vancomicina por dos indicaciones precisas de IDSA (hipotensión e infección de catéter)."},
                            {"t": "Realizar tacto rectal completo, esperar 4 horas a la radiografía y prescribir únicamente levofloxacino oral", "ok": False, "ir": "n1", "fb": "Triple error grave: el tacto rectal está prohibido en neutropenia, retrasar el antibiótico dispara la mortalidad y el cuadro es de alto riesgo (choque séptico)."},
                            {"t": "Administrar únicamente vancomicina en monoterapia porque el foco visible está en la piel del catéter", "ok": False, "ir": "n1", "fb": "Peligroso: omitir cobertura antipseudomónica en neutropenia febril expone a muerte fulminante por bacteriemia por Gram negativos como Pseudomonas aeruginosa."},
                        ],
                    },
                    "n2": {
                        "texto": "El paciente se estabiliza hemodinámicamente tras líquidos y antibióticos y pasa a piso de Medicina Interna. Al interrogatorio dirigido en la mañana refiere que desde hace 2 semanas padece dolor dorsal intenso en T6 que empeora cada noche al acostarse, y hoy nota adormecimiento debajo del ombligo con dificultad franca para despegar las piernas de la cama (fuerza 3/5 bilateral) e incapacidad para orinar (globo vesical de 700 mL). ¿Cuál es tu orden inmediata?",
                        "opciones": [
                            {"t": "Administrar de inmediato dexametasona 10 mg IV en bolo (seguida de 4 mg c/6 h), colocar sonda vesical y gestionar resonancia magnética contrastada urgente de columna COMPLETA", "ok": True, "ir": "n3", "fb": "Respuesta salvadora de la función neurológica: la dexametasona IV inmediata y la RM de columna completa (por riesgo de 30 % de lesiones sincrónicas) son el estándar."},
                            {"t": "Solicitar radiografía simple de columna torácica y esperar 48 horas a que pase la neutropenia antes de dar esteroides", "ok": False, "ir": "n2", "fb": "Error irreversible: cada hora de compresión medular activa sin esteroides ni descompresión consolida la paraplejía permanente."},
                            {"t": "Pedir RM únicamente de columna lumbar (por el globo vesical) sin administrar dexametasona hasta tener el reporte", "ok": False, "ir": "n2", "fb": "Doble error: el nivel sensitivo umbilical apunta a T10 o superior (dolor en T6) y siempre debe estudiarse la columna completa sin retrasar el esteroide."},
                        ],
                    },
                    "n3": {
                        "texto": "La RM completa revela una metástasis vertebral única en T6 con masa epidural que comprime severamente la médula espinal y genera inestabilidad ósea, sin otros niveles afectados; el paciente aún conserva fuerza 3/5, tiene expectativa de vida estimada >6 meses y ya se controla su infección. ¿Qué modalidad terapéutica definitiva ofrece la mayor probabilidad de recuperar la marcha?",
                        "opciones": [
                            {"t": "Valoración inmediata por Neurocirugía y Radiooncología para cirugía descompresiva circunferencial seguida de radioterapia posoperatoria (estrategia Patchell)", "ok": True, "ir": "fin", "fb": "Óptimo: en compresión única por tumor sólido relativamente radiorresistente con inestabilidad y pronóstico >3 meses, cirugía + RT supera claramente a la RT sola."},
                            {"t": "Mantener únicamente dexametasona oral durante 3 meses sin cirugía ni radioterapia", "ok": False, "ir": "n3", "fb": "Insuficiente: los esteroides solo reducen edema de forma transitoria y no eliminan la compresión mecánica tumoral."},
                            {"t": "Descartar toda intervención descompresiva porque ya tiene debilidad 3/5", "ok": False, "ir": "n3", "fb": "Falso: aún conserva función motora parcial y el rescate quirúrgico temprano ofrece altas probabilidades de volver a deambular."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Guardia oncológica magistral. Salvaste la vida del paciente controlando su neutropenia febril séptica en la primera hora y preservaste su capacidad de caminar mediante dexametasona inmediata, RM completa y descompresión quirúrgica oportuna.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: VIH/SIDA avanzado e infecciones oportunistas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b6-vih-infecciones-oportunistas",
            "titulo": "VIH/SIDA avanzado e infecciones oportunistas",
            "anio": "R2",
            "bloque": 6,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Evaluación del VIH avanzado, TAR basada en inhibidores de integrasa, profilaxis por CD4, PJP, toxoplasmosis, criptococosis, CMV, micobacterias y SIRI",
            "minutos": 18,
            "preguntaInicial": "Ingresa un varón de 33 años con diagnóstico nuevo de VIH, CD4 de 28 células/µL, cefalea holocraneana progresiva de 2 semanas, diplopía por parálisis del VI par y fiebre leve; la punción lumbar revela presión de apertura de 38 cmH2O, tinta china positiva y antígeno criptocócico positivo en LCR: ¿qué esquema antifúngico de inducción eliges, cómo manejas la hipertensión intracraneal y por qué debes DIFERIR el inicio de la terapia antirretroviral en este escenario?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Pese al acceso universal a terapia antirretroviral gratuita en México mediante CENSIDA y los centros CAPASITS/SAIH, una proporción importante de pacientes ingresa a los pisos de Medicina Interna con enfermedad avanzada por VIH (CD4 <200 células/µL) e infecciones oportunistas graves. Dominar los umbrales inmunológicos de cada patógeno, prescribir los esquemas antirretrovirales modernos de primera línea, aplicar la regla de corticosteroides adyuvantes en neumocistosis hipoxémica y respetar las ventanas seguras de inicio de TAR sin precipitar un SIRI intracraneal mortal define la supervivencia y la calidad de vida del paciente.",
                "secciones": [
                    {
                        "titulo": "Evaluación del VIH avanzado, terapia antirretroviral moderna y profilaxis por CD4",
                        "rotulos": [
                            "Definición de enfermedad avanzada y evaluación basal",
                            "Esquemas TAR de primera línea basados en INSTI",
                            "Concepto Indetectable = Intransmisible (I=I)",
                            "Umbrales de CD4 para profilaxis primaria",
                        ],
                        "puntos": [
                            "La OMS define la enfermedad avanzada por VIH por un conteo de linfocitos T CD4 <200 células/µL o estadio clínico 3–4, concentrando la mayor mortalidad temprana por tuberculosis, criptococosis y neumocistosis. La evaluación basal obligatoria incluye carga viral de ARN-VIH, CD4, biometría hemática, función renal y hepática, serologías de hepatitis B (HBsAg, anti-HBc, anti-HBs —crucial porque TDF/TAF + FTC/3TC tratan ambos virus y nunca deben suspenderse bruscamente—), hepatitis C, sífilis, tamizaje de tuberculosis (síntomas, Rx tórax, IGRA/PPD) y antígeno criptocócico (CrAg) sérico reflejo en todo paciente con CD4 <100–200/µL.",
                            "La terapia antirretroviral (TAR) está indicada en TODA persona que vive con VIH sin importar la cifra de CD4, iniciándose idealmente el mismo día o dentro de los primeros 7 días salvo excepciones infecciosas del SNC. Los esquemas preferidos de primera línea en guías DHHS, OMS y CENSIDA México son regímenes de tableta única basados en inhibidores de integrasa (INSTI) de segunda generación y alta barrera genética: bictegravir/emtricitabina/TAF (BIC/FTC/TAF) o dolutegravir más tenofovir (TDF o TAF) y emtricitabina o lamivudina (o DTG/3TC si sin VHB y CV <500,000 copias/mL).",
                            "Al elegir análogos nucleósidos recuerda la seguridad órgano-específica: tenofovir disoproxilo fumarato (TDF) puede causar tubulopatía proximal (síndrome de Fanconi) y pérdida de densidad mineral ósea (evitar si TFG <60 mL/min u osteoporosis), mientras tenofovir alafenamida (TAF) ofrece seguridad renal y ósea superior; abacavir exige siempre prueba negativa de HLA-B*5701 por riesgo de hipersensibilidad fatal. Lograr carga viral indetectable (<200 copias/mL) sustenta el principio científico Indetectable = Intransmisible (I=I), eliminando la transmisión sexual.",
                            "La profilaxis primaria contra infecciones oportunistas sigue umbrales inmunológicos estrictos: con CD4 <200 células/µL (o candidiasis orofaríngea) se prescribe trimetoprim-sulfametoxazol (TMP-SMX diario o 3 veces/semana) contra Pneumocystis jirovecii, el cual protege simultáneamente contra toxoplasmosis cuando los CD4 son <100/µL con IgG anti-Toxoplasma positiva (alternativas: dapsona +/- pirimetamina o atovacuona). Un cambio fundamental de las guías actuales es que con CD4 <50/µL YA NO se indica profilaxis primaria rutinaria contra MAC siempre que el paciente inicie TAR de inmediato.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b6-svg-vih-oportunistas",
                            "Mapa clínico del VIH avanzado: esquemas TAR de primera línea, umbrales de CD4, tratamiento de oportunistas y ventana de inicio de TAR.",
                        ),
                    },
                    {
                        "titulo": "Neumonía por Pneumocystis jirovecii (PJP): diagnóstico, TMP-SMX y esteroides adyuvantes",
                        "rotulos": [
                            "Presentación clínica, LDH y patrón radiológico",
                            "Diagnóstico microbiológico y beta-D-glucano",
                            "TMP-SMX de primera línea y alternativas seguras",
                            "Criterios obligatorios de corticosteroides adyuvantes",
                        ],
                        "puntos": [
                            "La neumonía por Pneumocystis jirovecii (PJP) aparece en pacientes con CD4 <200 células/µL sin profilaxis y cursa de forma subaguda (2 a 4 semanas) con disnea progresiva de esfuerzos, tos seca, fiebre e hipoxemia marcada —con caída brusca de la saturación al caminar— que contrasta con una auscultación pulmonar sorprendentemente limpia. Eleva característicamente la LDH sérica y la TC de tórax muestra infiltrados bilaterales simétricos en vidrio despulido, neumatoceles (quistes) y alto riesgo de neumotórax espontáneo.",
                            "El diagnóstico confirmatorio emplea esputo inducido o lavado broncoalveolar mediante inmunofluorescencia directa, PCR específica o tinción de plata metenamina de Grocott; el biomarcador sérico 1,3-beta-D-glucano aporta >90 % de sensibilidad como apoyo no invasivo. Nunca demores el tratamiento empírico esperando la broncoscopía ante un cuadro clínico-radiológico típico, porque los quistes permanecen detectables durante varios días tras iniciar terapia.",
                            "El tratamiento de elección para PJP de cualquier gravedad es trimetoprim-sulfametoxazol (15–20 mg/kg/día del componente trimetoprim divididos en 3–4 dosis durante 21 días; vía IV en casos moderados-graves), vigilando hiperkalemia, elevación falsa de creatinina por inhibición tubular, mielosupresión y exantema farmacológico. Ante alergia o intolerancia grave se utilizan primaquina más clindamicina (descartar deficiencia de G6PD), pentamidina IV (vigilar hipoglucemia, pancreatitis y QTc) o atovacuona en cuadros leves.",
                            "Cuando la gasometría basal al aire ambiente demuestra PaO2 <70 mmHg o gradiente alvéolo-arterial (A-a) >=35 mmHg es OBLIGATORIO añadir corticosteroides sistémicos adyuvantes (prednisona 40 mg c/12 h × 5 días -> 40 mg/día × 5 días -> 20 mg/día × 11 días, o metilprednisolona IV equivalente) idealmente junto con o dentro de las primeras 72 horas del TMP-SMX, lo que disminuye significativamente la intubación y la mortalidad.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-urgencias-onco-vih",
                            "Algoritmo clínico de infecciones oportunistas pulmonares y del SNC en VIH avanzado: PJP, toxoplasmosis y meningitis criptocócica.",
                        ),
                        "ejercicio": {
                            "pregunta": "Varón de 37 años con VIH (CD4 52/µL), tos seca, disnea, LDH 620 U/L, vidrio despulido bilateral y gasometría basal al aire ambiente con PaO2 58 mmHg y gradiente A-a 48 mmHg. ¿Cuál es el esquema completo?",
                            "respuesta": "TMP-SMX IV 15–20 mg/kg/día de TMP en 3–4 dosis × 21 días MÁS prednisona adyuvante obligatoria (40 mg c/12 h × 5 d -> 40 mg/d × 5 d -> 20 mg/d × 11 d, o metilprednisolona IV) por cumplir PaO2 <70 mmHg y A-a >=35 mmHg.",
                        },
                    },
                    {
                        "titulo": "Toxoplasmosis cerebral y diagnóstico diferencial de lesiones ocupantes en SNC",
                        "rotulos": [
                            "Riesgo por CD4 <100 y neuroimagen característica",
                            "Esquemas terapéuticos de inducción y rescate",
                            "Prueba terapéutica a 14 días vs linfoma primario de SNC",
                            "Diagnóstico diferencial: LMP y tuberculomas",
                        ],
                        "puntos": [
                            "La toxoplasmosis cerebral es la causa más común de lesiones ocupantes en VIH avanzado, casi exclusiva con CD4 <100/µL e IgG anti-Toxoplasma positiva (IgG negativa la vuelve muy improbable). Cursa con cefalea subaguda, fiebre, confusión, crisis convulsivas y déficits neurológicos focales.",
                            "La resonancia magnética contrastada revela múltiples lesiones con realce en anillo, edema perilesional y predilección por ganglios basales y unión córtico-subcortical (signo de la diana excéntrica). Reserva corticosteroides solo para efecto de masa grave con riesgo de herniación, pues pueden encoger transitoriamente un linfoma del SNC.",
                            "Ante un cuadro típico se inicia tratamiento empírico inmediato sin biopsia: pirimetamina + sulfadiazina + ácido folínico (leucovorina contra mielotoxicidad), o TMP-SMX en dosis altas (5 mg/kg TMP c/12 h, primera línea práctica en México) durante >=6 semanas, seguido de mantenimiento hasta CD4 >200/µL por >=6 meses bajo TAR.",
                            "Más del 85–90 % mejora clínica y radiológicamente a los 10–14 días. Sin mejoría en 14 días (o lesión única periventricular con IgG negativa), sospecha linfoma primario del SNC (VEB -> PCR-VEB en LCR o biopsia estereotáxica); otros diferenciales son leucoencefalopatía multifocal progresiva (virus JC: sustancia blanca sin realce ni efecto de masa) y tuberculomas.",
                        ],
                    },
                    {
                        "titulo": "Meningitis criptocócica: CrAg, presión intracraneal y régimen AMBITION",
                        "rotulos": [
                            "Presentación subaguda y valor del antígeno criptocócico",
                            "Hipertensión intracraneal y punciones lumbares evacuadoras",
                            "Esquema de inducción moderno AMBITION y consolidación",
                            "Por qué NO usar esteroides rutinarios ni TAR inmediato",
                        ],
                        "puntos": [
                            "La meningitis por Cryptococcus neoformans afecta a pacientes con CD4 <100 células/µL con presentación subaguda a lo largo de 1 a 3 semanas: cefalea progresiva refractaria, náusea, diplopía por parálisis del VI par craneal, pérdida visual y alteración del estado de alerta, frecuentemente SIN rigidez de nuca por la escasa respuesta inflamatoria en el líquido cefalorraquídeo.",
                            "El antígeno criptocócico (CrAg) por ensayo de flujo lateral en LCR y suero ofrece sensibilidad >95 % (complementado con tinta china y cultivo). Medir la presión de apertura del LCR en decúbito lateral es OBLIGATORIO porque supera 25 cmH2O en más de la mitad de los pacientes debido a obstrucción mecánica de las vellosidades aracnoideas por cápsulas fúngicas.",
                            "Las guías OMS (2022) e IDSA prefieren el esquema AMBITION-cm: dosis única alta de anfotericina B liposomal 10 mg/kg IV (día 1) más 14 días de flucitosina (100 mg/kg/día en 4 dosis) y fluconazol (1,200 mg/día), o anfotericina B diaria más flucitosina 1–2 semanas (vigilando K+, Mg2+ y creatinina). Siguen 8 semanas de consolidación (fluconazol 400–800 mg/día) y mantenimiento (200 mg/día >=1 año hasta reconstitución inmune).",
                            "El control mecánico de la hipertensión intracraneal es tan decisivo como el antifúngico: con presión >=25 cmH2O realiza punciones lumbares evacuadoras diarias reduciendo la presión en 50 % o a <20 cmH2O (drenaje lumbar si es refractaria). Los corticosteroides rutinarios (ensayo CryptoDex), la acetazolamida y el manitol están CONTRAINDICADOS porque incrementan mortalidad y eventos adversos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 34 años con VIH (CD4 24/µL) y meningitis criptocócica confirmada por CrAg en LCR tiene presión de apertura de 39 cmH2O. Además del esquema AMBITION, ¿qué dos errores terapéuticos debes evitar?",
                            "respuesta": "1) Evitar corticosteroides rutinarios, acetazolamida o manitol para la hipertensión intracraneal (se controla con punciones lumbares evacuadoras diarias hasta presión <20 cmH2O); 2) Evitar iniciar TAR durante las primeras 2 semanas (debe diferirse 4–6 semanas por alto riesgo de SIRI intracraneal mortal).",
                        },
                        "figura": fig_svg(
                            "mi-r2-b6-svg-vih-oportunistas",
                            "Protocolo integral de meningitis criptocócica (AMBITION + control de presión de apertura) y regla de diferimiento de TAR.",
                        ),
                    },
                    {
                        "titulo": "Enfermedad por citomegalovirus (CMV), complejo Mycobacterium avium (MAC) y tuberculosis",
                        "rotulos": [
                            "Retinitis y enfermedad digestiva por CMV (CD4 <50)",
                            "MAC diseminado: sospecha y esquema combinado",
                            "Tuberculosis en VIH a cualquier nivel de CD4",
                            "Interacciones rifampicina-TAR (ajuste de dolutegravir)",
                        ],
                        "puntos": [
                            "La enfermedad por CMV ocurre con CD4 <50/µL: la retinitis (moscas volantes, pérdida visual indolora, fondo de ojo 'queso con salsa de tomate') se trata con valganciclovir oral (900 mg c/12 h × 14–21 d) o ganciclovir IV (+/- intravítreo si amenaza mácula). En esofagitis (úlceras distales grandes) o colitis sanguinolenta el diagnóstico exige biopsia con inclusiones 'ojo de búho', nunca PCR sérica aislada.",
                            "El complejo Mycobacterium avium (MAC) diseminado (CD4 <50/µL) cursa con fiebre, sudoración, pérdida ponderal, diarrea, anemia, hepatoesplenomegalia y fosfatasa alcalina muy elevada. Se confirma en hemocultivos para micobacterias o médula ósea y se trata >=12 meses (hasta CD4 >100/µL × 6 meses) con claritromicina o azitromicina MÁS etambutol.",
                            "La tuberculosis ocurre a CUALQUIER nivel de CD4: con CD4 bajos adopta patrones atípicos (infiltrados basales, adenopatías sin cavitación) o formas miliares y extrapulmonares. Además de baciloscopía y GeneXpert MTB/RIF, la prueba urinaria rápida LF-LAM aporta gran sensibilidad diagnóstica en hospitalizados con CD4 <100–200/µL.",
                            "La rifampicina (esquema HRZE) es un potente inductor metabólico que CONTRAINDICA bictegravir y reduce TAF/inhibidores de proteasoma. En coinfección TB-VIH se utiliza TDF/FTC (o 3TC) más dolutegravir DUPLICADO a 50 mg cada 12 horas durante toda la rifampicina y 2 semanas posteriores (o efavirenz).",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 40 años con VIH (CD4 64/µL) y TB pulmonar sensible bajo HRZE iniciará TAR a los 14 días. ¿Por qué evitas BIC/FTC/TAF y qué ajuste requiere dolutegravir?",
                            "respuesta": "La rifampicina desploma las concentraciones de bictegravir (coadministración contraindicada). Debe prescribirse TDF/FTC (o 3TC) más dolutegravir DUPLICADO a 50 mg cada 12 horas mientras reciba rifampicina y 2 semanas tras suspenderla.",
                        },
                    },
                    {
                        "titulo": "Momento óptimo de inicio de TAR y síndrome inflamatorio de reconstitución inmune (SIRI)",
                        "rotulos": [
                            "Regla general: inicio temprano de TAR (<=2 semanas)",
                            "Excepciones letales: criptococosis y meningitis TB",
                            "SIRI paradójico frente a SIRI desenmascarado",
                            "Manejo seguro del SIRI sin suspender la TAR",
                        ],
                        "puntos": [
                            "En la mayoría de las infecciones oportunistas activas —PJP, toxoplasmosis cerebral, CMV y MAC diseminado— iniciar la TAR tempranamente dentro de las primeras 2 semanas (ACTG A5164) disminuye significativamente la mortalidad y progresión a SIDA frente al inicio diferido.",
                            "En tuberculosis no meníngea la TAR se inicia <=2 semanas si CD4 <50/µL y en 2–8 semanas si CD4 >=50/µL. Existen DOS EXCEPCIONES CRÍTICAS DE DIFERIMIENTO en SNC: 1) meningitis criptocócica: DIFERIR TAR 4–6 semanas tras antifúngicos (el ensayo COAT mostró mayor mortalidad con inicio temprano); y 2) meningitis tuberculosa: diferir TAR 4–8 semanas con esteroides adyuvantes.",
                            "El SIRI (IRIS) es un empeoramiento inflamatorio paradójico (fiebre, crecimiento/supuración ganglionar, infiltrados pulmonares o hipertensión intracraneal) que surge 2–12 semanas tras iniciar TAR en pacientes con CD4 muy bajos y caída rápida de carga viral; puede ser paradójico (infección ya tratada) o desenmascarado (infección previamente oculta).",
                            "Tras descartar falla terapéutica, resistencia o nueva oportunista, la regla cardinal del SIRI es MANTENER la TAR y el tratamiento antimicrobiano: cuadros leves responden a AINEs o drenaje, y moderados-graves a corticosteroides sistémicos (prednisona 0.5–1 mg/kg/día en descenso), evitando siempre esteroides en SIRI por sarcoma de Kaposi.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b6-urgencias-onco-vih",
                            "Cronograma de inicio seguro de terapia antirretroviral en infecciones oportunistas y manejo del síndrome inflamatorio de reconstitución inmune (SIRI).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de infecciones oportunistas en VIH avanzado, tratamiento y ventana de inicio de TAR",
                    "columnas": ["Oportunista (umbral CD4)", "Diagnóstico pivote", "Tratamiento 1.ª línea y adyuvante", "Inicio de TAR"],
                    "filas": [
                        ["PJP (<200)", "Hipoxemia, LDH ↑, vidrio despulido, LBA/PCR", "TMP-SMX × 21 d + PREDNISONA si PaO2 <70 o A-a >=35", "Temprano (<=2 semanas)"],
                        ["Toxoplasmosis (<100)", "IgG +, múltiples anillos en ganglios basales (RM)", "Pirimetamina+sulfadiazina+folínico (o TMP-SMX) × 6 sem", "Temprano (<=2 semanas)"],
                        ["Criptococosis (<100)", "CrAg LCR/suero +, presión apertura >=25 cmH2O", "AMBITION (AnfoB lipo 10 mg/kg + 5FC + fluconazol) + PL diarias", "DIFERIR 4–6 semanas (COAT)"],
                        ["CMV (<50)", "Fondo de ojo ('queso y tomate') / biopsia digestiva", "Valganciclovir VO o ganciclovir IV (+/- intravítreo)", "Temprano (<=2 semanas)"],
                        ["MAC (<50)", "Hemocultivo micobacterias, FA ↑↑, fiebre/diarrea", "Claritromicina o azitromicina + etambutol >=12 meses", "Temprano (<=2 semanas)"],
                        ["TB pulmonar vs meníngea", "GeneXpert, baciloscopía, LF-LAM urinario", "HRZE (+ esteroides en meníngea; DTG 50 mg c/12 h con R)", "Pulmonar: <=2 sem (<50); Meníngea: 4–8 sem"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar terapia antirretroviral de inmediato (primeras 1–2 semanas) en una meningitis criptocócica o meningitis tuberculosa activa, disparando la mortalidad por SIRI intracraneal.",
                    "Omitir los corticosteroides adyuvantes en una neumocistosis (PJP) con PaO2 <70 mmHg o gradiente A-a >=35 mmHg al aire ambiente.",
                    "Realizar una punción lumbar en meningitis criptocócica sin medir la presión de apertura o prescribir esteroides rutinarios/acetazolamida en lugar de punciones lumbares evacuadoras seriadas.",
                    "Coadministrar bictegravir con rifampicina, o mantener dolutegravir a dosis única diaria (50 mg/24 h) en un paciente con coinfección TB-VIH bajo rifampicina.",
                    "Administrar corticosteroides sistémicos ante un SIRI asociado a sarcoma de Kaposi (aceleran explosivamente el crecimiento tumoral).",
                ],
                "perlas": [
                    "Todo paciente con VIH nuevo y CD4 <100–200/µL debe recibir tamizaje reflejo con antígeno criptocócico sérico (CrAg); si resulta positivo se realiza punción lumbar obligatoria para descartar meningitis silente antes de la TAR.",
                    "Con inicio inmediato de TAR ya NO se indica profilaxis primaria para MAC en CD4 <50/µL, pero sí se mantiene TMP-SMX para PJP (<200) y toxoplasmosis (<100 IgG+).",
                    "Ante lesiones cerebrales en anillo tratadas empíricamente para toxoplasmosis sin mejoría clínica ni en RM a los 14 días, piensa de inmediato en linfoma primario del SNC (VEB).",
                    "En colitis o esofagitis por CMV la PCR sanguínea no confirma ni descarta enfermedad visceral: el estándar diagnóstico es la biopsia endoscópica con inclusiones en 'ojo de búho'.",
                    "En el SIRI paradójico moderado-grave (p. ej. tuberculosis ganglionar o pulmonar), el tratamiento correcto es agregar esteroides y MANTENER tanto la TAR como los antimicrobianos.",
                    "Ante lesiones asimétricas de sustancia blanca en RM sin realce con contraste ni efecto de masa en un paciente con VIH avanzado, sospecha leucoencefalopatía multifocal progresiva por virus JC, cuyo único tratamiento efectivo es iniciar TAR.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el sexto bloque de Medicina Interna R2 con uno de los temas más relevantes de nuestros hospitales en México: el manejo experto del VIH avanzado y sus infecciones oportunistas. Hoy aprenderás a unir los umbrales de CD4 con esquemas antirretrovirales modernos, terapéutica salvadora y el momento exacto para iniciar la TAR sin desencadenar un SIRI mortal.",
                "puentes": [
                    "Empecemos por la evaluación integral del VIH avanzado, los esquemas antirretrovirales de primera línea con inhibidores de integrasa y los umbrales vigentes de profilaxis primaria.",
                    "Pasemos ahora a la neumonía por Pneumocystis jirovecii, fijando las dosis de trimetoprim-sulfametoxazol y la regla salvadora de corticosteroides adyuvantes.",
                    "Abordemos después la toxoplasmosis cerebral y cómo usar la reevaluación a catorce días para diferenciarla del linfoma primario del sistema nervioso central.",
                    "Revisemos la meningitis criptocócica bajo el régimen moderno AMBITION y por qué medir y evacuar la presión intracraneal salva tantas vidas como los antifúngicos.",
                    "Continuemos con las enfermedades por citomegalovirus, el complejo Mycobacterium avium y la coinfección por tuberculosis con sus interacciones críticas con rifampicina.",
                    "Cerraremos integrando el calendario exacto para iniciar terapia antirretroviral en cada oportunista y el reconocimiento y manejo seguro del síndrome inflamatorio de reconstitución inmune.",
                ],
                "cierre": "Llévate estas reglas grabadas en la memoria: esteroides obligatorios en PJP con PaO2 menor a 70, punciones lumbares evacuadoras y TAR diferida cuatro a seis semanas en meningitis criptocócica, dolutegravir cada doce horas cuando haya rifampicina y continuar siempre la TAR durante un SIRI.",
            },
            "guias": [
                {"nombre": "NIH / CDC / HIVMA-IDSA — Guidelines for the Prevention and Treatment of Opportunistic Infections in Adults and Adolescents With HIV", "anio": 2024, "url": "https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-opportunistic-infections/whats-new"},
                {"nombre": "DHHS Panel on Antiretroviral Guidelines for Adults and Adolescents — Guidelines for the Use of Antiretroviral Agents in Adults and Adolescents With HIV", "anio": 2024, "url": "https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-arv/whats-new"},
                {"nombre": "World Health Organization — Guidelines for Diagnosing, Preventing and Managing Cryptococcal Disease Among Adults, Adolescents and Children Living with HIV (AMBITION update)", "anio": 2022, "url": "https://www.who.int/publications/i/item/9789240052178"},
                {"nombre": "CENSIDA / Secretaría de Salud México — Guía de Manejo Antirretroviral de las Personas con VIH", "anio": 2024, "url": "https://www.gob.mx/censida"},
            ],
            "tarjetas": [
                card("¿Qué dos esquemas antirretrovirales basados en inhibidores de integrasa son primera línea preferida para VIH en guías DHHS y CENSIDA?", "Bictegravir/emtricitabina/TAF (BIC/FTC/TAF) o dolutegravir más TDF o TAF + emtricitabina/lamivudina (o DTG/3TC si sin VHB y CV <500,000)."),
                card("¿A qué umbrales de CD4 se indica profilaxis primaria con TMP-SMX y qué cambió respecto a la profilaxis primaria para MAC?", "TMP-SMX con CD4 <200/µL (PJP) y <100/µL con IgG+ (toxoplasmosis); ya NO se recomienda profilaxis primaria rutinaria contra MAC en CD4 <50/µL si se inicia TAR inmediatamente."),
                card("¿Qué dos criterios gasométricos obligan a agregar prednisona adyuvante al tratamiento de la neumonía por Pneumocystis jirovecii (PJP)?", "PaO2 <70 mmHg al aire ambiente o gradiente alvéolo-arterial (A-a) >=35 mmHg (esquema de 21 días en descenso)."),
                card("¿Qué hallazgo en la reevaluación a 14 días de una toxoplasmosis cerebral tratada empíricamente obliga a sospechar linfoma primario del SNC?", "Ausencia de mejoría clínica o falta de reducción del tamaño/edema de las lesiones en la RM de control a las 2 semanas (estudiar PCR de VEB en LCR o biopsia estereotáxica)."),
                card("¿Cuál es el esquema de inducción preferido por la OMS (ensayo AMBITION) para meningitis criptocócica?", "Dosis única de anfotericina B liposomal 10 mg/kg IV (día 1) más 14 días de flucitosina 100 mg/kg/día y fluconazol 1,200 mg/día, seguido de consolidación y mantenimiento con fluconazol."),
                card("¿Cómo se maneja la hipertensión intracraneal (presión de apertura >=25 cmH2O) en meningitis criptocócica y qué fármacos se evitan?", "Punciones lumbares evacuadoras diarias para reducir la presión 50 % o a <20 cmH2O; evitar corticosteroides rutinarios, acetazolamida y manitol."),
                card("¿Cuál es el momento óptimo para iniciar la TAR en meningitis criptocócica y por qué?", "Diferir la TAR entre 4 y 6 semanas tras el inicio de antifúngicos (ensayo COAT), porque el inicio precoz (<2 semanas) incrementa la mortalidad por SIRI intracraneal."),
                card("¿Qué examen confirma el diagnóstico de retinitis por CMV y cuál confirma colitis/esofagitis por CMV en VIH con CD4 <50/µL?", "Fondo de ojo dilatado ('queso con salsa de tomate') en retinitis; biopsia endoscópica con inclusiones en 'ojo de búho' e inmunohistoquímica en enfermedad digestiva (NO PCR sérica aislada)."),
                card("¿Cuál es el esquema terapéutico de primera línea para infección diseminada por complejo Mycobacterium avium (MAC)?", "Un macrólido (claritromicina o azitromicina) combinado con etambutol durante al menos 12 meses (y hasta CD4 >100/µL sostenidos >=6 meses bajo TAR)."),
                card("¿Qué ajuste farmacológico exige dolutegravir cuando un paciente con VIH recibe rifampicina por tuberculosis, y qué INSTI está contraindicado?", "Duplicar dolutegravir a 50 mg cada 12 horas durante la rifampicina y 2 semanas posteriores; bictegravir está CONTRAINDICADO con rifampicina."),
                card("¿En qué plazos se inicia la TAR en tuberculosis pulmonar con CD4 <50/µL, en TB pulmonar con CD4 >=50/µL y en meningitis tuberculosa?", "TB pulmonar/extrapulmonar no-SNC: <=2 semanas si CD4 <50/µL y 2–8 semanas si CD4 >=50/µL; meningitis tuberculosa: diferir 4–8 semanas con esteroides."),
                card("¿Cuál es la conducta general ante un SIRI paradójico moderado-grave tras iniciar TAR y en qué neoplasia asociada a VIH están contraindicados los esteroides?", "Mantener la TAR y el tratamiento de la infección oportunista, agregando corticosteroides sistémicos; los esteroides están contraindicados en SIRI por sarcoma de Kaposi."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 31 años recién diagnosticado con VIH presenta CD4 de 42 células/µL, carga viral de 320,000 copias/mL, HBsAg negativo, IgG anti-Toxoplasma positiva, prueba de TB negativa y antígeno criptocócico sérico negativo; está asintomático y listo para iniciar TAR hoy (BIC/FTC/TAF). ¿Qué profilaxis primaria contra infecciones oportunistas debe prescribirse?",
                    [
                        "Trimetoprim-sulfametoxazol (1 tableta doble dosis diaria) para cubrir PJP y toxoplasmosis; NO requiere azitromicina profiláctica para MAC porque inicia TAR de inmediato",
                        "Azitromicina semanal más fluconazol diario más valganciclovir profiláctico",
                        "Ninguna profilaxis porque iniciará terapia antirretroviral",
                        "Únicamente dapsona sin cobertura para toxoplasmosis",
                    ],
                    0,
                    "TMP-SMX protege simultáneamente contra PJP (<200) y toxoplasmosis (<100 IgG+); con inicio inmediato de TAR las guías DHHS/NIH ya no recomiendan profilaxis primaria contra MAC.",
                ),
                preg(
                    "Una mujer de 35 años con VIH avanzado (CD4 84/µL) ingresa por 3 semanas de tos seca, fiebre y disnea progresiva. Su LDH es de 590 U/L, la TC muestra vidrio despulido bilateral y su gasometría basal al aire ambiente reporta pH 7.45, PaCO2 32 mmHg y PaO2 de 61 mmHg (gradiente A-a 44 mmHg). Además de TMP-SMX IV por 21 días, ¿qué intervención reduce directamente la mortalidad?",
                    [
                        "Agregar fluconazol IV por sospecha de coinfección",
                        "Corticosteroides sistémicos adyuvantes (prednisona 40 mg c/12 h × 5 d -> 40 mg/d × 5 d -> 20 mg/d × 11 d o equivalente IV) iniciados idealmente con el TMP-SMX",
                        "Esperar 7 días para evaluar si responde solo a TMP-SMX antes de considerar esteroides",
                        "Administrar pentamidina nebulizada como monoterapia",
                    ],
                    1,
                    "En PJP con PaO2 <70 mmHg o gradiente A-a >=35 mmHg al aire ambiente, iniciar esteroides adyuvantes tempranos reduce significativamente la falla ventilatoria y la mortalidad.",
                ),
                preg(
                    "Un hombre de 41 años con VIH (CD4 38/µL) e IgG anti-Toxoplasma positiva ingresa por hemiparesia derecha y crisis focales; la RM cerebral muestra tres lesiones con realce en anillo en ganglios basales izquierdos. Inicia tratamiento empírico adecuado para toxoplasmosis cerebral, pero a los 14 días persiste con deterioro motor y la RM de control muestra crecimiento de las lesiones. ¿Cuál es el diagnóstico prioritario a investigar mediante biopsia o PCR en LCR?",
                    [
                        "Meningitis neumocócica aguda",
                        "Encefalopatía hipertensiva benigna",
                        "Linfoma primario del sistema nervioso central (asociado al virus de Epstein-Barr)",
                        "Infección por citomegalovirus sin compromiso de SNC",
                    ],
                    2,
                    "Más del 85–90 % de las toxoplasmosis cerebrales mejoran en 14 días; la ausencia de respuesta clínica y radiológica obliga a descartar linfoma primario del SNC (VEB).",
                ),
                preg(
                    "Un paciente de 34 años con VIH (CD4 22/µL) ingresa por cefalea intensa progresiva y diplopía. La punción lumbar muestra presión de apertura de 42 cmH2O y antígeno criptocócico positivo en LCR. Se inicia esquema AMBITION (anfotericina B liposomal 10 mg/kg dosis única + flucitosina + fluconazol). ¿Cuál es el manejo correcto de su hipertensión intracraneal?",
                    [
                        "Dexametasona 10 mg IV cada 6 horas más acetazolamida oral sin repetir punción lumbar",
                        "Infusión continua de manitol durante 14 días como única medida",
                        "No intervenir la presión porque el antifúngico la normaliza en 12 horas",
                        "Punciones lumbares evacuadoras seriadas diarias (retirando LCR hasta reducir la presión 50 % o a <20 cmH2O), evitando esteroides rutinarios y acetazolamida",
                    ],
                    3,
                    "Las punciones lumbares evacuadoras diarias reducen drásticamente la mortalidad por hipertensión intracraneal criptocócica; los esteroides rutinarios (CryptoDex) y la acetazolamida están contraindicados.",
                ),
                preg(
                    "En el paciente con meningitis criptocócica confirmada del caso anterior, ¿cuándo debes iniciar la terapia antirretroviral (TAR) para minimizar la mortalidad?",
                    [
                        "El mismo día del diagnóstico junto con la primera dosis de anfotericina B",
                        "Dentro de los primeros 5 a 7 días de tratamiento antifúngico",
                        "Diferir el inicio de TAR entre 4 y 6 semanas tras comenzar el tratamiento antifúngico",
                        "Esperar 12 meses hasta terminar completamente el fluconazol de mantenimiento",
                    ],
                    2,
                    "El ensayo COAT demostró que iniciar TAR tempranamente (1–2 semanas) en meningitis criptocócica aumenta la mortalidad por SIRI intracraneal; las guías indican diferir 4–6 semanas.",
                ),
                preg(
                    "Un varón de 45 años con VIH avanzado (CD4 18/µL) refiere moscas volantes y pérdida progresiva del campo visual nasal izquierdo sin dolor ocular; el oftalmólogo reporta hemorragias y exudados retinianos periféricos en 'queso con salsa de tomate' sin amenaza foveal inmediata. ¿Cuál es el diagnóstico y tratamiento de primera línea?",
                    [
                        "Retinitis por citomegalovirus; iniciar valganciclovir oral 900 mg cada 12 horas por 14–21 días (seguido de mantenimiento) y TAR temprana",
                        "Coriorretinitis por toxoplasma; indicar solo gotas de ciprofloxacino",
                        "Conjuntivitis alérgica; indicar prednisona tópica",
                        "Retinopatía por criptococo; iniciar fluconazol oral en monoterapia",
                    ],
                    0,
                    "En CD4 <50/µL, la pérdida visual indolora con exudados y hemorragias ('queso y tomate') es retinitis por CMV; valganciclovir oral (o ganciclovir IV +/- intravítreo si amenaza mácula) es de elección.",
                ),
                preg(
                    "Un paciente de 39 años con VIH (CD4 35/µL) es diagnosticado con tuberculosis pulmonar bacilífera sensible a rifampicina e inicia esquema HRZE hace 10 días. Ahora planeas iniciar su TAR (dentro de las primeras 2 semanas por CD4 <50). ¿Qué régimen y ajuste son correctos?",
                    [
                        "Bictegravir/FTC/TAF una tableta cada 24 horas",
                        "TDF/FTC (o TDF/3TC) más dolutegravir 50 mg cada 12 horas (doble dosis mientras reciba rifampicina y hasta 2 semanas después)",
                        "TDF/FTC más dolutegravir 50 mg cada 24 horas sin modificar la dosis",
                        "Diferir la TAR durante los 6 meses completos del tratamiento antifímico",
                    ],
                    1,
                    "En TB pulmonar con CD4 <50 se inicia TAR en <=2 semanas; bictegravir está contraindicado con rifampicina y dolutegravir debe duplicarse a 50 mg cada 12 h por inducción metabólica.",
                ),
                preg(
                    "Un varón con VIH (CD4 basal 30/µL) y tuberculosis ganglionar sensible en tratamiento con HRZE inicia TAR a los 14 días con excelente adherencia. Tres semanas después regresa con fiebre de 38.8 °C y crecimiento doloroso notable de los ganglios cervicales; su carga viral cayó 2.5 log y los cultivos descartan resistencia o nueva infección. ¿Cuál es el diagnóstico y manejo adecuado?",
                    [
                        "Falla virológica inmediata: suspender la TAR por 6 meses y cambiar HRZE",
                        "Reacción anafiláctica a dolutegravir: suspender todos los medicamentos",
                        "Progresión normal sin inflamación: duplicar la dosis de rifampicina",
                        "SIRI paradójico por tuberculosis: MANTENER la TAR y el esquema HRZE, y añadir corticosteroides sistémicos (o AINEs si es leve) con drenaje si fluctúa",
                    ],
                    3,
                    "El deterioro inflamatorio paradójico tras caída rápida de la carga viral con cultivos negativos define SIRI paradójico; se mantienen tanto la TAR como los antifímicos y se añade esteroide en cuadros moderados-graves.",
                ),
            ],
            "caso": {
                "titulo": "VIH avanzado en piso: de la neumocistosis hipoxémica al criptococo oculto",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a un varón de 32 años sin antecedentes médicos que acude por 3 semanas de disnea progresiva, tos seca, fiebre intermitente y pérdida de 9 kg en 3 meses. Exploración: candidiasis orofaríngea extensa, FC 116 lpm, FR 28 rpm, SpO2 85 % al aire ambiente y auscultación pulmonar casi limpia. Prueba rápida de VIH reactiva (confirmada); LDH 680 U/L; TC de tórax con vidrio despulido bilateral difuso; gasometría basal al aire ambiente con PaO2 de 56 mmHg (gradiente A-a 49 mmHg). ¿Cuál es tu esquema inmediato?",
                        "opciones": [
                            {"t": "Iniciar TMP-SMX IV (15–20 mg/kg/día de TMP) por 21 días MÁS prednisona adyuvante (40 mg c/12 h × 5 d -> 40 mg/d × 5 d -> 20 mg/d × 11 d, o metilprednisolona IV equivalente), oxígeno suplementario y solicitar perfil basal completo de VIH (CD4, CV, VHB, TB y CrAg sérico)", "ok": True, "ir": "n2", "fb": "Manejo de libro: no demoras TMP-SMX en un cuadro típico de PJP, agregas esteroides obligatorios por PaO2 <70 mmHg y solicitas el tamizaje completo incluyendo CrAg sérico."},
                            {"t": "Iniciar únicamente TMP-SMX IV sin corticosteroides porque el paciente tiene VIH y los esteroides empeoran la inmunosupresión", "ok": False, "ir": "n1", "fb": "Error mortal: con PaO2 <70 mmHg o gradiente A-a >=35 mmHg, omitir corticosteroides adyuvantes en PJP dispara el riesgo de falla respiratoria e intubación."},
                            {"t": "Administrar únicamente azitromicina y ceftriaxona durante 7 días esperando una broncoscopía antes de dar TMP-SMX", "ok": False, "ir": "n1", "fb": "Retraso peligroso: el cuadro clínico-radiológico con candidiasis oral, VIH e hipoxemia exige cubrir PJP de inmediato sin posponer terapia."},
                        ],
                    },
                    "n2": {
                        "texto": "Al quinto día el paciente respira mucho mejor sin oxígeno suplementario y llega su evaluación basal: CD4 de 26 células/µL, carga viral 480,000 copias/mL, HBsAg negativo, TB descartada, PERO su antígeno criptocócico sérico (CrAg) resulta POSITIVO y hoy refiere cefalea frontal pulsátil leve desde anoche sin fiebre ni rigidez de nuca. ¿Cuál es el paso diagnóstico obligatorio antes de definir el inicio de TAR?",
                        "opciones": [
                            {"t": "Realizar punción lumbar (previa TC craneal si hay datos focales/deterioro) midiendo OBLIGATORIAMENTE la presión de apertura y enviando CrAg en LCR, tinta china y cultivo para descartar meningitis criptocócica", "ok": True, "ir": "n3", "fb": "Reflejo clínico de oro: un CrAg sérico positivo (y más con cefalea) exige punción lumbar con manometría para descartar compromiso meníngeo antes de arrancar la TAR."},
                            {"t": "Iniciar hoy mismo terapia antirretroviral con BIC/FTC/TAF y repetir el CrAg sérico en 3 meses", "ok": False, "ir": "n2", "fb": "Catastrófico: iniciar TAR con meningitis criptocócica no diagnosticada ni tratada desencadena un SIRI intracraneal fulminante de altísima mortalidad."},
                            {"t": "Prescribir fluconazol 200 mg diarios sin punción lumbar porque no tiene rigidez de nuca", "ok": False, "ir": "n2", "fb": "Error crítico: la meningitis criptocócica suele cursar SIN rigidez de nuca; 200 mg de fluconazol son totalmente insuficientes para inducción meníngea."},
                        ],
                    },
                    "n3": {
                        "texto": "La TC craneal no muestra lesiones ocupantes y la punción lumbar revela presión de apertura de 34 cmH2O con CrAg POSITIVO en LCR y levaduras encapsuladas en tinta china. Inicias el esquema de inducción AMBITION (anfotericina B liposomal 10 mg/kg dosis única + 14 días de flucitosina + fluconazol 1,200 mg/d). ¿Qué dos decisiones completan el manejo salvador?",
                        "opciones": [
                            {"t": "Realizar punciones lumbares evacuadoras diarias hasta mantener presión <20 cmH2O (sin añadir dexametasona rutinaria) y DIFERIR el inicio de la TAR entre 4 y 6 semanas tras comenzar los antifúngicos", "ok": True, "ir": "fin", "fb": "Excelencia clínica absoluta: controlas mecánicamente la hipertensión intracraneal y respetas la ventana segura de 4–6 semanas (ensayo COAT) para evitar SIRI cerebral letal."},
                            {"t": "Iniciar TAR a las 48 horas para subir los CD4 rápido y usar acetazolamida en lugar de punciones lumbares", "ok": False, "ir": "n3", "fb": "Doble error demostrado en ensayos clínicos: iniciar TAR en <2 semanas eleva la mortalidad (COAT) y la acetazolamida está contraindicada."},
                            {"t": "Suspender el TMP-SMX de la neumocistosis y administrar dexametasona en dosis altas para la presión intracraneal", "ok": False, "ir": "n3", "fb": "Peligroso: debe completarse el curso de 21 días de PJP y los esteroides rutinarios en meningitis criptocócica aumentan eventos adversos y mortalidad (CryptoDex)."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con nivel de infectología hospitalaria. Trataste correctamente la neumocistosis hipoxémica con esteroides adyuvantes, detectaste una meningitis criptocócica mediante CrAg reflejo y punción lumbar, controlaste la hipertensión intracraneal y programaste la TAR en la ventana segura de 4 a 6 semanas.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(6, build_lessons(), anio="R2")
