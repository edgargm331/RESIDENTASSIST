"""Generador de Medicina Interna R2 Bloque 5: Reumatología e Inmunología Clínica.
Produce apps/study/galeria/mi-r2-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r2-b5-svg-ar-espondilo",
        "Artritis reumatoide y espondiloartritis: criterios y estrategia Treat-to-Target",
        "ACR/EULAR 2010 · Metotrexato primera línea · Espondiloartritis axial HLA-B27 · Artritis psoriásica",
        [
            ("AR Diagnóstico", "Poliartritis simétrica MCF/IFP/muñecas >6 sem + FR/anti-CCP + VSG/PCR (ACR/EULAR >=6 pts)", "Anti-CCP tiene especificidad >95 % y predice enfermedad erosiva; el pannus sinovial destruye cartílago y hueso marginal."),
            ("Treat-to-Target AR", "FARME convencional 1ª línea: metotrexato 15–25 mg/sem + ácido fólico (puente corto con esteroide)", "Si falla o alto riesgo: agregar bFARME (anti-TNF, anti-IL-6, abatacept, rituximab) o iJAK previa prueba obligatoria de TB latente y VHB."),
            ("EspA Axial", "Dolor lumbar inflamatorio <45 años, rigidez >30 min, mejora con ejercicio, sacroilitis RM STIR, HLA-B27", "1ª línea: AINEs dosis plenas + fisioterapia -> si falla: anti-TNF o anti-IL-17. El metotrexato NO sirve para enfermedad axial."),
            ("Artritis Psoriásica", "Psoriasis cutánea/ungueal + dactilitis ('dedo en salchicha') + entesitis + afectación interfalángica distal", "Vigilar subluxación atlantoaxoidea preoperatoria en AR de larga evolución y EPID como manifestación extraarticular grave."),
        ],
        nota="Nunca inicies un biológico o inhibidor JAK sin tamizar primero tuberculosis latente (PPD/IGRA + Rx tórax) y hepatitis B (HBsAg + anti-HBc).",
    )
    write_clinical_svg(
        "mi-r2-b5-svg-lupus-saf",
        "Lupus eritematoso sistémico (LES) y síndrome antifosfolípido (SAF)",
        "EULAR/ACR 2019 (ANA >=1:80) · Hidroxicloroquina universal · Warfarina en SAF · CAPS",
        [
            ("Criterios y Serología", "Entrada obligatoria ANA >=1:80 + >=10 pts en dominios clínicos/inmunológicos (EULAR/ACR 2019)", "Anti-dsDNA y consumo C3/C4 reflejan actividad y nefritis; anti-Sm es muy específico; anti-Ro/SSA causa lupus neonatal y bloqueo AV."),
            ("Manejo Base LES", "Hidroxicloroquina OBLIGATORIA en todos los pacientes (reduce brotes, daño orgánico y mortalidad)", "Minimizar esteroides (<5 mg/d prednisona o retiro); ahorradores: azatioprina, micofenolato, metotrexato, belimumab o anifrolumab."),
            ("SAF (ACR/EULAR 2023)", "Trombosis arterial/venosa o morbilidad obstétrica + AL, aCL o anti-beta2GPI persistentes >=12 sem", "Anticoagulación indefinida con WARFARINA (INR 2–3); EVITAR ACODs en triple positivo o trombosis arterial (riesgo de retrombosis)."),
            ("SAF Catastrófico", "Microtrombosis >=3 órganos en <1 semana con alta mortalidad: requiere triple terapia inmediata", "Anticoagulación plena (HNF) + pulsos de metilprednisolona IV + plasmaféresis y/o inmunoglobulina IV."),
        ],
        nota="Toda paciente con LES debe recibir hidroxicloroquina (vigilando tamizaje oftalmológico macular) y fotoprotección estricta.",
    )
    write_clinical_svg(
        "mi-r2-b5-svg-esclerosis-miopatias",
        "Esclerosis sistémica, síndrome de Sjögren y miopatías inflamatorias",
        "Limitada vs difusa · Crisis renal esclerodérmica (IECA) · Sjögren · Dermatomiositis y cáncer",
        [
            ("Esclerosis Sistémica", "Limitada (CREST, anti-centrómero -> riesgo HAP tardía) vs Difusa (anti-Scl-70 / ARN-pol III -> EPID y CRE)", "Raynaud secundario muestra capilaroscopía anormal: 1ª línea nifedipino/amlodipino, 2ª línea sildenafil o prostaciclinas."),
            ("Crisis Renal (CRE)", "HTA acelerada + LRA oligúrica + anemia hemolítica microangiopática (desencadenada por esteroides >15 mg/d)", "Urgencia absoluta: iniciar CAPTOPRIL/IECA inmediatamente y continuar aunque suba la creatinina; evitar esteroides dosis altas."),
            ("Síndrome Sjögren", "Síndrome seco (ojo y boca) + anti-Ro/SSA y anti-La/SSB + biopsia glándula salival menor (sialoadenitis focal)", "Vigilar tumefacción parotídea persistente, hipocomplementemia y crioglobulinas por riesgo elevado de linfoma MALT."),
            ("Miopatías Inflam.", "Debilidad proximal simétrica + CK elevada; Dermatomiositis (heliotropo, Gottron) exige tamizaje de CÁNCER", "Síndrome antisintetasa (anti-Jo-1): miositis + EPID + artritis + manos de mecánico; cuerpos de inclusión NO responde a esteroides."),
        ],
        nota="En crisis renal esclerodérmica, suspender el IECA por miedo a una ligera alza inicial de creatinina empeora la mortalidad y el riesgo de diálisis.",
    )
    write_clinical_svg(
        "mi-r2-b5-svg-vasculitis",
        "Vasculitis sistémicas: clasificación de Chapel Hill por calibre vascular",
        "Grandes vasos (ACG/Takayasu) · Mediano vaso (PAN) · Pequeño vaso ANCA vs inmunocomplejos",
        [
            ("Grandes Vasos", "ACG (>50 años, cefalea temporal, claudicación mandibular, PMR) y Takayasu (<40 años, asimetría de pulsos)", "Ante sospecha de ACG inicia prednisona INMEDIATA (<=60 mg/d o pulsos IV si pérdida visual) SIN esperar biopsia temporal + tocilizumab."),
            ("Mediano Vaso (PAN)", "Poliarteritis nodosa: microaneurismas renales/mesentéricos, mononeuritis múltiple, úlceras; asociada a VHB", "Clave diferencial: la PAN respeta clásicamente el pulmón y es ANCA negativa; tratar VHB si positivo + inmunosupresión."),
            ("Pequeño Vaso ANCA", "GPA (c-ANCA/PR3: vía aérea sup + pulmón + riñón), MPA (p-ANCA/MPO sin granulomas), EGPA (asma + eosinofilia)", "Inducción en enfermedad grave: esteroides + rituximab o ciclofosfamida (+ avacopán); mantenimiento con rituximab."),
            ("Inmunocomplejos", "Vasculitis por IgA (Henoch-Schönlein: púrpura palpable + artritis + dolor abdominal + nefritis) y crioglobulinemia", "Crioglobulinemia mixta: asociada a VHC (C4 muy bajo, factor reumatoide +); tratar infección viral + rituximab en casos graves."),
        ],
        nota="La pérdida visual monocular en arteritis de células gigantes es una emergencia neuro-oftalmológica: el esteroide se da al instante, la biopsia después.",
    )
    write_clinical_svg(
        "mi-r2-b5-svg-cristales-fibromialgia",
        "Artropatías por cristales (gota y CPPD) y fibromialgia",
        "Birrefringencia negativa vs positiva · Meta ácido úrico <6 mg/dL · Sensibilización central",
        [
            ("Gota Aguda", "Podagra / monoartritis súbita; confirmar con artrocentesis: agujas con birrefringencia FUERTEMENTE NEGATIVA", "Descartar SIEMPRE artritis séptica (Gram y cultivo). Brote: AINE, colchicina dosis baja (1.2 + 0.6 mg) o esteroide si ERC."),
            ("Gota Crónica (THU)", "Indicación: tofos, >=2 brotes/año, daño articular o ERC/litiasis -> alopurinol 100 mg/d titulando a meta <6 mg/dL", "Meta <5 mg/dL en gota tofácea; dar profilaxis 3–6 meses (colchicina/AINE) y NUNCA suspender alopurinol durante un brote agudo."),
            ("CPPD (Pseudogota)", "Rodilla/muñeca en adulto mayor + condrocalcinosis; cristales romboidales birrefringencia DÉBILMENTE POSITIVA", "En pacientes <55–60 años con CPPD investigar siempre hemocromatosis, hiperparatiroidismo primario e hipomagnesemia."),
            ("Fibromialgia", "Dolor generalizado >=3 meses + fatiga + sueño no reparador + niebla cognitiva por sensibilización central", "Tratamiento multimodal: educación + ejercicio aeróbico gradual + TCC + duloxetina/pregabalina/amitriptilina; EVITAR opioides."),
        ],
        nota="El ácido úrico sérico suele estar normal o falsamente bajo durante un ataque agudo de gota: un nivel normal jamás descarta el diagnóstico.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Artritis reumatoide y espondiloartritis
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b5-artritis-reumatoide-espondiloartritis",
            "titulo": "Artritis reumatoide y espondiloartritis",
            "anio": "R2",
            "bloque": 5,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Criterios ACR/EULAR 2010, estrategia Treat-to-Target con FARME/biológicos, espondiloartritis axial y psoriásica",
            "minutos": 18,
            "preguntaInicial": "Una mujer de 42 años consulta por sinovitis simétrica de 3 meses en muñecas, metacarpofalángicas e interfalángicas proximales con rigidez matutina de 90 minutos, anti-CCP en títulos altos y PCR elevada; al mismo tiempo atiendes a un varón de 29 años con lumbalgia nocturna de 8 meses que mejora al caminar y uveítis anterior aguda: ¿qué esquema terapéutico de primera línea corresponde a cada entidad y qué tamizaje infeccioso obligatorio precede a cualquier terapia biológica?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las artritis inflamatorias crónicas representan una causa mayor de discapacidad prevenible y exceso de mortalidad cardiovascular cuando el médico internista identifica tempranamente la ventana de oportunidad terapéutica. Diferenciar la artritis reumatoide —una poliartritis simétrica erosiva mediada por autoanticuerpos y pannus sinovial con impacto pulmonar y vascular— de las espondiloartritis seronegativas —caracterizadas por entesitis, sacroilitis inflamatoria, asociación con HLA-B27 y ausencia de factor reumatoide— transforma por completo la elección de fármacos. En esta lección de R2 integrarás los criterios clasificatorios vigentes, la estrategia Treat-to-Target, el uso seguro de FARME convencionales, biológicos e inhibidores JAK, y las complicaciones sistémicas más relevantes.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología, presentación clínica y criterios ACR/EULAR 2010 de artritis reumatoide",
                        "rotulos": ["Sinovitis simétrica y ventana de oportunidad", "Criterios ACR/EULAR 2010", "Autoanticuerpos FR y anti-CCP", "Imagen temprana y daño estructural"],
                        "puntos": [
                            "La artritis reumatoide (AR) es una enfermedad autoinmune sistémica que surge por interacción entre susceptibilidad genética (alelos HLA-DRB1 del 'epítopo compartido') y desencadenantes ambientales como el tabaquismo y la enfermedad periodontal, promoviendo citrulinación proteica e inflamación persistente de la membrana sinovial. Esta sinovitis forma un tejido hiperplásico invasivo (pannus) rico en linfocitos, macrófagos y fibroblastos que degrada el cartílago articular y genera erosiones óseas marginales. Clínicamente cursa como poliartritis inflamatoria simétrica y aditiva de pequeñas articulaciones de manos y pies (metacarpofalángicas, interfalángicas proximales, muñecas y metatarsofalángicas), respetando clásicamente las interfalángicas distales y la columna dorsolumbar, con rigidez matutina prolongada mayor de 60 minutos.",
                            "Los criterios clasificatorios ACR/EULAR 2010 fueron diseñados para capturar la AR temprana antes de que aparezcan erosiones irreversibles. Se aplican únicamente a pacientes con al menos una articulación con sinovitis clínica definida no explicada por otra enfermedad, sumando cuatro dominios: número y tamaño de articulaciones afectadas (hasta 5 puntos), serología con factor reumatoide o anti-CCP (hasta 3 puntos si títulos altos mayores de 3 veces el límite superior normal), reactantes de fase aguda VSG/PCR elevados (1 punto) y duración de síntomas >=6 semanas (1 punto); una puntuación >=6 clasifica AR definida.",
                            "El factor reumatoide (FR, habitualmente IgM contra la porción Fc de IgG) tiene sensibilidad cercana al 70–80 %, pero especificidad limitada porque puede resultar positivo en síndrome de Sjögren, infección crónica por hepatitis C, endocarditis o adultos mayores sanos. En contraste, los anticuerpos antipéptidos cíclicos citrulinados (anti-CCP/ACPA) poseen una especificidad superior al 95 %, aparecen años antes de los síntomas clínicos y predicen un fenotipo más agresivo, erosivo y con mayor compromiso extraarticular; hasta 15–20 % de los pacientes son seronegativos y exigen excluir artritis psoriásica, espondiloartritis, CPPD y artritis virales.",
                            "Las radiografías basales de manos y pies buscan osteopenia yuxtaarticular, disminución concéntrica del espacio articular y erosiones marginales, mientras que el ultrasonido articular con Doppler de poder y la resonancia magnética detectan sinovitis subclínica, tenosinovitis y edema óseo precoz (predictor directo de erosión). Reconocer y tratar la enfermedad dentro de los primeros 3 a 6 meses (ventana de oportunidad) duplica la probabilidad de remisión sostenida sin daño estructural.",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-ar-espondiloartritis", "Anatomía patológica de la sinovitis erosiva en artritis reumatoide (pannus, erosiones marginales) frente a la entesitis y sacroilitis de las espondiloartritis."),
                        "ejercicio": {
                            "pregunta": "Una mujer de 48 años tiene sinovitis simétrica en muñecas y MCF desde hace 8 semanas con factor reumatoide negativo pero anti-CCP de 190 U/mL y PCR elevada: ¿descartas artritis reumatoide por tener FR negativo?",
                            "respuesta": "No. El anti-CCP posee una especificidad superior al 95 % para artritis reumatoide, suma 3 puntos por título alto en los criterios ACR/EULAR 2010 y predice enfermedad erosiva que requiere inicio temprano de metotrexato.",
                        },
                    },
                    {
                        "titulo": "Estrategia Treat-to-Target y FARME sintéticos convencionales en artritis reumatoide",
                        "rotulos": ["Meta clínica y DAS28/CDAI", "Metotrexato como fármaco ancla", "Terapia puente con glucocorticoides", "Alternativas convencionales y monitoreo"],
                        "puntos": [
                            "El manejo moderno de la AR sigue el principio Treat-to-Target recomendado por ACR y EULAR: medir objetivamente la actividad de la enfermedad cada 1 a 3 meses con índices validados como DAS28, CDAI o SDAI y escalar el tratamiento si no existe mejoría >=50 % a los 3 meses o no se alcanza la meta a los 6 meses, buscando remisión clínica o, en enfermedad erosiva de larga evolución, baja actividad sostenida.",
                            "El metotrexato es el FARME sintético convencional ancla de primera línea salvo contraindicación (hepatopatía activa, consumo excesivo de alcohol, TFG <30 mL/min, citopenias severas o deseo de embarazo inmediato). Se inicia en dosis semanales de 10–15 mg vía oral o subcutánea (nunca diario — error mortal!) titulando en 4–8 semanas hasta 20–25 mg/semana, SIEMPRE acompañado de suplementación con ácido fólico (5 mg/semana o 1 mg/día) para reducir estomatitis, intolerancia gastrointestinal y elevación de transaminasas. Si la dosis oral >=15 mg/semana causa náusea o respuesta incompleta, el cambio a vía subcutánea mejora significativamente la biodisponibilidad y tolerancia.",
                            "Debido a que el metotrexato tarda 6 a 12 semanas en alcanzar su eficacia plena, las guías EULAR respaldan el uso de dosis bajas-moderadas de glucocorticoides como terapia puente de corta duración, con el compromiso estricto de reducirlos y suspenderlos en <=3 meses para evitar osteoporosis, diabetes, infecciones y riesgo cardiovascular.",
                            "Cuando existe contraindicación o intolerancia al metotrexato se emplean leflunomida (altamente teratogénica con circulación enterohepática prolongada; exige lavado con colestiramina ante embarazo no planeado) o sulfasalazina (segura durante el embarazo y la lactancia). La hidroxicloroquina tiene efecto sintomático leve sin frenar erosiones por sí sola y se reserva para enfermedad muy leve o terapia triple combinada. El monitoreo de metotrexato exige biometría hemática, transaminasas y creatinina cada 2–4 semanas durante la titulación inicial y posteriormente cada 8–12 semanas, así como suspenderlo al menos 3 meses antes de buscar embarazo.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-ar-espondilo", "Mapa comparativo de artritis reumatoide y espondiloartritis: criterios ACR/EULAR 2010, estrategia Treat-to-Target con metotrexato y dianas terapéuticas."),
                        "ejercicio": {
                            "pregunta": "¿Por qué una prescripción errónea de metotrexato '15 mg cada 24 horas' en lugar de semanal constituye una emergencia toxicológica y cuál es su antídoto?",
                            "respuesta": "La administración diaria bloquea de forma continua la dihidrofolato reductasa provocando pancitopenia grave, mucositis necrosante y falla hepatorrenal potencialmente letal; exige suspensión inmediata y rescate con ácido folínico (leucovorina) IV.",
                        },
                    },
                    {
                        "titulo": "Terapia biológica, inhibidores JAK y tamizaje de seguridad infecciosa",
                        "rotulos": ["Escalamiento a bFARME e iJAK", "Tamizaje obligatorio TB y VHB", "Seguridad cardiovascular de inhibidores JAK", "Vacunación y manejo en infecciones"],
                        "puntos": [
                            "Si tras 3 a 6 meses con metotrexato en dosis óptima no se alcanza la meta clínica (especialmente con factores de mal pronóstico como anti-CCP altos, erosiones tempranas o alta actividad), se añade un FARME biológico (anti-TNF como adalimumab, etanercept, infliximab, golimumab o certolizumab; bloqueador de IL-6 como tocilizumab o sarilumab; modulador de coestimulación abatacept; o depletor de células B rituximab) o un FARME sintético dirigido inhibidor JAK (tofacitinib, baricitinib, upadacitinib). Combinar biológicos con metotrexato mejora eficacia y reduce inmunogenicidad; los anti-TNF están contraindicados en insuficiencia cardíaca NYHA III–IV y en enfermedades desmielinizantes.",
                            "Antes de iniciar cualquier terapia biológica o inhibidor JAK es OBLIGATORIO descartar tuberculosis latente mediante prueba cutánea de tuberculina (PPD) o ensayo de liberación de interferón gamma (IGRA) más radiografía de tórax, ya que los inhibidores de TNF desestabilizan granulomas y multiplican el riesgo de reactivación de tuberculosis miliar o extrapulmonar. Si resulta positiva y se excluye enfermedad activa, debe iniciarse terapia preventiva de TB latente al menos 1 mes antes del biológico.",
                            "De igual forma es imprescindible solicitar serología completa de hepatitis B (HBsAg, anti-HBc total y anti-HBs) y hepatitis C: la reactivación fulminante de VHB puede ocurrir incluso en portadores con infección resuelta/oculta (HBsAg negativo / anti-HBc positivo), particularmente con rituximab (riesgo muy alto), lo cual exige profilaxis antiviral obligatoria con entecavir o tenofovir mantenida hasta 12 meses después de la última dosis.",
                            "Basado en el ensayo ORAL Surveillance, los inhibidores JAK deben utilizarse con cautela o evitarse frente a biológicos en mayores de 65 años, fumadores activos o pacientes con alto riesgo cardiovascular, tromboembólico venoso o de neoplasias; además incrementan significativamente el riesgo de herpes zóster, por lo que se recomienda la vacuna recombinante inactivada contra zóster, influenza anual y neumococo conjugado, evitando siempre vacunas de virus vivos atenuados bajo inmunosupresión biológica y suspendiendo temporalmente el biológico durante infecciones bacterianas graves o cirugía mayor.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-ar-espondilo", "Escalamiento a FARME biológicos e inhibidores JAK con tamizaje infeccioso obligatorio de tuberculosis latente y hepatitis B."),
                        "ejercicio": {
                            "pregunta": "Un paciente con AR refractaria recibirá rituximab y su panel viral resulta HBsAg negativo, anti-HBc total positivo y anti-HBs negativo: ¿requiere manejo antiviral previo?",
                            "respuesta": "Sí. La depleción de células B con rituximab confiere un riesgo muy alto de reactivación fulminante de hepatitis B oculta en pacientes anti-HBc positivos; es obligatoria la profilaxis con entecavir o tenofovir antes de iniciar y hasta 12 meses tras suspenderlo.",
                        },
                    },
                    {
                        "titulo": "Manifestaciones extraarticulares y complicaciones críticas de la artritis reumatoide",
                        "rotulos": ["Enfermedad pulmonar intersticial (EPID)", "Subluxación atlantoaxoidea cervical", "Riesgo cardiovascular acelerado", "Nódulos, vasculitis y síndrome de Felty"],
                        "puntos": [
                            "La AR es una enfermedad sistémica cuya mortalidad excesiva se explica principalmente por enfermedad cardiovascular aterosclerótica acelerada e infecciones, seguida de enfermedad pulmonar intersticial (EPID). En la AR, la EPID se manifiesta más frecuentemente con patrón de neumonía intersticial usual (NIU) que conlleva peor pronóstico que en otras colagenopatías, asociándose a tabaquismo, sexo masculino y títulos altos de anti-CCP; debe diferenciarse de la rara neumonitis aguda por hipersensibilidad al metotrexato. Cuando progresa la fibrosis pulmonar se combinan inmunomoduladores (micofenolato, rituximab o abatacept) y antifibróticos como nintedanib según las guías de fibrosis pulmonar progresiva.",
                            "La sinovitis crónica de la columna cervical superior puede erosionar el ligamento transverso del atlas provocando subluxación atlantoaxoidea (distancia atlanto-odontoidea anterior >3 mm en radiografía lateral en flexión) o impactación vertical. Antes de cualquier cirugía electiva con intubación orotraqueal en pacientes con AR de larga evolución, cervicalgia o signos piramidales/parestesias, debe evaluarse la estabilidad cervical (y solicitar RM cervical si existen datos de mielopatía) para evitar compresión medular catastrófica.",
                            "La inflamación sistémica crónica duplica el riesgo de infarto al miocardio y eventos vasculares cerebrales (EULAR recomienda aplicar un factor multiplicador de 1.5× al riesgo cardiovascular calculado); controlar eficazmente la actividad inflamatoria con metotrexato o biológicos, minimizar esteroides y gestionar agresivamente lípidos, hipertensión y cese de tabaquismo reduce este riesgo.",
                            "Otras manifestaciones extraarticulares clásicas en AR seropositiva severa incluyen nódulos reumatoides subcutáneos en superficies extensoras, queratoconjuntivitis seca (Sjögren secundario), epiescleritis o escleritis necrosante (urgencia oftalmológica con riesgo de perforación), síndrome del túnel del carpo, vasculitis reumatoide y síndrome de Felty (tríada de AR crónica erosiva + esplenomegalia + neutropenia severa con infecciones recurrentes).",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-ar-espondiloartritis", "Afectación articular erosiva, compromiso axial cervical (subluxación atlantoaxoidea) y manifestaciones extraarticulares graves en artritis reumatoide."),
                    },
                    {
                        "titulo": "Espondiloartritis axial (espondilitis anquilosante) y artritis psoriásica",
                        "rotulos": ["Dolor lumbar inflamatorio y criterios ASAS", "HLA-B27 y resonancia de sacroilíacas", "Terapéutica axial vs periférica", "Artritis psoriásica y dominios clínicos"],
                        "puntos": [
                            "Las espondiloartritis (EspA) comprenden un espectro de enfermedades inflamatorias seronegativas (FR negativo) —incluyendo EspA axial, artritis psoriásica, artritis reactiva posinfecciosa y artritis enteropática asociada a enfermedad inflamatoria intestinal— que comparten entesitis (inflamación en la inserción tendinosa al hueso), sacroilitis, dactilitis y asociación con HLA-B27. El dato cardinal de la espondiloartritis axial es el dolor lumbar inflamatorio: inicio insidioso antes de los 45 años, duración >=3 meses, mejoría con el ejercicio, ausencia de mejoría con el reposo y dolor nocturno que mejora al levantarse.",
                            "En etapas precoces (espondiloartritis axial no radiográfica) las radiografías pélvicas suelen ser normales durante años; la resonancia magnética de articulaciones sacroilíacas en secuencia STIR es el estudio de elección para demostrar edema de médula ósea activo, mientras que la enfermedad avanzada (espondilitis anquilosante) desarrolla esclerosis/anquilosis sacroilíaca y sindesmofitos verticales que fusionan la columna ('columna en caña de bambú') con alto riesgo de fracturas vertebrales transdiscales inestables por traumas mínimos.",
                            "En la EspA axial el tratamiento de primera línea consiste en fisioterapia estructurada y AINEs en dosis antiinflamatorias plenas (evaluando al menos dos AINEs distintos durante 4 semanas). Si persiste actividad alta (BASDAI >=4 o ASDAS >=2.1), el paso siguiente son los biológicos anti-TNF, inhibidores de IL-17 (secukinumab, ixekizumab) o inhibidores JAK. Regla de oro de examen y piso: los FARME convencionales como metotrexato y sulfasalazina NO son eficaces para la enfermedad axial pura (solo sirven para artritis periférica); además, si coexiste enfermedad inflamatoria intestinal activa debe evitarse la clase anti-IL-17 porque puede exacerbarla, prefiriendo anticuerpos monoclonales anti-TNF.",
                            "La artritis psoriásica (APs) afecta hasta al 30 % de los pacientes con psoriasis y se caracteriza por su heterogeneidad de dominios: artritis periférica asimétrica u oligoarticular, afectación característica de articulaciones interfalángicas distales (IFD), dactilitis ('dedo en salchicha'), entesitis (tendón de Aquiles, fascia plantar), distrofia ungueal (pitting, onicólisis) y afectación axial. El manejo se dirige al dominio predominante (metotrexato para periférica/piel; anti-TNF, anti-IL-17, anti-IL-23 o iJAK para entesitis, dactilitis, axial o enfermedad severa). La uveítis anterior aguda unilateral dolorosa es la manifestación extraarticular más frecuente de las EspA y responde mejor a anticuerpos monoclonales anti-TNF (adalimumab/infliximab) que a etanercept.",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-ar-espondiloartritis", "Diferenciación operativa entre espondiloartritis axial (sacroilitis STIR y sindesmofitos), artritis psoriásica (entesitis/dactilitis/IFD) y artritis reumatoide."),
                        "ejercicio": {
                            "pregunta": "Un varón de 31 años con espondilitis anquilosante activa (ASDAS 3.2) sin artritis periférica no responde a dos ciclos completos de AINEs: ¿debes iniciar metotrexato antes de un biológico anti-TNF?",
                            "respuesta": "No. Los FARME convencionales como metotrexato no demuestran eficacia en enfermedad axial pura; tras falla a AINEs y fisioterapia se escala directamente a un anti-TNF o anti-IL-17.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa clínica: Artritis Reumatoide vs. Espondiloartritis Axial vs. Artritis Psoriásica",
                    "columnas": ["Característica", "Artritis Reumatoide", "Espondiloartritis Axial", "Artritis Psoriásica"],
                    "filas": [
                        ["Articulaciones típicas", "Simétrica MCF, IFP, muñecas (respeta IFD)", "Sacroilíacas y columna (lumbar inflamatorio)", "Asimétrica, IFD, dactilitis, entesitis, axial"],
                        ["Marcadores clave", "FR y anti-CCP (+) (especificidad >95 %)", "FR (-), HLA-B27 (+) en ~80–90 %", "FR (-), psoriasis cutánea o ungueal"],
                        ["Lesión estructural", "Erosiones marginales y osteopenia", "Sacroilitis, sindesmofitos ('caña de bambú')", "Erosión + neoformación ('lápiz en copa')"],
                        ["1ª línea farmacológica", "Metotrexato + ácido fólico (puente esteroide)", "AINEs dosis plenas + ejercicio (NO MTX axial)", "AINE / MTX (periférica) -> anti-TNF / IL-17"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir metotrexato diario en lugar de semanal: produce pancitopenia, mucositis necrótica y mortalidad prevenible (siempre indicar el día fijo semanal y ácido fólico).",
                    "Iniciar biológicos anti-TNF o inhibidores JAK sin descartar primero tuberculosis latente (PPD/IGRA + Rx tórax) ni hepatitis B (HBsAg y anti-HBc).",
                    "Intubar a un paciente con artritis reumatoide de larga duración o cervicalgia sin descartar subluxación atlantoaxoidea: riesgo de lesión medular irreversible.",
                    "Retrasar el escalamiento biológico en espondiloartritis axial intentando meses inútiles de metotrexato o esteroides sistémicos crónicos tras falla a AINEs.",
                ],
                "perlas": [
                    "La AR respeta clásicamente las interfalángicas distales (IFD); cuando hay artritis inflamatoria de IFD con uñas punteadas o dedo en salchicha, piensa en artritis psoriásica.",
                    "El anti-CCP supera el 95 % de especificidad para artritis reumatoide y predice progresión erosiva temprana.",
                    "En dolor lumbar inflamatorio de un joven (<45 años) con radiografías normales, la resonancia magnética STIR de sacroilíacas establece el diagnóstico precoz.",
                    "Para la espondiloartritis axial pura refractaria a AINEs el paso directo es anti-TNF o anti-IL-17; el metotrexato no sirve en el esqueleto axial.",
                    "Un paciente con espondilitis anquilosante que sufre trauma mínimo y refiere dolor cervical o dorsal nuevo tiene fractura vertebral inestable hasta demostrar lo contrario con TC/RM.",
                ],
            },
            "guion": {
                "entrada": "Distinguir a tiempo una artritis reumatoide de una espondiloartritis evita años de discapacidad y errores terapéuticos costosos. Hoy vamos a integrar los criterios diagnósticos, la estrategia Treat-to-Target con metotrexato, los candados infecciosos obligatorios antes de biológicos y por qué la enfermedad axial jamás se trata con metotrexato.",
                "puentes": [
                    "Comencemos por reconocer la sinovitis simétrica de la artritis reumatoide, los criterios ACR y EULAR 2010 y el valor real del anti-CCP frente al factor reumatoide.",
                    "Pasemos a la estrategia Treat-to-Target y al manejo seguro del metotrexato semanal como fármaco ancla.",
                    "Revisemos ahora el escalamiento a terapias biológicas e inhibidores JAK junto con el tamizaje obligatorio de tuberculosis latente y hepatitis B.",
                    "No pierdas de vista que la artritis reumatoide es sistémica: repasemos la enfermedad pulmonar intersticial, la subluxación atlantoaxoidea y el riesgo cardiovascular.",
                    "Cerremos comparando la espondiloartritis axial y la artritis psoriásica para elegir el fármaco adecuado según el dominio clínico.",
                ],
                "cierre": "Grábate tres pilares: en artritis reumatoide metotrexato semanal con ácido fólico y meta de remisión; antes de cualquier biológico tamiza tuberculosis latente y hepatitis B; y en espondiloartritis axial que falla a antiinflamatorios escala directo a anti-TNF o anti-IL-17. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "Smolen JS et al. — EULAR Recommendations for the Management of Rheumatoid Arthritis (Ann Rheum Dis 2023)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/36357155/"},
                {"nombre": "Fraenkel L et al. — 2021 ACR Guideline for the Treatment of Rheumatoid Arthritis (Arthritis Rheumatol 2021)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34101376/"},
                {"nombre": "Ramiro S et al. — ASAS-EULAR Recommendations for the Management of Axial Spondyloarthritis (Ann Rheum Dis 2023)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/36270658/"},
                {"nombre": "Gossec L et al. — EULAR Recommendations for the Management of Psoriatic Arthritis (Ann Rheum Dis 2024)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38499325/"},
            ],
            "tarjetas": [
                card("¿Qué articulaciones de la mano afecta típicamente la artritis reumatoide y cuál respeta clásicamente?", "Afecta metacarpofalángicas (MCF), interfalángicas proximales (IFP) y muñecas de forma simétrica, respetando las interfalángicas distales (IFD)."),
                card("¿Qué ventaja diagnóstica tiene el anti-CCP sobre el factor reumatoide en artritis reumatoide?", "Posee una especificidad superior al 95 %, aparece antes de los síntomas y predice enfermedad erosiva agresiva."),
                card("¿Cuál es la frecuencia obligatoria de administración del metotrexato en AR y qué suplemento lo acompaña siempre?", "Una sola vez por SEMANA (nunca diario) acompañado siempre de ácido fólico para reducir hepatotoxicidad, citopenias y mucositis."),
                card("¿Qué dos infecciones latentes es obligatorio tamizar antes de iniciar un biológico anti-TNF o inhibidor JAK?", "Tuberculosis latente (PPD o IGRA + radiografía de tórax) y hepatitis B (HBsAg, anti-HBc total y anti-HBs)."),
                card("¿Cuál es el antídoto específico ante toxicidad aguda por sobredosis o toma diaria accidental de metotrexato?", "Suspensión inmediata del metotrexato y rescate con ácido folínico (leucovorina) intravenoso."),
                card("¿Qué complicación cervical debe descartarse antes de intubar a un paciente con AR de larga evolución?", "Subluxación atlantoaxoidea (distancia atlanto-odontoidea >3 mm en radiografía lateral en flexión) por erosión del ligamento transverso."),
                card("¿Qué patrón radiológico de EPID es más frecuente y de peor pronóstico en la artritis reumatoide?", "El patrón de neumonía intersticial usual (NIU/UIP) con panal de abeja basal subpleural."),
                card("¿Qué tríada define al síndrome de Felty en pacientes con artritis reumatoide crónica?", "Artritis reumatoide seropositiva erosiva de larga data + esplenomegalia + neutropenia severa."),
                card("¿Qué características definen el dolor lumbar inflamatorio propio de la espondiloartritis axial?", "Inicio <45 años, evolución >=3 meses, insidioso, mejora con el ejercicio, no mejora con el reposo y despierta en la segunda mitad de la noche."),
                card("¿Cuál es el estudio de imagen de elección para diagnosticar sacroilitis activa en espondiloartritis axial no radiográfica?", "Resonancia magnética de articulaciones sacroilíacas en secuencia STIR (muestra edema de médula ósea)."),
                card("¿Qué fármacos están indicados tras falla a dos AINEs en espondiloartritis axial pura y cuál NO funciona?", "Se escala directamente a biológicos anti-TNF o anti-IL-17 (o iJAK); el metotrexato NO es eficaz para enfermedad axial."),
                card("¿Qué hallazgos clínicos distinguen a la artritis psoriásica frente a la artritis reumatoide?", "Afectación asimétrica incluyendo interfalángicas distales (IFD), dactilitis ('dedo en salchicha'), entesitis y distrofia ungueal con FR negativo."),
            ],
            "preguntas": [
                preg("Una mujer de 46 años con poliartritis simétrica de MCF, IFP y muñecas de 4 meses, anti-CCP 240 U/mL y PCR elevada, sin comorbilidades ni deseo de embarazo, inicia tratamiento. ¿Cuál es el esquema inicial más adecuado?", ["Hidroxicloroquina en monoterapia por 6 meses", "Metotrexato semanal + ácido fólico con puente corto de prednisona y evaluación Treat-to-Target", "AINEs exclusivamente hasta que aparezcan erosiones", "Doble terapia biológica anti-TNF más anti-IL-6 desde el día uno"], 1, "El metotrexato semanal con ácido fólico es el FARME ancla de primera línea en AR; puede acompañarse de un puente corto de esteroide (<3 meses) con meta de remisión."),
                preg("Un paciente con AR activa refractaria a metotrexato 25 mg/sem será escalado a adalimumab. Su IGRA (QuantiFERON) resulta positivo con radiografía de tórax normal y asintomático respiratorio. ¿Cuál es la conducta correcta?", ["Iniciar adalimumab hoy mismo porque la radiografía es normal", "Descartar TB activa, iniciar tratamiento de TB latente y diferir el anti-TNF al menos 1 mes", "Cambiar adalimumab por infliximab sin tratar la TB latente", "Administrar vacuna BCG antes del biológico"], 1, "Los anti-TNF reactivan TB latente con alta mortalidad; tras descartar TB activa se inicia terapia de infección latente al menos 4 semanas antes del biológico."),
                preg("Un varón de 28 años refiere lumbalgia de 10 meses que lo despierta a las 4 am y mejora al caminar, rigidez matutina de 60 minutos y antecedente de uveítis anterior aguda. La radiografía pélvica es normal y el HLA-B27 es positivo. ¿Cuál es el siguiente estudio diagnóstico más sensible?", ["Determinación de factor reumatoide y anti-CCP", "Gammagrama óseo corporal total", "Resonancia magnética de articulaciones sacroilíacas en secuencia STIR", "Tomografía simple de columna cervical"], 2, "En espondiloartritis axial temprana no radiográfica, la RM STIR de sacroilíacas detecta edema óseo inflamatorio años antes que la radiografía simple."),
                preg("El paciente anterior recibe dos AINEs distintos en dosis máximas durante 8 semanas junto con fisioterapia, pero mantiene dolor lumbar nocturno severo y ASDAS de 3.4 sin artritis periférica. ¿Cuál es la mejor opción terapéutica?", ["Iniciar metotrexato 20 mg semanales por 6 meses", "Iniciar prednisona oral 30 mg diarios de manera indefinida", "Escalar a un anticuerpo monoclonal anti-TNF (ej. adalimumab) o inhibidor de IL-17", "Indicar reposo absoluto en cama y opioides crónicos"], 2, "En espondiloartritis axial refractaria a AINEs el metotrexato no funciona; además el antecedente de uveítis favorece especialmente un anticuerpo monoclonal anti-TNF."),
                preg("Un paciente de 55 años con psoriasis en placas consulta por tumefacción difusa de todo el tercer dedo del pie derecho ('dedo en salchicha'), dolor en la inserción del tendón de Aquiles y artritis de dos interfalángicas distales con FR negativo. ¿Cuál es el diagnóstico más probable?", ["Artritis psoriásica", "Artritis reumatoide clásica", "Artrosis nodal primaria no inflamatoria", "Síndrome de Felty"], 0, "La combinación de dactilitis, entesitis aquílea, artritis de IFD y psoriasis con FR negativo es característica de la artritis psoriásica."),
                preg("Un hombre de 69 años fumador activo con AR refractaria a metotrexato y antecedentes de infarto al miocardio requiere escalar terapia. Según la evidencia de seguridad (ORAL Surveillance), ¿qué clase farmacológica debe evitarse como primera elección frente a un biológico?", ["Inhibidores JAK (ej. tofacitinib)", "Metotrexato subcutáneo", "Ácido fólico", "Fisioterapia articular"], 0, "En mayores de 65 años, fumadores o con alto riesgo cardiovascular/neoplásico, los inhibidores JAK mostraron mayor riesgo de eventos cardiovasculares mayores y cáncer frente a anti-TNF."),
                preg("Una mujer de 61 años con AR seropositiva de 18 años de evolución será sometida a artroplastia de rodilla bajo anestesia general; refiere parestesias fugaces en manos al flexionar el cuello. ¿Qué estudio preoperatorio es obligatorio?", ["Radiografías laterales de columna cervical en flexión y extensión (o RM cervical) para descartar subluxación atlantoaxoidea", "Únicamente radiografía PA de tórax", "Biopsia de glándula salival menor", "Niveles de ácido úrico"], 0, "La subluxación atlantoaxoidea puede causar compresión medular aguda durante la laringoscopía e intubación si no se identifica previamente."),
                preg("Un paciente con AR confunde su receta y toma metotrexato 15 mg DIARIOS durante 10 días, ingresando con úlceras orales extensas, leucocitos de 900/uL y plaquetas de 28,000/uL. Además de suspender el fármaco y dar soporte, ¿qué antídoto específico debe administrarse de inmediato?", ["Vitamina K intravenosa", "N-acetilcisteína", "Hidroxicloroquina", "Ácido folínico (leucovorina) intravenoso"], 3, "La leucovorina (ácido folínico) evita el bloqueo de la dihidrofolato reductasa y rescata a las células hematopoyéticas y mucosas de la toxicidad grave por metotrexato."),
            ],
            "caso": {
                "titulo": "Poliartritis temprana seropositiva y preparación segura para terapia biológica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en consulta de Medicina Interna a una mujer de 39 años con 4 meses de dolor y tumefacción simétrica en ambas muñecas, 2ª y 3ª MCF e IFP, rigidez matutina de 2 horas, FR positivo (120 UI/mL), anti-CCP >300 U/mL y PCR de 24 mg/L. Transaminasas, BH y creatinina son normales, y utiliza método anticonceptivo eficaz. ¿Cuál es la conducta inicial óptima?",
                        "opciones": [
                            {"t": "Clasificar AR temprana seropositiva (ACR/EULAR >=6), iniciar metotrexato semanal + ácido fólico y puente corto de prednisona dosis baja con cita de control en 6–8 semanas", "ok": True, "ir": "n2", "fb": "Excelente manejo Treat-to-Target dentro de la ventana de oportunidad: metotrexato semanal es el ancla y el puente breve de esteroide alivia rápido mientras actúa el FARME."},
                            {"t": "Indicar metotrexato 15 mg diarios por 30 días sin ácido fólico para acelerar la remisión", "ok": False, "ir": "n1", "fb": "Error potencialmente letal: el metotrexato en AR se administra estrictamente una vez por SEMANA y siempre con suplemento de ácido fólico."},
                            {"t": "Mantener solo ibuprofeno 6 meses y esperar a ver si aparecen erosiones en radiografías", "ok": False, "ir": "n1", "fb": "Retrasar el inicio de FARME desperdicia la ventana de oportunidad y permite destrucción articular irreversible."},
                        ],
                    },
                    "n2": {
                        "texto": "A los 5 meses, pese a optimizar metotrexato subcutáneo a 25 mg/semana, la paciente mantiene 6 articulaciones inflamadas, PCR elevada y DAS28 de 4.8. Decides escalar agregando un inhibidor de TNF (adalimumab). ¿Qué paquete de seguridad es OBLIGATORIO solicitar antes de la primera dosis?",
                        "opciones": [
                            {"t": "IGRA (o PPD) + radiografía de tórax para descartar tuberculosis latente, además de panel de hepatitis B (HBsAg, anti-HBc total y anti-HBs) y hepatitis C", "ok": True, "ir": "n3", "fb": "Correcto: prevenir la reactivación de tuberculosis y hepatitis B oculta es el candado de seguridad indispensable antes de todo biológico."},
                            {"t": "Ningún estudio adicional si la paciente no tiene tos ni ictericia", "ok": False, "ir": "n2", "fb": "Peligroso: tanto la tuberculosis latente como la infección oculta por VHB son asintomáticas y pueden reactivarse gravemente con anti-TNF."},
                            {"t": "Sustituir metotrexato por dos biológicos juntos (adalimumab + tocilizumab)", "ok": False, "ir": "n2", "fb": "La combinación de dos biológicos está contraindicada porque multiplica infecciones graves sin mejorar la eficacia."},
                        ],
                    },
                    "n3": {
                        "texto": "La radiografía de tórax y el panel viral son negativos, pero el IGRA resulta positivo; la paciente está completamente asintomática sin datos de TB pulmonar ni extrapulmonar. ¿Qué haces?",
                        "opciones": [
                            {"t": "Iniciar esquema de tratamiento de tuberculosis latente (ej. isoniazida + piridoxina o esquema corto con rifampicina) y comenzar adalimumab tras al menos 4 semanas de cobertura", "ok": True, "ir": "fin", "fb": "Conducta impecable: reduce drásticamente el riesgo de tuberculosis diseminada al iniciar el anti-TNF mientras logra el control de la AR."},
                            {"t": "Prohibir de por vida cualquier biológico y dejarla con prednisona 20 mg diarios indefinidamente", "ok": False, "ir": "n3", "fb": "La TB latente tratada adecuadamente NO contraindica el anti-TNF; dejar esteroides crónicos a dosis altas genera enorme morbilidad."},
                            {"t": "Aplicar hoy mismo adalimumab y repetir el IGRA en 6 meses", "ok": False, "ir": "n3", "fb": "Inaceptable: iniciar anti-TNF con TB latente sin tratamiento expone a tuberculosis miliar mortal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras completar el mes inicial de tratamiento para TB latente se agrega adalimumab manteniendo metotrexato semanal; a los 3 meses la paciente alcanza remisión clínica (DAS28 <2.6) sin daño radiográfico y logra suspender totalmente la prednisona.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Lupus eritematoso sistémico (LES) y síndrome antifosfolípido (SAF)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b5-lupus-saf",
            "titulo": "Lupus eritematoso sistémico (LES) y síndrome antifosfolípido (SAF)",
            "anio": "R2",
            "bloque": 5,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Criterios EULAR/ACR 2019, autoanticuerpos, SLEDAI, hidroxicloroquina, inmunosupresión, SAF y CAPS",
            "minutos": 18,
            "preguntaInicial": "Una mujer de 26 años con eritema malar, artritis, proteinuria de 1.8 g/d, ANA 1:1280, anti-dsDNA alto y C3/C4 consumidos desarrolla además una trombosis venosa profunda proximal con triple positividad persistente de anticuerpos antifosfolípidos: ¿qué fármaco base es obligatorio en todo paciente con LES, qué anticoagulante es de elección en este SAF de alto riesgo y por qué están contraindicados los ACODs?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El lupus eritematoso sistémico (LES) es el arquetipo de enfermedad autoinmune multisistémica mediada por inmunocomplejos, capaz de comprometer desde la piel y las articulaciones hasta el riñón, el sistema nervioso central y la hematopoyesis, generando daño orgánico acumulativo si no se controla sin depender crónicamente de glucocorticoides. Con frecuencia coexiste con el síndrome antifosfolípido (SAF), una trombofilia adquirida autoinmune con alto riesgo de eventos arteriales, venosos y obstétricos. En este tema dominarás los criterios clasificatorios EULAR/ACR 2019, la interpretación clínica de autoanticuerpos, el monitoreo de actividad con SLEDAI, los pilares terapéuticos modernos y el manejo del SAF incluyendo el SAF catastrófico.",
                "secciones": [
                    {
                        "titulo": "Criterios clasificatorios EULAR/ACR 2019 y fenotipos clínicos del LES",
                        "rotulos": ["Criterio de entrada ANA >=1:80", "Dominios clínicos e inmunológicos", "Afectación cutánea, serosa y hematológica", "Compromiso orgánico mayor (renal y neuropsiquiátrico)"],
                        "puntos": [
                            "Los criterios clasificatorios EULAR/ACR 2019 representan un salto en sensibilidad y especificidad (96 % y 93 %) al exigir como criterio de entrada obligatorio la presencia de anticuerpos antinucleares (ANA) >=1:80 por inmunofluorescencia en células HEp-2 al menos una vez en la evolución. A partir de ahí, los criterios se agrupan en siete dominios clínicos (constitucional, hematológico, neuropsiquiátrico, mucocutáneo, seroso, musculoesquelético y renal) y tres dominios inmunológicos, requiriéndose >=10 puntos y al menos un dominio clínico, atribuyendo cada criterio solo si no existe una causa alternativa más probable.",
                            "La fiebre inexplicable constituye el criterio constitucional (2 puntos), pero en un paciente lúpico hospitalizado la primera regla clínica siempre es descartar infección activa antes de atribuir la fiebre a un brote lúpico; como pista orientadora, en un brote lúpico puro la VSG se eleva notablemente mientras la PCR suele permanecer normal o discretamente elevada (salvo en serositis aguda o infección bacteriana agregada). Las manifestaciones mucocutáneas incluyen lupus cutáneo agudo (eritema malar en alas de mariposa que respeta el surco nasogeniano), subagudo fotosensible y discoide crónico cicatricial, úlceras orales indoloras y alopecia no cicatricial.",
                            "El compromiso musculoesquelético suele ser una artritis inflamatoria no erosiva (aunque puede producir deformidad reducible por laxitud ligamentaria tipo artropatía de Jaccoud). Las serositis comprenden pleuritis y pericarditis con derrame; en el ámbito hematológico destacan leucopenia/linfopenia, trombocitopenia autoinmune (evaluando también microangiopatía trombótica si hay esquistocitos) y anemia hemolítica autoinmune con Coombs directo positivo.",
                            "Las afectaciones que más definen el pronóstico vital y el daño acumulado son la nefritis lúpica (presente en hasta 40–50 % de los pacientes, especialmente en población mestiza latinoamericana, exigiendo tamizaje en cada consulta con EGO y relación proteína/creatinina urinaria, así como biopsia renal para distinguir las clases proliferativas III/IV de la membranosa clase V) y el lupus neuropsiquiátrico (psicosis, crisis convulsivas, mielitis transversa, estado confusional agudo o eventos isquémicos, diferenciando siempre mecanismo inflamatorio frente a trombótico asociado a anticuerpos antifosfolípidos).",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-les-saf", "Espectro multisistémico del lupus eritematoso sistémico (LES) y el síndrome antifosfolípido (SAF): dominios cutáneo, articular, seroso, renal y vascular."),
                        "ejercicio": {
                            "pregunta": "Una paciente con LES en tratamiento con micofenolato y prednisona ingresa con fiebre de 39 °C, escalofríos, leucocitosis neutrofílica y PCR de 180 mg/L sin pleuritis ni pericarditis: ¿qué sospechas antes que un brote lúpico?",
                            "respuesta": "Una infección bacteriana invasiva. En brotes lúpicos puros la PCR suele mantenerse normal o baja (salvo serositis) y predominan linfopenia y consumo de C3/C4; siempre se toman cultivos y se descarta infección antes de subir inmunosupresión.",
                        },
                    },
                    {
                        "titulo": "Autoanticuerpos clave y evaluación de actividad (SLEDAI-2K)",
                        "rotulos": ["Anti-dsDNA y anti-Sm", "Anti-Ro/SSA, anti-La y lupus neonatal", "Lupus inducido por fármacos", "Diferenciar actividad vs daño crónico"],
                        "puntos": [
                            "Mientras que los ANA son altamente sensibles (>98 %) pero poco específicos (positivos en otras autoinmunes, infecciones e incluso 10–15 % de sanos en títulos bajos), los anticuerpos anti-DNA de doble cadena (anti-dsDNA) y anti-Smith (anti-Sm) tienen especificidad >95 % para LES. Los títulos de anti-dsDNA fluctúan con la actividad clínica y se elevan junto con consumo del complemento sérico (C3 y C4 bajos) antes o durante brotes de nefritis lúpica, mientras que el anti-Sm no varía con la actividad; los anticuerpos anti-P ribosomal se asocian con psicosis y depresión lúpica grave, y los anti-U1-RNP en títulos altos orientan a enfermedad mixta del tejido conectivo.",
                            "Los anticuerpos anti-Ro/SSA y anti-La/SSB se asocian a lupus cutáneo subagudo, fotosensibilidad extrema y síndrome de Sjögren secundario. En mujeres embarazadas portadoras de anti-Ro/SSA, estos anticuerpos IgG cruzan la placenta desde la semana 16 y pueden producir lupus neonatal (exantema fotosensible transitorio, citopenias) y bloqueo auriculoventricular congénito fetal irreversible, por lo que requieren seguimiento ecocardiográfico fetal seriado entre las semanas 16 y 26 y mantenimiento estricto de hidroxicloroquina (que reduce en más de 50 % la recurrencia del bloqueo cardíaco).",
                            "El lupus inducido por fármacos (clásicamente por hidralazina, procainamida, isoniazida, minociclina o anti-TNF) cursa con artralgias, serositis, ANA positivos y anticuerpos anti-histona (>95 %), respetando habitualmente riñón y sistema nervioso central, y suele resolverse semanas después de retirar el medicamento responsable.",
                            "Para guiar las decisiones terapéuticas por metas (remisión DORIS o estado de baja actividad LLDAS) se emplean índices estandarizados como el SLEDAI-2K (evalúa actividad inflamatoria reversible en los últimos 10–30 días) distinguiéndola cuidadosamente del daño orgánico irreversible acumulado (índice SLICC/ACR, como glomeruloesclerosis cicatrizal, infarto cerebral previo o osteonecrosis) y de complicaciones como infecciones o trombosis no inflamatoria; escalar inmunosupresión por daño crónico o cicatrizal solo suma toxicidad.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-lupus-saf", "Criterios EULAR/ACR 2019 (ANA >=1:80), correlación clínica de autoanticuerpos (anti-dsDNA, anti-Sm, anti-Ro) y monitoreo de actividad con complemento."),
                        "ejercicio": {
                            "pregunta": "Una gestante con LES inactivo y positividad para anti-Ro/SSA pregunta si requiere vigilancia fetal especial además del control obstétrico habitual: ¿qué indicas?",
                            "respuesta": "Vigilancia ecocardiográfica fetal seriada entre las semanas 16 y 26 para detectar bloqueo auriculoventricular congénito de forma precoz y mantenimiento ininterrumpido de hidroxicloroquina durante todo el embarazo.",
                        },
                    },
                    {
                        "titulo": "Pilares terapéuticos modernos en LES (EULAR 2023)",
                        "rotulos": ["Hidroxicloroquina universal", "Estrategia ahorradora de esteroides", "Inmunosupresores convencionales y biológicos", "Prevención de comorbilidades y embarazo"],
                        "puntos": [
                            "La hidroxicloroquina es el pilar terapéutico OBLIGATORIO para prácticamente todos los pacientes con LES salvo contraindicación absoluta (dosis objetivo <=5 mg/kg de peso real/día para minimizar retinopatía). Reduce la frecuencia de brotes, previene daño orgánico acumulado, disminuye eventos trombóticos, mejora el perfil lipídico y glucémico, es completamente segura en el embarazo y lactancia, y prolonga la supervivencia global. Requiere evaluación oftalmológica basal y vigilancia anual con tomografía de coherencia óptica macular (OCT) y campo visual automatizado a partir de los 5 años (o desde el inicio si existe ERC, uso de tamoxifeno o dosis altas).",
                            "Las recomendaciones EULAR 2023 establecen un cambio de paradigma contra el uso crónico de glucocorticoides: los esteroides sirven para controlar rápidamente brotes agudos (pulsos IV de metilprednisolona 250–1,000 mg/día × 1–3 días en compromiso orgánico grave), pero la dosis de mantenimiento debe reducirse a <=5 mg/día de prednisona y, de ser posible, suspenderse completamente gracias al inicio temprano de ahorradores.",
                            "Según el órgano afectado se seleccionan inmunosupresores: metotrexato o azatioprina en afectación cutánea/articular/serosa; micofenolato de mofetilo o ciclofosfamida (esquema Euro-Lupus dosis baja) en nefritis proliferativa o afectación grave de órgano. En nefritis lúpica activa clase III/IV (con o sin V), las guías EULAR 2023 y KDIGO 2024 respaldan considerar terapia combinada inicial agregando belimumab (anti-BLyS/BAFF) o un inhibidor de calcineurina (voclosporina o tacrolimus) al micofenolato para incrementar la remisión renal completa; en enfermedad extrarrenal refractaria, anifrolumab (antagonista del receptor de interferón tipo I) es especialmente eficaz en piel y articulaciones.",
                            "El manejo integral incluye fotoprotección estricta de amplio espectro, profilaxis de osteoporosis cuando se usan esteroides, control estricto de presión arterial y dislipidemia, inmunizaciones inactivadas (influenza, neumococo, zóster recombinante), anticoncepción segura (evitando estrógenos combinados en enfermedad activa o con anticuerpos antifosfolípidos positivos; preferir DIU o métodos solo con progestágeno) y consejería preconcepcional: el embarazo en LES debe planificarse tras >=6 meses de enfermedad inactiva cambiando fármacos teratogénicos (micofenolato, metotrexato, ciclofosfamida) a seguros (hidroxicloroquina, azatioprina, tacrolimus, dosis bajas de prednisona y AAS 100–150 mg desde la semana 12 para prevenir preeclampsia).",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-lupus-saf", "Pilares terapéuticos modernos en LES (EULAR 2023): hidroxicloroquina universal, retiro progresivo de glucocorticoides e inmunomodulación dirigida."),
                        "ejercicio": {
                            "pregunta": "Una paciente con LES en remisión queda embarazada tomando hidroxicloroquina y micofenolato de mofetilo: ¿qué medicamento debes suspender de inmediato y cuál debes mantener sin interrupción?",
                            "respuesta": "Suspender de inmediato el micofenolato de mofetilo (altamente teratogénico; cambiar a azatioprina si requiere inmunosupresor) y MANTENER la hidroxicloroquina durante todo el embarazo y la lactancia.",
                        },
                    },
                    {
                        "titulo": "Síndrome antifosfolípido (SAF): diagnóstico y estratificación de riesgo",
                        "rotulos": ["Criterios ACR/EULAR 2023", "Los tres anticuerpos y persistencia 12 semanas", "Perfil de alto riesgo (triple positivo)", "Trampas en el laboratorio de coagulación"],
                        "puntos": [
                            "El síndrome antifosfolípido (SAF) puede ser primario o secundario (asociado al LES en 30–40 % de los casos). Los criterios clasificatorios ACR/EULAR 2023 utilizan un sistema ponderado que exige al menos un dominio clínico (trombosis venosa, trombosis arterial, enfermedad microvascular como livedo racemosa, nefropatía por SAF o hemorragia alveolar, morbilidad obstétrica —como muerte fetal >=10 semanas, preeclampsia grave/insuficiencia placentaria o pérdidas recurrentes—, valvulopatía cardíaca tipo endocarditis estéril de Libman-Sacks o trombocitopenia moderada) más positividad persistente de anticuerpos antifosfolípidos.",
                            "Los tres ensayos de laboratorio son: anticoagulante lúpico (AL, ensayo funcional de coagulación dependiente de fosfolípidos), anticuerpos anticardiolipina (aCL IgG/IgM en títulos moderados-altos >=40 GPL/MPL) y anticuerpos anti-beta2-glicoproteína I (IgG/IgM). Para descartar elevaciones transitorias por infecciones agudas o fármacos, la positividad debe confirmarse en DOS determinaciones separadas por al menos 12 semanas.",
                            "La estratificación de riesgo guía la terapéutica: la presencia de anticoagulante lúpico y, en especial, la 'triple positividad' (AL + aCL + anti-beta2GPI simultáneos) confieren el riesgo más elevado de trombosis arterial, trombosis venosa recurrente y morbilidad obstétrica grave; en cambio, títulos aislados bajos de IgM tienen menor significado trombótico.",
                            "Paradoja clásica de laboratorio: el anticoagulante lúpico prolonga el TTPa in vitro (y NO corrige en la prueba de mezclas 1:1 con plasma normal porque es un inhibidor, aunque corrige al añadir exceso de fosfolípidos), pero IN VIVO provoca un estado protrombótico severo, no hemorragia (salvo rara hipoprotrombinemia asociada). Además, los anticoagulantes activos (heparina, warfarina, ACODs) interfieren con la prueba de AL generando falsos positivos, mientras que los inmunoensayos de aCL y anti-beta2GPI no se afectan por la anticoagulación.",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-les-saf", "Mecanismo protrombótico del síndrome antifosfolípido (SAF): activación endotelial, triple positividad y trombosis arterial, venosa y microvascular."),
                        "ejercicio": {
                            "pregunta": "Un paciente sin historia de sangrado presenta en estudios preoperatorios TTPa de 58 segundos que NO corrige al realizar mezcla 1:1 con plasma normal: ¿tiene riesgo de sangrado quirúrgico o de trombosis?",
                            "respuesta": "Ante ausencia de sangrado, un inhibidor que no corrige en mezcla 1:1 orienta prioritariamente a anticoagulante lúpico (estado protrombótico, no hemorrágico), aunque siempre debe descartarse un inhibidor adquirido de factor VIII si existiera clínica hemorrágica.",
                        },
                    },
                    {
                        "titulo": "Tratamiento del SAF trombótico, obstétrico y SAF catastrófico (CAPS)",
                        "rotulos": ["Warfarina como estándar en SAF trombótico", "Por qué evitar ACODs en alto riesgo", "Manejo del SAF obstétrico", "Urgencia vital: SAF catastrófico"],
                        "puntos": [
                            "En el SAF con trombosis venosa o arterial no provocada está indicada la anticoagulación indefinida con antagonistas de la vitamina K (warfarina o acenocumarol) con meta de INR 2.0–3.0 (en trombosis arterial recurrente o alto riesgo algunos centros consideran INR 3.0–4.0 o añadir AAS dosis baja). En portadores asintomáticos de perfil de alto riesgo (triple positivos o LES con AL) suele indicarse profilaxis primaria con ácido acetilsalicílico 75–100 mg/día, así como control estricto de factores de riesgo vascular tradicionales y planeación cuidadosa del puente perioperatorio para evitar periodos prolongados sin anticoagulación.",
                            "Ensayos aleatorizados definitivos (TRAPS y ASTRO-APS) demostraron un exceso significativo de eventos trombóticos arteriales (especialmente EVC isquémico) con rivaroxabán y apixabán frente a warfarina en pacientes con SAF triple positivo o con trombosis arterial previa. Por ello, los anticoagulantes orales directos (ACODs) están CONTRAINDICADOS en el SAF triple positivo y en el SAF arterial.",
                            "En el SAF obstétrico durante el embarazo (sin trombosis previa) el manejo estándar consiste en ácido acetilsalicílico en dosis bajas más heparina de bajo peso molecular (HBPM) en dosis profiláctica desde la confirmación del embarazo hasta 6 semanas posparto; en casos obstétricos refractarios se añaden hidroxicloroquina o dosis bajas de prednisona en el primer trimestre. Si la paciente ya tenía SAF trombótico previo, se cambia warfarina (teratogénica entre semanas 6 y 12) a HBPM en dosis terapéutica durante toda la gestación.",
                            "El síndrome antifosfolípido catastrófico (CAPS) afecta a <1 % de los pacientes con SAF pero alcanza una mortalidad del 30–50 %. Se define por microtrombosis rápidamente progresiva en >=3 órganos o sistemas en menos de 1 semana (riñón, pulmón/SDRA, SNC, piel, suprarrenales —donde la trombosis venosa suprarrenal puede provocar hemorragia e insuficiencia suprarrenal aguda—), frecuentemente precipitada por infección, cirugía o suspensión de anticoagulación. Exige TRIPLE TERAPIA emergente sin retraso: anticoagulación plena con heparina no fraccionada IV + pulsos de metilprednisolona IV + recambio plasmático (plasmaféresis) y/o inmunoglobulina IV, tratando agresivamente el detonante infeccioso y añadiendo eculizumab o rituximab en casos refractarios.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-lupus-saf", "Algoritmo de decisión terapéutica en SAF trombótico con warfarina, SAF obstétrico y triple terapia emergente del SAF catastrófico (CAPS)."),
                        "ejercicio": {
                            "pregunta": "Un varón de 34 años con SAF triple positivo acude pidiendo cambiar su warfarina por rivaroxabán para evitar controles de INR: ¿qué le respondes con base en la evidencia?",
                            "respuesta": "Se contraindica el cambio a ACODs: ensayos clínicos (TRAPS/ASTRO-APS) mostraron tasas significativamente mayores de trombosis arterial y EVC con ACODs frente a warfarina en SAF de alto riesgo/triple positivo.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Autoanticuerpos clave en LES y SAF y su utilidad clínica directa",
                    "columnas": ["Anticuerpo / Prueba", "Sensibilidad / Especificidad", "Asociación clínica principal", "Uso para seguimiento"],
                    "filas": [
                        ["ANA (IFI HEp-2)", "Sens >98 % / Esp baja", "Criterio de entrada obligatorio (>=1:80)", "NO se repite para medir actividad"],
                        ["Anti-dsDNA + C3/C4", "Esp >95 %", "Actividad global y nefritis lúpica", "SÍ fluctúa con brotes y nefritis"],
                        ["Anti-Sm", "Esp >99 % / Sens ~25 %", "Confirmatorio de LES", "NO varía con actividad"],
                        ["Anti-Ro / SSA", "Variable (~30–40 %)", "Cutáneo subagudo, Sjögren, bloqueo AV fetal", "Tamizaje obligado en embarazo"],
                        ["AL / aCL / anti-β2GPI", "Confirmar >=12 semanas", "SAF trombótico y obstétrico (triple + = alto riesgo)", "Guía warfarina (NO ACODs si alto riesgo)"],
                    ],
                },
                "banderas_rojas": [
                    "Atribuir fiebre y deterioro general a un 'brote lúpico' sin descartar primero infección bacteriana u oportunista (primera causa de muerte temprana en LES).",
                    "Prescribir ACODs (rivaroxabán, apixabán) en lugar de warfarina a pacientes con SAF triple positivo o antecedente de trombosis arterial: alto riesgo de EVC recurrente.",
                    "Suspender la hidroxicloroquina al diagnosticar embarazo en una mujer con LES: desencadena brotes graves y aumenta el riesgo de pérdida gestacional y bloqueo AV fetal.",
                    "Retrasar la triple terapia (heparina + pulsos de esteroide + plasmaféresis/IgIV) ante falla multiorgánica microtrombótica sugestiva de SAF catastrófico.",
                ],
                "perlas": [
                    "Sin ANA positivos (>=1:80 alguna vez) no se cumplen los criterios clasificatorios EULAR/ACR 2019 de LES.",
                    "Hidroxicloroquina (<=5 mg/kg peso real/día) es universal en LES y se mantiene durante el embarazo y la lactancia.",
                    "El descenso de C3/C4 junto con elevación de anti-dsDNA y aparición de proteinuria o hematuria dismórfica anuncia nefritis lúpica activa.",
                    "El anticoagulante lúpico prolonga el TTPa en el tubo de laboratorio (sin corregir con mezclas 1:1) pero causa TROMBOSIS en el paciente.",
                    "El SAF catastrófico se trata agresivamente con triple terapia inmediata: heparina IV + esteroides IV + plasmaféresis y/o inmunoglobulina IV.",
                ],
            },
            "guion": {
                "entrada": "El lupus eritematoso sistémico y el síndrome antifosfolípido son exámenes constantes de criterio clínico para el internista R2. En esta clase vas a dominar los criterios EULAR y ACR 2019, cómo interpretar los autoanticuerpos sin caer en trampas, por qué la hidroxicloroquina es universal y cuándo la warfarina supera claramente a los anticoagulantes directos.",
                "puentes": [
                    "Iniciemos con el criterio de entrada ANA mayor o igual a uno en ochenta y el espectro clínico del lupus.",
                    "Veamos ahora qué autoanticuerpos te ayudan a vigilar actividad real de la enfermedad y cuáles solo confirman el diagnóstico.",
                    "Pasemos al tratamiento moderno centrado en hidroxicloroquina universal, retiro progresivo de esteroides y biológicos.",
                    "Entremos al síndrome antifosfolípido: cómo confirmarlo a las doce semanas y por qué el anticoagulante lúpico prolonga el TTPa pero causa trombosis.",
                    "Cerremos con la anticoagulación definitiva del SAF trombótico, el manejo obstétrico y la triple terapia urgente del SAF catastrófico.",
                ],
                "cierre": "Recuerda siempre descartar infección antes de culpar a un brote lúpico, mantén hidroxicloroquina en casi todos tus pacientes incluso en el embarazo, y usa warfarina —nunca ACODs— en SAF triple positivo o arterial. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "Fanouriakis A et al. — EULAR Recommendations for the Management of Systemic Lupus Erythematosus: 2023 Update (Ann Rheum Dis 2024)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/37827694/"},
                {"nombre": "Aringer M et al. — 2019 EULAR/ACR Classification Criteria for Systemic Lupus Erythematosus (Arthritis Rheumatol 2019)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31385462/"},
                {"nombre": "Barbhaiya M et al. — 2023 ACR/EULAR Antiphospholipid Syndrome Classification Criteria (Arthritis Rheumatol 2023)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37635643/"},
                {"nombre": "Tektonidou MG et al. — EULAR Recommendations for the Management of Antiphospholipid Syndrome in Adults (Ann Rheum Dis 2019)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31092409/"},
            ],
            "tarjetas": [
                card("¿Cuál es el criterio de entrada obligatorio para aplicar los criterios clasificatorios EULAR/ACR 2019 de LES?", "Presencia de anticuerpos antinucleares (ANA) en título >=1:80 por IFI en células HEp-2 al menos una vez."),
                card("¿Qué marcadores inmunológicos en LES correlacionan estrechamente con actividad de enfermedad y nefritis lúpica?", "Elevación de títulos de anti-dsDNA acompañada de descenso (consumo) del complemento sérico C3 y C4."),
                card("¿Qué riesgo fetal específico confiere la positividad materna de anti-Ro/SSA durante el embarazo?", "Lupus neonatal y bloqueo auriculoventricular congénito fetal; requiere vigilancia ecocardiográfica fetal y mantener hidroxicloroquina."),
                card("¿Qué anticuerpo es característico del lupus inducido por fármacos (hidralazina, procainamida, isoniazida)?", "Anticuerpos anti-histona (>95 %), generalmente sin afectación renal ni del sistema nervioso central."),
                card("¿Cuál es la dosis máxima recomendada de hidroxicloroquina en LES para minimizar toxicidad retiniana?", "<=5 mg/kg de peso real al día, manteniendo el fármaco de forma continua incluso durante embarazo y lactancia."),
                card("¿Cuál es la meta moderna de glucocorticoides de mantenimiento en LES según EULAR 2023?", "<=5 mg/día de prednisona o retiro completo utilizando ahorradores de esteroides desde etapas tempranas."),
                card("¿Cuánto tiempo mínimo debe separar dos mediciones positivas de anticuerpos antifosfolípidos para confirmar SAF?", "Al menos 12 semanas, para excluir elevaciones transitorias por infecciones agudas o medicamentos."),
                card("¿Cómo se comporta el anticoagulante lúpico en el TTPa y en la prueba de mezclas 1:1?", "Prolonga el TTPa in vitro y NO corrige con plasma normal 1:1 (patrón de inhibidor), pero clínicamente produce trombosis."),
                card("¿Qué anticoagulante es de elección en pacientes con SAF triple positivo o trombosis arterial y cuál debe evitarse?", "Warfarina (INR 2–3); deben evitarse los ACODs (rivaroxabán/apixabán) por exceso demostrado de trombosis arterial y EVC."),
                card("¿Cuál es el esquema estándar durante el embarazo en una paciente con SAF obstétrico puro?", "Ácido acetilsalicílico en dosis bajas más heparina de bajo peso molecular (HBPM) en dosis profiláctica hasta 6 semanas posparto."),
                card("¿Cuál es la triple terapia de emergencia ante un síndrome antifosfolípido catastrófico (CAPS)?", "Anticoagulación plena con heparina IV + pulsos de metilprednisolona IV + plasmaféresis y/o inmunoglobulina IV."),
                card("¿Cuál es la primera causa que debe descartarse en un paciente con LES hospitalizado por fiebre nueva?", "Infección activa (bacteriana u oportunista), antes de atribuir el cuadro a actividad lúpica y escalar inmunosupresión."),
            ],
            "preguntas": [
                preg("Una mujer de 25 años con LES presenta artritis, eritema malar, proteinuria de 2.1 g/24 h, cilindros eritrocitarios, anti-dsDNA muy elevado y C3/C4 bajos. Además de planear biopsia renal e inducción inmunosupresora, ¿qué fármaco base debe garantizarse salvo contraindicación?", ["Ciclofosfamida oral de por vida", "Hidroxicloroquina <=5 mg/kg/día de peso real", "AINEs en dosis altas continuas", "Suspender todo tratamiento hasta que baje el anti-dsDNA"], 1, "La hidroxicloroquina es obligatoria en casi todo paciente con LES porque mejora la respuesta renal, reduce brotes, trombosis y mortalidad."),
                preg("Un hombre de 38 años desarrolla un evento vascular cerebral isquémico y 4 meses después una trombosis venosa profunda; presenta anticoagulante lúpico, anticardiolipina IgG alta y anti-beta2-glicoproteína I IgG alta confirmados a las 14 semanas. ¿Cuál es el esquema antitrombótico de elección?", ["Rivaroxabán 20 mg cada 24 horas", "Apixabán 5 mg cada 12 horas", "Warfarina indefinida (antagonista de vitamina K) con meta INR 2.0–3.0", "Ácido acetilsalicílico solo sin anticoagulación"], 2, "En SAF triple positivo y en trombosis arterial, los ensayos clínicos demostraron superioridad y seguridad de warfarina frente a los ACODs."),
                preg("Una mujer de 29 años con LES en remisión (anti-Ro/SSA positivo) acude con prueba de embarazo positiva tomando hidroxicloroquina 300 mg/día y micofenolato 2 g/día. ¿Cuál es el ajuste farmacológico más seguro?", ["Suspender ambos fármacos inmediatamente", "Mantener micofenolato y suspender hidroxicloroquina", "Suspender micofenolato (cambiar a azatioprina si precisa), mantener hidroxicloroquina y añadir AAS desde semana 12", "Iniciar metotrexato semanal en lugar de micofenolato"], 2, "Micofenolato y metotrexato son teratogénicos; hidroxicloroquina y azatioprina son seguros en el embarazo, y la hidroxicloroquina reduce el riesgo de bloqueo AV fetal por anti-Ro."),
                preg("Un paciente hipertenso de 64 años tratado con hidralazina desde hace 14 meses presenta artralgias, derrame pleural bilateral, ANA 1:640 y anticuerpos anti-histona intensamente positivos, con anti-dsDNA negativo y función renal normal. ¿Cuál es el diagnóstico más probable y primera medida?", ["Lupus inducido por fármacos; suspender hidralazina", "Nefritis lúpica clase IV; iniciar pulsos de ciclofosfamida", "SAF catastrófico; iniciar plasmaféresis", "Artritis reumatoide erosiva; iniciar adalimumab"], 0, "La hidralazina es una causa clásica de lupus inducido por fármacos con anti-histona positivo y respeto renal; el pilar es retirar el fármaco."),
                preg("Una paciente de 31 años con SAF conocido suspende warfarina por una cirugía dental y 5 días después ingresa con LRA rápidamente progresiva, infiltrados pulmonares hipoxémicos, deterioro neurológico agudo, livedo reticularis necrosante y esquistocitos. ¿Cuál es el diagnóstico y tratamiento inmediato?", ["Brote cutáneo leve; prednisona oral 10 mg", "Síndrome antifosfolípido catastrófico (CAPS); triple terapia inmediata con heparina IV, pulsos de esteroide y plasmaféresis/IgIV", "Infección urinaria simple; antibiótico oral y egreso", "Reacción adversa a hidroxicloroquina; solo observación"], 1, "La microtrombosis multiorgánica aguda (>=3 órganos en <1 semana) en paciente con SAF define CAPS y exige triple terapia emergente."),
                preg("¿Cuál de los siguientes hallazgos de laboratorio es esperado cuando existe anticoagulante lúpico positivo en un paciente sin anticoagulación?", ["TTPa prolongado que NO corrige al realizar prueba de mezclas 1:1 con plasma normal", "TTPa prolongado que corrige totalmente al mezclar 1:1 con plasma normal", "TP aislado prolongado que corrige con vitamina K en 6 horas", "Fibrinógeno indetectable con tiempo de trombina infinito"], 0, "El anticoagulante lúpico actúa como un anticuerpo inhibidor dependiente de fosfolípidos in vitro, por lo que prolonga el TTPa sin corregir en mezclas 1:1."),
                preg("Una paciente con LES acude asintomática a control rutinario con C3, C4, EGO y BH normales, pero con ANA 1:640 (idéntico al diagnóstico hace 5 años). ¿Qué decisión corresponde respecto al título de ANA?", ["Escalar prednisona a 1 mg/kg por título de ANA elevado", "No modificar el tratamiento ni repetir ANA para vigilar actividad, pues el título de ANA no refleja actividad clínica", "Suspender la hidroxicloroquina porque falló", "Solicitar biopsia renal inmediata"], 1, "Los ANA sirven para diagnóstico/clasificación, nunca para monitorear actividad; para actividad se evalúan clínica, EGO/proteinuria, BH, C3/C4 y anti-dsDNA."),
                preg("Según las guías EULAR 2023 para LES, ¿qué estrategia se prioriza para evitar el daño orgánico acumulado a largo plazo?", ["Mantener prednisona 15 mg diarios indefinidamente en todos los pacientes", "Reducir esteroides a <=5 mg/día (o suspenderlos) introduciendo temprano ahorradores o biológicos como belimumab/anifrolumab", "Evitar inmunosupresores para no usar medicamentos combinados", "Usar solo fotoprotección sin hidroxicloroquina"], 1, "La exposición acumulada a glucocorticoides es uno de los mayores impulsores de daño orgánico, osteoporosis, cataratas, infecciones y eventos cardiovasculares en LES."),
            ],
            "caso": {
                "titulo": "Fiebre, proteinuria y trombosis en mujer joven con lupus y SAF",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa una mujer de 27 años con diagnóstico reciente de LES (ANA 1:1280, anti-dsDNA alto, C3/C4 bajos) por fiebre de 38.6 °C, edema maleolar, artritis y dolor con aumento de volumen asimétrico de la pantorrilla derecha. El USG Doppler confirma TVP femoropoplítea derecha, el EGO muestra hematuria dismórfica y relación proteína/creatinina de 2.4 g/g. ¿Cuál es el paso inicial más seguro?",
                        "opciones": [
                            {"t": "Tomar cultivos para descartar infección antes de escalar inmunosupresión, iniciar anticoagulación inmediata con HBPM/HNF, mantener hidroxicloroquina y planear biopsia renal", "ok": True, "ir": "n2", "fb": "Enfoque impecable de R2: siempre descarta infección ante fiebre en LES, anticoagula la TVP confirmada y programa biopsia renal para definir la clase de nefritis."},
                            {"t": "Administrar pulsos de ciclofosfamida inmediatamente sin descartar infección ni anticoagular la TVP", "ok": False, "ir": "n1", "fb": "Doble error grave: omitir hemocultivos ante fiebre en LES y dejar sin anticoagulación una TVP proximal."},
                            {"t": "Dar de alta con ibuprofeno y vigilar en 1 mes", "ok": False, "ir": "n1", "fb": "Inaceptable: tiene TVP proximal con riesgo de TEP mortal y nefritis lúpica activa."},
                        ],
                    },
                    "n2": {
                        "texto": "Los cultivos resultan negativos, la biopsia renal muestra nefritis lúpica clase IV y el perfil antifosfolípido revela triple positividad (AL, aCL IgG y anti-beta2GPI IgG altos, que luego se confirman a las 12 semanas). ¿Qué anticoagulante oral eliges al egresarla para el largo plazo?",
                        "opciones": [
                            {"t": "Warfarina (antagonista de vitamina K) con meta de INR 2.0–3.0 y seguimiento estrecho", "ok": True, "ir": "n3", "fb": "Correcto: en SAF triple positivo la warfarina es el estándar de oro y los ACODs están contraindicados por riesgo elevado de trombosis arterial."},
                            {"t": "Rivaroxabán 20 mg diarios por comodidad sin monitorear INR", "ok": False, "ir": "n2", "fb": "Contraindicado en SAF triple positivo según los ensayos TRAPS y ASTRO-APS por aumento significativo de eventos arteriales."},
                            {"t": "Suspender anticoagulación a los 3 meses porque el evento ya pasó", "ok": False, "ir": "n2", "fb": "Error: el SAF trombótico triple positivo requiere anticoagulación indefinida por altísima tasa de recurrencia."},
                        ],
                    },
                    "n3": {
                        "texto": "Dos años después, en remisión renal y con prednisona ya suspendida (solo con hidroxicloroquina, micofenolato y warfarina), la paciente expresa deseo de embarazarse el próximo año. ¿Qué consejería preconcepcional es indispensable?",
                        "opciones": [
                            {"t": "Planificar el embarazo tras >=6 meses de remisión estable, cambiar micofenolato a azatioprina antes de concebir, pasar de warfarina a HBPM terapéutica al confirmarse el embarazo, añadir AAS y MANTENER hidroxicloroquina", "ok": True, "ir": "fin", "fb": "Consejería ejemplar: protege a la madre y al feto evitando teratogenicidad de micofenolato y warfarina mientras previene brotes y trombosis."},
                            {"t": "Suspender hidroxicloroquina y mantener micofenolato y warfarina durante el primer trimestre", "ok": False, "ir": "n3", "fb": "Justo al revés: micofenolato y warfarina son altamente teratogénicos, mientras que la hidroxicloroquina debe mantenerse siempre."},
                            {"t": "Indicarle que el embarazo está absolutamente prohibido en toda mujer con LES aunque esté en remisión", "ok": False, "ir": "n3", "fb": "Incorrecto: con remisión sostenida >=6 meses y ajuste farmacológico adecuado, la mayoría de las mujeres con LES logran embarazos exitosos."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con la transición preconcepcional a azatioprina, hidroxicloroquina continua, HBPM terapéutica y vigilancia multidisciplinaria, la paciente cursa un embarazo a término sin brote renal ni complicaciones trombóticas.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Esclerosis sistémica, síndrome de Sjögren y miopatías inflamatorias
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b5-esclerosis-sjogren-miopatias",
            "titulo": "Esclerosis sistémica, síndrome de Sjögren y miopatías inflamatorias",
            "anio": "R2",
            "bloque": 5,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Esclerosis limitada vs difusa, crisis renal esclerodérmica, Raynaud, Sjögren y miopatías inflamatorias",
            "minutos": 18,
            "preguntaInicial": "Una mujer de 51 años con esclerosis sistémica cutánea difusa (anti-ARN polimerasa III positivo) recibe prednisona 30 mg/día por artralgias y a las 3 semanas ingresa con TA 210/125 mmHg, creatinina de 3.2 mg/dL, esquistocitos y trombocitopenia: ¿qué emergencia renal precipitó el esteroide, qué fármaco debes iniciar de inmediato aunque la creatinina siga subiendo al principio y qué tamizaje obligatorio exige una dermatomiositis de reciente diagnóstico?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La esclerosis sistémica, el síndrome de Sjögren primario y las miopatías inflamatorias idiopáticas conforman un grupo de enfermedades autoinmunes sistémicas cuya morbilidad depende de la detección precoz de daño visceral específico: fibrosis pulmonar, hipertensión arterial pulmonar, crisis renal esclerodérmica, linfoma asociado a mucosas y neoplasias ocultas. En esta lección de R2 aprenderás a estratificar los fenotipos mediante su perfil de autoanticuerpos, capilaroscopía y tamizaje cardiopulmonar anual, manejar el fenómeno de Raynaud y la crisis renal esclerodérmica sin errores fatales, y diferenciar las miopatías inflamatorias con sus alertas oncológicas.",
                "secciones": [
                    {
                        "titulo": "Esclerosis sistémica: fenotipos limitado vs. difuso y perfil de autoanticuerpos",
                        "rotulos": ["Tríada fisiopatológica", "Cutánea limitada vs difusa", "Autoanticuerpos predictores de órgano", "Tamizaje visceral obligatorio"],
                        "puntos": [
                            "La esclerosis sistémica (ES) se define por la tríada de vasculopatía obliterativa de pequeños vasos (cuyo síntoma centinela es el fenómeno de Raynaud en >95 % de los casos), desregulación autoinmune con autoanticuerpos específicos y fibrosis progresiva de la piel y órganos internos (pulmón, tubo digestivo, corazón y riñón). La extensión del engrosamiento cutáneo (esclerodactilia, piel tensa medida con el índice modificado de Rodnan) divide la enfermedad en dos grandes subtipos con trayectorias clínicas muy distintas.",
                            "La esclerosis sistémica cutánea LIMITADA restringe el engrosamiento cutáneo distalmente a codos y rodillas (y la cara); corresponde clásicamente al espectro CREST (calcinosis, Raynaud de larga evolución, dismotilidad esofágica, esclerodactilia y telangiectasias). Se asocia a anticuerpos anti-centrómero y conlleva un riesgo característicamente alto de desarrollar hipertensión arterial pulmonar (HAP grupo 1) tardía e isquemia digital crónica.",
                            "La esclerosis sistémica cutánea DIFUSA compromete rápidamente la piel proximal (brazos, muslos y tronco) dentro de los primeros años desde el inicio del Raynaud y suele mostrar roces tendinosos palpables. Se asocia a anticuerpos anti-topoisomerasa I (anti-Scl-70, fuerte predictor de enfermedad pulmonar intersticial fibrosante temprana, generalmente patrón NINE) y anticuerpos anti-ARN polimerasa III (el marcador de mayor riesgo para crisis renal esclerodérmica, ectasia vascular antral gástrica o 'estómago en sandía' y neoplasias sincrónicas).",
                            "Dado que la EPID y la HAP son actualmente las dos principales causas de mortalidad en ES, todo paciente recién diagnosticado requiere pruebas de función pulmonar basales con DLCO, TCAR de tórax y ecocardiograma transtorácico anual (algoritmo DETECT) para detectar compromiso cardiopulmonar antes de que produzca disnea avanzada. Para la EPID activa o progresiva las guías EULAR 2023 respaldan micofenolato de mofetilo como primera línea, tocilizumab en ES difusa temprana inflamatoria, ciclofosfamida o rituximab en casos graves y nintedanib como antifibrótico adyuvante; la dismotilidad esofágica y el reflujo grave se tratan agresivamente con inhibidores de bomba de protones.",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-esclerosis-miositis", "Estratificación de la esclerosis sistémica cutánea limitada frente a la difusa y correlación de autoanticuerpos con compromiso visceral cardiopulmonar y renal."),
                        "ejercicio": {
                            "pregunta": "Una mujer de 57 años con esclerosis sistémica limitada anti-centrómero positiva presenta disnea progresiva; su CVF es del 88 % del predicho pero la DLCO cayó a 46 % (relación CVF/DLCO >1.6) con TCAR sin fibrosis: ¿qué complicación debes descartar?",
                            "respuesta": "Hipertensión arterial pulmonar (HAP grupo 1). Una caída aislada y desproporcionada de la DLCO con parénquima pulmonar normal es la pista clásica de vasculopatía pulmonar; aplica el algoritmo DETECT con ecocardiograma y confirma mediante cateterismo cardíaco derecho.",
                        },
                    },
                    {
                        "titulo": "Fenómeno de Raynaud y la urgencia de la crisis renal esclerodérmica",
                        "rotulos": ["Raynaud primario vs secundario", "Escalamiento terapéutico en Raynaud y úlceras", "Crisis renal esclerodérmica (CRE)", "Regla de oro con IECA y evitar esteroides"],
                        "puntos": [
                            "El fenómeno de Raynaud consiste en episodios vasoespásticos desencadenados por frío o estrés con cambios trifásicos de color en los dedos (palidez isquémica -> cianosis -> hiperemia reactiva). El Raynaud primario suele iniciar en mujeres jóvenes (<30 años), es simétrico, sin úlceras digitales, con ANA negativos y capilaroscopía del lecho ungueal normal; el Raynaud secundario inicia más tarde, es asimétrico, genera úlceras isquémicas/necrosis digital y muestra patrón esclerodérmico en la capilaroscopía (megacapilares, microhemorragias y áreas avasculares).",
                            "El manejo del Raynaud secundario comienza con medidas estrictas de abrigo central y periférico, suspensión absoluta del tabaquismo y evitación de vasoconstrictores (betabloqueadores no selectivos, simpaticomiméticos, ergotamínicos). La primera línea farmacológica son los calcioantagonistas dihidropiridínicos de acción prolongada (nifedipino o amlodipino); si persisten úlceras digitales activas se escalan inhibidores de fosfodiesterasa-5 (sildenafil), análogos de prostaciclina IV (iloprost en isquemia crítica digital) y bosentán (antagonista de endotelina) para prevenir la aparición de nuevas úlceras.",
                            "La crisis renal esclerodérmica (CRE) ocurre típicamente en los primeros 4–5 años de ES difusa (especialmente con anti-ARN polimerasa III o engrosamiento cutáneo rápidamente progresivo, exigiendo automonitoreo domiciliario frecuente de presión arterial) y puede desencadenarse por dosis moderadas-altas de glucocorticoides (>15 mg/día de prednisona). Se presenta con hipertensión arterial severa de inicio abrupto (aunque ~10 % son normotensivas y conllevan aún peor pronóstico por retraso diagnóstico), lesión renal aguda oligúrica rápidamente progresiva, retinopatía hipertensiva y anemia hemolítica microangiopática con trombocitopenia e hiperreninemia masiva.",
                            "El tratamiento de emergencia de la CRE son los INHIBIDORES DE LA ECA (clásicamente captopril por su rápida titulación de acción corta) para bloquear el eje renina-angiotensina y normalizar la presión arterial de forma escalonada en 72 horas. Regla crítica de piso: NUNCA suspendas el IECA aunque la creatinina continúe elevándose los primeros días o incluso si el paciente requiere diálisis temporal, ya que mantener el IECA permite la recuperación renal hasta en la mitad de los casos durante 12–24 meses; los IECA NO se indican profilácticamente antes de que exista CRE, pero en ES difusa se evitan dosis altas de esteroides.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-esclerosis-miopatias", "Manejo escalonado del fenómeno de Raynaud secundario y protocolo urgente con IECA en la crisis renal esclerodérmica."),
                        "ejercicio": {
                            "pregunta": "¿Por qué debes evitar prednisona 30–60 mg/día en un paciente con esclerosis sistémica cutánea difusa reciente y qué pasa si desarrolla hipertensión maligna con LRA?",
                            "respuesta": "Las dosis >15 mg/día de prednisona son el principal precipitante farmacológico de crisis renal esclerodérmica; si ocurre, se inicia inmediatamente captopril/IECA sin suspenderlo aunque suba la creatinina inicialmente.",
                        },
                    },
                    {
                        "titulo": "Síndrome de Sjögren primario: diagnóstico, compromiso extraglandular y riesgo de linfoma",
                        "rotulos": ["Síndrome seco y criterios ACR/EULAR", "Autoanticuerpos anti-Ro/La y biopsia labial", "Manifestaciones extraglandulares", "Vigilancia de linfoma MALT"],
                        "puntos": [
                            "El síndrome de Sjögren primario es una exocrinopatía autoinmune crónica caracterizada por infiltración linfocítica de glándulas salivales y lagrimales que causa xeroftalmía (sensación de arenilla ocular, prueba de Schirmer <=5 mm en 5 min, tinción ocular con verde de lisamina) y xerostomía (dificultad para tragar alimentos secos, caries cervicales rampantes y candidiasis oral recurrente). Los criterios clasificatorios ACR/EULAR 2016 asignan 3 puntos tanto a la positividad de anti-Ro/SSA como a la biopsia de glándula salival menor con sialoadenitis linfocítica focal (puntaje de foco >=1 por 4 mm²), exigiendo >=4 puntos tras excluir radioterapia cefalocervical, infección por VHC/VIH, sarcoidosis y enfermedad relacionada con IgG4.",
                            "Los anticuerpos anti-Ro/SSA (presentes en ~70 %) y anti-La/SSB, junto con hipergammaglobulinemia policlonal y factor reumatoide positivo, son los marcadores serológicos más frecuentes. Cuando el anti-Ro es negativo pero la sospecha clínica es alta, la biopsia labial de glándulas salivales menores establece el diagnóstico confirmatorio.",
                            "Hasta un tercio de los pacientes desarrolla manifestaciones extraglandulares sistémicas evaluables con el índice ESSDAI: fatiga profunda, artralgias/artritis no erosiva, neumopatía intersticial (clásicamente neumonía intersticial linfoide o NINE), neuropatía periférica sensitiva o ganglionopatía dorsal atáxica, vasculitis cutánea crioglobulinémica y acidosis tubular renal distal (tipo 1, causando acidosis hiperclorémica, hipokalemia grave con debilidad muscular y nefrocalcinosis que requiere citrato de potasio).",
                            "El síndrome de Sjögren conlleva el riesgo relativo más elevado de linfoma no Hodgkin (principalmente linfoma de zona marginal tipo MALT en glándula parótida) entre todas las enfermedades reumatológicas (5–10 % a lo largo de la vida). Las señales de alarma obligatorias en cada consulta son: crecimiento parotídeo persistente o unilateral, linfadenopatías, púrpura palpable, consumo de C4, crioglobulinemia y desaparición súbita de un factor reumatoide previamente positivo. El manejo sintomático incluye lágrimas artificiales sin conservadores, higiene dental estricta y secretagogos muscarínicos (pilocarpina o cevimelina).",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-esclerosis-miositis", "Compromiso glandular y extraglandular en enfermedades autoinmunes sistémicas: síndrome de Sjögren, neumopatía intersticial y vigilancia de linfoma MALT."),
                        "ejercicio": {
                            "pregunta": "Un paciente de 61 años consulta por boca y ojos secos severos desde hace 1 año con ANA y anti-Ro negativos; toma amitriptilina y oxibutinina diariamente: ¿qué debes descartar antes de diagnosticar síndrome de Sjögren?",
                            "respuesta": "Causas secundarias de síndrome seco, empezando por fármacos anticolinérgicos, además de VHC, VIH, sarcoidosis, radioterapia previa o enfermedad relacionada con IgG4; si persiste sospecha clínica se realiza biopsia de glándula salival menor.",
                        },
                    },
                    {
                        "titulo": "Miopatías inflamatorias idiopáticas: dermatomiositis, polimiositis y cuerpos de inclusión",
                        "rotulos": ["Debilidad proximal y perfil enzimático", "Signos cutáneos de dermatomiositis y cáncer", "Síndrome antisintetasa (anti-Jo-1)", "Miositis por cuerpos de inclusión (MCI)"],
                        "puntos": [
                            "Las miopatías inflamatorias idiopáticas se manifiestan clásicamente con debilidad muscular PROXIMAL y simétrica de evolución subaguda (dificultad para levantarse de una silla, subir escaleras o peinarse, habitualmente indolora), acompañada de elevación de enzimas musculares (creatina cinasa CK, aldolasa, DHL y AST/ALT — ¡trampa frecuente: confundir AST/ALT elevadas de origen muscular con hepatitis!). El estudio diagnóstico se apoya en electromiografía (potenciales miopáticos polifásicos con irritabilidad de membrana), RM muscular (edema en STIR para guiar biopsia), panel de anticuerpos específicos de miositis y biopsia muscular; la antigua 'polimiositis pura' hoy suele reclasificarse como síndrome antisintetasa, miopatía necrosante inmunomediada o miositis por cuerpos de inclusión.",
                            "La dermatomiositis se distingue por lesiones cutáneas patognomónicas: eritema en heliotropo (color violáceo en párpados superiores), pápulas de Gottron (placas eritemato-violáceas sobre nudillos de MCF e IFP), signo del chal y signo de la V en el escote. En adultos con dermatomiositis (especialmente mayores de 40 años o con anticuerpos anti-TIF1-gamma o anti-NXP2, disfagia o necrosis cutánea) existe una fuerte asociación paraneoplásica (~15–25 % dentro de los 3 años alrededor del diagnóstico), lo que hace OBLIGATORIO un tamizaje exhaustivo de cáncer oculto acorde a edad y sexo (incluyendo TC toracoabdominopélvica y estudios dirigidos); en contraste, el fenotipo clínicamente amiopático con anticuerpos anti-MDA5 cursa con úlceras palmares y EPID rápidamente progresiva de altísima mortalidad.",
                            "El síndrome antisintetasa (prototipo anti-Jo-1, dirigido contra histidil-ARNt sintetasa) configura un fenotipo multisistémico reconocible: miositis + enfermedad pulmonar intersticial frecuentemente severa y precoz + artritis inflamatoria + fenómeno de Raynaud + fiebre + 'manos de mecánico' (hiperqueratosis fisurada en caras laterales de dedos). La miopatía necrosante inmunomediada (anti-SRP o anti-HMGCR asociada a estatinas) produce CK altísima (>5,000–10,000 U/L) y debilidad severa sin mejoría al suspender la estatina.",
                            "La miositis por cuerpos de inclusión (MCI) es la miopatía inflamatoria más frecuente en mayores de 50 años y representa una trampa diagnóstica fundamental: produce debilidad ASIMÉTRICA que afecta precozmente músculos DISTALES (flexores profundos de los dedos, impidiendo abrir frascos) y el cuádriceps (caídas frecuentes), cursa con CK normal o discretamente elevada, muestra vacuolas ribeteadas en la biopsia y NO responde a esteroides ni inmunosupresores (manejo centrado en rehabilitación y manejo de disfagia).",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-esclerosis-miositis", "Fenotipos de las miopatías inflamatorias idiopáticas: dermatomiositis (signos cutáneos y tamizaje oncológico), síndrome antisintetasa y miositis por cuerpos de inclusión."),
                        "ejercicio": {
                            "pregunta": "Una paciente de 47 años presenta pápulas de Gottron, úlceras cutáneas dolorosas en palmas y disnea hipoxémica rápidamente progresiva con CK prácticamente normal y anti-MDA5 positivo: ¿cómo interpretas el cuadro?",
                            "respuesta": "Se trata de dermatomiositis clínicamente amiopática anti-MDA5 positiva, asociada a enfermedad pulmonar intersticial rápidamente progresiva de muy alta mortalidad; exige terapia combinada intensiva inmediata (pulsos de esteroide + inhibidor de calcineurina + ciclofosfamida o rituximab) y soporte estrecho.",
                        },
                    },
                    {
                        "titulo": "Tratamiento de miopatías inflamatorias y enfoque multidisciplinario de colagenopatías",
                        "rotulos": ["Inducción con esteroides y ahorradores", "Inmunoglobulina IV y rituximab", "Diferenciar recaída vs miopatía esteroidea", "Evaluación de disfagia y músculos respiratorios"],
                        "puntos": [
                            "En dermatomiositis, síndrome antisintetasa y polimiositis el tratamiento de inducción comienza con glucocorticoides sistémicos (prednisona 0.5–1 mg/kg/día o pulsos IV de metilprednisolona si hay disfagia severa, afectación respiratoria o EPID rápidamente progresiva), iniciando simultáneamente un fármaco ahorrador de esteroides (metotrexato o azatioprina en afectación muscular predominante; micofenolato de mofetilo o tacrolimus cuando coexiste EPID) junto con profilaxis contra Pneumocystis jirovecii si se combinan dosis altas de esteroides e inmunosupresión intensa.",
                            "La inmunoglobulina intravenosa (IgIV) cuenta con evidencia sólida de ensayo aleatorizado (ProDERM) en dermatomiositis activa o refractaria y es particularmente útil en pacientes con disfagia grave, miopatía necrosante por anti-HMGCR o infección concomitante donde intensificar inmunosupresión resulta arriesgado. El rituximab es una opción de rescate valiosa en enfermedad refractaria, anti-SRP o síndrome antisintetasa.",
                            "Un dilema clínico clásico en seguimiento: tras meses de prednisona en dosis altas, el paciente vuelve a presentar debilidad proximal de cintura pélvica evaluada en escalas objetivas (MMT-8), pero con CK completamente NORMAL y sin edema en la RM muscular. Se trata de miopatía inducida por esteroides (no una recaída de la miositis!), cuyo tratamiento es REDUCIR el esteroide y reforzar rehabilitación física estructurada.",
                            "En toda miopatía inflamatoria hospitalizada deben evaluarse dos emergencias silenciosas: la disfagia orofaríngea por compromiso de musculatura estriada del tercio superior esofágico (riesgo de neumonía aspirativa, requiriendo evaluación de deglución y terapia de lenguaje) y la debilidad diafragmática/intercostal o EPID rápidamente progresiva (asociada a anti-MDA5), que exigen vigilancia estrecha de la capacidad vital forzada y manejo temprano con neumología y terapia intensiva.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-esclerosis-miopatias", "Inducción inmunosupresora, uso de inmunoglobulina IV y diferenciación entre recaída de miositis y miopatía inducida por glucocorticoides."),
                        "ejercicio": {
                            "pregunta": "Un paciente con dermatomiositis tratado 4 meses con prednisona 60 mg/día empeora su debilidad proximal en muslos, pero su CK bajó de 4,500 a 85 U/L y la RM no muestra edema muscular: ¿subes o bajas la prednisona?",
                            "respuesta": "Reduces progresivamente la prednisona: una debilidad proximal con CK normal y sin inflamación en RM tras meses de esteroides altos corresponde a miopatía esteroidea, no a recaída de la miositis.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Perfil de autoanticuerpos y alertas clínicas en ES, Sjögren y Miopatías",
                    "columnas": ["Entidad / Subtipo", "Autoanticuerpo clave", "Complicación mayor asociada", "Acción clínica crítica"],
                    "filas": [
                        ["ES cutánea limitada", "Anti-centrómero", "Hipertensión arterial pulmonar (HAP)", "Ecocardiograma + DLCO anual"],
                        ["ES cutánea difusa", "Anti-Scl-70 / Anti-ARN pol III", "EPID temprana / Crisis renal esclerodérmica", "TCAR basal; IECA urgente en CRE; evitar esteroides altos"],
                        ["Síndrome de Sjögren", "Anti-Ro/SSA, anti-La/SSB", "Linfoma MALT parotídeo, ATR distal", "Vigilar parotidomegalia persistente y C4 bajo"],
                        ["Dermatomiositis", "Anti-TIF1-γ, anti-NXP2, anti-Mi-2", "Neoplasia oculta (15–25 % en adultos)", "Tamizaje integral de cáncer al diagnóstico"],
                        ["Síndrome antisintetasa", "Anti-Jo-1 (y otros tRNA-sint.)", "EPID grave + manos de mecánico", "TCAR + esteroide + micofenolato/tacrolimus"],
                    ],
                },
                "banderas_rojas": [
                    "Suspender el IECA en una crisis renal esclerodérmica porque la creatinina aumentó los primeros días: condena al paciente a falla renal terminal o muerte.",
                    "Administrar prednisona en dosis >15–20 mg/día en esclerosis sistémica cutánea difusa temprana sin vigilancia estrecha: principal detonante de crisis renal esclerodérmica.",
                    "Omitir el tamizaje dirigido de cáncer oculto en un adulto con dermatomiositis recién diagnosticada (especialmente con anti-TIF1-gamma positivo).",
                    "Tratar una miositis por cuerpos de inclusión (debilidad distal asimétrica de flexores de dedos + cuádriceps en >50 años) con años de esteroides inútiles y tóxicos.",
                ],
                "perlas": [
                    "Anti-centrómero -> ES limitada -> riesgo de HAP; anti-Scl-70 -> ES difusa -> EPID; anti-ARN polimerasa III -> crisis renal esclerodérmica.",
                    "La crisis renal esclerodérmica se trata con IECA (captopril) de inmediato y de manera sostenida incluso si el paciente requiere diálisis transitoria.",
                    "En síndrome de Sjögren, la hipertrofia parotídea persistente, el descenso de C4 y la desaparición del factor reumatoide son banderas rojas de linfoma MALT.",
                    "Transaminasas elevadas (AST/ALT) con bilirrubina normal y debilidad proximal obligan a medir creatina cinasa (CK) antes de asumir hepatitis.",
                    "El síndrome antisintetasa (anti-Jo-1) combina miositis, EPID, artritis, Raynaud, fiebre y manos de mecánico.",
                ],
            },
            "guion": {
                "entrada": "En esclerosis sistémica, síndrome de Sjögren y miopatías inflamatorias, los autoanticuerpos te avisan con años de anticipación qué órgano corre peligro. Hoy vas a aprender a evitar los tres errores clásicos del internista: desencadenar o sub-tratar una crisis renal esclerodérmica, pasar por alto un linfoma en Sjögren y olvidar el tamizaje de cáncer en dermatomiositis.",
                "puentes": [
                    "Empecemos diferenciando la esclerosis sistémica limitada de la difusa y qué órgano vigilar según cada autoanticuerpo.",
                    "Pasemos ahora al manejo escalonado del fenómeno de Raynaud y a la regla vital de los IECA en la crisis renal esclerodérmica.",
                    "Revisemos el síndrome de Sjögren primario, sus manifestaciones extraglandulares y las señales de alarma de linfoma MALT.",
                    "Analicemos las miopatías inflamatorias, distinguiendo la dermatomiositis y el síndrome antisintetasa de la miositis por cuerpos de inclusión.",
                    "Cerremos con el tratamiento racional de las miopatías y cómo distinguir una recaída verdadera de una miopatía inducida por esteroides.",
                ],
                "cierre": "Llévate estas claves prácticas: en crisis renal esclerodérmica captopril inmediato sin suspenderlo; en Sjögren vigila parótida y C4 por riesgo de linfoma; y en toda dermatomiositis del adulto busca siempre una neoplasia oculta. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "Del Galdo F et al. — EULAR Recommendations for the Treatment of Systemic Sclerosis: 2023 Update (Ann Rheum Dis 2024)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/39384359/"},
                {"nombre": "Ramos-Casals M et al. — EULAR Recommendations for the Management of Sjögren's Syndrome (Ann Rheum Dis 2020)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31672775/"},
                {"nombre": "Oldroyd AGS et al. — International Guideline for Idiopathic Inflammatory Myopathy-Associated Cancer Screening (Nat Rev Rheumatol 2023)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37945791/"},
                {"nombre": "Aggarwal R et al. — Trial of Intravenous Immune Globulin in Dermatomyositis (ProDERM, NEJM 2022)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/36198179/"},
            ],
            "tarjetas": [
                card("¿Qué autoanticuerpo se asocia a esclerosis sistémica cutánea limitada (CREST) y qué complicación cardiopulmonar predice?", "Anticuerpos anti-centrómero; predicen riesgo elevado de hipertensión arterial pulmonar (HAP) tardía."),
                card("¿Qué autoanticuerpo de esclerosis sistémica confiere el mayor riesgo de crisis renal esclerodérmica?", "Anticuerpos anti-ARN polimerasa III (en esclerosis sistémica cutánea difusa), especialmente tras exposición a esteroides >15 mg/día."),
                card("¿Cuál es el fármaco de primera línea en el tratamiento de la crisis renal esclerodérmica y cuál es su regla clave?", "Inhibidores de la ECA (captopril); deben iniciarse de inmediato y NO suspenderse aunque la creatinina suba inicialmente o requiera diálisis."),
                card("¿Cuál es la primera línea farmacológica para el fenómeno de Raynaud secundario a esclerosis sistémica?", "Calcioantagonistas dihidropiridínicos de acción prolongada (nifedipino o amlodipino), evitando tabaquismo y vasoconstrictores."),
                card("¿Qué estudio histológico confirma síndrome de Sjögren primario cuando el anti-Ro/SSA es negativo?", "Biopsia de glándula salival menor (labial) demostrando sialoadenitis linfocítica focal con puntaje de foco >=1 por 4 mm²."),
                card("¿Qué neoplasia hematológica tiene un riesgo marcadamente elevado en el síndrome de Sjögren primario y qué alertas la anuncian?", "Linfoma no Hodgkin tipo MALT (usualmente parotídeo); alertas: parotidomegalia persistente, C4 bajo, crioglobulinas y caída súbita del FR."),
                card("¿Qué trastorno tubulointersticial renal es clásico del síndrome de Sjögren primario?", "Acidosis tubular renal distal (tipo 1), que provoca acidosis metabólica hiperclorémica, hipokalemia y nefrocalcinosis."),
                card("¿Qué signos cutáneos son patognomónicos de dermatomiositis?", "Eritema en heliotropo (párpados violáceos) y pápulas de Gottron (placas violáceas sobre nudillos MCF/IFP)."),
                card("¿Qué estudio diagnóstico adicional es obligatorio en todo adulto con dermatomiositis recién diagnosticada?", "Tamizaje integral de neoplasia oculta acorde a edad y sexo (incluyendo TC toracoabdominopélvica), especialmente si anti-TIF1-gamma es positivo."),
                card("¿Qué hallazgos clínicos integran el síndrome antisintetasa (prototipo anti-Jo-1)?", "Miositis inflamatoria + enfermedad pulmonar intersticial (EPID) + artritis + Raynaud + fiebre + hiperqueratosis fisurada ('manos de mecánico')."),
                card("¿Cómo se distingue la miositis por cuerpos de inclusión (MCI) de la polimiositis y cómo responde a esteroides?", "Afecta a >50 años con debilidad asimétrica distal (flexores de dedos) y de cuádriceps, CK normal/baja y NO responde a esteroides ni inmunosupresores."),
                card("¿Cómo diferencias una miopatía inducida por esteroides de una recaída de dermatomiositis en un paciente con prednisona alta?", "En la miopatía esteroidea la CK es normal y la RM no muestra edema inflamatorio muscular; mejora al reducir la dosis del glucocorticoide."),
            ],
            "preguntas": [
                preg("Una mujer de 49 años con esclerosis sistémica cutánea difusa de 18 meses de evolución y anti-ARN polimerasa III positivo acude por cefalea intensa, TA 215/120 mmHg, creatinina 3.4 mg/dL (basal 0.8), anemia hemolítica con esquistocitos y plaquetas de 88,000/uL. ¿Cuál es el tratamiento farmacológico prioritario?", ["Bolos de metilprednisolona 1 g IV por 3 días", "Iniciar captopril (IECA) inmediatamente con titulación rápida para controlar TA y mantenerlo pese a alzas iniciales de creatinina", "Betabloqueador no selectivo en monoterapia", "Suspender todo antihipertensivo para mejorar la perfusión renal"], 1, "La crisis renal esclerodérmica es una urgencia hiperreninémica cuyo tratamiento salvador de vida y función renal son los IECA (captopril)."),
                preg("Una paciente de 56 años con esclerosis sistémica cutánea limitada (anti-centrómero positivo) y Raynaud de 15 años refiere disnea progresiva de esfuerzos; su TCAR de tórax no muestra fibrosis intersticial, pero la DLCO cayó aisladamente a 44 % del predicho. ¿Qué complicación debes sospechar y estudiar primero?", ["Hipertensión arterial pulmonar (HAP) mediante ecocardiograma transtorácico y confirmación por cateterismo derecho", "Crisis renal esclerodérmica normotensiva", "Miositis por cuerpos de inclusión", "Asma alérgica intermitente"], 0, "Una caída desproporcionada de la DLCO con parénquima pulmonar normal en ES limitada anti-centrómero es la pista clásica de hipertensión arterial pulmonar."),
                preg("Una mujer de 58 años con síndrome de Sjögren primario de 10 años de evolución acude por aumento de volumen firme e indoloro de la parótida derecha desde hace 4 meses, púrpura palpable en piernas y descenso nuevo del complemento C4. ¿Qué complicación grave debes descartar con prioridad?", ["Linfoma no Hodgkin (linfoma MALT parotídeo) mediante imagen y biopsia", "Fibromialgia secundaria", "Gota aguda parotídea", "Enfermedad por depósito de pirofosfato"], 0, "Parotidomegalia persistente unilateral, púrpura crioglobulinémica y consumo de C4 son predictores mayores de transformación a linfoma MALT en Sjögren."),
                preg("Un varón de 62 años consulta por 2 meses de dificultad progresiva para levantarse de sillas y peinarse, eritema violáceo en párpados y pápulas violáceas sobre nudillos (Gottron), CK de 3,800 U/L y anti-TIF1-gamma positivo. Además de iniciar tratamiento de la dermatomiositis, ¿qué acción es obligatoria?", ["Realizar tamizaje exhaustivo de cáncer oculto (TC de tórax-abdomen-pelvis, estudios acordes a edad y sexo)", "Evitar estudios de imagen por riesgo de radiación", "Diagnosticar miositis por cuerpos de inclusión y no dar esteroides", "Prescribir únicamente analgésicos tópicos"], 0, "La dermatomiositis del adulto —especialmente anti-TIF1-gamma positiva— tiene una fuerte asociación paraneoplásica que exige tamizaje oncológico completo."),
                preg("Una mujer de 45 años presenta debilidad proximal, artralgias, fiebre intermitente, grietas hiperqueratósicas en las caras laterales de los dedos ('manos de mecánico') y disnea con patrón NINE en TCAR de tórax. ¿Qué anticuerpo específico de miositis explica este síndrome?", ["Anti-centrómero", "Anti-Jo-1 (síndrome antisintetasa)", "Anti-histona", "Anti-Sm"], 1, "El síndrome antisintetasa (anti-Jo-1 como prototipo) integra miositis, EPID, artritis, Raynaud, fiebre y manos de mecánico."),
                preg("Un hombre de 68 años presenta 3 años de debilidad lentamente progresiva y asimétrica para abrir frascos y sujetar objetos (flexores profundos de dedos) junto con caídas por atrofia del cuádriceps; su CK es de 340 U/L y la biopsia muestra vacuolas ribeteadas. ¿Cuál es el diagnóstico y pronóstico terapéutico?", ["Dermatomiositis clásica; remisión rápida con prednisona", "Miositis por cuerpos de inclusión; refractaria a esteroides e inmunosupresores (manejo rehabilitador)", "Miastenia gravis ocular; responde a piridostigmina", "Polimialgia reumática; prednisona 15 mg/día"], 1, "La MCI afecta mayores de 50 años con predilección por flexores de dedos y cuádriceps, tiene CK baja/normal y no responde a inmunosupresión."),
                preg("Una mujer de 37 años con síndrome de Sjögren primario ingresa con debilidad muscular severa, potasio sérico de 2.3 mEq/L, acidosis metabólica hiperclorémica con brecha aniónica sérica normal y pH urinario de 6.8. ¿Cuál es el diagnóstico nefrológico asociado?", ["Acidosis tubular renal distal (tipo 1) secundaria a nefritis intersticial autoinmune", "Crisis renal esclerodérmica", "Síndrome nefrótico por cambios mínimos", "Acidosis tubular renal tipo 4 hiperkalémica"], 0, "El Sjögren causa infiltración linfocítica tubulointersticial que produce ATR tipo 1 (distal) con incapacidad para acidificar la orina (pH >5.5) e hipokalemia grave."),
                preg("Un paciente de 63 años en tratamiento con atorvastatina desarrolla debilidad proximal severa con CK de 9,200 U/L que NO mejora pese a suspender la estatina hace 8 semanas; la biopsia muestra necrosis de miofibras sin infiltrado inflamatorio prominente. ¿Qué anticuerpo confirma la entidad y qué manejo requiere?", ["Anti-HMGCR (miopatía necrosante inmunomediada); requiere inmunosupresión (esteroides + ahorrador y/o IgIV)", "Anti-dsDNA; solo suspender la estatina más tiempo", "Anti-Ro/SSA; iniciar pilocarpina", "Anti-CCP; reiniciar atorvastatina en dosis menor"], 0, "A diferencia de la miotoxicidad tóxica simple por estatinas, la miopatía necrosante por anti-HMGCR es autoinmune y progresa si no recibe inmunosupresión/IgIV."),
            ],
            "caso": {
                "titulo": "Hipertensión acelerada y lesión renal aguda en esclerosis sistémica difusa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude a urgencias una mujer de 52 años con diagnóstico hace 14 meses de esclerosis sistémica cutánea difusa (esclerodactilia y engrosamiento en brazos y tronco, anti-ARN polimerasa III positivo). Por artralgias le recetaron prednisona 40 mg/día hace 3 semanas. Hoy llega con cefalea, visión borrosa, TA 218/128 mmHg, creatinina 2.9 mg/dL (previa 0.7), Hb 9.4 g/dL, DHL elevada, esquistocitos y plaquetas 95,000/uL. ¿Cuál es el diagnóstico y manejo inmediato?",
                        "opciones": [
                            {"t": "Crisis renal esclerodérmica precipitada por esteroides: iniciar captopril (IECA) inmediatamente con titulación para bajar TA en 72 h, hospitalizar y reducir/suspender esteroides de forma segura", "ok": True, "ir": "n2", "fb": "Diagnóstico exacto y acción salvadora: el bloqueo inmediato del eje renina-angiotensina con captopril es la piedra angular de la crisis renal esclerodérmica."},
                            {"t": "Nefritis lúpica aguda: administrar 1 g IV de metilprednisolona y evitar IECA por la creatinina alta", "ok": False, "ir": "n1", "fb": "Error catastrófico: más esteroides empeoran la crisis renal esclerodérmica y omitir el IECA dispara la mortalidad."},
                            {"t": "Iniciar propranolol solo y egresar con cita en 2 semanas", "ok": False, "ir": "n1", "fb": "Inaceptable: es una emergencia hipertensiva con daño renal microangiopático y los betabloqueadores no selectivos además empeoran el Raynaud."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 48 horas la presión arterial bajó a 132/82 mmHg con captopril, pero la creatinina subió de 2.9 a 3.6 mg/dL manteniendo diuresis de 60 mL/h sin hiperkalemia refractaria. Un compañero sugiere suspender el captopril porque 'está subiendo la creatinina'. ¿Qué decides?",
                        "opciones": [
                            {"t": "MANTENER el IECA (captopril) de manera continua: en la CRE la creatinina puede seguir subiendo días tras controlar la TA y suspender el IECA empeora el pronóstico renal y vital", "ok": True, "ir": "n3", "fb": "Criterio de internista experto: el mantenimiento estricto del IECA es indispensable incluso cuando hay deterioro transitorio de la creatinina o necesidad temporal de diálisis."},
                            {"t": "Suspender de inmediato el captopril y cambiar a AINEs + diuréticos de asa", "ok": False, "ir": "n2", "fb": "Error grave: suspender el IECA reactiva la vasoconstricción renal hiperreninémica y precipita pérdida renal irreversible."},
                            {"t": "Aumentar la prednisona a 60 mg/día para desinflamar el riñón", "ok": False, "ir": "n2", "fb": "Los glucocorticoides en dosis altas son deletéreos en la crisis renal esclerodérmica."},
                        ],
                    },
                    "n3": {
                        "texto": "Superada la fase aguda sin requerir diálisis permanente, la paciente regresa a consulta externa por úlceras isquémicas recurrentes en pulpejos de dedos por fenómeno de Raynaud severo. ¿Qué estrategia terapéutica eliges?",
                        "opciones": [
                            {"t": "Medidas estrictas contra el frío y cese de tabaco, optimizar calcioantagonista dihidropiridínico (amlodipino/nifedipino) y añadir inhibidor PDE5 (sildenafil) o bosentán para prevenir nuevas úlceras digitales", "ok": True, "ir": "fin", "fb": "Manejo vascular óptimo basado en guías EULAR 2023 para prevenir amputaciones digitales y mejorar perfusión periférica."},
                            {"t": "Iniciar propranolol en dosis altas para controlar los episodios vasoespásticos", "ok": False, "ir": "n3", "fb": "Contraindicado: los betabloqueadores agravan el vasoespasmo periférico y empeoran las úlceras digitales."},
                            {"t": "Suspender su IECA porque ya salió del hospital", "ok": False, "ir": "n3", "fb": "El paciente que sobrevivió a una crisis renal esclerodérmica debe continuar su IECA a largo plazo para evitar recaídas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manteniendo su IECA con TA controlada, sin esteroides a dosis altas y con terapia vasodilatadora combinada para el Raynaud, la paciente recupera TFG estable en 6 meses y logra cicatrización completa de las úlceras digitales.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Vasculitis sistémicas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b5-vasculitis-sistemicas",
            "titulo": "Vasculitis sistémicas",
            "anio": "R2",
            "bloque": 5,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Clasificación de Chapel Hill: ACG, Takayasu, poliarteritis nodosa, vasculitis ANCA y vasculitis por IgA",
            "minutos": 18,
            "preguntaInicial": "Un varón de 74 años consulta por 3 semanas de cefalea temporal derecha nueva, claudicación mandibular al masticar, dolor en cintura escapular y VSG de 98 mm/h, presentando hoy un episodio fugaz de amaurosis derecha: ¿cuál es la conducta terapéutica inmediata respecto a la biopsia de arteria temporal, qué terapia ahorradora de esteroides está aprobada y cómo se diferencian GPA, MPA y EGPA en las vasculitis ANCA?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las vasculitis sistémicas constituyen inflamación y necrosis de la pared de los vasos sanguíneos que conduce a isquemia tisular, hemorragia alveolar, pérdida visual irreversible o formación de aneurismas viscerales. Debido a su capacidad para simular infecciones graves, neoplasias o embolias múltiples, el diagnóstico oportuno exige ordenar la sospecha según el calibre vascular predominante (consenso de Chapel Hill 2012) y descartar siempre imitadores vasculíticos. En esta lección de R2 dominarás la emergencia neuro-oftalmológica de la arteritis de células gigantes, la arteritis de Takayasu, la poliarteritis nodosa, las vasculitis asociadas a ANCA y las vasculitis por inmunocomplejos.",
                "secciones": [
                    {
                        "titulo": "Clasificación de Chapel Hill 2012 y enfoque diagnóstico ante sospecha de vasculitis",
                        "rotulos": ["Organización por calibre vascular", "Claves clínicas de alarma sistémica", "Descartar imitadores de vasculitis", "Confirmación histológica e imagen"],
                        "puntos": [
                            "El Consenso Internacional de Chapel Hill 2012 clasifica las vasculitis primarias según el tamaño predominante del vaso comprometido: vasculitis de grandes vasos (aorta y ramas mayores: arteritis de células gigantes y arteritis de Takayasu), vasculitis de mediano vaso (arterias viscerales principales y sus ramas: poliarteritis nodosa y enfermedad de Kawasaki) y vasculitis de pequeño vaso (arteriolas, capilares y vénulas), subdividida a su vez en vasculitis asociadas a ANCA (pauciinmunes) y vasculitis por complejos inmunes (vasculitis por IgA, crioglobulinemia y anti-MBG).",
                            "Ciertas constelaciones clínicas obligan al internista a incluir una vasculitis sistémica de inmediato en el diagnóstico diferencial: síndrome riñón-pulmón (hemorragia alveolar difusa + glomerulonefritis rápidamente progresiva), mononeuritis múltiple (déficit motor/sensitivo asimétrico de nervios periféricos por infarto de vasa nervorum), púrpura palpable cutánea, úlceras necróticas, enfermedad sinusal destructiva refractaria o síntomas constitucionales prolongados con VSG/PCR muy elevadas.",
                            "Regla indispensable antes de inmunosuprimir: SIEMPRE descartar imitadores ('vasculitis mimics') que pueden producir cuadros idénticos e incluso positividad falsa de ANCA. Entre los más peligrosos destacan la endocarditis infecciosa (causa púrpura, glomerulonefritis y ANCA positivos en hasta 20 %), embolias de colesterol tras cateterismo, mixoma auricular, infecciones invasivas (micosis, sífilis, VHB/VHC) y toxicidad por cocaína adulterada con levamisol (púrpura retiforme necrosante en pabellones auriculares y punta nasal con doble positividad PR3/MPO y neutropenia).",
                            "El diagnóstico definitivo combina clínica, serología dirigida (ANCA con confirmación ELISA para PR3 y MPO, crioglobulinas, complemento, serología VHB/VHC) y confirmación histológica (biopsia renal, piel —tomando una lesión purpúrica reciente de <24–48 horas para no perder los depósitos en inmunofluorescencia—, nervio sural o arteria temporal) o angiográfica (angio-TC, angio-RM o USG Doppler), recordando que en urgencias con amenaza visual o vital el tratamiento nunca se retrasa esperando el reporte de patología.",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-vasculitis-cristales", "Clasificación de Chapel Hill 2012 por calibre vascular: territorio de grandes, medianos y pequeños vasos e integración con imitadores vasculíticos."),
                        "ejercicio": {
                            "pregunta": "Un varón de 44 años ingresa con fiebre de 3 semanas, soplo regurgitante aórtico nuevo, púrpura palpable en piernas, hematuria dismórfica y anti-PR3 positivo: ¿inicias rituximab y pulsos de esteroide hoy?",
                            "respuesta": "No. La endocarditis infecciosa es el imitador más letal de vasculitis ANCA y puede generar ANCA falsamente positivos; antes de inmunosuprimir debes tomar hemocultivos seriados y realizar ecocardiograma urgente.",
                        },
                    },
                    {
                        "titulo": "Vasculitis de grandes vasos: arteritis de células gigantes (ACG) y Takayasu",
                        "rotulos": ["Presentación de ACG y polimialgia reumática", "Urgencia visual: esteroides sin demora", "Diagnóstico USG 'signo del halo' y biopsia", "Arteritis de Takayasu en jóvenes"],
                        "puntos": [
                            "La arteritis de células gigantes (ACG) afecta casi exclusivamente a adultos mayores de 50 años (pico 70–80 años). Sus síntomas cardinales son cefalea temporal nueva o distinta a las habituales, hipersensibilidad del cuero cabelludo al peinarse, claudicación mandibular (dolor maseterino al masticar, el signo más específico), fiebre de origen desconocido y síntomas de polimialgia reumática (dolor y rigidez matutina en cinturas escapular y pélvica en ~40–50 % de los casos; recuerda que la PMR aislada se trata con dosis bajas de prednisona 12.5–25 mg/día, pero si aparecen datos craneales o visuales escala a dosis de ACG), acompañados de VSG y PCR marcadamente elevadas.",
                            "La complicación más temida es la pérdida visual irreversible (neuropatía óptica isquémica anterior), que puede afectar el segundo ojo en cuestión de días si no se interviene. Por ello, ante sospecha clínica fuerte de ACG el glucocorticoide se inicia DE INMEDIATO sin esperar la biopsia: prednisona oral 40–60 mg/día (<=60 mg/día en enfermedad no complicada) o pulsos intravenosos de metilprednisolona 500–1,000 mg/día × 3 días si existe amaurosis fugax, diplopía o pérdida visual establecida.",
                            "El diagnóstico se confirma mediante ultrasonido Doppler de arterias temporales y axilares (que demuestra el 'signo del halo' hipoecoico no compresible por edema de la pared vascular) o biopsia de arteria temporal (idealmente dentro de los primeros 7–14 días de esteroides, tomando un segmento >=1.5–2 cm por las lesiones salteadas). En enfermedad con compromiso de grandes vasos (aortitis, subclavia) la angio-TC o PET-TC es fundamental y exige vigilancia periódica de aneurismas de aorta torácica a largo plazo. El tocilizumab (anti-IL-6) aprobado junto con pauta corta de esteroides reduce drásticamente las recaídas y la dosis acumulada de prednisona.",
                            "La arteritis de Takayasu comparte la histología granulomatosa de grandes vasos pero afecta predominantemente a mujeres menores de 40 años. Produce estenosis, oclusión o aneurismas de la aorta y sus ramas principales manifestándose con claudicación de extremidades superiores, disminución o ausencia de pulsos ('enfermedad sin pulsos'), diferencia de presión arterial >10 mmHg entre ambos brazos, soplos vasculares e hipertensión renovascular; el diagnóstico y seguimiento de actividad parietal se apoya en angio-TC, angio-RM o PET-TC y se trata con glucocorticoides más ahorradores tempranos (metotrexato, azatioprina, anti-TNF o tocilizumab).",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-vasculitis", "Vasculitis de grandes vasos: arteritis de células gigantes (emergencia visual y esteroides inmediatos) y arteritis de Takayasu."),
                        "ejercicio": {
                            "pregunta": "Una mujer de 76 años llega el viernes por la noche con cefalea temporal, claudicación mandibular, PCR 85 mg/L y diplopía nueva, pero cirugía no puede hacer la biopsia temporal hasta el martes: ¿esperas al martes para iniciar esteroides?",
                            "respuesta": "Jamás. La diplopía indica alto riesgo de ceguera bilateral inminente; debes iniciar pulsos IV de metilprednisolona esta misma noche. Los cambios histológicos permanecen detectables en la biopsia hasta 1–2 semanas después de iniciar esteroides.",
                        },
                    },
                    {
                        "titulo": "Vasculitis de mediano vaso: poliarteritis nodosa (PAN)",
                        "rotulos": ["Arteritis necrosante segmentaria", "Manifestaciones viscerales y neurológicas", "Claves diferenciales y asociación VHB", "Diagnóstico angiográfico y tratamiento"],
                        "puntos": [
                            "La poliarteritis nodosa (PAN) es una arteritis necrosante segmentaria transmural de arterias musculares de mediano calibre que debilita la pared arterial generando microaneurismas y trombosis isquémicas en múltiples órganos. Aunque la mayoría de los casos actuales son idiopáticos, una proporción histórica y clínicamente crucial se asocia a infección activa por virus de la hepatitis B (VHB), por lo que el tamizaje de VHB es obligatorio en todo paciente con sospecha de PAN; en adultos jóvenes con fenotipo tipo PAN familiar o eventos vasculares cerebrales tempranos debe considerarse también la deficiencia de adenosina desaminasa 2 (DADA2), que responde de manera notable a inhibidores de TNF.",
                            "Clínicamente se manifiesta con síndrome constitucional intenso (fiebre, pérdida de peso, mialgias), neuropatía periférica tipo mononeuritis múltiple (hasta 60–70 %, p. ej. pie caído agudo por compromiso del nervio peroneo), dolor abdominal posprandial ('angina mesentérica' con riesgo de perforación), hipertensión arterial renovascular severa por isquemia glomerular, dolor testicular y lesiones cutáneas (livedo reticularis, nódulos subcutáneos y úlceras necróticas).",
                            "Dos claves diferenciales de enorme rendimiento diagnóstico separan a la PAN de las vasculitis ANCA: primero, la PAN clásicamente RESPETA EL PULMÓN (no produce hemorragia alveolar ni nódulos pulmonares cavitados); segundo, la PAN es ANCA NEGATIVA y NO causa glomerulonefritis con semilunas (su daño renal es isquémico vascular por infartos y microaneurismas, por lo que la biopsia renal percutánea puede ser riesgosa por sangrado).",
                            "El diagnóstico se confirma mediante biopsia de tejido afectado (piel profunda con hipodermis, nervio sural o músculo) o angiografía abdominal/renal demostrando microaneurismas y estenosis arrosariadas ('cuentas de rosario'). En PAN idiopática grave (puntuación Five-Factor Score >=1) se indica inducción con glucocorticoides más ciclofosfamida; en PAN asociada a VHB el tratamiento central son antivirales (entecavir/tenofovir) más plasmaféresis y un ciclo breve de esteroides.",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-vasculitis-cristales", "Arteritis necrosante de mediano calibre (poliarteritis nodosa con microaneurismas y respeto pulmonar) frente a vasculitis de pequeño vaso."),
                        "ejercicio": {
                            "pregunta": "Un paciente de 51 años con hepatitis B, pie caído agudo, dolor abdominal posprandial e hipertensión maligna presenta microaneurismas renales y mesentéricos con ANCA negativo: ¿por qué evitas la biopsia renal percutánea?",
                            "respuesta": "Porque la PAN produce microaneurismas arteriales intrarrenales (no glomerulonefritis pauciinmune) cuya punción conlleva riesgo grave de hemorragia retroperitoneal masiva; el diagnóstico se sustenta en la angiografía o biopsia de piel profunda/nervio sural.",
                        },
                    },
                    {
                        "titulo": "Vasculitis asociadas a ANCA: GPA, MPA y EGPA",
                        "rotulos": ["GPA (c-ANCA / PR3)", "MPA (p-ANCA / MPO)", "EGPA (Churg-Strauss)", "Inducción y mantenimiento modernos"],
                        "puntos": [
                            "Las vasculitis asociadas a ANCA son vasculitis necrosantes pauciinmunes (escasos o nulos depósitos en inmunofluorescencia) de pequeños vasos con tres fenotipos clínicos: la granulomatosis con poliangitis (GPA, antes Wegener), fuertemente asociada a c-ANCA / anti-PR3, caracteriza el compromiso destructivo de vía aérea superior (sinusitis crónica costrosa, epistaxis, perforación septal, nariz en silla de montar, estenosis subglótica), nódulos pulmonares cavitados o hemorragia alveolar y glomerulonefritis rápidamente progresiva con semilunas.",
                            "La poliangitis microscópica (MPA), predominantemente asociada a p-ANCA / anti-MPO, produce también síndrome riñón-pulmón (glomerulonefritis pauciinmune necrosante y capilaritis pulmonar con hemorragia alveolar) y neuropatía periférica, pero carece de inflamación granulomatosa y no suele causar enfermedad destructiva otorrinolaringológica.",
                            "La granulomatosis eosinofílica con poliangitis (EGPA, antes Churg-Strauss) cursa en fases progresivas: asma de inicio en el adulto refractaria y poliposis nasal, seguida de eosinofilia periférica marcada (>1,500/uL o >10 %) con infiltrados pulmonares migratorios y finalmente vasculitis sistémica (mononeuritis múltiple, miocarditis eosinofílica —principal causa de muerte, por lo que exige evaluación basal con troponina, BNP y ecocardiograma o RM cardíaca— y púrpura); solo ~30–40 % son ANCA positivos (usualmente MPO).",
                            "En GPA y MPA con amenaza orgánica o vital, las guías EULAR 2022 y KDIGO recomiendan inducción con glucocorticoides en esquema de reducción rápida (protocolo PEXIVAS, con igual eficacia y menos infecciones graves) o el inhibidor oral del receptor C5a avacopán, combinados con RITUXIMAB (preferido en recaídas y PR3+, que tiene mayor tasa de recidiva) o ciclofosfamida. La plasmaféresis se reserva de forma selectiva para creatinina muy elevada (>3.4–4 mg/dL) o hemorragia alveolar refractaria. El mantenimiento de elección tras remisión es rituximab programado (y profilaxis contra P. jirovecii con TMP-SMX durante inducción), evitando escalar inmunosupresión únicamente por un ascenso aislado de ANCA sin actividad clínica. En EGPA no grave refractaria el anti-IL-5 mepolizumab es un ahorrador altamente efectivo.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-vasculitis", "Vasculitis asociadas a ANCA (GPA/PR3, MPA/MPO y EGPA): síndrome riñón-pulmón e inducción/mantenimiento modernos con rituximab y avacopán."),
                        "ejercicio": {
                            "pregunta": "¿Qué beneficio clínico demostró el esquema de glucocorticoides reducidos del ensayo PEXIVAS y el fármaco avacopán durante la inducción de GPA/MPA grave?",
                            "respuesta": "Lograron tasas equivalentes o superiores de remisión sostenida disminuyendo significativamente la exposición acumulada a glucocorticoides y reduciendo las infecciones graves y la toxicidad metabólica durante el tratamiento con rituximab o ciclofosfamida.",
                        },
                    },
                    {
                        "titulo": "Vasculitis de pequeño vaso por complejos inmunes: IgA y crioglobulinemia",
                        "rotulos": ["Vasculitis por IgA (Henoch-Schönlein)", "Evaluación renal y manejo en adultos", "Vasculitis crioglobulinémica mixta", "Abordaje de púrpura palpable en urgencias"],
                        "puntos": [
                            "La vasculitis por IgA (antes púrpura de Henoch-Schönlein) es la vasculitis por inmunocomplejos más común en niños pero también afecta a adultos con un pronóstico renal considerablemente más severo. Se caracteriza por la tétrada clásica: púrpura palpable no trombocitopénica en extremidades inferiores y glúteos (vasculitis leucocitoclástica con depósitos de IgA en inmunofluorescencia cutánea), artralgias/artritis, dolor abdominal cólico (por vasculitis mesentérica con riesgo de sangrado o intususcepción) y nefritis por IgA; en adultos mayores de 60 años conviene además vigilar desencadenantes infecciosos, farmacológicos o neoplasias sólidas ocultas.",
                            "A diferencia de la edad pediátrica donde suele autolimitarse, hasta 20–30 % de los adultos con vasculitis por IgA pueden progresar a enfermedad renal crónica; por ello todo adulto exige seguimiento seriado de presión arterial, creatinina, EGO y proteinuria durante al menos 6–12 meses, con soporte antiproteinúrico (IECA/ARA-II) y biopsia renal si presenta síndrome nefrótico, proteinuria persistente >1 g/día o caída de TFG.",
                            "La vasculitis crioglobulinémica mixta (tipos II y III, donde inmunoglobulinas precipitan reversiblemente en frío formando inmunocomplejos —la muestra sanguínea debe mantenerse estrictamente a 37 °C hasta separar el suero para evitar falsos negativos—) se asocia en más del 70–80 % de los casos a infección crónica por virus de hepatitis C (y en menor proporción a síndrome de Sjögren o trastornos linfoproliferativos B). Su tríada clínica (tríada de Meltzer) incluye púrpura palpable, artralgias y debilidad, acompañada de neuropatía periférica, glomerulonefritis membranoproliferativa, factor reumatoide positivo y consumo desproporcionado del complemento C4 (muy bajo).",
                            "El tratamiento de la vasculitis crioglobulinémica asociada a VHC exige erradicar el virus con antivirales de acción directa pangenotípicos; si existe compromiso orgánico amenazante (nefritis severa, mononeuritis múltiple o úlceras necróticas) se añade rituximab y/o plasmaféresis inicial. Frente a toda púrpura palpable en el hospital recuerda siempre solicitar BH (para confirmar que no es trombocitopénica), EGO con sedimento, creatinina, C3/C4, ANCA, serología viral y biopsia cutánea temprana (<48 h) con inmunofluorescencia directa.",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-vasculitis-cristales", "Vasculitis de pequeño vaso por complejos inmunes (vasculitis por IgA y crioglobulinemia mixta) en el diagnóstico diferencial de púrpura palpable."),
                        "ejercicio": {
                            "pregunta": "Un varón de 54 años con hepatitis C no tratada presenta púrpura palpable en piernas, neuropatía sensitivomotora, creatinina 2.1 mg/dL, hematuria, factor reumatoide positivo y C4 indetectable: ¿cuál es el diagnóstico más probable y los dos pilares de su manejo?",
                            "respuesta": "Vasculitis crioglobulinémica mixta asociada a VHC; requiere erradicación viral con antivirales de acción directa más control inmunológico rápido con rituximab (y esteroide/plasmaféresis si amenaza orgánica severa).",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen diagnóstico de las vasculitis sistémicas principales",
                    "columnas": ["Vasculitis", "Calibre", "Marcador / Hallazgo clave", "Tratamiento de primera línea"],
                    "filas": [
                        ["ACG (células gigantes)", "Grande (>50 a)", "VSG/PCR altas, USG halo, biopsia temporal", "Prednisona inmediata (pulsos si visual) + tocilizumab"],
                        ["Takayasu", "Grande (<40 a)", "Asimetría pulsos/TA, angio-TC/RM", "Esteroides + MTX/AZA/anti-TNF o tocilizumab"],
                        ["Poliarteritis nodosa", "Mediano", "ANCA (-), respeta pulmón, VHB, microaneurismas", "Esteroides + ciclofosfamida (o antivirales si VHB)"],
                        ["GPA / MPA", "Pequeño (ANCA)", "c-ANCA/PR3 o p-ANCA/MPO, riñón-pulmón", "Esteroides/avacopán + rituximab o ciclofosfamida"],
                        ["Vasculitis por IgA", "Pequeño (IC)", "Púrpura + artritis + abdomen + nefritis IgA", "Soporte + IECA; esteroides si nefritis/abdomen grave"],
                    ],
                },
                "banderas_rojas": [
                    "Diferir el inicio de glucocorticoides en sospecha de arteritis de células gigantes hasta obtener la biopsia temporal: riesgo alto de ceguera bilateral permanente.",
                    "Iniciar inmunosupresión agresiva por un ANCA positivo sin descartar primero endocarditis infecciosa o consumo de cocaína adulterada con levamisol.",
                    "Realizar biopsia renal percutánea a ciegas en poliarteritis nodosa con microaneurismas intrarrenales: riesgo de hemorragia retroperitoneal masiva.",
                    "Omitir profilaxis contra Pneumocystis jirovecii (TMP-SMX) en pacientes con vasculitis ANCA sometidos a inducción con rituximab o ciclofosfamida más esteroides.",
                ],
                "perlas": [
                    "Claudicación mandibular en un mayor de 50 años con VSG elevada es altamente específica de arteritis de células gigantes.",
                    "La poliarteritis nodosa respeta clásicamente al pulmón, es ANCA negativa y obliga a solicitar serología para hepatitis B.",
                    "GPA (anti-PR3) afecta vía aérea superior, pulmón y riñón con granulomas; MPA (anti-MPO) carece de granulomas; EGPA suma asma severa y eosinofilia.",
                    "En GPA y MPA el rituximab es equivalente o superior a ciclofosfamida en inducción (especialmente en recaídas) y es el estándar para mantenimiento.",
                    "Púrpura palpable + factor reumatoide positivo + C4 muy bajo en un paciente con hepatitis C orienta de inmediato a vasculitis crioglobulinémica mixta.",
                ],
            },
            "guion": {
                "entrada": "Las vasculitis sistémicas pueden pasar de un síntoma aparentemente banal a ceguera, falla renal o hemorragia pulmonar en pocos días. Hoy vamos a organizarlas limpiamente por el calibre del vaso según Chapel Hill para que sepas exactamente cuándo tratar al minuto, qué anticuerpos pedir y qué imitadores peligrosos descartar.",
                "puentes": [
                    "Arrancamos con la arquitectura de Chapel Hill y la regla de oro de descartar imitadores como la endocarditis antes de inmunosuprimir.",
                    "Pasemos a los grandes vasos: la emergencia oftalmológica de la arteritis de células gigantes y el reconocimiento de la arteritis de Takayasu.",
                    "Revisemos la poliarteritis nodosa, su relación con hepatitis B y por qué respeta el pulmón.",
                    "Entremos ahora a las vasculitis asociadas a ANCA: cómo diferenciar GPA, MPA y EGPA y cómo elegir rituximab, ciclofosfamida y avacopán.",
                    "Cerremos con las vasculitis por complejos inmunes: la vasculitis por IgA en el adulto y la crioglobulinemia mixta por hepatitis C.",
                ],
                "cierre": "Recuerda estas reglas de guardia: ante sospecha de arteritis de células gigantes el esteroide va primero y la biopsia después; en síndrome riñón-pulmón descarta imitadores y actúa con rapidez; y ante púrpura palpable revisa siempre el examen general de orina. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "Hellmich B et al. — EULAR Recommendations for the Management of ANCA-Associated Vasculitis: 2022 Update (Ann Rheum Dis 2024)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/36927642/"},
                {"nombre": "Hellmich B et al. — 2018 Update of the EULAR Recommendations for the Management of Large Vessel Vasculitis (Ann Rheum Dis 2020)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31270110/"},
                {"nombre": "Maz M et al. — 2021 ACR/Vasculitis Foundation Guideline for Giant Cell Arteritis and Takayasu Arteritis (Arthritis Rheumatol 2021)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34235884/"},
                {"nombre": "Jennette JC et al. — 2012 Revised International Chapel Hill Consensus Conference Nomenclature of Vasculitides (Arthritis Rheum 2013)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23045170/"},
            ],
            "tarjetas": [
                card("¿Cuál es la conducta inmediata ante sospecha clínica de arteritis de células gigantes con síntomas visuales (amaurosis fugax o diplopía)?", "Iniciar pulsos IV de metilprednisolona de inmediato SIN esperar la biopsia de arteria temporal para prevenir ceguera bilateral irreversible."),
                card("¿Qué hallazgo en el ultrasonido Doppler de arterias temporales apoya fuertemente el diagnóstico de ACG?", "El 'signo del halo' hipoecoico circunferencial no compresible en la pared arterial por edema inflamatorio."),
                card("¿Qué fármaco biológico está aprobado como ahorrador de esteroides de alta eficacia en arteritis de células gigantes?", "Tocilizumab (antagonista del receptor de IL-6), que reduce recaídas y la exposición acumulada a glucocorticoides."),
                card("¿Qué clínica clásica distingue a la arteritis de Takayasu en pacientes menores de 40 años?", "Claudicación de extremidades superiores, pulsos disminuidos o ausentes, diferencia de presión arterial >10 mmHg entre brazos y soplos vasculares."),
                card("¿Qué órgano respeta clásicamente la poliarteritis nodosa (PAN) y qué infección viral obliga a descartar?", "Respeta el pulmón, es ANCA negativa y obliga a tamizar infección por virus de la hepatitis B (VHB)."),
                card("¿Qué manifestación neurológica periférica es altamente sugestiva de vasculitis sistémica (PAN o ANCA)?", "Mononeuritis múltiple (déficit motor/sensitivo asimétrico de troncos nerviosos por isquemia de vasa nervorum, ej. pie caído agudo)."),
                card("¿Qué patrón de ANCA y afectación clínica caracteriza a la granulomatosis con poliangitis (GPA)?", "c-ANCA / anti-PR3 positivo con enfermedad granulomatosa destructiva de vía aérea superior, nódulos pulmonares cavitados y GN rápidamente progresiva."),
                card("¿Qué infección bacteriana es un imitador peligroso de vasculitis que puede dar púrpura, glomerulonefritis y ANCA falsamente positivos?", "La endocarditis infecciosa subaguda (siempre tomar hemocultivos antes de inmunosuprimir)."),
                card("¿Cuál es el esquema de inducción moderno preferido en GPA/MPA con amenaza orgánica o en recaída?", "Glucocorticoides en reducción rápida (o avacopán) combinados con rituximab (o ciclofosfamida) más profilaxis de P. jirovecii con TMP-SMX."),
                card("¿Qué caracteriza a la granulomatosis eosinofílica con poliangitis (EGPA) y cuál es su principal causa de muerte?", "Asma de inicio adulto + poliposis nasal + eosinofilia marcada + vasculitis; la miocarditis eosinofílica es la principal causa de mortalidad."),
                card("¿Qué diferencia pronóstica importante tiene la vasculitis por IgA (Henoch-Schönlein) en adultos frente a niños?", "En adultos presenta mucho mayor riesgo de nefritis progresiva a ERC, exigiendo vigilancia renal durante 6–12 meses."),
                card("¿Qué perfil serológico sugiere vasculitis crioglobulinémica mixta asociada a hepatitis C?", "Púrpura palpable + factor reumatoide positivo + complemento C4 marcadamente bajo + anti-VHC/ARN-VHC positivo."),
            ],
            "preguntas": [
                preg("Un hombre de 73 años consulta por cefalea temporal izquierda de 2 semanas, dolor al masticar carne, rigidez en hombros, VSG 104 mm/h y pérdida súbita de la visión del ojo izquierdo hace 3 horas. ¿Cuál es la primera acción médica obligatoria?", ["Programar biopsia de arteria temporal y esperar el reporte en 5 días antes de dar fármacos", "Administrar de inmediato pulsos intravenosos de metilprednisolona para proteger el ojo contralateral y luego confirmar con USG/biopsia", "Iniciar aspirina sola y solicitar TC simple de cráneo ambulatoria", "Indicar antibióticos IV por sospecha de sinusitis"], 1, "La neuropatía óptica isquémica por ACG puede cegar el segundo ojo en horas o días; los pulsos IV de esteroide son inmediatos y no invalidan la biopsia en la primera semana."),
                preg("Una mujer de 32 años consulta por mareo, claudicación del brazo izquierdo al tender ropa y fatiga; al examen físico la TA en brazo derecho es 146/84 mmHg y en el izquierdo 98/60 mmHg con pulso radial izquierdo filiforme y soplo supraclavicular. ¿Cuál es el diagnóstico más probable y estudio de elección?", ["Arteritis de Takayasu; angio-TC o angio-RM de aorta y troncos supraaórticos", "Arteritis de células gigantes; biopsia de piel", "Poliarteritis nodosa; niveles de c-ANCA", "Vasculitis por IgA; colonoscopía"], 0, "En una mujer <40 años con asimetría de pulsos y diferencia >10 mmHg de TA entre brazos, el diagnóstico clásico es arteritis de Takayasu."),
                preg("Un varón de 48 años con hepatitis B crónica presenta pérdida de peso, fiebre, dolor abdominal posprandial, pie caído izquierdo agudo (mononeuritis múltiple), hipertensión de 175/105 mmHg y radiografía de tórax completamente normal; ANCA negativos. ¿Cuál es el diagnóstico más probable?", ["Granulomatosis con poliangitis (GPA)", "Poliarteritis nodosa (PAN) asociada a VHB", "EGPA (Churg-Strauss)", "Arteritis de células gigantes"], 1, "Mononeuritis múltiple, angina mesentérica, HTA renovascular, respeto pulmonar, ANCA negativos y positividad para VHB conforman el cuadro clásico de PAN."),
                preg("Un hombre de 57 años con sinusitis costrosa recurrente y epistaxis de 6 meses ingresa con hemoptisis, nódulos pulmonares cavitados, creatinina que subió de 1.0 a 3.6 mg/dL en 10 días y cilindros eritrocitarios en EGO; c-ANCA/anti-PR3 fuertemente positivo. Descartada infección, ¿cuál es el manejo de inducción adecuado?", ["Solo prednisona oral 15 mg/día", "Pulsos/dosis de glucocorticoides (esquema PEXIVAS o avacopán) + rituximab (o ciclofosfamida) + profilaxis con TMP-SMX", "Esperar 3 meses con lavados nasales salinos", "Anticoagulación plena por sospecha de TEP"], 1, "La GPA con glomerulonefritis rápidamente progresiva y hemoptisis amenaza la vida y el riñón, requiriendo inducción inmediata con esteroides + rituximab o ciclofosfamida."),
                preg("Una paciente de 44 años con historia de asma de inicio hace 5 años y pólipos nasales ingresa con parestesias asimétricas en pies, púrpura palpable, eosinófilos periféricos de 3,200/uL (24 %) y elevación de troponina I con disfunción ventricular en el ecocardiograma. ¿Cuál es el diagnóstico más probable?", ["Granulomatosis eosinofílica con poliangitis (EGPA) con miocarditis eosinofílica", "Poliarteritis nodosa clásica", "Síndrome de Sjögren primario", "Artritis psoriásica"], 0, "Asma adulta, poliposis nasal, hipereosinofilia, mononeuritis y miocarditis definen EGPA grave (la afectación cardiaca es la causa líder de mortalidad)."),
                preg("Un varón de 61 años con fiebre prolongada, soplo cardiaco nuevo, púrpura en piernas y hematuria presenta c-ANCA positivo en el tamizaje inicial. ¿Qué acción es imprescindible ANTES de iniciar esteroides y rituximab?", ["Tomar 3 juegos de hemocultivos y realizar ecocardiograma para descartar endocarditis infecciosa", "Iniciar inmediatamente ciclofosfamida IV sin esperar cultivos", "Asumir GPA confirmada porque el c-ANCA nunca da falsos positivos", "Suspender toda vigilancia cardiaca"], 0, "La endocarditis infecciosa es un gran imitador que induce ANCA falsos positivos; inmunosuprimir sin descartarla resulta fatal."),
                preg("Un paciente de 36 años presenta púrpura palpable en glúteos y piernas, artralgias en rodillas, dolor abdominal cólico y hematuria microscópica 10 días después de una faringitis; las plaquetas son normales (280,000/uL) y la biopsia cutánea muestra vasculitis leucocitoclástica con depósitos de IgA. ¿Qué seguimiento es obligatorio?", ["Ninguno porque en adultos siempre cura sin secuelas en 7 días", "Seguimiento seriado de TA, creatinina, EGO y proteinuria durante 6–12 meses por riesgo de nefritis progresiva", "Iniciar warfarina de por vida", "Administrar plasmaféresis inmediata en todos los casos"], 1, "En adultos con vasculitis por IgA la nefritis puede aparecer tardíamente y evolucionar a ERC, exigiendo monitoreo renal longitudinal."),
                preg("En una paciente con vasculitis ANCA que logra remisión completa tras 6 meses de inducción con rituximab y prednisona, ¿cuál es el régimen de mantenimiento recomendado con mayor eficacia para prevenir recaídas?", ["Rituximab programado (dosis fijas semestrales) con retiro progresivo de esteroides", "Suspender todo tratamiento al lograr remisión", "AINEs diarios indefinidos", "Prednisona 40 mg/día indefinidamente"], 0, "El mantenimiento con rituximab (ensayo MAINRITSAN) demostró reducir significativamente las recaídas frente a azatioprina, especialmente en PR3 positivos."),
            ],
            "caso": {
                "titulo": "Síndrome riñón-pulmón con c-ANCA positivo en paciente con sinusitis crónica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa un varón de 59 años con 5 meses de congestión nasal costrosa, epistaxis y pérdida de 7 kg. Acude por hemoptisis franca, disnea y orina oscura. TA 154/92 mmHg, SpO2 89 %, creatinina 3.1 mg/dL (basal 0.9 hace 3 semanas), EGO con eritrocitos dismórficos y cilindros eritrocitarios, TC de tórax con infiltrados alveolares difusos y dos nódulos cavitados. ¿Cuál es tu prioridad diagnóstica inmediata?",
                        "opciones": [
                            {"t": "Estabilizar oxigenación, solicitar ANCA (PR3/MPO), anti-MBG, C3/C4, hemocultivos, panel viral y ecocardiograma para confirmar síndrome riñón-pulmón y descartar endocarditis/infección", "ok": True, "ir": "n2", "fb": "Abordaje de excelencia: identifica la emergencia riñón-pulmón, orienta el panel serológico completo y descarta imitadores infecciosos antes de inmunosuprimir."},
                            {"t": "Dar de alta con amoxicilina por sinusitis y bronquitis aguda", "ok": False, "ir": "n1", "fb": "Peligro mortal: la combinación de hemoptisis con caída aguda de TFG y cilindros eritrocitarios es una emergencia médica."},
                            {"t": "Iniciar warfarina y esperar un mes por cita de nefrología", "ok": False, "ir": "n1", "fb": "Anticoagular en hemorragia alveolar agrava fatalmente el sangrado pulmonar."},
                        ],
                    },
                    "n2": {
                        "texto": "Hemocultivos, VIH, VHB/VHC, pruebas de TB y ecocardiograma son negativos; anti-MBG es negativo y el c-ANCA / anti-PR3 resulta fuertemente positivo (>150 U/mL). La biopsia renal confirma glomerulonefritis necrosante con semilunas pauciinmune (GPA). ¿Qué esquema de inducción inicias?",
                        "opciones": [
                            {"t": "Pulsos de metilprednisolona seguidos de prednisona en reducción rápida (PEXIVAS) o avacopán + rituximab (o ciclofosfamida) + profilaxis contra P. jirovecii con TMP-SMX", "ok": True, "ir": "n3", "fb": "Esquema de inducción estándar de oro según EULAR 2022 y KDIGO: frena rápidamente la capilaritis pulmonar y salva función renal."},
                            {"t": "Hidroxicloroquina y colchicina en monoterapia", "ok": False, "ir": "n2", "fb": "Totalmente insuficiente para una vasculitis ANCA con amenaza vital y renal."},
                            {"t": "Solo antibióticos de amplio espectro por 14 días", "ok": False, "ir": "n2", "fb": "Descartada la infección, retrasar inmunosupresión condena a insuficiencia respiratoria y diálisis permanente."},
                        ],
                    },
                    "n3": {
                        "texto": "A los 4 meses el paciente se encuentra en remisión clínica, la creatinina descendió a 1.4 mg/dL y la hemoptisis desapareció por completo. ¿Qué plan de mantenimiento eliges para evitar recaídas de esta GPA anti-PR3 positiva?",
                        "opciones": [
                            {"t": "Terapia de mantenimiento programada con rituximab cada 6 meses durante al menos 24–48 meses con reducción/retiro de esteroides y vigilancia clínica/renal estrecha", "ok": True, "ir": "fin", "fb": "Excelente: la GPA anti-PR3 tiene alta propensión a recaer y el rituximab de mantenimiento ofrece la mayor protección con menor toxicidad acumulada."},
                            {"t": "Suspender toda terapia inmunosupresora hoy porque ya se normalizó el tórax", "ok": False, "ir": "n3", "fb": "Suspender el mantenimiento en GPA PR3+ conlleva tasas de recaída superiores al 50 %."},
                            {"t": "Mantener ciclofosfamida oral diaria durante 5 años", "ok": False, "ir": "n3", "fb": "Inaceptable por alta toxicidad acumulativa (cistitis hemorrágica, cáncer vesical, infertilidad e infecciones)."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con la inducción oportuna y el mantenimiento programado con rituximab, el paciente conserva función renal estable sin necesidad de diálisis ni recaídas durante 2 años de seguimiento.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Artropatías por cristales y fibromialgia
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b5-cristales-fibromialgia",
            "titulo": "Artropatías por cristales y fibromialgia",
            "anio": "R2",
            "bloque": 5,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Gota aguda y terapia hipouricemiante por metas, CPPD (pseudogota) y manejo multimodal de fibromialgia",
            "minutos": 18,
            "preguntaInicial": "Un varón de 58 años con enfermedad renal crónica estadio G3b y antecedente de tres ataques de podagra en el último año ingresa por monoartritis aguda eritematosa de rodilla derecha con ácido úrico sérico de 5.8 mg/dL; ya tomaba alopurinol 200 mg/día: ¿un ácido úrico normal descarta gota, qué estudio obligatorio define el diagnóstico descartando infección, debes suspender el alopurinol durante el brote y qué meta de ácido úrico persigues a largo plazo?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las artropatías por cristales —gota por urato monosódico y enfermedad por depósito de pirofosfato de calcio (CPPD)— son las causas más frecuentes de artritis inflamatoria aguda en pacientes hospitalizados y ambulatorios, mientras que la fibromialgia representa el prototipo de síndrome de dolor crónico nociplástico por sensibilización central sin sinovitis estructural. En esta lección de R2 dominarás la confirmación microscópica y exclusión obligatoria de artritis séptica, el manejo seguro del brote gotoso en pacientes con ERC, la titulación por metas de la terapia hipouricemiante, el abordaje metabólico de la CPPD y la terapéutica basada en evidencia de la fibromialgia sin caer en opioides.",
                "secciones": [
                    {
                        "titulo": "Gota aguda: diagnóstico definitivo por artrocentesis y manejo seguro del brote",
                        "rotulos": ["Estándar de oro: microscopía polarizada", "Trampa del ácido úrico normal en el brote", "Elección de antiinflamatorio según comorbilidades", "Colchicina en dosis bajas y precauciones"],
                        "puntos": [
                            "La gota se produce por el depósito intraarticular y periarticular de cristales de urato monosódico cuando la uricemia supera su límite de solubilidad (~6.8 mg/dL), desencadenando activación del inflamasoma NLRP3 y liberación masiva de interleucina-1 beta. Clínicamente causa monoartritis hiperaguda intensamente dolorosa y eritematosa que alcanza su pico en <24 horas (clásicamente primera metatarsofalángica o podagra, tobillo o rodilla).",
                            "El estándar de oro diagnóstico es la artrocentesis con análisis de líquido sinovial en microscopio de luz polarizada compensada: demuestra cristales en forma de AGUJA con birrefringencia FUERTEMENTE NEGATIVA (amarillos cuando están paralelos al eje del compensador y azules perpendiculares), frecuentemente intracelulares dentro de neutrófilos. Cuando no es factible aspirar la articulación, el ultrasonido articular (signo del doble contorno sobre el cartílago) o la tomografía de energía dual (DECT) apoyan el diagnóstico. Regla suprema de urgencias: SIEMPRE enviar tinción de Gram, cultivo y conteo celular, porque la gota y la artritis séptica pueden coexistir en la misma articulación.",
                            "Una trampa clásica que confunde a residentes es pedir ácido úrico sérico durante el ataque agudo: hasta en 30–40 % de los brotes el urato sérico desciende transitoriamente a valores normales por efecto uricosúrico de citocinas inflamatorias (IL-6). Por lo tanto, un ácido úrico normal jamás descarta gota aguda; el valor basal real se mide al menos 2–4 semanas después de resuelto el brote.",
                            "El tratamiento del brote agudo debe iniciarse en las primeras 24 horas seleccionando entre tres opciones de primera línea igualmente eficaces según las comorbilidades del paciente: 1) AINEs (naproxeno, indometacina, celecoxib) en pacientes jóvenes sin ERC, úlcera ni IC; 2) Colchicina en dosis BAJA aprobada (1.2 mg dosis inicial + 0.6 mg una hora después, máximo 1.8 mg el primer día — jamás esquemas antiguos hasta diarrea! — ajustando o evitando en ERC avanzada o con inhibidores potentes CYP3A4/P-gp como claritromicina o ciclosporina); y 3) Glucocorticoides (infiltración intraarticular si es 1–2 articulaciones y se descartó infección, o prednisona 30–40 mg/día por 5 días), la opción MÁS SEGURA en pacientes hospitalizados con ERC, cirrosis o cardiopatía. En brotes refractarios con contraindicación a las tres opciones, los bloqueadores de IL-1 (anakinra) constituyen una terapia de rescate eficaz tras excluir infección.",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-vasculitis-cristales", "Microscopía de luz polarizada compensada en artropatías por cristales: agujas de urato monosódico (birrefringencia negativa) frente a romboides de CPPD (birrefringencia positiva)."),
                        "ejercicio": {
                            "pregunta": "Una artrocentesis de rodilla caliente muestra 64,000 leucocitos/uL (92 % neutrófilos) y cristales en aguja con birrefringencia negativa: ¿el hallazgo de cristales permite omitir la tinción de Gram y el cultivo bacteriano?",
                            "respuesta": "Jamás. La gota intensa puede elevar los leucocitos por encima de 50,000/uL y coexistir simultáneamente con artritis séptica en la misma articulación; Gram y cultivo son obligatorios en toda punción articular aguda.",
                        },
                    },
                    {
                        "titulo": "Gota crónica y terapia hipouricemiante (THU) guiada por metas",
                        "rotulos": ["Indicaciones claras de THU", "Alopurinol: iniciar bajo y titular a meta", "Regla de oro: NO suspender THU en brote", "Febuxostat, profilaxis y estilo de vida"],
                        "puntos": [
                            "La hiperuricemia asintomática aislada generalmente NO requiere terapia hipouricemiante (THU). Las indicaciones firmes según ACR 2020 son: presencia de uno o más tofos subcutáneos, evidencia radiográfica de daño articular atribuible a gota, o brotes frecuentes (>=2 al año); también se recomienda condicionalmente tras un primer brote en pacientes con ERC >=G3, urato sérico >9 mg/dL o nefrolitiasis por ácido úrico.",
                            "El alopurinol (inhibidor de xantina oxidasa) es el fármaco hipouricemiante de primera línea en TODOS los pacientes, incluyendo aquellos con ERC >=G3. La clave de seguridad y eficacia es la estrategia 'iniciar bajo y titular lento': comenzar con <=100 mg/día (<=50 mg/día si ERC estadio 4) para minimizar el síndrome de hipersensibilidad grave al alopurinol (DRESS/SJS — en pacientes de ascendencia china Han, tailandesa, coreana o afrodescendiente se recomienda tamizaje previo del alelo HLA-B*5801) e ir incrementando cada 2–4 semanas midiendo urato sérico hasta alcanzar la meta terapéutica <6.0 mg/dL (o <5.0 mg/dL en gota tofácea severa).",
                            "Dos errores frecuentes en piso sabotean el control de la gota: primero, dejar al paciente estancado con una dosis fija insuficiente de 100–300 mg sin verificar si llegó a <6 mg/dL (el alopurinol puede titularse con seguridad hasta 600–800 mg/día si se tolera); segundo, SUSPENDER el alopurinol durante un brote agudo. Regla inquebrantable: si el paciente ya toma THU, NUNCA la suspendas durante un brote, porque las fluctuaciones bruscas de uricemia prolongan y empeoran la inflamación.",
                            "Al iniciar o subir dosis de THU se movilizan depósitos cristalinos y aumentan transitoriamente los brotes, por lo que es OBLIGATORIO dar profilaxis antiinflamatoria durante 3 a 6 meses (colchicina 0.5–0.6 mg/día, AINE dosis baja o prednisona baja). El febuxostat es la alternativa ante intolerancia a alopurinol (vigilando riesgo cardiovascular según CARES/FAST), y la pegloticasa se reserva para gota tofácea incapacitante refractaria a terapia oral máxima. Como coadyuvantes útiles en HTA o dislipidemia, el losartán y el fenofibrato tienen efecto uricosúrico favorable, mientras que las tiazidas y diuréticos de asa elevan el ácido úrico; se aconseja limitar cerveza, licores y jarabe de maíz alto en fructosa, pero NO debe suspenderse el ácido acetilsalicílico en dosis bajas cuando está indicado por prevención cardiovascular.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-cristales-fibromialgia", "Manejo seguro del brote gotoso en enfermedad renal crónica y titulación por metas de la terapia hipouricemiante (<6 mg/dL) con profilaxis."),
                        "ejercicio": {
                            "pregunta": "Un paciente que lleva 2 meses tomando alopurinol 200 mg/día sin profilaxis presenta un nuevo brote de podagra: ¿suspendes el alopurinol o lo mantienes?",
                            "respuesta": "Mantienes el alopurinol sin interrupción, tratas el brote agudo con antiinflamatorio/esteroide o colchicina y añades profilaxis antiinflamatoria por 3–6 meses mientras titulas el alopurinol hasta lograr ácido úrico <6 mg/dL.",
                        },
                    },
                    {
                        "titulo": "Enfermedad por depósito de pirofosfato de calcio (CPPD / pseudogota)",
                        "rotulos": ["Cristales romboidales y condrocalcinosis", "Fenotipos clínicos de la CPPD", "Causas metabólicas secundarias en jóvenes", "Tratamiento agudo y prevención"],
                        "puntos": [
                            "La enfermedad por depósito de cristales de pirofosfato de calcio dihidratado (CPPD) es muy prevalente en adultos mayores (>65 años) y puede imitar tanto a la gota (artritis aguda por cristales de CPP o 'pseudogota') como a la artritis reumatoide (forma pseudo-reumatoide poliarticular) o la osteoartritis en articulaciones inusuales (muñeca, 2ª y 3ª MCF, hombro y codo); los criterios clasificatorios ACR/EULAR 2023 integran edad, sitio articular típico, condrocalcinosis e identificación de cristales.",
                            "El episodio agudo afecta con mayor frecuencia a la rodilla y la muñeca, a menudo desencadenado por hospitalización, cirugía o enfermedad médica aguda. En el líquido sinovial bajo luz polarizada se observan cristales ROMBOIDALES o rectangulares cortos con birrefringencia DÉBILMENTE POSITIVA (azules paralelos al eje del compensador). En radiografías simples es característica la condrocalcinosis (calcificación lineal del fibrocartílago en meniscos de rodilla, ligamento triangular del carpo y sínfisis del pubis), así como el 'síndrome del diente coronado' (calcificación alrededor de la odontoides que causa cervicalgia aguda febril simulando meningitis).",
                            "Perla clínica fundamental de Medicina Interna: cuando la CPPD aparece en un paciente menor de 55–60 años o con afectación poliarticular severa, es OBLIGATORIO investigar cuatro trastornos metabólicos secundarios ('las 4 H'): Hemocromatosis hereditaria (saturación de transferrina y ferritina; afectación clásica de 2ª y 3ª MCF con osteofitos en gancho), Hiperparatiroidismo primario (calcio y PTH), Hipomagnesemia crónica (como síndrome de Gitelman o uso prolongado de IBP) e Hipofosfatasia.",
                            "A diferencia de la gota, no existe un medicamento capaz de disolver los cristales de pirofosfato de calcio (el alopurinol NO tiene utilidad alguna en CPPD). El manejo del brote agudo se basa en aspiración articular + inyección intraarticular de glucocorticoide (opción ideal si es monoarticular y sin infección), o ciclos cortos de prednisona oral, AINEs o colchicina dosis baja; en pacientes con brotes recurrentes frecuentes se emplea profilaxis con colchicina dosis baja o dosis bajas de esteroide/metotrexato.",
                        ],
                        "figura": fig_png("mi-r2-nb3-b5-vasculitis-cristales", "Depósito articular de pirofosfato de calcio (CPPD), condrocalcinosis radiográfica y búsqueda de causas metabólicas secundarias ('las 4 H')."),
                        "ejercicio": {
                            "pregunta": "Un varón de 49 años con monoartritis aguda de muñeca y condrocalcinosis en el ligamento triangular del carpo tiene cristales romboidales débilmente positivos y saturación de transferrina de 68 %: ¿qué diagnóstico de fondo confirmas y sirve el alopurinol?",
                            "respuesta": "Debes estudiar hemocromatosis hereditaria (ferritina y genotipo HFE) como causa secundaria de CPPD temprana; el alopurinol NO sirve porque los cristales son de pirofosfato de calcio, no de urato monosódico.",
                        },
                    },
                    {
                        "titulo": "Fibromialgia: fisiopatología de sensibilización central y criterios diagnósticos",
                        "rotulos": ["Dolor nociplástico y sensibilización central", "Criterios clínicos ACR sin puntos gatillo", "Síntomas nucleares y comorbilidades", "Descarte racional sin sobrediagnóstico"],
                        "puntos": [
                            "La fibromialgia es un trastorno crónico de procesamiento del dolor (dolor nociplástico) caracterizado por sensibilización central: amplificación de las señales nociceptivas en el sistema nervioso central (manifestada clínicamente con alodinia e hiperalgesia generalizada) junto con disfunción de las vías descendentes inhibitorias serotoninérgicas y noradrenérgicas. No existe inflamación articular, sinovitis ni destrucción tisular, pero el sufrimiento y la discapacidad funcional son completamente reales y deben validarse con empatía médica.",
                            "Los criterios diagnósticos modernos del ACR (2010/2016) eliminaron el antiguo examen subjetivo de los '18 puntos gatillo' y se basan en dos escalas clínicas: el Índice de Dolor Generalizado (WPI, regiones dolorosas en la última semana) y la Escala de Gravedad de Síntomas (SSS: fatiga, sueño no reparador, síntomas cognitivos o 'fibro-niebla', cefalea, dolor abdominal y depresión), con duración de síntomas >=3 meses. Se cumple con WPI >=7 y SSS >=5 (o WPI 4–6 y SSS >=9) con dolor generalizado en al menos 4 de 5 regiones corporales.",
                            "La fibromialgia puede presentarse de forma aislada o coexistir en 15–30 % de pacientes con enfermedades inflamatorias reales como AR, LES o espondiloartritis ('fibromialgia secundaria'), lo cual infla artificialmente los puntajes subjetivos de dolor y puede engañar al clínico haciéndole escalar biológicos innecesariamente cuando la exploración física y el ultrasonido confirman ausencia de sinovitis o entesitis objetiva.",
                            "El estudio de laboratorio inicial debe ser sobrio y dirigido a descartar simuladores tratables (hipotiroidismo, polimialgia reumática, hiperparatiroidismo, miopatía o anemia) sin someter al paciente a cascadas iatrogénicas: BH, VSG/PCR (normales en fibromialgia pura), TSH, perfil metabólico básico, calcio y vitamina D si hay factores de riesgo. No deben solicitarse paneles reumatológicos extensos (ANA, FR, anti-CCP) ni resonancias repetidas en ausencia de signos objetivos de sinovitis, fotosensibilidad, Raynaud o daño orgánico, pues un ANA falsamente positivo solo genera ansiedad y diagnósticos erróneos.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-cristales-fibromialgia", "Fisiopatología de sensibilización central en fibromialgia, criterios clínicos ACR vigentes y exclusión racional de sinovitis objetiva."),
                    },
                    {
                        "titulo": "Manejo multimodal basado en evidencia del dolor crónico en fibromialgia",
                        "rotulos": ["Educación y ejercicio aeróbico como pilar #1", "Terapia cognitivo-conductual e higiene del sueño", "Farmacoterapia de primera línea", "Fármacos que deben EVITARSE (opioides y esteroides)"],
                        "puntos": [
                            "Las guías EULAR subrayan que la intervención con mayor nivel de evidencia, seguridad y beneficio sostenido en fibromialgia es NO farmacológica: educación empática validando la naturaleza real de la sensibilización central y pactando metas funcionales realistas (mejorar sueño, energía y autonomía cotidiana en lugar de perseguir un irreal 'dolor cero'), combinada con un programa de ejercicio aeróbico y de fortalecimiento de progresión muy gradual (caminata, natación, bicicleta estática, tai chi o yoga) que reentrena las vías inhibitorias del dolor.",
                            "La terapia cognitivo-conductual (TCC) aborda el catastrofismo del dolor, la ansiedad y la depresión concomitantes, mientras que la higiene estricta del sueño y el tamizaje de apnea obstructiva del sueño o síndrome de piernas inquietas rompen el círculo vicioso entre insomnio y amplificación dolorosa.",
                            "Cuando el dolor y la discapacidad persisten pese a medidas no farmacológicas se añaden neuromoduladores con eficacia demostrada en ensayos clínicos (beneficio moderado de 30–50 % de reducción del dolor), iniciando siempre con dosis bajas y titulación lenta para mejorar tolerancia y adherencia: inhibidores de recaptura de serotonina y noradrenalina como duloxetina (30–60 mg/día, ideal si coexiste depresión o fatiga), anticonvulsivantes ligandos alfa-2-delta como pregabalina (150–450 mg/día, útil si predomina insomnio y ansiedad) o antidepresivos tricíclicos en dosis nocturnas bajas como amitriptilina (10–25 mg/noche, evitando en adultos mayores por criterios de Beers) o ciclobenzaprina.",
                            "Regla de seguridad absoluta en fibromialgia: EVITAR opioides fuertes (morfina, oxicodona, fentanilo) y evitar glucocorticoides sistémicos o AINEs crónicos. Los opioides carecen de eficacia a largo plazo en dolor nociplástico, inducen hiperalgesia paradójica por opioides y conllevan riesgo grave de dependencia y sobredosis; los esteroides no tienen blanco inflamatorio y solo generan toxicidad.",
                        ],
                        "figura": fig_svg("mi-r2-b5-svg-cristales-fibromialgia", "Abordaje multimodal basado en evidencia para dolor nociplástico en fibromialgia: ejercicio graduado, terapia cognitivo-conductual y neuromodulación segura sin opioides."),
                        "ejercicio": {
                            "pregunta": "Una mujer de 46 años con fibromialgia definida (VSG, PCR y TSH normales, sin sinovitis) solicita tramadol/oxicodona o prednisona para el dolor: ¿por qué debes rechazar ambos y qué alternativa propones?",
                            "respuesta": "En dolor nociplástico por sensibilización central los opioides inducen hiperalgesia y dependencia y los esteroides no tienen blanco inflamatorio; se propone educación, ejercicio aeróbico gradual, TCC y duloxetina o pregabalina.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa de laboratorio y manejo: Gota vs. CPPD vs. Fibromialgia",
                    "columnas": ["Entidad", "Hallazgo confirmatorio", "Fármacos de elección", "Trampa clínica que evitar"],
                    "filas": [
                        ["Gota aguda", "Cristales aguja birrefringencia NEGATIVA (amarillos paralelos)", "Esteroide (seguro en ERC), colchicina baja o AINE", "Descartar gota por urato sérico normal o suspender alopurinol"],
                        ["Gota crónica", "Tofos, >=2 brotes/año o daño articular", "Alopurinol titulando a <6 mg/dL (<5 si tofos) + profilaxis", "Dejar dosis fija sin medir meta o no dar profilaxis 3–6 m"],
                        ["CPPD (pseudogota)", "Cristales romboidales birrefringencia POSITIVA + condrocalcinosis", "Esteroide IA/oral, colchicina baja o AINE", "No buscar hemocromatosis/PTH/Mg si edad <55–60 años"],
                        ["Fibromialgia", "Clínico (WPI + SSS >=3 m, sin sinovitis, PCR normal)", "Ejercicio gradual + TCC + duloxetina/pregabalina/amitriptilina", "Prescribir opioides fuertes, esteroides o paneles ANA sin clínica"],
                    ],
                },
                "banderas_rojas": [
                    "Asumir que una monoartritis caliente en un paciente con gota conocida es 'solo gota' sin hacer artrocentesis ni cultivo: la artritis séptica coexistente destruye la articulación y puede ser letal.",
                    "Prescribir AINEs o colchicina sin ajuste a un paciente hospitalizado con gota y ERC avanzada (TFG <30 mL/min): los glucocorticoides son la alternativa mucho más segura.",
                    "Suspender el alopurinol cuando el paciente presenta un ataque agudo de gota: la fluctuación de uricemia empeora y prolonga el brote.",
                    "Iniciar opioides potentes o prednisona en fibromialgia: carecen de eficacia en dolor nociplástico y generan hiperalgesia, dependencia y morbilidad iatrogénica.",
                ],
                "perlas": [
                    "Gota = agujas con birrefringencia fuertemente NEGATIVA; CPPD = romboides con birrefringencia débilmente POSITIVA.",
                    "Durante el ataque agudo de gota el ácido úrico sérico es normal hasta en 30–40 % de los casos: nunca sirve para descartar el diagnóstico.",
                    "Inicia alopurinol bajo (<=100 mg/d, <=50 mg/d en ERC 4), titula lento hasta urato <6 mg/dL (<5 si tofos) y cubre 3–6 meses con profilaxis antiinflamatoria.",
                    "En un paciente joven (<55–60 años) con pseudogota o condrocalcinosis descarta siempre las 4 H: hemocromatosis, hiperparatiroidismo, hipomagnesemia e hipofosfatasia.",
                    "El pilar de mayor evidencia en fibromialgia es el ejercicio aeróbico gradual combinado con educación y TCC; duloxetina, pregabalina y amitriptilina son los neuromoduladores de primera línea.",
                ],
            },
            "guion": {
                "entrada": "Casi en cada guardia vas a valorar una rodilla inflamada caliente o un paciente con dolor generalizado crónico. Hoy vamos a cerrar el bloque de reumatología dominando el manejo sin errores de la gota y la pseudogota —incluyendo el paciente con insuficiencia renal— y el abordaje moderno y compasivo de la fibromialgia.",
                "puentes": [
                    "Empecemos por la gota aguda: por qué la artrocentesis siempre descarta artritis séptica y por qué un ácido úrico normal no excluye el brote.",
                    "Pasemos a la gota crónica y a la titulación por metas del alopurinol sin suspenderlo jamás durante un ataque.",
                    "Revisemos la enfermedad por depósito de pirofosfato de calcio o pseudogota y qué enfermedades metabólicas ocultas debes buscar en pacientes jóvenes.",
                    "Entremos a la fibromialgia entendiendo el dolor nociplástico por sensibilización central y los criterios clínicos actuales.",
                    "Cerremos con el plan multimodal basado en evidencia para fibromialgia y por qué opioides y esteroides están fuera de lugar.",
                ],
                "cierre": "Recuerda: artrocentesis ante toda monoartritis aguda, esteroides en gota si hay enfermedad renal crónica, alopurinol titulado a menos de seis sin suspenderlo en brotes, y ejercicio gradual más neuromoduladores —nunca opioides— en fibromialgia. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "FitzGerald JD et al. — 2020 American College of Rheumatology Guideline for the Management of Gout (Arthritis Care Res 2020)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32391934/"},
                {"nombre": "Abhishek A et al. — 2023 ACR/EULAR Classification Criteria for Calcium Pyrophosphate Deposition Disease (Arthritis Rheumatol 2023)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37494275/"},
                {"nombre": "Macfarlane GJ et al. — EULAR Revised Recommendations for the Management of Fibromyalgia (Ann Rheum Dis 2017)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/27377815/"},
                {"nombre": "Wolfe F et al. — 2016 Revisions to the 2010/2011 Fibromyalgia Diagnostic Criteria (Semin Arthritis Rheum 2016)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27916278/"},
            ],
            "tarjetas": [
                card("¿Qué morfología y birrefringencia tienen los cristales de urato monosódico en la gota bajo luz polarizada?", "Cristales en forma de aguja con birrefringencia FUERTEMENTE NEGATIVA (amarillos cuando están paralelos al eje del compensador)."),
                card("¿Por qué un nivel sérico normal de ácido úrico NO descarta un ataque agudo de gota?", "Porque la respuesta inflamatoria aguda tiene efecto uricosúrico transitorio y normaliza el urato sérico en 30–40 % de los brotes."),
                card("¿Qué fármaco es la opción más segura para tratar un brote agudo de gota en un paciente con ERC estadio G4?", "Glucocorticoides (infiltración intraarticular tras descartar infección o prednisona oral 30–40 mg/d × 5 días), evitando AINEs y colchicina."),
                card("¿Cuál es la dosis máxima aprobada de colchicina el primer día de un brote agudo de gota?", "1.2 mg inicial seguido de 0.6 mg una hora después (total 1.8 mg en día 1), evitando esquemas tóxicos antiguos."),
                card("¿Cuál es la meta terapéutica de ácido úrico sérico en gota crónica y en gota tofácea severa?", "<6.0 mg/dL en gota crónica general y <5.0 mg/dL en pacientes con tofos o daño erosivo severo."),
                card("¿Qué debes hacer con el alopurinol si un paciente que ya lo toma sufre un brote agudo de gota?", "MANTENERLO sin interrupción, porque suspenderlo provoca fluctuaciones bruscas de uricemia que empeoran y prolongan el brote."),
                card("¿Por cuánto tiempo se indica profilaxis antiinflamatoria al iniciar o titular terapia hipouricemiante en gota?", "Durante 3 a 6 meses (colchicina dosis baja, AINE o prednisona baja) para prevenir brotes por movilización de cristales."),
                card("¿Qué morfología y birrefringencia tienen los cristales de pirofosfato de calcio (CPPD / pseudogota)?", "Cristales romboidales o rectangulares cortos con birrefringencia DÉBILMENTE POSITIVA (azules paralelos al eje)."),
                card("¿Qué cuatro trastornos metabólicos ('4 H') debes investigar si la CPPD se presenta antes de los 55–60 años?", "Hemocromatosis, hiperparatiroidismo primario, hipomagnesemia crónica e hipofosfatasia."),
                card("¿Qué es el 'síndrome del diente coronado' asociado a depósitos de CPPD?", "Calcificación del ligamento alrededor de la apófisis odontoides (C2) que provoca cervicalgia aguda febril con PCR alta simulando meningitis."),
                card("¿Cuál es la intervención no farmacológica con mayor nivel de evidencia en el tratamiento de la fibromialgia?", "Educación del paciente combinada con ejercicio aeróbico y de fortalecimiento de progresión gradual más terapia cognitivo-conductual."),
                card("¿Qué fármacos están respaldados como primera línea en fibromialgia y cuáles deben evitarse estrictamente?", "Primera línea: duloxetina, pregabalina o amitriptilina dosis bajas; evitar opioides fuertes y glucocorticoides sistémicos."),
            ],
            "preguntas": [
                preg("Un varón de 64 años con ERC estadio G4 (TFG 22 mL/min) y antecedentes de gota presenta monoartritis aguda caliente de tobillo derecho; la artrocentesis muestra 38,000 leucocitos, Gram negativo y cristales en aguja con birrefringencia fuertemente negativa. ¿Cuál es el tratamiento agudo más seguro?", ["Indometacina 50 mg cada 8 horas por 7 días", "Prednisona oral 35 mg/día por 5 días (o infiltración intraarticular de esteroide una vez descartada infección)", "Colchicina 1 mg cada 2 horas hasta presentar diarrea", "Iniciar alopurinol 600 mg dosis única y sin antiinflamatorio"], 1, "En ERC estadio G4 están contraindicados los AINEs y la colchicina conlleva alto riesgo de toxicidad; los glucocorticoides son el tratamiento de elección."),
                preg("Una mujer de 69 años hipertensa que toma alopurinol 200 mg/día desde hace 1 año acude por un nuevo brote de podagra; su urato sérico hace 1 mes era 7.8 mg/dL. ¿Cuál es el error terapéutico más grave que debes evitar hoy?", ["Tratar el brote con un ciclo corto de esteroide oral", "Suspender el alopurinol durante el ataque agudo", "Anotar que tras el brote habrá que titular el alopurinol hasta lograr urato <6 mg/dL", "Revisar si toma tiazidas que eleven el ácido úrico"], 1, "Suspender la THU durante un brote genera cambios súbitos de uricemia que empeoran el ataque; se mantiene el alopurinol y luego se titula hacia <6 mg/dL."),
                preg("Un hombre de 48 años presenta monoartritis aguda de rodilla derecha con condrocalcinosis en meniscos y líquido sinovial con cristales romboidales de birrefringencia débilmente positiva (cultivo negativo); también tiene artropatía de 2ª y 3ª MCF y diabetes reciente. ¿Qué estudio metabólico es prioritario?", ["Saturación de transferrina y ferritina sérica (descartar hemocromatosis), calcio/PTH y magnesio", "Anticuerpos anti-dsDNA y anti-Sm", "Biopsia de arteria temporal", "Niveles de ácido úrico exclusivamente"], 0, "CPPD en un menor de 55 años con afectación de 2ª–3ª MCF y diabetes es el cuadro clásico de hemocromatosis hereditaria; siempre estudiar las 4 H."),
                preg("Una mujer de 78 años ingresa por cervicalgia aguda severa con rigidez de nuca, fiebre de 38.2 °C y PCR de 110 mg/L; la punción lumbar es normal y la TC cervical muestra calcificación en corona rodeando la apófisis odontoides de C2. ¿Cuál es el diagnóstico y manejo?", ["Síndrome del diente coronado por CPPD; ciclo corto de esteroides/AINEs con rápida resolución", "Meningitis bacteriana oculta; 21 días de meropenem", "Subluxación traumática; artrodesis inmediata", "Fibromialgia aguda; pregabalina"], 0, "El síndrome del diente coronado es un gran simulador de meningitis en adultos mayores causado por depósitos de CPPD en C1–C2."),
                preg("Un varón de 60 años con gota tofácea (múltiples tofos en codos y dedos) y ERC estadio G3b (TFG 38 mL/min) iniciará terapia hipouricemiante. ¿Cuál es la estrategia inicial más adecuada?", ["Iniciar alopurinol 100 mg/día (dosis baja) + profilaxis antiinflamatoria 3–6 meses y titular gradualmente hasta meta de urato <5.0 mg/dL", "Iniciar alopurinol 600 mg/día desde el día 1 sin profilaxis", "No dar alopurinol porque la TFG es <60 mL/min", "Indicar únicamente dieta sin carnes rojas"], 0, "El alopurinol es de primera línea incluso en ERC G3b iniciando bajo (<=100 mg/d) y titulando lento hasta <5 mg/dL por tratarse de gota tofácea, siempre con profilaxis."),
                preg("Una mujer de 43 años consulta por 2 años de dolor musculoesquelético difuso en los 4 cuadrantes, fatiga intensa, sueño no reparador y dificultad de concentración. La exploración articular NO muestra sinovitis ni derrame; BH, VSG, PCR y TSH son normales. ¿Cuál es el primer pilar terapéutico?", ["Oxicodona de liberación prolongada cada 12 horas", "Prednisona 20 mg diarios por 3 meses", "Educación empática sobre sensibilización central + programa de ejercicio aeróbico gradual y terapia cognitivo-conductual", "Solicitar panel completo de 15 autoanticuerpos y metotrexato empírico"], 2, "El ejercicio aeróbico graduado, la educación y la TCC tienen el mayor respaldo de evidencia en fibromialgia; opioides y esteroides están proscritos."),
                preg("Si la paciente anterior con fibromialgia mantiene dolor discapacitante y ánimo deprimido tras 8 semanas de ejercicio y TCC, ¿qué medicamento cuenta con mejor respaldo como neuromodulador de primera línea?", ["Duloxetina (IRSN) 30–60 mg/día", "Morfina oral de rescate", "Colchicina 1.2 mg diarios", "Prednisona 10 mg diarios"], 0, "La duloxetina (IRSN) mejora dolor nociplástico, fatiga y síntomas depresivos asociados en fibromialgia; pregabalina y amitriptilina baja son las otras alternativas."),
                preg("Un paciente de 55 años con artritis reumatoide previamente bien controlada (0 articulaciones inflamadas, PCR 1.8 mg/L, ultrasonido sin señal Doppler) acude con puntaje de dolor subjetivo de 9/10 en todo el cuerpo, fatiga severa e insomnio. ¿Qué diagnóstico debes considerar antes de cambiar su biológico?", ["Fibromialgia concomitante (sensibilización central secundaria), evitando escalamiento innecesario de inmunosupresión", "Falla completa del biológico; agregar inmediatamente un segundo biológico", "Síndrome de Felty agudo", "Crisis renal esclerodérmica"], 0, "Hasta 20–30 % de pacientes con AR tienen fibromialgia secundaria que eleva puntajes subjetivos sin inflamación objetiva; escalar biológicos no alivia el dolor nociplástico."),
            ],
            "caso": {
                "titulo": "Monoartritis aguda de rodilla en paciente con gota crónica y ERC",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa un varón de 62 años con ERC estadio G3b (TFG 35 mL/min), HTA en manejo con hidroclorotiazida y antecedentes de 3 episodios de podagra en el último año; toma alopurinol 100 mg/día desde hace 6 meses. Hoy acude con rodilla derecha muy dolorosa, caliente, eritematosa y con derrame importante, temperatura 37.9 °C y ácido úrico sérico de 6.1 mg/dL. ¿Cuál es el primer paso diagnóstico imprescindible?",
                        "opciones": [
                            {"t": "Realizar artrocentesis diagnóstica inmediata enviando líquido sinovial a conteo celular, tinción de Gram, cultivo bacteriano y microscopía de luz polarizada para cristales", "ok": True, "ir": "n2", "fb": "Conducta de oro: ni el antecedente de gota descarta artritis séptica, ni el ácido úrico sérico normal descarta un brote gotoso."},
                            {"t": "Descartar gota porque el ácido úrico sérico está en 6.1 mg/dL y dar de alta con naproxeno", "ok": False, "ir": "n1", "fb": "Triple error: el urato suele normalizarse en brotes, omitiste descartar artritis séptica y diste AINE en ERC G3b."},
                            {"t": "Suspender de inmediato el alopurinol y observar 72 horas sin puncionar", "ok": False, "ir": "n1", "fb": "Nunca suspendas el alopurinol en un brote ni retrases la artrocentesis ante una monoartritis caliente febril."},
                        ],
                    },
                    "n2": {
                        "texto": "El líquido sinovial muestra 42,000 leucocitos, tinción de Gram negativa (cultivo pendiente) y abundantes cristales intracelulares en aguja con birrefringencia fuertemente negativa. ¿Qué tratamiento agudo eliges y qué haces con su alopurinol?",
                        "opciones": [
                            {"t": "Administrar prednisona oral 35 mg/día por 5 días (o esteroide intraarticular una vez confirmado cultivo negativo), MANTENER el alopurinol 100 mg/día y vigilar el cultivo", "ok": True, "ir": "n3", "fb": "Manejo impecable: evita nefrotoxicidad de AINEs en ERC G3b, controla rápido el brote y evita la fluctuación de uricemia al no suspender alopurinol."},
                            {"t": "Prescribir indometacina en dosis máximas y suspender el alopurinol hasta el mes siguiente", "ok": False, "ir": "n2", "fb": "Error: los AINEs empeoran la ERC G3b y suspender alopurinol prolonga el brote inflamatorio."},
                            {"t": "Subir hoy mismo alopurinol de 100 a 600 mg sin antiinflamatorio", "ok": False, "ir": "n2", "fb": "Los saltos bruscos de dosis de alopurinol sin cobertura antiinflamatoria disparan ataques severos y aumentan riesgo de hipersensibilidad."},
                        ],
                    },
                    "n3": {
                        "texto": "El cultivo resultó negativo y el brote se resolvió en 5 días. A las 3 semanas en consulta su ácido úrico basal es de 8.4 mg/dL. ¿Qué ajustes a largo plazo garantizan que deje de sufrir brotes?",
                        "opciones": [
                            {"t": "Titular gradualmente el alopurinol cada 2–4 semanas hasta lograr urato sérico <6.0 mg/dL con profilaxis antiinflamatoria por 3–6 meses, y sustituir hidroclorotiazida por losartán si su TA lo permite", "ok": True, "ir": "fin", "fb": "Plan maestro de internista: trata a meta <6 mg/dL, cubre la movilización de cristales con profilaxis y cambia un diurético hiperuricemiante por un ARA-II uricosúrico."},
                            {"t": "Mantener alopurinol fijo en 100 mg/día para siempre porque tiene ERC", "ok": False, "ir": "n3", "fb": "Mito superado: en ERC se inicia bajo pero se titula cuidadosamente buscando la meta <6 mg/dL."},
                            {"t": "Suspender alopurinol y dejar solo colchicina diaria de por vida", "ok": False, "ir": "n3", "fb": "Sin terapia hipouricemiante los depósitos de urato siguen creciendo y destruyendo articulaciones."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con alopurinol titulado a 300 mg/día, cambio de hidroclorotiazida a losartán y 4 meses de profilaxis, el paciente alcanza un ácido úrico sostenido de 5.2 mg/dL y pasa el siguiente año completamente libre de brotes y con función renal estable.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(5, build_lessons(), anio="R2")
