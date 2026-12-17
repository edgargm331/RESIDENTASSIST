"""Generador de Medicina Interna R3 Bloque 2: Infectología Avanzada y Resistencia Antimicrobiana.
Produce apps/study/galeria/mi-r3-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,850–2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r3-b2-svg-mdr-xdr",
        "Bacterias multidrogorresistentes (MDR/XDR) — Guía IDSA AMR 2024",
        "BLEE/AmpC · Carbapenemasas (KPC/NDM/OXA-48) · DTR-P. aeruginosa · CRAB · SARM/ERV",
        [
            ("BLEE y AmpC", "MERINO y riesgo de inducción HECKE", "Bacteriemia BLEE: meropenem o ertapenem (NO pip-tazo). AmpC inducible (E. cloacae, K. aerogenes, C. freundii): evitar ceftriaxona; preferir cefepime si CMI <=2 o carbapenémico."),
            ("Carbapenemasas", "Terapia dirigida por enzima (Ambler A/B/D)", "KPC (A): ceftazidima-avibactam, meropenem-vaborbactam o imipenem-relebactam. NDM/MBL (B): ceftazidima-avibactam + aztreonam o cefiderocol. OXA-48 (D): ceftazidima-avibactam."),
            ("DTR-PA y CRAB", "Bacilos no fermentadores de difícil manejo", "DTR-P. aeruginosa: ceftolozano-tazobactam, ceftazidima-avibactam, imipenem-relebactam o cefiderocol. CRAB: sulbactam-durlobactam + carbapenémico (o sulbactam dosis alta combinado)."),
            ("SARM y ERV", "Grampositivos críticos y control de foco", "Bacteriemia SARM: vancomicina (AUC/CMI 400-600) o daptomicina 8-10 mg/kg (NO en neumonía); ecocardiograma y hemocultivos c/48 h. ERV: daptomicina 10-12 mg/kg o linezolid."),
        ],
        nota="Identificar el mecanismo enzimático específico (fenotipo o PCR rápida) evita fallas terapéuticas por regímenes empíricos inadecuados y toxicidad evitable con polimixinas.",
    )
    write_clinical_svg(
        "mi-r3-b2-svg-inmunocomprometido",
        "Infecciones en el huésped inmunocomprometido no VIH",
        "Estado neto · Cronograma TOS/TPH · CMV/BK · Biológicos (anti-TNF/CD20/JAK) · Neutropenia",
        [
            ("Defecto Inmune", "Patógeno esperado según brazo comprometido", "Neutropenia: BGN, Pseudomonas, Candida, Aspergillus, Mucorales. Celular T: PJP, Nocardia, Listeria, CMV, TB. Humoral/esplenectomía: neumococo, meningococo, H. influenzae."),
            ("Cronograma TOS", "Mes <1, meses 1-6 y >6 meses postrasplante", "<1 m: nosocomiales, quirúrgicas y derivadas del donante. 1-6 m: oportunistas (CMV, PJP, Aspergillus, Nocardia, BK, VEB). >6 m: comunitarias y reactivaciones tras rechazo."),
            ("TPH y CMV/BK", "Pre-injerto, EICH y antivirales dirigidos", "TPH alogénico R+: profilaxis con letermovir 100-200 d. TOS D+/R-: valganciclovir o estrategia anticipada; CMV refractario: maribavir. Nefropatía BK: reducir inmunosupresión."),
            ("Biológicos/QT", "Tamizaje obligatorio y profilaxis dirigida", "Antes de anti-TNF/JAK/CD20: IGRA/PPD, panel completo VHB (HBsAg, anti-HBc, anti-HBs), VIH y Strongyloides. Prednisona >=20 mg/d >=4 sem: profilaxis PJP con TMP-SMX."),
        ],
        nota="El riesgo infeccioso es el producto del 'estado neto de inmunosupresión' más las exposiciones epidemiológicas; la fiebre mínima o atípica obliga a estudio diagnóstico agresivo.",
    )
    write_clinical_svg(
        "mi-r3-b2-svg-micosis-tropicales",
        "Micosis invasivas y enfermedades tropicales/endémicas de México",
        "Candidemia · Aspergilosis/Mucor · Dengue grave · Rickettsiosis · Arbovirus · Chagas y Brucela",
        [
            ("Candidemia", "Equinocandina 1a línea y paquete de 5 pasos", "Iniciar equinocandina (cubre C. glabrata/C. auris), retirar CVC, hemocultivos c/48 h, fondo de ojo y tratar >=14 días tras primer hemocultivo negativo sin siembras metastásicas."),
            ("Mohos Invasivos", "Aspergilosis invasiva vs mucormicosis", "API (halo, GM+): voriconazol o isavuconazol. Mucormicosis (halo inverso, GM-/BDG-, CAD/neutropenia): desbridamiento urgente + anfotericina B liposomal 5-10 mg/kg/d (NO voriconazol)."),
            ("Dengue y Rickettsia", "Ventana crítica y regla de doxiciclina <día 5", "Dengue: vigilar signos de alarma al defervescer, reanimación con cristaloides, sin AINEs ni plaquetas profilácticas. Rickettsia (norte de México): doxiciclina empírica inmediata."),
            ("Arbovirus/Endémicas", "Chikungunya, Zika, Chagas y Brucelosis", "Chikungunya: poliartralgia incapacitante; Zika: conjuntivitis, GBS, riesgo fetal. Chagas: 2 serologías + ECG (benznidazol). Brucelosis: doxiciclina + aminoglucósido o rifampicina 6 sem."),
        ],
        nota="En México, preguntar por viajes, contacto con garrapatas, vectores domiciliarios y lácteos sin pasteurizar salva vidas en cuadros febriles graves con trombocitopenia.",
    )
    write_clinical_svg(
        "mi-r3-b2-svg-fod-algoritmo",
        "Fiebre de origen desconocido (FOD) y papel del 18F-FDG PET-TC",
        "Definición cualitativa · 4 categorías · PDCs · 18F-FDG PET-TC · Excepciones de terapia empírica",
        [
            ("Definición y Tipos", ">=38.3 °C por >=3 semanas tras fase 1 mínima", "Distingue FOD clásica (ambulatorio/inmunocompetente) de nosocomial, neutropénica y asociada a VIH. Documentar objetivamente la fiebre y excluir fiebre medicamentosa/facticia."),
            ("4 Categorías", "Infecciones, NIID, neoplasias y misceláneos", "En México predominan infecciones (TB extrapulmonar, abscesos, endocarditis con cultivo negativo, brucelosis), NIID (Still, ACG >50 a, LES), linfomas y ~20-40 % sin diagnóstico."),
            ("PDCs y PET-TC", "Rendimiento 50-60 % y alto valor predictivo negativo", "Reexplorar diariamente buscando pistas (PDCs). Solicitar 18F-FDG PET-TC temprano tras fase 1 negativa (idealmente sin esteroides) para dirigir biopsia; si es negativo, pronóstico benigno."),
            ("Terapia Empírica", "Abstenerse en estables; solo 4 excepciones", "NO dar antibióticos ni esteroides ciegos (enmascaran linfoma/TB). Excepciones: choque/sepsis, endocarditis con deterioro, TB miliar grave y ACG con amenaza visual inminente."),
        ],
        nota="El éxito diagnóstico en FOD no depende de ordenar serologías en 'escopeta', sino de reinterrogar, detectar pistas clínicas y usar el 18F-FDG PET-TC para dirigir una biopsia definitiva.",
    )
    write_clinical_svg(
        "mi-r3-b2-svg-proa-pkpd",
        "PROA, PK/PD antimicrobiana, terapia secuencial y control de IAAS",
        "PAF vs preautorización · %fT>CMI / AUC/CMI · IV a VO (OVIVA/POET) · DOT/DDD · Aislamientos",
        [
            ("Núcleo PROA", "Auditoría prospectiva, pausa 48-72 h y PEN-FAST", "Combina auditoría prospectiva con retroalimentación (PAF), preautorización y pausa diagnóstica a 48-72 h. Des-etiqueta falsas alergias a penicilina (PEN-FAST <3) y evita tratar colonización."),
            ("PK/PD Crítico", "Tiempo, concentración y exposición total (AUC)", "Beta-lactámicos: %fT>CMI (infusión extendida/continua tras carga). Aminoglucósidos: Cmax/CMI (dosis única diaria). Vancomicina: AUC/CMI 400-600 bayesiano. Vigilar ARC (>130 mL/min)."),
            ("IV->VO y Duración", "Evidencia OVIVA, POET, STOP-IT y cursos cortos", "Convierte a VO con estabilidad, tubo digestivo íntegro y alta biodisponibilidad (quinolonas, linezolid, TMP-SMX, metronidazol). Cursos cortos: NAC 5 d, BGN/NAVM 7 d, IAI con foco 4 d."),
            ("Métricas e IAAS", "DOT/1000 d-p, C. difficile y precauciones", "DOT supera a DDD en clínica; monitorea SAAR y tasa de C. difficile. Aislamientos: contacto (agua+jabón en C. difficile), gotas y vía aérea (N95 + presión negativa en TB/sarampión)."),
        ],
        nota="La optimización antimicrobiana y el control de infecciones hospitalarias son dos caras inseparables: menos presión selectiva y menor transmisión cruzada salvan vidas y preservan antibióticos.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Bacterias multidrogorresistentes (MDR/XDR)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b2-bacterias-mdr-xdr",
            "numero": 1,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Bacterias multidrogorresistentes (MDR/XDR)",
            "subtitulo": "Manejo dirigido de enterobacterias productoras de BLEE y carbapenemasas, Pseudomonas MDR, Acinetobacter y SARM",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmos dirigidos por mecanismo enzimático (Ambler A/B/C/D) para BLEE, AmpC, CRE, DTR-P. aeruginosa, CRAB y SARM/ERV según IDSA AMR 2024",
            "preguntaInicial": "Un varón de 64 años en UCI posoperado de resección intestinal desarrolla choque séptico y hemocultivos con Klebsiella pneumoniae resistente a meropenem y ceftazidima-avibactam, con prueba inmunocromatográfica positiva para metalo-beta-lactamasa NDM: ¿por qué fracasa ceftazidima-avibactam sola y cuál es el fundamento mecanístico del régimen de elección según la guía IDSA 2024?",
            "resumen": {
                "intro": "La resistencia antimicrobiana constituye una de las mayores amenazas clínicas en la medicina hospitalaria contemporánea, y México registra tasas particularmente elevadas de Enterobacterales productoras de BLEE, carbapenemasas tipo NDM y KPC, Acinetobacter baumannii resistente a carbapenémicos y Pseudomonas aeruginosa de difícil tratamiento. Para el internista R3, prescribir por ensayo y error es inaceptable: la elección debe guiarse por la lectura interpretada del antibiograma, los mecanismos moleculares y la guía IDSA 2024.",
                "secciones": [
                    {
                        "titulo": "1. Taxonomía MDR/XDR/DTR, clasificación de Ambler y lectura del antibiograma",
                        "rotulos": [
                            "Definiciones operativas MDR, XDR, PDR y DTR",
                            "Clasificación molecular de beta-lactamasas de Ambler",
                            "Pruebas rápidas genotípicas y fenotípicas en laboratorio",
                            "Principios de lectura interpretada y elección empírica",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-mdr-xdr",
                            "Mapa integrador de mecanismos de resistencia y terapias dirigidas para patógenos MDR/XDR de prioridad crítica.",
                        ),
                        "puntos": [
                            "Magiorakos define MDR (no susceptibilidad a >=1 agente en >=3 categorías), XDR (susceptibilidad preservada en <=2 categorías) y PDR (resistencia total). Sin embargo, en clínica hospitalaria resulta más útil la resistencia de difícil tratamiento (DTR): resistencia a todos los fármacos de primera línea de alta eficacia y baja toxicidad (beta-lactámicos y fluoroquinolonas), pues predice directamente mortalidad y obliga a usar nuevos beta-lactámicos o terapias de rescate.",
                            "La clasificación de Ambler divide las beta-lactamasas en cuatro clases que predicen la eficacia de cada inhibidor: Clase A (serina-beta-lactamasas: BLEE CTX-M/TEM/SHV y carbapenemasas KPC, inhibidas por avibactam, vaborbactam y relebactam), Clase B (metalo-beta-lactamasas con zinc: NDM, VIM, IMP; hidrolizan todos los beta-lactámicos salvo aztreonam y ningún inhibidor clínico las bloquea), Clase C (AmpC, inhibidas por avibactam y relebactam) y Clase D (OXA-48-like, inhibidas por avibactam pero NO por vaborbactam ni relebactam).",
                            "Ante sepsis o bacteriemia por bacilos Gram negativos resistentes a carbapenémicos, el laboratorio debe complementar las CMI con detección rápida de carbapenemasas: PCR multiplex directa del hemocultivo positivo (identifica blaKPC, blaNDM, blaVIM, blaIMP, blaOXA-48 y blaCTX-M en <2 horas), inmunocromatografía de flujo lateral o ensayos fenotípicos mCIM y eCIM (EDTA inhibe metalo-beta-lactamasas clase B y las distingue de serina-carbapenemasas).",
                            "La lectura interpretada del antibiograma exige inferir mecanismos ocultos antes de confiar en una CMI aislada aparentemente sensible. En choque séptico, la elección empírica debe considerar colonización previa (hisopados rectales o cultivos de los últimos 6 meses), antibióticos de amplio espectro en los últimos 30–90 días y el antibiograma acumulativo de la unidad, administrando cobertura activa en menos de una hora.",
                        ],
                    },
                    {
                        "titulo": "2. Enterobacterales productoras de BLEE y cefalosporinasas AmpC inducibles",
                        "rotulos": [
                            "Ensayo MERINO y manejo de infecciones graves por BLEE",
                            "Estrategias ahorradoras de carbapenémicos en infecciones urinarias",
                            "Riesgo de inducción AmpC en el grupo HECKE",
                            "Elección de cefepime frente a carbapenémicos en AmpC",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-resistencia-mdr-xdr",
                            "Algoritmo visual de decisión terapéutica en Enterobacterales productoras de BLEE, AmpC inducible y carbapenemasas según mecanismo.",
                        ),
                        "puntos": [
                            "Las Enterobacterales productoras de BLEE (sobre todo CTX-M en E. coli y K. pneumoniae) hidrolizan penicilinas, cefalosporinas de tercera y cuarta generación y aztreonam. En bacteriemia e infecciones invasivas extraurinarias, el ensayo MERINO mostró mayor mortalidad a 30 días con piperacilina-tazobactam que con meropenem (12.3 % vs 3.7 %); IDSA 2024 recomienda meropenem, imipenem-cilastatina o ertapenem (en pacientes estables sin choque ni hipoalbuminemia grave), evitando piperacilina-tazobactam y cefepime aunque parezcan sensibles in vitro.",
                            "En cistitis no complicada por BLEE deben ahorrarse carbapenémicos usando nitrofurantoína, TMP-SMX o fosfomicina trometamol (dosis única en E. coli). En pielonefritis o IVU complicada sin choque séptico, TMP-SMX o fluoroquinolonas son opciones preferidas si existe susceptibilidad; ertapenem o meropenem se reservan para resistencia o inestabilidad, con conversión temprana a vía oral al estabilizarse.",
                            "Las beta-lactamasas AmpC cromosómicas inducibles son una trampa clásica: cepas reportadas sensibles a ceftriaxona, ceftazidima o piperacilina-tazobactam pueden desreprimirse durante la terapia y causar recaída bacteriémica. IDSA 2024 señala tres patógenos con riesgo moderado-alto de inducción clínicamente significativa: Enterobacter cloacae complex, Klebsiella aerogenes y Citrobacter freundii (el riesgo en Serratia marcescens, Morganella morganii y Providencia spp. es mucho menor).",
                            "En infecciones invasivas por E. cloacae, K. aerogenes o C. freundii, el agente de elección si la CMI de cefepime es <=2 mcg/mL es cefepime (2 g IV c/8 h), por su baja inducción y estabilidad frente a AmpC. Si la CMI cae en rango SDD (4–8 mcg/mL), existe alta probabilidad de BLEE concomitante y debe preferirse carbapenémico (ertapenem o meropenem); TMP-SMX y quinolonas sirven en cuadros leves o consolidación oral.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente con bacteriemia por colangitis aísla Enterobacter cloacae sensible a ceftriaxona, piperacilina-tazobactam, cefepime (CMI 1 mcg/mL) y meropenem. ¿Por qué NO desescalar a ceftriaxona y cuál es la mejor opción ahorradora de carbapenémicos?",
                            "respuesta": "E. cloacae tiene alto riesgo de sobreproducción inducible de AmpC bajo cefalosporinas de tercera generación, provocando falla terapéutica pese a sensibilidad in vitro. Con CMI de cefepime <=2 mcg/mL, la elección ahorradora de carbapenémicos es cefepime 2 g IV cada 8 horas.",
                        },
                    },
                    {
                        "titulo": "3. Enterobacterales resistentes a carbapenémicos (CRE): terapia guiada por enzima",
                        "rotulos": [
                            "Carbapenemasas clase A (KPC) y nuevos inhibidores",
                            "Metalo-beta-lactamasas clase B (NDM/VIM/IMP)",
                            "Carbapenemasas clase D (OXA-48-like)",
                            "CRE no productoras de carbapenemasas y tigeciclina",
                        ],
                        "puntos": [
                            "Las CRE productoras de carbapenemasa KPC (clase A) se tratan de primera línea con meropenem-vaborbactam, ceftazidima-avibactam o imipenem-cilastatina-relebactam, todos claramente superiores en supervivencia y menor nefrotoxicidad frente a esquemas antiguos con colistina o aminoglucósidos. Ante mutaciones emergentes en blaKPC que confieren resistencia adquirida a ceftazidima-avibactam (a menudo restaurando sensibilidad aparente a meropenem), meropenem-vaborbactam o imipenem-relebactam suelen conservar actividad potente.",
                            "En México y América Latina las metalo-beta-lactamasas (principalmente NDM, seguidas de VIM e IMP) muestran rápida expansión e inactivan carbapenémicos y todos los inhibidores beta-lactámicos comercializados usados de forma aislada. El régimen preferido por IDSA 2024 es la combinación sinérgica de ceftazidima-avibactam más aztreonam administrados simultáneamente (o aztreonam-avibactam donde esté disponible): aztreonam es estable frente a la MBL clase B, mientras avibactam neutraliza las BLEE y AmpC coproducidas que degradarían al aztreonam; cefiderocol constituye la alternativa preferida.",
                            "Las carbapenemasas clase D tipo OXA-48-like hidrolizan penicilinas y carbapenémicos de manera variable, pero respetan parcialmente las cefalosporinas de espectro extendido cuando no coexiste una BLEE. Su tratamiento de elección es ceftazidima-avibactam (avibactam inhibe eficazmente OXA-48), con cefiderocol como alternativa; es crucial recordar que ni vaborbactam ni relebactam inhiben OXA-48, por lo que meropenem-vaborbactam e imipenem-relebactam NO deben prescribirse.",
                            "Cuando una CRE es resistente a ertapenem pero sensible a meropenem e imipenem con pruebas de carbapenemasas negativas (mecanismo de BLEE/AmpC más pérdida de porinas), puede emplearse meropenem en infusión extendida de 3 horas. En infecciones intraabdominales sin bacteriemia por CRE, tigeciclina o eravaciclina son alternativas cuando faltan beta-lactámicos activos, pero jamás deben indicarse en monoterapia para bacteriemia o infecciones urinarias debido a sus bajas concentraciones séricas y urinarias.",
                        ],
                    },
                    {
                        "titulo": "4. Pseudomonas aeruginosa DTR y Stenotrophomonas maltophilia",
                        "rotulos": [
                            "Mecanismos de resistencia de P. aeruginosa MDR/DTR",
                            "Nuevos beta-lactámicos antipseudomónicos de elección",
                            "Debate sobre monoterapia frente a terapia combinada",
                            "Abordaje dirigido de Stenotrophomonas maltophilia",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-mdr-xdr",
                            "Comparativa mecanística y opciones terapéuticas de primera línea para P. aeruginosa DTR, CRAB y Grampositivos resistentes.",
                        ),
                        "puntos": [
                            "Pseudomonas aeruginosa suele combinar múltiples mecanismos de resistencia intrínseca y adquirida en un mismo aislado: sobreexpresión de su cefalosporinasa cromosómica AmpC (PDC), pérdida o mutación de la porina específica OprD (causa frecuente de resistencia aislada a carbapenémicos), sobreexpresión de bombas de eflujo multidroga (MexAB-OprM) y, en una proporción creciente en hospitales latinoamericanos, adquisición de metalo-beta-lactamasas tipo VIM o IMP que anulan los nuevos inhibidores.",
                            "Ante P. aeruginosa con resistencia de difícil tratamiento (DTR: no susceptible a piperacilina-tazobactam, ceftazidima, cefepime, aztreonam, meropenem, imipenem, ciprofloxacino y levofloxacino) sin producción de metalo-beta-lactamasa, IDSA 2024 recomienda ceftolozano-tazobactam, ceftazidima-avibactam o imipenem-cilastatina-relebactam, con cefiderocol como alternativa o elección ante VIM/IMP. Ceftolozano-tazobactam sobresale por resistir AmpC pseudomónica, pérdida de OprD y eflujo, requiriendo dosis doble (3 g IV c/8 h) en neumonía nosocomial/NAVM.",
                            "Una vez confirmada la susceptibilidad in vitro a alguno de estos nuevos beta-lactámicos antipseudomónicos, la evidencia actual NO respalda mantener terapia combinada rutinaria con aminoglucósidos o polimixinas: la doble cobertura prolongada no reduce la mortalidad ni previene consistentemente la resistencia, pero multiplica el riesgo de lesión renal aguda. La terapia combinada empírica inicial sí se justifica en choque séptico hasta conocer el antibiograma definitivo.",
                            "Stenotrophomonas maltophilia es un bacilo no fermentador intrínsecamente resistente a carbapenémicos (por su metalo-beta-lactamasa cromosómica L1) y a múltiples beta-lactámicos (por su serina-beta-lactamasa L2). En infecciones moderadas a graves, IDSA 2024 recomienda combinar dos agentes activos entre TMP-SMX, minociclina (dosis altas), levofloxacino o cefiderocol —o ceftazidima-avibactam más aztreonam— hasta observar estabilización clínica, diferenciando primero infección verdadera de colonización de vía aérea.",
                        ],
                    },
                    {
                        "titulo": "5. Acinetobacter baumannii resistente a carbapenémicos (CRAB)",
                        "rotulos": [
                            "Colonización frente a infección verdadera por CRAB",
                            "Sulbactam-durlobactam y rol fundamental del sulbactam",
                            "Terapia combinada con dosis altas cuando falta durlobactam",
                            "Polimixina B frente a colistina y cautela con cefiderocol",
                        ],
                        "puntos": [
                            "Acinetobacter baumannii resistente a carbapenémicos (CRAB) causa brotes persistentes en terapias intensivas al sobrevivir semanas en superficies secas y producir oxacilinasas OXA-23, OXA-24/40 y OXA-58. Antes de escalar a esquemas de rescate de alta toxicidad, el internista debe confirmar rigurosamente que el aislamiento respiratorio o cutáneo corresponde a infección activa con repercusión sistémica y no a colonización benigna.",
                            "Sulbactam posee actividad bactericida directa contra A. baumannii al saturar PBP1 y PBP3, pero suele degradarse por carbapenemasas OXA y TEM. Durlobactam protege al sulbactam frente a estas enzimas y en el ensayo ATTACK demostró menor mortalidad y marcada reducción de nefrotoxicidad frente a colistina; por ello IDSA 2024 posiciona a sulbactam-durlobactam combinado con meropenem o imipenem-cilastatina como régimen preferido de primera elección en CRAB grave.",
                            "Sin acceso a sulbactam-durlobactam, el pilar terapéutico sigue siendo ampicilina-sulbactam a dosis altas (9 g/día de sulbactam —p. ej. 3 g de ampicilina-sulbactam c/4 h en infusión extendida de 4 h, o 9 g c/8 h— incluso ante resistencia in vitro para saturar PBP) combinado obligatoriamente con al menos otro agente activo: polimixina B, minociclina dosis altas (200 mg c/12 h), tigeciclina dosis altas (200 mg carga, luego 100 mg c/12 h) o cefiderocol.",
                            "En infecciones sistémicas fuera del tracto urinario, polimixina B es preferible a colistina (colistimetato sódico): se administra como fármaco activo sin depender de conversión renal, alcanza niveles terapéuticos rápidos y produce menor nefrotoxicidad; colistina se reserva para IVU por su excreción urinaria activa. Dado el exceso de mortalidad observado en CREDIBLE-CR, IDSA 2024 reserva cefiderocol para casos refractarios y siempre en combinación, nunca en monoterapia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente en México con NAVM por CRAB (OXA-23) sin disponibilidad de sulbactam-durlobactam requiere terapia dirigida. ¿Qué esquema optimizado recomiendan las guías y por qué se prefiere polimixina B sobre colistina?",
                            "respuesta": "Ampicilina-sulbactam a dosis altas (9 g/día de sulbactam en infusión extendida de 4 h) más un segundo agente activo (polimixina B, minociclina o tigeciclina dosis altas). Polimixina B es preferible en neumonía/bacteriemia por farmacocinética predecible sin conversión renal y menor nefrotoxicidad.",
                        },
                    },
                    {
                        "titulo": "6. Bacteriemia por SARM, neumonía y Enterococcus resistente a vancomicina (ERV)",
                        "rotulos": [
                            "Paquete obligatorio en bacteriemia por SARM",
                            "Vancomicina por AUC/CMI frente a daptomicina y rescate",
                            "Neumonía por SARM y trampa del surfactante",
                            "Manejo dirigido de Enterococcus resistente a vancomicina",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-resistencia-mdr-xdr",
                            "Integración del abordaje de Grampositivos resistentes: bacteriemia y neumonía por SARM, terapia de rescate y manejo de ERV.",
                        ),
                        "puntos": [
                            "Toda bacteriemia por Staphylococcus aureus resistente a meticilina (SARM) conlleva alto riesgo mortal y exige un paquete asistencial estricto: interconsulta temprana a infectología, control rápido de foco (retiro de catéteres y drenaje de abscesos), hemocultivos de control cada 48 horas hasta documentar aclaramiento sanguíneo, ecocardiografía (transtorácica a todos y transesofágica ante alto riesgo, prótesis, persistencia o foco desconocido) y duración mínima de 14 días en no complicada o 4–6 semanas en complicada/endocarditis.",
                            "Las opciones de primera línea en bacteriemia por SARM son vancomicina (guiada por razón AUC0-24/CMI de 400–600 mediante software bayesiano en lugar de valles de 15–20 mcg/mL para reducir nefrotoxicidad) o daptomicina a dosis altas de 8–10 mg/kg/día IV (vigilando CPK semanal y neumonitis eosinofílica). Ante bacteriemia persistente (>3–5 días), CMI de vancomicina >=2 mcg/mL o falla clínica, el rescate combina daptomicina dosis altas más ceftarolina (efecto 'seesaw' de membrana) o ceftarolina sola.",
                            "En neumonía nosocomial o adquirida en la comunidad por SARM, las elecciones son vancomicina o linezolid (600 mg IV/VO cada 12 horas, con excelente penetración en el líquido epitelial alveolar e inhibición de toxinas como leucocidina de Panton-Valentine; vigilar trombocitopenia tras >14 días y síndrome serotoninérgico). Está estrictamente contraindicado emplear daptomicina en neumonía porque es inactivada de forma irreversible por el surfactante pulmonar.",
                            "En bacteriemia o endocarditis por Enterococcus faecium resistente a vancomicina (ERV, fenotipo VanA, usualmente resistente también a ampicilina y teicoplanina), el tratamiento de elección es daptomicina a dosis muy altas (10–12 mg/kg/día IV), frecuentemente combinada con ampicilina o ceftarolina por sinergia de membrana y prevención de resistencia emergente (especialmente si la CMI es 2–4 mcg/mL, SDD). Linezolid es alternativa eficaz en IVU complicada o foco intraabdominal; en E. faecalis sensible, ampicilina sigue siendo la elección.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz terapéutica rápida de patógenos MDR/XDR (IDSA AMR 2024)",
                    "columnas": ["Patógeno / Mecanismo", "Primera línea preferida", "Alternativa / Rescate", "Trampa clínica que evitar"],
                    "filas": [
                        ["Enterobacterales BLEE (grave)", "Meropenem o ertapenem", "TMP-SMX o quinolona (solo IVU estable)", "Evitar pip-tazo y cefepime en bacteriemia (MERINO)"],
                        ["AmpC inducible (E. cloacae, K. aerogenes, C. freundii)", "Cefepime (si CMI <=2 mcg/mL)", "Meropenem o ertapenem (si CMI 4-8 SDD)", "No usar ceftriaxona aunque salga sensible in vitro"],
                        ["CRE productora de KPC (Clase A)", "Meropenem-vaborbactam o ceftazidima-avibactam", "Imipenem-relebactam o cefiderocol", "Evitar colistina en monoterapia por toxicidad/falla"],
                        ["CRE metalo-beta-lactamasa NDM/VIM/IMP (Clase B)", "Ceftazidima-avibactam + aztreonam", "Cefiderocol", "Avibactam/vaborbactam solos NO inhiben MBL"],
                        ["CRE productora de OXA-48 (Clase D)", "Ceftazidima-avibactam", "Cefiderocol", "Vaborbactam y relebactam NO inhiben OXA-48"],
                        ["P. aeruginosa DTR (no MBL)", "Ceftolozano-tazobactam, ceftazidima-avibactam o imi-rele", "Cefiderocol (elección si VIM/IMP)", "Doble cobertura innecesaria tras confirmar sensibilidad"],
                        ["CRAB (Acinetobacter resistente a carbapenémicos)", "Sulbactam-durlobactam + carbapenémico", "Ampicilina-sulbactam (9 g sulbactam/d) + polimixina B/minociclina", "No usar cefiderocol en monoterapia (CREDIBLE-CR)"],
                        ["SARM bacteriemia / neumonía", "Vancomicina (AUC 400-600) o daptomicina 8-10 (bacteriemia)", "Linezolid (neumonía); daptomicina + ceftarolina (rescate)", "Daptomicina CONTRAINDICADA en neumonía (surfactante)"],
                    ],
                },
                "banderas_rojas": [
                    "Desescalar una bacteriemia por Enterobacterales productora de BLEE a piperacilina-tazobactam o cefepime basándose únicamente en susceptibilidad in vitro (mayor mortalidad demostrada en el ensayo MERINO).",
                    "Tratar una bacteriemia por Klebsiella pneumoniae productora de NDM con ceftazidima-avibactam sola o meropenem-vaborbactam: las metalo-beta-lactamasas hidrolizan ambos fármacos sin ser inhibidas.",
                    "Prescribir daptomicina para el tratamiento de neumonía por SARM o bacteriemia secundaria a neumonía sin cobertura pulmonar activa: el surfactante alveolar inactiva irreversiblemente a la daptomicina.",
                    "Omitir el control de foco, el ecocardiograma y los hemocultivos de control cada 48 horas en una bacteriemia por SARM, o dar cursos menores a 14 días.",
                ],
                "perlas": [
                    "En Enterobacterales con MBL (NDM/VIM/IMP), ceftazidima-avibactam más aztreonam funciona porque aztreonam resiste a la MBL y avibactam bloquea las BLEE/AmpC acompañantes.",
                    "Trío AmpC de alto riesgo (E. cloacae, K. aerogenes, C. freundii): evita ceftriaxona y usa cefepime solo si CMI <=2 mcg/mL.",
                    "Vaborbactam y relebactam NO inhiben OXA-48 (clase D); en ese escenario la elección es ceftazidima-avibactam.",
                    "Sin sulbactam-durlobactam en CRAB invasivo, sulbactam a dosis altas (9 g/día en infusión extendida) más polimixina B o minociclina es la base.",
                    "En bacteriemia persistente por SARM, añadir ceftarolina a daptomicina dosis altas aprovecha el efecto 'seesaw' para acelerar el aclaramiento.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al segundo bloque de Medicina Interna R3 sobre Infectología Avanzada. Comenzamos atacando el reto diario de las terapias intensivas y pisos hospitalarios en México: las bacterias multidrogorresistentes y extensamente resistentes. Hoy pasarás de prescribir por reflejo a elegir antibióticos con precisión molecular según la guía IDSA 2024.",
                "puentes": [
                    "Empecemos estableciendo las definiciones operativas de MDR, XDR y DTR, y la clasificación de Ambler que gobierna la actividad de cada inhibidor.",
                    "Analicemos ahora el manejo basado en evidencia de las Enterobacterales productoras de BLEE y la trampa de las cefalosporinasas AmpC inducibles.",
                    "Subamos un peldaño hacia las carbapenemasas KPC, NDM y OXA-48, donde conocer la enzima exacta decide la supervivencia del paciente.",
                    "Abordemos después a dos bacilos no fermentadores temibles: Pseudomonas aeruginosa DTR y Stenotrophomonas maltophilia.",
                    "Revisemos la estrategia contemporánea frente a Acinetobacter baumannii resistente a carbapenémicos, del sulbactam-durlobactam a las combinaciones de rescate.",
                    "Cerremos consolidando el paquete de manejo para bacteriemia y neumonía por SARM y las dosis optimizadas en Enterococcus resistente a vancomicina.",
                ],
                "cierre": "Recuerda que frente a patógenos MDR y XDR, el mecanismo enzimático manda sobre la intuición: interroga al antibiograma, solicita pruebas rápidas de carbapenemasas y asegura siempre el control del foco. Vamos al caso clínico.",
            },
            "guias": [
                {"nombre": "Tamma PD et al. — IDSA 2024 Guidance on the Treatment of Antimicrobial Resistant Gram-Negative Infections (Clin Infect Dis)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/39108079/"},
                {"nombre": "Paul M et al. — European Society of Clinical Microbiology and Infectious Diseases (ESCMID) Guidelines for the Treatment of Infections Caused by Multidrug-Resistant Gram-Negative Bacilli", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/34923128/"},
                {"nombre": "Rybak MJ et al. — Therapeutic Monitoring of Vancomycin for Serious MRSA Infections: ASHP/IDSA/PIDS/SIDP Consensus Guideline (Am J Health Syst Pharm)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32191793/"},
                {"nombre": "WHO — Bacterial Priority Pathogens List, 2024: Bacterial Pathogens of Public Health Importance", "anio": 2024, "url": "https://www.who.int/publications/i/item/9789240093461"},
            ],
            "tarjetas": [
                card("¿Cómo se define la resistencia de difícil tratamiento (DTR) en bacilos Gram negativos y por qué supera operativamente a MDR/XDR?", "Resistencia a todos los agentes de primera línea de alta eficacia y baja toxicidad (beta-lactámicos y fluoroquinolonas); predice directamente mortalidad y necesidad de agentes nuevos o de rescate."),
                card("¿Cuál es la diferencia fundamental entre las carbapenemasas clase A (KPC), clase B (NDM/VIM/IMP) y clase D (OXA-48) según Ambler?", "Clase A (serina): inhibidas por avibactam, vaborbactam y relebactam; Clase B (metalo-zinc): solo respetan aztreonam y ningún inhibidor clínico las bloquea; Clase D (OXA-48): inhibidas por avibactam pero NO por vaborbactam ni relebactam."),
                card("¿Qué demostró el ensayo clínico MERINO en bacteriemia por Enterobacterales productoras de BLEE?", "Piperacilina-tazobactam se asoció a mayor mortalidad a 30 días frente a meropenem (12.3 % vs 3.7 %), estableciendo a los carbapenémicos como terapia de primera línea en infecciones graves por BLEE."),
                card("¿Cuáles son los tres Enterobacterales con mayor riesgo clínico de sobreproducción inducible de AmpC (grupo de alto riesgo IDSA 2024)?", "Enterobacter cloacae complex, Klebsiella aerogenes y Citrobacter freundii; en ellos debe evitarse ceftriaxona y emplear cefepime si CMI <=2 mcg/mL o un carbapenémico si CMI es 4-8 mcg/mL."),
                card("¿Cuál es el mecanismo sinérgico de combinar ceftazidima-avibactam más aztreonam en Enterobacterales productoras de NDM?", "Aztreonam resiste la hidrólisis por la metalo-beta-lactamasa (clase B), mientras avibactam inhibe las beta-lactamasas BLEE y AmpC coproducidas que de otro modo destruirían al aztreonam."),
                card("¿Qué agentes están indicados y cuáles deben EVITARSE en una bacteriemia por Klebsiella pneumoniae productora de OXA-48?", "De elección: ceftazidima-avibactam (alternativa cefiderocol). Deben evitarse meropenem-vaborbactam e imipenem-relebactam porque vaborbactam y relebactam no inhiben enzimas clase D."),
                card("¿Cuáles son las opciones de primera línea IDSA 2024 para infecciones graves por Pseudomonas aeruginosa DTR sin metalo-beta-lactamasa?", "Ceftolozano-tazobactam, ceftazidima-avibactam o imipenem-cilastatina-relebactam en monoterapia una vez confirmada la susceptibilidad (cefiderocol si hay MBL o resistencia cruzada)."),
                card("¿Cuál es el tratamiento recomendado por IDSA 2024 para infecciones moderadas a graves por Stenotrophomonas maltophilia?", "Terapia combinada con dos agentes activos (TMP-SMX, minociclina dosis altas, levofloxacino o cefiderocol) o bien ceftazidima-avibactam más aztreonam hasta lograr estabilización clínica."),
                card("¿Cuál es el régimen de primera elección para CRAB según IDSA 2024 y cuál es la alternativa principal si no hay disponibilidad?", "Elección: sulbactam-durlobactam combinado con meropenem o imipenem. Alternativa: ampicilina-sulbactam a dosis altas (9 g/día de sulbactam en infusión extendida) más polimixina B, minociclina o tigeciclina dosis altas."),
                card("¿Por qué se prefiere polimixina B sobre colistina en bacteriemia o neumonía por CRAB, pero colistina en infecciones urinarias?", "Polimixina B se administra como forma activa con farmacocinética predecible y menor nefrotoxicidad; colistina (profármaco) logra altas concentraciones activas en orina."),
                card("¿Por qué está contraindicada la daptomicina en neumonía por SARM y qué alternativa sobresale junto a vancomicina?", "La daptomicina es inactivada de forma irreversible por el surfactante pulmonar; en neumonía por SARM se emplea vancomicina (AUC/CMI 400-600) o linezolid 600 mg c/12 h."),
                card("¿Cuál es el régimen preferido para bacteriemia grave por Enterococcus faecium resistente a vancomicina (ERV, fenotipo VanA)?", "Daptomicina a dosis altas (10–12 mg/kg/día IV), frecuentemente combinada con un beta-lactámico (ampicilina o ceftarolina) por sinergia de membrana, o linezolid como alternativa."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 68 años en UCI desarrolla choque séptico y hemocultivos con Klebsiella pneumoniae resistente a meropenem y ceftazidima-avibactam. La prueba rápida detecta blaNDM y blaCTX-M. Según la guía IDSA 2024, ¿cuál es el régimen dirigido de primera elección?",
                    [
                        "Ceftazidima-avibactam 2.5 g IV c/8 h administrada simultáneamente con aztreonam 2 g IV c/8 h (en infusión extendida)",
                        "Meropenem-vaborbactam en monoterapia a dosis máxima por 14 días",
                        "Piperacilina-tazobactam en infusión continua más amikacina",
                        "Tigeciclina en monoterapia a dosis estándar de 50 mg IV c/12 h",
                    ],
                    0,
                    "Las metalo-beta-lactamasas (NDM) hidrolizan carbapenémicos y no son inhibidas por vaborbactam ni avibactam; aztreonam resiste a NDM y avibactam bloquea la BLEE CTX-M acompañante.",
                ),
                preg(
                    "Una mujer de 59 años ingresa por pielonefritis aguda con bacteriemia secundaria por E. coli productora de BLEE (sensible in vitro a piperacilina-tazobactam, cefepime, ertapenem y meropenem; resistente a quinolonas y TMP-SMX). Tras 48 horas hemodinámicamente estable, ¿qué conducta respalda el ensayo MERINO y la guía IDSA 2024?",
                    [
                        "Desescalar a piperacilina-tazobactam IV porque mostró sensibilidad en el antibiograma",
                        "Mantener tratamiento dirigido con un carbapenémico (ertapenem o meropenem) y evitar piperacilina-tazobactam y cefepime",
                        "Cambiar a nitrofurantoína oral inmediatamente por ser ahorradora de carbapenémicos",
                        "Cambiar a cefepime 1 g IV c/12 h por menor riesgo de Clostridioides difficile",
                    ],
                    1,
                    "MERINO demostró mayor mortalidad con piperacilina-tazobactam en bacteriemia por BLEE; nitrofurantoína no alcanza niveles parenquimatosos ni séricos para pielonefritis/bacteriemia.",
                ),
                preg(
                    "Un paciente posoperado presenta bacteriemia por Enterobacter cloacae con antibiograma sensible a ceftriaxona, piperacilina-tazobactam, cefepime (CMI 8 mcg/mL, categoría SDD) y meropenem (CMI <=0.25 mcg/mL). ¿Cuál es el antibiótico más seguro y eficaz?",
                    [
                        "Ceftriaxona 2 g IV cada 24 horas",
                        "Cefepime 1 g IV cada 12 horas",
                        "Meropenem 1 g IV cada 8 horas (o ertapenem si estable)",
                        "Amoxicilina-clavulanato oral de inicio inmediato",
                    ],
                    2,
                    "Con CMI de cefepime en rango SDD (4–8 mcg/mL) en E. cloacae existe alto riesgo de coproducción de BLEE y falla clínica; IDSA 2024 recomienda carbapenémico en lugar de cefepime.",
                ),
                preg(
                    "En una bacteriemia por Klebsiella pneumoniae productora de carbapenemasa OXA-48-like confirmada por PCR rápida, ¿cuál de los siguientes beta-lactámicos nuevos resulta INACTIVO frente a esta enzima?",
                    [
                        "Ceftazidima-avibactam",
                        "Cefiderocol",
                        "Ceftazidima-avibactam combinado con aztreonam",
                        "Meropenem-vaborbactam",
                    ],
                    3,
                    "Vaborbactam (al igual que relebactam) inhibe carbapenemasas clase A (KPC) pero NO inhibe carbapenemasas clase D tipo OXA-48; ceftazidima-avibactam es la elección.",
                ),
                preg(
                    "Un varón de 71 años en UCI presenta neumonía asociada a ventilación mecánica por Pseudomonas aeruginosa DTR sin metalo-beta-lactamasa, sensible a ceftolozano-tazobactam (CMI 1 mcg/mL) y polimixina B. ¿Cuál es la prescripción óptima?",
                    [
                        "Ceftolozano-tazobactam 3 g IV cada 8 horas en monoterapia",
                        "Ceftolozano-tazobactam 1.5 g IV cada 8 horas más colistina y amikacina durante 14 días",
                        "Meropenem 1 g IV cada 8 horas en monoterapia a pesar de resistencia in vitro",
                        "Aztreonam 1 g IV cada 8 horas más vancomicina",
                    ],
                    0,
                    "Para NAVM por P. aeruginosa DTR se requiere la dosis alta de ceftolozano-tazobactam (3 g c/8 h) en monoterapia tras confirmar susceptibilidad, evitando nefrotoxicidad innecesaria.",
                ),
                preg(
                    "Un paciente con neumonía nosocomial grave por Acinetobacter baumannii resistente a carbapenémicos (CRAB) se encuentra en un hospital con disponibilidad de todos los fármacos modernos. ¿Qué régimen recomienda como primera línea la guía IDSA 2024?",
                    [
                        "Cefiderocol en monoterapia por ser sideróforo estable",
                        "Sulbactam-durlobactam combinado con meropenem o imipenem-cilastatina",
                        "Colistina en monoterapia ajustada a depuración de creatinina",
                        "Tigeciclina 50 mg IV cada 12 horas en monoterapia",
                    ],
                    1,
                    "Sulbactam-durlobactam más carbapenémico es el régimen preferido por IDSA 2024 (ensayo ATTACK); cefiderocol en monoterapia se desaconseja en CRAB por los resultados de CREDIBLE-CR.",
                ),
                preg(
                    "Un paciente con bacteriemia por SARM secundaria a neumonía necrosante cavitada recibió daptomicina 8 mg/kg/día por error y empeora con hipoxemia y hemocultivos positivos al día 4. ¿Cuál es la causa farmacológica principal y el ajuste correcto?",
                    [
                        "La daptomicina se excreta demasiado rápido en pulmón; basta subir la dosis a 12 mg/kg/día",
                        "La daptomicina es antagonizada por el oxígeno suplementario; debe suspenderse el oxígeno",
                        "El surfactante pulmonar inactiva irreversiblemente a la daptomicina; cambiar a vancomicina (AUC/CMI 400-600) o linezolid 600 mg IV c/12 h",
                        "Se trata de resistencia intrínseca de S. aureus a lipopéptidos; iniciar cefazolina",
                    ],
                    2,
                    "Daptomicina jamás debe emplearse en infecciones pulmonares por su inactivación por surfactante; linezolid o vancomicina son las elecciones en neumonía por SARM.",
                ),
                preg(
                    "Un paciente cirrótico con colangitis desarrolla bacteriemia por Enterococcus faecium resistente a vancomicina (ERV, fenotipo VanA) con CMI de daptomicina de 4 mcg/mL (susceptible dosis-dependiente). ¿Cuál es el esquema con mejor respaldo PK/PD?",
                    [
                        "Vancomicina a dosis altas buscando valle de 20 mcg/mL",
                        "Cefepime 2 g IV cada 8 horas más metronidazol",
                        "Daptomicina 4 mg/kg/día en monoterapia",
                        "Daptomicina a dosis altas (10–12 mg/kg/día IV) combinada con ampicilina o ceftarolina (o linezolid como alternativa)",
                    ],
                    3,
                    "En bacteriemia por E. faecium ERV con CMI de daptomicina 2–4 mcg/mL (SDD), se requieren dosis de 10–12 mg/kg/día más sinergia con beta-lactámico para prevenir falla y resistencia emergente.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R3 UCI: bacteriemia por Klebsiella NDM y doble choque séptico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 64 años en día 12 de UCI tras resección intestinal y 8 días previos con meropenem por peritonitis terciaria. Presenta fiebre de 39.2 °C, TA 78/46 mmHg con norepinefrina en ascenso y procalcitonina 28 ng/mL. Los hemocultivos de ayer reportan hoy bacilos Gram negativos identificados por PCR rápida como Klebsiella pneumoniae con genes blaNDM y blaCTX-M positivos. ¿Qué esquema antimicrobiano dirigido inicias de inmediato?",
                        "opciones": [
                            {"t": "Ceftazidima-avibactam 2.5 g IV c/8 h más aztreonam 2 g IV c/8 h administrados simultáneamente en infusión extendida", "ok": True, "ir": "n2", "fb": "Elección impecable según IDSA 2024: aztreonam no es hidrolizado por NDM y avibactam neutraliza la BLEE CTX-M coproducida."},
                            {"t": "Meropenem-vaborbactam 4 g IV c/8 h en monoterapia por ser carbapenémico con inhibidor", "ok": False, "ir": "n1", "fb": "Error crítico: vaborbactam inhibe KPC (clase A) pero carece por completo de actividad frente a metalo-beta-lactamasas NDM (clase B)."},
                            {"t": "Escalar meropenem a 2 g IV c/8 h y añadir tigeciclina 50 mg IV c/12 h", "ok": False, "ir": "n1", "fb": "Inadecuado: NDM hidroliza meropenem y tigeciclina a dosis estándar tiene concentraciones séricas insuficientes para bacteriemia en choque séptico."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 48 horas el paciente mejora hemodinámicamente y se retira el catéter venoso central colonizado, pero el aspirado bronquial de control aísla Pseudomonas aeruginosa DTR (no productora de carbapenemasa, sensible a ceftolozano-tazobactam con CMI 1 mcg/mL) en un paciente que ahora tiene infiltrado pulmonar nuevo, deterioro de PaO2/FiO2 a 150 y secreciones purulentas. ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {"t": "Ignorar el aislamiento porque P. aeruginosa en UCI siempre es colonización benigna", "ok": False, "ir": "n2", "fb": "Incorrecto: existe infiltrado nuevo, empeoramiento gasométrico y secreciones purulentas compatibles con NAVM verdadera."},
                            {"t": "Iniciar ceftolozano-tazobactam a dosis de neumonía (3 g IV c/8 h en infusión extendida) y evitar añadir colistina rutinaria tras confirmar sensibilidad", "ok": True, "ir": "n3", "fb": "Correcto: en NAVM por P. aeruginosa DTR se requiere dosis de 3 g c/8 h; añadir colistina con sensibilidad confirmada aumenta nefrotoxicidad sin mejorar supervivencia."},
                            {"t": "Iniciar ceftolozano-tazobactam 1.5 g IV c/8 h más gentamicina y colistina por 14 días", "ok": False, "ir": "n2", "fb": "Subdosificación pulmonar (requiere 3 g c/8 h en NAVM) y nefrotoxicidad excesiva e injustificada por triple terapia."},
                        ],
                    },
                    "n3": {
                        "texto": "Dos semanas después, en piso de Medicina Interna tras egreso de UCI, el paciente desarrolla fiebre y en dos sets de hemocultivos crece SARM (CMI vancomicina 1 mcg/mL) con un absceso perirrectal drenable y sin compromiso pulmonar. ¿Cuál es el paquete integral correcto?",
                        "opciones": [
                            {"t": "Dar 7 días de vancomicina sin repetir hemocultivos si la fiebre cede en 24 horas", "ok": False, "ir": "n3", "fb": "Peligroso: la bacteriemia por SARM exige mínimo 14 días desde el primer hemocultivo negativo y verificación de aclaramiento y ecocardiograma."},
                            {"t": "Iniciar linezolid oral ambulatorio y omitir drenaje del absceso para evitar cirugía", "ok": False, "ir": "n3", "fb": "El control de foco (drenaje del absceso) es innegociable en bacteriemia por SARM, y linezolid no es primera línea en bacteriemia."},
                            {"t": "Drenar el absceso, iniciar vancomicina guiada por AUC/CMI 400–600 (o daptomicina 8–10 mg/kg/d), tomar hemocultivos de control c/48 h y realizar ecocardiograma", "ok": True, "ir": "fin", "fb": "Paquete completo de calidad en bacteriemia por SARM que reduce significativamente mortalidad y recaídas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con nivel R3 experto. Aplicaste terapia guiada por enzima en Klebsiella NDM, dosificación pulmonar optimizada en P. aeruginosa DTR y el paquete integral de control de foco y AUC/CMI en bacteriemia por SARM.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 2: Infecciones en el huésped inmunocomprometido no VIH
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b2-inmunocomprometido-no-vih",
            "numero": 2,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Infecciones en el huésped inmunocomprometido no VIH",
            "subtitulo": "Receptores de trasplante de órgano sólido y médula ósea, usuarios de biológicos y quimioterapia intensiva",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Línea temporal de infecciones en TOS y TPH, mapa de riesgo infeccioso de biológicos/JAKi y manejo de neutropenia febril de alto riesgo",
            "preguntaInicial": "Una mujer de 48 años con trasplante renal hace 4 meses (donador CMV positivo, receptora CMV negativa, que suspendió profilaxis con valganciclovir hace 3 semanas por leucopenia) acude con fiebre de 38.4 °C, diarrea líquida, pancitopenia y transaminasas elevadas: ¿qué oportunistas lideran tu diferencial, cómo distingues infección de enfermedad invasiva por CMV y qué decisiones diagnósticas y terapéuticas tomas hoy?",
            "resumen": {
                "intro": "Los pacientes inmunocomprometidos sin VIH aumentan continuamente gracias a los trasplantes de órgano sólido (TOS), el trasplante de progenitores hematopoyéticos (TPH), la quimioterapia intensiva y los anticuerpos monoclonales o moléculas pequeñas. Su respuesta inflamatoria atenuada favorece presentaciones atípicas y progresión fulminante donde coexisten oportunistas y patógenos MDR. Dominar el 'estado neto de inmunosupresión', el cronograma postrasplante y el riesgo de cada biológico es esencial para el R3.",
                "secciones": [
                    {
                        "titulo": "1. Estado neto de inmunosupresión y correlación entre defecto inmune y patógenos",
                        "rotulos": [
                            "Concepto de estado neto y exposiciones epidemiológicas",
                            "Neutropenia y ruptura de barreras mucosas",
                            "Disfunción de inmunidad celular mediada por linfocitos T",
                            "Inmunidad humoral, complemento y esplenectomía",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-inmunocomprometido",
                            "Relación entre tipo de defecto inmune, cronograma de trasplante y riesgos infecciosos de terapias dirigidas.",
                        ),
                        "puntos": [
                            "El riesgo de infección en el huésped inmunocomprometido no VIH depende de dos variables interactivas: el 'estado neto de inmunosupresión' (tipo, dosis, duración y secuencia de inmunosupresores, integridad de barreras cutaneomucosas, desnutrición, comorbilidades metabólicas, catéteres y virus inmunomoduladores como CMV o VEB) y las exposiciones epidemiológicas pasadas y recientes (tuberculosis latente, histoplasmosis, coccidioidomicosis, Chagas, Strongyloides, agua, suelo y contactos hospitalarios).",
                            "La neutropenia profunda (recuento absoluto de neutrófilos <500/µL, especialmente <100/µL por >7 días) combinada con mucositis por quimioterapia predispone inicialmente a bacteriemias por Gram negativos entéricos, Pseudomonas aeruginosa y estreptococos del grupo viridans, y en fase prolongada a candidemia invasiva y mohos angioinvasivos (Aspergillus spp., Mucorales y Fusarium). Debido a la escasez de granulocitos, la fiebre suele ser el único signo de infección grave, sin pus ni consolidación radiográfica florida.",
                            "El deterioro de la inmunidad celular mediada por linfocitos T y macrófagos (por inhibidores de calcineurina, antimetabolitos, esteroides crónicos, fludarabina, timoglobulina o terapia antirrechazo) abre la puerta a patógenos intracelulares y oportunistas clásicos: Pneumocystis jirovecii, Mycobacterium tuberculosis, micobacterias no tuberculosas, Nocardia spp., Listeria monocytogenes, Cryptococcus neoformans, Toxoplasma gondii, micosis endémicas dimórficas y reactivación de herpesvirus (CMV, VZV, HSV, VEB).",
                            "Los defectos de inmunidad humoral (mieloma múltiple, leucemia linfocítica crónica, terapias anti-CD20, hipogammaglobulinemia), la asplenia anatómica o funcional y los inhibidores del complemento terminal (eculizumab, ravulizumab) comprometen opsonización y lisis bacteriana, generando sepsis fulminante por bacterias encapsuladas (Streptococcus pneumoniae, Neisseria meningitidis y Haemophilus influenzae), sepsis grave por Capnocytophaga canimorsus tras mordedura de perro, babesiosis grave y meningitis crónica por enterovirus.",
                        ],
                    },
                    {
                        "titulo": "2. Cronograma infeccioso en el receptor de trasplante de órgano sólido (TOS)",
                        "rotulos": [
                            "Primer mes (<30 días): nosocomiales y derivadas del donante",
                            "Meses 1 a 6: ventana máxima de patógenos oportunistas",
                            "Más allá de 6 meses: infecciones comunitarias y rechazos",
                            "Reinicio del reloj inmunológico tras terapia antirrechazo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-inmunocomprometido-trasplante",
                            "Línea temporal de riesgo infeccioso en receptores de trasplante de órgano sólido y trasplante de progenitores hematopoyéticos.",
                        ),
                        "puntos": [
                            "Durante el primer mes posterior a un TOS (riñón, hígado, corazón o pulmón), el efecto acumulado de la inmunosupresión aún no alcanza su pico; predominan complicaciones técnicas quirúrgicas (colecciones, fugas biliares o urinarias, dehiscencia anastomótica), infecciones asociadas a cuidados de la salud (bacteriemias por catéter, NAVM, IVU por sonda, Clostridioides difficile), bacterias MDR nosocomiales, reactivación temprana de HSV sin profilaxis e infecciones transmitidas por el donante (VHB, VHC, VIH, T. cruzi, Strongyloides o bacterias MDR).",
                            "Entre los meses 1 y 6 postrasplante (o hasta el mes 12 según la duración de la profilaxis), la inmunosupresión celular alcanza su intensidad máxima y lideran los patógenos oportunistas: citomegalovirus (CMV), Pneumocystis jirovecii, Aspergillus spp., Nocardia spp., Toxoplasma gondii (crítico en corazón D+/R-), reactivación de tuberculosis, poliomavirus BK en riñón y virus de Epstein-Barr asociado a trastorno linfoproliferativo (PTLD). La profilaxis universal con valganciclovir y TMP-SMX desplaza muchas presentaciones a los meses posteriores a su suspensión.",
                            "Después de 6 a 12 meses, los receptores con injerto estable y dosis bajas de mantenimiento presentan principalmente infecciones adquiridas en la comunidad (neumonía bacteriana, influenza, SARS-CoV-2, IVU en trasplante renal), conservando riesgo de reactivación de VZV, criptococosis, nocardiosis tardía y hongos endémicos. El 10–15 % con mala función del injerto o infecciones virales crónicas mantiene riesgo oportunista indefinido.",
                            "Una regla indispensable en la guardia de Medicina Interna es que todo rechazo agudo tratado con pulsos de metilprednisolona, timoglobulina (ATG) o rituximab 'reinicia el reloj inmunológico' del paciente: aun tras varios años de trasplante, durante los siguientes 3 a 6 meses regresa al periodo de máximo riesgo oportunista y debe reinstaurarse profilaxis contra CMV y Pneumocystis jirovecii.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un receptor renal de 4 años recibió hace 6 semanas timoglobulina y bolos de metilprednisolona por rechazo agudo; ingresa con fiebre, tos seca, hipoxemia, infiltrados en vidrio deslustrado y LDH elevada. ¿Por qué no descartar P. jirovecii pese a los 4 años postrasplante?",
                            "respuesta": "El tratamiento antirrechazo con timoglobulina y esteroides a dosis altas 'reinicia el reloj inmunológico', recreando la inmunosupresión celular profunda de los meses 1–6 y haciendo muy probable P. jirovecii (además de CMV y Nocardia).",
                        },
                    },
                    {
                        "titulo": "3. Manejo dirigido de CMV, poliomavirus BK, VEB y profilaxis en TOS",
                        "rotulos": [
                            "Estratificación serológica D/R y estrategias preventivas en CMV",
                            "Infección frente a enfermedad invasiva por CMV y tratamiento",
                            "CMV refractario/resistente y papel de maribavir",
                            "Poliomavirus BK y trastorno linfoproliferativo por VEB",
                        ],
                        "puntos": [
                            "CMV tiene máximo impacto directo e indirecto (rechazo, pérdida del injerto, superinfecciones) en TOS; el riesgo es máximo en D+/R-, intermedio en R+ y bajo en D-/R-. El Cuarto Consenso Internacional (2025) valida dos estrategias preventivas: profilaxis universal con valganciclovir (3–6 meses en riñón/hígado, hasta 12 en pulmón) o terapia anticipada (pre-emptive) con PCR semanal e inicio antiviral al superar el umbral.",
                            "Distingue 'infección por CMV' (viremia asintomática) de 'enfermedad por CMV': síndrome viral (fiebre, citopenias, transaminitis con viremia) o enfermedad invasiva de órgano (colitis, esofagitis, neumonitis, hepatitis, retinitis). En colitis por CMV la PCR sanguínea puede ser negativa y exige biopsia con inmunohistoquímica. Se trata con ganciclovir IV (5 mg/kg c/12 h en formas graves) o valganciclovir oral (900 mg c/12 h en leves-moderadas), reduciendo inmunosupresión hasta lograr dos PCR negativas consecutivas.",
                            "El CMV refractario/resistente se sospecha si la carga viral no cae >1 log10 tras >=2 semanas de terapia óptima; exige genotipificación de UL97 (resistencia a ganciclovir) y UL54 (resistencia cruzada con foscarnet/cidofovir). Sin compromiso del SNC ni retina, maribavir oral (inhibidor de UL97 con mucha menor toxicidad renal y medular) es la elección; si hay retinitis o encefalitis (donde maribavir no penetra bien), se indica foscarnet IV.",
                            "En trasplante renal, el poliomavirus BK produce viremia y nefropatía tubulointersticial (células 'decoy' en orina) con riesgo de pérdida del injerto; sin antiviral eficaz, el manejo es tamizaje con PCR plasmática y reducción escalonada de la inmunosupresión. Por su parte, el VEB (riesgo máximo D+/R-) causa PTLD, manejado reduciendo inmunosupresión, rituximab en formas CD20+ y quimioterapia en enfermedad monomórfica o refractaria.",
                        ],
                    },
                    {
                        "titulo": "4. Trasplante de progenitores hematopoyéticos (TPH): fases y complicaciones",
                        "rotulos": [
                            "Diferencias entre TPH autólogo y alogénico",
                            "Fase pre-injerto (<30 días): neutropenia y mucositis",
                            "Fase pos-injerto temprana (días 30–100): EICH y letermovir",
                            "Fase pos-injerto tardía (>100 días): EICH crónica e inmunización",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-inmunocomprometido",
                            "Fases del trasplante de progenitores hematopoyéticos y protocolos de profilaxis antiviral, antifúngica y antimicrobiana.",
                        ),
                        "puntos": [
                            "El riesgo infeccioso difiere marcadamente entre el TPH autólogo (empleado en mieloma múltiple y linfomas, con recuperación hematopoyética rápida y sin enfermedad injerto contra huésped, concentrando el riesgo en la fase pre-injerto) y el TPH alogénico (leucemias agudas y síndromes mielodisplásicos), donde la inmunosupresión prolongada para prevenir o tratar la EICH induce un déficit profundo y duradero de inmunidad celular y humoral.",
                            "En la fase pre-injerto (días 0 a 30, hasta lograr RAN >500/µL sostenido), confluyen neutropenia profunda, mucositis grave por el condicionamiento y catéter venoso central de larga permanencia. Dominan bacteriemias por Gram negativos (incluyendo P. aeruginosa y cepas MDR) y estreptococos viridans (riesgo de choque tóxico/SDRA tras citarabina a dosis altas), candidemia (profilaxis con fluconazol o micafungina), aspergilosis invasiva en neutropenia prolongada y reactivación de HSV (profilaxis con aciclovir/valaciclovir).",
                            "En la fase pos-injerto temprana (días 30 a 100), el déficit de linfocitos T y la EICH aguda tratada con esteroides sistémicos elevan el riesgo de CMV, aspergilosis invasiva (profilaxis con posaconazol o voriconazol en EICH grado II–IV), infección diseminada por adenovirus, encefalitis límbica por HHV-6, cistitis hemorrágica tardía por poliomavirus BK y neumonía por P. jirovecii. La profilaxis con letermovir (inhibidor de terminasa viral sin mielotoxicidad) durante 100–200 días en receptores alogénicos CMV R+ ha reducido drásticamente reactivación y mortalidad.",
                            "En la fase pos-injerto tardía (>100 días), quienes desarrollan EICH crónica sufren asplenia funcional e hipogammaglobulinemia persistentes, manteniéndose vulnerables a sepsis fulminante por S. pneumoniae y H. influenzae, reactivación de VZV (profilaxis con aciclovir >=1 año), PJP y hongos filamentosos. Todos los receptores de TPH pierden su memoria vacunal previa y requieren revacunación completa (evitando vacunas vivas atenuadas mientras exista inmunosupresión o EICH activa).",
                        ],
                    },
                    {
                        "titulo": "5. Riesgos infecciosos específicos de biológicos, inhibidores JAK y tamizaje previo",
                        "rotulos": [
                            "Anti-TNF-alfa: tuberculosis y micosis endémicas",
                            "Anti-CD20 (rituximab): reactivación de VHB y LMP",
                            "Inhibidores JAK, anti-C5 y anticuerpos específicos",
                            "Protocolo obligatorio de tamizaje antes de inmunosupresión",
                        ],
                        "puntos": [
                            "Los inhibidores del TNF-alfa (infliximab, adalimumab, certolizumab, golimumab y, en menor grado, etanercept) desestabilizan la integridad del granuloma, multiplicando la reactivación de tuberculosis (con alta frecuencia extrapulmonar y miliar), histoplasmosis, coccidioidomicosis (relevante en el norte de México), listeriosis, legionelosis y nocardiosis. Todo candidato exige tamizaje de TB latente (IGRA o PPD más radiografía de tórax) e inicio de terapia preventiva 3–4 semanas antes del biológico si resulta positivo.",
                            "Los anticuerpos monoclonales anti-CD20 (rituximab, ocrelizumab, obinutuzumab) causan depleción profunda de linfocitos B (>6–12 meses) y representan el mayor riesgo farmacológico de reactivación fulminante de VHB, incluso en pacientes HBsAg negativo con anti-HBc total positivo (infección resuelta), quienes DEBEN recibir profilaxis obligatoria con entecavir o tenofovir durante el tratamiento y hasta 12–18 meses tras la última dosis. También predisponen a hipogammaglobulinemia, infecciones sinopulmonares, COVID-19 persistente y LMP por virus JC.",
                            "Otras terapias dirigidas conllevan perfiles precisos: los inhibidores de cinasas JAK (tofacitinib, baricitinib, upadacitinib) incrementan el herpes zóster multidermatomal o diseminado (indicando vacuna recombinante RZV) y la tuberculosis; los inhibidores de complemento C5 (eculizumab, ravulizumab) multiplican >1,000 veces la sepsis meningocócica (vacunas MenACWY/MenB más profilaxis antibiótica); natalizumab aumenta el riesgo de LMP; alemtuzumab (anti-CD52) causa linfopenia con CMV, PJP y Listeria; e ibrutinib (inhibidor de BTK) se asocia a aspergilosis invasiva (incluyendo SNC) y PJP.",
                            "Antes de iniciar cualquier biológico, inhibidor JAK o quimioterapia inmunosupresora de moderado-alto riesgo aplica una lista obligatoria: panel serológico completo de VHB (HBsAg, anti-HBc total y anti-HBs), VHC y VIH, tamizaje de tuberculosis latente (IGRA preferido en vacunados con BCG) con radiografía de tórax, serología de Strongyloides stercoralis (o ivermectina empírica si procede de zona tropical/subtropical), verificación de inmunidad a sarampión/varicela y actualización de vacunas inactivadas (neumococo conjugada, influenza, RZV y VHB).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 54 años con linfoma folicular iniciará R-CHOP (con rituximab). Su panel muestra HBsAg negativo, anti-HBc total positivo, anti-HBs positivo (85 mUI/mL) y ADN-VHB indetectable. ¿Puede recibir rituximab sin profilaxis antiviral por tener anti-HBs positivo?",
                            "respuesta": "NO. Rituximab confiere riesgo >10 % de reactivación fulminante de VHB incluso en HBsAg-/anti-HBc+ con anti-HBs previo (depleta linfocitos B productores de anticuerpos). Requiere profilaxis obligatoria con entecavir o tenofovir hasta 12–18 meses tras la última dosis.",
                        },
                    },
                    {
                        "titulo": "6. Quimioterapia intensiva, neutropenia prolongada, tiflitis y esteroides crónicos",
                        "rotulos": [
                            "Manejo de la fiebre persistente en neutropenia de alto riesgo",
                            "Enterocolitis neutropénica (tiflitis) y ectima gangrenoso",
                            "Profilaxis de PJP en usuarios crónicos de esteroides",
                            "Prevención del síndrome de hiperinfección por Strongyloides",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-inmunocomprometido-trasplante",
                            "Abordaje diagnóstico-terapéutico de la neutropenia febril persistente, tiflitis, profilaxis de PJP y tamizaje de Strongyloides.",
                        ),
                        "puntos": [
                            "En quimioterapia intensiva (LMA, linfomas) con neutropenia prolongada (>7 días con RAN <100/µL), la fiebre persistente tras 4–7 días de antibióticos antipseudomónicos obliga a sospechar micosis invasiva (aspergilosis, mucormicosis o candidiasis hepatoesplénica). Requiere TCAR torácica (signo del halo o halo inverso), galactomanano sérico/LBA y antifúngico empírico (caspofungina o anfotericina B liposomal) o guiado (voriconazol o isavuconazol).",
                            "Dos urgencias en neutropenia son tiflitis y ectima gangrenoso. La tiflitis cursa con fiebre, dolor en fosa iliaca derecha y pared cecal >4 mm en TC; se maneja con reposo intestinal, hidratación y cobertura antipseudomónica-anaerobia (pip-tazo, meropenem o cefepime más metronidazol), reservando cirugía para perforación, hemorragia o necrosis. El ectima gangrenoso (úlcera con escara negra central) sugiere bacteriemia por P. aeruginosa (o Fusarium/Mucorales) y exige antipseudomónico inmediato más biopsia.",
                            "Con >=20 mg/día de prednisona por >=4 semanas (especialmente junto a ciclofosfamida, rituximab, temozolomida o neoplasia hematológica), la neumonía por P. jirovecii —más aguda y letal (30–50 %) que en VIH— justifica profilaxis con TMP-SMX (1 tableta doble fuerza 3 veces/semana o 1 sencilla diaria; alternativas: atovacuona, dapsona previo G6PD o pentamidina inhalada).",
                            "En México vigila siempre el síndrome de hiperinfección por Strongyloides stercoralis, gatillado por esteroides (incluso breves) o HTLV-1: la migración larvaria arrastra Gram negativos entéricos generando choque séptico o meningitis (E. coli, K. pneumoniae) y hemorragia alveolar con mortalidad >60 %. Antes de esteroides crónicos, trasplante o quimioterapia en pacientes de zonas tropicales/rurales, solicita serología o administra ivermectina empírica (200 mcg/kg/día por 2 días).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Mapa rápido de riesgos infecciosos y profilaxis en inmunocomprometidos no VIH",
                    "columnas": ["Escenario / Fármaco", "Patógenos clave de mayor riesgo", "Tamizaje obligatorio previo", "Profilaxis / Manejo dirigido"],
                    "filas": [
                        ["TOS meses 1–6 (o tras rechazo)", "CMV, PJP, Aspergillus, Nocardia, BK, VEB", "Serologías D/R (CMV, VEB, Toxo, VHB/C, VIH, Chagas)", "Valganciclovir (o pre-emptive) + TMP-SMX"],
                        ["TPH alogénico (CMV R+)", "BGN/S. viridans (<30 d), CMV, Aspergillus, EICH", "Panel viral completo, IGRA, Strongyloides", "Letermovir 100-200 d + posaconazol en EICH + aciclovir"],
                        ["Anti-TNF-alfa (infliximab/adalimumab)", "Tuberculosis extrapulmonar, histoplasmosis, Listeria", "IGRA/PPD + Rx tórax, panel VHB", "Terapia de TB latente 3-4 sem antes del biológico"],
                        ["Anti-CD20 (rituximab/ocrelizumab)", "Reactivación grave VHB (aun HBsAg-/anti-HBc+), LMP", "HBsAg, anti-HBc total, anti-HBs, IgG basal", "Entecavir o tenofovir hasta 12-18 m posúltima dosis"],
                        ["Inhibidores JAK / Anti-C5 (eculizumab)", "JAK: Herpes zóster, TB / Anti-C5: Meningococo", "IGRA, VHB (JAK); vacunas MenACWY/MenB (C5)", "Vacuna recombinante RZV (JAK); penicilina (C5)"],
                        ["Prednisona >=20 mg/d >=4 sem", "P. jirovecii, hiperinfección por Strongyloides", "Serología Strongyloides si riesgo epidemiológico", "TMP-SMX profiláctico + ivermectina empírica si riesgo"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar rituximab u otro anti-CD20 en un paciente HBsAg negativo con anti-HBc total positivo sin profilaxis antiviral (entecavir/tenofovir), por riesgo de hepatitis fulminante por reactivación de VHB.",
                    "Descartar colitis por CMV únicamente porque la carga viral (PCR) de CMV en sangre periférica resultó negativa o muy baja: la enfermedad gastrointestinal localizada exige biopsia con inmunohistoquímica.",
                    "Administrar corticosteroides a dosis altas en un paciente procedente de zona endémica con eosinofilia no estudiada sin descartar ni tratar Strongyloides stercoralis, precipitando hiperinfección mortal con sepsis por Gram negativos.",
                    "Omitir el reinicio de profilaxis contra CMV y Pneumocystis jirovecii tras tratar un rechazo agudo tardío de trasplante con timoglobulina o pulsos de metilprednisolona.",
                ],
                "perlas": [
                    "En TOS, tratar un rechazo agudo con timoglobulina o pulsos de esteroides 'reinicia el reloj inmunológico' y reinstaura el riesgo oportunista máximo.",
                    "La neumonía por P. jirovecii en no VIH es más aguda, tiene menor carga fúngica (requiere PCR en LBA) y mayor mortalidad (30–50 %) que en VIH.",
                    "En CMV refractario/resistente sin compromiso ocular ni SNC, maribavir oral supera a foscarnet con menor nefrotoxicidad y mielotoxicidad.",
                    "Letermovir profiláctico durante 100–200 días en TPH alogénico CMV R+ previene reactivación sin la neutropenia limitante de valganciclovir.",
                    "Sepsis o meningitis por Gram negativos entéricos con infiltrados pulmonares bajo esteroides obliga a sospechar hiperinfección por Strongyloides.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección del bloque abordaremos un terreno donde el internista R3 marca la diferencia entre la vida y la muerte: las infecciones en el huésped inmunocomprometido sin VIH. Aprenderás a traducir cada fármaco inmunosupresor y cada etapa de un trasplante en una lista precisa de patógenos esperables.",
                "puentes": [
                    "Iniciemos analizando el concepto de estado neto de inmunosupresión y qué patógenos emergen según el brazo inmune comprometido.",
                    "Revisemos ahora el cronograma clásico del trasplante de órgano sólido y por qué el tratamiento del rechazo reinicia el reloj de riesgo.",
                    "Profundicemos en el manejo contemporáneo de citomegalovirus, CMV resistente con maribavir, poliomavirus BK y virus de Epstein-Barr.",
                    "Pasemos al trasplante de progenitores hematopoyéticos, sus tres fases críticas y el impacto de letermovir y la enfermedad injerto contra huésped.",
                    "Examinemos el mapa de riesgos de los biológicos modernos —anti-TNF, anti-CD20, inhibidores JAK y anti-C5— junto con el tamizaje obligatorio previo.",
                    "Cerremos con las urgencias de la quimioterapia intensiva, la tiflitis, la profilaxis de PJP por esteroides y la hiperinfección por Strongyloides.",
                ],
                "cierre": "Cuando atiendas a un paciente trasplantado o bajo biológicos, nunca te fíes de una exploración poco florida: calcula su estado neto de inmunosupresión, ubica su momento en la línea temporal y actúa con diagnóstico invasivo y profilaxis oportuna.",
            },
            "guias": [
                {"nombre": "Kotton CN et al. — The Fourth International Consensus Guidelines on the Management of Cytomegalovirus in Solid Organ Transplantation (Transplantation)", "anio": 2025, "url": "https://pubmed.ncbi.nlm.nih.gov/40195559/"},
                {"nombre": "Fishman JA — Infection in Organ Transplantation (Am J Transplant / AST Infectious Diseases Community of Practice)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28117944/"},
                {"nombre": "Fernández-Ruiz M et al. — ESCMID Study Group for Infections in Compromised Hosts (ESGICH) Consensus Document on the Safety of Targeted and Biological Therapies (Clin Microbiol Infect)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29447987/"},
                {"nombre": "Taplitz RA et al. — Antimicrobial Prophylaxis and Management of Fever and Neutropenia in Adults Treated for Malignancy: ASCO/IDSA Guideline Update (J Clin Oncol)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29461916/"},
            ],
            "tarjetas": [
                card("¿Qué patógenos oportunistas caracterizan el periodo de 1 a 6 meses posterior a un trasplante de órgano sólido (TOS)?", "Citomegalovirus (CMV), Pneumocystis jirovecii, Aspergillus spp., Nocardia spp., Toxoplasma gondii, reactivación de tuberculosis, poliomavirus BK y VEB (PTLD)."),
                card("¿Qué efecto tiene el tratamiento de un rechazo agudo tardío con timoglobulina o pulsos de metilprednisolona sobre el calendario infeccioso en TOS?", "Reinicia el reloj inmunológico, devolviendo al receptor al perfil de máximo riesgo oportunista (meses 1–6) y exigiendo reinstaurar profilaxis de CMV y PJP."),
                card("¿Qué combinación serológica donador/receptor confiere el mayor riesgo de enfermedad por CMV en TOS y qué estrategias preventivas existen?", "Donador positivo / Receptor negativo (D+/R-); las estrategias son profilaxis universal con valganciclovir o terapia anticipada (pre-emptive) con monitoreo semanal de carga viral por PCR."),
                card("¿Por qué una PCR plasmática negativa de CMV no excluye colitis por CMV en un receptor de trasplante?", "La enfermedad gastrointestinal invasiva por CMV puede cursar compartimentalizada con viremia indetectable o baja; el diagnóstico definitivo requiere biopsia endoscópica con inmunohistoquímica."),
                card("¿Qué antiviral oral es primera elección en CMV refractario/resistente (mutaciones UL97/UL54) sin afección retiniana ni del SNC?", "Maribavir (inhibidor de la cinasa UL97), que logra mayor aclaramiento viral que foscarnet con mucha menor nefrotoxicidad y mielotoxicidad; no usar en retinitis o encefalitis por baja penetración."),
                card("¿Cuál es la piedra angular del tratamiento de la nefropatía por poliomavirus BK en el receptor de trasplante renal?", "La detección temprana por PCR plasmática y la reducción escalonada de la inmunosupresión (no existe un antiviral específico de eficacia demostrada)."),
                card("¿Qué ventaja clínica fundamental ofrece letermovir frente a valganciclovir como profilaxis de CMV en TPH alogénico R+?", "Inhibe el complejo terminasa viral de CMV sin producir mielotoxicidad ni retraso del injerto, reduciendo la reactivación clínica y mortalidad durante los primeros 100–200 días."),
                card("¿Qué profilaxis antiviral obligatoria debe indicarse antes de iniciar rituximab en un paciente HBsAg negativo con anti-HBc total positivo?", "Entecavir o tenofovir antes de iniciar el anti-CD20 y mantenidos durante 12 a 18 meses después de la última dosis, independientemente del título de anti-HBs."),
                card("¿Qué infecciones específicas aumentan marcadamente con inhibidores de cinasas JAK (tofacitinib/baricitinib) y con inhibidores de complemento C5 (eculizumab)?", "Inhibidores JAK: herpes zóster multidermatomal/diseminado y tuberculosis; anti-C5 (eculizumab/ravulizumab): enfermedad meningocócica invasiva fulminante."),
                card("¿Qué hallazgos clínicos y tomográficos definen la enterocolitis neutropénica (tiflitis) y cuál es su manejo inicial?", "Fiebre, dolor en fosa iliaca derecha y engrosamiento mural cecal >4 mm en paciente neutropénico; manejo conservador inicial con reposo intestinal y cobertura antipseudomónica + anaerobia."),
                card("¿A partir de qué dosis y duración de prednisona está recomendada la profilaxis contra Pneumocystis jirovecii en pacientes no VIH?", "Equivalente a >=20 mg/día de prednisona durante >=4 semanas, especialmente cuando coexiste con otro inmunosupresor o neoplasia hematológica (TMP-SMX es primera línea)."),
                card("¿Qué tríada clínica orienta hacia síndrome de hiperinfección por Strongyloides stercoralis en un paciente que recibe esteroides y cómo se previene?", "Sepsis o meningitis por bacilos Gram negativos entéricos + infiltrados pulmonares/hemorragia alveolar + uso de esteroides; se previene con serología previa o ivermectina empírica (200 mcg/kg/d x 2 días)."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 51 años con trasplante renal hace 5 meses (D+/R- para CMV, que completó 3 meses de profilaxis con valganciclovir) consulta por diarrea acuosa con sangre, fiebre de 38.2 °C y dolor abdominal de 10 días. La carga viral de CMV en sangre periférica es indetectable. ¿Cuál es el paso diagnóstico más adecuado?",
                    [
                        "Descartar enfermedad por CMV por completo porque la PCR plasmática tiene sensibilidad de 100 % en colitis",
                        "Realizar colonoscopia con toma de biopsias e inmunohistoquímica para CMV, además de descartar C. difficile y coprocultivo",
                        "Iniciar inmediatamente foscarnet IV empírico por probable resistencia UL54",
                        "Suspender por completo todos los inmunosupresores de forma abrupta sin estudios adicionales",
                    ],
                    1,
                    "La colitis por CMV frecuentemente se presenta con viremia baja o indetectable; el estándar diagnóstico es la biopsia endoscópica con inmunohistoquímica o inclusiones citomegálicas.",
                ),
                preg(
                    "Una mujer de 46 años con trasplante cardiaco hace 6 meses desarrolla enfermedad por CMV que no responde tras 21 días de ganciclovir IV a dosis plenas, con carga viral en ascenso y mutación documentada en el gen UL97. No tiene retinitis ni síntomas neurológicos. ¿Cuál es la mejor opción terapéutica?",
                    [
                        "Duplicar la dosis de valganciclovir oral por 14 días adicionales",
                        "Iniciar letermovir oral como tratamiento de inducción de enfermedad activa",
                        "Iniciar maribavir oral 400 mg cada 12 horas (o foscarnet IV si no está disponible)",
                        "Cambiar a aciclovir IV 10 mg/kg cada 8 horas",
                    ],
                    2,
                    "Maribavir es terapia de elección en CMV refractario/resistente sin afección ocular ni SNC por su eficacia frente a cepas UL97 mutadas y menor toxicidad que foscarnet; letermovir solo es profiláctico.",
                ),
                preg(
                    "Un paciente sometido a TPH alogénico por leucemia mieloide aguda (día +55) presenta EICH aguda gastrointestinal grado III tratada con metilprednisolona 2 mg/kg/día. ¿Qué profilaxis antifúngica está recomendada durante esta etapa de alto riesgo?",
                    [
                        "Fluconazol 400 mg/día porque cubre adecuadamente Aspergillus y Mucorales",
                        "Nistatina oral en suspensión cada 6 horas",
                        "No requiere profilaxis antifúngica porque ya pasó la fase de neutropenia pre-injerto",
                        "Posaconazol (o voriconazol) por su actividad anti-mohos frente a Aspergillus spp.",
                    ],
                    3,
                    "Durante la EICH aguda grado II–IV tratada con esteroides a dosis altas existe muy alto riesgo de aspergilosis invasiva; fluconazol carece de actividad frente a mohos y posaconazol es primera elección.",
                ),
                preg(
                    "Un varón de 60 años con artritis reumatoide refractaria iniciará infliximab (anti-TNF-alfa). Vive en Chihuahua, tiene cicatriz de BCG y su IGRA (QuantiFERON) resulta positivo con radiografía de tórax normal y sin síntomas respiratorios. ¿Cuál es la conducta correcta?",
                    [
                        "Iniciar tratamiento para tuberculosis latente (ej. rifampicina 4 m o isoniazida-rifapentina 3 m) y diferir el inicio de infliximab al menos 3–4 semanas",
                        "Ignorar el IGRA positivo porque fue causado por la vacuna BCG de la infancia",
                        "Iniciar infliximab hoy mismo y repetir radiografía de tórax en un año",
                        "Administrar esquema completo antituberculoso de 4 fármacos durante 9 meses",
                    ],
                    0,
                    "Los ensayos IGRA no tienen reacción cruzada con la vacuna BCG; ante TB latente positiva debe iniciarse terapia preventiva 3–4 semanas antes del anti-TNF para evitar reactivación miliar.",
                ),
                preg(
                    "Un paciente de 39 años con hemoglobinuria paroxística nocturna iniciará ravulizumab (anticuerpo monoclonal anti-C5). ¿Contra qué patógeno presenta un riesgo extraordinariamente elevado que obliga a vacunación específica y profilaxis?",
                    [
                        "Listeria monocytogenes",
                        "Neisseria meningitidis (serogrupos A, C, W, Y y B)",
                        "Pneumocystis jirovecii",
                        "Mycobacterium avium complex",
                    ],
                    1,
                    "El bloqueo del complemento terminal C5 impide la formación del complejo de ataque a membrana, multiplicando por >1,000 veces el riesgo de enfermedad meningocócica invasiva.",
                ),
                preg(
                    "Una paciente de 42 años con leucemia aguda en día 10 de quimioterapia (RAN 40/µL) presenta fiebre de 39 °C, dolor intenso en fosa iliaca derecha y diarrea. La TC abdominal muestra engrosamiento circunferencial del ciego de 8 mm sin neumoperitoneo ni absceso. ¿Cuál es el manejo inicial indicado?",
                    [
                        "Hemicolectomía derecha urgente inmediata en todos los casos antes de iniciar antibióticos",
                        "Manejo ambulatorio con ciprofloxacino oral y loperamida",
                        "Manejo conservador hospitalario: reposo intestinal, hidratación IV, piperacilina-tazobactam o meropenem y vigilancia quirúrgica estrecha",
                        "Colonoscopia diagnóstica urgente con toma de múltiples biopsias cecales",
                    ],
                    2,
                    "La tiflitis sin perforación ni necrosis transmural se trata conservadoramente con antibióticos antipseudomónicos con actividad anaerobia; la colonoscopia está contraindicada por alto riesgo de perforación.",
                ),
                preg(
                    "Un varón de 63 años originario de Veracruz con glomerulonefritis rápidamente progresiva recibe pulsos de metilprednisolona seguidos de prednisona 60 mg/día. Al día 12 desarrolla choque séptico, hemocultivos positivos para E. coli multisensible, infiltrados alveolares hemorrágicos y ausencia de eosinofilia. ¿Qué complicación parasitológica letal debes sospechar y confirmar?",
                    [
                        "Reactivación de enfermedad de Chagas cerebral",
                        "Absceso hepático amebiano roto a pericardio",
                        "Cisticercosis racemosa subaracnoidea",
                        "Síndrome de hiperinfección por Strongyloides stercoralis (buscar larvas en esputo/LBA y heces e iniciar ivermectina inmediata)",
                    ],
                    3,
                    "Los esteroides suprimen la eosinofilia y precipitan la autoinfección masiva por Strongyloides con translocación bacteriana intestinal (sepsis por E. coli/Klebsiella) y hemorragia alveolar.",
                ),
                preg(
                    "Un paciente con trasplante renal hace 8 meses con creatinina basal de 1.1 mg/dL presenta ascenso progresivo a 2.1 mg/dL sin fiebre ni hidronefrosis en el ultrasonido. La carga viral plasmática de poliomavirus BK es de 450,000 copias/mL y el sedimento urinario reporta células 'decoy'. ¿Cuál es la intervención terapéutica principal?",
                    [
                        "Reducción escalonada y supervisada de la inmunosupresión (disminuir/suspender micofenolato y ajustar tacrolimus)",
                        "Iniciar bolos de metilprednisolona 500 mg IV por 3 días por probable rechazo",
                        "Iniciar ganciclovir IV 5 mg/kg cada 12 horas durante 21 días",
                        "Administrar una dosis única de rituximab 375 mg/m2",
                    ],
                    0,
                    "En nefropatía por poliomavirus BK, aumentar esteroides empeora catastróficamente la replicación viral; el único pilar con eficacia comprobada es reducir la inmunosupresión bajo estrecha vigilancia.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta R3: fiebre, infiltrados y pancitopenia al cuarto mes de trasplante renal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 48 años con trasplante renal de donador fallecido hace 4 meses (constelación CMV D+/R-, bajo tacrolimus, micofenolato y prednisona). Suspendió su profilaxis con valganciclovir hace 3 semanas por leucopenia sin avisar al equipo de trasplante. Ingresa con fiebre de 38.5 °C, malestar general, diarrea líquida, leucocitos 1,900/µL, plaquetas 88,000/µL y ALT 165 U/L. ¿Cuál es tu sospecha diagnóstica prioritaria y estudio inicial?",
                        "opciones": [
                            {"t": "Enfermedad por CMV de inicio tardío (síndrome viral con probable afección GI): solicitar carga viral cuantitativa de CMV por PCR, coprocultivo/C. difficile e iniciar ganciclovir IV", "ok": True, "ir": "n2", "fb": "Excelente integración cronológica: D+/R- al cuarto mes tras suspender valganciclovir es el escenario clásico de enfermedad por CMV de inicio tardío."},
                            {"t": "Infección quirúrgica de la herida del injerto típica del cuarto mes; iniciar cefazolina y observar", "ok": False, "ir": "n1", "fb": "Las infecciones quirúrgicas predominan en el primer mes (<30 días); además cefazolina no explica pancitopenia ni hepatitis en una paciente D+/R-."},
                            {"t": "Toxicidad aislada por tacrolimus; únicamente bajar tacrolimus y enviar a domicilio sin estudios virales", "ok": False, "ir": "n1", "fb": "Peligroso: omitir el estudio y tratamiento de enfermedad por CMV en una paciente D+/R- conlleva alto riesgo de enfermedad diseminada y pérdida del injerto."},
                        ],
                    },
                    "n2": {
                        "texto": "La PCR plasmática de CMV resulta en 180,000 UI/mL y se confirma colitis por CMV en biopsia. Inicias ganciclovir IV y reduces micofenolato. A los 16 días de terapia adecuada, persiste con diarrea y fiebre, y la carga viral de CMV sube a 310,000 UI/mL; el examen oftalmológico descarta retinitis y no hay síntomas neurológicos. ¿Qué debes sospechar y solicitar?",
                        "opciones": [
                            {"t": "Cambiar a valganciclovir oral a dosis bajas porque ganciclovir IV probablemente venció", "ok": False, "ir": "n2", "fb": "Valganciclovir es el profármaco oral de ganciclovir y comparte exactamente las mismas mutaciones de resistencia."},
                            {"t": "CMV refractario/resistente: solicitar genotipificación de mutaciones UL97 y UL54 y escalar a maribavir oral (o foscarnet IV si no disponible)", "ok": True, "ir": "n3", "fb": "Correcto: el fracaso virológico tras >=2 semanas de ganciclovir exige estudiar UL97/UL54 y cambiar a maribavir (preferido sin afección ocular/SNC)."},
                            {"t": "Suspender el antiviral y administrar bolos de metilprednisolona por probable rechazo colónico", "ok": False, "ir": "n2", "fb": "Catastrófico: escalar esteroides ante replicación activa de CMV desencadena enfermedad diseminada fulminante."},
                        ],
                    },
                    "n3": {
                        "texto": "Se documenta mutación UL97, responde exitosamente a maribavir y se negativiza la carga viral. Dos meses después, la paciente requiere un curso prolongado de prednisona 30 mg/día por glomerulopatía recurrente y además planean administrar rituximab; revisando su expediente encuentras HBsAg negativo, anti-HBc total positivo y anti-HBs 40 mUI/mL. ¿Qué dos profilaxis son obligatorias antes de continuar?",
                        "opciones": [
                            {"t": "Ninguna profilaxis porque anti-HBs es positivo y ya superó el sexto mes postrasplante", "ok": False, "ir": "n3", "fb": "Doble error grave: rituximab reactiva VHB aun con anti-HBs positivo, y prednisona >=20 mg/d >=4 sem + rituximab confieren alto riesgo de PJP."},
                            {"t": "Solo aciclovir oral durante 10 días y seguimiento con PFH trimestrales", "ok": False, "ir": "n3", "fb": "Insuficiente: aciclovir no protege contra reactivación de VHB ni contra neumonía por P. jirovecii."},
                            {"t": "Iniciar profilaxis antiviral para VHB (entecavir o tenofovir hasta 12–18 meses pos-rituximab) y asegurar profilaxis contra P. jirovecii con TMP-SMX", "ok": True, "ir": "fin", "fb": "Conducta preventiva impecable que evita hepatitis fulminante por reactivación de VHB y neumocistosis grave."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con rigor de especialidad. Reconociste enfermedad por CMV tardía en D+/R-, resolviste resistencia UL97 con maribavir y blindaste a la paciente frente a reactivación de VHB por rituximab y PJP.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 3: Micosis invasivas y enfermedades tropicales/endémicas de México
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b2-micosis-tropicales-mexico",
            "numero": 3,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Micosis invasivas y enfermedades tropicales/endémicas de México",
            "subtitulo": "Candidemia, aspergilosis, mucormicosis, dengue grave, rickettsiosis, chikungunya, Zika, Chagas y brucelosis",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmos de candidemia, aspergilosis invasiva, mucormicosis y enfermedades tropicales/endémicas de México (dengue grave, rickettsiosis, arbovirus, Chagas y brucelosis)",
            "preguntaInicial": "Un varón de 34 años residente en Sonora ingresa al día 4 de fiebre de 39.5 °C, cefalea intensa, mialgias, exantema petequial incipiente en muñecas y tobillos que comienza a extenderse al tronco, plaquetas de 52,000/µL y sodio de 129 mEq/L: ¿por qué esperar el resultado de la serología puede ser fatal y cómo diferencias este cuadro de dengue grave y chikungunya?",
            "resumen": {
                "intro": "El internista en México enfrenta una doble carga infecciosa que exige precisión diagnóstica excepcional: el auge intrahospitalario de micosis invasivas de altísima letalidad —candidemia, aspergilosis angioinvasiva y mucormicosis— impulsadas por UCI, diabetes descontrolada e inmunosupresión, y un mosaico epidemiológico donde el dengue grave, la fiebre manchada por Rickettsia rickettsii, chikungunya, Zika, la enfermedad de Chagas y la brucelosis exigen decisiones oportunas sin esperar confirmaciones tardías.",
                "secciones": [
                    {
                        "titulo": "1. Candidemia y candidiasis invasiva: manejo dirigido y paquete ECMM/MSG",
                        "rotulos": [
                            "Cambio epidemiológico y emergencia de Candidozyma auris",
                            "Equinocandinas como primera línea universal",
                            "Paquete de calidad: retiro de CVC, hemocultivos y fondo de ojo",
                            "Desescalamiento oral y candidiasis intraabdominal/crónica",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-micosis-tropicales",
                            "Abordaje integrado de micosis invasivas (candidemia, aspergilosis y mucormicosis) y endémicas prioritarias en México.",
                        ),
                        "puntos": [
                            "La candidemia es causa mayor de sepsis en UCI (mortalidad 30–40 %). Más de la mitad son especies no-albicans con menor sensibilidad a azoles: Nakaseomyces glabratus (antes C. glabrata, dosis-dependiente/resistente a fluconazol), C. parapsilosis (biopelículas en CVC y nutrición parenteral), C. tropicalis, Pichia kudriavzevii (antes C. krusei, intrínsecamente resistente a fluconazol) y Candidozyma auris (antes C. auris), patógeno emergente multirresistente causante de brotes persistentes.",
                            "Las guías ECMM/ISHAM/ASM 2025 e IDSA indican equinocandinas (caspofungina, micafungina, anidulafungina o rezafungina semanal) como primera línea universal en candidemia (neutropénicos y no neutropénicos), por su actividad fungicida, acción sobre biopelículas, baja toxicidad y cobertura contra N. glabratus y C. auris. Fluconazol ya NO es empírico en pacientes graves; anfotericina B liposomal se reserva para intolerancia, resistencia, SNC o endocarditis.",
                            "La supervivencia exige cumplir el paquete EQUAL/IDSA: 1) retiro precoz del CVC; 2) hemocultivos cada 48 h hasta negativizar; 3) duración mínima de 14 días tras el PRIMER hemocultivo negativo sin siembras metastásicas; 4) fondo de ojo dilatado en todos (al salir de neutropenia si aplica) para detectar endoftalmitis (requiere azoles con penetración ocular o inyección intravítrea); y 5) ecocardiograma ante persistencia o riesgo valvular.",
                            "Desescalar a fluconazol oral (400 mg/d, u 800 mg en N. glabratus SDD) es seguro tras 5–7 días si hay estabilidad, hemocultivos negativos y sensibilidad confirmada (o voriconazol en P. kudriavzevii sensible). Candida en secreción respiratoria casi nunca indica neumonía, y la candiduria asintomática solo se trata en neutropénicos, neonatos de muy bajo peso o previo a cirugía urológica.",
                        ],
                    },
                    {
                        "titulo": "2. Aspergilosis invasiva y mucormicosis: diagnóstico diferencial y urgencia",
                        "rotulos": [
                            "Biomarcadores (galactomanano y BDG) e imagen TCAR",
                            "Terapia de primera línea y monitoreo en aspergilosis invasiva",
                            "Factores de riesgo y presentación clínica de mucormicosis",
                            "Trípode terapéutico obligatorio en mucormicosis",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-micosis-tropicales-mexico",
                            "Diferenciación radiológica, microbiológica y terapéutica entre aspergilosis angioinvasiva y mucormicosis, junto a endémicas de México.",
                        ),
                        "puntos": [
                            "Las infecciones por mohos filamentosos angioinvasivos comparten tropismo vascular con infarto tisular, pero exigen diferenciación inmediata por sus terapias opuestas. En aspergilosis pulmonar invasiva (neutropenia prolongada, TPH, esteroides, EPOC grave, influenza IAPA o COVID-19 CAPA), los criterios EORTC/MSGERC combinan TCAR (nódulos con signo del halo que evolucionan a media luna aérea) con galactomanano positivo (en suero y sensibilidad >85 % en LBA) y 1,3-beta-D-glucano (BDG). En mucormicosis, tanto galactomanano como BDG son NEGATIVOS y la TCAR sugiere el signo del halo inverso (atolón) o >=10 nódulos con derrame pleural.",
                            "El tratamiento de primera línea de la aspergilosis invasiva consiste en voriconazol (carga 6 mg/kg IV c/12 h por 2 dosis, luego 4 mg/kg c/12 h), isavuconazol o posaconazol (ECMM/IDSA). Voriconazol exige monitoreo de niveles valle (1.0–5.5 mcg/mL) por su farmacocinética no lineal, potente inhibición CYP3A4/2C19 y toxicidades (fotopsias/alucinaciones visuales, hepatotoxicidad, prolongación de QTc, periostitis y fotosensibilidad); isavuconazol muestra eficacia no inferior con menos interacciones, menor hepatotoxicidad y acortamiento del QTc.",
                            "La mucormicosis (Rhizopus, Mucor, Lichtheimia) en México presenta altísima incidencia rinoorbitocerebral en diabetes descontrolada, cetoacidosis diabética (el pH ácido libera hierro sérico libre y favorece invasión endotelial), corticosteroides o sobrecarga de hierro, mientras que la forma pulmonar predomina en neoplasias hematológicas y TPH. Alarma con sinusitis de dolor facial desproporcionado, rinorrea sanguinolenta, escara negra en paladar o cornetes, proptosis, oftalmoplejía y pérdida visual rápida.",
                            "El manejo de la mucormicosis es una emergencia médico-quirúrgica absoluta con tres pilares simultáneos: 1) desbridamiento quirúrgico radical inmediato y seriado de todo tejido necrótico (reduce la mortalidad a la mitad); 2) reversión agresiva del factor predisponente (corrección de cetoacidosis, control glucémico estricto y suspensión de esteroides); y 3) anfotericina B liposomal a dosis altas (5 mg/kg/día; escalar a 10 mg/kg/día si hay compromiso del SNC). Voriconazol y equinocandinas son totalmente inactivos; tras mejoría sostenida se consolida vía oral con isavuconazol o posaconazol.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón con diabetes tras cetoacidosis presenta dolor facial izquierdo, parálisis del VI par y escara negra en cornete medio; galactomanano y BDG son negativos y la biopsia muestra hifas anchas aseptadas en ángulo de 90°. ¿Qué antifúngico sería mortal y cuál es el manejo de elección?",
                            "respuesta": "Voriconazol o equinocandinas serían mortales por resistencia intrínseca de Mucorales. El manejo exige desbridamiento quirúrgico urgente + control metabólico estricto + anfotericina B liposomal dosis altas (5–10 mg/kg/día IV).",
                        },
                    },
                    {
                        "titulo": "3. Dengue grave en México: fases evolutivas, signos de alarma y reanimación",
                        "rotulos": [
                            "Las tres fases y el peligro de la defervescencia",
                            "Signos de alarma y criterios de dengue grave (OPS/OMS)",
                            "Reanimación protocolizada con cristaloides y errores fatales",
                            "Confirmación diagnóstica según el día de evolución",
                        ],
                        "puntos": [
                            "El dengue (DENV-1 a DENV-4, vector Aedes aegypti) es hiperendémico en México; las infecciones secundarias heterotípicas inducen amplificación dependiente de anticuerpos y fuga plasmática endotelial. Evoluciona en tres fases: febril (días 1–3: fiebre alta, dolor retroocular, mialgias, leucopenia), crítica (días 3–7, paradójicamente al caer la fiebre, con extravasación, hemoconcentración y choque durante 24–48 h) y recuperación (reabsorción hídrica con riesgo de edema pulmonar).",
                            "La OPS clasifica en sin signos de alarma (A/B1), con signos de alarma (B2) y grave (C). Los siete signos de alarma que exigen hospitalización IV son: dolor abdominal intenso continuo, vómitos persistentes, acumulación de líquidos (derrame/ascitis), sangrado mucoso, letargia/irritabilidad, hepatomegalia >2 cm y aumento del hematocrito con caída plaquetaria. Dengue grave implica choque (presión de pulso <=20 mmHg), hemorragia grave o daño orgánico (AST/ALT >=1,000 U/L, encefalopatía, miocarditis).",
                            "La reanimación vigilada con cristaloides isotónicos (SS 0.9 % o Ringer lactato) reduce mortalidad <1 %: en B2 iniciar 5–7 mL/kg/h por 1–2 h y reducir según hematocrito/uresis; en choque, bolos de 10–20 mL/kg en 15–30 min. Caída brusca del hematocrito con choque refractario indica hemorragia oculta y transfusión eritrocitaria. Están CONTRAINDICADOS AINEs, aspirina, inyecciones IM, esteroides y plaquetas profilácticas (riesgo de sobrecarga/TRALI).",
                            "La elección del método confirmatorio depende del día de fiebre: entre los días 1 y 5 (fase virémica) se solicita antígeno NS1 o RT-PCR en suero (que tipifica el serotipo); a partir del día 6 se emplea serología IgM por ELISA (con posible reactividad cruzada frente a Zika y otros flavivirus). Jamás retrases la hidratación hospitalaria por esperar el laboratorio.",
                        ],
                    },
                    {
                        "titulo": "4. Rickettsiosis en México (Fiebre Manchada de las Montañas Rocosas)",
                        "rotulos": [
                            "Epidemiología en el norte de México y vector periurbano",
                            "Evolución clínica, exantema centrípeto y tríada de laboratorio",
                            "Regla de oro: doxiciclina empírica antes del día 5",
                            "Diagnóstico confirmatorio y diferencial con leptospirosis",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-micosis-tropicales",
                            "Diferenciación rápida de síndromes febriles ictérico-hemorrágicos y exantemáticos en México: dengue, rickettsiosis, arbovirus y endémicas.",
                        ),
                        "puntos": [
                            "La fiebre manchada por Rickettsia rickettsii constituye una emergencia endémica y reemergente en el norte de México (Sonora, Baja California, Chihuahua, Coahuila, Nuevo León y Sinaloa), transmitida por la garrapata café del perro (Rhipicephalus sanguineus) en áreas urbanas y periurbanas. R. rickettsii invade células endoteliales causando vasculitis diseminada con fuga capilar, microtrombosis, necrosis digital, edema pulmonar no cardiogénico, meningoencefalitis y choque refractario.",
                            "Los primeros 2 a 4 días son inespecíficos (fiebre alta, cefalea holocraneana intensa, mialgias, vómito y dolor abdominal que remeda dengue o abdomen agudo). Entre los días 3 y 5 surge el exantema: máculas rosadas en muñecas y tobillos con afección de palmas y plantas que progresan centrípetamente hacia el tronco evolucionando a petequias y equimosis (10–15 % graves son 'spotless'). La tríada paraclínica clásica combina trombocitopenia, hiponatremia y transaminitis leve-moderada con leucocitos normales.",
                            "La regla más determinante para sobrevivir es iniciar doxiciclina empírica (100 mg IV o VO cada 12 horas) ANTES del día 5 ante sospecha clínica y epidemiológica, SIN ESPERAR la aparición del exantema ni resultados de serología o PCR. Sin tratamiento o tras el día 5 la letalidad supera 30–50 %; el inicio temprano la reduce a <5 %. Doxiciclina es primera línea incluso en niños y embarazadas graves (beta-lactámicos y sulfonamidas fallan, y las sulfas empeoran el desenlace).",
                            "La confirmación se obtiene mediante PCR de sangre total o biopsia de una lesión petequial (mayor rendimiento en fase aguda) o inmunofluorescencia indirecta (IFI) de muestras pareadas (seroconversión o aumento >=4× en IgG a las 2–4 semanas, pues la serología inicial suele ser negativa). Ante fiebre, trombocitopenia, ictericia, mialgias gemelares intensas, sufusión conjuntival y lesión renal aguda tras lluvias, considera también leptospirosis grave (enfermedad de Weil), tratable con ceftriaxona IV o penicilina G.",
                        ],
                    },
                    {
                        "titulo": "5. Chikungunya y Zika: diferenciación clínica, complicaciones y vigilancia",
                        "rotulos": [
                            "Perfil sindromático diferencial de las tres arbovirosis",
                            "Artritis crónica pos-chikungunya y cuadros atípicos",
                            "Virus Zika: síndrome congénito y Guillain-Barré",
                            "Diagnóstico molecular y manejo seguro en México",
                        ],
                        "puntos": [
                            "Dengue, chikungunya y Zika comparten el vector Aedes aegypti y co-circulan en México. Frente a la trombocitopenia y fuga plasmática del dengue, chikungunya (alfavirus) destaca por fiebre súbita >39 °C con poliartritis simétrica intensamente incapacitante de manos, muñecas y tobillos; Zika (flavivirus) suele cursar con febrícula o afebril, exantema maculopapular pruriginoso desde el día 1 y conjuntivitis bilateral no purulenta.",
                            "Entre 30 y 50 % de los adultos con chikungunya desarrollan fase subaguda (>1 mes) o crónica (>3 meses) con artritis inflamatoria persistente y tenosinovitis que imita artritis reumatoide seronegativa; ancianos y neonatos pueden sufrir miocarditis o meningoencefalitis. En fase aguda usa solo paracetamol hasta descartar dengue; después se introducen AINEs, ciclos breves de esteroides o metotrexato en artritis refractaria.",
                            "La relevancia clínica del virus Zika radica en dos complicaciones neurológicas mayores y su transmisión múltiple: además de la vía vectorial, se transmite por vía sexual (persiste meses en semen), vertical transplacentaria y transfusional. En el embarazo provoca síndrome congénito por Zika (microcefalia severa, calcificaciones subcorticales, ventriculomegalia, hipoplasia retiniana y artrogriposis); en adultos desencadena síndrome de Guillain-Barré que exige vigilancia respiratoria e inmunoglobulina IV o plasmaféresis.",
                            "En fase aguda (primeros 5 días en suero; en Zika también en orina hasta el día 14 por excreción prolongada), el diagnóstico definitivo se establece por RT-PCR multiplex para arbovirus mediante la red SINAVE/InDRE, dado que la serología IgM presenta reactividad cruzada entre dengue y Zika. Toda embarazada con sospecha requiere ultrasonido seriado y protección sexual de barrera.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 29 años en Oaxaca presenta al día 2 fiebre de 39.3 °C y poliartritis simétrica incapacitante en muñecas, manos y tobillos, con plaquetas de 175,000/µL sin fuga plasmática. ¿Cuál es el diagnóstico probable y qué analgésico evitar inicialmente?",
                            "respuesta": "Sugiere fiebre por chikungunya aguda. Deben evitarse AINEs y aspirina en la fase inicial hasta descartar completamente dengue (riesgo de sangrado/descompensación), usando paracetamol y vigilancia clínica.",
                        },
                    },
                    {
                        "titulo": "6. Enfermedad de Chagas y brucelosis en la práctica del internista mexicano",
                        "rotulos": [
                            "Enfermedad de Chagas: transmisión, diagnóstico dual y cardiopatía",
                            "Indicaciones de benznidazol y lecciones del ensayo BENEFIT",
                            "Brucelosis humana en México: clínica focal y diagnóstico serológico",
                            "Esquemas combinados y prevención de recaídas en brucelosis",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-micosis-tropicales-mexico",
                            "Protocolos diagnósticos y esquemas de primera línea para enfermedad de Chagas crónica y brucelosis aguda o focal en México.",
                        ),
                        "puntos": [
                            "La enfermedad de Chagas (Trypanosoma cruzi) se transmite en México por triatominos ('chinche besucona'), vía congénita, transfusión, trasplante y oral. La fase aguda (chagoma, signo de Romaña, miocarditis) se confirma por parasitemia directa (Strout, gota gruesa o PCR); la fase crónica exige según la OPS DOS serologías positivas de distinto principio (p. ej. ELISA + IFI/HAI). El 30 % desarrolla miocardiopatía (BRD + HBAI, aneurisma apical del VI, TV) y 10 % megaesófago/megacolon.",
                            "Benznidazol (5 mg/kg/d en 2 dosis × 60 días; alternativa nifurtimox; vigilar dermatitis, neuropatía y neutropenia) está indicado según la OPS en fase aguda, congénita, reactivación (VIH/trasplante), niños, mujeres en edad fértil y adultos con forma indeterminada. En miocardiopatía chagásica establecida, el ensayo BENEFIT mostró que benznidazol no frena progresión ni mortalidad; ahí prioriza manejo de IC, amiodarona/DAI y anticoagulación si hay trombo apical o FA.",
                            "La brucelosis en México (principalmente Brucella melitensis por queso fresco o leche sin pasteurizar) cursa con fiebre ondulante, sudoración nocturna, hepatoesplenomegalia y focos osteoarticulares (sacroileítis, espondilodiscitis), orquiepididimitis, neurobrucelosis o endocarditis (principal causa de muerte). El diagnóstico combina tamizaje con Rosa de Bengala, aglutinación en tubo (SAT >=1:160) y 2-mercaptoetanol (2-ME >=1:20, mide IgG activa); los hemocultivos exigen alertar al laboratorio por riesgo ocupacional.",
                            "Por ser intracelular, la brucelosis JAMÁS se trata en monoterapia ni <6 semanas. En aguda no complicada el esquema con menor recaída es doxiciclina (100 mg VO c/12 h × 6 semanas) más estreptomicina (1 g IM/d × 14–21 d) o gentamicina (5 mg/kg/d × 7–10 d); alternativa oral: doxiciclina más rifampicina (600–900 mg/d × 6 semanas). Formas focales graves exigen terapia triple 3–6 meses y cirugía en endocarditis.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía operativa de micosis invasivas y enfermedades endémicas prioritarias en México",
                    "columnas": ["Entidad", "Pista diagnóstica / Prueba clave", "Tratamiento de primera línea", "Error crítico que evitar"],
                    "filas": [
                        ["Candidemia", "Hemocultivos (C. albicans/glabrata/auris)", "Equinocandina IV + retiro CVC + >=14 d tras (-) + fondo ojo", "Iniciar fluconazol empírico en paciente grave o no retirar CVC"],
                        ["Aspergilosis invasiva", "TCAR signo del halo + Galactomanano (suero/LBA) + BDG", "Voriconazol (valle 1–5.5) o isavuconazol", "Omitir monitoreo terapéutico e interacciones CYP de voriconazol"],
                        ["Mucormicosis", "CAD/esteroides, halo inverso, GM-/BDG-, hifas aseptadas 90°", "Desbridamiento urgente + anfotericina B liposomal 5–10 mg/kg/d", "Usar voriconazol o equinocandinas (resistencia intrínseca)"],
                        ["Dengue grave", "Signos de alarma al defervescer; NS1/PCR (d 1–5), IgM (>=d 6)", "Cristaloides isotónicos protocolizados (OPS Grupo B2/C)", "Dar AINEs, esteroides o transfundir plaquetas profilácticas"],
                        ["Rickettsiosis (R. rickettsii)", "Norte de México, petequias palmoplantares, Na bajo, plaquetas bajas", "Doxiciclina 100 mg IV/VO c/12 h empírica ANTES del día 5", "Esperar serología IFI pareada (tarda semanas) para iniciar terapia"],
                        ["Chagas crónico", "2 serologías distintas (+) + ECG (BRD + HBAI)", "Benznidazol 60 d (aguda, congénita, indeterminada jóvenes)", "Diagnosticar fase crónica con 1 sola prueba o dar benznidazol en ICC terminal"],
                        ["Brucelosis", "Lácteos sin pasteurizar, sacroileítis; Rosa Bengala + SAT/2-ME", "Doxiciclina 6 sem + gentamicina/estreptomicina (o rifampicina)", "Dar monoterapia o cursos cortos <6 semanas (altísima recaída)"],
                    ],
                },
                "banderas_rojas": [
                    "Esperar confirmación serológica o la aparición del exantema palmoplantar antes de iniciar doxiciclina en un paciente febril con trombocitopenia e hiponatremia en el norte de México (rickettsiosis).",
                    "Tratar una sospecha de mucormicosis rinoorbitocerebral o pulmonar con voriconazol o retrasar el desbridamiento quirúrgico radical.",
                    "Indicar transfusión profiláctica de plaquetas, AINEs o corticosteroides sistémicos en dengue con signos de alarma o dengue grave.",
                    "Prescribir monoterapia antibiótica o esquemas menores a 6 semanas en brucelosis humana, o iniciar terapia tripanocida en Chagas crónico con una sola serología sin confirmación dual.",
                ],
                "perlas": [
                    "Paquete en candidemia: equinocandina inicial, retiro de CVC, hemocultivos c/48 h, fondo de ojo y >=14 días desde el primer hemocultivo negativo.",
                    "Galactomanano y BDG negativos con signo del halo inverso en CAD o neutropenia señalan mucormicosis, nunca descartan micosis invasiva.",
                    "En dengue, caer la fiebre entre los días 3 y 7 NO indica curación: marca el inicio de la fase crítica de fuga plasmática y choque.",
                    "Bloqueo completo de rama derecha más hemibloqueo anterior izquierdo en un mexicano de zona rural es el sello clásico de miocardiopatía chagásica.",
                    "En brucelosis, el 2-mercaptoetanol (2-ME) inactiva IgM y mide IgG específica, confirmando infección activa junto con SAT.",
                ],
            },
            "guion": {
                "entrada": "Llegamos a una de las clases más representativas de la Medicina Interna en México: el cruce entre las micosis invasivas hospitalarias de alta letalidad y nuestras enfermedades tropicales y endémicas más relevantes. Hoy afinarás tu instinto diagnóstico para actuar antes de que el tiempo se agote.",
                "puentes": [
                    "Comencemos revisando la candidemia contemporánea, el ascenso de Candidozyma auris y el paquete obligatorio con equinocandinas.",
                    "Comparemos ahora las dos infecciones por mohos más temidas —aspergilosis invasiva y mucormicosis— donde equivocar el antifúngico cuesta la vida.",
                    "Entremos al terreno tropical mexicano analizando la fase crítica del dengue grave, sus signos de alarma y la reanimación medida con cristaloides.",
                    "Abordemos enseguida la fiebre manchada por Rickettsia rickettsii y por qué la doxiciclina empírica antes del día cinco es innegociable.",
                    "Diferenciemos clínicamente chikungunya y Zika frente a dengue, poniendo foco en la artritis crónica, Guillain-Barré y el embarazo.",
                    "Cerremos con dos endémicas clásicas del internista mexicano: enfermedad de Chagas con diagnóstico serológico dual y brucelosis combinada.",
                ],
                "cierre": "Tanto en un hongo angioinvasivo en UCI como en una rickettsiosis o dengue grave en urgencias, el éxito pertenece al clínico que integra epidemiología local, biomarcadores precisos y tratamiento temprano sin demora.",
            },
            "guias": [
                {"nombre": "Cornely OA et al. — Global Guideline for the Diagnosis and Management of Candidiasis: ECMM/ISHAM/ASM Initiative (Lancet Infect Dis)", "anio": 2025, "url": "https://pubmed.ncbi.nlm.nih.gov/39956124/"},
                {"nombre": "Cornely OA et al. — Global Guideline for the Diagnosis and Management of Mucormycosis: ECMM/MSG ERC Initiative (Lancet Infect Dis)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31699664/"},
                {"nombre": "OPS/OMS — Directrices para el diagnóstico clínico y el tratamiento del dengue, el chikunguña y el zika", "anio": 2022, "url": "https://iris.paho.org/handle/10665.2/55125"},
                {"nombre": "OPS/OMS — Guía para el diagnóstico y el tratamiento de la enfermedad de Chagas", "anio": 2018, "url": "https://iris.paho.org/handle/10665.2/49653"},
                {"nombre": "Biggs HM et al. — Diagnosis and Management of Tickborne Rickettsial Diseases: Rocky Mountain Spotted Fever and Other Spotted Fever Group Rickettsioses (CDC MMWR)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27172113/"},
            ],
            "tarjetas": [
                card("¿Cuál es la clase antifúngica de primera línea universal en candidemia y cuál es la duración mínima del tratamiento?", "Equinocandinas (caspofungina, micafungina, anidulafungina o rezafungina); duración mínima de 14 días contados desde el primer hemocultivo negativo sin siembras metastásicas, con retiro de CVC y fondo de ojo."),
                card("¿Por qué el patrón 'galactomanano negativo + 1,3-beta-D-glucano negativo' orienta a mucormicosis en un paciente de alto riesgo con infiltrado pulmonar nodular?", "Porque los Mucorales (y Cryptococcus) carecen de galactomanano y producen cantidades mínimas de beta-D-glucano en su pared celular, a diferencia de Aspergillus y Candida."),
                card("¿Cuáles son los tres pilares obligatorios e inseparables en el tratamiento de la mucormicosis invasiva?", "1) Desbridamiento quirúrgico radical urgente; 2) reversión rápida del factor predisponente (CAD, hiperglucemia, esteroides); y 3) anfotericina B liposomal a dosis altas (5–10 mg/kg/día IV)."),
                card("¿Cuál es el rango terapéutico valle deseado de voriconazol en aspergilosis invasiva y qué ventaja distintiva ofrece isavuconazol en ECG?", "Meta valle de voriconazol: 1.0 a 5.5 mcg/mL; a diferencia de voriconazol (que prolonga el QTc), isavuconazol acorta el intervalo QTc y presenta menos hepatotoxicidad e interacciones."),
                card("¿En qué momento evolutivo del dengue comienza la fase crítica de fuga plasmática y cuáles son los 7 signos de alarma de la OPS?", "Al caer la fiebre (defervescencia, días 3–7). Signos: dolor abdominal intenso/continuo, vómitos persistentes, acumulación clínica de líquidos, sangrado mucoso, letargia/irritabilidad, hepatomegalia >2 cm y ascenso de hematocrito con caída de plaquetas."),
                card("¿Qué tres intervenciones están contraindicadas de rutina en el manejo del dengue con signos de alarma o dengue grave?", "AINEs/aspirina (riesgo hemorrágico), corticosteroides sistémicos (sin beneficio y mayor riesgo) y transfusión profiláctica de plaquetas en ausencia de hemorragia grave activa."),
                card("¿Qué pruebas diagnósticas de laboratorio confirman dengue según el día de evolución de la enfermedad?", "Días 1 a 5 (fase virémica): antígeno NS1 o RT-PCR en suero; a partir del día 6: anticuerpos IgM específicos por ELISA."),
                card("¿Cuál es el vector urbano predominante de Rickettsia rickettsii en el norte de México y la regla temporal absoluta de tratamiento?", "Garrapata café del perro (Rhipicephalus sanguineus); iniciar doxiciclina 100 mg IV/VO c/12 h de forma empírica ANTES del día 5 ante sospecha clínica sin esperar exantema ni serología."),
                card("¿Qué hallazgo clínico distingue primordialmente al chikungunya agudo frente al Zika y qué complicación neurológica se asocia clásicamente a Zika en adultos?", "Chikungunya produce fiebre alta con poliartritis simétrica distal incapacitante (con cronicidad en 30–50 %); Zika cursa con febrícula, exantema pruriginoso, conjuntivitis no purulenta y se asocia a síndrome de Guillain-Barré y síndrome congénito fetal."),
                card("¿Cómo se confirma el diagnóstico de enfermedad de Chagas en fase aguda frente a fase crónica según la OPS?", "Fase aguda: visualización directa del parásito (gota gruesa, Strout o PCR); fase crónica: positividad concordante en DOS pruebas serológicas de distinto principio técnico (ej. ELISA + IFI o HAI)."),
                card("¿Qué patrón electrocardiográfico clásico orienta a miocardiopatía chagásica crónica y qué demostró el ensayo BENEFIT con benznidazol?", "Bloqueo completo de rama derecha asociado a hemibloqueo anterior izquierdo (BRD + HBAI) y aneurisma apical del VI; BENEFIT mostró que benznidazol no frena la progresión cardiaca ni mortalidad en cardiopatía moderada-avanzada establecida."),
                card("¿Cuál es la combinación diagnóstica serológica en México y el esquema antibiótico de primera elección para brucelosis aguda no complicada?", "Tamizaje con Rosa de Bengala + confirmación por SAT (>=1:160) y 2-mercaptoetanol (>=1:20). Primera línea: doxiciclina 100 mg c/12 h por 6 semanas + gentamicina (7–10 d) o estreptomicina (14–21 d); alternativa oral: doxiciclina + rifampicina por 6 semanas."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 62 años en UCI con catéter venoso central y nutrición parenteral desarrolla fiebre y dos hemocultivos positivos para Nakaseomyces glabratus (antes Candida glabrata). Se encuentra hipotenso con norepinefrina a dosis bajas. ¿Cuál es el manejo inicial correcto?",
                    [
                        "Iniciar fluconazol 400 mg IV cada 24 horas y mantener el catéter central hasta terminar el antibiograma",
                        "Iniciar una equinocandina IV (ej. caspofungina o anidulafungina), retirar el catéter venoso central, repetir hemocultivos c/48 h y programar valoración oftalmológica",
                        "Iniciar voriconazol oral y repetir hemocultivos solo si persiste fiebre al día 10",
                        "Observar 48 horas porque N. glabratus en sangre periférica suele ser contaminación cutánea",
                    ],
                    1,
                    "Las equinocandinas son primera línea universal en candidemia (especialmente en N. glabratus por baja sensibilidad a fluconazol), junto al retiro temprano de CVC, hemocultivos c/48 h y fondo de ojo.",
                ),
                preg(
                    "Una mujer de 57 años con leucemia mieloide aguda y neutropenia de 16 días bajo profilaxis con voriconazol presenta fiebre persistente, hemoptisis leve y dolor pleurítico. La TCAR muestra dos nódulos pulmonares grandes con signo del halo inverso (atolón) y derrame pleural; el galactomanano sérico y en LBA son negativos. ¿Cuál es la sospecha más probable y tratamiento inmediato?",
                    [
                        "Aspergilosis invasiva típica; incrementar la dosis de voriconazol al doble",
                        "Candidiasis pulmonar primaria; iniciar fluconazol 800 mg IV",
                        "Mucormicosis pulmonar de brecha (breakthrough) bajo voriconazol; iniciar anfotericina B liposomal 5 mg/kg/día IV y gestionar valoración quirúrgica/biopsia",
                        "Neumonía por Pneumocystis jirovecii; iniciar TMP-SMX IV y suspender antifúngicos",
                    ],
                    2,
                    "La profilaxis con voriconazol selecciona mucormicosis de brecha; el halo inverso con galactomanano negativo obliga a iniciar anfotericina B liposomal a dosis altas de inmediato.",
                ),
                preg(
                    "Un varón de 26 años en Veracruz al día 5 de dengue confirmado por NS1 acude porque 'ya se le quitó la fiebre esta mañana', pero presenta dolor abdominal intenso continuo, cuatro episodios de vómito, somnolencia y hematocrito que subió de 42 % a 51 % con plaquetas de 28,000/µL, sin hemorragia activa. TA 96/74 mmHg (presión de pulso 22 mmHg). ¿Cuál es la conducta inmediata más adecuada?",
                    [
                        "Egresarlo con paracetamol y sales de rehidratación oral porque la desaparición de la fiebre indica curación",
                        "Transfundir de inmediato 6 concentrados plaquetarios y administrar dexametasona 8 mg IV",
                        "Administrar ketorolaco 30 mg IV para el dolor abdominal y observar 6 horas",
                        "Hospitalizar de inmediato como dengue con signos de alarma (Grupo B2/al borde de choque) e iniciar reanimación protocolizada con cristaloides isotónicos IV monitorizando hematocrito y uresis",
                    ],
                    3,
                    "La defervescencia acompañada de dolor abdominal intenso, vómitos y hemoconcentración marca la fase crítica de fuga plasmática; los cristaloides isotónicos IV salvan la vida, mientras AINEs, esteroides y plaquetas profilácticas están contraindicados.",
                ),
                preg(
                    "Un paciente de 35 años residente en Mexicali, Baja California, consulta al día 3 de fiebre de 39.4 °C, cefalea intensa, mialgias y náusea; convive con perros callejeros con garrapatas. No tiene exantema todavía, pero sus laboratorios muestran plaquetas 78,000/µL, Na+ 130 mEq/L y AST 125 U/L. ¿Cuál es la decisión terapéutica correcta hoy?",
                    [
                        "Iniciar doxiciclina 100 mg IV/VO cada 12 horas hoy mismo de forma empírica y tomar muestra para PCR/serología basal sin retrasar el fármaco",
                        "Esperar 48 horas a que aparezca el exantema petequial palmoplantar para confirmar fiebre manchada",
                        "Iniciar ceftriaxona 2 g IV cada 24 horas como tratamiento dirigido contra Rickettsia rickettsii",
                        "Solicitar IFI IgG para Rickettsia y citar en 10 días con el resultado para decidir antibiótico",
                    ],
                    0,
                    "En fiebre manchada por R. rickettsii, iniciar doxiciclina antes del día 5 —aun sin exantema ni confirmación serológica— es el principal determinante de supervivencia; los beta-lactámicos son inactivos.",
                ),
                preg(
                    "Una mujer embarazada de 18 semanas residente en Chiapas acude con febrícula de 37.6 °C, exantema maculopapular pruriginoso en tronco y extremidades de 2 días y conjuntivitis no purulenta bilateral, sin trombocitopenia. ¿Qué estudio diagnóstico ofrece la ventana más amplia hasta el día 14 y cuál es la principal implicación clínica?",
                    [
                        "Antígeno NS1 en suero; riesgo principal de choque hemorrágico materno",
                        "RT-PCR para virus Zika en suero y orina (positiva en orina hasta día 14); vigilancia estrecha fetal por riesgo de síndrome congénito por Zika y transmisión sexual",
                        "Prueba de Rosa de Bengala; riesgo principal de endocarditis materna",
                        "Gota gruesa de sangre periférica; riesgo de miocardiopatía dilatada aguda",
                    ],
                    1,
                    "La tríada de febrícula, exantema pruriginoso temprano y conjuntivitis no purulenta en zona endémica orienta a Zika; la RT-PCR en orina extiende la ventana diagnóstica hasta 14 días y obliga a seguimiento fetal estrecho.",
                ),
                preg(
                    "Un varón de 47 años originario de zona rural de Oaxaca acude por disnea de esfuerzos y palpitaciones. Su ECG muestra bloqueo completo de rama derecha y hemibloqueo anterior izquierdo, y el ecocardiograma revela FEVI 38 % con hipocinesia y pequeño aneurisma apical del ventrículo izquierdo. Una prueba ELISA para Trypanosoma cruzi resulta positiva. ¿Cuál es el siguiente paso diagnóstico y qué señala el ensayo BENEFIT respecto a benznidazol?",
                    [
                        "Confirmar con hemocultivo en medio Sabouraud e iniciar benznidazol por 6 meses para revertir la FEVI",
                        "Repetir exactamente la misma técnica de ELISA e iniciar nifurtimox de por vida",
                        "Confirmar infección crónica mediante una segunda prueba serológica de distinto principio (IFI o HAI); en cardiopatía establecida BENEFIT mostró que benznidazol no reduce progresión cardiaca ni mortalidad",
                        "Descartar Chagas porque en México no existe transmisión vectorial fuera de Sudamérica",
                    ],
                    2,
                    "La OPS exige dos pruebas serológicas distintas concordantes en Chagas crónico; en cardiopatía moderada-avanzada establecida, el manejo se centra en terapia cardiológica óptima, arritmias y tromboprofilaxis.",
                ),
                preg(
                    "Un ganadero de 50 años de Guanajuato consulta por 5 semanas de fiebre ondulante vespertina, diaforesis nocturna profusa y dolor glúteo derecho intenso que dificulta la marcha (sacroileítis en RM). Tiene Rosa de Bengala positivo, SAT 1:320 y 2-mercaptoetanol 1:80. ¿Qué esquema antibiótico presenta la menor tasa de recaída?",
                    [
                        "Doxiciclina 100 mg VO cada 12 horas en monoterapia durante 21 días",
                        "Ciprofloxacino 500 mg VO cada 12 horas por 14 días",
                        "Amoxicilina-clavulanato 875/125 mg cada 12 horas durante 4 semanas",
                        "Doxiciclina 100 mg VO cada 12 horas durante 6 semanas combinada con gentamicina IV/IM (7–10 días) o estreptomicina IM (14–21 días)",
                    ],
                    3,
                    "La combinación de doxiciclina por 6 semanas con un aminoglucósido (gentamicina o estreptomicina) ofrece las tasas más bajas de recaída en brucelosis humana (alternativa oral: doxiciclina + rifampicina por 6 semanas).",
                ),
                preg(
                    "Un paciente de 66 años con cirrosis y neumonía grave por influenza A en UCI desarrolla deterioro respiratorio, nódulos pulmonares en TC y galactomanano en lavado broncoalveolar de 2.8 (positivo). Tiene QTc basal de 510 ms y recibe amiodarona por fibrilación auricular. ¿Qué antifúngico de primera línea para aspergilosis invasiva ofrece el mejor perfil de seguridad cardiaca y farmacológica en este caso?",
                    [
                        "Isavuconazol (eficacia no inferior a voriconazol, acorta en vez de prolongar el QTc y tiene menos interacciones CYP y hepatotoxicidad)",
                        "Voriconazol IV a dosis doble para compensar la cirrosis",
                        "Fluconazol 400 mg IV cada 24 horas por ser seguro en QTc prolongado",
                        "Anfotericina B desoxicolato en monoterapia durante 6 semanas",
                    ],
                    0,
                    "Isavuconazol es primera línea en API con eficacia equivalente a voriconazol, menor hepatotoxicidad/interacciones y la ventaja única de no prolongar (sino acortar ligeramente) el intervalo QTc.",
                ),
            ],
            "caso": {
                "titulo": "Urgencias R3 en el norte de México: fiebre, trombocitopenia y la ventana de cinco días",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 34 años residente en Hermosillo, Sonora, acude al cuarto día de fiebre de 39.5 °C, cefalea retroocular e intensa, mialgias y vómito ocasional. Hoy notó máculas rosadas y escasas petequias en muñecas y tobillos con extensión discreta a palmas. Niega hemorragias, TA 106/68 mmHg, FC 108 lpm. Laboratorios: Hb 14.5 g/dL, Hto 43 %, leucocitos 6,800/µL, plaquetas 52,000/µL, Na+ 129 mEq/L, ALT 110 U/L. Menciona que duerme con su perro rescatado. ¿Cuál es tu conducta terapéutica inmediata más importante?",
                        "opciones": [
                            {"t": "Iniciar doxiciclina 100 mg IV cada 12 horas de inmediato ante alta sospecha de fiebre manchada por Rickettsia rickettsii, tomando PCR/serología basal y descartando dengue en paralelo", "ok": True, "ir": "n2", "fb": "Decisión que salva la vida: norte de México + contacto con perros/garrapatas + exantema acral/palmoplantar + hiponatremia y trombocitopenia al día 4 obligan a iniciar doxiciclina empírica sin demora."},
                            {"t": "Dar manejo exclusivo de dengue Grupo A en casa con paracetamol y citar en 48 horas con resultado de IFI para Rickettsia", "ok": False, "ir": "n1", "fb": "Error potencialmente fatal: esperar el resultado de la serología y cruzar el día 5 sin doxiciclina eleva la mortalidad de rickettsiosis por encima de 30–50 %."},
                            {"t": "Iniciar ceftriaxona 2 g IV cada 24 horas y TMP-SMX para cubrir amplio espectro mientras llegan los resultados", "ok": False, "ir": "n1", "fb": "Doble error grave: ceftriaxona no tiene actividad contra R. rickettsii y las sulfonamidas (TMP-SMX) empeoran la evolución de la fiebre manchada."},
                        ],
                    },
                    "n2": {
                        "texto": "Inicias doxiciclina IV oportunamente y el paciente se recupera con PCR positiva para R. rickettsii. En tu misma guardia recibes a un segundo paciente: mujer de 58 años con diabetes mal controlada que ingresó hace 3 días por cetoacidosis diabética y ahora presenta fiebre de 38.7 °C, dolor malar derecho intenso, ptosis palpebral y una lesión negruzca en paladar duro. La TC de senos paranasales muestra ocupación etmoidomaxilar con erosión ósea incipiente. ¿Cuál es el manejo de emergencia?",
                        "opciones": [
                            {"t": "Iniciar voriconazol IV empírico y programar valoración por otorrinolaringología de forma ambulatoria la próxima semana", "ok": False, "ir": "n2", "fb": "Fatal: voriconazol carece de actividad frente a Mucorales y retrasar el desbridamiento permite invasión orbitaria y cerebral rápida."},
                            {"t": "Iniciar anfotericina B liposomal a dosis altas (5–10 mg/kg/día IV), corregir estrictamente glucemia/acidosis y activar desbridamiento quirúrgico urgente por otorrinolaringología/oftalmología", "ok": True, "ir": "n3", "fb": "Manejo perfecto del trípode de mucormicosis rinoorbitocerebral: cirugía agresiva inmediata + control metabólico + anfotericina B liposomal a dosis altas."},
                            {"t": "Iniciar caspofungina en monoterapia y repetir TC de senos paranasales en 7 días", "ok": False, "ir": "n2", "fb": "Las equinocandinas no tienen actividad confiable en monoterapia contra Mucorales y la observación sin cirugía es inaceptable."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras el desbridamiento y estancia en UCI, un tercer paciente de la sala (posoperado abdominal con catéter venoso central) presenta hemocultivos positivos para Candida tropicalis y fiebre persistente; se encuentra hemodinámicamente estable. ¿Cuál es el paquete correcto de manejo?",
                        "opciones": [
                            {"t": "Iniciar equinocandina IV como primera línea, retirar el catéter venoso central, tomar hemocultivos de control cada 48 horas, solicitar valoración oftalmológica y completar >=14 días desde el primer hemocultivo negativo", "ok": True, "ir": "fin", "fb": "Cumplimiento total del paquete de calidad ECMM/IDSA en candidemia, permitiendo posteriormente desescalamiento a fluconazol oral si resulta sensible y estable."},
                            {"t": "Tratar 7 días con fluconazol oral sin retirar el catéter venoso central porque está estable", "ok": False, "ir": "n3", "fb": "Inadecuado: incumple la elección inicial (equinocandina), mantiene un catéter colonizado con biopelícula y acorta peligrosamente la duración mínima de 14 días tras aclaramiento."},
                            {"t": "Esperar 72 horas sin antifúngico para confirmar si un tercer hemocultivo también crece levaduras", "ok": False, "ir": "n3", "fb": "Peligroso: cada hora de retraso en el inicio de antifúngico efectivo en candidemia incrementa directamente la mortalidad intrahospitalaria."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Guardia superada con excelencia clínica. Dominaste el inicio empírico de doxiciclina antes del día 5 en rickettsiosis, la emergencia médico-quirúrgica de la mucormicosis y el paquete completo de manejo en candidemia.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 4: Fiebre de origen desconocido (FOD)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b2-fiebre-origen-desconocido",
            "numero": 4,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Fiebre de origen desconocido (FOD)",
            "subtitulo": "Algoritmo diagnóstico sistemático (infecciones, neoplasias, enfermedades inflamatorias no infecciosas y misceláneos) y papel del PET-TC",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo escalonado de FOD clásica: criterios cualitativos, cuatro categorías etiológicas, pistas diagnósticas (PDCs), 18F-FDG PET-TC y biopsia dirigida",
            "preguntaInicial": "Una mujer de 62 años consulta por 5 semanas de fiebre diaria de 38.6 °C, pérdida de 5 kg, anemia normocítica, VSG de 98 mm/h y PCR elevada; los tres sets de hemocultivos, panel viral, IGRA, ANA, ANCA y TC toracoabdominopélvica contrastada resultaron normales: ¿qué utilidad diagnóstica aporta solicitar un 18F-FDG PET-TC ahora y por qué debes abstenerte de iniciar esteroides empíricos antes de hacerlo?",
            "resumen": {
                "intro": "La fiebre de origen desconocido (FOD) representa la prueba de fuego del razonamiento clínico en Medicina Interna: exige paciencia metodológica, reinterrogatorio constante, dominio de la epidemiología local y disciplina para resistir la tentación de prescribir antibióticos o esteroides empíricos sin diagnóstico. La adopción de criterios cualitativos modernos y la incorporación temprana del 18F-FDG PET-TC han elevado sustancialmente el rendimiento diagnóstico y reducido procedimientos invasivos ciegos.",
                "secciones": [
                    {
                        "titulo": "1. Definición moderna de FOD clásica y clasificación en cuatro variantes",
                        "rotulos": [
                            "Evolución de Petersdorf-Beeson a criterios cualitativos actuales",
                            "Verificación objetiva de la fiebre y fiebre facticia",
                            "FOD clásica frente a nosocomial, neutropénica y asociada a VIH",
                            "Concepto de inflamación de origen desconocido (IUO)",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-fod-algoritmo",
                            "Algoritmo estructurado de FOD: criterios modernos, cuatro familias etiológicas, 18F-FDG PET-TC y excepciones de terapia empírica.",
                        ),
                        "puntos": [
                            "La definición clásica de Petersdorf y Beeson (1961) exigía temperatura >=38.3 °C en múltiples ocasiones durante >3 semanas sin diagnóstico tras una semana hospitalaria; Durack y Street (1991) la adaptaron a 3 días hospitalarios o 3 consultas externas. Hoy el consenso contemporáneo (Bleeker-Rovers, Wright y Auwaerter) utiliza criterios cualitativos: fiebre documentada >=38.3 °C reiterada por >=3 semanas en un inmunocompetente sin diagnóstico tras completar un protocolo mínimo obligatorio (historia exhaustiva, exploración física y panel de primera fase).",
                            "Antes de etiquetar a un paciente con FOD es indispensable verificar objetivamente la temperatura (evitando basarse solo en sensación subjetiva) y descartar fiebre facticia o fraudulenta ante conocimientos médicos, picos térmicos extremos (>41 °C) con pulso normal, ausencia de diaforesis al defervescer y marcadores inflamatorios (VSG/PCR) completamente normales; supervisar la termometría o medir la temperatura de orina recién emitida aclara el diagnóstico.",
                            "Durack y Street separaron la FOD en cuatro categorías operativas con espectros distintos: 1) FOD clásica (ambulatorio inmunocompetente >=3 semanas); 2) FOD nosocomial (hospitalizado >=24 horas sin infección al ingreso, con fiebre >=38.3 °C por >=3 días: investigar catéteres, sinusitis por sonda, C. difficile, TEV, colecistitis acalculosa y fármacos); 3) FOD neutropénica (RAN <500/µL con fiebre >=3 días pese a cultivos negativos: bacterias ocultas, tiflitis y micosis); y 4) FOD asociada a VIH (>=4 semanas ambulatorio o >=3 días hospitalizado: MAC, tuberculosis diseminada, histoplasmosis, linfoma y SIRI).",
                            "En paralelo a la FOD clásica se consolidó el concepto de 'inflamación de origen desconocido' (IUO), definida por elevación sostenida de PCR o VSG durante >=3 semanas sin temperatura >=38.3 °C y sin causa tras evaluación inicial. Las series prospectivas confirman que comparte prácticamente la misma distribución etiológica (vasculitis de grandes vasos, polimialgia reumática, neoplasias y endocarditis subaguda) y responde al mismo algoritmo, incluido el 18F-FDG PET-TC.",
                        ],
                    },
                    {
                        "titulo": "2. Taxonomía etiológica en México y transición epidemiológica de la FOD",
                        "rotulos": [
                            "Infecciones ocultas predominantes en México",
                            "Enfermedades inflamatorias no infecciosas (NIID)",
                            "Neoplasias ocultas y fiebre tumoral",
                            "Misceláneos y pronóstico de la FOD sin diagnóstico",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-fod-pet-proa",
                            "Distribución etiológica de FOD, rendimiento del 18F-FDG PET-TC y articulación con decisiones diagnósticas racionales.",
                        ),
                        "puntos": [
                            "La etiología de la FOD clásica varía según la región geográfica: mientras en Europa occidental lideran las enfermedades inflamatorias y los casos sin diagnóstico, en México y países de ingresos medios las infecciones ocupan el primer lugar (25 a 40 %). Destacan la tuberculosis extrapulmonar y miliar (a menudo con radiografía normal e IGRA/PPD negativos), abscesos profundos intraabdominales o hepáticos, endocarditis con hemocultivos negativos (antibiótico previo, HACEK, Coxiella burnetii, Bartonella, Brucella), brucelosis, osteomielitis vertebral, prostatitis, infecciones de prótesis y primoinfección por VIH, CMV o VEB.",
                            "Las enfermedades inflamatorias no infecciosas (NIID, 20 a 30 %) deben jerarquizarse según la edad del paciente: en mayores de 50 años lideran la arteritis de células gigantes (con frecuencia manifestada solo como FOD con VSG muy elevada y aortitis subclínica sin cefalea temporal clásica) y la polimialgia reumática; en adultos jóvenes destacan la enfermedad de Still del adulto (fiebre cotidiana en agujas, exantema asalmonado evanescente, odinofagia, artritis y ferritina muy elevada), lupus eritematoso sistémico, vasculitis ANCA, poliarteritis nodosa, sarcoidosis y enfermedad relacionada con IgG4.",
                            "Las neoplasias representan 15 a 20 % de los episodios de FOD clásica (aunque su proporción relativa bajó con la TC temprana). Los linfomas (linfoma de Hodgkin y linfomas no Hodgkin agresivos o intravasculares) encabezan ampliamente esta categoría, seguidos por leucemias agudas/síndromes mielodisplásicos, carcinoma de células renales, hepatocarcinoma, metástasis hepáticas extensas y mixoma auricular izquierdo (capaz de simular endocarditis por embolias periféricas e hipergammaglobulinemia).",
                            "La categoría de misceláneos (5 a 10 %) abarca entidades reversibles que jamás deben olvidarse: fiebre medicamentosa, tromboembolia venosa oculta (TVP/TEP recurrente), tiroiditis subaguda de De Quervain, hematomas profundos retroperitoneales, cirrosis alcohólica, fiebre mediterránea familiar y fiebre facticia. Entre 20 y 50 % permanecen sin diagnóstico tras estudio completo, pero las cohortes prospectivas demuestran que la mayoría remite espontáneamente con excelente pronóstico y mortalidad muy baja (<3 %).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 28 años tiene 4 semanas de fiebre diaria vespertina de 39.5 °C, odinofagia con cultivos negativos, artralgias, exantema rosado transitorio solo con la fiebre, leucocitos 19,500/µL y ferritina 6,400 ng/mL, con hemocultivos y ANA/FR negativos. ¿Qué categoría y diagnóstico lideran la sospecha?",
                            "respuesta": "Enfermedades inflamatorias no infecciosas (NIID): cumple criterios de Yamaguchi para enfermedad de Still del adulto (fiebre cotidiana, artralgias, exantema asalmonado evanescente, leucocitosis neutrofílica, odinofagia, ANA/FR negativos y ferritina masiva), previa exclusión de infección y linfoma.",
                        },
                    },
                    {
                        "titulo": "3. Algoritmo escalonado: pistas diagnósticas (PDCs) y panel de fase 1",
                        "rotulos": [
                            "Filosofía de las pistas diagnósticas potenciales (PDCs)",
                            "Revisión exhaustiva de fármacos y fiebre medicamentosa",
                            "Panel mínimo obligatorio de primera fase",
                            "Patrones febriles: mitos clásicos y señales reales",
                        ],
                        "puntos": [
                            "El abordaje abandona los pedidos en 'escopeta' y busca activamente pistas diagnósticas potenciales (PDCs): cualquier hallazgo anamnésico, semiológico o paraclínico que acote el diferencial. Exige repetir historia y exploración completa (arterias temporales, fondo de ojo buscando manchas de Roth/tubérculos coroideos, boca, tiroides, soplos, ganglios epitrocleares/supraclaviculares, piel, tacto rectal y sacroiliacas), indagando viajes, mascotas, lácteos crudos, implantes, sexualidad y herbolaria.",
                            "Suspender fármacos no esenciales es una intervención de altísimo rendimiento. La fiebre medicamentosa puede surgir semanas o meses tras iniciar beta-lactámicos, sulfonamidas, fenitoína, carbamazepina, alopurinol, minociclina, antituberculosos o procainamida/hidralazina; suele mostrar bradicardia relativa y buen estado general. No la descartes por faltar exantema o eosinofilia (ausente en >70 %); suele ceder en 48–72 horas tras suspender el agente.",
                            "El panel mínimo obligatorio de fase 1 incluye: biometría con diferencial y frotis, química sanguínea, perfil hepático (FA y GGT), LDH, CPK, ferritina, VSG, PCR, EGO con sedimento, >=3 sets de hemocultivos sin antibiótico previo, urocultivo, serologías VIH/VHB/VHC, IGRA/PPD, ANA, FR, electroforesis proteica, TSH, Rx de tórax y USG abdominal (o TC toracoabdominopélvica contrastada).",
                            "Aunque las curvas febriles clásicas perdieron especificidad por antipiréticos, algunas señales orientan: bradicardia relativa (signo de Faget sin betabloqueador) sugiere tifoidea, brucelosis, legionelosis, rickettsiosis, fiebre medicamentosa o linfoma; fiebre en doble pico diario con exantema apunta a Still o endocarditis gonocócica/leishmaniasis; fosfatasa alcalina desproporcionada orienta a TB hepática granulomatosa, linfoma, sarcoidosis o ACG.",
                        ],
                    },
                    {
                        "titulo": "4. Papel transformador del 18F-FDG PET-TC en el algoritmo de FOD",
                        "rotulos": [
                            "Fundamento fisiopatológico y rendimiento diagnóstico real",
                            "Momento óptimo de solicitud y superioridad sobre TC aislada",
                            "Alto valor predictivo negativo y guía de observación segura",
                            "Limitaciones técnicas, preparación y falsos negativos por esteroides",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-fod-algoritmo",
                            "Posicionamiento del 18F-FDG PET-TC tras la fase 1 negativa para localizar focos metabólicos hiperactivos y guiar biopsias.",
                        ),
                        "puntos": [
                            "La tomografía por emisión de positrones combinada con TC usando 18F-fluorodesoxiglucosa (18F-FDG PET-TC) detecta la captación acelerada de glucosa por leucocitos activados en focos infecciosos/inflamatorios y por células tumorales, superando las limitaciones anatómicas de la TC convencional. Los metaanálisis actuales demuestran una sensibilidad global de 85 a 90 % y una utilidad clínica diagnóstica (localizar directamente el foco causal o guiar la biopsia confirmatoria) de 50 a 60 % en FOD clásica tras fase 1 negativa.",
                            "Las guías europeas y norteamericanas (EANM/SNMMI y revisiones NEJM 2022) recomiendan solicitar el 18F-FDG PET-TC tempranamente en fase 2 —cuando el panel mínimo no arroja diagnóstico— antes de recurrir a procedimientos invasivos a ciegas. Su rendimiento sobresale en tres escenarios donde la TC suele fallar: vasculitis de grandes vasos (arteritis de células gigantes extracraneal/aortitis y Takayasu), linfomas extranodales o ganglionares de tamaño limítrofe, e infecciones focales ocultas (espondilodiscitis temprana, abscesos pequeños, injertos vasculares o prótesis articulares).",
                            "Igualmente valioso resulta el extraordinario valor predictivo negativo de un 18F-FDG PET-TC completamente normal: las cohortes prospectivas demuestran que en FOD clásica sin pistas clínicas, un PET-TC negativo predice alta probabilidad de remisión espontánea sin neoplasia oculta ni infección letal, respaldando una observación ambulatoria segura y frenando cascadas invasivas innecesarias.",
                            "Debes dominar cuatro limitaciones prácticas del PET-TC: 1) los corticosteroides sistémicos por >3 días reducen drásticamente la captación inflamatoria (falsos negativos en vasculitis de grandes vasos y linfomas); 2) la alta captación fisiológica en cerebro, miocardio y vías urinarias dificulta evaluar meningitis, endocarditis nativa (exige dieta baja en carbohidratos/alta en grasas 24 h antes más ayuno) o infección renal; 3) no resuelve ramas craneales pequeñas de la arteria temporal; y 4) la hiperglucemia (>180–200 mg/dL) compite con el radiotrazador.",
                        ],
                    },
                    {
                        "titulo": "5. Biopsias dirigidas, pruebas especializadas y errores de la medicina en escopeta",
                        "rotulos": [
                            "Biopsia guiada por PET-TC frente a procedimientos ciegos",
                            "Biopsia ganglionar excisional, médula ósea, hígado y arteria temporal",
                            "Serologías dirigidas y secuenciación metagenómica emergente",
                            "Riesgo bayesiano de paneles indiscriminados de laboratorio",
                        ],
                        "puntos": [
                            "Al identificar un foco hipermetabólico en el 18F-FDG PET-TC o una pista anatómica firme, el siguiente paso es obtener confirmación histopatológica y microbiológica dirigida, enviando siempre tejido fresco en solución salina (Gram, Ziehl-Neelsen/BAAR, hongos, cultivos bacterianos/micobacterianos y PCR) junto con tejido en formol para histopatología. La laparotomía exploradora a ciegas quedó obsoleta desde la TC multicorte y el PET-TC.",
                            "La técnica de biopsia define el rendimiento: en adenopatías (preferir supraclaviculares, cervicales posteriores o epitrocleares sobre inguinales, a menudo reactivas) realiza biopsia EXCISIONAL completa y NO aspiración con aguja fina (PAAF), ya que el linfoma exige arquitectura ganglionar íntegra. La biopsia de arteria temporal se indica en >50 años con sospecha de ACG (guiada por Doppler/'halo' dentro de 2 semanas de esteroides); médula ósea en citopenias, esplenomegalia o sospecha de TB miliar/HLH; biopsia hepática solo ante FA muy alta o sospecha granulomatosa.",
                            "Las pruebas microbiológicas especiales exigen sustento clínico-epidemiológico: serologías de Coxiella burnetii (fiebre Q), Bartonella henselae/quintana y Brucella en endocarditis con hemocultivos negativos; antígeno urinario de Histoplasma o serología de Coccidioides en zonas endémicas; PCR de Tropheryma whipplei en artralgias crónicas y pérdida ponderal; y secuenciación metagenómica de ADN libre microbiano en plasma (mcfDNA) como complemento en FOD refractaria en centros de referencia.",
                            "Evita el error frecuente y costoso de solicitar baterías indiscriminadas ('panel de FOD') de autoanticuerpos, marcadores tumorales (CA-125, CEA, CA 19-9) y serologías exóticas sin probabilidad pretest: CA-125 se eleva inespecíficamente en cualquier derrame seroso benigno y los ANA bajos aparecen en población sana, disparando falsos positivos y biopsias innecesarias.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 67 años con FOD presenta en el 18F-FDG PET-TC ganglios retroperitoneales y un ganglio supraclavicular izquierdo de 2.2 cm (SUVmax 14.5). Un residente sugiere PAAF por ser menos invasiva. ¿Por qué corregir esta conducta?",
                            "respuesta": "Ante sospecha de linfoma o TB ganglionar, la PAAF tiene rendimiento insuficiente y destruye la arquitectura tisular. Debe realizarse biopsia EXCISIONAL completa del ganglio supraclavicular enviando muestra en formol (histopatología/IHQ) y en fresco (cultivos, BAAR, PCR).",
                        },
                    },
                    {
                        "titulo": "6. Terapia empírica en FOD: regla de abstención y cuatro excepciones válidas",
                        "rotulos": [
                            "Principio rector: no tratar sin diagnóstico en el paciente estable",
                            "Excepciones infecciosas: choque, endocarditis y TB miliar grave",
                            "Excepción inflamatoria: arteritis de células gigantes con riesgo visual",
                            "Seguimiento estructurado y pronóstico de la FOD no diagnosticada",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-fod-pet-proa",
                            "Árbol de decisión clínica en FOD refractaria: cuándo evitar tratamiento empírico y cuándo activar las cuatro excepciones críticas.",
                        ),
                        "puntos": [
                            "El principio terapéutico rector en FOD clásica estable es la abstención disciplinada: NO administrar antibióticos ni corticosteroides empíricos como 'prueba terapéutica'. Los antibióticos ciegos negativizan cultivos decisivos (endocarditis, espondilodiscitis) sin curar infecciones profundas que requieren drenaje; los esteroides producen lisis temporal de linfomas (arruinando biopsia y PET-TC), enmascaran fiebre infecciosa y pueden precipitar la diseminación mortal de una tuberculosis oculta o micosis endémica.",
                            "Existen solo cuatro escenarios clínicos estrictos donde el retraso terapéutico conlleva muerte o discapacidad irreversible y justifican terapia empírica estructurada: 1) sepsis grave, choque o deterioro clínico acelerado (tras tomar >=2 sets de hemocultivos); 2) sospecha clínica y ecocardiográfica sólida de endocarditis con hemocultivos negativos en deterioro; y 3) alta sospecha de tuberculosis miliar o meníngea en un paciente gravemente enfermo (esquema antituberculoso de primera línea tras tomar muestras microbiológicas).",
                            "La cuarta excepción obligatoria es inflamatoria: sospecha clínica de arteritis de células gigantes (>50 años con cefalea temporal reciente, claudicación mandibular, polimialgia reumática o síntomas visuales/amaurosis fugax). Está PROHIBIDO retrasar los corticosteroides (prednisona 40–60 mg/día o metilprednisolona 500–1,000 mg IV/día ante amenaza visual) esperando biopsia temporal, pues el riesgo de ceguera bilateral irreversible es inminente y la histología sigue positiva 1–2 semanas tras iniciarlos.",
                            "En el paciente estable cuyo protocolo completo —incluyendo 18F-FDG PET-TC— resulta negativo, la conducta basada en evidencia es el seguimiento ambulatorio estructurado (revaloración periódica cada 2–4 semanas, bitácora térmica, control sintomático moderado con AINEs si tolera y vigilancia de nuevas pistas). La mayoría experimenta resolución espontánea en semanas o meses sin secuelas, evitando iatrogenia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo del algoritmo diagnóstico de Fiebre de Origen Desconocido (FOD)",
                    "columnas": ["Etapa del algoritmo", "Acciones prioritarias", "Rendimiento / Regla clave"],
                    "filas": [
                        ["Confirmación y Fase 1", "Documentar >=38.3 °C >=3 sem, suspender fármacos no esenciales, reexplorar PDCs, panel basal + 3 hemocultivos + VIH/IGRA/ANA/Rx-USG", "Excluye fiebre medicamentosa, facticia y causas comunes antes de estudios costosos"],
                        ["Estratificación etiológica", "Infecciones (TB extrapulmonar, abscesos, endocarditis CN, brucela) · NIID (ACG >50 a, Still) · Neoplasias (linfoma) · Misceláneos", "En México las infecciones continúan siendo la categoría #1; en >50 años prioriza ACG y linfoma"],
                        ["Fase 2: Imagen funcional", "18F-FDG PET-TC temprano (idealmente sin esteroides >3 d previos y con glucemia controlada)", "Utilidad diagnóstica 50–60 %; altísimo VPN (PET normal predice remisión espontánea)"],
                        ["Fase 3: Biopsia dirigida", "Biopsia excisional ganglionar (NO PAAF), arteria temporal (>50 a), médula ósea (citopenias) o hígado (FA muy alta)", "Enviar siempre muestras en formol (patología) y en fresco (cultivos, BAAR, hongos, PCR)"],
                        ["Terapia empírica", "Abstenerse en estables; solo 4 excepciones: sepsis/choque, endocarditis CN grave, TB miliar grave y ACG con riesgo visual", "Esteroides ciegos destruyen rendimiento de PET-TC y biopsia en linfoma y diseminan TB"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar corticosteroides empíricos antes de realizar un 18F-FDG PET-TC o una biopsia ganglionar en un paciente estable con FOD: enmascara linfomas, genera falsos negativos en vasculitis y puede diseminar una tuberculosis oculta.",
                    "Retrasar el inicio de esteroides a dosis altas en un paciente >50 años con sospecha de arteritis de células gigantes y síntomas visuales mientras se programa la biopsia de arteria temporal.",
                    "Descartar fiebre medicamentosa porque el paciente carece de exantema cutáneo o eosinofilia periférica (ausente en >70 % de los casos).",
                    "Ordenar PAAF en lugar de biopsia excisional ante adenopatías hipermetabólicas sospechosas de linfoma, o pedir paneles de marcadores tumorales (CA-125, CEA) como tamizaje de FOD.",
                ],
                "perlas": [
                    "La definición moderna de FOD prioriza un estándar cualitativo (protocolo mínimo negativo) sobre el viejo conteo rígido de días hospitalarios.",
                    "Un 18F-FDG PET-TC negativo en FOD clásica sin pistas ofrece altísimo VPN y respalda observación ambulatoria segura.",
                    "La arteritis de células gigantes en >50 años puede cursar solo como FOD con VSG muy alta y aortitis en PET-TC, sin cefalea temporal.",
                    "Suspende fármacos no esenciales (incluso iniciados meses atrás): la fiebre medicamentosa suele remitir en 48–72 horas.",
                    "El estándar actual abandona laparotomía ciega y paneles en escopeta: PDCs seriadas + 18F-FDG PET-TC temprano + biopsia excisional dirigida.",
                ],
            },
            "guion": {
                "entrada": "Pocas situaciones ponen a prueba el oficio integral del internista R3 tanto como una fiebre de origen desconocido. En esta lección dejaremos atrás las listas memorísticas y los pedidos en escopeta para construir un algoritmo disciplinado donde las pistas clínicas y el 18F-FDG PET-TC guían cada movimiento.",
                "puentes": [
                    "Comencemos actualizando la definición cualitativa moderna de FOD clásica y diferenciándola de las variantes nosocomial, neutropénica y asociada a VIH.",
                    "Revisemos la distribución etiológica en México y cómo la edad del paciente cambia la probabilidad entre infecciones ocultas, NIID y neoplasias.",
                    "Establezcamos el protocolo de fase uno basado en pistas diagnósticas potenciales y en la detección temprana de fiebre medicamentosa.",
                    "Exploremos ahora el papel transformador del 18F-FDG PET-TC, su alto valor predictivo negativo y los errores técnicos que causan falsos negativos.",
                    "Analicemos cuándo y cómo tomar biopsias dirigidas de máximo rendimiento evitando el error clásico de la PAAF en sospecha de linfoma.",
                    "Cerremos fijando la regla de oro de abstención terapéutica y las únicas cuatro excepciones que justifican tratamiento empírico en FOD.",
                ],
                "cierre": "En fiebre de origen desconocido, tu mejor herramienta no es un antibiótico de amplio espectro sino la disciplina clínica: reexplora, retira fármacos innecesarios, apóyate en el PET-TC antes de usar esteroides y dirige tu biopsia al blanco exacto.",
            },
            "guias": [
                {"nombre": "Haidar G, Singh N — Fever of Unknown Origin (New England Journal of Medicine)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35108471/"},
                {"nombre": "Wright WF, Auwaerter PG — Fever and Fever of Unknown Origin: Review, Recent Advances, and Lingering Dogma (Open Forum Infect Dis)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32462043/"},
                {"nombre": "Kouijzer IJE et al. — EANM/SNMMI Consensus Guideline on 18F-FDG PET/CT in Inflammation and Infection and Fever of Unknown Origin (Eur J Nucl Med Mol Imaging)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29623377/"},
                {"nombre": "Bleeker-Rovers CP et al. — A Prospective Multicenter Study on Fever of Unknown Origin: The Yield of a Structured Diagnostic Protocol (Medicine)", "anio": 2007, "url": "https://pubmed.ncbi.nlm.nih.gov/17220753/"},
            ],
            "tarjetas": [
                card("¿Cómo se define operativamente la Fiebre de Origen Desconocido (FOD) clásica según los criterios cualitativos contemporáneos?", "Fiebre documentada >=38.3 °C en múltiples ocasiones durante >=3 semanas en un huésped inmunocompetente sin diagnóstico tras completar un protocolo diagnóstico mínimo obligatorio estandarizado."),
                card("¿Cuáles son las cuatro variantes clínicas de FOD descritas por Durack y Street?", "FOD clásica (ambulatoria/inmunocompetente >=3 sem), FOD nosocomial (>=3 d hospitalizado sin infección al ingreso), FOD neutropénica (RAN <500/µL >=3 d) y FOD asociada a VIH."),
                card("¿Qué diferencia a la epidemiología de la FOD en México frente a países de Europa occidental y cuáles son las principales causas infecciosas locales?", "En México las infecciones siguen siendo la categoría #1 (25–40 %): tuberculosis extrapulmonar/miliar, abscesos ocultos, endocarditis con hemocultivos negativos, brucelosis y VIH/CMV."),
                card("¿Qué causa inflamatoria no infecciosa (NIID) lidera la FOD en adultos >50 años y cuál en adultos jóvenes?", "En >50 años: arteritis de células gigantes (frecuentemente aortitis subclínica sin cefalea) y polimialgia reumática; en jóvenes: enfermedad de Still del adulto y lupus eritematoso sistémico."),
                card("¿Por qué no debe descartarse fiebre medicamentosa ante ausencia de eosinofilia o exantema y cuánto tarda en ceder al suspender el fármaco?", "La eosinofilia está ausente en >70 % de los casos de fiebre por fármacos (y puede ocurrir meses tras iniciar el agente); suele resolverse en 48 a 72 horas tras suspender el medicamento culpable."),
                card("¿Qué es una 'pista diagnóstica potencial' (PDC) en el algoritmo de FOD?", "Cualquier hallazgo objetivo en historia clínica repetida, exploración física minuciosa o laboratorio basal que permite orientar pruebas diagnósticas dirigidas en vez de baterías indiscriminadas."),
                card("¿Cuál es la utilidad clínica diagnóstica del 18F-FDG PET-TC en FOD tras una fase 1 negativa y en qué tres grupos brilla especialmente?", "Aporta utilidad clínica diagnóstica en 50–60 % de los casos (sensibilidad 85–90 %); destaca en vasculitis de grandes vasos, linfomas e infecciones focales ocultas (espondilodiscitis, abscesos, prótesis)."),
                card("¿Qué significado pronóstico tiene un 18F-FDG PET-TC completamente normal en un paciente estable con FOD clásica?", "Posee un valor predictivo negativo muy elevado: predice una alta probabilidad de remisión espontánea benigna y respalda la observación clínica estrecha sin procedimientos invasivos ciegos."),
                card("¿Cómo afectan los corticosteroides previos y la preparación dietética a la precisión del 18F-FDG PET-TC en FOD?", "Los esteroides administrados >3 días reducen la captación inflamatoria causando falsos negativos en vasculitis y linfomas; para evaluar endocarditis o miocardio se requiere dieta baja en carbohidratos 24 h antes."),
                card("¿Por qué se prefiere biopsia excisional completa sobre PAAF ante un ganglio hipermetabólico en FOD?", "La biopsia excisional preserva la arquitectura ganglionar indispensable para diagnosticar y subclasificar linfomas, y proporciona suficiente tejido fresco para cultivos, BAAR y PCR."),
                card("¿Cuáles son las únicas cuatro excepciones clínicas que justifican iniciar tratamiento empírico en un paciente con FOD sin diagnóstico confirmado?", "1) Sepsis grave/inestabilidad hemodinámica; 2) endocarditis con hemocultivos negativos en deterioro; 3) sospecha alta de tuberculosis miliar/meníngea grave; y 4) sospecha de arteritis de células gigantes con riesgo visual."),
                card("¿Cuál es el pronóstico habitual a largo plazo de los pacientes con FOD clásica que permanecen sin diagnóstico tras estudio completo incluyendo PET-TC?", "Pronóstico generalmente favorable: la mayoría remite espontáneamente en semanas o meses con mortalidad muy baja (<3 %) bajo seguimiento clínico ambulatorio estructurado."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 64 años presenta 5 semanas de fiebre de 38.6 °C, fatiga, pérdida de 4 kg, anemia normocítica y VSG de 105 mm/h. Niega cefalea o claudicación mandibular; hemocultivos, VIH, IGRA, ANA, ANCA y TC toracoabdominopélvica son normales. ¿Cuál es el estudio de mayor rendimiento diagnóstico en este paso?",
                    [
                        "Laparotomía exploradora diagnóstica con toma de múltiples biopsias peritoneales",
                        "18F-FDG PET-TC de cuerpo completo (idealmente antes de administrar corticosteroides)",
                        "Panel de marcadores tumorales séricos (CA-125, CEA, CA 19-9 y alfa-fetoproteína)",
                        "Prueba terapéutica empírica con prednisona 60 mg/día por 14 días para evaluar respuesta térmica",
                    ],
                    1,
                    "En una mujer >50 años con FOD, VSG muy alta y fase 1 negativa, el 18F-FDG PET-TC tiene altísimo rendimiento para detectar vasculitis de grandes vasos (ACG extracraneal), linfoma o foco infeccioso oculto.",
                ),
                preg(
                    "Un paciente hospitalizado desde hace 6 semanas por meningitis traumática resuelta y en tratamiento estable con fenitoína desarrolla fiebre diaria de 38.8 °C durante 10 días con frecuencia cardiaca de 74 lpm, buen estado general, sin exantema, sin eosinofilia y con cultivos/TC normales. ¿Cuál es la intervención diagnóstica inicial más costo-efectiva?",
                    [
                        "Descartar fiebre medicamentosa porque no hay eosinofilia ni rash cutáneo",
                        "Iniciar meropenem más vancomicina empíricos por 14 días",
                        "Sustituir fenitoína por un antiepiléptico alternativo (ej. levetiracetam) y observar resolución térmica en 48–72 horas",
                        "Realizar biopsia hepática percutánea a ciegas",
                    ],
                    2,
                    "Fenitoína es una causa clásica de fiebre medicamentosa con bradicardia relativa; la eosinofilia falta en >70 % de los casos y la retirada supervisada resuelve la fiebre en 48–72 horas.",
                ),
                preg(
                    "Un varón de 68 años con FOD de 4 semanas refiere cefalea bitemporal nueva, dolor al masticar carne y un episodio transitorio de pérdida visual monocular derecha de 5 minutos esta mañana; su VSG es de 96 mm/h. La biopsia de arteria temporal está programada en 4 días. ¿Cuál es la conducta correcta hoy?",
                    [
                        "Diferir esteroides hasta realizar la biopsia dentro de 4 días para no alterar la histopatología",
                        "Esperar un 18F-FDG PET-TC ambulatorio antes de decidir tratamiento",
                        "Iniciar únicamente ácido acetilsalicílico y paracetamol en lo que se opera",
                        "Iniciar de inmediato corticosteroides a dosis altas (metilprednisolona IV por amenaza visual) sin retrasarlos por la biopsia",
                    ],
                    3,
                    "La arteritis de células gigantes con síntomas visuales es una emergencia médica y una de las cuatro excepciones de terapia empírica en FOD; el hallazgo histológico permanece positivo 1–2 semanas tras iniciar esteroides.",
                ),
                preg(
                    "Un paciente de 55 años con FOD clásica tiene protocolo completo de fase 1 negativo y un 18F-FDG PET-TC programado para el viernes; el lunes anterior un médico le prescribió prednisona 40 mg/día 'para bajar la fiebre'. ¿Qué impacto tiene esto sobre el PET-TC?",
                    [
                        "Reduce drásticamente la captación inflamatoria y tumoral (especialmente en vasculitis de grandes vasos y linfomas), provocando falsos negativos",
                        "Aumenta la sensibilidad del PET-TC al resaltar selectivamente las lesiones malignas",
                        "No tiene ningún efecto porque el radiotrazador 18F-FDG es independiente de la respuesta inflamatoria",
                        "Contraindica el PET-TC de forma permanente por riesgo de nefrotoxicidad por contraste",
                    ],
                    0,
                    "Administrar esteroides sistémicos por >3 días suprime la captación de 18F-FDG en paredes arteriales inflamadas y tejidos linfoides, degradando seriamente la sensibilidad del estudio.",
                ),
                preg(
                    "Un hombre de 49 años con FOD de 7 semanas, pérdida de 7 kg, sudoración nocturna y anemia normocítica presenta en TC y PET-TC un conglomerado ganglionar cervical posterior de 2.5 cm altamente hipermetabólico. ¿Qué procedimiento diagnóstico debes indicar?",
                    [
                        "Aspiración con aguja fina (PAAF) ambulatoria como método definitivo",
                        "Biopsia excisional completa del ganglio, dividiendo la muestra para histopatología/inmunohistoquímica (formol) y microbiología/BAAR/PCR (fresco)",
                        "Repetir hemocultivos y observar 3 meses más sin biopsia",
                        "Iniciar esquema antituberculoso empírico sin muestra histológica",
                    ],
                    1,
                    "La biopsia excisional preserva la arquitectura tisular esencial para diagnosticar linfoma y simultáneamente permite cultivos y PCR para tuberculosis ganglionar u hongos.",
                ),
                preg(
                    "Una mujer de 41 años con FOD clásica de 8 semanas, clínicamente estable y sin pérdida ponderal significativa, completa el protocolo de fase 1, serologías dirigidas, TC contrastada y 18F-FDG PET-TC, resultando absolutamente todo normal. ¿Cuál es la conducta respaldada por la evidencia prospectiva?",
                    [
                        "Realizar biopsia ciega de médula ósea, hígado y arteria temporal la misma semana",
                        "Iniciar un ciclo empírico de ceftriaxona más doxiciclina y prednisona durante 4 semanas",
                        "Explicar el excelente pronóstico asociado a un PET-TC negativo y mantener seguimiento ambulatorio estructurado con reevaluación clínica periódica",
                        "Hospitalizar indefinidamente hasta encontrar un diagnóstico etiológico",
                    ],
                    2,
                    "Un 18F-FDG PET-TC completamente normal en un paciente estable sin pistas tiene un alto VPN y predice remisión espontánea en la mayoría de los casos con muy baja mortalidad.",
                ),
                preg(
                    "Un varón de 58 años con prótesis valvular aórtica biológica presenta 4 semanas de febrícula, pérdida ponderal y anemia; recibió amoxicilina ambulatoria por 7 días antes del ingreso y sus tres sets de hemocultivos resultaron negativos. Además de ecocardiografía transesofágica, ¿qué patógenos zoonóticos fastidiosos deben estudiarse por serología/PCR?",
                    [
                        "Mycoplasma genitalium y Chlamydia trachomatis",
                        "Vibrio cholerae y Shigella sonnei",
                        "Clostridioides difficile y Helicobacter pylori",
                        "Coxiella burnetii (fiebre Q), Bartonella spp. y Brucella spp.",
                    ],
                    3,
                    "En endocarditis con hemocultivos negativos (particularmente con exposición antibiótica previa o válvula protésica), Coxiella burnetii, Bartonella y Brucella son causas obligadas de estudio dirigido.",
                ),
                preg(
                    "¿Qué hallazgo semiológico y paraclínico orienta específicamente hacia fiebre facticia o simulada durante el abordaje inicial de una presunta FOD?",
                    [
                        "Picos febriles extremos (>41 °C) sin taquicardia ni sudoración en la defervescencia, con VSG/PCR normales y temperatura urinaria normal en orina recién emitida",
                        "Fiebre vespertina de 38.8 °C con VSG de 95 mm/h, PCR elevada y pérdida de 8 kg",
                        "Fiebre persistente con bradicardia relativa y hepatomegalia dolorosa",
                        "Fiebre cotidiana con ferritina de 5,000 ng/mL y leucocitosis neutrofílica",
                    ],
                    0,
                    "La disociación entre picos térmicos extremos, ausencia de respuesta autonómica/inflamatoria (VSG/PCR normales) y temperatura urinaria normal desenmascara la fiebre facticia.",
                ),
            ],
            "caso": {
                "titulo": "Consulta de Medicina Interna R3: 5 semanas de fiebre y el valor del PET-TC",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 62 años, previamente sana, referida por 5 semanas de fiebre diaria de 38.5–38.8 °C, fatiga y pérdida de 5 kg. Niega cefalea temporal, claudicación mandibular, tos, síntomas urinarios o viajes recientes; toma únicamente amlodipino desde hace 6 años. Exploración física sin adenopatías palpables, soplos ni organomegalias. Fase 1 completa: Hb 10.4 g/dL normocítica, VSG 98 mm/h, PCR 84 mg/L, PFH/LDH/EGO normales, 3 sets de hemocultivos negativos, VIH/VHB/VHC/IGRA/ANA/ANCA negativos y TC toracoabdominopélvica contrastada sin lesiones focales. ¿Cuál es el siguiente paso diagnóstico óptimo?",
                        "opciones": [
                            {"t": "Solicitar 18F-FDG PET-TC de cuerpo completo sin administrar corticosteroides previos para localizar inflamación oculta (ej. vasculitis de grandes vasos o linfoma)", "ok": True, "ir": "n2", "fb": "Decisión basada en evidencia: en una paciente >50 años con FOD, VSG muy alta y fase 1 negativa, el 18F-FDG PET-TC temprano tiene rendimiento de 50–60 % y evita biopsias ciegas."},
                            {"t": "Iniciar prednisona 50 mg/día empíricamente por 10 días y luego solicitar el PET-TC si no cede la fiebre", "ok": False, "ir": "n1", "fb": "Error metodológico: dar esteroides en una paciente estable sin amenaza visual destruye la sensibilidad del PET-TC y puede enmascarar un linfoma o reactivar tuberculosis."},
                            {"t": "Solicitar panel de marcadores tumorales (CA-125, CEA, CA 19-9) y antibióticos empíricos con ceftriaxona más doxiciclina", "ok": False, "ir": "n1", "fb": "Los marcadores tumorales no sirven para tamizar FOD (generan falsos positivos por inflamación) y los antibióticos ciegos en una paciente estable no están justificados."},
                        ],
                    },
                    "n2": {
                        "texto": "El 18F-FDG PET-TC muestra captación lineal intensa, homogénea y circunferencial en la pared de la aorta torácica ascendente, arco aórtico y ambas arterias subclavias (grado 3, mayor a la captación hepática), sin adenopatías hipermetabólicas ni focos infecciosos. ¿Cuál es el diagnóstico confirmado por imagen funcional?",
                        "opciones": [
                            {"t": "Ateroesclerosis calcificada benigna normal para su edad sin relación con la fiebre", "ok": False, "ir": "n2", "fb": "Incorrecto: la ateroesclerosis produce captación parcheada leve (grado 1), nunca captación lineal circunferencial intensa mayor a la hepática."},
                            {"t": "Vasculitis de grandes vasos — arteritis de células gigantes de predominio extracraneal (aortitis)", "ok": True, "ir": "n3", "fb": "Diagnóstico de precisión: hasta 20–30 % de los pacientes con ACG debutan como FOD sin síntomas craneales y se diagnostican gracias a la aortitis en el 18F-FDG PET-TC."},
                            {"t": "Endocarditis infecciosa aórtica con hemocultivos negativos", "ok": False, "ir": "n2", "fb": "La captación compromete extensamente la pared de la aorta y arterias subclavias de forma simétrica y lineal, patrón patognomónico de vasculitis de grandes vasos."},
                        ],
                    },
                    "n3": {
                        "texto": "Confirmada la arteritis de células gigantes extracraneal (sin síntomas visuales actuales), ¿cuál es el manejo terapéutico apropiado y qué estrategia ahorradora de esteroides debe considerarse según guías actuales?",
                        "opciones": [
                            {"t": "Observación sin tratamiento porque no presenta cefalea ni pérdida visual", "ok": False, "ir": "n3", "fb": "Peligroso: la ACG extracraneal sin tratamiento conlleva alto riesgo de complicaciones isquémicas, pérdida visual tardía y aneurismas/disección aórtica."},
                            {"t": "Iniciar esquema antituberculoso de 4 fármacos por 6 meses para cubrir aortitis tuberculosa", "ok": False, "ir": "n3", "fb": "No hay sustento clínico ni microbiológico para aortitis tuberculosa (que suele ser focal/saculiforme, no lineal difusa subclavia bilateral)."},
                            {"t": "Iniciar prednisona oral 40–60 mg/día con descenso gradual supervisado, evaluar tocilizumab (anti-IL-6R) como ahorrador de esteroides y vigilar profilaxis ósea/PJP según duración", "ok": True, "ir": "fin", "fb": "Manejo terapéutico actualizado de ACG extracraneal: remisión rápida, prevención de recaídas con tocilizumab y prevención de toxicidad esteroidea."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con maestría clínica. Resististe la tentación de prescribir esteroides ciegos, utilizaste el 18F-FDG PET-TC en el momento óptimo y diagnosticaste una arteritis de células gigantes extracraneal que la TC convencional había pasado por alto.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 5: Programas de optimización de uso de antimicrobianos (PROA)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b2-proa-optimizacion-antimicrobianos",
            "numero": 5,
            "anio": "R3",
            "bloque": 2,
            "titulo": "Programas de optimización de uso de antimicrobianos (PROA)",
            "subtitulo": "Farmacocinética/farmacodinamia antibiótica, terapia secuencial IV a oral y control de infecciones hospitalarias",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Arquitectura de los PROA (PAF vs preautorización), optimización PK/PD, terapia secuencial IV a oral (OVIVA/POET), métricas DOT/DDD y control de IAAS",
            "preguntaInicial": "Un varón de 38 años politraumatizado en UCI con depuración de creatinina estimada de 165 mL/min recibe piperacilina-tazobactam en bolos de 30 minutos por neumonía por Pseudomonas aeruginosa (CMI limítrofe de 16 mcg/mL) sin mejoría clínica: ¿qué fenómeno farmacocinético está causando fracaso terapéutico y cómo optimizas el índice PK/PD y la estrategia PROA?",
            "resumen": {
                "intro": "Alrededor de 30 a 50 % de las prescripciones antibióticas hospitalarias son innecesarias, excesivamente prolongadas o subóptimas en espectro y dosis, acelerando la resistencia antimicrobiana, las infecciones por Clostridioides difficile y la toxicidad farmacológica. Los Programas de Optimización de Uso de Antimicrobianos (PROA) —integrados con PK/PD clínica, terapia secuencial IV→VO y control de IAAS— constituyen una responsabilidad diaria del internista R3 en piso y urgencias.",
                "secciones": [
                    {
                        "titulo": "1. Arquitectura multidisciplinaria e intervenciones núcleo de los PROA",
                        "rotulos": [
                            "Elementos esenciales y equipo multidisciplinario (CDC/IDSA/OMS)",
                            "Auditoría prospectiva con retroalimentación frente a preautorización",
                            "Pausa antibiótica a las 48–72 horas y handshake stewardship",
                            "Antibiograma acumulativo local y guías sindromáticas",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-proa-pkpd",
                            "Pilares operativos de un PROA hospitalario: intervenciones medulares, optimización PK/PD, conversión IV-VO y control de IAAS.",
                        ),
                        "puntos": [
                            "Un Programa de Optimización de Uso de Antimicrobianos (PROA) busca mejorar los desenlaces clínicos del paciente, minimizar eventos adversos (toxicidad, disbiosis, C. difficile), frenar la selección de bacterias MDR y contener costos sanitarios. Según los Elementos Esenciales de los CDC y las guías IDSA/SHEA, el equipo núcleo integra liderazgo médico (infectólogo o internista capacitado), químico farmacéutico clínico en infectología, microbiólogo clínico, epidemiólogo de control de infecciones y soporte informático-gerencial con autoridad y tiempo protegido.",
                            "Las dos intervenciones medulares con mayor evidencia son la auditoría prospectiva con retroalimentación (PAF) y la preautorización restrictiva. La preautorización exige aval previo para agentes restringidos (carbapenémicos, linezolid, daptomicina, nuevos beta-lactámicos), reduciendo rápido el consumo pero arriesgando retrasos en sepsis o el efecto 'globo apretado' hacia otros fármacos amplios no restringidos. La PAF revisa órdenes activas a 48–72 horas con asesoría colaborativa: preserva autonomía, transforma la cultura clínica y optimiza desescalamiento y duración.",
                            "La 'pausa antibiótica' estructurada a 48–72 horas (antibiotic time-out) que el R3 lidera en cada pase de visita responde cuatro preguntas obligatorias: ¿persiste una infección bacteriana confirmada o probable?, ¿hay cultivos para desescalar a espectro estrecho?, ¿cumple criterios para pasar a vía oral? y ¿cuál es la fecha exacta de término? El 'handshake stewardship' presencial (revisión directa en piso sin barreras burocráticas) logra reducciones sostenidas de consumo sin fricción asistencial.",
                            "Dos herramientas estructurales amplifican el impacto diario: la elaboración anual del antibiograma acumulativo institucional conforme al estándar CLSI M39 (excluyendo aislados duplicados y separando UCI de pisos generales para guiar terapias empíricas locales) y el reporte selectivo o en cascada por microbiología, que oculta inicialmente carbapenémicos o fluoroquinolonas cuando el aislado es plenamente sensible a agentes de espectro estrecho.",
                        ],
                    },
                    {
                        "titulo": "2. Farmacocinética y farmacodinamia (PK/PD) aplicada a la cama del paciente",
                        "rotulos": [
                            "Índices maestros: %fT>CMI, Cmax/CMI y fAUC0-24/CMI",
                            "Infusión extendida o continua en beta-lactámicos (BLING III)",
                            "Monitoreo bayesiano de vancomicina y aminoglucósidos diarios",
                            "Trampas PK en el paciente crítico: tercer espacio y ARC",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-fod-pet-proa",
                            "Esquema práctico de índices PK/PD antibióticos, administración en infusión extendida y optimización prescriptiva en PROA.",
                        ),
                        "puntos": [
                            "La eficacia bactericida y la supresión de resistencia emergente dependen de acoplar la exposición farmacocinética a la CMI mediante tres índices PK/PD maestros: 1) dependientes del tiempo (%fT>CMI: fracción del intervalo con concentración libre sobre la CMI —beta-lactámicos: penicilinas, cefalosporinas, carbapenémicos y aztreonam—); 2) dependientes de concentración (Cmax/CMI: pico sobre CMI —aminoglucósidos y daptomicina—); y 3) dependientes de exposición acumulada (fAUC0-24/CMI —vancomicina, fluoroquinolonas, linezolid y tigeciclina—).",
                            "En pacientes graves con sepsis, choque séptico o patógenos con CMI limítrofe, administrar beta-lactámicos antipseudomónicos (piperacilina-tazobactam, cefepime, meropenem) con dosis de carga rápida seguida de infusión extendida (3–4 horas) o infusión continua maximiza %fT>CMI (buscando 100 % fT>CMI o >4×CMI en UCI). El ensayo multicéntrico BLING III y su metaanálisis (2024) confirmaron reducción significativa de mortalidad a 90 días y mayor curación frente a bolos intermitentes.",
                            "En aminoglucósidos (amikacina, gentamicina), la dosis única diaria alta maximiza la razón Cmax/CMI (>8–10), aprovecha el efecto posantibiótico prolongado y reduce nefrotoxicidad al saturar la recaptación cortical renal. En vancomicina para infecciones graves por SARM, el consenso ASHP/IDSA 2020 abandonó los niveles valle fijos de 15–20 mcg/mL en favor del monitoreo guiado por razón AUC0-24/CMI de 400 a 600 mediante software bayesiano o dos niveles (pico y valle).",
                            "Dos fenómenos del paciente crítico causan subdosificación fatal con antibióticos hidrofílicos (beta-lactámicos, aminoglucósidos, vancomicina): la expansión masiva del volumen de distribución por fuga capilar y reanimación hídrica (exigiendo SIEMPRE dosis de carga completa sin ajuste renal inicial) y la depuración renal aumentada (ARC: depuración de creatinina >130 mL/min en jóvenes con trauma, quemaduras, sepsis temprana o hemorragia subaracnoidea), que obliga a emplear dosis máximas e infusión extendida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 36 años con TCE y neumonía nosocomial por P. aeruginosa (CMI meropenem 2 mcg/mL) tiene creatinina 0.55 mg/dL y depuración medida de 175 mL/min. ¿Por qué falla meropenem 1 g en bolo c/8 h y qué ajuste aplicar?",
                            "respuesta": "Tiene depuración renal aumentada (ARC >130 mL/min), desplomando el %fT>CMI. Requiere dosis de carga seguida de meropenem 2 g IV c/8 h en infusión extendida de 3 horas (o infusión continua) para mantener concentraciones libres sobre la CMI.",
                        },
                    },
                    {
                        "titulo": "3. Terapia secuencial intravenosa a oral (IV→VO) y duraciones acortadas",
                        "rotulos": [
                            "Criterios clínicos de seguridad para conversión IV a VO",
                            "Antibióticos orales de alta biodisponibilidad (>80–90 %)",
                            "Derribando dogmas: ensayos OVIVA, POET y bacteriemia BGN",
                            "Cursos cortos basados en ECA (el lema 'más corto es mejor')",
                        ],
                        "puntos": [
                            "Pasar tempranamente de IV a VO reduce complicaciones de catéteres, estancia hospitalaria y costos sin perder eficacia. Los cuatro criterios de seguridad son: 1) estabilidad hemodinámica y mejoría clínica; 2) afebril 24–48 h; 3) tubo digestivo funcional (sin vómito, íleo, malabsorción ni choque); y 4) agente oral activo con buena penetración tisular.",
                            "Varios antimicrobianos tienen biodisponibilidad oral >80–95 %, equivalente a IV: fluoroquinolonas (separadas de calcio, hierro, magnesio o antiácidos), linezolid (~100 %), metronidazol (~100 %), TMP-SMX (>90 %), doxiciclina (>90 %), clindamicina (~90 %), rifampicina y fluconazol (>90 %). Mantenerlos IV en pacientes que toleran vía oral es un blanco prioritario inmediato de cualquier PROA.",
                            "Tres ensayos derribaron el dogma de semanas obligatorias IV: OVIVA (NEJM 2019) demostró no inferioridad de terapia oral temprana (<=7 días) en infecciones osteoarticulares complejas; POET (NEJM 2019) validó el cambio oral combinado tras >=10 días IV en endocarditis izquierda estable seleccionada (estreptococos, E. faecalis, S. aureus, SCoN); y múltiples ECA respaldan pasar a VO a los 3–5 días en bacteriemia BGN no complicada con control de foco.",
                            "Cada día antibiótico innecesario suma ~4 % de eventos adversos (C. difficile, resistencia, LRA). Los ECA respaldan cursos cortos con buena respuesta y control de foco: NAC (3–5 días), NAVM (7 días), pielonefritis y bacteriemia BGN no complicada (7 días), celulitis no purulenta (5 días) e infección intraabdominal complicada con control del foco (4 días exactos, ensayo STOP-IT).",
                        ],
                    },
                    {
                        "titulo": "4. Diagnostic Stewardship, procalcitonina y des-etiquetado de alergia a penicilina",
                        "rotulos": [
                            "Evitar cultivos innecesarios y NO tratar colonización",
                            "Uso basado en evidencia de procalcitonina (suspender, no retrasar)",
                            "Impacto clínico de la falsa etiqueta de alergia a penicilina",
                            "Escala PEN-FAST y reactividad cruzada por cadena lateral R1",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b2-svg-proa-pkpd",
                            "Algoritmo de Diagnostic Stewardship, uso racional de procalcitonina y estratificación de alergia a penicilina con PEN-FAST.",
                        ),
                        "puntos": [
                            "La optimización diagnóstica (Diagnostic Stewardship) actúa corriente arriba del PROA evitando pruebas mal indicadas que detonan cascadas antibióticas inútiles. La bacteriuria asintomática NO debe tamizarse ni tratarse en adultos mayores, diabéticos, portadores de sonda Foley ni previo a artroplastia; existen solo dos indicaciones claras de tratamiento: el embarazo y antes de procedimientos urológicos invasivos con trauma mucoso (p. ej. RTU de próstata). Tampoco deben cultivarse úlceras crónicas sin celulitis ni secreciones traqueales sin neumonía.",
                            "La procalcitonina (PCT) apoya el desescalamiento dentro de su ventana exacta: su mejor respaldo por ensayos clínicos radica en SUSPENDER antibióticos en infecciones respiratorias bajas y sepsis en UCI cuando desciende >=80 % desde su valor pico o cae <0.5 ng/mL (<0.25 ng/mL en NAC) junto con mejoría clínica. Jamás uses una PCT inicial baja para retrasar antibióticos en choque séptico ni para acortar endocarditis, osteomielitis o abscesos no drenados.",
                            "Alrededor de 10 % de los pacientes hospitalizados portan la etiqueta de 'alérgico a penicilina', pero >90–95 % NO presentan verdadera alergia mediada por IgE al evaluarse formalmente. Esta falsa etiqueta conlleva un costo clínico demostrado: sustituye beta-lactámicos de primera línea por vancomicina, aztreonam, clindamicina o fluoroquinolonas, elevando fallas en bacteriemia por SAMS, infecciones de sitio quirúrgico, lesión renal aguda, infección por C. difficile y selección de SARM/ERV.",
                            "La regla clínica validada PEN-FAST (máximo 5 puntos) estratifica el riesgo real: episodio en los últimos <=5 años (2 puntos), anafilaxia o angioedema (2), reacción cutánea grave SCAR como Stevens-Johnson/NET/DRESS (2) y necesidad de tratamiento (1). PEN-FAST <3 (VPN >96 %) permite un reto oral directo supervisado con amoxicilina (ensayo PALACE) para des-etiquetar con seguridad. La reactividad cruzada con cefalosporinas depende de la cadena lateral R1 y NO del anillo beta-lactámico: cefazolina (R1 única) es segura salvo SCAR grave.",
                        ],
                    },
                    {
                        "titulo": "5. Métricas de evaluación de un PROA: consumo, proceso y desenlaces",
                        "rotulos": [
                            "DOT (Days of Therapy) frente a DDD (Defined Daily Dose)",
                            "Indicador SAAR ajustado por complejidad hospitalaria",
                            "Indicadores de proceso y calidad prescriptiva",
                            "Métricas de desenlaces clínicos, microbiológicos y seguridad",
                        ],
                        "puntos": [
                            "Todo PROA maduro mide sistemáticamente su impacto con dos métricas de consumo estandarizadas por 1,000 días-paciente: los Días de Terapia (DOT, donde cada antibiótico administrado al menos una vez en un día calendario cuenta como 1 DOT) y las Dosis Diarias Definidas (DDD de la OMS, basada en gramos totales divididos entre la dosis estándar de mantenimiento en adulto).",
                            "Las guías IDSA/SHEA y los CDC prefieren DOT sobre DDD en hospitales porque no se distorsiona por ajustes renales, obesidad ni pediatría, y evita penalizar la optimización PK/PD (duplicar meropenem o usar dosis altas de ampicilina-sulbactam infla artificialmente las DDD aunque los días reales de exposición no cambien). Aunque el DOT suma días de terapia combinada (2 fármacos × 5 días = 10 DOT), refleja fielmente la presión ecológica total.",
                            "Para comparar justamente el consumo entre unidades u hospitales de distinta complejidad (como una UCI oncológica frente a un piso general), la red NHSN de los CDC usa la Razón Estandarizada de Administración Antimicrobiana (SAAR = DOT observados / DOT predichos por modelo de riesgo): SAAR >1.0 indica consumo mayor al esperado y dispara auditorías focalizadas; SAAR <1.0 refleja uso más conservador (vigilando siempre no incurrir en subtratamiento).",
                            "Un PROA integral vincula el consumo con métricas de proceso (adherencia a guías empíricas locales, tasa de desescalamiento a 72 horas, conversión IV→VO oportuna y cumplimiento de profilaxis quirúrgica) y desenlaces clínicos y de seguridad: incidencia hospitalaria de Clostridioides difficile (el indicador más sensible del PROA), tendencia de resistencias en el antibiograma institucional, días de estancia, reingresos a 30 días y mortalidad hospitalaria sin exceso de recaídas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Medicina Interna cambia cefepime de 1 g c/12 h a 2 g c/8 h en infusión extendida durante los mismos 7 días para optimizar %fT>CMI en sepsis. ¿Cómo impacta esto a las DDD frente al DOT?",
                            "respuesta": "El consumo en DDD se triplica (de 2 g/d a 6 g/d, simulando sobreuso), mientras el DOT permanece idéntico (7 días de terapia). Por eso IDSA y CDC prefieren DOT en hospitales.",
                        },
                    },
                    {
                        "titulo": "6. Control de infecciones hospitalarias (IAAS) y su sinergia con el PROA",
                        "rotulos": [
                            "Sinergia indivisible entre PROA y prevención de IAAS",
                            "Precauciones estándar y por mecanismos de transmisión",
                            "Paquetes preventivos (bundles) de dispositivos invasivos",
                            "Abordaje estructurado de un brote intrahospitalario",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b2-fod-pet-proa",
                            "Integración entre control de IAAS (precauciones de aislamiento, bundles preventivos y manejo de brotes) y estrategias PROA.",
                        ),
                        "puntos": [
                            "PROA y Control de Infecciones (UVEH en México) son indivisibles: el PROA frena la presión selectiva sobre MDR y C. difficile, mientras el control de infecciones corta la transmisión cruzada por manos, dispositivos y superficies. Ninguno contiene brotes de CRE, CRAB o C. auris por separado.",
                            "Sobre las precauciones estándar (cinco momentos de higiene de manos OMS), existen tres aislamientos: 1) Contacto (bata, guantes y equipo exclusivo en MDR/CRE/CRAB/SARM/ERV, C. auris y C. difficile; en C. difficile y norovirus el alcohol gel NO mata esporas y exige agua, jabón e hipoclorito/esporicidas); 2) Gotas (mascarilla quirúrgica a <1–2 m en influenza, meningococo, tosferina); y 3) Vía aérea (cuarto con presión negativa >=12 recambios/h y N95 en TB pulmonar/laríngea, sarampión y varicela/zóster diseminado).",
                            "Las IAAS se previenen con bundles 'todo o nada': CVC (higiene de manos, barrera estéril máxima, clorhexidina 2 % alcohólica, evitar femoral, retiro diario), NAVM (cabecera 30–45°, pausa diaria de sedación y prueba de ventilación espontánea, aseo oral) e IVU por sonda (indicación estricta, sistema cerrado y retiro temprano).",
                            "Ante un brote hospitalario (>=2 casos relacionados de K. pneumoniae NDM o C. auris), notifica de inmediato a Epidemiología Hospitalaria para confirmar diagnóstico, definir caso, trazar curva epidémica y mapa de camas, cohortizar pacientes y personal exclusivo, tamizar contactos (hisopado rectal en CRE; axilar/inguinal en C. auris), auditar higiene de manos y aplicar desinfección esporicida.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo de PROA, optimización PK/PD, duraciones cortas y aislamientos",
                    "columnas": ["Dominio PROA", "Estándar basado en evidencia", "Aplicación inmediata del R3"],
                    "filas": [
                        ["PK/PD Beta-lactámicos", "%fT>CMI (BLING III: infusión extendida/continua tras carga)", "Usar infusión de 3–4 h en sepsis/UCI y dosis máximas en ARC (>130 mL/min)"],
                        ["PK/PD Vancomicina / Aminoglucósidos", "Vancomicina: AUC/CMI 400–600; Aminoglucósidos: Cmax/CMI", "Monitoreo bayesiano en SARM; dosis única diaria en aminoglucósidos"],
                        ["Terapia secuencial IV->VO", "Estable, afebril 24–48 h, tubo digestivo íntegro (OVIVA/POET)", "Cambiar temprano quinolonas, linezolid, TMP-SMX, metronidazol, fluconazol"],
                        ["Duraciones acortadas (ECA)", "NAC 3–5 d · NAVM 7 d · Bacteriemia BGN 7 d · IAI foco controlado 4 d", "Documentar fecha exacta de término en la pausa antibiótica de 48–72 h"],
                        ["Alergia a penicilina", "Escala PEN-FAST (<3 puntos = bajo riesgo) + cadena R1", "Reto oral directo en PEN-FAST <3; cefazolina segura salvo SCAR grave"],
                        ["Métricas y Control IAAS", "DOT/1,000 d-p, SAAR, tasa de C. difficile; contacto/gotas/aérea", "Agua y jabón + cloro en C. difficile; N95 + presión negativa en TB/sarampión"],
                    ],
                },
                "banderas_rojas": [
                    "Utilizar soluciones de alcohol gel en lugar de lavado mecánico con agua y jabón tras atender a un paciente con infección por Clostridioides difficile: el alcohol no destruye esporas bacterianas.",
                    "Tratar rutinariamente bacteriuria asintomática en pacientes ancianos, diabéticos o con sonda vesical permanente fuera de embarazo o procedimiento urológico con sangrado mucoso.",
                    "Retrasar el inicio de antibióticos empíricos en un paciente con choque séptico basándose en un resultado inicial bajo de procalcitonina.",
                    "Evitar innecesariamente cefazolina en profilaxis quirúrgica o infecciones por SAMS por un antecedente vago de 'alergia a penicilina' infantil no grave sin aplicar PEN-FAST ni considerar la cadena lateral R1 única.",
                ],
                "perlas": [
                    "PAF y pausa antibiótica a 48–72 h son el motor del PROA: evalúan diagnóstico, cultivos, cambio a VO y fecha exacta de término.",
                    "En sepsis grave (ensayo BLING III), dosis de carga más infusión extendida o continua de beta-lactámicos maximiza %fT>CMI y reduce mortalidad.",
                    "OVIVA, POET y STOP-IT (4 días en IAI controlada) confirman que terapias más cortas y orales seleccionadas son igual de eficaces y más seguras.",
                    "PEN-FAST <3 identifica muy bajo riesgo de alergia a penicilina apto para reto oral directo con amoxicilina, eliminando etiquetas perjudiciales.",
                    "DOT/1,000 días-paciente supera a DDD porque no se distorsiona por ajustes renales, pediatría ni dosis altas optimizadas por PK/PD.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el segundo bloque de Medicina Interna R3 con el arma estratégica que preserva el futuro de toda la infectología: los Programas de Optimización de Uso de Antimicrobianos. Hoy dominarás la farmacocinética al pie de la cama, la conversión temprana a vía oral, el des-etiquetado de alergia a penicilina y el control de infecciones hospitalarias.",
                "puentes": [
                    "Iniciemos revisando la arquitectura multidisciplinaria de un PROA, las diferencias entre preautorización y auditoría prospectiva, y la pausa de 48–72 horas.",
                    "Apliquemos ahora los principios de farmacocinética y farmacodinamia en el paciente crítico, desde las infusiones extendidas hasta la depuración renal aumentada.",
                    "Analicemos los criterios seguros de terapia secuencial intravenosa a oral y los ensayos históricos OVIVA, POET y STOP-IT que acortaron nuestras duraciones.",
                    "Exploremos la optimización diagnóstica, el papel exacto de la procalcitonina y cómo derribar falsas alergias a penicilina usando PEN-FAST.",
                    "Revisemos cómo medir el éxito real de un PROA comparando DOT frente a DDD, el indicador SAAR y la vigilancia de Clostridioides difficile.",
                    "Cerremos conectando el PROA con el control de infecciones hospitalarias, las precauciones de aislamiento y la respuesta inmediata ante brotes.",
                ],
                "cierre": "Cada vez que desescalas un carbapenémico, pasas un fármaco a vía oral, acortas un curso innecesario o retiras una sonda Foley a tiempo, estás ejerciendo infectología de élite y protegiendo a tus pacientes actuales y futuros.",
            },
            "guias": [
                {"nombre": "Barlam TF et al. — Implementing an Antibiotic Stewardship Program: Guidelines by the Infectious Diseases Society of America and the Society for Healthcare Epidemiology of America (Clin Infect Dis)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27080992/"},
                {"nombre": "Dulhunty JM et al. — Continuous vs Intermittent Beta-Lactam Antibiotic Infusions in Critically Ill Patients With Sepsis: The BLING III Randomized Clinical Trial (JAMA)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38864155/"},
                {"nombre": "Li HK et al. — Oral versus Intravenous Antibiotics for Bone and Joint Infection: The OVIVA Randomized Trial (N Engl J Med)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30699315/"},
                {"nombre": "Iversen K et al. — Partial Oral versus Intravenous Antibiotic Treatment of Endocarditis: The POET Trial (N Engl J Med)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30152252/"},
                {"nombre": "Copaescu AM et al. — Efficacy of a Clinical Decision Rule (PEN-FAST) to Enable Direct Oral Challenge in Patients With Low-Risk Penicillin Allergy: The PALACE Randomized Clinical Trial (JAMA Intern Med)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37459086/"},
            ],
            "tarjetas": [
                card("¿Qué diferencia a la auditoría prospectiva con retroalimentación (PAF) de la preautorización restrictiva en un PROA?", "Preautorización restringe el despacho antes de iniciar (impacto inmediato en consumo pero riesgo de retraso o efecto globo); PAF revisa a las 48–72 h con retroalimentación colaborativa (mejor aceptación cultural y desescalamiento sostenido)."),
                card("¿Cuáles son las cuatro preguntas obligatorias de la 'pausa antibiótica' (antibiotic time-out) a las 48–72 horas?", "1) ¿Se confirma infección bacteriana?; 2) ¿Hay cultivos para desescalar a espectro estrecho?; 3) ¿Cumple criterios de conversión a vía oral?; y 4) ¿Cuál es la fecha exacta de término del esquema?"),
                card("¿Cuál es el índice PK/PD maestro de beta-lactámicos, aminoglucósidos y vancomicina respectivamente?", "Beta-lactámicos: %fT>CMI (infusión extendida/continua tras carga); Aminoglucósidos: Cmax/CMI (dosis única diaria); Vancomicina: fAUC0-24/CMI (meta 400–600 mediante monitoreo bayesiano)."),
                card("¿Qué es la depuración renal aumentada (ARC) en pacientes críticos y cómo altera la prescripción de beta-lactámicos?", "Depuración de creatinina >130 mL/min (frecuente en jóvenes con trauma, quemaduras o sepsis temprana); acelera la eliminación renal causando subdosificación y exige dosis máximas con infusión extendida/continua."),
                card("¿Qué antimicrobianos orales poseen biodisponibilidad >80–95 % equivalente a la vía IV para terapia secuencial temprana?", "Fluoroquinolonas (evitando cationes divalentes), linezolid, metronidazol, trimetoprim-sulfametoxazol, doxiciclina, clindamicina, rifampicina y fluconazol."),
                card("¿Qué demostraron los ensayos clínicos OVIVA, POET y STOP-IT en optimización de terapia antimicrobiana?", "OVIVA: terapia oral temprana no inferior a IV prolongada en infecciones osteoarticulares; POET: paso a VO tras >=10 d IV seguro en endocarditis izquierda estable seleccionada; STOP-IT: 4 días exactos bastan en IAI tras control adecuado de foco."),
                card("¿Cuáles son las únicas dos indicaciones clínicas establecidas para tratar una bacteriuria asintomática?", "1) Embarazo (prevención de pielonefritis y parto pretérmino); y 2) previo a procedimientos urológicos invasivos con sangrado mucoso esperado (ej. RTU de próstata)."),
                card("¿Cuál es el uso correcto respaldado por evidencia de la procalcitonina (PCT) en sepsis e infecciones respiratorias?", "Guiar la SUSPENSIÓN temprana de antibióticos cuando cae >=80 % del pico o <0.5 ng/mL (<0.25 en NAC) junto con mejoría clínica; nunca debe usarse para retrasar el inicio en choque séptico."),
                card("¿Qué variables evalúa la escala PEN-FAST y qué conducta habilita un puntaje <3 (ensayo PALACE)?", "Alergia <=5 años (2 pts), anafilaxia/angioedema (2 pts), reacción cutánea grave SCAR (2 pts) y necesidad de tratamiento (1 pt). Un puntaje <3 (bajo riesgo, VPN >96 %) permite reto oral directo supervisado con amoxicilina."),
                card("¿Por qué cefazolina puede administrarse con seguridad en la mayoría de los pacientes con historia de alergia a penicilina?", "La reactividad cruzada depende de la similitud de la cadena lateral R1 y no del anillo beta-lactámico; cefazolina posee una cadena lateral R1 única que no comparte con penicilinas (exceptuando siempre reacciones graves tipo SSJ/NET/DRESS)."),
                card("¿Por qué los CDC e IDSA prefieren DOT (Days of Therapy) sobre DDD (Defined Daily Dose) para evaluar el consumo en un PROA hospitalario?", "DOT no se distorsiona por ajustes renales, población pediátrica ni esquemas de dosis altas optimizados por PK/PD (que inflan artificialmente las DDD aunque los días de exposición sean idénticos)."),
                card("¿Qué medida específica de higiene de manos y desinfección ambiental es obligatoria en precauciones de contacto por Clostridioides difficile?", "Lavado mecánico con agua y jabón (el alcohol gel NO destruye esporas) y desinfección ambiental con productos esporicidas (hipoclorito de sodio), además de bata y guantes desechables."),
            ],
            "preguntas": [
                preg(
                    "Un paciente en UCI con choque séptico por Pseudomonas aeruginosa sensible a cefepime (CMI 4 mcg/mL) recibe dosis de carga de 2 g IV. Con base en los principios PK/PD y el ensayo BLING III (2024), ¿cómo debes administrar las dosis subsecuentes?",
                    [
                        "Cefepime 2 g IV cada 8 horas en infusión extendida de 3 a 4 horas (o infusión continua) para maximizar el %fT>CMI",
                        "Cefepime 6 g en bolo único de 15 minutos una vez cada 24 horas para maximizar Cmax/CMI",
                        "Cefepime 500 mg IV cada 12 horas en bolo de 10 minutos para evitar neurotoxicidad",
                        "Sustituir cefepime por vancomicina guiada por AUC/CMI",
                    ],
                    0,
                    "Los beta-lactámicos son tiempo-dependientes (%fT>CMI); tras una dosis de carga, la infusión extendida o continua en sepsis crítica mejora la curación clínica y reduce mortalidad a 90 días (BLING III).",
                ),
                preg(
                    "Una mujer de 67 años hospitalizada por pielonefritis aguda con bacteriemia secundaria por E. coli multisensible lleva 72 horas con ceftriaxona IV; está afebril hace 36 horas, hemodinámicamente estable, tolera dieta oral sin vómito y tiene ultrasonido sin absceso ni obstrucción. ¿Cuál es la conducta óptima de PROA?",
                    [
                        "Mantener ceftriaxona IV obligatoriamente durante 14 días completos por haber tenido bacteriemia",
                        "Convertir a terapia oral de alta biodisponibilidad (ej. ciprofloxacino o TMP-SMX según antibiograma) para completar una duración total de 7 días",
                        "Suspender hoy el antibiótico al cumplir 72 horas porque ya está afebril",
                        "Cambiar a ertapenem IV ambulatorio por 10 días adicionales",
                    ],
                    1,
                    "En bacteriemia por Enterobacterales no complicada con control de foco y estabilidad clínica, el paso temprano a vía oral con agente de alta biodisponibilidad completando 7 días totales es seguro y eficaz.",
                ),
                preg(
                    "Un varón de 52 años sometido a drenaje percutáneo exitoso y apendicectomía por apendicitis perforada con absceso intraabdominal presenta control adecuado del foco, mejoría franca y tolerancia oral al día 3 posoperatorio. Según el ensayo STOP-IT, ¿cuál es la duración total recomendada de la antibioticoterapia tras el control del foco?",
                    [
                        "14 días fijos de piperacilina-tazobactam IV",
                        "Hasta normalizar completamente la proteína C reactiva y la VSG (habitualmente 21 días)",
                        "4 días fijos posteriores al control adecuado del foco (sin beneficio adicional de prolongar el esquema)",
                        "10 días intravenosos seguidos de 10 días orales de amoxicilina-clavulanato",
                    ],
                    2,
                    "El ensayo clínico STOP-IT demostró que 4 días fijos tras el control adecuado del foco en infección intraabdominal complicada son tan eficaces como cursos de 8–10 días, reduciendo exposición antibiótica.",
                ),
                preg(
                    "Un paciente de 45 años requiere profilaxis quirúrgica ortopédica y refiere 'alergia a penicilina' por un exantema maculopapular leve hace 20 años sin anafilaxia, angioedema ni reacción cutánea grave, que no requirió tratamiento. ¿Cuál es su puntaje PEN-FAST y qué antibiótico profiláctico puedes administrar con seguridad?",
                    [
                        "PEN-FAST de 5 puntos (muy alto riesgo); administrar vancomicina más aztreonam",
                        "PEN-FAST de 3 puntos (alto riesgo); evitar toda cefalosporina de por vida",
                        "PEN-FAST de 4 puntos; usar exclusivamente clindamicina",
                        "PEN-FAST de 0 puntos (muy bajo riesgo); puede recibir cefazolina con total seguridad (cadena lateral R1 distinta) y es candidato a reto oral directo para des-etiquetado",
                    ],
                    3,
                    "Con reacción leve hace >5 años sin anafilaxia ni tratamiento, el puntaje PEN-FAST es 0 (bajo riesgo); además, cefazolina tiene una cadena lateral R1 única sin reactividad cruzada con penicilinas.",
                ),
                preg(
                    "Un residente solicita un urocultivo de rutina a una mujer de 78 años diabética, residente de asilo y portadora de sonda Foley crónica, únicamente porque la orina tiene olor intenso; la paciente está afebril, alerta y sin síntomas urinarios ni leucocitosis. Crece E. coli BLEE >100,000 UFC/mL. ¿Cuál es la conducta correcta?",
                    [
                        "NO administrar antibióticos: corresponde a bacteriuria asintomática y tratarla no reduce mortalidad pero sí selecciona resistencia y precipita C. difficile",
                        "Iniciar ertapenem IV durante 7 días por tratarse de una cepa BLEE",
                        "Iniciar nitrofurantoína oral por 14 días y repetir urocultivo de control",
                        "Administrar fosfomicina cada 48 horas por 3 dosis y mantener la sonda indefinidamente",
                    ],
                    0,
                    "El olor o turbidez de la orina no diagnostican IVU; la bacteriuria asintomática en ancianos, diabéticos o portadores de sonda jamás debe tratarse (solo en embarazo o cirugía urológica con sangrado mucoso).",
                ),
                preg(
                    "Durante la evaluación anual del PROA, el servicio de infectología optimizó la dosis de meropenem en pacientes críticos con ARC (de 1 g c/8 h a 2 g c/8 h), logrando acortar la duración promedio de 10 a 7 días. ¿Qué ocurrirá con las métricas de consumo DOT y DDD por 1,000 días-paciente?",
                    [
                        "El DOT aumentará drásticamente y las DDD bajarán a la mitad",
                        "El DOT disminuirá claramente (reflejando menor exposición de 10 a 7 días), mientras las DDD podrían subir paradójicamente por el mayor gramaje diario",
                        "Ambos indicadores son idénticos y nunca divergen",
                        "El SAAR dejará de ser calculable porque solo utiliza gramos de fármaco",
                    ],
                    1,
                    "DOT contabiliza días reales de terapia (cae de 10 a 7) sin distorsionarse por ajustes de dosis, mientras DDD divide gramos totales entre la dosis estándar de OMS y penaliza artificialmente las dosis altas PK/PD.",
                ),
                preg(
                    "En una sala de Medicina Interna se confirman tres casos de diarrea grave por Clostridioides difficile en la misma semana. Al auditar la sala, observas que el personal usa únicamente alcohol gel antes y después de entrar a los cuartos y limpia las barandillas con amonio cuaternario estándar. ¿Qué dos correcciones de control de infecciones son obligatorias?",
                    [
                        "Colocar a los pacientes en aislamiento de vía aérea con mascarilla N95 y usar doble guante",
                        "Mantener alcohol gel pero duplicar la concentración de etanol al 95 %",
                        "Exigir lavado mecánico de manos con agua y jabón al salir de la habitación y sustituir la limpieza ambiental por desinfectantes esporicidas (hipoclorito de sodio)",
                        "Administrar metronidazol profiláctico a todos los pacientes vecinos de la sala",
                    ],
                    2,
                    "Las esporas de C. difficile resisten el alcohol gel y los amonios cuaternarios habituales; el control exige precauciones de contacto con agua y jabón para manos y agentes esporicidas para superficies.",
                ),
                preg(
                    "Un paciente de 60 años con endocarditis infecciosa de válvula aórtica nativa por Enterococcus faecalis sensible a ampicilina lleva 14 días de tratamiento IV (ampicilina + ceftriaxona), tiene hemocultivos negativos, está afebril, sin absceso perivalvular en ETE de control, sin insuficiencia cardiaca y con buena adherencia domiciliaria. ¿Qué opción respalda el ensayo POET?",
                    [
                        "Suspender todo tratamiento a los 14 días porque ya se aclaró la bacteriemia",
                        "Cambiar a monoterapia oral con ciprofloxacino durante 7 días",
                        "Prolongar obligatoriamente la estancia hospitalaria IV hasta completar 6 semanas sin excepciones",
                        "Transicionar a terapia oral combinada de dos fármacos activos de distintas clases (ej. amoxicilina + linezolid o moxifloxacino según sensibilidad) con seguimiento estrecho hasta completar las 6 semanas",
                    ],
                    3,
                    "El ensayo POET demostró no inferioridad de completar el tratamiento por vía oral con una combinación de dos agentes activos tras >=10 días IV en pacientes estables cuidadosamente seleccionados con endocarditis izquierda.",
                ),
            ],
            "caso": {
                "titulo": "Pase de visita PROA R3: optimización PK/PD, PEN-FAST y control de brote en piso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante la pausa antibiótica de 72 horas en UCI evalúas a un varón de 38 años politraumatizado con neumonía por Pseudomonas aeruginosa (CMI piperacilina-tazobactam 16 mcg/mL, sensible; CMI meropenem 1 mcg/mL). Recibe piperacilina-tazobactam 4.5 g en bolo de 30 minutos c/8 h pero persiste febril y con secreciones abundantes. Su creatinina sérica es 0.5 mg/dL y la depuración de creatinina en orina de 8 h es de 168 mL/min. ¿Cuál es la intervención PK/PD óptima?",
                        "opciones": [
                            {"t": "Reconocer depuración renal aumentada (ARC) y subdosificación de %fT>CMI: optimizar a piperacilina-tazobactam 4.5 g cada 6 horas en infusión extendida de 4 horas (o infusión continua) tras dosis de carga", "ok": True, "ir": "n2", "fb": "Excelente aplicación de PK/PD crítica: con ARC >130 mL/min y CMI limítrofe de 16 mcg/mL, los bolos de 30 min dejan la concentración debajo de la CMI gran parte del intervalo; la infusión extendida c/6 h restaura el %fT>CMI."},
                            {"t": "Reducir la dosis a 2.25 g cada 12 horas porque la creatinina de 0.5 mg/dL indica desnutrición y riesgo de acumulación", "ok": False, "ir": "n1", "fb": "Error PK opuesto a la realidad: la depuración medida de 168 mL/min confirma ARC (eliminación supranormal), por lo que reducir la dosis precipitaría fracaso terapéutico fatal."},
                            {"t": "Añadir vancomicina y fluconazol empíricos manteniendo exactamente el mismo bolo de 30 minutos", "ok": False, "ir": "n1", "fb": "Añadir antibióticos innecesarios sin corregir la falla PK/PD de piperacilina-tazobactam aumenta toxicidad y presión selectiva sin resolver la infección por P. aeruginosa."},
                        ],
                    },
                    "n2": {
                        "texto": "Con el ajuste PK/PD el paciente evoluciona favorablemente. En piso de Medicina Interna revisas a otra paciente de 55 años con bacteriemia no complicada por Staphylococcus aureus sensible a meticilina (SAMS) secundaria a celulitis. Recibe vancomicina desde urgencias porque su expediente dice 'alergia a penicilina'; al interrogarla refiere únicamente ronchas leves hace 18 años tras amoxicilina, sin angioedema, sin dificultad respiratoria ni hospitalización (PEN-FAST = 0). ¿Cuál es tu decisión de PROA?",
                        "opciones": [
                            {"t": "Mantener vancomicina por 14 días porque toda historia de alergia a penicilina prohíbe cualquier beta-lactámico", "ok": False, "ir": "n2", "fb": "Subóptimo y perjudicial: vancomicina tiene mayor mortalidad que los beta-lactámicos antiestafilocócicos en bacteriemia por SAMS y mayor nefrotoxicidad."},
                            {"t": "Cambiar a cefazolina 2 g IV cada 8 horas (cadena lateral R1 única, segura con PEN-FAST 0 y superior a vancomicina en bacteriemia por SAMS) y documentar el des-etiquetado estructurado", "ok": True, "ir": "n3", "fb": "Intervención PROA de alto impacto: cefazolina reduce mortalidad frente a vancomicina en SAMS y carece de reactividad cruzada de cadena lateral R1 con amoxicilina/penicilina."},
                            {"t": "Cambiar a ciprofloxacino oral inmediato desde el día 2 por su alta biodisponibilidad", "ok": False, "ir": "n2", "fb": "Incorrecto: las fluoroquinolonas en monoterapia no son tratamiento adecuado para bacteriemia por S. aureus (alta tasa de resistencia emergente y recaída)."},
                        ],
                    },
                    "n3": {
                        "texto": "Al final de la semana, dos pacientes en camas contiguas del mismo piso (ambos expuestos a fluoroquinolonas y cefalosporinas) desarrollan diarrea profusa con toxina positiva para Clostridioides difficile. Además de iniciar vancomicina oral (o fidaxomicina) y suspender los antibióticos precipitantes, ¿qué acciones de control de infecciones son obligatorias?",
                        "opciones": [
                            {"t": "Aislamiento de contacto con bata y guantes, exigir lavado de manos con agua y jabón (no alcohol gel) al personal, desinfección ambiental esporicida con hipoclorito y notificar brote a Epidemiología Hospitalaria", "ok": True, "ir": "fin", "fb": "Respuesta integral ejemplar que combina tratamiento dirigido, desescalamiento del precipitante y corte real de la transmisión de esporas."},
                            {"t": "Mantener precauciones estándar reforzando únicamente el uso de alcohol gel en las entradas de las habitaciones", "ok": False, "ir": "n3", "fb": "Error crítico de control de infecciones: las esporas de C. difficile son resistentes al alcohol gel y seguirán diseminándose en la sala."},
                            {"t": "Aislamiento de vía aérea con mascarilla N95 sin modificar los productos de limpieza de superficies", "ok": False, "ir": "n3", "fb": "Incorrecto: la transmisión de C. difficile es fecal-oral por contacto y fómites/esporas, no por aerosoles."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Pase de visita PROA completado con excelencia R3. Resolviste una falla por depuración renal aumentada, des-etiquetaste una falsa alergia para ofrecer cefazolina en SAMS y cortaste un brote hospitalario de C. difficile.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(2, build_lessons(), anio="R3")
