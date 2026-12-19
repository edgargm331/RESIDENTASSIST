"""Generador de Medicina Interna R4 Bloque 2: Medicina de Precisión, Genómica y Terapias Emergentes.
Produce apps/study/galeria/mi-r4-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r4-b2-svg-genetica-pgx",
        "Genética clínica y farmacogenómica en Medicina Interna",
        "ACMG/AMP · Cáncer hereditario · Cardiomiopatías · Hallazgos secundarios · Guías CPIC",
        [
            ("Variantes ACMG", "Clasificación en 5 niveles y acción sobre VUS", "Patogénica, probablemente patogénica, VUS, probablemente benigna y benigna. Una VUS nunca cambia conducta terapéutica ni justifica cirugía profiláctica."),
            ("Cáncer Hereditario", "BRCA1/2, síndrome de Lynch (MMR) y poliposis", "Sospecha con diagnóstico temprano, tumores sincrónicos/metacrónicos o historia familiar vertical. IHQ/MSI tumoral guía secuenciación germinal dirigida."),
            ("Cardiomiopatías", "MCH, MCD, DAVD, ATTRv y tamizaje en cascada", "MYBPC3/MYH7 en MCH; TTN/LMNA/FLNC en MCD; TTR en amiloidosis. En variantes patogénicas ofrece prueba predictiva a familiares de primer grado."),
            ("Farmacogenómica", "Ajustes accionables por guías CPIC", "CYP2C19 (clopidogrel), CYP2D6 (codeína/tamoxifeno), DPYD (fluoropirimidinas), TPMT/NUDT15 (tiopurinas) y HLA-B*57:01 (abacavir) o *58:01 (alopurinol)."),
        ],
        nota="La genética del adulto exige consejo pretest y postest, integración fenotipo-genotipo y respeto a la confidencialidad y al derecho a no saber.",
    )
    write_clinical_svg(
        "mi-r4-b2-svg-biologicos-jak",
        "Inmunomodulación, anticuerpos monoclonales e inhibidores JAK",
        "Ejes de citocinas · ORAL Surveillance · Cribado VHB/TB · Inmunogenicidad · Biosimilares",
        [
            ("Mecanismos", "mAbs extracelulares vs pequeñas moléculas JAKi", "Anti-TNF, anti-IL-6R, anti-IL-17/23 y anti-CD20 bloquean blancos extracelulares; inhibidores JAK (tofacitinib, baricitinib, upadacitinib) modulan vía intracelular."),
            ("Riesgo JAKi", "Lecciones de ORAL Surveillance (edad >=65 y CV)", "Mayor riesgo de MACE, TEV, neoplasias y herpes zóster frente a anti-TNF en pacientes con factores de riesgo CV, tabaquismo o edad avanzada."),
            ("Cribado Previo", "TB latente, VHB (HBsAg/anti-HBc), VHC y vacunas", "Descarta TB activa/latente (IGRA/PPD + Rx) y VHB oculto (anti-HBc+) antes de anti-CD20, anti-TNF o JAKi. Vacuna neumococo, influenza y zóster recombinante."),
            ("Seguimiento", "Vigilancia de seguridad, TDM y desescalamiento", "Monitorea BH, PFH, lípidos (anti-IL-6 y JAKi) y signos de infección atípica. Evalúa biosimilares intercambiables y anticuerpos antifármaco ante pérdida de respuesta."),
        ],
        nota="Antes de iniciar cualquier terapia biológica o dirigida verifica infecciones latentes, estado vacunal, riesgo cardiovascular-trombótico y plan de monitoreo.",
    )
    write_clinical_svg(
        "mi-r4-b2-svg-microbioma-tmf",
        "Microbioma, TMF en C. difficile y biomarcadores traslacionales",
        "Disbiosis · Metabolitos AGCC · AGA 2024 TMF · Marco FDA-NIH BEST · Validación externa",
        [
            ("Eje Inflamatorio", "Barrera mucosa, AGCC y ácidos biliares secundarios", "La pérdida de diversidad reduce butirato y ácidos biliares inhibidores de germinación, facilitando inflamación crónica, translocación y persistencia de esporas."),
            ("TMF en ICD", "Recurrencias >=2 tras terapia antibiótica estándar", "AGA 2024 avala TMF o productos vivos estandarizados en adultos inmunocompetentes con ICD recurrente. Evita en neutropenia grave o inmunosupresión extrema."),
            ("Seguridad TMF", "Cribado estricto de donantes y trazabilidad", "Descarta patógenos entéricos, BLEE, Shiga toxina y virus transmisibles para prevenir bacteriemia fatal; notifica eventos adversos a farmacovigilancia."),
            ("Biomarcadores", "Validez analítica, clínica y utilidad clínica REAL", "Marco FDA-NIH BEST: diagnóstico, pronóstico, predictivo y farmacodinámico. Sin cohorte externa, calibración ni cambio de conducta, no adoptes el biomarcador."),
        ],
        nota="La asociación estadística entre disbiosis o firmas ómicas y enfermedad no implica causalidad ni justifica pruebas comerciales no validadas.",
    )
    write_clinical_svg(
        "mi-r4-b2-svg-incretinas-sirna",
        "Terapias innovadoras cardiometabólicas y fármacos de ARN",
        "GLP-1 / GIP / Glucagón · SELECT/FLOW/SURMOUNT · siRNA/ASO · Riesgo residual",
        [
            ("Incretinas", "Mono, dual y triple agonismo receptorial", "Semaglutida (GLP-1) reduce MACE y progresión renal; tirzepatida (GIP/GLP-1) potencia peso/HbA1c; retatrutida (GLP-1/GIP/GCG) añade gasto energético y lipólisis."),
            ("Seguridad", "Gastrointestinal, masa magra y perioperatorio", "Titulación lenta mejora tolerabilidad GI. Asegura proteína y ejercicio de fuerza contra sarcopenia. Revisa vaciamiento gástrico retardado antes de anestesia."),
            ("Terapia ARN", "siRNA (GalNAc) y oligonucleótidos antisentido", "Inclisirán silencia PCSK9 hepático semestralmente; olpasirán y pelacarsen reducen Lp(a); zilebesirán bloquea angiotensinógeno; olezarsen reduce ApoC-III/TG."),
            ("Riesgo Residual", "Más allá del LDL: apoB, Lp(a), inflamación y ERC", "Tras maximizar estatinas y ezetimiba, cuantifica riesgo residual lipídico (apoB, Lp(a), no-HDL), inflamatorio (PCR-us/colchicina) y cardiorrenal (iSGLT2/finerenona)."),
        ],
        nota="Los fármacos innovadores complementan, no sustituyen, la terapia fundacional de bajo costo, el control tensional ni los cambios estructurales de estilo de vida.",
    )
    write_clinical_svg(
        "mi-r4-b2-svg-valor-nnt-nnh",
        "Evaluación crítica de innovación, NNT/NNH y costo-oportunidad",
        "RoB 2 · RRA/NNT/NNH/LHH · GRADE · QALY e ICER · Sostenibilidad y equidad",
        [
            ("Evidencia", "Desenlaces duros vs subrogados y sesgo (RoB 2)", "Distingue aprobación acelerada basada en biomarcadores de reducción real de mortalidad o eventos mayores. Revisa patrocinio, enmascaramiento y datos faltantes."),
            ("NNT y NNH", "Medidas absolutas ancladas al riesgo basal", "RRA = ICe - ICt; NNT = 1/RRA; NNH = 1/ARI; LHH = NNH/NNT. Reporta siempre horizonte temporal e IC 95 %; el mismo RR rinde NNT muy distintos según riesgo basal."),
            ("GRADE y Valor", "Certeza de evidencia y diferencia clínica mínima", "Califica riesgo de sesgo, inconsistencia, evidencia indirecta, imprecisión y sesgo de publicación. Contrasta beneficio neto contra MCID y fragilidad estadística."),
            ("Farmacoeconomía", "ICER, QALY, CHEERS 2022 y costo-oportunidad", "ICER = (C1 - C0) / (QALY1 - QALY0). En presupuesto finito, financiar una molécula de bajo valor desplaza intervenciones esenciales con mucho mayor beneficio poblacional."),
        ],
        nota="Innovación cronológica no equivale a valor clínico agregado: exige beneficio absoluto clínicamente relevante, seguridad demostrada y sostenibilidad.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b2-genetica-farmacogenomica",
            "numero": 1,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Genética clínica y farmacogenómica en Medicina Interna",
            "subtitulo": "Pruebas genéticas en adultos, cáncer hereditario, cardiomiopatías genéticas, hallazgos secundarios ACMG e individualización farmacológica CPIC",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Doble hélice de ADN, variantes ACMG, síndromes de cáncer y cardiomiopatías hereditarias y farmacogenómica clínica CPIC",
            "preguntaInicial": "Atiendes a un varón de 49 años con infarto previo tratado con clopidogrel, antecedente de cáncer colorrectal materno a los 44 años y grosor septal ventricular de 19 mm: ¿cuándo indicas estudios genéticos germinales, cómo interpretas una variante de significado incierto y qué ajustes farmacogenómicos CPIC aplicas?",
            "resumen": {
                "intro": "La genómica transforma hoy decisiones cotidianas del internista R4: identificar cáncer hereditario, diagnosticar cardiomiopatías familiares y prevenir toxicidad medicamentosa grave mediante farmacogenómica. Dominarla no exige memorizar secuencias moleculares, sino elegir la prueba correcta, interpretar variantes ACMG/AMP, evitar sobretratamientos ante hallazgos inciertos e integrar guías CPIC con rigor ético, confidencialidad y sentido clínico en el adulto.",
                "secciones": [
                    {
                        "titulo": "Arquitectura de pruebas genéticas en adultos e interpretación ACMG/AMP",
                        "rotulos": [
                            "Paneles vs exoma/genoma",
                            "Cobertura y limitaciones",
                            "Clasificación ACMG 5 niveles",
                            "Manejo estricto de VUS",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-genetica-pgx",
                            "Mapa integrado de interpretación de variantes ACMG/AMP, síndromes hereditarios y farmacogenómica clínica en adultos.",
                        ),
                        "puntos": [
                            "El internista define primero la hipótesis fenotípica para elegir la resolución óptima. Los paneles multigénicos dirigidos ofrecen máxima profundidad de lectura, menor costo y menos hallazgos ambiguos en cuadros definidos como poliposis o cardiomiopatía hipertrófica. El exoma completo (WES) o genoma completo (WGS) se reservan para fenotipos multisistémicos no resueltos, sospecha familiar fuerte con panel negativo o presentaciones atípicas que exigen explorar variantes estructurales, intrónicas profundas o regiones no codificantes.",
                            "Todo método posee puntos ciegos técnicos que un resultado negativo no descarta de forma absoluta. La secuenciación de lectura corta convencional puede omitir expansiones de repetición de nucleótidos, grandes deleciones o duplicaciones de exones, mosaicismo somático de baja frecuencia y rearreglos complejos. Ante alta sospecha clínica persistente conviene verificar el reporte de cobertura media, solicitar análisis de número de copias (CNV) o MLPA dirigido y recordar que negativo jamás equivale a ausencia de riesgo hereditario.",
                            "Los laboratorios acreditados clasifican las variantes germinales según estándares ACMG/AMP en cinco niveles: patogénica, probablemente patogénica, variante de significado incierto (VUS), probablemente benigna y benigna. La categoría integra frecuencia poblacional en bases diversas como gnomAD, predicciones bioinformáticas in silico, segregación familiar, estudios funcionales y literatura publicada. Solo las variantes patogénicas o probablemente patogénicas poseen validez para modificar vigilancia, profilaxis o habilitar pruebas predictivas en cascada en familiares asintomáticos.",
                            "Sobreinterpretar una variante de significado incierto (VUS) como si fuera causal constituye el error más peligroso en genética del adulto. Una VUS implica evidencia insuficiente en ambos sentidos y la mayoría se reclasifican con los años hacia categorías benignas al ampliarse cohortes multiétnicas, históricamente subrepresentadas en Latinoamérica y México. Jamás indica mastectomía, colectomía, desfibrilador implantable ni cambio terapéutico mayor: debe documentarse, manejar al paciente por su riesgo clínico y vigilar reclasificaciones periódicas.",
                        ],
                    },
                    {
                        "titulo": "Síndromes de cáncer hereditario de alto impacto en Medicina Interna",
                        "rotulos": [
                            "Criterios de sospecha",
                            "Síndrome BRCA1/2 y HRD",
                            "Síndrome de Lynch (MMR)",
                            "Otros síndromes clave",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-genetica-farmacogenomica",
                            "Interacción entre variantes de ADN germinal, receptores/enzimas celulares y personalización terapéutica en Medicina Interna.",
                        ),
                        "puntos": [
                            "Cerca de 5 a 10 % de las neoplasias sólidas del adulto derivan de variantes germinales de alta penetrancia cuya identificación modifica radicalmente la supervivencia. El internista sospecha predisposición hereditaria ante diagnóstico menor a 50 años, tumores bilaterales o multifocales, cáncer inusual para el sexo (como mama masculino), múltiples tumores primarios en un mismo individuo o agregación vertical en dos o más generaciones consecutivas de la misma rama materna o paterna.",
                            "Las variantes patogénicas en BRCA1 y BRCA2 ilustran el valor dual diagnóstico y terapéutico de la genética contemporánea. Además de elevar sustancialmente el riesgo de cáncer de mama, ovario, próstata agresivo y páncreas, confieren deficiencia de recombinación homóloga que predice respuesta clínica a inhibidores de PARP y quimioterapia con platinos. En prevención permiten resonancia mamaria temprana, discutir salpingooforectomía reductora de riesgo según edad y activar vigilancia prostática y pancreática individualizada.",
                            "El síndrome de Lynch (MLH1, MSH2, MSH6, PMS2 o EPCAM) constituye la causa principal de cáncer colorrectal y endometrial hereditario. El cribado tumoral universal con inmunohistoquímica de proteínas MMR o inestabilidad microsatelital (MSI-H) identifica candidatos a secuenciación germinal tras descartar hipermetilación somática de MLH1 (o mutación BRAF V600E en colon). Confirmar Lynch obliga a colonoscopia de vigilancia cada 1 a 2 años, prevención con aspirina y evaluación periódica de riesgo endometrial y urotelial.",
                            "La práctica de alto nivel reconoce también poliposis adenomatosa familiar (APC, MUTYH), síndrome de Li-Fraumeni (TP53, evitando exposición innecesaria a radiación ionizante por riesgo de segundos tumores), síndrome de Cowden (PTEN), cáncer gástrico difuso hereditario (CDH1) y neoplasia endocrina múltiple (MEN1/RET). La referencia oportuna a genética clínica evita tanto omitir portadores de alto riesgo como solicitar paneles masivos indiscriminados en pacientes con historia familiar banal sin correlación oncológica relevante.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 46 años con cáncer de colon derecho cuyo estudio tumoral muestra pérdida de MLH1 y PMS2, con BRAF V600E presente y ausencia de historia familiar oncológica. ¿Cómo interpretas este resultado antes de pedir secuenciación germinal de Lynch?",
                            "respuesta": "La pérdida de MLH1/PMS2 acompañada de mutación BRAF V600E sugiere fuertemente hipermetilación somática esporádica del promotor de MLH1 y hace muy improbable el síndrome de Lynch. Por ello, no se recomienda secuenciación germinal de primera línea salvo que persistan criterios clínicos o familiares muy fuertes de riesgo hereditario.",
                        },
                    },
                    {
                        "titulo": "Cardiomiopatías genéticas, canalopatías y amiloidosis hereditaria",
                        "rotulos": [
                            "Miocardiopatía hipertrófica",
                            "Miocardiopatía dilatada y DAVD",
                            "Amiloidosis ATTRv",
                            "Tamizaje en cascada",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-genetica-pgx",
                            "Abordaje genético de cardiomiopatías hereditarias, riesgo arrítmico y estrategias de tamizaje familiar en cascada.",
                        ),
                        "puntos": [
                            "Las guías AHA/ACC 2024 y ESC 2023 consolidan la genética como pilar diagnóstico y pronóstico en las cardiomiopatías del adulto. En la miocardiopatía hipertrófica (MCH), alrededor de 40 a 60 % de los casos familiares portan variantes en genes sarcoméricos, principalmente MYBPC3 y MYH7. Identificarlas permite diferenciar fenocopias tratables (enfermedad de Fabry, amiloidosis cardiaca o glicogenosis) y habilita pruebas predictivas en familiares de primer grado y asesoría reproductiva fundamentada.",
                            "En la miocardiopatía dilatada no isquémica (MCD), las pruebas genéticas dirigidas se indican ante agregación familiar, trastornos tempranos de la conducción auriculoventricular, miopatía esquelética coexistente o arritmias ventriculares desproporcionadas. Genes como TTN (truncamientos), LMNA, FLNC, DSP y RBM20 poseen implicaciones pronósticas directas: las laminopatías (LMNA) y filaminopatías (FLNC) conllevan riesgo elevado de muerte súbita arrítmica incluso con FEVI moderadamente preservada, adelantando la consideración de desfibrilador automático implantable.",
                            "La amiloidosis hereditaria por transtiretina (ATTRv), con variantes endémicas descritas en México (Val50Met, Ser50Arg, Ala97Ser), debe sospecharse ante polineuropatía sensitivo-motora y autonómica, síndrome del túnel del carpo bilateral, estenosis espinal lumbar o cardiopatía restrictiva con discordancia QRS-grosor septal. Tras descartar amiloidosis de cadenas ligeras (AL), secuenciar el gen TTR confirma el origen hereditario, orienta estabilizadores como tafamidis o silenciadores de ARN y activa la detección familiar temprana.",
                            "El tamizaje genético en cascada maximiza el costo-efectividad cuando existe una variante patogénica confirmada en el probando. Los familiares de primer grado negativos para dicha variante suelen liberarse del seguimiento cardiológico seriado con ahorro sanitario y alivio psicológico; quienes resultan portadores asintomáticos (genotipo positivo, fenotipo negativo) requieren vigilancia periódica con electrocardiograma, ecocardiograma o resonancia cardiaca y recomendaciones prudentes de ejercicio según gen y guía vigente.",
                        ],
                    },
                    {
                        "titulo": "Consejo genético, penetrancia, hallazgos secundarios y bioética en adultos",
                        "rotulos": [
                            "Penetrancia y expresividad",
                            "Consentimiento y ansiedad",
                            "Hallazgos ACMG v3.2",
                            "Confidencialidad legal",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-genetica-farmacogenomica",
                            "Integración de asesoramiento genético, penetrancia variable y protección de datos genómicos en la consulta del internista.",
                        ),
                        "puntos": [
                            "El consejo genético pretest y postest exige explicar con claridad tres conceptos probabilísticos que evitan determinismo erróneo: penetrancia incompleta (no todo portador desarrollará la enfermedad durante su vida), expresividad variable (familiares con idéntica variante muestran distinta gravedad clínica) y moduladores poligénicos o ambientales que modifican la edad de inicio. Comunicar estas probabilidades transforma un resultado percibido como sentencia en una herramienta real de prevención personalizada.",
                            "El consentimiento informado previo a una prueba germinal abarca objetivo clínico, posibles resultados (positivo, negativo, VUS), implicaciones directas para hermanos e hijos, impacto emocional potencial y el derecho explícito a no saber. Conviene advertir también la posibilidad de descubrir relaciones biológicas inesperadas no atribuibles a la consulta (como no paternidad) y acordar anticipadamente si el paciente desea recibir hallazgos secundarios o incidentales accionables.",
                            "La lista ACMG SF v3.2 (2023) reúne 81 genes médicamente accionables cuya variante patogénica se recomienda reportar como hallazgo secundario al realizar secuenciación de exoma o genoma completo, salvo exclusión expresa del paciente: abarca predisposición a cáncer (BRCA1/2, MMR, APC), cardiomiopatías, canalopatías (KCNQ1, SCN5A), aortopatías (FBN1), hipercolesterolemia familiar (LDLR, APOB, PCSK9), hemocromatosis hereditaria y susceptibilidad a hipertermia maligna (RYR1).",
                            "En el plano ético y legal, la información genética posee carácter ultrasensible y entraña riesgo potencial de discriminación laboral o en seguros médicos privados. En México, la protección de datos personales sensibles y el secreto médico restringen estrictamente el acceso a reportes genómicos y prohíben revelarlos a terceros o familiares sin autorización expresa del titular, subordinando siempre la innovación molecular a la autonomía y dignidad del paciente.",
                        ],
                    },
                    {
                        "titulo": "Farmacogenómica accionable: guías CPIC en la práctica diaria del internista",
                        "rotulos": [
                            "CYP2C19 y clopidogrel",
                            "CYP2D6 y metabolismo",
                            "DPYD y tiopurinas",
                            "HLA y reacciones graves",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-genetica-pgx",
                            "Pares gen-fármaco prioritarios con nivel de evidencia accionable según guías CPIC para Medicina Interna.",
                        ),
                        "puntos": [
                            "Las guías CPIC indican cómo ajustar el fármaco cuando ya existe genotipo confiable. En síndrome coronario agudo o stent, los metabolizadores intermedios o lentos de CYP2C19 (*2, *3) presentan mayor trombosis con clopidogrel y deben recibir ticagrelor o prasugrel si no existen contraindicaciones.",
                            "CYP2D6 modula eficacia y seguridad en analgésicos, oncología y psiquiatría: metabolizadores ultrarrápidos sufren toxicidad opioide con codeína o tramadol, mientras los lentos pierden analgesia y generan menos endoxifeno con tamoxifeno. También destacan SLCO1B1 (miopatía por simvastatina) y CYP2C9/VKORC1 (warfarina).",
                            "Variantes de pérdida de función en DPYD reducen el catabolismo de 5-fluorouracilo y capecitabina provocando mucositis necrosante y neutropenia letal, obligando a reducir dosis o cambiar esquema. Genotipar TPMT y NUDT15 antes de azatioprina o mercaptopurina previene aplasia medular grave.",
                            "Los alelos HLA previenen reacciones cutáneas graves (SCAR): HLA-B*57:01 contraindica abacavir en VIH; HLA-B*58:01 alerta alto riesgo de SSJ/NET con alopurinol (especialmente ascendencia asiática o ERC); y HLA-B*15:02 se asocia a SSJ/NET por carbamazepina o fenitoína en poblaciones susceptibles.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 56 años recién sometido a angioplastia coronaria con stent medicado inicia clopidogrel; por un estudio previo se documenta genotipo CYP2C19 *2/*2 (metabolizador lento). ¿Qué conducta farmacológica indica la guía CPIC?",
                            "respuesta": "Suspender clopidogrel y sustituir por un inhibidor P2Y12 alternativo independiente de activación por CYP2C19, como ticagrelor o prasugrel (evaluando riesgo hemorrágico y contraindicaciones), debido al alto riesgo de falla terapéutica y trombosis del stent.",
                        },
                    },
                    {
                        "titulo": "Implementación crítica, genotipado preventivo y límites de la genómica comercial",
                        "rotulos": [
                            "Paneles preemptivos",
                            "Interacciones fenoconversión",
                            "Poligénicos y sesgo ancestral",
                            "Pruebas directas al consumidor",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-genetica-pgx",
                            "Criterios de implementación real de farmacogenómica y lectura crítica de puntajes poligénicos y pruebas comerciales.",
                        ),
                        "puntos": [
                            "El modelo más eficiente de farmacogenómica hospitalaria es el panel preventivo multigénico integrado al expediente clínico electrónico mediante alertas selectivas en el momento de la prescripción. En ensayos multicéntricos europeos como PREPARE, ajustar medicamentos con base en un panel farmacogenómico de doce genes redujo alrededor de 30 % los eventos adversos clínicamente relevantes. Sin embargo, para que este beneficio ocurra se requiere gobernanza informática, validación local de frecuencias alélicas, educación médica continua y evitar la fatiga por alertas irrelevantes.",
                            "Un error frecuente consiste en interpretar el genotipo aislado ignorando la 'fenoconversión': el fenómeno por el cual fármacos concomitantes, inflamación sistémica o falla hepática convierten temporalmente a un metabolizador normal en metabolizador lento. Por ejemplo, coadministrar omeprazol o fluoxetina inhibe CYP2C19 o CYP2D6 respectivamente y reproduce el fenotipo deficiente aunque el ADN sea normal. La verdadera medicina de precisión integra siempre genotipo germinal, función renal y hepática, interacciones medicamentosas y respuesta clínica longitudinal.",
                            "Los puntajes de riesgo poligénico (PRS) agregan miles de variantes comunes de efecto pequeño para estimar predisposición relativa a enfermedad coronaria, diabetes o cáncer. Aunque resultan prometedores para estratificar cohortes poblacionales, presentan una limitación científica crítica: la mayoría fueron derivados en individuos de ascendencia europea y pierden sustancial precisión discriminativa en poblaciones mestizas latinoamericanas o africanas. En la práctica actual no sustituyen puntajes clínicos validados, factores de riesgo modificables ni tamizajes establecidos por guías.",
                            "Finalmente, cada vez más adultos acuden a consulta con reportes de pruebas genéticas directas al consumidor que prometen nutrición personalizada o riesgo de enfermedades complejas. El internista debe validar cualquier variante de supuesto alto riesgo en un laboratorio clínico acreditado antes de actuar, pues los arreglos de SNP comerciales exhiben tasas elevadas de falsos positivos en variantes raras patogénicas. Desmitificar estas ofertas con empatía, rigor científico y sentido de costo-efectividad protege al paciente de ansiedad innecesaria y gastos inútiles.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Pares gen-fármaco accionables (CPIC) prioritarios en Medicina Interna",
                    "columnas": ["Gen / Alelo", "Fármaco principal", "Riesgo clave / Conducta CPIC"],
                    "filas": [
                        ["CYP2C19 (*2/*3)", "Clopidogrel", "Falla antiagregante / trombosis stent -> cambiar a ticagrelor o prasugrel"],
                        ["CYP2D6 (UM / PM)", "Codeína / Tramadol / Tamoxifeno", "UM: toxicidad opioide; PM: sin analgesia / menor endoxifeno -> alternativa"],
                        ["DPYD", "5-FU / Capecitabina", "Mielosupresión y mucositis letal -> reducir dosis 50 % o alternativa"],
                        ["TPMT / NUDT15", "Azatioprina / Mercaptopurina", "Aplasia medular grave -> reducir dosis inicial o cambiar inmunosupresor"],
                        ["HLA-B*57:01", "Abacavir", "Síndrome de hipersensibilidad fatal -> contraindicación absoluta"],
                        ["HLA-B*58:01", "Alopurinol", "SSJ/NET grave -> evitar y usar febuxostat en portadores de riesgo"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar cirugías profilácticas, desfibrilador implantable o suspender fármacos vitales basándose exclusivamente en una variante de significado incierto (VUS).",
                    "Prescribir clopidogrel tras angioplastia en un metabolizador lento conocido de CYP2C19 o abacavir sin verificar negatividad previa de HLA-B*57:01.",
                    "Confiar en pruebas genéticas directas al consumidor para tomar decisiones clínicas mayores sin confirmación en laboratorio clínico acreditado.",
                    "Omitir la referencia a genética clínica ante cáncer de colon/endometrio MMR-deficiente sin BRAF/hipermetilación, cáncer temprano o cardiomiopatía familiar.",
                ],
                "perlas": [
                    "Una VUS jamás se trata ni desencadena pruebas en cascada: se maneja por fenotipo y se monitorea para posible reclasificación futura.",
                    "En genética de cardiomiopatías, variantes en LMNA y FLNC elevan el riesgo de arritmia maligna aun con disfunción sistólica moderada.",
                    "Las guías CPIC indican cómo prescribir cuando ya tienes el genotipo; la fenoconversión por inhibidores farmacológicos puede imitar un genotipo lento.",
                    "Confirmar un caso de amiloidosis ATTRv mediante secuenciación TTR habilita terapias modificadoras y detección temprana de portadores familiares.",
                    "Los puntajes poligénicos actuales sufren sesgo ancestral europeo y pierden calibración en población mestiza latinoamericana.",
                    "La lista ACMG SF v3.2 permite reportar 81 genes accionables incidentales, pero siempre tras consentimiento informado y respeto al derecho a no saber.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al segundo bloque de Medicina Interna R4: Medicina de Precisión, Genómica y Terapias Emergentes. Iniciamos con genética clínica y farmacogenómica aplicada, traduciendo la secuenciación y las guías CPIC a decisiones reales en piso y consulta de adultos.",
                "puentes": [
                    "Primero revisemos cómo seleccionar entre paneles dirigidos, exoma o genoma e interpretar variantes bajo el sistema ACMG/AMP sin caer en la trampa de las VUS.",
                    "Ahora apliquemos esos criterios al cáncer hereditario más relevante para el internista: BRCA1/2, síndrome de Lynch y síndromes de poliposis o Li-Fraumeni.",
                    "Pasemos a las cardiomiopatías genéticas, la amiloidosis ATTRv y el enorme impacto del tamizaje familiar en cascada.",
                    "Detengámonos en el consejo genético, la penetrancia incompleta, los hallazgos secundarios ACMG v3.2 y la confidencialidad legal de los datos genómicos.",
                    "Entremos de lleno a la farmacogenómica accionable con guías CPIC: CYP2C19, CYP2D6, DPYD, TPMT/NUDT15 y alelos HLA críticos.",
                    "Cerremos evaluando cómo implementar paneles preventivos, detectar fenoconversión y mantener rigor crítico ante puntajes poligénicos y pruebas comerciales.",
                ],
                "cierre": "La verdadera genómica de precisión combina ciencia molecular con prudencia clínica: confirma la variante, evita sobreinterpretar la incertidumbre, protege a la familia y adapta cada fármaco al paciente que tienes enfrente.",
            },
            "tarjetas": [
                card("¿Cuántas categorías define ACMG/AMP para clasificar variantes germinales y cuáles son accionables?", "Cinco (patogénica, probablemente patogénica, VUS, probablemente benigna y benigna); solo patogénica y probablemente patogénica modifican conducta clínica o cascada familiar."),
                card("¿Cuál es la regla clínica cardinal frente a una variante de significado incierto (VUS)?", "No modificar tratamiento, no indicar cirugías profilácticas ni hacer pruebas predictivas familiares; manejar por fenotipo y vigilar eventual reclasificación."),
                card("En un cáncer colorrectal con pérdida de MLH1/PMS2 en IHQ, ¿qué hallazgo sugiere origen esporádico y evita secuenciación germinal de Lynch?", "Presencia de mutación BRAF V600E o hipermetilación somática del promotor de MLH1."),
                card("¿Qué dos genes sarcoméricos explican la mayoría de las variantes patogénicas en miocardiopatía hipertrófica familiar?", "MYBPC3 y MYH7 (representando en conjunto cerca de 40–60 % de los casos familiares con variante identificable)."),
                card("¿Qué genes de miocardiopatía dilatada no isquémica confieren alto riesgo de arritmia ventricular maligna aun con FEVI moderada?", "LMNA (laminopatía) y FLNC (filaminopatía), además de DSP y RBM20, adelantando la valoración de desfibrilador implantable."),
                card("¿Por qué el tamizaje genético en cascada para una variante patogénica conocida de ATTRv o MCH es altamente eficiente?", "Permite dar de alta del seguimiento seriado a familiares negativos y vigilar o tratar precozmente solo a los portadores asintomáticos."),
                card("¿Qué son los hallazgos secundarios de la lista ACMG SF v3.2 (2023)?", "Un conjunto de 81 genes médicamente accionables cuya variante patogénica incidental se recomienda reportar tras exoma/genoma si el paciente consiente."),
                card("Según la guía CPIC, ¿qué antiagregante se prefiere en SCA/stent en metabolizadores intermedios o lentos de CYP2C19?", "Ticagrelor o prasugrel (si no hay contraindicaciones), porque clopidogrel requiere activación hepática por CYP2C19 y pierde eficacia."),
                card("¿Qué gen debe evaluarse para evitar mucositis necrosante y neutropenia letal por 5-fluorouracilo o capecitabina?", "DPYD (dihidropirimidina deshidrogenasa); variantes de pérdida de función exigen reducir dosis inicial o usar alternativa."),
                card("¿Qué dos genes guían el ajuste seguro de azatioprina y mercaptopurina según CPIC?", "TPMT y NUDT15; la deficiencia en cualquiera multiplica el riesgo de aplasia medular grave."),
                card("¿Qué alelo HLA contraindica el uso de abacavir y cuál alerta de riesgo grave de SSJ/NET con alopurinol?", "HLA-B*57:01 contraindica abacavir; HLA-B*58:01 incrementa drásticamente el riesgo de SSJ/NET por alopurinol en poblaciones susceptibles."),
                card("¿En qué consiste el fenómeno farmacogenómico de 'fenoconversión'?", "Cuando fármacos inhibidores concomitantes (ej. omeprazol en CYP2C19), inflamación o disfunción hepática transforman un metabolizador genéticamente normal en lento."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 43 años con antecedente de cáncer colorrectal paterno a los 48 años se realiza un panel hereditario que reporta una variante de significado incierto (VUS) en MSH6. ¿Cuál es la conducta clínica más apropiada?",
                    [
                        "Programar colectomía profiláctica y excluir del tamizaje a sus hermanos que no hereden la variante",
                        "Interpretar la VUS como causa confirmada de síndrome de Lynch e iniciar quimioprevención obligatoria",
                        "No modificar conducta quirúrgica por la VUS, basar vigilancia en el fenotipo e historia familiar, y registrar seguimiento por posible reclasificación futura",
                        "Descartar definitivamente cualquier riesgo hereditario y suspender colonoscopias hasta los 65 años",
                    ],
                    2,
                    "Una VUS carece de evidencia suficiente para confirmar o excluir patogenicidad; jamás guía intervenciones irreversibles ni pruebas predictivas familiares.",
                ),
                preg(
                    "Mujer de 51 años con miocardiopatía hipertrófica sarcomérica confirmada presenta una variante patogénica en MYBPC3. Su hermano de 47 años asintomático da negativo en la prueba predictiva dirigida para esa misma variante familiar. ¿Cuál es el siguiente paso?",
                    [
                        "Recomendar desfibrilador automático implantable preventivo por antecedente familiar",
                        "Aclarar que su riesgo basal regresa al de la población general y puede suspender vigilancia cardiológica seriada específica por MCH familiar",
                        "Mantener ecocardiogramas semestrales de por vida porque las pruebas negativas en cascada carecen de utilidad",
                        "Solicitar secuenciación de genoma completo trimestral para buscar variantes en otros cromosomas",
                    ],
                    1,
                    "Cuando la variante causal del probando está confirmada, un familiar de primer grado negativo no hereda el riesgo monogénico y suele liberarse del seguimiento seriado.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en un paciente con miocardiopatía dilatada no isquémica obliga a considerar con mayor prioridad un desfibrilador implantable aun con fracción de eyección alrededor de 40 %?",
                    [
                        "Presencia de variante benigna común en base gnomAD",
                        "Variante patogénica en LMNA acompañada de bloqueo AV de primer grado y taquicardia ventricular no sostenida",
                        "Polimorfismo aislado en CYP2C19 sin alteración cardiaca estructural",
                        "Puntaje poligénico de enfermedad coronaria derivado en cohorte europea",
                    ],
                    1,
                    "Las variantes patogénicas en LMNA se asocian a trastornos de conducción y alto riesgo de muerte súbita arrítmica incluso antes de disfunción sistólica severa.",
                ),
                preg(
                    "Un paciente de 62 años es sometido a angioplastia por síndrome coronario agudo; su genotipo histórico documenta CYP2C19 *2/*3 (metabolizador lento). De acuerdo con CPIC, ¿cuál es la elección antiagregante óptima?",
                    [
                        "Mantener clopidogrel 75 mg/día porque es el estándar universal independiente del genotipo",
                        "Duplicar la dosis de clopidogrel a 150 mg/día de manera indefinida",
                        "Cambiar a ticagrelor o prasugrel si no existen contraindicaciones hemorrágicas o neurológicas",
                        "Suspender la doble antiagregación y continuar únicamente con aspirina a dosis bajas",
                    ],
                    2,
                    "Clopidogrel requiere bioactivación por CYP2C19; en metabolizadores intermedios/lentos CPIC recomienda cambiar a ticagrelor o prasugrel para evitar trombosis de stent.",
                ),
                preg(
                    "Una paciente con enfermedad de Crohn iniciará azatioprina. El estudio farmacogenómico reporta homocigosis para una variante de pérdida de función en NUDT15. ¿Qué riesgo específico anticipas y cuál es la conducta?",
                    [
                        "Hipertrigliceridemia severa; iniciar fibrato profiláctico simultáneo",
                        "Mielosupresión grave temprana y aplasia medular; reducir drásticamente dosis o elegir un agente alternativo no tiopurínico",
                        "Reacción cutánea exclusiva por luz solar; continuar dosis estándar con bloqueador",
                        "Mayor metabolismo del fármaco con pérdida de eficacia; triplicar la dosis inicial",
                    ],
                    1,
                    "Tanto TPMT como NUDT15 participan en la inactivación de tiopurinas; variantes bialélicas de pérdida de función multiplican el riesgo de toxicidad hematológica letal.",
                ),
                preg(
                    "Un hombre de 58 años procedente del sureste asiático presenta gota tofácea con TFG de 38 mL/min y requiere uricosúrico o inhibidor de xantina oxidasa. Antes de iniciar alopurinol, ¿qué prueba HLA previene una toxicidad cutánea potencialmente mortal?",
                    [
                        "HLA-B*27 para descartar espondiloartritis asociada",
                        "HLA-DRB1 para confirmar artritis reumatoide seronegativa",
                        "HLA-B*58:01 por alto riesgo de SSJ/NET inducido por alopurinol",
                        "HLA-DQ2/DQ8 para descartar enfermedad celíaca silente",
                    ],
                    2,
                    "HLA-B*58:01 se asocia fuertemente a síndrome de Stevens-Johnson y necrólisis epidérmica tóxica por alopurinol, especialmente con ascendencia asiática o ERC.",
                ),
                preg(
                    "Respecto al uso clínico de un puntaje de riesgo poligénico (PRS) coronario en un paciente mestizo mexicano de 46 años, ¿cuál es la valoración metodológica más rigurosa?",
                    [
                        "Sustituye completamente el cálculo clínico de lípidos, presión arterial y tabaquismo",
                        "Tiene alta probabilidad de perder calibración y discriminación porque la mayoría de los PRS fueron entrenados en cohortes europeas",
                        "Equivale en penetrancia y fuerza diagnóstica a una variante patogénica en LDLR",
                        "Es obligatorio por las guías actuales antes de indicar estatinas de intensidad moderada",
                    ],
                    1,
                    "El sesgo ancestral europeo de los estudios GWAS limita la portabilidad y calibración de los PRS en poblaciones latinoamericanas mestizas y africanas.",
                ),
                preg(
                    "Un paciente genotípicamente metabolizador normal de CYP2C19 ingresa con angina inestable tomando clopidogrel y omeprazol 40 mg diarios. ¿Qué concepto explica la disminución de actividad antiagregante?",
                    [
                        "Impronta genómica paterna",
                        "Mosaicismo germinal de línea somática",
                        "Fenoconversión por inhibición enzimática farmacológica concomitante",
                        "Anticipación genética multigeneracional",
                    ],
                    2,
                    "La fenoconversión ocurre cuando inhibidores exógenos (como omeprazol sobre CYP2C19) reducen la actividad metabólica real, imitando un genotipo lento.",
                ),
            ],
            "caso": {
                "titulo": "Consulta R4: genética germinal, cardiomiopatía y farmacogenómica en un mismo paciente",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en consulta externa de Medicina Interna a un varón de 49 años con antecedente de infarto agudo al miocardio hace 6 semanas tratado con stent farmacoactivo (en doble antiagregación con aspirina y clopidogrel), ecocardiograma con hipertrofia septal asimétrica de 19 mm no explicada por hipertensión leve y madre con cáncer de colon a los 44 años y tía materna con cáncer endometrial a los 50 años. Además, trae un reporte hospitalario antiguo con genotipo CYP2C19 *1/*2 (metabolizador intermedio). ¿Cuál es tu decisión farmacológica inmediata?",
                        "opciones": [
                            {"t": "Mantener clopidogrel porque *1/*2 conserva un alelo funcional y solo *2/*2 importa clínicamente", "ok": False, "ir": "n1", "fb": "Error: CPIC clasifica tanto a los metabolizadores intermedios (*1/*2) como a los lentos con riesgo incrementado de falla de clopidogrel y trombosis de stent en SCA/ICP."},
                            {"t": "Evaluar riesgo hemorrágico y sustituir clopidogrel por ticagrelor o prasugrel según guía CPIC, manteniendo aspirina", "ok": True, "ir": "n2", "fb": "Excelente decisión: en contexto de SCA/ICP reciente, CYP2C19 *1/*2 amerita cambiar a ticagrelor o prasugrel para proteger la permeabilidad del stent."},
                            {"t": "Suspender de inmediato toda antiagregación hasta repetir secuenciación de genoma completo", "ok": False, "ir": "n1", "fb": "Riesgo vital inaceptable: suspender la doble antiagregación a 6 semanas de un stent farmacoactivo precipita trombosis aguda del stent."},
                        ],
                    },
                    "n2": {
                        "texto": "Resuelto el ajuste antiagregante, decides abordar la hipertrofia septal de 19 mm y el historial oncológico materno. El paciente comenta que le da miedo 'salir con un gen malo' y trae una prueba comercial por internet que reporta una supuesta 'variante de riesgo de colon'. ¿Cómo estructuras el plan diagnóstico genético?",
                        "opciones": [
                            {"t": "Usar la prueba comercial como diagnóstico definitivo de síndrome de Lynch y solicitar colectomía preventiva", "ok": False, "ir": "n2", "fb": "Peligroso: las pruebas directas al consumidor tienen alta tasa de falsos positivos en variantes raras y jamás respaldan cirugía profiláctica sin validación clínica."},
                            {"t": "Brindar consejo genético pretest con consentimiento informado y solicitar evaluación dirigida por panel clínico acreditado para MCH y síndrome de Lynch (priorizando IHQ tumoral materna si está disponible)", "ok": True, "ir": "n3", "fb": "Enfoque ejemplar: consejo informado, validación clínica acreditada y estrategia dirigida por síndrome para ambas sospechas independientes."},
                            {"t": "Negar cualquier prueba genética porque los adultos mayores de 45 años ya no se benefician de tamizaje hereditario", "ok": False, "ir": "n2", "fb": "Falso: identificar una variante patogénica en MCH o Lynch en un paciente de 49 años modifica su vigilancia oncológica/cardiológica y beneficia a sus familiares en cascada."},
                        ],
                    },
                    "n3": {
                        "texto": "El panel clínico acreditado reporta una variante patogénica en MYBPC3 (compatible con MCH), ninguna variante patogénica en genes MMR pero sí una VUS en MSH2. El paciente tiene dos hermanos asintomáticos de 44 y 41 años. ¿Qué plan de comunicación y seguimiento ejecutas?",
                        "opciones": [
                            {"t": "Indicar prueba predictiva en cascada para MYBPC3 en sus hermanos, NO hacer prueba predictiva ni cirugía por la VUS en MSH2, y mantener vigilancia colonoscópica guiada por historia familiar", "ok": True, "ir": "fin", "fb": "Conducta de precisión impecable: cascada familiar solo para la variante patogénica (MYBPC3), prudencia frente a la VUS (MSH2) y prevención basada en fenotipo/historia familiar."},
                            {"t": "Realizar prueba predictiva familiar únicamente para la VUS en MSH2 e ignorar MYBPC3", "ok": False, "ir": "n3", "fb": "Inverso e incorrecto: nunca se hace cascada familiar para una VUS, mientras que la variante patogénica MYBPC3 sí tiene indicación formal de estudio familiar."},
                            {"t": "Compartir los resultados directamente con los hermanos por correo electrónico sin autorización del paciente", "ok": False, "ir": "n3", "fb": "Violación de confidencialidad y protección de datos sensibles: corresponde al paciente comunicar la información o autorizar explícitamente su contacto."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con estándar R4. Individualizaste la antiagregación por CPIC, validaste pruebas comerciales con paneles acreditados, respetaste la confidencialidad y manejaste con rigor la diferencia entre variante patogénica y VUS.",
                    },
                },
            },
            "guias": [
                {"nombre": "CPIC — Clinical Pharmacogenetics Implementation Consortium Guidelines", "anio": 2024, "url": "https://cpicpgx.org/guidelines/"},
                {"nombre": "ACMG — Recommendations for Reporting of Secondary Findings in Clinical Exome and Genome Sequencing (SF v3.2)", "anio": 2023, "url": "https://doi.org/10.1016/j.gim.2023.100866"},
                {"nombre": "AHA/ACC/AMSSM/HRS/PACES/SCMR — 2024 Guideline for the Management of Hypertrophic Cardiomyopathy", "anio": 2024, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001250"},
                {"nombre": "ESC — 2023 Guidelines for the Management of Cardiomyopathies", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37622657/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b2-inmunomodulacion-biologicos",
            "numero": 2,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Inmunomodulación y terapias biológicas avanzadas",
            "subtitulo": "Uso racional y monitoreo de seguridad de anticuerpos monoclonales, inhibidores JAK y terapias dirigidas en Medicina Interna",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Anticuerpos monoclonales bloqueando citocinas y receptores, señalización intracelular JAK-STAT, cribado de infecciones latentes y seguridad CV",
            "preguntaInicial": "Una mujer de 67 años con artritis reumatoide activa refractaria a metotrexato, tabaquismo activo, dislipidemia y serología anti-HBc positiva aislada requiere escalamiento terapéutico: ¿cómo decides entre anti-TNF, anti-IL-6 y un inhibidor JAK, y qué profilaxis e inmunizaciones indicas antes de la primera dosis?",
            "resumen": {
                "intro": "Los anticuerpos monoclonales, proteínas de fusión y pequeñas moléculas dirigidas como inhibidores JAK han transformado reumatología, gastroenterología y hematología. Para el internista R4 el reto no es memorizar sufijos, sino elegir la diana según fenotipo y comorbilidad, prevenir reactivaciones letales de tuberculosis o hepatitis B, vigilar riesgos cardiovasculares y trombóticos y sostener costos mediante biosimilares y monitoreo racional.",
                "secciones": [
                    {
                        "titulo": "Taxonomía mecanística de anticuerpos monoclonales y terapias dirigidas",
                        "rotulos": [
                            "Quiméricos a humanos",
                            "Vía Fc y semivida",
                            "Proteínas de fusión",
                            "Pequeñas moléculas orales",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-biologicos-jak",
                            "Arquitectura comparativa entre anticuerpos monoclonales extracelulares e inhibidores JAK intracelulares con prioridades de seguridad.",
                        ),
                        "puntos": [
                            "La estructura molecular de un biológico predice su inmunogenicidad, farmacocinética y perfil de seguridad. Los anticuerpos monoclonales van de quiméricos (-ximab: infliximab, rituximab) a humanizados (-zumab: tocilizumab, vedolizumab) y completamente humanos (-umab: adalimumab, secukinumab). En general, una mayor fracción murina incrementa el riesgo de reacciones infusionales agudas y la formación de anticuerpos neutralizantes que reducen la durabilidad de la respuesta clínica.",
                            "La región Fc de las inmunoglobulinas IgG1 media citotoxicidad celular dependiente de anticuerpos y activación del complemento, mecanismos esenciales en agentes depletadores como rituximab (anti-CD20). En cambio, certolizumab pegol es un fragmento Fab pegilado carente de Fc que evita el transporte placentario activo mediante el receptor neonatal FcRn, posicionándose como opción preferente en el embarazo cuando se requiere control anti-TNF con mínima exposición fetal en el tercer trimestre.",
                            "Las proteínas de fusión combinan el dominio extracelular de un receptor humano con la fracción Fc de IgG1, como etanercept (receptor soluble de TNF) y abatacept (CTLA-4-Ig modulador de coestimulación T). Etanercept carece de eficacia en enfermedad de Crohn y uveítis anterior recurrente, ilustrando que compartir una misma diana molecular no garantiza intercambiabilidad ni igual eficacia orgánica entre miembros de la misma clase.",
                            "Frente a los biológicos parenterales, los fármacos sintéticos dirigidos (inhibidores JAK, TYK2 y BTK) son moléculas pequeñas administradas por vía oral con semivida plasmática corta. Esta cinética facilita suspender rápidamente la inmunosupresión ante una infección aguda grave o cirugía programada, pero también conlleva riesgo de reactivación rápida al omitir dosis y exige vigilar cuidadosamente interacciones hepáticas y ajuste por función renal.",
                        ],
                    },
                    {
                        "titulo": "Ejes de citocinas clave en Medicina Interna y selección guiada por comorbilidad",
                        "rotulos": [
                            "TNF-alfa e IL-6",
                            "IL-17, IL-23 e IL-4/13",
                            "Células B: CD20 y BAFF",
                            "Selección por fenotipo",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-biologicos-jak-inmunomod",
                            "Neutralización extracelular de citocinas y receptores mediante anticuerpos monoclonales y bloqueo intracelular de la vía JAK-STAT.",
                        ),
                        "puntos": [
                            "El bloqueo de TNF-α es pilar en artritis reumatoide, espondiloartritis axial y enfermedad inflamatoria intestinal, pero debe evitarse en insuficiencia cardiaca sintomática NYHA III-IV, enfermedad desmielinizante central y lupus activo. Los antagonistas de IL-6R (tocilizumab, sarilumab) son muy eficaces en AR (incluso en monoterapia) y arteritis de células gigantes, aunque bloquean fiebre y síntesis hepática de PCR dificultando detectar sepsis temprana.",
                            "En enfermedades del eje Th17, los anti-IL-17 (secukinumab, ixekizumab) y anti-IL-23 (guselkumab, risankizumab) brindan excelente control en psoriasis y espondiloartritis; los anti-IL-17 pueden desencadenar o agravar EII y predisponen a candidiasis mucocutánea recurrente. En asma eosinofílica y patología tipo 2 grave destacan anti-IL-4Rα (dupilumab) y anti-IL-5 (mepolizumab, benralizumab).",
                            "Los agentes anti-CD20 (rituximab, obinutuzumab, ocrelizumab) son esenciales en vasculitis asociadas a ANCA, pénfigo vulgar, linfomas y esclerosis múltiple, aunque inducen hipogammaglobulinemia acumulativa y abolen la respuesta vacunal humoral durante meses. Belimumab (anti-BAFF) reduce brotes lúpicos con ahorro esteroideo, mientras que anifrolumab (anti-receptor de interferón tipo I) eleva la reactivación de herpes zóster.",
                            "La elección racional empareja mecanismo con manifestaciones extraarticulares y comorbilidades orgánicas: evita tocilizumab ante diverticulitis complicada reciente por riesgo de perforación colónica; en pacientes frágiles o con infecciones pulmonares recurrentes, abatacept o vedolizumab (selectivo de integrina α4β7 intestinal) ofrecen un perfil de infección sistémica notablemente más benigno que la inmunosupresión amplia.",
                        ],
                    },
                    {
                        "titulo": "Inhibidores JAK: selectividad enzimática, eficacia clínica y lecciones de ORAL Surveillance",
                        "rotulos": [
                            "Señalización JAK-STAT",
                            "Evidencia ORAL Surveillance",
                            "Riesgo CV, TEV y cáncer",
                            "Perfilamiento de riesgo",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-biologicos-jak",
                            "Criterios de selección segura y vigilancia de eventos cardiovasculares, trombóticos e infecciosos con inhibidores JAK.",
                        ),
                        "puntos": [
                            "Las cuatro quinasas JAK (JAK1, JAK2, JAK3 y TYK2) transducen señales de citocinas mediante factores STAT. Tofacitinib (JAK1/3) y baricitinib (JAK1/2) muestran alta eficacia comparable a anti-TNF en artritis reumatoide; moléculas más selectivas (upadacitinib, filgotinib o deucravacitinib TYK2 alostérico) buscan minimizar efectos fuera de blanco como citopenias relacionadas con JAK2.",
                            "El estudio de seguridad poscomercialización ORAL Surveillance (NEJM 2022) transformó las guías internacionales: en más de 4,300 pacientes con AR de 50 años o más y riesgo cardiovascular, tofacitinib no cumplió no inferioridad frente a anti-TNF en MACE (HR 1.33) ni en neoplasias malignas no cutáneas (HR 1.48), elevando además TEV, infecciones graves y herpes zóster.",
                            "En consecuencia, FDA, EMA y EULAR 2022/2023 restringen el uso preferente de inhibidores JAK en mayores de 65 años, fumadores o exfumadores de largo plazo, enfermedad aterosclerótica establecida o alto riesgo CV, antecedentes de cáncer o tromboembolia venosa, reservándolos solo para escenarios sin alternativas terapéuticas adecuadas.",
                            "Todo candidato a JAKi requiere evaluación basal y periódica de lípidos (JAKi y anti-IL-6 elevan LDL y HDL sin reflejar necesariamente mayor aterogénesis), biometría hemática, transaminasas, función renal para ajuste de dosis en baricitinib y vigilancia dermatológica. Ante disnea súbita o edema unilateral bajo JAKi debe descartarse inmediatamente tromboembolia venosa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 68 años con artritis reumatoide moderada, tabaquismo activo de 40 paquetes-año e hipertensión controlada falla a metotrexato. ¿Prefieres iniciar un inhibidor JAK o un biológico (ej. anti-TNF o abatacept) según EULAR y ORAL Surveillance?",
                            "respuesta": "Se prefiere evitar el inhibidor JAK como primera opción dirigida y optar por un biológico (como anti-TNF, abatacept o anti-IL-6R tras valorar comorbilidades), dado que la edad >=65 años y el tabaquismo intenso elevan significativamente el riesgo de MACE, neoplasia maligna y TEV con JAKi frente a anti-TNF.",
                        },
                    },
                    {
                        "titulo": "Cribado preterapéutico obligatorio: tuberculosis, hepatitis virales e inmunizaciones",
                        "rotulos": [
                            "Tuberculosis latente",
                            "Reactivación de VHB",
                            "VHC, VIH y oportunistas",
                            "Estrategia vacunal",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-biologicos-jak-inmunomod",
                            "Protocolo integral de tamizaje infeccioso pre-biológico para prevenir reactivación de tuberculosis y hepatitis B.",
                        ),
                        "puntos": [
                            "La reactivación de tuberculosis latente representa una complicación clásicamente prevenible, particularmente frecuente con anticuerpos anti-TNF (infliximab y adalimumab) e inhibidores JAK, y más grave en países endémicos como México. Antes de iniciar terapia dirigida se solicita historia de exposición, radiografía de tórax y prueba de liberación de interferón gamma (IGRA) o PPD; si se documenta infección latente sin enfermedad activa, se inicia profilaxis con isoniacida o esquemas cortos (rifapentina/isoniacida o rifampicina) y se espera al menos cuatro semanas antes de administrar el biológico.",
                            "La reactivación del virus de la hepatitis B (VHB) puede evolucionar a hepatitis fulminante y muerte. Conforme a la guía AGA 2025, todo candidato requiere obligatoriamente HBsAg, anti-HBc total y anti-HBs. El riesgo más alto (>10 %) ocurre con terapias anti-CD20 (rituximab) y esquemas oncológicos intensivos tanto en pacientes HBsAg positivos como en aquellos HBsAg negativos/anti-HBc positivos (infección resuelta), exigiendo profilaxis antiviral obligatoria con entecavir o tenofovir durante todo el tratamiento y hasta 12 a 18 meses después de suspender anti-CD20.",
                            "Debe completarse también tamizaje de VHC (anti-VHC con carga viral si positivo) y VIH previo a inmunosupresión intensa; la hepatitis C curada con antivirales de acción directa no contraindica biológicos. En esquemas combinados con dosis altas de esteroides (>=20 mg/día de prednisona por >=4 semanas), rituximab o ciclofosfamida, corresponde evaluar profilaxis contra Pneumocystis jirovecii con trimetoprima-sulfametoxazol. Antes de usar eculizumab o ravulizumab (inhibidores de C5), la vacunación antimeningocócica obligatoria y profilaxis antibiótica previenen meningitis fulminante.",
                            "El momento óptimo para inmunizar ocurre al menos dos a cuatro semanas antes de iniciar inmunosupresión, y especialmente antes de agentes depletadores de linfocitos B. Se recomiendan vacunas inactivadas contra influenza anual, neumococo conjugado, COVID-19, hepatitis B en susceptibles, VPH según edad y vacuna recombinante inactivada contra herpes zóster (indispensable en candidatos a JAKi o anifrolumab). Las vacunas de virus vivos atenuados (MMR, varicela, fiebre amarilla, zóster viva) están estrictamente contraindicadas durante terapia biológica o JAKi.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 59 años con vasculitis ANCA grave requiere inducción con rituximab y esteroides. Su panel viral reporta HBsAg negativo, anti-HBc total positivo y anti-HBs de 12 mUI/mL, con carga viral VHB indetectable. ¿Cuál es la conducta correcta?",
                            "respuesta": "Se trata de infección previa resuelta de VHB en paciente que recibirá terapia anti-CD20 (categoría de alto riesgo de reactivación >10 % según AGA 2025). Debe iniciarse profilaxis antiviral con entecavir o tenofovir al empezar rituximab y mantenerse al menos 12 a 18 meses tras la última infusión.",
                        },
                    },
                    {
                        "titulo": "Monitoreo longitudinal, toxicidades de clase e inmunogenicidad",
                        "rotulos": [
                            "Laboratorios seriados",
                            "Infecciones enmascaradas",
                            "Inmunogenicidad y TDM",
                            "Reacciones paradojales",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-biologicos-jak",
                            "Algoritmo de seguimiento longitudinal, manejo de pérdida de respuesta y reconocimiento de toxicidades atípicas.",
                        ),
                        "puntos": [
                            "El monitoreo periódico permite detectar toxicidad medular, hepática o metabólica antes de que provoque daño orgánico. En usuarios de inhibidores JAK o antagonistas de IL-6R se revisa biometría hemática (buscando neutropenia, linfopenia o caída de hemoglobina), transaminasas y perfil lipídico a las 4–12 semanas del inicio y luego cada 3–6 meses. Con rituximab conviene medir inmunoglobulinas séricas (IgG) antes de cada ciclo, porque niveles decrecientes predicen infecciones respiratorias bacterianas graves que podrían requerir inmunoglobulina de reemplazo.",
                            "Una alerta crítica en Medicina Interna es la sepsis enmascarada por anti-IL-6 (tocilizumab, sarilumab). Al bloquear la vía hepática de reactantes de fase aguda, estos fármacos mantienen la PCR en cifras normales o mínimas e impiden la aparición de fiebre aun ante neumonía bacteriana, bacteriemia o perforación gastrointestinal por diverticulitis. En cualquier paciente tratado con tocilizumab que refiera dolor abdominal, malestar inespecífico, taquicardia o deterioro cognitivo leve debe actuarse con alto índice de sospecha e imagen precoz sin tranquilizarse por una PCR baja.",
                            "Cuando un paciente pierde respuesta tras una mejoría inicial (falla secundaria), antes de cambiar empíricamente de clase conviene evaluar adherencia y medir niveles séricos valle y anticuerpos antifármaco (monitoreo terapéutico, especialmente útil con infliximab y adalimumab). Niveles bajos sin anticuerpos sugieren aclaramiento elevado y permiten intensificar dosis; niveles bajos con anticuerpos altos obligan a cambiar a otro miembro de la clase añadiendo inmunomodulador (metotrexato o tiopurina); niveles adecuados con enfermedad activa indican cambio de mecanismo (falla farmacodinámica).",
                            "El internista también debe reconocer reacciones inmunológicas paradójicas: psoriasis inducida por anti-TNF (generalmente palmoplantar o en cuero cabelludo), lupus inducido por fármacos con anti-dsDNA transitorio, hepatitis autoinmune-símil, citopenias tardías por rituximab o leucoencefalopatía multifocal progresiva (LMP) asociada rara vez a natalizumab o inmunodepresión profunda. Reconocer tempranamente un evento de clase evita perpetuar el agente causal y reduce morbilidad iatrogénica grave.",
                        ],
                    },
                    {
                        "titulo": "Uso racional, biosimilares y desescalamiento en remisión sostenida",
                        "rotulos": [
                            "Biosimilares e intercambiabilidad",
                            "Criterios de desescalamiento",
                            "Ahorro de esteroides",
                            "Manejo perioperatorio",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-biologicos-jak",
                            "Principios de medicina basada en valor para biológicos: adopción de biosimilares, transición segura y reducción escalonada.",
                        ),
                        "puntos": [
                            "Los biosimilares no son genéricos idénticos sino copias biológicas altamente similares que demuestran comparabilidad analítica, farmacocinética, clínica y de inmunogenicidad frente al producto de referencia. Su adopción institucional constituye una de las herramientas más efectivas para ampliar cobertura terapéutica y sostener el presupuesto hospitalario sin sacrificar eficacia ni seguridad. Numerosos ensayos de cambio único o múltiple (switch) confirman resultados equivalentes; comunicar el cambio con lenguaje claro previene el efecto nocebo y evita pérdidas subjetivas de eficacia.",
                            "En pacientes con remisión clínica sostenida durante al menos seis a doce meses sin esteroides, las guías internacionales promueven el desescalamiento gradual (tapering): primero reducir y suspender glucocorticoides, después espaciar el intervalo o disminuir dosis del biológico o JAKi manteniendo el DMARD convencional de base como metotrexato. La suspensión abrupta completa eleva el riesgo de recaída, pero el espaciamiento compartido disminuye costos, exposiciones infecciosas acumuladas y carga de inyecciones, manteniendo la capacidad de rescate rápido si reaparece actividad.",
                            "Durante el periodo perioperatorio de cirugías electivas mayores, las terapias biológicas suelen suspenderse una dosis o un ciclo de administración previo según semivida, reiniciándose aproximadamente catorce días después cuando la herida haya cicatrizado y no exista infección activa. En contraste, los inhibidores JAK se suspenden habitualmente tres a siete días antes de la cirugía debido a su corta semivida farmacológica y se reinstauran una vez confirmada recuperación cutánea e infecciosa favorable.",
                            "La sostenibilidad de la inmunomodulación avanzada depende de prescripción disciplinada por objetivos medibles (estrategia treat-to-target). Cada prescripción debe definir una meta objetiva (DAS28, CDAI, calprotectina fecal, endoscopia o índice SLEDAI) y un plazo explícito de reevaluación a las 12–24 semanas. Continuar indefinidamente un biológico costoso sin respuesta objetiva solo acumula toxicidad infecciosa, despoja de recursos al sistema y bloquea el acceso a pacientes que realmente se beneficiarían de esa terapia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Monitoreo de seguridad y riesgos clave por clase terapéutica",
                    "columnas": ["Clase / Ejemplo", "Riesgo distintivo principal", "Cribado y vigilancia obligatoria"],
                    "filas": [
                        ["Anti-TNF (infliximab, adalimumab)", "TB latente, IC NYHA III-IV, desmielinización", "IGRA/PPD + Rx tórax, VHB, vigilancia infecciones"],
                        ["Anti-IL-6R (tocilizumab)", "Perforación colónica, neutropenia, sepsis sin fiebre/PCR", "BH, PFH, lípidos; alerta por dolor abdominal"],
                        ["Anti-CD20 (rituximab)", "Reactivación grave VHB, hipogammaglobulinemia, respuesta vacunal nula", "HBsAg + anti-HBc (profilaxis obligatoria), IgG basal"],
                        ["Anti-IL-17 (secukinumab)", "Candidiasis mucocutánea, brote/aparición de EII", "Interrogar diarrea/EII previa antes de iniciar"],
                        ["JAKi (tofacitinib, upadacitinib)", "MACE, TEV, neoplasias (>=65 años/fumadores), herpes zóster", "Riesgo CV/cáncer, VHB/TB, BH/PFH/lípidos, vacuna zóster"],
                    ],
                },
                "banderas_rojas": [
                    "Descartar sepsis en un usuario de tocilizumab o sarilumab únicamente porque presenta temperatura normal o PCR sérica baja.",
                    "Iniciar rituximab en un paciente anti-HBc positivo sin profilaxis antiviral con entecavir o tenofovir.",
                    "Prescribir inhibidores JAK como primera línea dirigida en mayores de 65 años, fumadores intensos o alto riesgo CV/trombótico habiendo alternativas seguras.",
                    "Administrar vacunas de virus vivos atenuados durante tratamiento activo con anticuerpos monoclonales o inhibidores JAK.",
                ],
                "perlas": [
                    "Certolizumab carece de fracción Fc y presenta mínima transferencia placentaria, siendo opción preferente durante el embarazo cuando se requiere anti-TNF.",
                    "Etanercept funciona en artritis reumatoide pero fracasa en enfermedad de Crohn y uveítis anterior: la clase no garantiza igual eficacia orgánica.",
                    "En usuarios de anti-TNF con falla secundaria, los niveles valle y anticuerpos antifármaco distinguen falta de exposición de falla farmacodinámica.",
                    "Antes de iniciar terapia anti-CD20 actualiza todas las vacunas inactivadas posibles; tras la infusión, la respuesta humoral cae drásticamente durante meses.",
                    "El cambio a biosimilares acreditados requiere comunicación empática y transparente para prevenir pérdida subjetiva de eficacia por efecto nocebo.",
                    "La prevención de herpes zóster con vacuna recombinante inactivada es prioritaria antes de inhibidores JAK o anifrolumab.",
                ],
            },
            "guion": {
                "entrada": "Continuamos en Medicina Interna R4 con inmunomodulación y terapias biológicas avanzadas: cómo elegir la diana correcta, prevenir infecciones catastróficas, interpretar los hallazgos de seguridad de los inhibidores JAK y prescribir biológicos con alto valor clínico.",
                "puentes": [
                    "Empecemos revisando la arquitectura molecular que separa anticuerpos monoclonales, proteínas de fusión y pequeñas moléculas orales.",
                    "Ahora conectemos cada eje de citocinas con el fenotipo del paciente y las contraindicaciones orgánicas decisivas.",
                    "Analicemos la selectividad de los inhibidores JAK y cómo el estudio ORAL Surveillance redefinió su prescripción en adultos con riesgo cardiovascular o tabaquismo.",
                    "Repasemos el cribado preterapéutico innegociable: tuberculosis latente, reactivación de hepatitis B y calendario de vacunación segura.",
                    "Abordemos el monitoreo longitudinal, la sepsis silenciosa por anti-IL-6, la inmunogenicidad y el manejo guiado por niveles valle.",
                    "Finalicemos con biosimilares, prevención del efecto nocebo, conducta perioperatoria y desescalamiento responsable en remisión sostenida.",
                ],
                "cierre": "Prescribir inmunomodulación avanzada exige equilibrio entre control inflamatorio profundo y vigilancia proactiva de infecciones, trombosis, malignidad y sostenibilidad presupuestaria.",
            },
            "tarjetas": [
                card("¿Qué caracteriza a certolizumab pegol respecto a la transferencia placentaria en comparación con otros anti-TNF?", "Es un fragmento Fab pegilado sin fracción Fc; no se une activamente al receptor FcRn, por lo que su paso placentario es mínimo en el tercer trimestre."),
                card("¿En qué dos condiciones inflamatorias carece de eficacia etanercept pese a bloquear TNF?", "En enfermedad de Crohn (EII) y uveítis anterior recurrente, donde se prefieren anticuerpos monoclonales anti-TNF completos."),
                card("¿Por qué los antagonistas de IL-6R (tocilizumab) exigen máxima sospecha clínica ante dolor abdominal o malestar inespecífico?", "Suprimen fiebre y producción hepática de PCR pudiendo enmascarar sepsis grave y además aumentan el riesgo de perforación colónica/diverticulitis."),
                card("¿Qué patología contraindica o desaconseja el uso de inhibidores de IL-17 (secukinumab, ixekizumab)?", "Enfermedad inflamatoria intestinal (Crohn o colitis ulcerosa), ya que pueden desencadenar o agravar brotes intestinales."),
                card("¿Cuáles fueron los principales hallazgos de seguridad del estudio ORAL Surveillance con tofacitinib frente a anti-TNF?", "No alcanzó no inferioridad en MACE ni en neoplasias malignas no cutáneas, con mayor riesgo de TEV, infecciones graves y zóster, sobre todo en >=65 años o fumadores."),
                card("¿Qué tres marcadores de hepatitis B deben solicitarse obligatoriamente antes de iniciar rituximab o anti-TNF?", "HBsAg, anti-HBc total y anti-HBs para identificar infección crónica o previa resuelta y determinar profilaxis antiviral."),
                card("¿Cuánto tiempo se prolonga la profilaxis antiviral de VHB tras suspender rituximab en un paciente anti-HBc positivo?", "Se mantiene durante toda la terapia y al menos 12 a 18 meses después de la última infusión de anti-CD20 (guía AGA 2025)."),
                card("¿Qué riesgo infeccioso obliga a vacunación meningocócica previa antes de iniciar eculizumab o ravulizumab?", "Infección invasiva o meningitis fulminante por Neisseria meningitidis derivada del bloqueo del complemento C5."),
                card("En pérdida secundaria de respuesta a infliximab, ¿qué significa nivel sérico valle bajo con anticuerpos antifármaco altos?", "Inmunogenicidad neutralizante: conviene cambiar a otro fármaco de la clase (o mecanismo) asociando un inmunomodulador como metotrexato."),
                card("¿Qué tipo de vacunas están estrictamente contraindicadas durante terapia activa con biológicos o inhibidores JAK?", "Las vacunas de virus vivos atenuados (MMR, varicela, fiebre amarilla, zóster viva); sí se indican las vacunas inactivadas o recombinantes."),
                card("¿Qué estrategia psicológica y comunicativa previene la pérdida subjetiva de eficacia al cambiar a un biosimilar?", "Explicar con transparencia y confianza la equivalencia clínica demostrada para prevenir el efecto nocebo."),
                card("¿Cómo difiere la pausa perioperatoria habitual entre un biológico parenteral y un inhibidor JAK oral?", "Los biológicos suelen omitirse un ciclo previo según semivida; los JAKi se suspenden 3 a 7 días antes por su semivida corta y se reinician al cicatrizar."),
            ],
            "preguntas": [
                preg(
                    "Una paciente de 34 años con artritis psoriásica activa y antecedente confirmado de enfermedad de Crohn en remisión requiere escalar terapia biológica. ¿Cuál de las siguientes clases está contraindicada o debe evitarse?",
                    [
                        "Anticuerpo monoclonal anti-TNF (ej. adalimumab)",
                        "Inhibidor de IL-17A (ej. secukinumab)",
                        "Anticuerpo anti-IL-23 (ej. guselkumab o risankizumab)",
                        "Anticuerpo anti-IL-12/23 (ustekinumab)",
                    ],
                    1,
                    "Los inhibidores de IL-17 se asocian a aparición o exacerbación grave de enfermedad inflamatoria intestinal y deben evitarse en pacientes con Crohn.",
                ),
                preg(
                    "Un paciente tratado con tocilizumab mensual acude a urgencias con dolor abdominal en fosa iliaca izquierda, taquicardia de 112 lpm, temperatura de 37.0 °C y PCR de 0.3 mg/dL. ¿Cuál es la conducta correcta?",
                    [
                        "Dar de alta con analgésico porque la PCR normal descarta infección bacteriana complicada",
                        "Realizar tomografía computarizada abdominal urgente y evaluar sepsis/perforación diverticular, pues anti-IL-6 bloquea la fiebre y la PCR",
                        "Administrar una dosis extra de tocilizumab para controlar la inflamación intestinal",
                        "Atribuir los síntomas exclusivamente a gastritis por AINEs sin estudios de imagen",
                    ],
                    1,
                    "El bloqueo del receptor de IL-6 inhibe la síntesis hepática de PCR y la respuesta febril, además de incrementar el riesgo de perforación colónica.",
                ),
                preg(
                    "Un varón de 66 años con artritis reumatoide grave, hipertenso, extabaquista intenso y antecedente de IAM hace 4 años precisa escalamiento tras falla a metotrexato. Según EULAR 2022/2023 y ORAL Surveillance, ¿qué conducta es más segura?",
                    [
                        "Preferir tofacitinib en monoterapia como primera opción por encima de cualquier biológico",
                        "Priorizar un biológico con mejor perfil CV/neoplásico (ej. anti-TNF o abatacept) reservando inhibidores JAK solo si no existen alternativas adecuadas",
                        "Iniciar dosis dobles de inhibidor JAK junto con ácido acetilsalicílico sin evaluar riesgo",
                        "Suspender definitivamente todo control de la artritis reumatoide para evitar eventos adversos",
                    ],
                    1,
                    "En >=65 años, fumadores/exfumadores o pacientes con enfermedad cardiovascular previa, ORAL Surveillance mostró más MACE y cáncer con tofacitinib frente a anti-TNF.",
                ),
                preg(
                    "Un paciente candidato a infliximab por colitis ulcerosa presenta prueba IGRA positiva, ausencia de síntomas respiratorios y radiografía de tórax normal. ¿Cuál es la secuencia correcta?",
                    [
                        "Iniciar infliximab inmediatamente y evaluar quimioprofilaxis al año siguiente",
                        "Descartar enfermedad tuberculosa activa, iniciar terapia de infección latente (ej. isoniacida o esquema corto) y esperar al menos 4 semanas antes de infundir infliximab",
                        "Contraindicar de por vida cualquier inmunosupresión o tratamiento biológico",
                        "Administrar vacuna BCG intradérmica como refuerzo previo a la primera infusión",
                    ],
                    1,
                    "La tuberculosis latente exige descartar enfermedad activa e iniciar profilaxis antes de anti-TNF; la BCG está contraindicada en adultos inmunocomprometidos.",
                ),
                preg(
                    "Mujer de 48 años en tratamiento con infliximab por enfermedad de Crohn recae clínicamente tras 14 meses de buena respuesta. Se miden niveles valle resultando indetectables con títulos altos de anticuerpos anti-infliximab. ¿Qué ajuste corresponde?",
                    [
                        "Cambiar a otro anti-TNF añadiendo inmunomodulador concomitante (o cambiar de clase biológica según contexto)",
                        "Continuar exactamente igual sin modificar fármaco ni dosis",
                        "Suspender toda vigilancia endoscópica y añadir solo probióticos",
                        "Duplicar la velocidad de infusión para saturar los anticuerpos circulantes",
                    ],
                    0,
                    "Niveles bajos con anticuerpos altos indican inmunogenicidad neutralizante; escalar la misma dosis suele fallar y se debe cambiar fármaco/clase valorando inmunomodulador.",
                ),
                preg(
                    "¿Cuál de las siguientes vacunas SÍ puede y debe administrarse a un paciente de 55 años que iniciará upadacitinib en dos semanas?",
                    [
                        "Vacuna viva atenuada contra herpes zóster",
                        "Vacuna recombinante inactivada contra herpes zóster y vacuna neumocócica conjugada",
                        "Vacuna contra fiebre amarilla en dosis completa de mantenimiento",
                        "Vacuna triple viral (MMR) como refuerzo rutinario previo a JAKi",
                    ],
                    1,
                    "Las vacunas inactivadas/recombinantes (zóster recombinante, neumococo, influenza) son seguras y prioritarias; las vivas atenuadas están contraindicadas bajo JAKi.",
                ),
                preg(
                    "Un paciente con linfoma B recibirá esquema R-CHOP (con rituximab). Tiene HBsAg negativo, anti-HBc total positivo y ADN-VHB indetectable. ¿Por qué requiere entecavir o tenofovir profiláctico?",
                    [
                        "Porque rituximab suprime CD20 y confiere alto riesgo (>10 %) de reactivación de VHB incluso en infección resuelta",
                        "Porque todos los pacientes con linfoma padecen coinfección obligatoria por hepatitis C",
                        "Para potenciar la respuesta citotóxica antineoplásica del rituximab",
                        "Únicamente si las transaminasas se encuentran triplicadas al momento del diagnóstico",
                    ],
                    0,
                    "Los anticuerpos anti-CD20 generan alto riesgo de reactivación fulminante de VHB en portadores HBsAg(-) anti-HBc(+), requiriendo profilaxis antiviral sistemática.",
                ),
                preg(
                    "Un hospital público sustituye adalimumab de referencia por su biosimilar aprobado en pacientes estables con artritis reumatoide. Tras la transición, dos pacientes refieren 'sentir menos efecto' sin cambios objetivos en articulaciones tumefactas ni PCR. ¿Cuál es la explicación más probable?",
                    [
                        "Inestabilidad química universal de todos los productos biosimilares aprobados",
                        "Efecto nocebo asociado a expectativas negativas sobre el cambio de marca",
                        "Inducción inmediata de anticuerpos neutralizantes en menos de 24 horas",
                        "Deficiencia enzimática hereditaria de CYP2D6 en ambos pacientes",
                    ],
                    1,
                    "El efecto nocebo explica recaídas sintomáticas subjetivas sin correlato inflamatorio tras el cambio a un biosimilar; la educación empática reduce notablemente su frecuencia.",
                ),
            ],
            "caso": {
                "titulo": "Comité terapéutico R4: escalamiento biológico seguro en paciente compleja",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Evalúas a una mujer de 67 años con artritis reumatoide seropositiva altamente activa (DAS28 5.9) pese a dosis óptima de metotrexato y esteroides intermitentes. Tiene tabaquismo activo de 35 paquetes-año, hipertensión, dislipidemia y antecedente familiar de cáncer de colon. En la discusión, un residente propone iniciar un inhibidor JAK oral por comodidad. ¿Qué decides?",
                        "opciones": [
                            {"t": "Aprobar el inhibidor JAK como primera opción porque la vía oral carece de riesgos vasculares o neoplásicos", "ok": False, "ir": "n1", "fb": "Incorrecto: ORAL Surveillance demostró exceso de MACE, neoplasias y TEV con tofacitinib frente a anti-TNF en mayores de 65 años y fumadores."},
                            {"t": "Desaconsejar el inhibidor JAK como primera elección dirigida y proponer un biológico (ej. abatacept o anti-TNF/anti-IL-6R tras cribado) junto con cese tabáquico", "ok": True, "ir": "n2", "fb": "Razonamiento impecable conforme a EULAR 2022/2023 y evidencia de seguridad CV/oncológica."},
                            {"t": "Mantener indefinidamente prednisona 20 mg/día para evitar el costo de cualquier biológico", "ok": False, "ir": "n1", "fb": "Inaceptable: los esteroides crónicos a dosis altas generan mayor mortalidad infecciosa, fracturas y riesgo cardiovascular sin alcanzar remisión estructural."},
                        ],
                    },
                    "n2": {
                        "texto": "Solicitas el cribado preterapéutico obligatorio. El resultado reporta: IGRA negativo, radiografía de tórax limpia, VIH negativo, anti-VHC negativo, HBsAg negativo, anti-HBc total positivo y anti-HBs de 18 mUI/mL. La paciente también pregunta por vacunas antes de empezar. ¿Cómo procedes?",
                        "opciones": [
                            {"t": "Iniciar biológico sin monitoreo porque HBsAg negativo excluye por completo cualquier riesgo de hepatitis B", "ok": False, "ir": "n2", "fb": "Error grave: HBsAg(-) con anti-HBc(+) indica infección previa resuelta con ADN cccDNA latente capaz de reactivarse bajo inmunosupresión."},
                            {"t": "Determinar carga viral ADN-VHB, estratificar riesgo según el biológico elegido (si anti-TNF/abatacept: profilaxis o vigilancia estrecha cada 1–3 meses según AGA 2025; si anti-CD20: profilaxis obligatoria) y actualizar vacunas inactivadas (influenza, neumococo, zóster recombinante)", "ok": True, "ir": "n3", "fb": "Protocolo completo de seguridad pre-biológico y vacunación adecuada sin virus vivos."},
                            {"t": "Aplicar vacuna viva atenuada de herpes zóster y comenzar simultáneamente rituximab esa misma tarde", "ok": False, "ir": "n2", "fb": "Peligroso: las vacunas vivas están contraindicadas bajo inmunosupresión y rituximab exige profilaxis antiviral obligatoria ante anti-HBc(+)."},
                        ],
                    },
                    "n3": {
                        "texto": "Se inicia un biosimilar de adalimumab junto con metotrexato y se logra remisión sostenida (DAS28 2.1) durante 12 meses. Un año después presenta fiebre persistente y pérdida de peso mientras su vecina le sugiere suspender todo de golpe. ¿Cuál es la conducta clínica de alta especialidad?",
                        "opciones": [
                            {"t": "Suspender temporalmente el biológico ante fiebre sin foco, investigar activamente infecciones oportunistas y TB de nueva exposición, y no asumir que todo es brote reumático", "ok": True, "ir": "fin", "fb": "Conducta de máxima seguridad: ante síntomas B o fiebre bajo anti-TNF siempre se descarta primero infección grave/TB/neoplasia antes de atribuir recaída articular."},
                            {"t": "Aumentar al doble la frecuencia del anti-TNF suponiendo reactivación reumática", "ok": False, "ir": "n3", "fb": "Muy peligroso: escalar inmunosupresión en un paciente con fiebre y pérdida de peso puede precipitar tuberculosis diseminada o sepsis mortal."},
                            {"t": "Indicar que ignore la fiebre porque los biosimilares siempre causan febrícula inofensiva", "ok": False, "ir": "n3", "fb": "Falso y riesgoso: ningún biosimilar aprobado produce fiebre persistente con pérdida de peso como efecto esperado benigno."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con excelencia R4. Aplicaste estratificación de riesgo cardiovascular/oncológico post-ORAL Surveillance, cribado completo de VHB/TB, vacunación recombinante y vigilancia vigilante de infecciones oportunistas.",
                    },
                },
            },
            "guias": [
                {"nombre": "EULAR — Recommendations for the Management of Rheumatoid Arthritis (2022/2023 Update)", "anio": 2023, "url": "https://ard.bmj.com/content/82/1/3"},
                {"nombre": "EULAR — Safety of Synthetic and Biological DMARDs: Systematic Literature Review", "anio": 2023, "url": "https://ard.bmj.com/content/82/2/107"},
                {"nombre": "NEJM — Cardiovascular and Cancer Risk with Tofacitinib in Rheumatoid Arthritis (ORAL Surveillance)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35045293/"},
                {"nombre": "AGA — Clinical Practice Guideline on Prevention and Treatment of Hepatitis B Virus Reactivation", "anio": 2025, "url": "https://pubmed.ncbi.nlm.nih.gov/39875508/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b2-microbioma-medicina-traslacional",
            "numero": 3,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Microbioma, inflamación crónica y medicina traslacional",
            "subtitulo": "Trasplante de microbiota fecal en C. difficile recurrente, disbiosis sistémica y evaluación crítica de biomarcadores emergentes",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Epitelio intestinal con microbiota luminal, disbiosis y translocación vascular, TMF regulado y validación de biomarcadores",
            "preguntaInicial": "Un varón de 72 años con tres episodios documentados de infección por Clostridioides difficile en los últimos cuatro meses te pregunta si debe recibir trasplante de microbiota fecal, además de mostrar un estudio comercial 'de microbioma y biomarcadores de longevidad': ¿qué indicación formal sustenta la evidencia y cómo evalúas críticamente los biomarcadores emergentes?",
            "resumen": {
                "intro": "El microbioma y los biomarcadores multi-ómicos despiertan enorme entusiasmo, pero persiste una brecha amplia entre asociación traslacional y beneficio clínico probado. El internista R4 debe distinguir la intervención madura —trasplante de microbiota fecal (TMF) y bioterapéuticos vivos en Clostridioides difficile recurrente— del ruido comercial basado en estudios no causales, integrando fisiopatología mucosal, guía AGA 2024 y criterios FDA-NIH BEST.",
                "secciones": [
                    {
                        "titulo": "Microbioma intestinal, barrera epitelial e inflamación crónica de bajo grado",
                        "rotulos": [
                            "Diversidad y resistencia",
                            "Ácidos grasos cadena corta",
                            "Ácidos biliares y esporas",
                            "Translocación e inflamación",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-microbioma-tmf",
                            "Integración entre ecología microbiana, TMF en C. difficile recurrente y criterios de validación de biomarcadores traslacionales.",
                        ),
                        "puntos": [
                            "El microbioma intestinal opera como un órgano metabólico e inmunitario cuya alta diversidad ecológica confiere 'resistencia a la colonización' mediante competencia por nutrientes, producción de bacteriocinas y estímulo constante de la capa de moco y péptidos antimicrobianos. Los antibióticos de amplio espectro, inhibidores de bomba de protones y hospitalizaciones prolongadas colapsan esta diversidad abriendo nichos para patógenos oportunistas.",
                            "La fermentación anaerobia de fibra dietética por comensales como Faecalibacterium prausnitzii o Roseburia produce ácidos grasos de cadena corta (AGCC): acetato, propionato y butirato. El butirato nutre directamente al colonocito, refuerza las uniones estrechas epiteliales (claudinas y ocludinas) e induce linfocitos T reguladores locales mediante inhibición de histona deacetilasas, amortiguando la inflamación mucosa y sistémica.",
                            "Los ácidos biliares primarios (como el taurocolato) estimulan activamente la germinación de esporas de C. difficile; bacterias comensales capaces de realizar 7α-deshidroxilación los transforman en ácidos biliares secundarios (desoxicólico y litocólico) que inhiben la germinación y crecimiento vegetativo del patógeno. Su depleción antibiótica explica por qué las recurrencias ocurren con tanta frecuencia tras vancomicina o metronidazol.",
                            "Cuando la disbiosis adelgaza la capa de moco y altera la barrera epitelial, fragmentos bacterianos como lipopolisacárido (LPS) y peptidoglicanos alcanzan la circulación portal activando receptores tipo Toll (TLR4) en macrófagos hepáticos y tejido adiposo. Esta endotoxemia metabólica de bajo grado alimenta resistencia insulínica, progresión de esteatohepatitis, disfunción endotelial y síndrome de caquexia-fragilidad.",
                        ],
                    },
                    {
                        "titulo": "Disbiosis y límites causales en estudios de asociación y secuenciación",
                        "rotulos": [
                            "16S rRNA vs metagenómica",
                            "Causalidad inversa",
                            "Confusión residual",
                            "Heterogeneidad de cohortes",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-microbioma-tmf-biomarcadores",
                            "Epitelio intestinal íntegro vs disbiosis con pérdida de barrera, paso de metabolitos/biomarcadores y efecto en microcirculación sistémica.",
                        ),
                        "puntos": [
                            "Evaluar estudios de microbioma exige identificar primero la plataforma técnica. La secuenciación del gen 16S rRNA solo clasifica taxonomía hasta nivel de género a bajo costo sin medir capacidad funcional; la metagenómica shotgun secuencia ADN total (identificando especies, cepas, hongos, fagos y genes de resistencia), mientras que la metabolómica y metatranscriptómica reflejan actividad funcional real del ecosistema.",
                            "Casi toda la literatura que vincula disbiosis con obesidad, diabetes tipo 2, depresión o aterosclerosis procede de estudios transversales vulnerables a causalidad inversa. Que un paciente con insuficiencia cardiaca o cirrosis descompensada exhiba menor diversidad microbiana no prueba causalidad: la congestión esplácnica, isquemia mucosa, dieta hospitalaria y hospitalizaciones previas alteran secundariamente la flora, invirtiendo la dirección aparente del efecto.",
                            "La confusión residual en estos estudios suele ser masiva y rara vez se controla por completo: edad, índice de masa corporal, fibra dietética, tránsito intestinal (escala de Bristol), consumo de alcohol, metformina, estatinas, inhibidores de bomba de protones y exposición previa a antibióticos modifican profundamente el microbioma. Sin ajuste estricto o ensayos aleatorizados, las firmas bacterianas operan como marcadores inespecíficos de enfermedad crónica.",
                            "Además, numerosos reportes analizan datos composicionales (porcentajes relativos que suman 100 %), donde el aumento de una bacteria obliga aritméticamente a la caída de otra sin medir carga absoluta real. Revisar tamaño muestral, controles pareados geográficamente, validación independiente y reproducibilidad interlaboratorio evita prescribir dietas restrictivas, probióticos empíricos o suplementos costosos carentes de evidencia.",
                        ],
                    },
                    {
                        "titulo": "Trasplante de microbiota fecal y productos vivos bioterapéuticos en C. difficile",
                        "rotulos": [
                            "Evidencia AGA 2024",
                            "Indicación y ventana",
                            "Vías y productos aprobados",
                            "Inmunosupresión selectiva",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-microbioma-tmf",
                            "Algoritmo clínico basado en AGA 2024 e IDSA/SHEA para TMF y productos vivos bioterapéuticos en ICD recurrente.",
                        ),
                        "puntos": [
                            "La infección recurrente por Clostridioides difficile (ICD) constituye la única indicación clínica plenamente consolidada para TMF, logrando curación sostenida de 80 a 90 % tras fallas antibióticas repetidas. La guía AGA 2024 recomienda condicionalmente terapias basadas en microbiota (TMF convencional o productos vivos estandarizados) al completar antibióticos estándar en adultos inmunocompetentes con al menos dos recurrencias o alto riesgo.",
                            "El TMF jamás reemplaza al antibiótico en la fase aguda: primero se controla la infección con fidaxomicina (preferente por menor recurrencia según IDSA/SHEA 2021) o vancomicina oral (con o sin pauta decreciente/pulsada) y se administra tras 24–48 horas de lavado para proteger la comunidad infundida. En ICD fulminante refractaria sin opción quirúrgica inmediata, AGA contempla TMF de rescate en centros especializados.",
                            "Los productos vivos bioterapéuticos estandarizados —suspensiones rectales de consorcios filtrados (Rebyota) y cápsulas orales purificadas de esporas Firmicutes (Vowst)— reducen marcadamente las recurrencias frente a placebo y superan barreras logísticas de preparación artesanal o colonoscopia obligatoria, aunque su disponibilidad y elevado costo aún limitan su cobertura rutinaria en sistemas públicos.",
                            "En inmunosupresión leve o moderada (como trasplante sólido estable o biológicos convencionales), la guía AGA 2024 admite TMF convencional individualizado tras fracaso antibiótico. En cambio, en inmunosupresión grave (neutropenia profunda <500 células/µL, trasplante alogénico reciente de médula ósea o EICH severa) debe evitarse por el riesgo letal de translocación bacteriana y sepsis.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 69 años inmunocompetente presenta su tercera recurrencia de infección por C. difficile (cuatro episodios en 5 meses). Está terminando 14 días de vancomicina oral. ¿Cuál es el momento y requisito correcto para ofrecer TMF o un producto vivo bioterapéutico?",
                            "respuesta": "Está formalmente indicada una terapia basada en microbiota fecal (guía AGA 2024). Debe administrarse tras finalizar el curso antibiótico con un lavado breve (24–48 h) sin antibióticos activos concomitantes, evitando también antibióticos no esenciales posteriores y utilizando material de banco regulado con cribado estricto.",
                        },
                    },
                    {
                        "titulo": "Seguridad del TMF, cribado de donantes y fronteras fuera de C. difficile",
                        "rotulos": [
                            "Cribado estricto donantes",
                            "Alertas de bacteriemia",
                            "Regulación y bancos",
                            "Indicaciones en estudio",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-microbioma-tmf-biomarcadores",
                            "Barrera epitelial y mecanismos de riesgo por patógenos resistentes en TMF mal cribado frente a restauración ecológica segura.",
                        ),
                        "puntos": [
                            "Aunque el TMF suele tolerarse bien —predominando distensión abdominal, cólicos transitorios y cambios leves del hábito intestinal—, no es un procedimiento inocuo. En 2019 y 2020 la FDA documentó casos de bacteriemia letal por Escherichia coli productora de betalactamasas de espectro extendido (BLEE) y transmisión de E. coli enteropatógena y productora de toxina Shiga atribuibles a heces de donantes insuficientemente tamizados. Por ello, preparar infusiones 'caseras' o usar donantes improvisados fuera de protocolo está terminantemente contraindicado.",
                            "Un banco seguro de microbiota aplica cribado clínico y microbiológico equivalente al de un banco de sangre: historial de viajes, ausencia de antibióticos recientes, obesidad mórbida, enfermedades autoinmunes, neoplasias o trastornos metabólicos transmisibles; serologías para VIH, hepatitis A/B/C y sífilis; y pruebas moleculares fecales para C. difficile, parásitos, enteropatógenos, bacterias multidrogorresistentes (BLEE, carbapenemasas, ERV, SARM) y virus respiratorios o entéricos emergentes. Cada muestra requiere cuarentena, trazabilidad por lote y farmacovigilancia activa postransplante.",
                            "Fuera de la infección recurrente por C. difficile, la guía AGA 2024 no recomienda TMF en práctica clínica rutinaria para colitis ulcerosa, enfermedad de Crohn, pouchitis, síndrome de intestino irritable, síndrome metabólico ni erradicación de bacterias multirresistentes. En todas estas patologías los resultados han sido modestos, variables entre donantes ('efecto superdonante') o transitorios, por lo que su empleo debe restringirse estrictamente a ensayos clínicos aprobados por comité de ética e investigación con consentimiento informado específico.",
                            "Una frontera emergente apasionante es la interacción entre microbioma intestinal y respuesta a inmunoterapia oncológica con inhibidores de puntos de control inmunitario (anti-PD-1/PD-L1). Estudios observacionales muestran que antibióticos recientes de amplio espectro deterioran la supervivencia en melanoma o cáncer pulmonar, y pequeños ensayos fase I/II evalúan TMF para superar resistencia a anti-PD-1. Aún así, se requiere cautela metodológica antes de convertir estos hallazgos traslacionales tempranos en recomendaciones asistenciales universales.",
                        ],
                    },
                    {
                        "titulo": "Biomarcadores emergentes en medicina traslacional: taxonomía FDA-NIH BEST",
                        "rotulos": [
                            "Categorías BEST",
                            "Validez analítica",
                            "Validez clínica",
                            "Utilidad clínica real",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-microbioma-tmf",
                            "Embudo de validación traslacional para biomarcadores emergentes: de la validez analítica a la utilidad clínica probada.",
                        ),
                        "puntos": [
                            "El marco conjunto FDA-NIH BEST (Biomarkers, EndpointS, and other Tools) ordena el lenguaje traslacional en siete categorías precisas que el internista no debe confundir: susceptibilidad/riesgo, diagnóstico, monitoreo, pronóstico, predictivo (identifica quién responde diferencialmente a una terapia), farmacodinámico/respuesta y seguridad. Confundir un biomarcador pronóstico (que anuncia peor desenlace bajo cualquier manejo) con uno predictivo (que justifica elegir un fármaco concreto) es una fuente recurrente de errores de interpretación en artículos científicos.",
                            "Antes de adoptar un biomarcador emergente —sea citocina inflamatoria, microARN, firma proteómica, ADN tumoral circulante (ctDNA) o metabolito como TMAO— debe superar tres peldaños escalonados e innegociables. El primero es la validez analítica: exactitud, precisión, reproducibilidad interlaboratorio, límites de detección y estabilidad preanalítica. Un ensayo con gran variabilidad técnica entre lotes o afectado por ayuno, hora de toma o hemólisis jamás podrá sostener decisiones individuales consistentes en hospitalización.",
                            "El segundo peldaño es la validez clínica: la capacidad del biomarcador de asociarse consistentemente con la enfermedad o desenlace en cohortes independientes de validación externa. Aquí se exige reportar no solo p < 0.05 o sensibilidad/especificidad aisladas, sino área bajo la curva ROC (discriminación), curvas de calibración (correspondencia entre probabilidad predicha y observada), incremento real sobre modelos clínicos basales (ej. índice C o análisis de curvas de decisión) y puntos de corte fijados a priori.",
                            "El tercer y más exigente peldaño es la utilidad clínica: demostrar que guiar una decisión médica con el biomarcador mejora desenlaces centrados en el paciente (mortalidad, hospitalizaciones, toxicidad o calidad de vida) o ahorra recursos sin daño, idealmente mediante un ensayo aleatorizado o estudio de impacto prospectivo. La inmensa mayoría de los biomarcadores publicados se estancan entre descubrimiento y validez clínica inicial, generando sobreutilización diagnóstica y ansiedad si se introducen prematuramente al catálogo hospitalario.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un estudio de cohorte retrospectiva (n=180) reporta que un nuevo panel sérico de 14 metabolitos tiene AUC 0.91 para predecir reingreso por insuficiencia cardiaca tras evaluar 400 candidatos en la misma muestra sin cohorte externa. ¿Qué limitaciones metodológicas impiden adoptarlo hoy?",
                            "respuesta": "Padece alto riesgo de sobreajuste (muchas variables candidatas frente a pocos eventos), ausencia de validación externa, carencia de métricas de calibración y falta de demostración de utilidad clínica incremental sobre variables simples (como NT-proBNP y escalas clínicas validadas). No debe adoptarse en práctica clínica.",
                        },
                    },
                    {
                        "titulo": "Lectura crítica de multi-ómica, sesgo de sobreajuste y traslación responsable",
                        "rotulos": [
                            "Maldición dimensionalidad",
                            "Criterios TRIPOD+AI",
                            "Biomarcadores prometedores",
                            "Juicio clínico en piso",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-microbioma-tmf",
                            "Lista crítica de verificación para trasladar firmas multi-ómicas y biopsia líquida del laboratorio al cuidado del paciente.",
                        ),
                        "puntos": [
                            "Las plataformas multi-ómicas (proteómica, metabolómica, transcriptómica y epigenética) generan miles de mediciones por muestra en cohortes frecuentemente pequeñas, creando un escenario ideal para el sobreajuste (overfitting) y falsos descubrimientos por comparaciones múltiples. Sin corrección estricta de tasa de falsos descubrimientos (FDR), validación cruzada anidada y replicación en una población externa geográficamente distinta, un modelo aparente de 95 % de precisión suele desplomarse cerca del azar al probarse en pacientes reales.",
                            "En el ámbito de la investigación traslacional moderna, la guía TRIPOD+AI (2024) y los estándares STARD/REMARK exigen transparencia total en selección de participantes, manejo de datos faltantes, selección de predictores, calibración, análisis de sesgos por subgrupos demográficos y disponibilidad de código o modelo. Revisar estos elementos protege al servicio de Medicina Interna de financiar pruebas de alto costo impulsadas por mercadotecnia académica con evidencia inmadura o no reproducible en hospitales latinoamericanos.",
                            "A la par del escepticismo saludable, conviene reconocer biomarcadores emergentes que sí transitan sólidamente hacia utilidad clínica: ADN tumoral circulante (ctDNA) para enfermedad mínima residual en cáncer colorrectal resecado, cadenas ligeras de neurofilamento (NfL) en enfermedades neurodegenerativas y desmielinizantes, relación soluble Flt-1/PlGF en sospecha de preeclampsia y biomarcadores plasmáticos de tau fosforilada (p-tau217) en diagnóstico biológico de Alzheimer. Su éxito comparte un rasgo común: estandarización analítica, validación multicéntrica y cambio claro de conducta.",
                            "Como líder clínico R4, tu papel frente a la ola de medicina traslacional consiste en mantener curiosidad científica combinada con disciplina metodológica. Antes de incorporar cualquier prueba de microbioma comercial, perfil de citocinas o puntaje multi-ómico, plantea cuatro preguntas elementales: ¿tiene validez analítica reproducible?, ¿aporta discriminación y calibración adicionales sobre lo que ya mido?, ¿qué acción terapéutica específica cambiará según el resultado? y ¿justifica su costo-oportunidad frente a las necesidades prioritarias de mis pacientes?",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación rápida de validez de un biomarcador (FDA-NIH BEST)",
                    "columnas": ["Fase / Tipo", "Pregunta clave que responde", "Evidencia mínima exigida"],
                    "filas": [
                        ["Validez analítica", "¿Mide con precisión y repetibilidad la molécula?", "Coeficiente variación, estabilidad, límites detección"],
                        ["Validez clínica", "¿Se asocia al desenlace en pacientes distintos?", "Cohorte externa independiente, AUC, calibración"],
                        ["Utilidad clínica", "¿Usarlo mejora resultados reales del paciente?", "ECA guiado por biomarcador o impacto prospectivo"],
                        ["Pronóstico vs Predictivo", "¿Predice curso general o respuesta diferencial?", "Interacción estadísticamente válida tratamiento × marcador"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar TMF convencional en pacientes con neutropenia grave o trasplante alogénico reciente por riesgo de bacteriemia mortal.",
                    "Administrar TMF de donantes no tamizados o preparaciones caseras sin cribado de BLEE, toxina Shiga ni patógenos transmisibles.",
                    "Adoptar paneles comerciales de microbioma intestinal para diagnosticar síndrome metabólico, depresión o ajustar dietas sin ensayos clínicos.",
                    "Confundir un biomarcador pronóstico con uno predictivo o implementar modelos multi-ómicos sin validación externa ni calibración.",
                ],
                "perlas": [
                    "La pérdida de bacterias productoras de butirato y enzimas 7α-deshidroxilantes favorece germinación de esporas y recurrencia de C. difficile.",
                    "El TMF nunca sustituye el antibiótico en la infección aguda activa: se administra tras completar fidaxomicina o vancomicina con lavado de 24–48 h.",
                    "Según AGA 2024, fuera de la ICD recurrente (o fulminante seleccionada), el TMF pertenece al terreno de los ensayos clínicos, no a la consulta rutinaria.",
                    "Un estudio transversal de disbiosis rara vez descarta causalidad inversa ni confusión masiva por fármacos, dieta o tránsito intestinal.",
                    "El sobreajuste multi-ómico produce AUC espectaculares en la muestra de entrenamiento que colapsan al evaluar cohortes externas independientes.",
                    "Un biomarcador predictivo verdadero exige demostrar interacción diferencial significativa con el tratamiento en estudios comparativos.",
                ],
            },
            "guion": {
                "entrada": "En esta tercera lección de Medicina Interna R4 separamos la ciencia traslacional rigurosa del entusiasmo prematuro: el papel real del microbioma intestinal, las indicaciones exactas del trasplante de microbiota fecal y cómo evaluar críticamente biomarcadores emergentes.",
                "puentes": [
                    "Comencemos por la biología de la barrera mucosa, el butirato, los ácidos biliares secundarios y la inflamación crónica de bajo grado.",
                    "Analicemos luego por qué los estudios de secuenciación suelen confundir asociación con causalidad mediante confusión residual y causalidad inversa.",
                    "Revisemos la evidencia consolidada de la guía AGA 2024 sobre TMF y productos vivos bioterapéuticos en C. difficile recurrente.",
                    "Examinemos los requisitos innegociables de seguridad y cribado de donantes, junto con las indicaciones que aún permanecen en investigación.",
                    "Apliquemos ahora el marco FDA-NIH BEST para distinguir validez analítica, validez clínica y utilidad clínica real de un biomarcador.",
                    "Cerremos aprendiendo a detectar sobreajuste multi-ómico y a formular las cuatro preguntas clave antes de adoptar pruebas emergentes.",
                ],
                "cierre": "El rigor traslacional protege a los pacientes por partida doble: incorpora oportunamente innovaciones probadas como el TMF regulado en ICD recurrente y frena la adopción prematura de biomarcadores y paneles comerciales sin utilidad clínica.",
            },
            "tarjetas": [
                card("¿Qué dos metabolitos microbianos son clave para mantener la barrera mucosa y suprimir esporas de C. difficile?", "Ácidos grasos de cadena corta (especialmente butirato) y ácidos biliares secundarios producidos por 7α-deshidroxilación."),
                card("¿Por qué la mayoría de los estudios transversales de microbioma no demuestran causalidad en enfermedades crónicas?", "Por alto riesgo de causalidad inversa y confusión residual (dieta, antibióticos, IBP, metformina, tránsito intestinal y comorbilidades)."),
                card("¿Cuál es la principal indicación clínica consolidada de TMF según la guía AGA 2024?", "Infección recurrente por Clostridioides difficile (>=2 recurrencias o alto riesgo) tras completar terapia antibiótica estándar en adultos inmunocompetentes."),
                card("¿Cuál es la secuencia antibiótico-TMF correcta en ICD recurrente?", "Controlar primero el episodio con antibiótico estándar (ej. fidaxomicina o vancomicina) y aplicar TMF tras un breve lavado de 24–48 horas sin antibióticos activos."),
                card("¿Qué ventaja aportan los productos vivos bioterapéuticos aprobados frente al TMF artesanal?", "Estandarización farmacéutica, trazabilidad regulatoria, cribado uniforme y opciones orales en cápsulas o rectales listas para usar sin colonoscopia obligatoria."),
                card("¿En qué perfil de pacientes se contraindica o evita el TMF convencional por riesgo de bacteriemia letal?", "En inmunosupresión grave: neutropenia profunda, trasplante reciente de médula ósea alogénico o terapia intensiva con riesgo alto de translocación."),
                card("¿Qué patógeno multirresistente motivó alertas críticas de seguridad por donantes mal cribados en TMF?", "Escherichia coli productora de BLEE (además de E. coli enteropatógena y productora de toxina Shiga)."),
                card("¿Qué recomienda la guía AGA 2024 sobre TMF rutinario en EII, intestino irritable o síndrome metabólico?", "No recomienda su uso fuera de ensayos clínicos aprobados debido a eficacia inconsistente y falta de evidencia definitiva."),
                card("¿Qué diferencia a un biomarcador pronóstico de uno predictivo en el marco FDA-NIH BEST?", "El pronóstico informa el riesgo basal independientemente del tratamiento; el predictivo identifica quién obtiene mayor beneficio o daño diferencial con una terapia específica."),
                card("¿Cuáles son los tres niveles escalonados de validación de todo biomarcador emergente?", "Validez analítica (exactitud/precisión técnica), validez clínica (asociación en cohorte externa) y utilidad clínica (mejora real de desenlaces al guiar decisiones)."),
                card("¿Qué fenómeno estadístico explica un AUC >0.90 en un panel multi-ómico evaluado en una sola cohorte pequeña?", "Sobreajuste (overfitting) por alta dimensionalidad (muchas variables frente a pocos eventos) sin corrección múltiple ni validación externa."),
                card("¿Qué diferencia la secuenciación 16S rRNA de la metagenómica shotgun en investigación del microbioma?", "16S solo estima taxonomía hasta género a bajo costo; metagenómica shotgun secuencia ADN total, logrando resolución de especie/cepa y capacidad metabólica."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 74 años inmunocompetente ha tenido tres episodios confirmados de infección por C. difficile en 6 meses. Acaba de completar un curso de vancomicina oral. Conforme a la guía AGA 2024, ¿cuál es la mejor estrategia para prevenir nueva recurrencia?",
                    [
                        "Repetir metronidazol oral indefinidamente como profilaxis secundaria",
                        "Ofrecer terapia basada en microbiota fecal (TMF regulado o producto vivo bioterapéutico) tras un lavado antibiótico breve de 24–48 horas",
                        "Realizar colectomía total profiláctica antes de una cuarta recurrencia",
                        "Indicar dieta estricta sin fibra acompañada de probióticos comerciales genéricos",
                    ],
                    1,
                    "La guía AGA 2024 avala TMF o productos vivos estandarizados tras antibiótico estándar en adultos inmunocompetentes con ICD recurrente (eficacia ~80–90 %).",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes NO es buen candidato para TMF convencional debido a riesgo inaceptable de bacteriemia o sepsis por translocación?",
                    [
                        "Adulta de 65 años inmunocompetente con tercera recurrencia de ICD tras vancomicina",
                        "Varón de 54 años con diabetes tipo 2 bien controlada y tres episodios de ICD",
                        "Paciente con leucemia aguda en neutropenia profunda (<200 neutrófilos/µL) post-quimioterapia intensiva",
                        "Mujer de 70 años con osteoartritis y múltiples recurrencias documentadas por toxina positiva",
                    ],
                    2,
                    "En inmunosupresión grave (neutropenia profunda, trasplante alogénico reciente), el TMF convencional conlleva riesgo sustancial de infección invasiva y bacteriemia fatal.",
                ),
                preg(
                    "¿Qué mecanismo fisiopatológico explica principalmente cómo la pérdida de bacterias comensales por antibióticos desencadena recurrencias repetidas de C. difficile?",
                    [
                        "Aumento de producción de butirato que induce apoptosis del colonocito",
                        "Pérdida de conversión de ácidos biliares primarios en secundarios, favoreciendo germinación de esporas y crecimiento vegetativo",
                        "Incremento abrupto de ácido clorhídrico gástrico protector",
                        "Destrucción directa del sistema nervioso entérico por inmunoglobulina A",
                    ],
                    1,
                    "Los ácidos biliares primarios estimulan la germinación de esporas; sin bacterias 7α-deshidroxilantes, caen los ácidos biliares secundarios inhibitorios.",
                ),
                preg(
                    "Un paciente de 45 años con síndrome de intestino irritable predominio diarrea solicita TMF porque leyó blogs de salud sobre 'resetear el microbioma'. Conforme a AGA 2024, ¿qué le respondes?",
                    [
                        "Que debe hacerse TMF ambulatorio trimestral con muestras donadas por familiares",
                        "Que fuera de C. difficile recurrente el TMF no tiene recomendación de uso clínico rutinario y solo debería considerarse dentro de ensayos clínicos",
                        "Que el TMF cura definitivamente el síndrome de intestino irritable en más de 95 % de casos",
                        "Que basta preparar un enema domiciliario sin pruebas serológicas previas",
                    ],
                    1,
                    "La evidencia en SII, EII y patología metabólica es inconsistente y no sustenta TMF asistencial fuera de investigación clínica aprobada.",
                ),
                preg(
                    "Un artículo científico muestra que niveles elevados de un nuevo metabolito sérico predicen mayor mortalidad por insuficiencia cardiaca tanto en el grupo placebo como en el grupo tratado con iSGLT2, sin diferencia relativa en el efecto del fármaco. ¿Cómo se clasifica este biomarcador según FDA-NIH BEST?",
                    [
                        "Biomarcador predictivo validado de respuesta farmacológica",
                        "Biomarcador pronóstico",
                        "Biomarcador de validez analítica exclusiva",
                        "Biomarcador diagnóstico patognomónico",
                    ],
                    1,
                    "Un biomarcador pronóstico estratifica el riesgo global independientemente de la intervención; el predictivo modifica la magnitud del beneficio/daño de un fármaco específico.",
                ),
                preg(
                    "¿Cuál es la exigencia metodológica mínima para afirmar que un biomarcador emergente posee 'utilidad clínica' verdadera antes de recomendar su compra masiva en un hospital?",
                    [
                        "Obtener un valor p < 0.01 en un estudio transversal unicéntrico de 50 pacientes",
                        "Demostrar que usar el biomarcador para guiar decisiones mejora desenlaces clínicos reales (mortalidad, hospitalizaciones o seguridad) o eficiencia frente al cuidado estándar",
                        "Publicar el descubrimiento en un comunicado de prensa corporativo",
                        "Comprobar que la prueba mide la molécula de forma estable en tubos refrigerados",
                    ],
                    1,
                    "La estabilidad técnica corresponde a validez analítica; la utilidad clínica exige impacto favorable demostrado en decisiones y desenlaces centrados en el paciente.",
                ),
                preg(
                    "En un estudio observacional transversal, pacientes con cirrosis descompensada tienen menor diversidad de microbiota fecal que controles sanos. ¿Qué amenaza metodológica central limita concluir que la disbiosis causó la cirrosis?",
                    [
                        "Efecto techo de las pruebas estadísticas no paramétricas",
                        "Causalidad inversa y confusión masiva por antibióticos, lactulosa, dieta e hipertensión portal",
                        "Sesgo de memoria prospectiva de los hepatocitos",
                        "Sobreajuste exclusivo por utilizar ensayos controlados aleatorizados",
                    ],
                    1,
                    "La enfermedad hepática y sus tratamientos alteran profundamente el ecosistema intestinal, generando fuerte causalidad inversa y confusión residual.",
                ),
                preg(
                    "Un laboratorio ofrece un 'panel proteómico de 20 proteínas' derivado en 120 pacientes a partir de 1,500 moléculas analizadas, reportando sensibilidad de 94 % en la misma cohorte sin datos externos ni calibración. ¿Qué problema estadístico es más probable?",
                    [
                        "Poder estadístico excesivamente conservador",
                        "Sobreajuste severo (overfitting) con alta probabilidad de desempeño inferior en pacientes nuevos",
                        "Ausencia total de sesgo de selección por tamaño muestral ideal",
                        "Invalidez biológica de la espectrometría de masas en plasma humano",
                    ],
                    1,
                    "Seleccionar 20 predictores entre 1,500 en una cohorte pequeña sin validación externa produce sobreajuste extremo y estimaciones artificialmente optimistas.",
                ),
            ],
            "caso": {
                "titulo": "Pase de visita R4: ICD recurrente y evaluación crítica de un panel traslacional",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 72 años inmunocompetente hospitalizado por deshidratación leve durante su tercer episodio documentado de diarrea por C. difficile (toxina A/B positiva) en los últimos 4 meses; completó 10 días de vancomicina oral ayer y ya no tiene diarrea ni fiebre. Su hija te pregunta por un anuncio de 'enema casero de microbiota' o esperar a una cuarta recaída. ¿Cuál es tu propuesta?",
                        "opciones": [
                            {"t": "Autorizar el enema casero con muestra de un familiar sano para ahorrar costos", "ok": False, "ir": "n1", "fb": "Peligro extremo: se han reportado bacteriemias letales por E. coli BLEE y patógenos ocultos tras TMF sin cribado estricto de banco regulado."},
                            {"t": "Evaluar y ofrecer TMF de banco regulado o producto vivo bioterapéutico aprobado (guía AGA 2024) tras el lavado antibiótico de 24–48 h, suspendiendo IBP innecesarios", "ok": True, "ir": "n2", "fb": "Decisión basada en evidencia: cumple indicación formal de recurrencia múltiple, usa producto seguro y elimina factores precipitantes modificables."},
                            {"t": "Iniciar ciprofloxacino y clindamicina preventivos durante dos semanas antes de decidir", "ok": False, "ir": "n1", "fb": "Contraproducente: esos antibióticos destruyen aún más comensales anaerobios y multiplican el riesgo de nueva recurrencia grave."},
                        ],
                    },
                    "n2": {
                        "texto": "Antes de ejecutar el procedimiento, el equipo discute la lista de verificación de seguridad del donante/producto y la situación inmunitaria del paciente. ¿Qué parámetro es indispensable confirmar?",
                        "opciones": [
                            {"t": "Confirmar trazabilidad de lote y cribado negativo de enteropatógenos, BLEE, carbapenemasas, VIH y hepatitis virales, además de descartar neutropenia grave o inmunosupresión severa en el receptor", "ok": True, "ir": "n3", "fb": "Excelente lista de verificación: garantiza seguridad microbiológica del donante y selección adecuada del receptor."},
                            {"t": "Verificar únicamente que el donante no tenga fiebre el día de la recolección", "ok": False, "ir": "n2", "fb": "Totalmente insuficiente: portadores asintomáticos de BLEE o toxina Shiga pueden causar sepsis mortal en el receptor."},
                            {"t": "Co-administrar vancomicina IV continua durante el mes posterior al TMF para 'proteger la microbiota'", "ok": False, "ir": "n2", "fb": "Error conceptual: los antibióticos concomitantes destruyen la microbiota trasplantada e impiden la restauración ecológica."},
                        ],
                    },
                    "n3": {
                        "texto": "Semanas después en consulta, el paciente se encuentra curado sin nuevas diarreas, pero su hija trae el folleto de un 'perfil multi-ómico comercial de longevidad y riesgo cardiovascular' ($1,200 USD) que presume AUC 0.92 en un estudio piloto de 95 personas sin cohorte externa. ¿Cómo la orientas?",
                        "opciones": [
                            {"t": "Recomendar comprarlo cada seis meses y suspender las estatinas si el reporte sale 'favorable'", "ok": False, "ir": "n3", "fb": "Incorrecto y riesgoso: ningún panel no validado reemplaza prevención cardiovascular estándar ni justifica suspender estatinas."},
                            {"t": "Explicar con claridad que carece de validación externa, calibración y utilidad clínica demostrada (FDA-NIH BEST), presenta alto riesgo de sobreajuste y conviene invertir en seguimiento cardiometabólico basado en evidencia", "ok": True, "ir": "fin", "fb": "Consejería ejemplar: traduce rigor metodológico en protección clínica y financiera para la familia."},
                            {"t": "Decirle que lo compre porque si tiene p < 0.05 en un estudio piloto seguramente salvará su vida", "ok": False, "ir": "n3", "fb": "Falacia estadística: p < 0.05 en una muestra pequeña de descubrimiento no prueba validez ni utilidad clínica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Excelente cierre. Aplicaste con precisión la guía AGA 2024 para TMF regulado, blindaste la seguridad del donante/receptor y protegiste al paciente de biomarcadores comerciales sin utilidad clínica.",
                    },
                },
            },
            "guias": [
                {"nombre": "AGA — Clinical Practice Guideline on Fecal Microbiota-Based Therapies for Select Gastrointestinal Diseases", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38395525/"},
                {"nombre": "IDSA/SHEA — 2021 Focused Update Guidelines on Management of Clostridioides difficile Infection", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34491385/"},
                {"nombre": "ACG — Clinical Guidelines: Prevention, Diagnosis, and Treatment of Clostridioides difficile Infections", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34003176/"},
                {"nombre": "FDA-NIH Biomarker Working Group — BEST (Biomarkers, EndpointS, and other Tools) Resource", "anio": 2021, "url": "https://www.ncbi.nlm.nih.gov/books/NBK326791/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b2-terapias-innovadoras-cardiometabolicas",
            "numero": 4,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Terapias innovadoras en enfermedades cardiometabólicas",
            "subtitulo": "Agonistas incretínicos duales y triples, terapias basadas en ARN (siRNA/oligonucleótidos) y abordaje integral del riesgo residual",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Nanopartícula entregando ARN terapéutico al hepatocito, integración eje cerebro-páncreas-adiposo de incretinas y reducción de riesgo residual",
            "preguntaInicial": "Atiendes a un varón de 58 años con obesidad grado II, enfermedad coronaria establecida, LDL de 78 mg/dL con atorvastatina 80 mg + ezetimiba, Lp(a) de 210 nmol/L, PCR-us de 3.2 mg/L y albuminuria persistente: ¿cómo priorizas agonistas incretínicos, terapias basadas en ARN y estrategias contra el riesgo residual sin caer en polifarmacia desordenada?",
            "resumen": {
                "intro": "El paradigma cardiometabólico vive su mayor transformación desde las estatinas. Hoy disponemos de agonistas incretínicos mono, duales y triples con impacto ponderal comparable a cirugía bariátrica y beneficios orgánicos directos, además de terapias basadas en ARN que silencian PCSK9, Lp(a), ApoC-III o angiotensinógeno. Dominar su evidencia, seguridad y rol frente al riesgo residual define el estándar terapéutico R4.",
                "secciones": [
                    {
                        "titulo": "De los monoagonistas GLP-1 al agonismo dual GIP/GLP-1 y triple GLP-1/GIP/glucagón",
                        "rotulos": [
                            "Monoagonismo GLP-1",
                            "Dualidad GIP/GLP-1",
                            "Triple agonismo GCG",
                            "Fisiología comparativa",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-incretinas-sirna",
                            "Panorama terapéutico de agonistas incretínicos, fármacos de ARN (siRNA/ASO) y objetivos de riesgo cardiometabólico residual.",
                        ),
                        "puntos": [
                            "Los agonistas del receptor GLP-1 (semaglutida semanal subcutánea u oral y liraglutida) imitan la incretina intestinal estimulando secreción de insulina glucosa-dependiente, suprimiendo glucagón posprandial, retardando el vaciamiento gástrico y modulando centros hipotalámicos de saciedad. Su alcance supera ampliamente la glucemia: en obesidad sin diabetes, semaglutida 2.4 mg reduce en promedio cerca de 15 % del peso corporal.",
                            "La segunda generación incorpora coagonismo sobre el receptor GIP (polipéptido insulinotrópico dependiente de glucosa). Tirzepatida, molécula dual GIP/GLP-1, potencia la sensibilidad insulínica en tejido adiposo y vías centrales de saciedad y tolerancia con sinergia superior al monoagonismo. En el ensayo SURMOUNT-1 (obesidad sin diabetes), tirzepatida 15 mg alcanzó 20.9 % de pérdida ponderal media a 72 semanas, con marcada mejora tensional y lipídica.",
                            "Los agonistas triples como retatrutida añaden estimulación del receptor de glucagón (GCG) sobre la base GLP-1/GIP. Mientras GLP-1 y GIP limitan la ingesta calórica y mejoran el control glucémico, la activación equilibrada de glucagón incrementa el gasto energético basal y estimula lipólisis y β-oxidación hepática. En fase 2 (NEJM 2023), retatrutida alcanzó descensos medios cercanos a 24 % a 48 semanas, comparables a cirugía bariátrica.",
                            "También avanzan combinaciones complementarias como CagriSema (cagrilintida análogo de amilina + semaglutida) y agonistas orales no peptídicos de GLP-1 (orforglipron), orientados a facilitar almacenamiento y acceso masivo. Como internista R4 distingue claramente cuáles cuentan ya con desenlaces CV duros (semaglutida, liraglutida, dulaglutida), cuáles tienen estudios MACE en curso (tirzepatida) y cuáles siguen en investigación clínica (retatrutida).",
                        ],
                    },
                    {
                        "titulo": "Evidencia en órganos blanco: cardiovascular, IC-FEp, renal, MASH y apnea del sueño",
                        "rotulos": [
                            "CV sin diabetes: SELECT",
                            "IC-FEp y capacidad física",
                            "ERC diabética: FLOW",
                            "MASH y SAOS obstructiva",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-incretinas-sirna-nnt",
                            "Integración del silenciamiento hepático por ARN terapéutico, ejes cerebro-páncreas-adiposo y balance beneficio-riesgo cardiometabólico.",
                        ),
                        "puntos": [
                            "El ensayo SELECT (NEJM 2023) marcó un hito al evaluar semaglutida 2.4 mg en más de 17,600 adultos con sobrepeso u obesidad y enfermedad cardiovascular establecida SIN diabetes. Redujo 20 % el desenlace compuesto de muerte cardiovascular, infarto no fatal o evento cerebrovascular no fatal (HR 0.80; IC 95 % 0.72–0.90), probando beneficio aterotrombótico directo más allá de la HbA1c.",
                            "En insuficiencia cardiaca con fracción de eyección preservada (IC-FEp) asociada a obesidad —históricamente huérfana de alivio sintomático potente—, tanto semaglutida (programa STEP-HFpEF) como tirzepatida (SUMMIT) mejoran sustancialmente síntomas (puntaje KCCQ), distancia en caminata de 6 minutos, inflamación sistémica (PCR-us) y reducen descompensaciones cardiacas, consolidando un nuevo eje en el fenotipo obesometabólico.",
                            "En enfermedad renal crónica diabética, el ensayo FLOW demostró que semaglutida 1.0 mg semanal reduce 24 % los eventos renales mayores (caída sostenida ≥50 % de TFG, diálisis/trasplante o muerte renal/cardiovascular) sobre bloqueo estándar del sistema renina-angiotensina. Este efecto aditivo la integra junto con iSGLT2 y finerenona en la nefroprotección moderna recomendada por ADA 2025.",
                            "El beneficio multisistémico abarca además la esteatohepatitis asociada a disfunción metabólica (MASH) y la apnea obstructiva del sueño (SAOS) moderada-grave vinculada a obesidad. Tirzepatida disminuyó significativamente el índice de apnea-hipopnea en SURMOUNT-OSA y mostró resolución histológica de MASH en fase 2; semaglutida igualmente evidenció mejoría hepática temprana, orientando la selección por daño orgánico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 56 años con IMC 36 kg/m², IC-FEp sintomática, enfermedad arterial coronaria y prediabetes (HbA1c 6.1 %) ya toma estatina de alta intensidad, iSGLT2 y diurético. ¿Qué sustento de evidencia respalda añadir semaglutida semanal aunque NO tenga diabetes?",
                            "respuesta": "Está respaldada por el ensayo SELECT (reducción de 20 % en MACE en obesidad con ECV establecida sin diabetes) y por los estudios STEP-HFpEF (mejora clínica marcada en síntomas, función física e inflamación en IC-FEp con obesidad).",
                        },
                    },
                    {
                        "titulo": "Seguridad clínica, manejo perioperatorio, preservación de masa magra y efecto rebote",
                        "rotulos": [
                            "Tolerabilidad GI y biliares",
                            "Contraindicaciones estrictas",
                            "Sarcopenia y rebote",
                            "Riesgo aspiración anestesia",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-incretinas-sirna",
                            "Protocolo práctico de mitigación de eventos adversos gastrointestinales, sarcopenia y aspiración perioperatoria con incretinas.",
                        ),
                        "puntos": [
                            "Los eventos adversos más frecuentes con incretinas son náusea, vómito, diarrea o estreñimiento, típicamente dependientes de dosis y atenuados mediante titulación escalonada lenta cada cuatro semanas, comidas fraccionadas bajas en grasa e hidratación adecuada. La pérdida rápida de peso también incrementa la incidencia de colelitiasis y colecistitis aguda; ante dolor en hipocondrio derecho debe evaluarse patología biliar antes de atribuirlo a intolerancia gástrica benigna. La vigilancia de pancreatitis aguda es obligatoria aunque el riesgo absoluto en ensayos sigue siendo bajo.",
                            "Todos los agonistas GLP-1 y coagonistas comparten contraindicación formal en antecedentes personales o familiares de carcinoma medular de tiroides (CMT) y síndrome de neoplasia endocrina múltiple tipo 2 (MEN2), derivada de proliferación de células C observada en roedores. Además, requieren precaución en gastroparesia diabética grave, retinopatía diabética proliferativa inestable (por empeoramiento transitorio si la HbA1c cae demasiado rápido con semaglutida) y desnutrición o fragilidad severa en adultos mayores vulnerables.",
                            "Uno de los desafíos más relevantes en consulta de Medicina Interna es la pérdida concomitante de masa muscular magra, que puede representar 20 a 35 % del peso total perdido si el paciente no recibe intervención nutricional dirigida. Para prevenir sarcopenia, fragilidad ósea y caída del metabolismo basal debe prescribirse ingesta proteica suficiente (habitualmente 1.2–1.5 g/kg de peso ideal/día) y entrenamiento de fuerza progresivo desde el inicio. Asimismo, al suspender abruptamente el fármaco suele recuperarse gran parte del peso en 12 meses, confirmando la naturaleza crónica recidivante de la obesidad.",
                            "En el ámbito perioperatorio, el retraso del vaciamiento gástrico inducido por incretinas aumenta la presencia de contenido gástrico residual pese al ayuno convencional, elevando el riesgo de broncoaspiración durante inducción anestésica o sedación endoscópica. Las recomendaciones interdisciplinarias actuales priorizan evaluación individualizada del riesgo (síntomas GI activos, dosis alta, fase de titulación), dieta líquida clara las 24 horas previas, ecografía gástrica en el punto de cuidado y consideración de suspender o ajustar según tipo de procedimiento sin descompensar glucemia.",
                        ],
                    },
                    {
                        "titulo": "Terapias basadas en ARN: siRNA conjugados con GalNAc y oligonucleótidos antisentido",
                        "rotulos": [
                            "Mecanismo siRNA vs ASO",
                            "Inclisirán (ORION-10/11)",
                            "Lp(a): olpasirán y pelacarsen",
                            "ApoC-III y zilebesirán",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-incretinas-sirna-nnt",
                            "Entrega dirigida al hepatocito mediante GalNAc o nanopartícula lipídica para silenciamiento selectivo de ARNm en blancos cardiometabólicos.",
                        ),
                        "puntos": [
                            "Las terapias basadas en ARN permiten silenciar dianas hepáticas antes consideradas 'no drogables'. Los ARN pequeños de interferencia (siRNA, bicatenarios) cargan en el complejo RISC para degradar el ARNm diana durante meses, mientras que los oligonucleótidos antisentido (ASO, monocatenarios) reclutan RNasa H. Conjugarlos con ligandos GalNAc dirige la captura selectiva hacia receptores ASGPR del hepatocito, reduciendo exposición sistémica.",
                            "Inclisirán es el primer siRNA ampliamente aprobado en dislipidemia (ensayos ORION-10 y ORION-11, NEJM 2020): silencia la síntesis hepática de PCSK9 y logra descensos sostenidos de colesterol LDL cercanos a 50 % con administración subcutánea el día 1, mes 3 y luego cada 6 meses. Mejora notablemente la adherencia, aunque aguarda desenlaces duros definitivos (ORION-4/VICTORION) frente a anticuerpos anti-PCSK9.",
                            "La lipoproteína(a) [Lp(a)] constituye un factor causal genéticamente determinado de aterosclerosis y estenosis aórtica calcificada resistente a dieta y estatinas. Pelacarsen (ASO dirigido a LPA) y los siRNA de acción prolongada olpasirán y lepodisirán alcanzan reducciones superiores a 80–95 % de sus niveles séricos, aunque su prescripción rutinaria depende de los resultados MACE fase 3 en curso.",
                            "Otras dianas hepáticas transformadoras incluyen olezarsen (ASO) y plozasirán (siRNA), que inhiben ApoC-III reduciendo triglicéridos graves y riesgo de pancreatitis en quilomicronemia familiar; así como zilebesirán (siRNA), que silencia angiotensinógeno logrando control sostenido de la hipertensión con dosis trimestrales o semestrales. La vigilancia plaquetaria, renal y hepática continúa siendo esencial según el diseño químico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 61 años con enfermedad arterial coronaria estable e intolerancia parcial a dosis altas de estatina mantiene LDL de 112 mg/dL. ¿Qué diferencia clínica clave debes explicar si comparas evolocumab (mAb anti-PCSK9) frente a inclisirán (siRNA anti-PCSK9)?",
                            "respuesta": "Ambos reducen el LDL alrededor de 50–60 %; inclisirán se aplica cada 6 meses tras las dosis iniciales (gran ventaja de adherencia), pero los anticuerpos monoclonales evolocumab y alirocumab ya cuentan con ensayos pivote positivos de reducción de MACE (FOURIER y ODYSSEY), mientras que inclisirán aún aguarda sus resultados definitivos de desenlaces duros.",
                        },
                    },
                    {
                        "titulo": "Evaluación y manejo integral del riesgo cardiometabólico residual",
                        "rotulos": [
                            "Riesgo residual lipídico",
                            "Riesgo inflamatorio (PCR-us)",
                            "Riesgo trombótico y renal",
                            "Estratificación escalonada",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-incretinas-sirna",
                            "Descomposición estructurada del riesgo cardiometabólico residual más allá del colesterol LDL y selección de blancos terapéuticos.",
                        ),
                        "puntos": [
                            "Incluso tras alcanzar LDL <55 mg/dL en muy alto riesgo con estatinas y ezetimiba persisten eventos cardiovasculares recurrentes denominados 'riesgo residual'. El abordaje sistemático lo divide en cuatro dominios tratables independientes: lipídico (apoB, colesterol no-HDL, remanentes ricos en triglicéridos y Lp(a)), inflamatorio (PCR ultrasensible), trombótico y metabólico-renal (obesidad visceral, presión arterial y albuminuria).",
                            "En el dominio lipídico, la apolipoproteína B (apoB) cuantifica con mayor exactitud que el LDL el número total de partículas aterogénicas en diabetes, obesidad e hipertrigliceridemia. Medir Lp(a) al menos una vez en la vida detecta riesgo genético oculto; ante triglicéridos persistentes de 135–499 mg/dL con alto riesgo, etilo de icosapento reduce MACE (REDUCE-IT) vigilando fibrilación auricular.",
                            "En el dominio inflamatorio residual (PCR-us ≥2 mg/L pese a control lipídico óptimo), la colchicina en dosis baja (0.5 mg/día) redujo significativamente eventos coronarios recurrentes en COLCOT y LoDoCo2. Su indicación segura exige comprobar función renal conservada (evitar si TFG <30 mL/min) y descartar inhibidores potentes de CYP3A4 o glicoproteína P (claritromicina, ciclosporina).",
                            "El riesgo trombótico y cardiorrenal residual se maneja selectivamente añadiendo inhibición de doble vía con rivaroxabán 2.5 mg cada 12 horas más aspirina (estudio COMPASS) en alto riesgo isquémico con bajo riesgo hemorrágico, junto con nefroprotección combinada mediante iSGLT2, antagonistas no esteroideos selectivos de mineralocorticoides (finerenona en ERC diabética) e incretinas con evidencia renal y cardiovascular.",
                        ],
                    },
                    {
                        "titulo": "Secuenciación algorítmica R4, equidad terapéutica y adherencia a largo plazo",
                        "rotulos": [
                            "Base fundacional accesible",
                            "Secuenciación por fenotipo",
                            "Disparidades y costo",
                            "Deprescripción racional",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-incretinas-sirna",
                            "Secuenciación terapéutica por valor clínico: terapia fundacional universal antes de biológicos y terapias de ARN de alto costo.",
                        ),
                        "puntos": [
                            "La fascinación por moléculas innovadoras jamás debe relegar la terapia fundacional de bajo costo con altísimo beneficio absoluto probado: estatina de alta intensidad, ezetimiba, bloqueo del sistema renina-angiotensina, metformina cuando aplica, iSGLT2, control estricto de la presión arterial, cese de tabaquismo, actividad física estructurada y patrón alimentario mediterráneo. Agregar un fármaco de última generación a un paciente que no tolera o no toma sus medicamentos básicos multiplica el gasto sanitario sin optimizar el pronóstico real.",
                            "La secuenciación personalizada en Medicina Interna prioriza según el principal motor de morbimortalidad del paciente. Si predomina insuficiencia cardiaca o ERC albuminúrica, el eje inicial son iSGLT2 + IECA/ARA-II/ARNI + finerenona si corresponde; si domina obesidad severa, apnea del sueño, MASH o IC-FEp obesometabólica, se prioriza incretina de alta potencia; si persiste LDL fuera de meta pese a estatina + ezetimiba, escalar a inhibidor de PCSK9 (mAb o siRNA) supera cualquier intervención marginal.",
                            "Las terapias incretínicas de última generación y los siRNA imponen costos anuales elevados que generan profundas inequidades globales y locales: quienes presentan mayor carga cardiometabólica frecuentemente carecen de cobertura continua, exponiéndose a interrupciones y efecto rebote. El internista ético aboga por priorizar el suministro institucional en los subgrupos de máximo riesgo absoluto (prevención secundaria, ECV establecida, ERC avanzada, obesidad complicada) donde el número necesario a tratar es sustancialmente menor.",
                            "Prescribir innovación con madurez implica también revisar periódicamente la simplificación y deprescripción: al mejorar sustancialmente el peso y la glucemia con tirzepatida o semaglutida, corresponde reducir oportunamente insulina o sulfonilureas para prevenir hipoglucemia grave y ajustar antihipertensivos para evitar hipotensión ortostática y caídas. La verdadera excelencia terapéutica no suma recetas sin fin; alinea fisiopatología, evidencia dura, seguridad y sostenibilidad humana.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de terapias innovadoras cardiometabólicas y su nivel de evidencia",
                    "columnas": ["Fármaco / Clase", "Diana molecular", "Evidencia clave actual"],
                    "filas": [
                        ["Semaglutida", "Monoagonista GLP-1", "MACE reducido sin DM (SELECT), ERC (FLOW), IC-FEp"],
                        ["Tirzepatida", "Dual GIP / GLP-1", "Peso ~21 % (SURMOUNT-1), SAOS, IC-FEp (SUMMIT)"],
                        ["Retatrutida", "Triple GLP-1/GIP/GCG", "Peso ~24 % fase 2; fase 3 y MACE en curso"],
                        ["Inclisirán", "siRNA anti-PCSK9", "LDL -50 % semestral (ORION-10/11); MACE en curso"],
                        ["Olpasirán / Pelacarsen", "siRNA / ASO anti-LPA", "Lp(a) -80 a -95 %; ensayos fase 3 MACE en curso"],
                        ["Colchicina 0.5 mg", "Inhibidor inflamasoma NLRP3", "MACE reducido en riesgo inflamatorio residual"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir agonistas GLP-1 o duales/triples en pacientes con antecedente personal o familiar de carcinoma medular de tiroides o MEN2.",
                    "Omitir ajuste de insulina o sulfonilureas tras pérdidas ponderales rápidas con incretinas, precipitando hipoglucemias graves.",
                    "Ignorar el retraso del vaciamiento gástrico antes de anestesia o endoscopia electiva, aumentando riesgo de broncoaspiración.",
                    "Iniciar colchicina 0.5 mg/día junto con inhibidores potentes de CYP3A4/P-gp (claritromicina) o en enfermedad renal avanzada (TFG <30 mL/min).",
                ],
                "perlas": [
                    "El ensayo SELECT demostró que semaglutida reduce MACE 20 % en obesidad con enfermedad cardiovascular establecida aun SIN diabetes.",
                    "Todo usuario de incretinas potentes requiere ingesta proteica adecuada y ejercicio de fuerza para limitar la pérdida de masa muscular magra.",
                    "Los siRNA conjugados con GalNAc se captan selectivamente en el hepatocito y silencian ARNm diana durante meses mediante el complejo RISC.",
                    "Medir Lp(a) al menos una vez en la vida detecta riesgo genético oculto, aunque hoy su tratamiento específico con ARN aguarda ensayos MACE fase 3.",
                    "El riesgo residual no termina en el LDL: evalúa siempre apoB, Lp(a), PCR-us, albuminuria, presión arterial y riesgo trombótico.",
                    "La suspensión abrupta de agonistas incretínicos suele acompañarse de reganancia ponderal significativa: aborda la obesidad como enfermedad crónica.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al cuarto tema de Medicina Interna R4: las terapias innovadoras cardiometabólicas. Exploraremos los nuevos agonistas incretínicos duales y triples, las plataformas de ARN terapéutico y la arquitectura completa del riesgo cardiovascular residual.",
                "puentes": [
                    "Empecemos entendiendo cómo el paso del monoagonismo GLP-1 al dual GIP/GLP-1 y triple GLP-1/GIP/glucagón multiplica el impacto metabólico.",
                    "Revisemos la evidencia transformadora en órganos blanco: SELECT, STEP-HFpEF, SUMMIT, FLOW, MASH y apnea obstructiva del sueño.",
                    "Detengámonos en la seguridad clínica real: intolerancia gastrointestinal, contraindicaciones tiroideas, preservación de masa magra y riesgo anestésico.",
                    "Exploremos las terapias basadas en ARN (siRNA y oligonucleótidos antisentido) dirigidas a PCSK9, Lp(a), ApoC-III y angiotensinógeno.",
                    "Integremos ahora los cuatro dominios del riesgo cardiometabólico residual: lipídico, inflamatorio, trombótico y cardiorrenal.",
                    "Cerremos con una secuenciación algorítmica responsable que priorice terapia fundacional accesible y deprescripción dinámica.",
                ],
                "cierre": "Dominar estas terapias emergentes significa usarlas donde ofrecen verdadero impacto en órganos blanco, proteger al paciente de efectos adversos evitables y nunca olvidar la potencia de la base preventiva fundacional.",
            },
            "tarjetas": [
                card("¿Qué tres receptores activa retatrutida y qué efecto aporta el componente de glucagón?", "Activa GLP-1, GIP y glucagón (GCG); el agonismo de glucagón incrementa gasto energético basal, lipólisis y β-oxidación hepática."),
                card("¿Qué población y desenlace principal demostró el ensayo SELECT (NEJM 2023) con semaglutida 2.4 mg?", "En obesidad/sobrepeso con ECV establecida SIN diabetes redujo 20 % el MACE compuesto (muerte CV, IAM o EVC no fatal; HR 0.80)."),
                card("¿Qué demostró el ensayo FLOW con semaglutida 1.0 mg en enfermedad renal crónica diabética?", "Reducción de 24 % en eventos renales mayores (caída >=50 % de TFG, falla renal terminal o muerte renal/CV) sobre terapia estándar."),
                card("¿Qué pérdida ponderal media alcanzó tirzepatida 15 mg en el ensayo SURMOUNT-1 sin diabetes?", "Aproximadamente 20.9 % del peso corporal a las 72 semanas (con mejoras cardiometabólicas marcadas)."),
                card("¿Qué contraindicaciones absolutas comparten los agonistas GLP-1, GIP/GLP-1 y triples?", "Antecedente personal o familiar de carcinoma medular de tiroides (CMT) y síndrome de neoplasia endocrina múltiple tipo 2 (MEN2)."),
                card("¿Cómo se previene la sarcopenia durante la pérdida rápida de peso con incretinas potentes?", "Con aporte proteico suficiente (1.2–1.5 g/kg peso ideal/día) y ejercicio estructurado de fuerza/resistencia desde el inicio."),
                card("¿Qué riesgo perioperatorio crítico generan las incretinas y por qué ocurre?", "Broncoaspiración durante anestesia o sedación debido al retraso del vaciamiento gástrico con retención de contenido pese al ayuno habitual."),
                card("¿Qué función cumple la conjugación con GalNAc en siRNA como inclisirán y olpasirán?", "Dirige selectivamente la captación hacia receptores ASGPR del hepatocito, reduciendo exposición y toxicidad en otros tejidos."),
                card("¿Con qué frecuencia se aplica inclisirán en fase de mantenimiento y cuánto reduce el LDL?", "Cada 6 meses por vía subcutánea (tras dosis día 1 y mes 3), logrando reducciones sostenidas de LDL cercanas al 50 %."),
                card("¿Qué ventaja de evidencia actual conservan evolocumab y alirocumab frente a inclisirán?", "Ambos anticuerpos ya demostraron reducción significativa de MACE en ensayos fase 3 (FOURIER/ODYSSEY), mientras inclisirán aguarda desenlaces duros definitivos."),
                card("¿Qué marcador refleja mejor el número total de partículas aterogénicas en diabetes e hipertrigliceridemia?", "La apolipoproteína B (apoB), más precisa que el LDL calculado en presencia de remanentes y dislipidemia aterogénica."),
                card("¿Qué fármaco antiinflamatorio demostró reducir MACE en riesgo inflamatorio residual (COLCOT/LoDoCo2) y qué interacción grave debe vigilarse?", "Colchicina 0.5 mg/día; evitar en TFG <30 mL/min e interacciones con inhibidores potentes de CYP3A4/glicoproteína P (ej. claritromicina)."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 59 años con IMC 34 kg/m², antecedente de infarto al miocardio hace 2 años, HbA1c de 5.8 % (sin diabetes) y colesterol LDL de 52 mg/dL bajo estatina + ezetimiba pregunta si algún fármaco incretínico reduce su riesgo cardiovascular. ¿Cuál es la respuesta basada en evidencia?",
                    [
                        "Ningún agonista GLP-1 ha demostrado beneficios cardiovasculares fuera de pacientes con diabetes tipo 2",
                        "Semaglutida 2.4 mg semanal redujo 20 % los eventos cardiovasculares mayores (MACE) en obesidad con ECV establecida sin diabetes en el ensayo SELECT",
                        "Solo el agonista triple retatrutida tiene aprobación FDA y reducción definitiva de mortalidad CV desde 2022",
                        "Los agonistas incretínicos están contraindicados en prevención secundaria por aumentar riesgo de infarto",
                    ],
                    1,
                    "SELECT (NEJM 2023) probó que semaglutida reduce MACE (HR 0.80) en pacientes con sobrepeso/obesidad y ECV establecida sin diabetes.",
                ),
                preg(
                    "Mujer de 52 años con obesidad y diabetes tipo 2 refiere antecedente familiar materno de carcinoma medular de tiroides (MEN2). Solicita iniciar tirzepatida para bajar de peso. ¿Cuál es la conducta correcta?",
                    [
                        "Iniciar tirzepatida en dosis mínima vigilando ecografía tiroidea anual",
                        "Contraindicar tirzepatida y cualquier agonista GLP-1 o coagonista por riesgo de neoplasia de células C tiroideas",
                        "Sustituir tirzepatida por semaglutida semanal porque los monoagonistas carecen de esta contraindicación",
                        "Prescribir liraglutida diaria tras administrar yodo radiactivo preventivo",
                    ],
                    1,
                    "Todos los agonistas del receptor GLP-1 (mono, duales y triples) comparten contraindicación formal en historia personal o familiar de CMT o MEN2.",
                ),
                preg(
                    "Un paciente de 66 años perdió 19 kg en 7 meses con tirzepatida, pero refiere debilidad progresiva en muslos y dificultad para levantarse de la silla. ¿Qué efecto adverso no digestivo debes evaluar y prevenir?",
                    [
                        "Hemólisis intravascular por unión del péptido a eritrocitos",
                        "Pérdida significativa de masa muscular magra (sarcopenia asociada a pérdida ponderal rápida sin proteína ni fuerza)",
                        "Hipertrofia muscular paradójica por hiperinsulinismo severo",
                        "Mielotoxicidad idiosincrásica por activación de receptores GIP en médula ósea",
                    ],
                    1,
                    "La pérdida de masa magra puede suponer 20–35 % del peso perdido; requiere dieta rica en proteínas y ejercicio de fuerza estructurado.",
                ),
                preg(
                    "Respecto al mecanismo molecular de inclisirán (siRNA), ¿qué afirmación describe con mayor precisión cómo reduce el colesterol LDL?",
                    [
                        "Se une directamente al colesterol LDL circulante para eliminarlo por filtración glomerular",
                        "Utiliza el ligando GalNAc para ingresar al hepatocito y degrada el ARNm de PCSK9 vía complejo RISC, aumentando receptores LDL hepáticos por meses",
                        "Inhibe de manera reversible la enzima HMG-CoA reductasa con semivida de 6 horas",
                        "Bloquea la absorción intestinal de ácidos biliares en el borde en cepillo del íleon",
                    ],
                    1,
                    "Inclisirán silencia la traducción hepática de PCSK9 vía RISC tras captación dirigida por GalNAc, logrando efecto semestral sostenido.",
                ),
                preg(
                    "¿Cuál es la conducta clínica más rigurosa frente a un paciente de 54 años con enfermedad coronaria previa y concentración de Lp(a) de 240 nmol/L (muy elevada) mientras concluyen los ensayos fase 3 de siRNA/ASO anti-LPA?",
                    [
                        "Iniciar pelacarsen comercial fuera de ensayo en farmacia comunitaria como estándar universal",
                        "Optimizar intensamente todos los factores modificables (especialmente LDL muy bajo, presión arterial, tabaquismo y peso) pues la Lp(a) eleva el riesgo global pero las terapias específicas aún aguardan resultados MACE",
                        "Prescribir atorvastatina en dosis mínimas porque las estatinas siempre normalizan la Lp(a)",
                        "Restar importancia al hallazgo porque la Lp(a) carece de relación con enfermedad coronaria",
                    ],
                    1,
                    "Las estatinas no bajan Lp(a); mientras los ensayos fase 3 de terapias de ARN confirman reducción de MACE, se intensifica el control global de riesgo.",
                ),
                preg(
                    "Un varón de 64 años con cardiopatía isquémica estable y LDL de 50 mg/dL mantiene PCR-us de 3.8 mg/L y TFG de 72 mL/min. Según la evidencia de COLCOT y LoDoCo2, ¿qué estrategia apunta directamente a este riesgo inflamatorio residual?",
                    [
                        "Colchicina 0.5 mg/día verificando ausencia de interacciones fuertes con CYP3A4/P-gp",
                        "Prednisona 15 mg/día por tiempo indefinido",
                        "Ezetimiba triplicada para reducir la síntesis renal de citocinas",
                        "Vitamina E a dosis megaterapéuticas diaria",
                    ],
                    0,
                    "Colchicina en dosis baja (0.5 mg/día) reduce eventos cardiovasculares recurrentes por inflamación residual en enfermedad coronaria estable o posinfarto.",
                ),
                preg(
                    "Un paciente tratado con semaglutida 2.4 mg y dosis alta de insulina basal acude a colecistectomía laparoscópica electiva; tuvo vómitos el día previo tras escalar dosis. ¿Cuál es la preocupación anestésica prioritaria?",
                    [
                        "Hipertermia maligna inducida por péptidos incretínicos",
                        "Broncoaspiración perioperatoria por vaciamiento gástrico retardado y contenido residual pese al ayuno",
                        "Trombocitopenia autoinmune fulminante en el transoperatorio",
                        "Parálisis neuromuscular irreversible por bloqueo de acetilcolina",
                    ],
                    1,
                    "Los síntomas GI activos y la titulación reciente sugieren retraso severo del vaciamiento gástrico, elevando el riesgo de aspiración durante anestesia.",
                ),
                preg(
                    "En un paciente diabético con obesidad y ERC albuminúrica (RAC 480 mg/g, TFG 46 mL/min) ya bajo IECA y estatina, ¿qué combinación refleja el estándar contemporáneo de protección cardiorrenal?",
                    [
                        "Sustituir el IECA por sulfonilurea y añadir vitamina D en megadosis",
                        "Integrar iSGLT2 + finerenona (si potasio lo permite) + agonista GLP-1 con evidencia renal demostrada (ej. semaglutida)",
                        "Suspender estatinas y usar únicamente una dieta cetogénica extrema",
                        "Iniciar triple agonista experimental en lugar de bloqueador del sistema renina-angiotensina",
                    ],
                    1,
                    "La guía ADA 2025 promueve nefroprotección aditiva con bloqueo SRA, iSGLT2, finerenona y aGLP-1 con evidencia demostrada como semaglutida (FLOW).",
                ),
            ],
            "caso": {
                "titulo": "Clínica cardiometabólica R4: priorización en riesgo residual múltiple",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 58 años con IMC 35 kg/m², IAM hace 14 meses, hipertensión controlada, prediabetes (HbA1c 6.2 %) y apnea del sueño. Toma atorvastatina 80 mg + ezetimiba 10 mg, AAS, metoprolol y ramipril. Sus laboratorios muestran: LDL 78 mg/dL, apoB 89 mg/dL, triglicéridos 210 mg/dL, Lp(a) 210 nmol/L, PCR-us 3.2 mg/L y TFG 64 mL/min con RAC 95 mg/g. ¿Cuál es el primer paso más sólido para atacar su riesgo cardiovascular y metabólico residual?",
                        "opciones": [
                            {"t": "Declarar el manejo óptimo porque su LDL ya bajó de 80 mg/dL y no requiere cambios", "ok": False, "ir": "n1", "fb": "Error: en prevención secundaria de muy alto riesgo la meta de LDL suele ser <55 mg/dL (<40 en recurrente), además presenta obesidad, albuminuria, Lp(a) y PCR-us elevadas."},
                            {"t": "Escalar terapia lipídica hacia meta LDL <55 mg/dL (ej. anti-PCSK9) y considerar semaglutida 2.4 mg respaldada por SELECT, junto con fortalecimiento de estilo de vida y proteína/ejercicio de fuerza", "ok": True, "ir": "n2", "fb": "Priorización de muy alto impacto: aborda simultáneamente LDL residual con evidencia dura de MACE, obesidad/ECV (SELECT), albuminuria y apnea del sueño."},
                            {"t": "Suspender atorvastatina porque el paciente tiene prediabetes y sustituirla por un suplemento herbal", "ok": False, "ir": "n1", "fb": "Grave error: el beneficio cardiovascular de las estatinas en prevención secundaria supera enormemente cualquier elevación glucémica mínima."},
                        ],
                    },
                    "n2": {
                        "texto": "El paciente pregunta si existe una 'inyección trimestral o semestral' para su colesterol y su Lp(a) alta. ¿Qué explicación precisa y honesta le brindas respecto a inclisirán y los fármacos en investigación contra Lp(a)?",
                        "opciones": [
                            {"t": "Explicar que inclisirán (siRNA semestral) reduce LDL ~50 % con excelente adherencia pero aún espera confirmación de MACE frente a los mAb anti-PCSK9; y que los siRNA/ASO contra Lp(a) bajan >80 % la partícula pero continúan en ensayos fase 3", "ok": True, "ir": "n3", "fb": "Excelente comunicación traslacional: diferencia claramente eficacia sobre biomarcadores subrogados frente a desenlaces cardiovasculares duros."},
                            {"t": "Asegurar que tanto inclisirán como pelacarsen ya redujeron mortalidad total en un 60 % en ensayos terminados", "ok": False, "ir": "n2", "fb": "Falso: los ensayos pivote de desenlaces cardiovasculares duros para ambos siguen en evaluación; nunca debe exagerarse evidencia inmadura."},
                            {"t": "Indicar que la Lp(a) se normaliza fácilmente duplicando la dosis de ezetimiba", "ok": False, "ir": "n2", "fb": "Incorrecto: ezetimiba y estatinas no disminuyen clínicamente la Lp(a), determinada casi en su totalidad de forma genética."},
                        ],
                    },
                    "n3": {
                        "texto": "A los 6 meses logra LDL de 44 mg/dL, perdió 11 kg conservando fuerza muscular y tolera bien el régimen; sin embargo, su PCR-us persiste en 3.1 mg/L y su función renal se mantiene estable (TFG 64 mL/min). ¿Qué intervención adicional con evidencia en enfermedad coronaria estable puedes considerar vigilando interacciones?",
                        "opciones": [
                            {"t": "Colchicina 0.5 mg/día verificando ausencia de inhibidores fuertes de CYP3A4/P-gp y control periódico de función renal y hemograma", "ok": True, "ir": "fin", "fb": "Abordaje experto del riesgo inflamatorio residual respaldado por LoDoCo2 y COLCOT."},
                            {"t": "Ciclos crónicos de metotrexato semanal sin artritis inflamatoria", "ok": False, "ir": "n3", "fb": "Incorrecto: el ensayo CIRT demostró que metotrexato a dosis bajas no reduce eventos cardiovasculares ni IL-1β/PCR-us en enfermedad coronaria estable."},
                            {"t": "Antibiótico macrólido mensual (claritromicina) para bajar la inflamación coronaria", "ok": False, "ir": "n3", "fb": "Refutado e inseguro: los macrólidos no previenen eventos coronarios e inhiben potentemente CYP3A4 aumentando toxicidad grave."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Abordaje cardiometabólico sobresaliente. Atacaste con precisión el LDL residual, el eje obesidad-ECV con SELECT, diferenciaste subrogados de desenlaces duros en ARN terapéutico y trataste el riesgo inflamatorio residual con seguridad.",
                    },
                },
            },
            "guias": [
                {"nombre": "ADA — Standards of Care in Diabetes 2025: 9. Pharmacologic Approaches to Glycemic Treatment", "anio": 2025, "url": "https://diabetesjournals.org/care/article/48/Supplement_1/S181/158589/9-Pharmacologic-Approaches-to-Glycemic-Treatment"},
                {"nombre": "NEJM — Semaglutide and Cardiovascular Outcomes in Obesity without Diabetes (SELECT Trial)", "anio": 2023, "url": "https://doi.org/10.1056/NEJMoa2307563"},
                {"nombre": "NEJM — Tirzepatide Once Weekly for the Treatment of Obesity (SURMOUNT-1)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35658024/"},
                {"nombre": "NEJM — Triple-Hormone-Receptor Agonist Retatrutide for Obesity (Phase 2)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37366315/"},
                {"nombre": "NEJM — Two Phase 3 Trials of Inclisiran in Patients with Elevated LDL Cholesterol (ORION-10/11)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32187462/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "mi-r4-b2-evaluacion-critica-innovacion",
            "numero": 5,
            "anio": "R4",
            "bloque": 2,
            "titulo": "Evaluación crítica de innovación terapéutica",
            "subtitulo": "Análisis de valor clínico agregado, número necesario a tratar (NNT), número necesario para dañar (NNH), GRADE y costo-oportunidad",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Balanza beneficio-daño (NNT frente a NNH), evaluación crítica de ensayos RoB 2 y GRADE, análisis ICER/QALY y costo-oportunidad hospitalario",
            "preguntaInicial": "Un nuevo fármaco de alto costo afirma en el congreso 'reducir 40 % la mortalidad relativa' en un ensayo abierto aprobado por vía acelerada con un desenlace compuesto subrogado: ¿cómo calculas el beneficio absoluto (RRA, NNT, NNH y LHH), calificas la certeza GRADE y evalúas el costo-oportunidad antes de incorporarlo al cuadro básico hospitalario?",
            "resumen": {
                "intro": "El residente R4 es el último filtro racional ante titulares de reducciones relativas espectaculares, aprobaciones aceleradas por biomarcadores y terapias de precio elevado. Novedad no equivale a valor clínico agregado: esta lección integra RoB 2, aritmética absoluta (NNT, NNH, LHH), certeza GRADE y farmacoeconomía para liderar decisiones equitativas y sostenibles.",
                "secciones": [
                    {
                        "titulo": "Arquitectura crítica de ensayos pivote, desenlaces subrogados y sesgos (RoB 2)",
                        "rotulos": [
                            "Subrogados vs duros",
                            "Aprobación acelerada",
                            "Dominios RoB 2",
                            "Compuestos y spin",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-valor-nnt-nnh",
                            "Marco integral para evaluar innovación terapéutica: sesgo metodológico, NNT/NNH, certeza GRADE y costo-oportunidad.",
                        ),
                        "puntos": [
                            "El primer filtro crítico ante cualquier terapia innovadora consiste en verificar si el desenlace primario representa algo que importa al paciente ('sentir, funcionar o sobrevivir') o solo un marcador subrogado como un parámetro de laboratorio, tamaño radiológico o supervivencia libre de progresión. La historia médica registra fármacos que mejoraron brillantemente subrogados pero aumentaron mortalidad global; un biomarcador solo resulta confiable cuando se valida longitudinalmente contra desenlaces duros.",
                            "Las vías regulatorias de aprobación acelerada permiten comercializar medicamentos para patologías graves con necesidad no cubierta usando datos preliminares de fase 2 o desenlaces subrogados, condicionados a ensayos confirmatorios posteriores. El internista debe advertir con transparencia al paciente y al comité terapéutico cuando un fármaco porta esta etiqueta: implica mayor incertidumbre sobre beneficio neto y seguridad tardía, pues varios fallan después en confirmar ventaja clínica.",
                            "La herramienta Cochrane RoB 2 (2019) audita sistemáticamente el riesgo de sesgo en cinco dominios: proceso de aleatorización y ocultamiento, desviaciones respecto a las intervenciones previstas (incluyendo falta de enmascaramiento y análisis por protocolo inadecuado), datos de desenlace faltantes, medición del desenlace y reporte selectivo de resultados. También exige revisar la calidad del grupo control: comparar contra placebo o un estándar inferior infla artificialmente el valor aparente.",
                            "Los desenlaces compuestos requieren escrutinio estricto cuando mezclan eventos de gravedad muy desigual, como muerte cardiovascular junto con hospitalización leve decidida por el investigador. Inspecciona siempre cada componente individual: frecuentemente el éxito global descansa únicamente en el criterio más blando. Detecta asimismo el 'spin' editorial en resúmenes y anuncios, donde se destacan subgrupos exploratorios o tendencias no significativas para maquillar un ensayo globalmente negativo.",
                        ],
                    },
                    {
                        "titulo": "Medidas absolutas del efecto: RRR, RRA, NNT, NNH y razón beneficio-daño (LHH)",
                        "rotulos": [
                            "Trampa de la RRR",
                            "RRA, NNT e IC 95 %",
                            "NNH y LHH",
                            "Efecto del riesgo basal",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-incretinas-sirna-nnt",
                            "Representación conceptual de integración fisiológica y balanza cuantitativa entre beneficio terapéutico (NNT) y daño (NNH).",
                        ),
                        "puntos": [
                            "Comunicar exclusivamente la reducción de riesgo relativo (RRR) distorsiona sistemáticamente la percepción clínica en médicos, pacientes y directivos. Una RRR de 50 % suena idéntica cuando el evento desciende de 40 % a 20 % que cuando baja de 0.4 % a 0.2 %, aunque el impacto práctico difiera por un factor de cien. La reducción de riesgo absoluto (RRA = incidencia en control menos incidencia en intervención) devuelve la proporción real.",
                            "El número necesario a tratar (NNT = 1 / RRA, o 100 / RRA en porcentaje) traduce intuitivamente la magnitud clínica del beneficio, pero exige siempre tres acompañantes inseparables: el desenlace exacto evaluado, el horizonte temporal (un NNT de 20 a 1 año difiere totalmente de 20 a 10 años) y su intervalo de confianza del 95 %. Si el IC 95 % de la RRA incluye cero, no procede reportar un NNT efectivo.",
                            "Ninguna evaluación responsable omite el reverso de la balanza: el aumento de riesgo absoluto (ARI) y el número necesario para dañar (NNH = 1 / ARI). Compararlos mediante la razón de probabilidad beneficio-daño (LHH = NNH / NNT, idealmente ponderada por la gravedad relativa del evento evitado frente al evento adverso) permite deliberar si el beneficio neto justifica la exposición en un paciente concreto.",
                            "Una propiedad cardinal del NNT es su dependencia directa del riesgo basal: ante una misma RRR constante, el NNT cae drásticamente en alto riesgo y se dispara en bajo riesgo. Con RRR de 25 %, en prevención secundaria (riesgo anual 12 %) la RRA es 3 % (NNT = 33), mientras que en prevención primaria (1 %) la RRA es 0.25 % (NNT = 400). Focalizar terapias costosas en alto riesgo basal multiplica el valor clínico.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un ensayo de 3 años, un fármaco nuevo reduce eventos mayores de 10 % en control a 8 % en intervención (RRR 20 %), pero aumenta hemorragia grave de 1 % a 2 %. Calcula RRA, NNT, ARI, NNH y LHH.",
                            "respuesta": "RRA = 10 % - 8 % = 2 % (NNT = 100 / 2 = 50 a 3 años). ARI = 2 % - 1 % = 1 % (NNH = 100 / 1 = 100 a 3 años). LHH = NNH / NNT = 100 / 50 = 2. Por cada sangrado grave inducido se evitan 2 eventos mayores, siempre ponderando la gravedad relativa de ambos desenlaces.",
                        },
                    },
                    {
                        "titulo": "Certeza de la evidencia (GRADE), relevancia clínica mínima (MCID) y fragilidad",
                        "rotulos": [
                            "5 dominios de baja GRADE",
                            "Beneficio clínico MCID",
                            "Índice de fragilidad",
                            "Análisis de subgrupos",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-valor-nnt-nnh",
                            "Calificación de certeza GRADE, distancia frente a la diferencia clínica mínima importante y solidez estadística de ensayos pivote.",
                        ),
                        "puntos": [
                            "La significancia estadística (p < 0.05) solo descarta azar superficial; nunca cuantifica certeza ni valor clínico. El enfoque GRADE (actualizado en la serie Core GRADE de The BMJ 2025) inicia los ensayos aleatorizados en certeza alta y evalúa cinco motivos para descenderla: riesgo de sesgo, inconsistencia entre estudios, evidencia indirecta (población o desenlace distintos), imprecisión (IC 95 % amplio cruzando umbrales) y sesgo de publicación.",
                            "Distinguir significancia estadística de importancia clínica exige comparar el efecto contra la diferencia mínima clínicamente importante (MCID): el cambio más pequeño que el paciente percibe como valioso en síntomas, función o supervivencia. Ensayos enormes detectan diferencias de 1 punto estadísticamente significativas pero irrelevantes. En oncología, marcos como ESMO-MCBS formalizan este rigor premiando supervivencia global y calidad de vida frente a ganancias marginales.",
                            "El índice de fragilidad (Fragility Index) indica cuántos pacientes del grupo con menos eventos necesitarían cambiar de estado para que un hallazgo positivo pierda su p < 0.05. Un estudio con índice de fragilidad de 1 o 2 —más aún cuando presenta decenas de pérdidas de seguimiento— resulta sumamente inestable y exige replicación independiente antes de modificar guías hospitalarias.",
                            "Auditar análisis de subgrupos protege contra la pesca de datos: una afirmación de efecto diferencial únicamente resulta creíble cuando el subgrupo fue preespecificado antes del desenmascaramiento, se analizaron pocos subgrupos, existe prueba de interacción estadísticamente significativa, plausibilidad biológica consistente y replicación externa. De otro modo, la mejor estimación continúa siendo el resultado global del ensayo.",
                        ],
                    },
                    {
                        "titulo": "Farmacoeconomía esencial para el internista: ACU, QALY, ICER y CHEERS 2022",
                        "rotulos": [
                            "Tipos de análisis económico",
                            "QALY y utilidad",
                            "Cálculo de RCEI / ICER",
                            "Estándar CHEERS 2022",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b2-incretinas-sirna-nnt",
                            "Integración del costo incremental frente a años de vida ajustados por calidad (QALY) para decisiones equitativas en salud.",
                        ),
                        "puntos": [
                            "La evaluación económica comparativa busca maximizar la salud obtenida por cada peso invertido midiendo simultáneamente costos y consecuencias. El internista reconoce cuatro diseños básicos: minimización de costos (eficacia y seguridad equivalentes, útil en biosimilares), costo-efectividad (ACE, unidades naturales como eventos evitados), costo-utilidad (ACU, expresado en QALY) y costo-beneficio (expresado en moneda).",
                            "El QALY (año de vida ajustado por calidad) integra cantidad y calidad de vida multiplicando años vividos por un coeficiente de utilidad entre 0 (muerte) y 1 (salud perfecta). Así, dos años vividos con utilidad de 0.5 equivalen a 1.0 QALY, permitiendo a agencias como NICE comparar vacunas, cirugía, antibióticos o terapias biológicas crónicas bajo un denominador común.",
                            "La razón costo-efectividad incremental (RCEI o ICER) se obtiene dividiendo la diferencia de costos entre la diferencia de efectividad: ICER = (Costo nuevo − Costo estándar) / (QALY nuevo − QALY estándar). Para juzgar su valor relativo, el ICER se contrasta con el umbral local de disponibilidad a pagar, vinculado a la productividad marginal real de los recursos sanitarios del país.",
                            "La guía CHEERS 2022 exige transparentar en estos modelos la perspectiva (sistema público, asegurador o sociedad), el horizonte temporal (preferentemente de por vida en patología crónica), la tasa de descuento, la estructura Markov y el análisis de sensibilidad probabilístico. Omitir costos de manejo de toxicidades o asumir eficacia eterna tras pocos meses de ensayo infla artificialmente el atractivo del ICER.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una terapia biológica innovadora cuesta $180,000 MXN adicionales por paciente/año respecto al estándar y aporta en promedio 0.15 QALYs adicionales en ese horizonte. ¿Cuál es el ICER resultante y qué significa para el hospital?",
                            "respuesta": "ICER = $180,000 / 0.15 = $1,200,000 MXN por QALY ganado. Debe contrastarse contra el umbral local de disponibilidad a pagar y evaluar el impacto presupuestario total: si supera ampliamente dicho umbral, financiarlo desplazará intervenciones mucho más costo-efectivas dentro del hospital.",
                        },
                    },
                    {
                        "titulo": "Costo-oportunidad, impacto presupuestario y sostenibilidad en sistemas finitos",
                        "rotulos": [
                            "Definición costo-oportunidad",
                            "Eficacia vs impacto total",
                            "Desinversión de bajo valor",
                            "Ética distributiva",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-valor-nnt-nnh",
                            "Relación entre ICER, impacto presupuestario, costo-oportunidad real y priorización justa de recursos hospitalarios.",
                        ),
                        "puntos": [
                            "El costo-oportunidad es el principio económico más olvidado al pie de cama: en un presupuesto público finito, cada peso comprometido en una innovación de valor marginal deja de financiar enfermería, antibióticos esenciales, hemodiálisis, vacunas o estatinas. El costo real de una terapia no es su factura en pesos, sino la salud que dejamos de producir en otros pacientes.",
                            "Un medicamento puede exhibir un ICER aparentemente aceptable a nivel individual y resultar fiscalmente insostenible si abarca millones de candidatos simultáneamente. Por ello, los comités separan evaluación económica y análisis de impacto presupuestario (BIA), que proyecta el gasto acumulado a 1–5 años orientando compras consolidadas, acuerdos de riesgo compartido o priorización por riesgo basal.",
                            "Abrir espacio financiero para innovaciones genuinamente transformadoras exige valentía para desinvertir en cuidados de bajo valor: eliminar laboratorios rutinarios redundantes, frenar antibióticos de amplio espectro innecesarios, preferir biosimilares acreditados y evitar moléculas 'me-too' con precio multiplicado sin ventaja clínica adicional demostrable.",
                            "Desde la bioética distributiva, la equidad no equivale a otorgar la molécula más costosa a todo solicitante al margen de su beneficio esperado, sino a aplicar criterios transparentes y consistentes. Priorizar fármacos caros hacia los subgrupos de mayor riesgo absoluto (menor NNT) protege simultáneamente a los pacientes más graves y la supervivencia financiera del hospital.",
                        ],
                    },
                    {
                        "titulo": "Gobernanza clínica, conflictos de interés y toma de decisiones compartida",
                        "rotulos": [
                            "Sesgo de patrocinio",
                            "Comité Farmacia y Terapéutica",
                            "Comunicación con íconos",
                            "Integración práctica R4",
                        ],
                        "figura": fig_svg(
                            "mi-r4-b2-svg-valor-nnt-nnh",
                            "Gobernanza ética en comités terapéuticos y herramientas visuales para compartir beneficio absoluto e incertidumbre con el paciente.",
                        ),
                        "puntos": [
                            "La evidencia empírica demuestra consistentemente que los ensayos financiados por la industria farmacéutica tienen mayor probabilidad de reportar conclusiones favorables y resultados más optimistas que los ensayos independientes, incluso cuando ambos presentan diseños similares. Esta asimetría emerge de decisiones sutiles en la selección del comparador, la definición del desenlace primario, la duración del seguimiento y el sesgo de publicación de estudios negativos. Auditar la declaración de conflictos de interés (COI), los protocolos prerregistrados en ClinicalTrials.gov y el acceso independiente a datos brutos constituye deber básico de lectura crítica.",
                            "Como miembro del Comité de Farmacia y Terapéutica hospitalario, el internista evalúa cada solicitud de inclusión con una matriz disciplinada: ¿cubre una necesidad no atendida real?, ¿supera al mejor estándar actual en desenlaces duros?, ¿cuál es su NNT, NNH y certeza GRADE?, ¿cuenta con precio sostenible o alternativa biosimilar?, y ¿qué subgrupo específico tiene autorización de uso con criterios claros de suspensión si no responde? Esta gobernanza evita que la prescripción dependa de mercadotecnia o presiones individuales aisladas.",
                            "Al pie de cama, trasladar el análisis crítico al paciente exige comunicación transparente y libre de manipulación numérica. Utilizar frecuencias naturales con el mismo denominador —por ejemplo, 'de cada 100 pacientes como usted, 10 sufren el evento sin el fármaco y 8 con el fármaco, mientras 1 adicional presenta sangrado grave'— apoyadas en arreglos visuales de íconos duplica la comprensión frente a porcentajes relativos abstractos y facilita una toma de decisiones genuinamente compartida acorde con los valores y presupuesto del paciente.",
                            "Dominar este último bloque te convierte en un internista de referencia capaz de combinar innovación y prudencia. No se trata de rechazar el progreso científico ni de abrazar acríticamente cada lanzamiento: el estándar R4 consiste en acoger con entusiasmo las terapias que demuestran valor clínico agregado contundente, mantener escepticismo constructivo ante subrogados e incierto beneficio neto y defender activamente la equidad y sostenibilidad del sistema de salud.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Fórmulas rápidas de evaluación crítica de innovación terapéutica",
                    "columnas": ["Métrica", "Fórmula operativa", "Interpretación clínica esencial"],
                    "filas": [
                        ["RRR", "(ICe - ICt) / ICe", "Magnifica efectos en bajo riesgo; nunca usar aislada"],
                        ["RRA y NNT", "RRA = ICe - ICt; NNT = 1 / RRA", "Beneficio absoluto; exigir desenlace, plazo e IC 95 %"],
                        ["ARI y NNH", "ARI = IAt - IAe; NNH = 1 / ARI", "Daño absoluto inducido por la terapia"],
                        ["LHH", "NNH / NNT", "Eventos evitados por cada daño (ajustar por gravedad)"],
                        ["ICER", "(C nuevo - C std) / (QALY nuevo - QALY std)", "Costo por año ajustado por calidad vs umbral local"],
                    ],
                },
                "banderas_rojas": [
                    "Tomar decisiones clínicas o compras hospitalarias basándose únicamente en reducción de riesgo relativo (RRR) sin calcular RRA, NNT ni NNH.",
                    "Tratar un desenlace subrogado no validado o una aprobación acelerada como prueba definitiva de supervivencia o valor clínico agregado.",
                    "Ignorar que un NNT pequeño no se sostiene si el paciente tiene un riesgo basal mucho menor que la población reclutada en el ensayo pivote.",
                    "Aprobar fármacos de alto costo para indicaciones masivas evaluando solo el ICER individual sin analizar el impacto presupuestario ni el costo-oportunidad.",
                ],
                "perlas": [
                    "Para un mismo riesgo relativo constante, el NNT disminuye drásticamente en pacientes de alto riesgo basal y crece en bajo riesgo.",
                    "Un NNT sin horizonte temporal, desenlace específico e intervalo de confianza del 95 % carece de utilidad clínica rigurosa.",
                    "El índice de fragilidad de 1 o 2 en un ensayo con decenas de pérdidas de seguimiento alerta que la conclusión p < 0.05 es altamente vulnerable.",
                    "La aprobación acelerada permite acceso temprano en necesidades críticas, pero conlleva mayor incertidumbre sobre beneficio neto y toxicidad tardía.",
                    "Comunicar frecuencias naturales con idéntico denominador ('10 vs 8 de cada 100') empodera decisiones compartidas mucho mejor que porcentajes relativos.",
                    "El verdadero costo-oportunidad de financiar una terapia de valor marginal es la salud que se deja de producir con esos recursos en otros pacientes.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque de medicina de precisión en Medicina Interna R4 con la competencia que protege al paciente y al sistema de salud: la evaluación crítica de la innovación terapéutica, del cálculo de NNT y NNH al costo-oportunidad.",
                "puentes": [
                    "Iniciemos revisando la arquitectura de ensayos pivote, los desenlaces subrogados, las aprobaciones aceleradas y los dominios de sesgo RoB 2.",
                    "Ahora desmontemos la trampa del riesgo relativo calculando RRA, NNT, NNH, razón LHH y su estrecha dependencia del riesgo basal.",
                    "Califiquemos la solidez de los hallazgos mediante certeza GRADE, diferencia clínica mínima importante, índice de fragilidad y reglas de subgrupos.",
                    "Pasemos a la farmacoeconomía esencial: análisis costo-utilidad, QALY, cálculo del ICER y transparencia bajo CHEERS 2022.",
                    "Analicemos luego el costo-oportunidad real, la diferencia entre ICER e impacto presupuestario y la ética distributiva en sistemas finitos.",
                    "Finalicemos con conflictos de interés, gobernanza del Comité de Farmacia y Terapéutica y comunicación clara mediante frecuencias naturales.",
                ],
                "cierre": "Innovación sin evaluación crítica es mercadotecnia; evaluación crítica sin apertura a los verdaderos avances es parálisis. Como internista R4, tu juicio equilibrado es el mayor garante de valor clínico, seguridad y equidad.",
            },
            "tarjetas": [
                card("¿Por qué resulta engañoso evaluar una terapia nueva únicamente mediante reducción de riesgo relativo (RRR)?", "Porque oculta la incidencia basal: una RRR de 50 % produce RRA muy distinta si el evento cae de 40 % a 20 % que si cae de 0.4 % a 0.2 %."),
                card("¿Qué tres elementos indispensables deben acompañar siempre a un valor de NNT?", "El desenlace exacto evaluado, el horizonte temporal del estudio y el intervalo de confianza del 95 %."),
                card("¿Qué mide la razón de verosimilitud de beneficio frente a daño (LHH)?", "LHH = NNH / NNT; estima cuántos eventos se evitan por cada evento adverso inducido, debiendo ponderarse por la gravedad relativa de ambos."),
                card("¿Cómo varía el NNT cuando un tratamiento conserva la misma RRR pero se aplica a un paciente de mayor riesgo basal?", "El NNT disminuye drásticamente porque la reducción de riesgo absoluto (RRA) crece proporcionalmente al riesgo basal."),
                card("¿Qué riesgo conlleva basar prescripción definitiva en una aprobación acelerada con desenlace subrogado?", "Incertidumbre sustancial sobre beneficio real en supervivencia o calidad de vida y seguridad a largo plazo hasta completar ensayos confirmatorios."),
                card("¿Qué cinco dominios evalúa la herramienta Cochrane RoB 2 para riesgo de sesgo en ensayos aleatorizados?", "Aleatorización, desviaciones de intervenciones previstas, datos faltantes, medición del desenlace y reporte selectivo de resultados."),
                card("¿Qué indica un índice de fragilidad (Fragility Index) de 1 o 2 en un ensayo clínico positivo?", "Que bastaría cambiar el desenlace de solo 1 o 2 participantes en el grupo de menos eventos para perder la significancia estadística (p >= 0.05)."),
                card("¿Qué cinco factores disminuyen la certeza de la evidencia en ensayos aleatorizados bajo el enfoque GRADE?", "Riesgo de sesgo, inconsistencia, evidencia indirecta, imprecisión y sesgo de publicación."),
                card("¿Qué significa la diferencia mínima clínicamente importante (MCID)?", "La menor magnitud de cambio en síntomas, función o desenlaces que un paciente percibe como beneficiosa y relevante para modificar manejo."),
                card("¿Qué integra la métrica QALY y cómo se calcula el ICER?", "QALY combina años vividos por calidad de vida (0 a 1); ICER = (Costo nuevo - Costo estándar) / (QALY nuevo - QALY estándar)."),
                card("¿En qué se diferencia el ICER del análisis de impacto presupuestario (BIA)?", "El ICER evalúa eficiencia por unidad de salud individual; el BIA estima el gasto total fiscal acumulado a 1–5 años considerando el volumen poblacional."),
                card("¿Cómo se define el costo-oportunidad en un sistema de salud con presupuesto finito?", "El beneficio en salud que se pierde o deja de producirse al destinar recursos limitados a una intervención en lugar de la mejor alternativa disponible."),
            ],
            "preguntas": [
                preg(
                    "Un fármaco experimental reduce la tasa de mortalidad a 5 años de 2.0 % en placebo a 1.5 % en intervención. ¿Cuál es la RRR, la RRA y el NNT aproximado a 5 años?",
                    [
                        "RRR 50 %, RRA 1.5 %, NNT 2",
                        "RRR 25 %, RRA 0.5 %, NNT 200",
                        "RRR 0.5 %, RRA 25 %, NNT 4",
                        "RRR 20 %, RRA 2.0 %, NNT 50",
                    ],
                    1,
                    "RRR = (2.0 - 1.5)/2.0 = 25 %; RRA = 2.0 % - 1.5 % = 0.5 %; NNT = 100 / 0.5 = 200 pacientes tratados durante 5 años para evitar una muerte.",
                ),
                preg(
                    "Un medicamento evita 1 evento trombótico por cada 40 pacientes tratados (NNT = 40) pero causa 1 hemorragia mayor por cada 20 pacientes tratados (NNH = 20) en 2 años. ¿Cuál es el LHH y su interpretación cautelosa?",
                    [
                        "LHH = 2.0; previene el doble de trombosis que sangrados",
                        "LHH = 0.5; produce aproximadamente 2 hemorragias mayores por cada trombosis evitada, requiriendo ponderar gravedad clínica y generalmente desaconsejando su uso masivo",
                        "LHH = 60; beneficio neto universal garantizado",
                        "LHH = 0; el fármaco no produce ningún efecto biológico",
                    ],
                    1,
                    "LHH = NNH / NNT = 20 / 40 = 0.5, reflejando mayor frecuencia de daño que de beneficio salvo que la trombosis evitada sea mucho más grave que el sangrado.",
                ),
                preg(
                    "Un tratamiento de prevención cardiovascular presenta una RRR constante de 25 %. Si se aplica en un paciente de prevención primaria (riesgo a 5 años de 4 %) frente a uno de prevención secundaria (riesgo a 5 años de 20 %), ¿qué ocurre con el NNT?",
                    [
                        "El NNT es idéntico en ambos porque la RRR no cambia",
                        "En prevención primaria el NNT es 100 y en secundaria baja a 20, ofreciendo 5 veces más valor absoluto",
                        "En prevención primaria el NNT es 20 y en secundaria sube a 100",
                        "No puede calcularse el NNT cuando el riesgo basal es mayor de 10 %",
                    ],
                    1,
                    "RRA primaria = 1 % (NNT = 100); RRA secundaria = 5 % (NNT = 20). El beneficio absoluto depende decisivamente del riesgo basal.",
                ),
                preg(
                    "¿Cuál de las siguientes afirmaciones describe correctamente el 'índice de fragilidad' en un ensayo clínico aleatorizado con p = 0.04?",
                    [
                        "Mide la prevalencia de osteoporosis y sarcopenia en la cohorte estudiada",
                        "Un índice de fragilidad de 1 con 40 pérdidas de seguimiento revela que el resultado significativo es sumamente inestable y sensible al azar",
                        "Un índice de fragilidad bajo confirma que la certeza GRADE es máxima",
                        "Solo se aplica en estudios cualitativos y reportes de casos aislados",
                    ],
                    1,
                    "Un Fragility Index muy bajo junto con abundantes pérdidas de seguimiento evidencia gran vulnerabilidad de la significancia estadística reportada.",
                ),
                preg(
                    "Un ensayo pivotal muestra mejoría de un desenlace compuesto formado por muerte cardiovascular, infarto y 'hospitalización decidida por el investigador'. Al revisar los componentes individuales, solo la hospitalización subjetiva baja significativamente en un estudio abierto. ¿Qué sesgo crítico debes señalar?",
                    [
                        "Uso de un comparador demasiado potente que minimiza el efecto real",
                        "Riesgo alto de sesgo de medición en ensayo abierto (RoB 2) y dominancia del componente menos duro en el desenlace compuesto",
                        "Validez externa perfecta por inclusión de criterios subjetivos",
                        "Ausencia total de riesgo de spin editorial",
                    ],
                    1,
                    "Mezclar criterios duros con decisiones subjetivas en ensayos no cegados infla artificialmente la significancia del desenlace compuesto.",
                ),
                preg(
                    "Un nuevo fármaco oncológico logra ganancia media de 0.25 QALY frente al estándar con un costo incremental de $500,000 MXN por paciente. ¿Cuál es su ICER?",
                    [
                        "$125,000 MXN por QALY ganado",
                        "$2,000,000 MXN por QALY ganado",
                        "$500,000 MXN por QALY ganado",
                        "$250,000 MXN por QALY ganado",
                    ],
                    1,
                    "ICER = $500,000 / 0.25 = $2,000,000 MXN por QALY ganado, cifra que exige escrutinio estricto frente a umbrales locales de disponibilidad a pagar.",
                ),
                preg(
                    "Una terapia preventiva cuesta $40,000 MXN por QALY (aparentemente costo-efectiva), pero está indicada para 25 % de la población adulta nacional. ¿Por qué un sistema de salud podría no poder financiarla de inmediato?",
                    [
                        "Porque los estudios costo-efectivos nunca aplican en prevención",
                        "Porque el análisis de impacto presupuestario (BIA) muestra un gasto total agregado fiscalmente insostenible pese a un ICER individual aceptable",
                        "Porque el QALY solo mide costos hospitalarios indirectos",
                        "Porque un ICER bajo indica daño clínico inevitable",
                    ],
                    1,
                    "Un ICER aceptable no garantiza sostenibilidad fiscal cuando la población elegible es masiva; el BIA cuantifica el gasto real acumulado.",
                ),
                preg(
                    "¿Cuál es la forma más transparente y comprensible de explicar el beneficio y riesgo de un tratamiento nuevo a un paciente en consulta compartida?",
                    [
                        "Decirle únicamente que 'reduce 40 % su riesgo relativo' sin mencionar efectos adversos",
                        "Usar frecuencias naturales con igual denominador (ej. 'de 100 pacientes como usted, 10 sufren el evento sin fármaco y 8 con fármaco, y 1 sufre un efecto adverso grave')",
                        "Presentar únicamente el valor p y el índice de fragilidad en pantalla",
                        "Entregar el suplemento de modelado Markov sin explicación verbal",
                    ],
                    1,
                    "Las frecuencias naturales con denominador idéntico maximizan la comprensión real del riesgo absoluto y facilitan decisiones alineadas a valores del paciente.",
                ),
            ],
            "caso": {
                "titulo": "Comité de Farmacia y Terapéutica R4: auditando una innovación millonaria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Participas en el Comité de Farmacia y Terapéutica de tu hospital público para decidir si se incorpora un fármaco nuevo para insuficiencia cardiaca ($140,000 MXN/paciente/año). El folleto promocional presume 'reducción de 33 % del riesgo relativo de hospitalización o muerte'. Al leer el artículo original (ensayo abierto, aprobado vía acelerada), notas eventos en 6 % con placebo vs 4 % con fármaco a 2 años, con p = 0.04, índice de fragilidad = 1 y 35 pérdidas en seguimiento, además de 2 % vs 1 % en evento adverso renal grave. ¿Cuál es tu primer análisis numérico?",
                        "opciones": [
                            {"t": "Aprobarlo de inmediato porque una RRR de 33 % garantiza impacto revolucionario en todos los pacientes", "ok": False, "ir": "n1", "fb": "Caíste en la trampa de la RRR: nunca se aprueba un medicamento sin calcular RRA, NNT, NNH y revisar riesgo de sesgo."},
                            {"t": "Calcular RRA = 2 % (NNT = 50 a 2 años), ARI = 1 % (NNH = 100) y LHH = 2, señalando fragilidad estadística extrema, diseño abierto y riesgo de sesgo", "ok": True, "ir": "n2", "fb": "Lectura crítica sobresaliente: tradujiste el titular promocional a medidas absolutas y detectaste vulnerabilidad metodológica real."},
                            {"t": "Reportar un NNT de 3 porque 100 / 33 = 3", "ok": False, "ir": "n1", "fb": "Error aritmético grave: el NNT se calcula como 100 / RRA (%), jamás dividiendo entre la RRR."},
                        ],
                    },
                    "n2": {
                        "texto": "El representante farmacéutico entrega un modelo económico patrocinado afirmando que el fármaco 'vale la pena' usando una perspectiva social optimista y proyectando eficacia constante durante 20 años a partir de solo 2 años de estudio abierto. Con base en CHEERS 2022 y economía de la salud, ¿qué objeción presentas?",
                        "opciones": [
                            {"t": "Cuestionar el supuesto no probado de eficacia sostenida por 20 años, exigir análisis de sensibilidad probabilístico, verificar costos de eventos adversos y calcular el impacto presupuestario total (BIA) y costo-oportunidad", "ok": True, "ir": "n3", "fb": "Evaluación farmacoeconómica de alto nivel: identifica los supuestos críticos que inflan artificialmente el QALY y el ICER."},
                            {"t": "Aceptar cualquier modelo económico financiado por la industria porque los supuestos nunca cambian el ICER", "ok": False, "ir": "n2", "fb": "Ingenuo e incorrecto: variar el horizonte temporal o extrapolar eficacia sin sustento puede alterar el ICER por un factor de 3 a 5."},
                            {"t": "Solicitar que eliminen el denominador QALY y evalúen únicamente cuántas visitas médicas ahorra en la primera semana", "ok": False, "ir": "n2", "fb": "Insuficiente: recortar el horizonte a una semana distorsiona por completo costos y desenlaces en enfermedades crónicas."},
                        ],
                    },
                    "n3": {
                        "texto": "Al revisar el presupuesto hospitalario confirmas que financiar este fármaco para toda la cohorte reduciría fondos para terapia fundacional (iSGLT2, ARNI, betabloqueadores) y enfermería especializada. El análisis por subgrupos preespecificado e interacción sólida sugiere mayor riesgo basal en pacientes en clase NYHA III con hospitalizaciones repetidas. ¿Qué recomendación equilibrada emites al comité?",
                        "opciones": [
                            {"t": "Rechazar su uso masivo universal para proteger la terapia fundacional y, solo si se negocia precio o acuerdo de valor, restringirlo a un subgrupo piloto de máximo riesgo absoluto con reevaluación estricta y evidencia confirmatoria pendiente", "ok": True, "ir": "fin", "fb": "Decisión madura de justicia distributiva: protege el costo-oportunidad, prioriza la terapia fundacional y condiciona la innovación a valor clínico real y precio sostenible."},
                            {"t": "Cortar el suministro de betabloqueadores e iSGLT2 básicos para financiar el fármaco nuevo en todos los pacientes", "ok": False, "ir": "n3", "fb": "Desastroso costo-oportunidad: retirar terapias fundacionales de altísimo beneficio comprobado aumentaría la mortalidad hospitalaria."},
                            {"t": "Prescribirlo libremente sin criterio ni seguimiento y declarar la deuda al final del ejercicio fiscal", "ok": False, "ir": "n3", "fb": "Inviable financieramente e irresponsable ante los pacientes que dependen de los recursos compartidos."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dictamen ejemplar de nivel R4. Desmontaste la trampa de la RRR, calculaste NNT/NNH/LHH, auditaste supuestos CHEERS 2022 y defendiste el costo-oportunidad institucional sin cerrar la puerta a futuras negociaciones basadas en valor.",
                    },
                },
            },
            "guias": [
                {"nombre": "BMJ — Core GRADE 1: Overview of the Core GRADE Approach (Guyatt G et al.)", "anio": 2025, "url": "https://doi.org/10.1136/bmj-2024-081903"},
                {"nombre": "BMJ — RoB 2: A Revised Tool for Assessing Risk of Bias in Randomised Trials (Sterne JAC et al.)", "anio": 2019, "url": "https://doi.org/10.1136/bmj.l4898"},
                {"nombre": "BMJ — CHEERS 2022: Consolidated Health Economic Evaluation Reporting Standards", "anio": 2022, "url": "https://doi.org/10.1136/bmj-2021-067975"},
                {"nombre": "NICE — Health Technology Evaluations: The Manual", "anio": 2022, "url": "https://www.nice.org.uk"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(2, build_lessons(), anio="R4")
