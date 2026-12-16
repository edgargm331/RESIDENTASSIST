"""Generador de Medicina Interna R2 Bloque 1: Cardiología Clínica Intermedia.
Produce apps/study/galeria/mi-r2-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote mi-r2-b1 en mi.json (1,850-2,150 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r2-b1-svg-valvulopatias",
        "Valvulopatías del adulto: umbrales ecocardiográficos y decisión terapéutica",
        "EA severa y bajo flujo-bajo gradiente · IAo aguda vs crónica · EM reumática · IM primaria vs secundaria",
        [
            ("1. Estenosis Ao", "Severa: AV <1.0 cm2 · Gradiente medio >=40 mmHg · Vmax >=4.0 m/s · Bajo flujo: eco-dobutamina o Ca TC", "Clásica (FEVI <50 %): eco-dobutamina distingue EA verdadera vs pseudosevera. TAVI (>=75–80 a o alto riesgo) vs SAVR (<65–70 a)."),
            ("2. Insuf. Ao", "Aguda (EI/disección): cirugía URGENTE · Balón contrapulsación CONTRAINDICADO · Evitar BB que alarguen diástole", "Crónica severa: operar ante síntomas, FEVI <=50–55 % o DTSVI >50 mm (>25 mm/m2). Monitorizar diámetro de raíz y aorta ascendente."),
            ("3. Estenosis Mitral", "Reumática severa: área <=1.5 cm2 · Valvuloplastia con balón (VPMB) si Wilkins <=8, sin trombo AI ni IM >leve", "Con FA o embolia previa: WARFARINA (AVK) obligatoria; los ACODs están contraindicados en EM moderada-grave (ensayo INVICTUS)."),
            ("4. Insuf. Mitral", "Primaria (prolapso/flail): reparación quirúrgica preferida si síntomas, FEVI <=60 % o DTSVI >=40 mm", "Secundaria (ICFEr): optimizar terapia médica cuádruple + TRC primero; TEER/MitraClip en seleccionados con criterios COAPT."),
        ],
        nota="Toda valvulopatía grave requiere valoración por Heart Team multidisciplinario integrando síntomas, FEVI, diámetros y anatomía valvular.",
    )
    write_clinical_svg(
        "mi-r2-b1-svg-miocardiopatias-pericardio",
        "Miocardiopatías y enfermedades del pericardio: diagnóstico diferencial y urgencias",
        "MCD · MCH obstructiva · MCR vs constricción · Pericarditis aguda · Taponamiento cardiaco",
        [
            ("1. MCD y MCH", "MCD: descartar isquemia, RM con LGE y DAI (FEVI <=35 % o LMNA/FLNC) · MCH: grosor >=15 mm + SAM/TSVI", "En MCH obstructiva: BB, verapamilo o mavacamten. PROHIBIDO usar vasodilatadores, diuréticos agresivos o digoxina (empeoran TSVI)."),
            ("2. MCR vs Constric.", "MCR: amiloidosis AL (cadenas ligeras) / ATTR (gammagrama PYP/DPD + tafamidis) · Sarcoidosis (PET-TC)", "Constricción: interdependencia ventricular, signo de Kussmaul, variación mitral >25 % y annulus reversus; pericardio engrosado en TC/RM."),
            ("3. Pericarditis", ">=2 de 4 criterios ESC: dolor pleurítico posicional, frote, ST cóncavo difuso + PR deprimido, derrame", "Primera línea: AINE dosis plenas con descenso por PCR + colchicina 3 meses (ICAP). Evitar corticosteroides en primera línea."),
            ("4. Taponamiento", "Tríada de Beck + pulso paradójico >10 mmHg · Eco: colapso diastólico VD, colapso sistólico AD y VCI pletórica", "Tratamiento definitivo: pericardiocentesis urgente guiada por eco. Evitar ventilación con presión positiva antes de descomprimir."),
        ],
        nota="La rapidez de acumulación define el taponamiento: 150 mL agudos colapsan al corazón, mientras >1 L crónico puede tolerarse semanas.",
    )
    write_clinical_svg(
        "mi-r2-b1-svg-endocarditis",
        "Endocarditis infecciosa: Duke-ISCVID 2023, esquemas y cirugía temprana",
        "3 hemocultivos antes de antibióticos · Nativa vs protésica · Las 3 indicaciones de cirugía",
        [
            ("1. Duke-ISCVID", "Mayores: >=2 hemocultivos típicos (S. aureus, viridans, gallolyticus, E. faecalis, HACEK) + imagen (ETT/ETE/PET-TC)", "Menores: predisposición/prótesis/CIED, fiebre >38 °C, fenómenos vasculares (Janeway/émbolos) e inmunológicos (Osler/Roth/GN)."),
            ("2. Nativa vs Prot.", "Nativa aguda (S. aureus) vs subaguda (S. viridans/Enterococcus) · Prótesis <12 m: S. epidermidis, S. aureus, hongos", "Tomar SIEMPRE 3 juegos de hemocultivos antes de antibióticos. En prótesis o CIED la ETE y el PET-TC 18F-FDG son decisivos."),
            ("3. Antimicrobianos", "Prótesis precoz (<12 m): vancomicina + gentamicina + rifampicina (iniciar rifampicina tras 3–5 d de aclaramiento)", "Dirigido: MSSA -> oxacilina/cefazolina (NO vancomicina). E. faecalis -> ampicilina + ceftriaxona. S. gallolyticus -> colonoscopía."),
            ("4. Cirugía (3 Ind.)", "1) IC/disfunción valvular aguda · 2) Infección no controlada (absceso, BAV nuevo, hongos, bacteriemia >5–7 d)", "3) Prevención de embolias: vegetación izquierda >10 mm tras embolia (o con lesión grave) o vegetación móvil aislada >15 mm."),
        ],
        nota="En EI aórtica, un bloqueo AV de nueva aparición señala extensión perivalvular o absceso septal y obliga a valoración quirúrgica urgente.",
    )
    write_clinical_svg(
        "mi-r2-b1-svg-hp-sincope",
        "Hipertensión pulmonar (ESC/ERS 2022) y abordaje sistemático del síncope",
        "PAPm >20 mmHg y 5 grupos de HP · Regla anti-vasodilatador en Grupo 2 · Estratificación de síncope",
        [
            ("1. Hemodinámica", "Cateterismo derecho: PAPm >20 mmHg · Precapilar: PCP <=15 mmHg y RVP >2 UW · Poscapilar: PCP >15 mmHg", "Tamizaje inicial con ETT (VRT >2.8 m/s + sobrecarga VD). Gammagrama V/Q obligatorio en HP precapilar para descartar HPTEC."),
            ("2. Cinco Grupos", "G1 HAP · G2 Cardiopatía izquierda (más común, ~70 %) · G3 Neumopatía/hipoxemia · G4 HPTEC · G5 Multifactorial", "G1: terapia dual (ERA + iPDE-5) o prostanoides. G4: PEA/BPA/riociguat. PROHIBIDO vasodilatadores pulmonares en G2 (causan EAP)."),
            ("3. Síncope: Tipos", "Reflejo/vasovagal (pródromos autonómicos) · Hipotensión ortostática (caída >=20/10 mmHg a 1–3 min) · Cardiaco", "Evaluación inicial obligatoria: historia dirigida, exploración física, PA en decúbito/bipedestación y ECG de 12 derivaciones."),
            ("4. Alto Riesgo", "Ingreso/telemetría: síncope en esfuerzo o supino, sin pródromos, cardiopatía, HF MSC, BAV/QTc >460/Brugada/QRS ancho", "Bajo riesgo vasovagal: egreso + hidratación, sal y contrapresión física. Ortostático refractario: midodrina o fludrocortisona."),
        ],
        nota="Jamás prescribas sildenafilo, bosentán o prostanoides en HP Grupo 2; ante un síncope, el ECG y las banderas rojas deciden el ingreso.",
    )
    write_clinical_svg(
        "mi-r2-b1-svg-aorticos-preventiva",
        "Síndromes aórticos agudos y cardiología preventiva avanzada (metas LDL-C)",
        "Stanford A vs B · Terapia anti-impulso estricta · Metas LDL <55/<40 · PCSK9, bempedoico, Lp(a) e IPE",
        [
            ("1. SAA y Stanford", "Disección clásica, hematoma intramural y úlcera penetrante · Diagnóstico: angio-TC aórtica sincronizada (o ETE)", "Stanford A (aorta ascendente): CIRUGÍA EMERGENTE inmediata. Stanford B (distal a subclavia): médico, o TEVAR si complicada."),
            ("2. Anti-Impulso", "ORDEN ESTRICTO: 1) Opioide IV -> 2) Betabloqueador IV (esmolol/labetalol) FC <60 lpm -> 3) Vasodilatador PAS 100–120", "PROHIBIDO vasodilatador aislado antes del BB (taquicardia refleja aumenta dP/dt). NO anticoagular ni trombolizar sin descartar SAA."),
            ("3. Metas LDL-C", "Muy alto riesgo (ECVA/DM+DOB/ERC grave): LDL <55 mg/dL y >=50 % descenso · Riesgo extremo (recurrente <2 a): <40", "Escalera lipídica: estatina alta intensidad -> + ezetimiba -> + iPCSK9 (evolocumab/alirocumab) o inclisirán (SC c/6 meses)."),
            ("4. Residual/Intol.", "Intolerancia a estatinas: ácido bempedoico (CLEAR Outcomes, sin miopatía; vigilar ácido úrico y riesgo de gota)", "Medir Lp(a) una vez en la vida (>50 mg/dL aumenta riesgo CV/EA). TG 150–499 en muy alto riesgo: icosapento de etilo 2 g c/12 h."),
        ],
        nota="En disección aórtica primero frena la frecuencia (FC <60) y luego la presión (PAS 100–120); en prevención secundaria, cuanto menor el LDL, mejor.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Valvulopatías del adulto
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b1-valvulopatias-adulto",
            "titulo": "Valvulopatías del adulto",
            "anio": "R2",
            "bloque": 1,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Algoritmo ecocardiográfico y terapéutico de estenosis e insuficiencia aórtica y mitral con criterios de intervención quirúrgica y transcatéter",
            "minutos": 18,
            "preguntaInicial": "Un varón de 74 años con disnea progresiva y dos episodios de presíncope al subir escaleras presenta un soplo sistólico mesotelesistólico en foco aórtico con pulso parvus et tardus; su ecocardiograma muestra FEVI del 34 %, área valvular aórtica de 0.78 cm2, velocidad pico de 3.1 m/s y gradiente medio de 24 mmHg: ¿cómo clasificas esta estenosis aórtica, qué estudio dinámico define su gravedad real y cómo decides entre TAVI y reemplazo quirúrgico?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las valvulopatías del adulto son una causa creciente de insuficiencia cardiaca, hospitalizaciones repetidas y muerte súbita en los servicios de Medicina Interna. En México coexisten la enfermedad degenerativa calcificada del adulto mayor y la secuela reumática crónica, junto con anomalías congénitas como la válvula aórtica bicúspide. Para el R2, el dominio clínico va mucho más allá de auscultar un soplo en la visita: implica interpretar cuantitativamente el ecocardiograma Doppler, desenmascarar fenotipos hemodinámicos engañosos como la estenosis aórtica de bajo flujo-bajo gradiente, actuar de inmediato ante regurgitaciones agudas catastróficas y remitir oportunamente al Heart Team antes de que ocurra remodelado o disfunción ventricular irreversible.",
                "secciones": [
                    {
                        "titulo": "1. Semiología valvular, ecocardiografía integral y Heart Team",
                        "rotulos": [
                            "Auscultación dirigida y signos periféricos",
                            "Ecocardiografía transtorácica cuantitativa",
                            "Indicaciones clave de ETE",
                            "Evaluación funcional y Heart Team",
                        ],
                        "puntos": [
                            "La semiología cardiovascular orienta el mecanismo y la gravedad hemodinámica: la estenosis aórtica severa produce soplo mesosistólico rudo irradiado a carótidas, borramiento del segundo ruido (A2) y pulso carotídeo parvus et tardus; la insuficiencia aórtica crónica genera soplo diastólico decreciente en foco accesorio, presión de pulso amplia y signos hiperdinámicos periféricos (Corrigan, Quincke, de Musset); la estenosis mitral ocasiona primer ruido reforzado, chasquido de apertura y retumbo diastólico con refuerzo presistólico en ritmo sinusal; y la insuficiencia mitral origina soplo holosistólico apical irradiado hacia la axila.",
                            "La ecocardiografía transtorácica (ETT) Doppler es la piedra angular diagnóstica para definir etiología (degenerativa, reumática, bicúspide, mixomatosa, funcional o infecciosa), cuantificar gravedad mediante ecuación de continuidad, planimetría o método PISA (área del orificio regurgitante efectivo y volumen regurgitante), medir diámetros telesistólicos y telediastólicos del ventrículo izquierdo (DTSVI/DTDVI), estimar la fracción de eyección (FEVI), evaluar el strain longitudinal global y calcular la presión sistólica de arteria pulmonar (PSAP).",
                            "La ecocardiografía transesofágica (ETE) se indica cuando la ventana transtorácica es subóptima o se requiere alta resolución anatómica: cuantificación fina y planeación de reparación quirúrgica o percutánea borde a borde (TEER) en insuficiencia mitral, exclusión obligatoria de trombo en aurícula u orejuela izquierda previa a valvuloplastia mitral con balón, evaluación de prótesis valvulares disfuncionantes (fuga paravalvular o pannus frente a trombo) y sospecha de endocarditis infecciosa.",
                            "En pacientes aparentemente asintomáticos debe indagarse autolimitación progresiva de actividades y considerar prueba de esfuerzo supervisada (útil en estenosis aórtica asintomática para desenmascarar síntomas ocultos o caída tensional) o elevación seriada de BNP/NT-proBNP (>3 veces el límite normal). Toda valvulopatía grave candidata a intervención se discute en un Heart Team multidisciplinario (cardiólogo clínico, ecocardiografista, intervencionista, cirujano cardiotorácico e internista), integrando STS-PROM/EuroSCORE II, fragilidad objetiva, anatomía coronaria y preferencias del paciente.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-valvulopatias",
                            "Mapa integrador de parámetros ecocardiográficos de gravedad y rutas terapéuticas en las cuatro principales valvulopatías izquierdas del adulto.",
                        ),
                    },
                    {
                        "titulo": "2. Estenosis aórtica severa y bajo flujo-bajo gradiente",
                        "rotulos": [
                            "Parámetros clásicos de severidad",
                            "Historia natural sintomática",
                            "Bajo flujo clásico y eco-dobutamina",
                            "Bajo flujo paradójico y calcio por TC",
                        ],
                        "puntos": [
                            "La estenosis aórtica (EA) severa clásica de alto gradiente se define por tres parámetros Doppler concordantes: área valvular aórtica (AVA) <1.0 cm2 (o indexada <0.6 cm2/m2), gradiente medio >=40 mmHg y velocidad pico (Vmax) >=4.0 m/s. Si coexiste hipertensión arterial, siempre debe reevaluarse el gradiente una vez controlada la poscarga, pues la hipertensión amortigua transitoriamente el gradiente transvalvular.",
                            "Al volverse sintomática, la EA severa conlleva una mortalidad muy alta sin reemplazo valvular y la terapia médica no modifica la sobrevida: la supervivencia mediana es cercana a cinco años tras angina, tres años tras síncope de esfuerzo y menos de dos años tras disnea o insuficiencia cardiaca manifiesta, lo que establece indicación Clase I de intervención sin demoras.",
                            "En el fenotipo de bajo flujo-bajo gradiente clásico (AVA <1.0 cm2, gradiente <40 mmHg, FEVI <50 % e índice de volumen sistólico <35 mL/m2), el eco-estrés con dobutamina a dosis bajas (hasta 20 mcg/kg/min) separa la EA severa verdadera (aumento de flujo >=20 % con gradiente medio >=40 mmHg y AVA fija <1.0 cm2) de la pseudosevera (AVA aumenta >1.0 cm2 con gradiente bajo, tributaria de manejo de ICFEr).",
                            "En el fenotipo paradójico (FEVI preservada >=50 % con IVS <35 mL/m2, típico de adultos mayores hipertensos con cavidad VI pequeña) o cuando no existe reserva contráctil en dobutamina, el score de calcio valvular aórtico por TC sin contraste (Agatston) confirma la gravedad real con umbrales >2,000 UA en hombres y >1,200 UA en mujeres.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 79 años hipertensa con disnea NYHA III presenta FEVI 62 %, cavidad VI pequeña, IVS 29 mL/m2, AVA 0.82 cm2 y gradiente medio 31 mmHg con PA controlada. ¿Qué fenotipo es y qué estudio confirma severidad?",
                            "respuesta": "EA de bajo flujo-bajo gradiente paradójico (FEVI preservada e IVS <35 mL/m2). Se confirma mediante score de calcio valvular aórtico por TC sin contraste: >1,200 UA en mujeres (>2,000 UA en varones) confirma EA severa.",
                        },
                        "figura": fig_png(
                            "mi-r2-nb3-b1-valvulopatias",
                            "Anatomía patológica y fisiología hemodinámica comparativa de la estenosis aórtica calcificada, insuficiencia aórtica y lesiones mitrales del adulto.",
                        ),
                    },
                    {
                        "titulo": "3. Intervención en estenosis aórtica: TAVI frente a cirugía (SAVR)",
                        "rotulos": [
                            "Indicaciones en sintomáticos y asintomáticos",
                            "Criterios de edad y riesgo quirúrgico",
                            "Anatomía favorable para TAVI o SAVR",
                            "Manejo puente y vigilancia post-TAVI",
                        ],
                        "puntos": [
                            "La intervención aórtica es Clase I en toda EA severa sintomática de alto gradiente y en la EA severa verdadera de bajo flujo. En asintomáticos se indica ante FEVI <50 % (considerar desde <55 %), prueba de esfuerzo anormal con síntomas o hipotensión, EA muy severa (Vmax >5.0 m/s o gradiente >=60 mmHg), progresión rápida (>=0.3 m/s/año) o cirugía cardiaca concomitante.",
                            "La selección entre implante transcatéter (TAVI) y reemplazo quirúrgico (SAVR) integra edad, riesgo y durabilidad protésica: ESC favorece SAVR en <75 años de bajo riesgo (STS/EuroSCORE II <4 %) y TAVI transfemoral en >=75 años o riesgo alto (>=8 %); ACC/AHA favorece SAVR en <65 años, TAVI en >80 años y decisión compartida entre 65 y 80 años.",
                            "Favorecen TAVI un acceso iliofemoral amplio sin tortuosidad severa, cirugía cardiaca previa con injertos coronarios permeables (evita reesternotomía), aorta en porcelana o fragilidad; favorecen SAVR la válvula aórtica bicúspide con anatomía compleja, dilatación de raíz o aorta ascendente >=45 mm, coronariopatía multivaso quirúrgica, endocarditis activa, trombo ventricular izquierdo o tamaño anular extremo.",
                            "Mientras se programa la intervención, evita diuréticos agresivos, nitratos y vasodilatadores potentes por el gasto cardiaco fijo dependiente de precarga (la valvuloplastia aórtica con balón aislada solo sirve como puente en choque o cirugía no cardiaca urgente). Post-TAVI vigila bloqueos de conducción (bloqueo de rama izquierda nuevo y marcapasos permanente en 5–15 %) y fuga paravalvular; sin otra indicación de anticoagulación se prescribe antiagregación simple con ácido acetilsalicílico, mientras que toda prótesis mecánica exige warfarina indefinida ajustada al INR.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-valvulopatias",
                            "Criterios del Heart Team para seleccionar entre TAVI transfemoral y reemplazo quirúrgico en la estenosis aórtica severa.",
                        ),
                    },
                    {
                        "titulo": "4. Insuficiencia aórtica aguda frente a crónica",
                        "rotulos": [
                            "Colapso hemodinámico en la IAo aguda",
                            "Urgencia quirúrgica y contraindicación del BCIA",
                            "Compensación excéntrica en IAo crónica",
                            "Umbrales quirúrgicos y vigilancia aórtica",
                        ],
                        "puntos": [
                            "La insuficiencia aórtica (IAo) aguda —por endocarditis destructiva, disección tipo A o trauma— impone sobrecarga brusca de volumen sobre un VI normal y rígido, disparando la presión telediastólica con cierre mitral prematuro, edema pulmonar fulminante y choque cardiogénico. El soplo diastólico suele ser corto y la presión de pulso no es amplia, pudiendo subestimarse en urgencias.",
                            "La IAo aguda severa es una emergencia quirúrgica absoluta; como puente breve se usan vasodilatadores arteriales IV titulables (nitroprusiato o nicardipino) e inotrópicos si hay bajo gasto. El balón de contrapulsación intraaórtico (BCIA) está CONTRAINDICADO porque su inflado diastólico aumenta la regurgitación hacia el VI; también se evitan betabloqueadores (salvo disección aórtica) porque prolongan la diástole.",
                            "En contraste, la IAo crónica (válvula bicúspide, degeneración calcificada, enfermedad reumática o dilatación de raíz en síndrome de Marfan) se compensa durante años mediante hipertrofia excéntrica y dilatación del VI, por lo que el daño miocárdico irreversible puede preceder al inicio de disnea o angina.",
                            "En IAo crónica severa (ORE >=0.30 cm2, volumen regurgitante >=60 mL, vena contracta >6 mm, flujo holodiastólico reverso en aorta descendente) se indica cirugía ante síntomas o, en asintomáticos, con FEVI <=50–55 % o DTSVI >50 mm (>25 mm/m2). Controla la PA con vasodilatadores y vigila la raíz aórtica (cirugía preventiva >=55 mm general, >=50 mm en Marfan o >=45 mm si hay riesgo genético).",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b1-valvulopatias",
                            "Diferencia hemodinámica crítica entre insuficiencia aórtica aguda con colapso de perfusión e insuficiencia aórtica crónica con hipertrofia excéntrica.",
                        ),
                    },
                    {
                        "titulo": "5. Estenosis mitral reumática: Wilkins, VPMB y anticoagulación",
                        "rotulos": [
                            "Definición ecocardiográfica y fisiopatología",
                            "Control de frecuencia y descongestión",
                            "Score de Wilkins y criterios de VPMB",
                            "Anticoagulación obligatoria con warfarina",
                        ],
                        "puntos": [
                            "La estenosis mitral (EM) del adulto sigue siendo predominantemente reumática (fusión comisural y acortamiento subvalvular), aunque crece la forma degenerativa por calcificación anular en ancianos con ERC. Se define EM severa con área valvular <=1.5 cm2 por planimetría (muy severa <=1.0 cm2), generalmente con gradiente medio >5–10 mmHg e hipertensión pulmonar poscapilar.",
                            "El llenado ventricular depende críticamente de la duración diastólica: la taquicardia por ejercicio, fiebre, embarazo o fibrilación auricular rápida dispara la presión auricular izquierda causando edema pulmonar o hemoptisis. El control estricto de frecuencia con betabloqueadores o calcioantagonistas no dihidropiridínicos (más digoxina si hay FA) y diuréticos prudentes constituye el pilar sintomático.",
                            "En EM reumática severa sintomática con anatomía favorable, el tratamiento de elección es la valvuloplastia percutánea mitral con balón (VPMB). El score de Wilkins (4–16 puntos por movilidad, engrosamiento, calcificación y aparato subvalvular) <=8 predice éxito. Es obligatoria una ETE previa: la VPMB se contraindica ante trombo en aurícula/orejuela izquierda, IM >leve o calcificación bicomisural masiva (candidatos a cirugía).",
                            "En EM moderada a grave (<=1.5 cm2) con fibrilación auricular, embolia previa o trombo auricular izquierdo, la anticoagulación indefinida debe hacerse EXCLUSIVAMENTE con antagonistas de la vitamina K (warfarina, INR 2.0–3.0). El ensayo INVICTUS demostró mayor mortalidad y eventos con rivaroxabán frente a AVK, contraindicando todos los ACODs.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 46 años con fiebre reumática previa, disnea NYHA II y FA crónica tiene área mitral de 1.1 cm2, Wilkins 7, IM trivial y PSAP 54 mmHg. ¿Qué dos decisiones prioritarias tomas?",
                            "respuesta": "1) Anticoagular exclusivamente con warfarina (INR 2.0–3.0; prohibido usar ACOD) y controlar frecuencia cardiaca; 2) Solicitar ETE obligatoria para descartar trombo en aurícula/orejuela izquierda y programar valvuloplastia percutánea mitral con balón (VPMB).",
                        },
                    },
                    {
                        "titulo": "6. Insuficiencia mitral primaria vs secundaria: cirugía, TMO y TEER",
                        "rotulos": [
                            "Diferencia orgánica vs funcional",
                            "Reparación temprana en IM primaria",
                            "Terapia cuádruple y TRC en IM secundaria",
                            "Criterios COAPT para TEER e IM aguda",
                        ],
                        "puntos": [
                            "En la insuficiencia mitral (IM) primaria u orgánica existe lesión estructural valvular (prolapso mixomatoso, ruptura cordal con valva flail, endocarditis o secuela reumática). En la IM secundaria o funcional las valvas son sanas, pero el remodelado del VI en ICFEr o la dilatación auricular en FA crónica separan el anillo e impiden la coaptación.",
                            "En la IM primaria severa (ORE >=0.40 cm2, volumen regurgitante >=60 mL, fracción >=50 %), la reparación valvular quirúrgica es preferible al reemplazo porque preserva el aparato subvalvular, protege la FEVI y evita anticoagulación crónica. Se indica cirugía ante síntomas o, en asintomáticos, cuando la FEVI cae a <=60 % o el DTSVI alcanza >=40 mm (considerar también FA nueva o PSAP >50 mmHg).",
                            "En la IM secundaria por ICFEr, la válvula es consecuencia de la disfunción ventricular: el primer paso obligado es titular terapia médica cuádruple óptima (ARNI/IECA, betabloqueador, ARM e iSGLT2) y evaluar terapia de resincronización cardiaca (TRC) cuando el QRS cumple criterios, lo cual reduce significativamente el grado de regurgitación.",
                            "Si persiste IM secundaria severa sintomática pese a TMO cuádruple y TRC, la reparación borde a borde (TEER/MitraClip) reduce hospitalizaciones y mortalidad en perfil COAPT (FEVI 20–50 %, DTSVI <=70 mm, PSAP <=70 mmHg, sin falla VD grave y regurgitación desproporcionada; en ventrículos masivamente dilatados tipo MITRA-FR el beneficio es nulo). En la IM aguda severa por ruptura de músculo papilar post-IAM o ruptura cordal, el balón de contrapulsación SÍ es un puente eficaz junto con nitroprusiato rumbo a cirugía emergente.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b1-valvulopatias",
                            "Contraste anatómico y terapéutico entre la insuficiencia mitral primaria (prolapso/flail reparable quirúrgicamente) y la secundaria en ICFEr.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Umbrales ecocardiográficos de gravedad e intervención en valvulopatías del adulto",
                    "columnas": ["Valvulopatía", "Criterios de severidad", "Umbral de intervención (asintomático / clave)", "Intervención preferida / regla crítica"],
                    "filas": [
                        ["Estenosis aórtica", "AVA <1.0 cm2 · GM >=40 mmHg · Vmax >=4.0 m/s", "Síntomas, FEVI <50 %, esfuerzo anormal o Vmax >5.0 m/s", "TAVI (>=75–80 a / alto riesgo) vs SAVR (<65–70 a); eco-dobutamina en bajo flujo"],
                        ["Insuficiencia aórtica crónica", "ORE >=0.30 cm2 · VR >=60 mL · VC >6 mm", "Síntomas, FEVI <=50–55 % o DTSVI >50 mm (>25 mm/m2)", "Cirugía valvular (y raíz si >=45–55 mm). En IAo aguda: cirugía urgente, NO BCIA"],
                        ["Estenosis mitral reumática", "Área valvular <=1.5 cm2 (muy severa <=1.0)", "Síntomas con AV <=1.5 cm2 o PSAP >50 mmHg / alto riesgo embólico", "VPMB si Wilkins <=8, sin trombo AI (ETE) ni IM >leve. FA: SOLO warfarina (no ACOD)"],
                        ["Insuficiencia mitral primaria", "ORE >=0.40 cm2 · VR >=60 mL · valva flail", "Síntomas, FEVI <=60 %, DTSVI >=40 mm (o FA nueva / PSAP >50)", "Reparación quirúrgica preferida sobre reemplazo; TEER si riesgo prohibitivo"],
                        ["Insuficiencia mitral secundaria", "IM severa en ICFEr (ORE >=0.40 cm2 o criterios COAPT)", "Síntomas persistentes tras TMO cuádruple + TRC", "Optimizar ICFEr primero; TEER/MitraClip en perfil COAPT (FEVI 20–50 %, DTSVI <=70 mm)"],
                    ],
                },
                "banderas_rojas": [
                    "Colocar un balón de contrapulsación intraaórtico en insuficiencia aórtica aguda severa: el inflado diastólico aumenta masivamente el volumen regurgitante y agrava el edema pulmonar y el choque.",
                    "Prescribir un anticoagulante oral directo (apixabán, rivaroxabán o dabigatrán) en estenosis mitral reumática moderada-grave con fibrilación auricular: está contraindicado y eleva eventos adversos frente a warfarina.",
                    "Descartar una estenosis aórtica severa solo porque el gradiente medio es <40 mmHg sin evaluar el volumen sistólico indexado, la FEVI y la necesidad de eco-dobutamina o score de calcio por TC.",
                    "Esperar a que la FEVI caiga por debajo de 50 % en una insuficiencia mitral primaria severa: por la descarga hacia la aurícula izquierda de baja presión, una FEVI <=60 % ya representa disfunción sistólica establecida.",
                ],
                "perlas": [
                    "En EA de bajo flujo-bajo gradiente con FEVI <50 %, el eco-dobutamina a dosis bajas separa EA verdadera de pseudosevera; en el fenotipo paradójico (FEVI preservada), el calcio por TC (>2,000 H / >1,200 M) confirma severidad.",
                    "La IAo aguda severa exige cirugía emergente y contraindica el balón de contrapulsación; en cambio, en la IM aguda por ruptura papilar el BCIA es un puente hemodinámico muy útil.",
                    "La IM primaria severa asintomática ya indica reparación quirúrgica cuando la FEVI desciende a <=60 % o el DTSVI alcanza >=40 mm; reparar temprano supera a reemplazar tarde.",
                    "Antes de toda VPMB confirma Wilkins <=8, ausencia de IM >leve y descarta trombo en aurícula/orejuela izquierda con ETE obligatoria.",
                    "En IM secundaria por ICFEr, optimiza primero terapia médica cuádruple y resincronización antes de indicar TEER (MitraClip) bajo criterios COAPT.",
                    "En estenosis mitral reumática moderada-grave con fibrilación auricular la anticoagulación es exclusivamente con warfarina (INR 2.0–3.0); los ACODs están contraindicados tras el ensayo INVICTUS.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al primer tema de Cardiología Clínica Intermedia para R2. Las valvulopatías del adulto ya no se resuelven únicamente reconociendo un soplo en la visita: hoy vas a dominar los umbrales ecocardiográficos que disparan la cirugía o el intervencionismo transcatéter, a desenmascarar estenosis aórticas de bajo flujo y a evitar errores letales en regurgitaciones agudas y estenosis mitral reumática.",
                "puentes": [
                    "Comencemos por la base clínica y ecocardiográfica: cómo articular la semiología con el ETT, cuándo pedir un ETE y por qué toda decisión pasa por el Heart Team.",
                    "Entremos ahora en la valvulopatía quirúrgica más frecuente del adulto mayor: la estenosis aórtica severa y sus dos trampas de bajo flujo-bajo gradiente.",
                    "Una vez confirmada la estenosis aórtica severa, revisemos cuándo intervenir en pacientes sintomáticos o asintomáticos y cómo elegir entre TAVI y reemplazo quirúrgico.",
                    "Pasemos a la insuficiencia aórtica: contrastaremos el colapso hemodinámico de la forma aguda frente a los umbrales silenciosos de dilatación ventricular en la forma crónica.",
                    "Ahora abordemos la estenosis mitral reumática, todavía crucial en México: el score de Wilkins para valvuloplastia con balón y la regla inquebrantable de warfarina en fibrilación auricular.",
                    "Cerraremos con la insuficiencia mitral, trazando la frontera entre la enfermedad primaria reparable y la insuficiencia secundaria de la ICFEr donde mandan la terapia médica óptima y el TEER.",
                ],
                "cierre": "Recuerda estas claves para tus interconsultas de piso: no te fíes de un gradiente bajo sin medir el flujo ni el calcio valvular, nunca pongas balón de contrapulsación en insuficiencia aórtica aguda, usa solo warfarina en estenosis mitral con FA y remite la insuficiencia mitral primaria antes de que la FEVI baje de sesenta por ciento. Aplícalo ahora en el caso clínico.",
            },
            "guias": [
                {"nombre": "ESC/EACTS Guidelines for the Management of Valvular Heart Disease (Eur Heart J 2021)", "anio": 2021, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Valvular-Heart-Disease"},
                {"nombre": "ACC/AHA Guideline for the Management of Patients With Valvular Heart Disease (Circulation 2020)", "anio": 2020, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000000923"},
                {"nombre": "INVICTUS Trial — Rivaroxaban vs Vitamin K Antagonists in Rheumatic Heart Disease-Associated Atrial Fibrillation (NEJM 2022)", "anio": 2022, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2209051"},
                {"nombre": "COAPT Trial — Transcatheter Mitral-Valve Repair in Patients with Heart Failure (NEJM 2018)", "anio": 2018, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1806640"},
            ],
            "tarjetas": [
                card("¿Cuáles son los tres criterios ecocardiográficos clásicos de estenosis aórtica severa de alto gradiente?", "Área valvular aórtica (AVA) <1.0 cm2 (o indexada <0.6 cm2/m2), gradiente transvalvular medio >=40 mmHg y velocidad pico (Vmax) >=4.0 m/s."),
                card("¿Cómo distingue el eco-dobutamina a dosis bajas una estenosis aórtica severa verdadera de una pseudosevera cuando la FEVI es <50 %?", "Si al aumentar el flujo el gradiente medio sube a >=40 mmHg manteniendo AVA <1.0 cm2 es EA verdadera severa; si el AVA aumenta a >1.0 cm2 con gradiente bajo es pseudosevera."),
                card("¿Qué umbrales del score de calcio valvular aórtico por TC (Agatston) apoyan estenosis aórtica severa en bajo flujo paradójico?", "Más de 2,000 Unidades Agatston en hombres y más de 1,200 Unidades Agatston en mujeres."),
                card("¿Qué perfil de paciente favorece TAVI transfemoral frente a reemplazo aórtico quirúrgico (SAVR) según guías actuales?", "TAVI se favorece en >=75–80 años, alto riesgo quirúrgico, fragilidad o aorta en porcelana; SAVR se favorece en <65–70 años de bajo riesgo, bicúspide compleja, aneurisma de raíz o coronariopatía multivaso quirúrgica."),
                card("¿Por qué está contraindicado el balón de contrapulsación intraaórtico en la insuficiencia aórtica aguda severa?", "Porque el inflado del balón en diástole aumenta la presión aórtica diastólica y empeora directamente el volumen regurgitante hacia el ventrículo izquierdo, agravando el edema pulmonar y el choque."),
                card("¿Qué criterios ecocardiográficos indican cirugía en un paciente asintomático con insuficiencia aórtica crónica severa?", "FEVI <=50 % (ESC) o <=55 % (ACC/AHA), o dilatación telesistólica significativa con DTSVI >50 mm (o >25 mm/m2)."),
                card("¿Qué área valvular define la estenosis mitral reumática severa y qué puntaje del score de Wilkins favorece la valvuloplastia con balón?", "Área valvular mitral <=1.5 cm2 (muy severa <=1.0 cm2); un score de Wilkins <=8 (evaluando movilidad, engrosamiento, calcificación y aparato subvalvular) favorece la VPMB."),
                card("¿Qué estudio es obligatorio antes de una valvuloplastia percutánea mitral con balón y qué hallazgo la contraindica?", "Ecocardiograma transesofágico (ETE) para descartar trombo en aurícula u orejuela izquierda; también la contraindican IM >leve o calcificación bicomisural masiva."),
                card("¿Qué anticoagulante es obligatorio en pacientes con estenosis mitral reumática moderada-grave y fibrilación auricular?", "Antagonista de la vitamina K (warfarina/acenocumarol, meta INR 2.0–3.0). Todos los ACODs están contraindicados (evidencia del ensayo INVICTUS)."),
                card("¿Por qué el umbral de FEVI para operar una insuficiencia mitral primaria asintomática es <=60 % y no <=50 %?", "Porque el ventrículo izquierdo descarga parte de su volumen hacia una aurícula izquierda de baja presión, sobreestimando artificialmente la FEVI; <=60 % (o DTSVI >=40 mm) ya refleja disfunción contráctil real."),
                card("¿Cuál es la diferencia fundamental en el manejo inicial de la insuficiencia mitral primaria frente a la secundaria?", "En la IM primaria severa el tratamiento es mecánico (reparación quirúrgica preferida sobre reemplazo); en la IM secundaria por ICFEr primero se optimiza la terapia médica cuádruple y la TRC."),
                card("¿Qué criterios clave tipo COAPT seleccionan a un paciente con insuficiencia mitral secundaria para TEER (MitraClip)?", "IM secundaria severa sintomática pese a TMO cuádruple y TRC, con FEVI 20–50 %, DTSVI <=70 mm, PSAP <=70 mmHg y sin disfunción grave del ventrículo derecho."),
            ],
            "preguntas": [
                preg(
                    "Un hombre de 76 años con disnea clase funcional III y antecedentes de infarto antiguo tiene FEVI de 36 %, AVA de 0.80 cm2, Vmax de 3.2 m/s y gradiente medio aórtico de 26 mmHg. ¿Cuál es el siguiente paso diagnóstico más apropiado?",
                    [
                        "Descartar estenosis aórtica severa porque el gradiente medio es menor a 40 mmHg",
                        "Realizar ecocardiograma de estrés con dobutamina a dosis bajas para evaluar reserva contráctil y diferenciar EA severa verdadera de pseudosevera",
                        "Solicitar una prueba de esfuerzo máxima en banda sin fin",
                        "Iniciar nitroprusiato IV para recalcular el gradiente en reposo",
                    ],
                    1,
                    "En EA con AVA <1.0 cm2, gradiente <40 mmHg y FEVI <50 % (bajo flujo-bajo gradiente clásico), el eco-dobutamina a dosis bajas separa EA verdadera severa de pseudosevera.",
                ),
                preg(
                    "Un varón de 59 años con endocarditis infecciosa aórtica desarrolla súbitamente edema agudo pulmonar, PA 84/56 mmHg, FC 124 lpm y ETT con insuficiencia aórtica aguda severa por perforación de valva y cierre prematuro de la válvula mitral. ¿Qué intervención está CONTRAINDICADA mientras ingresa a quirófano?",
                    [
                        "Colocación de balón de contrapulsación intraaórtico (BCIA)",
                        "Cirugía urgente de reemplazo valvular aórtico",
                        "Uso cauteloso de vasodilatador IV titulable si la presión arterial lo permite",
                        "Soporte inotrópico temporal con dobutamina ante bajo gasto",
                    ],
                    0,
                    "El balón de contrapulsación intraaórtico está contraindicado en la IAo aguda severa porque su inflado diastólico agrava la regurgitación hacia el ventrículo izquierdo.",
                ),
                preg(
                    "Una mujer de 68 años asintomática con insuficiencia aórtica crónica severa acude a control anual. Su ETT actual muestra FEVI de 48 % (previa 58 % hace un año) y DTSVI de 52 mm. ¿Cuál es la recomendación correcta?",
                    [
                        "Continuar vigilancia ecocardiográfica semestral hasta que aparezca disnea",
                        "Iniciar amlodipino y repetir ETT en 12 meses",
                        "Referir a intervención quirúrgica valvular aórtica por disfunción sistólica y dilatación telesistólica significativa",
                        "Programar valvuloplastia aórtica percutánea con balón",
                    ],
                    2,
                    "Incluso en ausencia de síntomas, una FEVI <=50–55 % o un DTSVI >50 mm en IAo crónica severa son indicaciones directas de reemplazo/reparación quirúrgica para evitar daño miocárdico irreversible.",
                ),
                preg(
                    "Una paciente de 44 años con estenosis mitral reumática severa (área 1.0 cm2) y fibrilación auricular crónica acude a ajuste de anticoagulación tras recibir apixabán 5 mg cada 12 horas en otro hospital. ¿Cuál es la conducta adecuada?",
                    [
                        "Mantener apixabán si su función renal es normal",
                        "Cambiar apixabán por rivaroxabán 20 mg diarios por mayor comodidad",
                        "Suspender anticoagulación y dejar ácido acetilsalicílico 100 mg/día",
                        "Sustituir el ACOD por warfarina (antagonista de la vitamina K) con meta de INR 2.0–3.0",
                    ],
                    3,
                    "En estenosis mitral moderada a grave con FA, los ACODs están contraindicados (INVICTUS demostró superioridad de AVK); la anticoagulación debe realizarse con warfarina.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en una paciente con estenosis mitral reumática de 1.1 cm2 CONTRAINDICA la realización de valvuloplastia percutánea mitral con balón (VPMB)?",
                    [
                        "Score de Wilkins de 7 puntos con fusión comisural",
                        "Presencia de trombo persistente en la orejuela auricular izquierda o insuficiencia mitral moderada-grave en ETE",
                        "Presión sistólica de arteria pulmonar de 52 mmHg",
                        "Antecedente de fibrilación auricular controlada con metoprolol",
                    ],
                    1,
                    "La presencia de trombo en aurícula/orejuela izquierda (riesgo embólico masivo) o insuficiencia mitral >leve contraindican la VPMB y orientan a manejo quirúrgico o anticoagulación previa si solo es trombo.",
                ),
                preg(
                    "Un varón de 61 años asintomático con prolapso del velo posterior mitral e insuficiencia mitral primaria severa (ORE 0.48 cm2) presenta en su ETT de control FEVI de 58 % y DTSVI de 42 mm; la anatomía es altamente reparable. ¿Qué estrategia ofrece mejor pronóstico a largo plazo?",
                    [
                        "Esperar hasta que la FEVI disminuya por debajo de 45 %",
                        "Iniciar terapia cuádruple de ICFEr y evitar cirugía por ausencia de síntomas",
                        "Reparación valvular mitral quirúrgica temprana preferida sobre el reemplazo valvular",
                        "Implante directo de prótesis mecánica mitral como primera opción",
                    ],
                    2,
                    "En IM primaria severa asintomática, una FEVI <=60 % o DTSVI >=40 mm indican cirugía; la reparación valvular supera al reemplazo en sobrevida, preservación de FEVI y ausencia de anticoagulación crónica.",
                ),
                preg(
                    "Un paciente de 67 años con miocardiopatía dilatada no isquémica (FEVI 30 %, BRIHH con QRS 158 ms) presenta insuficiencia mitral secundaria severa y disnea NYHA III; solo toma enalapril 5 mg/día y furosemida. ¿Cuál es el primer paso terapéutico obligado?",
                    [
                        "Optimizar la terapia médica cuádruple de ICFEr (ARNI, betabloqueador, ARM e iSGLT2) y evaluar terapia de resincronización cardiaca (TRC) antes de considerar TEER",
                        "Programar reemplazo valvular mitral mecánico inmediato",
                        "Realizar valvuloplastia mitral con balón",
                        "Suspender enalapril e iniciar digoxina en monoterapia",
                    ],
                    0,
                    "En IM secundaria por ICFEr, la terapia médica cuádruple y la TRC (indicada por FEVI <=35 % y BRIHH >=150 ms) promueven remodelado inverso y reducen la regurgitación; TEER se valora solo si persiste IM severa sintomática tras optimizar TMO/TRC.",
                ),
                preg(
                    "Una mujer de 83 años con fragilidad moderada, EPOC leve y estenosis aórtica severa sintomática (AVA 0.72 cm2, gradiente medio 52 mmHg, FEVI 60 %) tiene anatomía iliofemoral amplia y coronarias sin lesiones significativas; su STS-PROM es de 7.8 %. ¿Qué opción acordará probablemente el Heart Team?",
                    [
                        "Manejo médico conservador exclusivo por edad avanzada",
                        "Reemplazo valvular quirúrgico con prótesis mecánica",
                        "Implante valvular aórtico transcatéter (TAVI) por vía transfemoral",
                        "Valvuloplastia aórtica con balón como terapia definitiva",
                    ],
                    2,
                    "En pacientes >=75–80 años, con fragilidad o riesgo quirúrgico elevado y acceso transfemoral favorable sin lesiones coronarias complejas, el TAVI transfemoral es el procedimiento de elección.",
                ),
            ],
            "caso": {
                "titulo": "Estenosis aórtica de bajo flujo-bajo gradiente y decisión del Heart Team",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes en hospitalización a un varón de 74 años con disnea de pequeños esfuerzos y dos episodios recientes de presíncope al caminar. Tiene antecedente de cardiopatía isquémica revascularizada hace 8 años y diabetes tipo 2. Auscultas un soplo sistólico aórtico grado III/VI con segundo ruido disminuido. El ETT reporta FEVI de 34 %, IVS de 28 mL/m2, AVA de 0.76 cm2, Vmax de 3.1 m/s y gradiente medio de 25 mmHg. ¿Cuál es tu diagnóstico presuntivo y el estudio inmediato que define la gravedad real?",
                        "opciones": [
                            {
                                "t": "Sospechar estenosis aórtica de bajo flujo-bajo gradiente clásica (FEVI reducida) y solicitar ecocardiograma de estrés con dobutamina a dosis bajas",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Excelente razonamiento clínico: con AVA <1.0 cm2, gradiente <40 mmHg y FEVI <50 %, el eco-dobutamina a dosis bajas es el estándar para evaluar reserva contráctil y distinguir EA verdadera de pseudosevera.",
                            },
                            {
                                "t": "Descartar estenosis aórtica severa porque el gradiente medio es <40 mmHg y dar de alta solo con aumento de furosemida",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Trampa clásica de guardia: un ventrículo con FEVI de 34 % no logra generar gradientes >=40 mmHg aunque la válvula esté críticamente estenosada; omitir la evaluación dinámica condena al paciente.",
                            },
                            {
                                "t": "Realizar una prueba de esfuerzo máxima en banda sin fin para reproducir el presíncope",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Contraindicado y peligroso: la prueba de esfuerzo está proscrita en pacientes con estenosis aórtica severa sintomática (especialmente con presíncope) por riesgo de síncope maligno y paro cardiaco.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El eco-dobutamina muestra aumento del volumen sistólico en 26 % (reserva contráctil presente), incremento del gradiente medio a 44 mmHg y velocidad pico a 4.2 m/s, mientras el AVA permanece fijo en 0.78 cm2. La angio-TC de planeación muestra calcio valvular de 2,850 UA, accesos iliofemorales adecuados de 8 mm, puentes coronarios permeables y STS-PROM de 6.8 %. Mientras espera sesión del Heart Team presenta ligera congestión pulmonar con PA de 106/68 mmHg. ¿Cómo interpretas el estudio y qué medidas de sostén evitas?",
                        "opciones": [
                            {
                                "t": "Confirmas EA severa verdadera de bajo flujo-bajo gradiente; mantienes descongestión diurética muy cautelosa evitando vasodilatadores potentes e hipotensión que colapsen la perfusión coronaria",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Correcto: el gradiente >=40 mmHg con AVA <1.0 cm2 confirma EA severa verdadera; el manejo médico puente debe evitar reducciones bruscas de precarga o poscarga.",
                            },
                            {
                                "t": "Interpretas el resultado como EA pseudosevera y prescribes nitroglicerina IV a dosis altas para descargar poscarga",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Doble error: el AVA permaneció <1.0 cm2 (es verdadera, no pseudosevera) y la nitroglicerina IV puede precipitar colapso hemodinámico en la EA severa.",
                            },
                            {
                                "t": "Retrasas cualquier intervención durante 6 meses para probar únicamente titulación de sacubitrilo/valsartán",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Incorrecto: la EA severa verdadera sintomática tiene mortalidad muy elevada sin reemplazo valvular; el tratamiento médico jamás sustituye la intervención.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "El caso se discute en sesión del Heart Team: 74 años, revascularización quirúrgica previa con injertos permeables (riesgo de reesternotomía), STS-PROM 6.8 %, anatomía transfemoral favorable y EA severa verdadera sintomática. ¿Qué procedimiento definitivo y seguimiento post-intervención son más apropiados?",
                        "opciones": [
                            {
                                "t": "Implante valvular aórtico transcatéter (TAVI) transfemoral, con vigilancia estrecha de trastornos de la conducción AV (posible marcapasos), fuga paravalvular y optimización posterior de terapia de ICFEr",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Decisión óptima del Heart Team: ante cirugía cardiaca previa, riesgo intermedio-alto y anatomía transfemoral ideal, el TAVI transfemoral evita la reesternotomía y permite recuperación progresiva de la FEVI.",
                            },
                            {
                                "t": "Valvuloplastia aórtica con balón aislada como solución definitiva sin implantar prótesis",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Insuficiente: la valvuloplastia con balón aislada tiene reestenosis precoz casi universal en meses y no mejora la sobrevida a mediano plazo.",
                            },
                            {
                                "t": "Reemplazo quirúrgico por reesternotomía abierta con prótesis mecánica y anticoagulación con apixabán",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: implica riesgo innecesario de reesternotomía frente a TAVI ideal, y además las prótesis mecánicas jamás pueden anticoagularse con ACODs (solo warfarina).",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El paciente recibe TAVI transfemoral sin complicaciones mayores ni necesidad de marcapasos; egresa con ácido acetilsalicílico y optimización gradual de terapia para ICFEr. A los 3 meses está en clase funcional I y su FEVI recuperó de 34 % a 48 %.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Miocardiopatías y enfermedades del pericardio
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b1-miocardiopatias-pericardio",
            "titulo": "Miocardiopatías y enfermedades del pericardio",
            "anio": "R2",
            "bloque": 1,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Diferenciación diagnóstica y manejo de miocardiopatías (MCD, MCH, MCR) y patología pericárdica (pericarditis aguda, constricción y taponamiento)",
            "minutos": 18,
            "preguntaInicial": "Un varón de 54 años con antecedente de cáncer pulmonar llega a urgencias con disnea súbita, PA 82/54 mmHg, FC 126 lpm, ingurgitación yugular marcada, ruidos cardiacos velados y caída de 18 mmHg en la presión arterial sistólica durante la inspiración: ¿qué hallazgos ecocardiográficos confirman el diagnóstico a pie de cama, qué maniobra de reanimación puede empeorar su choque y cuál es la intervención definitiva?",
            "repasoClase": [1, 3, 5, 6, 8],
            "resumen": {
                "intro": "Las miocardiopatías y las enfermedades del pericardio concentran algunos de los diagnósticos diferenciales más sofisticados y las emergencias hemodinámicas más críticas de la Medicina Interna hospitalaria. Para el R2 resulta indispensable distinguir una miocardiopatía dilatada potencialmente reversible de una forma genética de alto riesgo arrítmico, evitar fármacos letales en la miocardiopatía hipertrófica obstructiva, diferenciar amiloidosis cardiaca de pericarditis constrictiva crónica y descomprimir oportunamente un taponamiento cardiaco antes del colapso circulatorio.",
                "secciones": [
                    {
                        "titulo": "1. Taxonomía fenotípica de miocardiopatías y papel de la RM cardiaca",
                        "rotulos": [
                            "Clasificación fenotípica ESC 2023",
                            "Historia clínica y señales de alerta etiológicas",
                            "Caracterización tisular con RM cardiaca",
                            "Estudio genético y tamizaje familiar",
                        ],
                        "puntos": [
                            "La guía ESC 2023 clasifica las miocardiopatías por su fenotipo morfológico y funcional en reposo en cinco categorías: miocardiopatía dilatada (MCD), hipertrófica (MCH), restrictiva (MCR), ventricular derecha arritmogénica (MAVD) y miocardiopatía ventricular izquierda no dilatada (NDLVC, definida por fibrosis miocárdica no isquémica o reemplazo adiposo sin dilatación severa). En todas debe excluirse primero cardiopatía isquémica, hipertensión grave o valvulopatía primaria.",
                            "La búsqueda sistemática de 'banderas rojas' extracardiacas dirige el diagnóstico etiológico: túnel carpiano bilateral o estenosis lumbar en amiloidosis ATTR, macroglosia o equimosis periorbitaria en amiloidosis AL, debilidad muscular con elevación de CPK en laminopatías o distrofinopatías, bloqueo AV precoz en sarcoidosis o mutación LMNA, y angioqueratomas con proteinuria en enfermedad de Fabry.",
                            "La resonancia magnética cardiaca (RMC) con gadolinio constituye la herramienta más potente para caracterizar el miocardio: el patrón de realce tardío (LGE) subendocárdico o transmural en territorio coronario indica necrosis isquémica, mientras que el LGE intramiocárdico septal o subepicárdico sugiere MCD no isquémica, miocarditis o sarcoidosis; además, el LGE extenso (>=15 % de masa VI) estratifica riesgo de arritmias ventriculares malignas.",
                            "El asesoramiento y las pruebas genéticas (paneles de genes sarcoméricos, desmosómicos y de envoltura nuclear) son esenciales cuando se sospecha etiología hereditaria: permiten identificar mutaciones de alto riesgo arrítmico independiente de la FEVI (LMNA, FLNC, DSP, RBM20, PLN) y habilitan el tamizaje en cascada de familiares de primer grado con ECG y ecocardiograma periódicos.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-miocardiopatias-pericardio",
                            "Esquema comparativo de miocardiopatías dilatada, hipertrófica y restrictiva frente a pericarditis aguda, constricción y taponamiento.",
                        ),
                    },
                    {
                        "titulo": "2. Miocardiopatía dilatada: causas reversibles, TMO y riesgo arrítmico",
                        "rotulos": [
                            "Exclusión isquémica y etiologías secundarias",
                            "Miocardiopatías reversibles en el adulto",
                            "Terapia médica cuádruple y TRC",
                            "Prevención primaria de muerte súbita (DAI)",
                        ],
                        "puntos": [
                            "La MCD se define por dilatación del ventrículo izquierdo y disfunción sistólica (FEVI <45–50 %) no explicadas por enfermedad coronaria ni sobrecarga hemodinámica anormal. La evaluación inicial exige descartar isquemia (angiografía coronaria o angio-TC), revisar función tiroidea, ferritina/saturación de transferrina (hemocromatosis), serología para VIH y Trypanosoma cruzi (enfermedad de Chagas, relevante en México) y consumo de tóxicos.",
                            "Identificar causas potencialmente reversibles transforma el pronóstico: suspensión total de alcohol o cocaína, control de frecuencia o ablación en taquicardiomiopatía (FA rápida o extrasistolia ventricular >10–15 % de carga), vigilancia cardio-oncológica en cardiotoxicidad por antraciclinas o trastuzumab, manejo integral de miocarditis viral y soporte de la miocardiopatía periparto (último mes de embarazo a 5 meses posparto).",
                            "Todos los pacientes con MCD y FEVI reducida deben recibir titulación rápida de terapia médica fundacional cuádruple (ARNI/IECA, betabloqueador, antagonista del receptor mineralocorticoide e iSGLT2), control estricto de congestión y evaluación de terapia de resincronización cardiaca (TRC) si persiste FEVI <=35 %, ritmo sinusal y bloqueo completo de rama izquierda con QRS >=150 ms; la recuperación de la FEVI (IC con FEVI mejorada) no autoriza a suspender la terapia fundacional porque conlleva altas tasas de recaída.",
                            "La indicación de desfibrilador automático implantable (DAI) en prevención primaria en MCD no isquémica se individualiza tras >=3 meses de TMO óptima cuando persiste FEVI <=35 % (ponderando edad, comorbilidades y fibrosis LGE en RMC tras el ensayo DANISH); sin embargo, en genotipos de alto riesgo arrítmico como LMNA, FLNC, DSP o RBM20, el DAI se considera precozmente incluso con FEVI >35 % ante bloqueo AV, síncope o TV no sostenida.",
                        ],
                    },
                    {
                        "titulo": "3. Miocardiopatía hipertrófica: obstrucción del TSVI, mavacamten y DAI",
                        "rotulos": [
                            "Criterios diagnósticos y fisiopatología del SAM",
                            "Fármacos de elección y terapia dirigida",
                            "Fármacos prohibidos y reducción septal",
                            "Estratificación de muerte súbita cardiaca",
                        ],
                        "puntos": [
                            "La miocardiopatía hipertrófica (MCH) es la cardiopatía hereditaria más común (autosómica dominante, genes MYH7 y MYBPC3). Se diagnostica por hipertrofia ventricular izquierda >=15 mm en cualquier segmento (o >=13 mm en familiares de primer grado) no atribuible a hipertensión o estenosis aórtica. Hasta 70 % presenta obstrucción dinámica del tracto de salida del VI (TSVI >=30 mmHg en reposo o con Valsalva/ejercicio) mediada por movimiento sistólico anterior (SAM) de la valva mitral.",
                            "En la MCH obstructiva sintomática, la primera línea son betabloqueadores no vasodilatadores (metoprolol, bisoprolol, nadolol) o calcioantagonistas no dihidropiridínicos (verapamilo o diltiazem) para alargar la diástole y reducir inotropismo. Si persisten síntomas pese a primera línea, se añade disopiramida o mavacamten (inhibidor selectivo de la miosina cardiaca que reduce directamente el gradiente del TSVI y mejora capacidad funcional, vigilando FEVI >=50 %).",
                            "Es un error grave administrar vasodilatadores arteriales o venosos (IECA, ARA-II, nitratos, dihidropiridinas), diuréticos agresivos o inotrópicos positivos (digoxina, dobutamina) en MCH obstructiva: al reducir la precarga/poscarga o elevar la contractilidad, empeoran el SAM y precipitan síncope o choque. En síntomas refractarios (NYHA III–IV y gradiente >=50 mmHg) se indica terapia de reducción septal (miectomía quirúrgica o ablación septal con alcohol).",
                            "Todos los pacientes con MCH requieren estratificación periódica de riesgo de muerte súbita para definir DAI en prevención primaria: los marcadores mayores AHA/ACC son historia familiar de muerte súbita en <50 años, grosor septal masivo >=30 mm, síncope inexplicado reciente, aneurisma apical del VI, disfunción sistólica (FEVI <50 %), TV no sostenida en Holter y LGE extenso >=15 % en RMC.",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 38 años con MCH obstructiva (gradiente TSVI basal de 62 mmHg) acude a urgencias por disnea y PA de 110/70 mmHg; el médico de guardia considera iniciar furosemida IV en bolo y losartán. ¿Por qué es peligrosa esta conducta y qué fármacos son los indicados?",
                            "respuesta": "Tanto los diuréticos agresivos (reducen precarga) como los vasodilatadores tipo ARA-II (reducen poscarga) colapsan la cavidad ventricular, acentúan el SAM y disparan la obstrucción del TSVI causando hipotensión severa o síncope. Deben usarse betabloqueadores no vasodilatadores (o verapamilo) y, en síntomas refractarios, disopiramida o mavacamten.",
                        },
                        "figura": fig_png(
                            "mi-r2-nb3-b1-miocardiopatia-taponamiento",
                            "Fisiopatología comparada de la miocardiopatía hipertrófica obstructiva con SAM del tracto de salida y la compresión pericárdica en taponamiento.",
                        ),
                    },
                    {
                        "titulo": "4. Miocardiopatía restrictiva (amiloidosis) frente a constricción pericárdica",
                        "rotulos": [
                            "Diagnóstico no invasivo de amiloidosis cardiaca",
                            "Tratamiento específico de AL y ATTR",
                            "Sarcoidosis cardiaca y otras MCR",
                            "Claves hemodinámicas: MCR vs constricción",
                        ],
                        "puntos": [
                            "La amiloidosis cardiaca es la causa más frecuente de miocardiopatía restrictiva adquirida y cursa con discordancia clásica entre paredes engrosadas en ETT ('aspecto moteado' con preservación apical del strain en 'ojo de buey') y voltajes normales o bajos en ECG. El paso diagnóstico inicial OBLIGATORIO ante sospecha es descartar amiloidosis AL mediante cadenas ligeras libres en suero e inmunofijación sérica y urinaria (nunca pedir solo electroforesis).",
                            "Una vez descartada la proteína monoclonal, un gammagrama óseo con Tc-99m PYP o DPD con captación miocárdica grado 2 o 3 confirma amiloidosis por transtiretina (ATTR) sin necesidad de biopsia endomiocárdica, seguido de genotipificación TTR (hereditaria vs senil/wild-type). La ATTR se trata con estabilizadores de TTR (tafamidis o acoramidis) evitando betabloqueadores/digoxina mal tolerados; la AL es una emergencia hematológica que requiere quimioterapia (daratumumab-CyBorD).",
                            "Otras MCR relevantes para el internista incluyen la sarcoidosis cardiaca (sospechar ante bloqueo AV de alto grado o arritmias ventriculares inexplicadas en adultos menores de 60 años; el PET-TC con 18F-FDG tras dieta cetogénica documenta inflamación activa susceptible de corticosteroides e inmunosupresores ahorradores), la hemocromatosis hereditaria o transfusional (ferritina y T2* en RMC, tratable con flebotomías o quelantes) y la enfermedad de Fabry (deficiencia de alfa-galactosidasa A ligada al cromosoma X).",
                            "Diferenciar MCR de pericarditis constrictiva es vital porque la constricción es potencialmente curable con pericardiectomía quirúrgica. La constricción exhibe interdependencia ventricular marcada (desplazamiento septal en inspiración), signo de Kussmaul, variación respiratoria del flujo mitral >25 %, velocidades tisulares e' septales preservadas o elevadas mayores que las laterales ('annulus reversus', frente a e' reducida <7 cm/s en MCR) y engrosamiento o calcificación pericárdica en TC/RMC.",
                        ],
                    },
                    {
                        "titulo": "5. Pericarditis aguda y recurrente: criterios ESC y terapia antiinflamatoria",
                        "rotulos": [
                            "Criterios diagnósticos ESC y fases del ECG",
                            "Factores predictores de mal pronóstico e ingreso",
                            "Primera línea: AINE más colchicina 3 meses",
                            "Pericarditis recurrente y bloqueo de IL-1",
                        ],
                        "puntos": [
                            "La pericarditis aguda (idiopática/viral en >80 % en países desarrollados; considerar tuberculosis en México ante cuadro subagudo/exudativo) se diagnostica con >=2 de 4 criterios ESC: dolor torácico pleurítico que mejora al inclinarse hacia adelante y empeora en decúbito supino, frote pericárdico, cambios ECG típicos (elevación difusa cóncava del ST en múltiples territorios no coronarios y depresión del segmento PR, con elevación PR en aVR) y derrame pericárdico nuevo o progresivo.",
                            "Los pacientes de bajo riesgo se manejan ambulatoriamente; requieren hospitalización y búsqueda etiológica específica quienes presenten criterios de mal pronóstico: fiebre >38 °C, inicio subagudo, derrame pericárdico grande (>20 mm) o taponamiento cardiaco, falta de respuesta a AINE tras 7 días, traumatismo, inmunosupresión, anticoagulación oral o elevación de troponina (miopericarditis).",
                            "El tratamiento de primera línea consiste en AINE a dosis plenas (ibuprofeno 600 mg c/8 h o AAS 750–1,000 mg c/8 h en contexto post-IAM) con descenso gradual guiado por normalización de PCR y síntomas, SIEMPRE combinado con colchicina (0.5 mg c/12 h si >=70 kg o c/24 h si <70 kg) durante 3 meses (ensayo ICAP), que reduce a la mitad las recurrencias, además de restricción de ejercicio físico hasta resolución clínica y de PCR.",
                            "Evita corticosteroides en primera línea porque favorecen cronicidad y recurrencias; se reservan a dosis bajas (prednisona 0.2–0.5 mg/kg/día con retiro lento) para contraindicación o falla a AINE/colchicina o pericarditis autoinmune. En pericarditis recurrente corticodependiente refractaria con elevación de PCR, los inhibidores de IL-1 (anakinra o rilonacept) logran remisión sostenida.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-miocardiopatias-pericardio",
                            "Algoritmo ESC de pericarditis aguda, criterios de hospitalización, protocolo AINE más colchicina y manejo de recurrencias.",
                        ),
                    },
                    {
                        "titulo": "6. Derrame pericárdico y taponamiento cardiaco en urgencias",
                        "rotulos": [
                            "Curva presión-volumen y velocidad de acumulación",
                            "Clínica clásica y pulso paradójico",
                            "Hallazgos ecocardiográficos diagnósticos",
                            "Pericardiocentesis urgente y errores a evitar",
                        ],
                        "puntos": [
                            "El taponamiento cardiaco ocurre cuando la presión intrapericárdica supera las presiones de llenado diastólico e impide el retorno venoso. Más que el volumen absoluto, la velocidad de acumulación determina la catástrofe: 150–200 mL acumulados súbitamente (hemopericardio por disección, ruptura miocárdica o trauma) producen choque obstructivo inmediato, mientras que un derrame crónico neoplásico o urémico de >1 litro puede tolerarse semanas.",
                            "Clínicamente se caracteriza por taquicardia, hipotensión, tríada de Beck (hipotensión, ingurgitación yugular y ruidos cardiacos velados, presente sobre todo en taponamiento agudo) y pulso paradójico: caída inspiratoria de la presión arterial sistólica >10 mmHg causada por abombamiento septal hacia el VI durante la inspiración. El ECG puede mostrar alternancia eléctrica y bajos voltajes.",
                            "La ecocardiografía a pie de cama confirma inmediatamente la repercusión hemodinámica del derrame: colapso sistólico de la aurícula derecha (sensible), colapso diastólico del ventrículo derecho (específico), vena cava inferior dilatada sin colapso inspiratorio (plétora >95 % sensible) y variación respiratoria exagerada de flujos transmitral (>25 %) y transtricuspídeo (>40 %).",
                            "El tratamiento definitivo del taponamiento cardiaco es la pericardiocentesis urgente guiada por ecocardiografía (o ventana pericárdica quirúrgica en disección tipo A, trauma penetrante o derrame purulento/loculado). Evita diuréticos, vasodilatadores e intubación con presión positiva antes de drenar el pericardio, pues la PEEP colapsa el retorno venoso y puede provocar paro cardiaco inmediato.",
                        ],
                        "ejercicio": {
                            "pregunta": "Paciente de 62 años con derrame pericárdico maligno presenta PA 78/50 mmHg, FC 130 lpm, pulso paradójico de 20 mmHg y colapso diastólico del VD en ETT. Alguien sugiere intubarlo con PEEP alta e iniciar furosemida antes de avisar a hemodinamia. ¿Cuál es la conducta correcta?",
                            "respuesta": "Suspender de inmediato furosemida y evitar ventilación con presión positiva previa al drenaje (ambas colapsan el llenado derecho). Administrar solo volumen IV moderado si hay hipovolemia relativa y realizar pericardiocentesis urgente guiada por ecocardiografía.",
                        },
                        "figura": fig_png(
                            "mi-r2-nb3-b1-miocardiopatia-taponamiento",
                            "Signos ecocardiográficos de taponamiento cardiaco (colapso diastólico de VD, colapso sistólico de AD y plétora de VCI) y técnica de pericardiocentesis.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diagnóstico diferencial operativo en miocardiopatías y pericardio",
                    "columnas": ["Entidad", "Hallazgo clínico / imagen clave", "Estudio confirmatorio prioritario", "Manejo esencial / trampa crítica"],
                    "filas": [
                        ["MCD no isquémica", "VI dilatado, FEVI <45–50 %, descartar isquemia", "RMC con LGE + panel genético (LMNA/FLNC)", "TMO cuádruple + TRC/DAI; tratar causas reversibles (OH, Chagas, taqui)"],
                        ["MCH obstructiva", "Grosor >=15 mm, SAM y gradiente TSVI >=30 mmHg", "ETT con Valsalva/esfuerzo + RMC + HCM Risk-SCD", "BB / verapamilo / mavacamten. PROHIBIDO vasodilatadores, diuréticos agresivos, digoxina"],
                        ["Amiloidosis cardiaca", "Hipertrofia con voltajes bajos ECG, ojo de buey", "1) Cadenas ligeras/IFE (AL) -> 2) Tc-99m PYP (ATTR)", "ATTR: tafamidis/acoramidis. AL: quimioterapia hematológica urgente"],
                        ["Pericarditis constrictiva", "Kussmaul, variación mitral >25 %, annulus reversus", "ETT Doppler tisular + TC/RMC (pericardio engrosado)", "Pericardiectomía quirúrgica (antiinflamatorios si forma transitoria inflamatoria)"],
                        ["Pericarditis aguda", ">=2/4 criterios ESC; ST cóncavo difuso + PR bajo", "ECG, PCR, troponina y ETT (descartar derrame)", "AINE dosis plenas + colchicina 3 meses (ICAP); evitar esteroides en 1a línea"],
                        ["Taponamiento cardiaco", "Tríada de Beck, pulso paradójico >10 mmHg", "ETT: colapso diastólico VD, sistólico AD, VCI fija", "Pericardiocentesis urgente eco-guiada; evitar PEEP/intubación antes de drenar"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar vasodilatadores, diuréticos agresivos o digoxina en miocardiopatía hipertrófica obstructiva: incrementan el SAM y el gradiente del TSVI provocando síncope o choque cardiogénico.",
                    "Solicitar un gammagrama Tc-99m PYP para amiloidosis ATTR sin haber descartado antes amiloidosis AL mediante cadenas ligeras libres séricas e inmunofijación: la AL también puede captar PYP y retrasar la quimioterapia es letal.",
                    "Intubar e iniciar ventilación con presión positiva (PEEP) antes de descomprimir un taponamiento cardiaco hemodinámicamente inestable: la caída súbita del retorno venoso precipita actividad eléctrica sin pulso.",
                    "Iniciar corticosteroides en primera línea para una pericarditis aguda idiopática no complicada: incrementan significativamente el riesgo de pericarditis recurrente y corticodependencia.",
                ],
                "perlas": [
                    "En MCH obstructiva la regla de oro es mantener precarga y poscarga: usa betabloqueadores, verapamilo o mavacamten y prohíbe vasodilatadores, diuréticos agresivos e inotrópicos.",
                    "La vía diagnóstica no invasiva de amiloidosis ATTR con Tc-99m PYP solo es válida tras excluir gammapatía monoclonal (cadenas ligeras libres + inmunofijación sérica y urinaria).",
                    "El 'annulus reversus' (e' septal preservada > e' lateral), la interdependencia ventricular y la variación mitral >25 % diferencian pericarditis constrictiva de miocardiopatía restrictiva.",
                    "Añadir colchicina durante 3 meses al AINE en el primer episodio de pericarditis aguda reduce a la mitad las recurrencias y se suspende según síntomas y PCR normalizada.",
                    "En el taponamiento cardiaco, el colapso diastólico del VD y la plétora de VCI en eco obligan a pericardiocentesis urgente evitando PEEP y diuréticos antes del drenaje.",
                    "En miocardiopatía dilatada no isquémica investiga siempre causas reversibles (alcohol, taquicardiomiopatía, quimioterapia, Chagas, periparto) y considera DAI temprano en genotipos LMNA, FLNC o DSP.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda lección de Cardiología Clínica Intermedia abordaremos el universo de las miocardiopatías y las enfermedades del pericardio. Aprenderás a reconocer fenotipos de alto riesgo arrítmico, evitar errores iatrogénicos en la miocardiopatía hipertrófica, diagnosticar amiloidosis sin biopsia y resolver un taponamiento cardiaco antes del colapso circulatorio.",
                "puentes": [
                    "Arranquemos con la clasificación fenotípica ESC 2023 de las miocardiopatías y el valor irreemplazable de la resonancia magnética cardiaca y la genética.",
                    "Analicemos ahora la miocardiopatía dilatada: qué causas reversibles nunca debes olvidar y cómo decidir terapia médica, resincronización y DAI.",
                    "Pasemos a la miocardiopatía hipertrófica: desentrañaremos la obstrucción dinámica del tracto de salida, el rol de mavacamten y los fármacos estrictamente prohibidos.",
                    "Comparemos ahora la miocardiopatía restrictiva por amiloidosis frente a la pericarditis constrictiva, dos entidades clínicamente similares con tratamientos opuestos.",
                    "Entremos al pericardio inflamatorio: criterios diagnósticos de pericarditis aguda, quién debe hospitalizarse y por qué la colchicina cambió la historia natural.",
                    "Por último, revisaremos la emergencia pericárdica máxima: el taponamiento cardiaco, sus signos ecocardiográficos y la descompresión urgente sin caer en trampas de ventilación.",
                ],
                "cierre": "Llévate estas reglas grabadas para tu guardia: en MCH obstructiva nunca uses vasodilatadores ni digoxina, en amiloidosis descarta siempre cadenas ligeras antes del PYP, en pericarditis aguda combina AINE más colchicina tres meses y ante un taponamiento drena antes de intubar. Pongámoslo a prueba en el caso clínico.",
            },
            "guias": [
                {"nombre": "ESC Guidelines for the Management of Cardiomyopathies (Eur Heart J 2023)", "anio": 2023, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Cardiomyopathy-Guidelines"},
                {"nombre": "AHA/ACC/AMSSM/HRS/PACES/SCMR Guideline for the Management of Hypertrophic Cardiomyopathy (Circulation 2024)", "anio": 2024, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001250"},
                {"nombre": "ESC Guidelines for the Diagnosis and Management of Pericardial Diseases (Eur Heart J 2015)", "anio": 2015, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Pericardial-Diseases"},
                {"nombre": "ATTR-ACT Trial — Tafamidis Treatment for Patients with Transthyretin Amyloid Cardiomyopathy (NEJM 2018)", "anio": 2018, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1805689"},
            ],
            "tarjetas": [
                card("¿Qué cinco fenotipos principales establece la guía ESC 2023 para clasificar las miocardiopatías?", "Miocardiopatía dilatada (MCD), hipertrófica (MCH), restrictiva (MCR), arritmogénica del ventrículo derecho (MAVD) y miocardiopatía ventricular izquierda no dilatada (NDLVC)."),
                card("¿Qué genotipos en miocardiopatía dilatada confieren alto riesgo de muerte súbita y justifican considerar DAI incluso con FEVI >35 %?", "Mutaciones en LMNA (lamina A/C), FLNC (filamina C), DSP (desmoplaquina), RBM20 y PLN, especialmente si coexisten bloqueo AV, TV no sostenida o LGE en RMC."),
                card("¿Qué grosor parietal ventricular confirma el diagnóstico de miocardiopatía hipertrófica en adultos?", "Grosor telediastólico >=15 mm en cualquier segmento del ventrículo izquierdo (>=13 mm en familiares de primer grado) no explicado por hipertensión o estenosis aórtica."),
                card("¿Qué grupos farmacológicos están contraindicados en la miocardiopatía hipertrófica obstructiva y por qué?", "Vasodilatadores (IECA, ARA-II, nitratos, dihidropiridinas), diuréticos agresivos e inotrópicos (digoxina, dobutamina), porque reducen precarga/poscarga o aumentan contractilidad empeorando el SAM y el gradiente del TSVI."),
                card("¿Cuál es el mecanismo de acción y el papel clínico de mavacamten en la miocardiopatía hipertrófica obstructiva?", "Es un inhibidor selectivo de la miosina cardiaca que reduce los puentes cruzados actina-miosina, disminuye el gradiente del TSVI y mejora síntomas en pacientes refractarios a betabloqueadores o verapamilo (vigilando FEVI >=50 %)."),
                card("¿Cuál es el paso diagnóstico obligatorio ANTES de interpretar un gammagrama Tc-99m PYP como diagnóstico no invasivo de amiloidosis ATTR?", "Descartar proteína monoclonal (amiloidosis AL) mediante cadenas ligeras libres en suero e inmunofijación sérica y urinaria, ya que hasta 20 % de los casos de AL pueden mostrar captación positiva en PYP."),
                card("¿Qué hallazgo del Doppler tisular ecocardiográfico diferencia la pericarditis constrictiva de la miocardiopatía restrictiva?", "El 'annulus reversus': en constricción la velocidad e' septal está preservada o aumentada (>8 cm/s y mayor que la e' lateral), mientras que en MCR ambas velocidades e' están marcadamente deprimidas (<7 cm/s)."),
                card("¿Cuáles son los cuatro criterios diagnósticos ESC de pericarditis aguda y cuántos se requieren?", "Se requieren >=2 de 4: 1) dolor torácico pleurítico/posicional, 2) frote pericárdico, 3) elevación difusa cóncava del ST y/o depresión del PR en ECG, y 4) derrame pericárdico nuevo o en aumento."),
                card("¿Cuál es el esquema farmacológico de primera línea en pericarditis aguda idiopática y cuánto dura la colchicina?", "AINE a dosis plenas (ibuprofeno o AAS) con descenso guiado por PCR, combinado siempre con colchicina durante 3 meses (ensayo ICAP) para reducir a la mitad las recurrencias."),
                card("¿Qué hallazgos clínicos obligan a hospitalizar a un paciente con pericarditis aguda (predictores de mal pronóstico)?", "Fiebre >38 °C, inicio subagudo, derrame grande (>20 mm) o taponamiento, falta de respuesta a AINE tras 7 días, miopericarditis (troponina elevada), inmunosupresión, trauma o anticoagulación oral."),
                card("¿Cómo se define el pulso paradójico y qué hallazgos ecocardiográficos confirman taponamiento cardiaco?", "Caída inspiratoria de la PAS >10 mmHg. En ETT: colapso sistólico de AD, colapso diastólico del VD, VCI dilatada sin colapso inspiratorio y variación Doppler mitral >25 %."),
                card("¿Por qué debe evitarse la intubación con presión positiva (PEEP) antes de drenar un taponamiento cardiaco?", "Porque la presión intratorácica positiva reduce aún más el retorno venoso hacia unas cavidades derechas ya comprimidas, precipitando hipotensión profunda y paro cardiaco inmediato."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 42 años con disnea y presíncope tiene ETT con hipertrofia septal asimétrica de 22 mm, SAM de la valva anterior mitral y gradiente en reposo del TSVI de 58 mmHg; persiste en NYHA III pese a dosis máximas toleradas de metoprolol. ¿Cuál es la mejor opción terapéutica farmacológica de segunda línea?",
                    [
                        "Añadir enalapril 20 mg diarios para reducir la poscarga ventricular",
                        "Iniciar furosemida 40 mg IV cada 12 horas junto con digoxina",
                        "Agregar mavacamten (o disopiramida) manteniendo monitorización ecocardiográfica de FEVI",
                        "Suspender metoprolol e iniciar amlodipino 10 mg diarios",
                    ],
                    2,
                    "En MCH obstructiva sintomática refractaria a betabloqueador, mavacamten o disopiramida reducen el gradiente del TSVI y mejoran síntomas; los vasodilatadores, diuréticos agresivos y digoxina empeoran la obstrucción.",
                ),
                preg(
                    "Un hombre de 73 años con insuficiencia cardiaca con FEVI preservada y antecedente de cirugía bilateral de túnel carpiano presenta paredes del VI de 17 mm en ETT, strain con preservación apical y voltajes bajos en ECG. ¿Cuál es la secuencia diagnóstica correcta?",
                    [
                        "Iniciar tafamidis de inmediato sin estudios adicionales",
                        "Solicitar cadenas ligeras libres en suero e inmunofijación sérica/urinaria para descartar amiloidosis AL junto con gammagrama Tc-99m PYP",
                        "Pedir únicamente electroforesis de proteínas séricas; si es normal, iniciar quimioterapia",
                        "Realizar pericardiectomía diagnóstica por sospecha de constricción",
                    ],
                    1,
                    "Antes de confirmar ATTR por vía no invasiva con Tc-99m PYP es obligatorio excluir proteína monoclonal (AL) con cadenas ligeras libres e inmunofijación en suero y orina.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos distingue con mayor fiabilidad una pericarditis constrictiva crónica de una miocardiopatía restrictiva?",
                    [
                        "Presencia de congestión venosa sistémica y ascitis",
                        "Interdependencia ventricular inspiratoria, variación del flujo mitral >25 % y velocidad e' septal preservada mayor que la lateral (annulus reversus)",
                        "Disminución severa de las velocidades e' septal y lateral (<5 cm/s) con BNP >1,500 pg/mL",
                        "Dilatación biauricular aislada con espesor pericárdico normal en TC",
                    ],
                    1,
                    "En la pericarditis constrictiva el miocardio es sano (e' septal preservada/alta > lateral = annulus reversus) y existe marcada interdependencia ventricular y variación respiratoria mitral >25 %.",
                ),
                preg(
                    "Una mujer de 34 años sana acude con dolor torácico punzante de 24 horas que empeora al acostarse y alivia al inclinarse adelante; está afebril, PA 118/74 mmHg, troponina normal, ECG con ST cóncavo difuso y depresión del PR, y ETT con lámina mínima de derrame de 4 mm. ¿Cuál es el manejo de primera línea?",
                    [
                        "Hospitalizar e iniciar prednisona 1 mg/kg/día durante 4 semanas",
                        "Manejo ambulatorio con ibuprofeno a dosis plenas (descenso según PCR) más colchicina durante 3 meses y restricción de ejercicio",
                        "Anticoagulación plena con enoxaparina por sospecha de IAMCEST anterior",
                        "Pericardiocentesis diagnóstica urgente y azatioprina",
                    ],
                    1,
                    "Pericarditis aguda no complicada de bajo riesgo: AINE a dosis plenas más colchicina 3 meses (ICAP) y reposo físico; los corticosteroides en primera línea aumentan recurrencias.",
                ),
                preg(
                    "Un varón de 60 años con adenocarcinoma pulmonar presenta hipotensión súbita (PA 76/48 mmHg), FC 128 lpm, ingurgitación yugular, pulso paradójico de 18 mmHg y ETT con derrame pericárdico circunferencial de 25 mm, colapso diastólico del VD y VCI fija de 24 mm. ¿Cuál es la intervención prioritaria?",
                    [
                        "Intubación endotraqueal inmediata con PEEP de 12 cmH2O antes de llamar a cardiología",
                        "Infusión de nitroglicerina y bolo de furosemida 80 mg IV",
                        "Pericardiocentesis urgente guiada por ecocardiografía evitando presión positiva previa",
                        "Iniciar colchicina oral y reevaluar con ETT en 48 horas",
                    ],
                    2,
                    "El taponamiento cardiaco es un choque obstructivo cuyo tratamiento definitivo inmediato es la pericardiocentesis guiada por eco; la PEEP y los diuréticos empeoran el colapso circulatorio.",
                ),
                preg(
                    "Un varón de 49 años con miocardiopatía dilatada no isquémica (FEVI 42 %) tiene bloqueo AV de segundo grado Mobitz II, episodios de TV no sostenida en Holter y estudio genético positivo para variante patogénica en el gen LMNA. ¿Qué decisión es la más apropiada?",
                    [
                        "Diferir cualquier dispositivo porque la FEVI es superior a 35 %",
                        "Considerar implante precoz de DAI (junto con TMO cuádruple) dado el alto riesgo arrítmico específico de las laminopatías independientemente del umbral clásico de FEVI <=35 %",
                        "Indicar únicamente ablación de venas pulmonares y suspender betabloqueadores",
                        "Administrar verapamilo en monoterapia por ser joven",
                    ],
                    1,
                    "Las mutaciones en LMNA (y FLNC/DSP) confieren riesgo muy elevado de muerte súbita y trastornos de conducción incluso con FEVI >35 %, justificando valoración temprana de DAI.",
                ),
                preg(
                    "¿Cuál de los siguientes hallazgos en un paciente con pericarditis aguda representa un criterio de mal pronóstico que indica hospitalización?",
                    [
                        "Dolor que mejora al sentarse e inclinarse hacia adelante",
                        "Frote pericárdico audible en mesocardio durante la inspiración",
                        "Fiebre >38 °C, inicio subagudo, derrame >20 mm o elevación de troponina (miopericarditis)",
                        "Elevación difusa del segmento ST con depresión del PR en derivaciones precordiales",
                    ],
                    2,
                    "Fiebre >38 °C, curso subagudo, derrame grande/taponamiento, miopericarditis, anticoagulación, trauma o falla a AINE >7 días son predictores ESC de mal pronóstico y causa de ingreso.",
                ),
                preg(
                    "Un paciente de 52 años con episodios recurrentes de pericarditis corticodependiente y PCR persistentemente elevada (48 mg/L) sufre su cuarta recaída al intentar bajar prednisona pese a recibir colchicina e ibuprofeno. ¿Qué terapia dirigida ofrece mayor tasa de remisión sostenida?",
                    [
                        "Bloqueador de interleucina-1 (anakinra o rilonacept)",
                        "Digoxina 0.25 mg diarios",
                        "Aumentar prednisona a 2 mg/kg/día indefinidamente",
                        "Amiodarona 400 mg diarios",
                    ],
                    0,
                    "En pericarditis recurrente refractaria corticodependiente con fenotipo inflamatorio (PCR elevada), los inhibidores de IL-1 (anakinra, rilonacept) logran control rápido y permiten retirar esteroides.",
                ),
            ],
            "caso": {
                "titulo": "Taponamiento cardiaco en urgencias: diagnóstico a pie de cama y descompresión segura",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en urgencias a un varón de 58 años con diagnóstico reciente de carcinoma pulmonar que ingresa por disnea progresiva de 48 horas y mareo intenso al ponerse de pie. Signos vitales: PA 84/56 mmHg, FC 124 lpm, FR 26 rpm, SpO2 94 % con puntas nasales. A la exploración notas ingurgitación yugular hasta el ángulo mandibular, campos pulmonares limpios, ruidos cardiacos velados y una caída de 18 mmHg en la PAS al inspirar. ¿Cuál es tu diagnóstico sindromático prioritario y el estudio inmediato a realizar?",
                        "opciones": [
                            {
                                "t": "Sospechar choque obstructivo por taponamiento cardiaco (tríada de Beck + pulso paradójico >10 mmHg) y realizar ecocardiografía a pie de cama de inmediato",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Diagnóstico clínico impecable: campos pulmonares limpios con ingurgitación yugular, hipotensión y pulso paradójico de 18 mmHg apuntan directamente a taponamiento cardiaco; el eco a pie de cama lo confirma en segundos.",
                            },
                            {
                                "t": "Tratar como edema agudo pulmonar cardiogénico administrando furosemida 80 mg IV y nitroglicerina antes de hacer estudios",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error potencialmente letal: los pulmones están limpios y se trata de un choque obstructivo dependiente de precarga; furosemida y nitroglicerina desplomarían el gasto cardiaco.",
                            },
                            {
                                "t": "Trasladar primero al paciente inestable a resonancia magnética cardiaca para caracterizar el pericardio",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inseguro: un paciente con PA 84/56 mmHg jamás debe retrasar su diagnóstico ni trasladarse a RM cuando el ecocardiograma portátil confirma el taponamiento en la cama.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El ecocardiograma a pie de cama muestra derrame pericárdico circunferencial de 28 mm con colapso diastólico del ventrículo derecho, colapso sistólico de la aurícula derecha y VCI de 25 mm sin colapso inspiratorio. Mientras preparan el equipo de pericardiocentesis, el paciente se agita levemente y su PA baja a 76/48 mmHg con SpO2 de 92 %. ¿Qué conducta de estabilización y tratamiento definitivo indicas?",
                        "opciones": [
                            {
                                "t": "Administrar un bolo cauteloso de cristaloide, mantener oxígeno sin presión positiva y ejecutar pericardiocentesis urgente guiada por ecocardiografía con colocación de catéter de drenaje",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Manejo de libro: evitas la ventilación con presión positiva que colapsaría el retorno venoso y resuelves de raíz la fisiología obstructiva mediante pericardiocentesis eco-guiada.",
                            },
                            {
                                "t": "Realizar secuencia de intubación rápida con propofol y ventilación mecánica con PEEP de 10 cmH2O antes de puncionar el pericardio",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Trampa mortal clásica: tanto la vasodilatación por propofol como la PEEP desploman bruscamente el llenado derecho y suelen desencadenar paro en actividad eléctrica sin pulso.",
                            },
                            {
                                "t": "Iniciar ibuprofeno 600 mg VO y colchicina esperando reabsorción del derrame en 24 horas",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Inaceptable ante choque hemodinámico: los antiinflamatorios no descomprimen un taponamiento agudo.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Tras drenar 520 mL de líquido serohemático de forma gradual, la PA asciende inmediatamente a 116/72 mmHg, la FC cae a 86 lpm y desaparece el pulso paradójico. ¿Qué pasos son indispensables en el manejo subsecuente?",
                        "opciones": [
                            {
                                "t": "Enviar el líquido a citología, citoquímico, cultivos y ADA/PCR de tuberculosis; dejar el catéter pericárdico hasta débito <25–50 mL/24 h y valorar ventana pericárdica si recurre por malignidad",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Excelente abordaje integral: aprovechas el drenaje para diagnóstico etiológico completo, previenes la reacumulación precoz con drenaje continuo y planeas solución definitiva oncológica.",
                            },
                            {
                                "t": "Retirar el catéter de inmediato sin enviar muestras y egresar al paciente a domicilio esa misma tarde",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: los derrames malignos tienen alta tasa de recurrencia temprana y requieren análisis citológico/microbiológico y drenaje sostenido hasta reducir el débito.",
                            },
                            {
                                "t": "Drenar de golpe otros 1,500 mL adicionales con succión forzada para vaciar por completo el saco en dos minutos",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Peligroso: la descompresión masiva demasiado rápida (>1 L inmediato) puede precipitar síndrome de descompresión pericárdica con edema pulmonar y disfunción ventricular aguda.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La citología confirma líquido pericárdico maligno; el catéter se retira al tercer día con débito mínimo y, tras sesión conjunta con oncología y cirugía de tórax, se coordina terapia sistémica dirigida con estabilidad hemodinámica sostenida.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Endocarditis infecciosa
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b1-endocarditis-infecciosa",
            "titulo": "Endocarditis infecciosa",
            "anio": "R2",
            "bloque": 1,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Criterios Duke-ISCVID 2023, esquemas antimicrobianos en válvula nativa y protésica, imagen multimodal y las tres indicaciones de cirugía cardiaca temprana",
            "minutos": 18,
            "preguntaInicial": "Un varón de 64 años con bioprótesis aórtica implantada hace 5 meses ingresa con fiebre de 39.1 °C, malestar general y un bloqueo AV de primer grado que progresa a Mobitz II durante su estancia; tres juegos de hemocultivos aíslan Staphylococcus aureus sensible a meticilina y el ETE muestra una vegetación de 12 mm con engrosamiento de la raíz aórtica: ¿qué esquema antimicrobiano específico debes indicar y por qué requiere valoración quirúrgica urgente?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La endocarditis infecciosa (EI) mantiene una mortalidad intrahospitalaria cercana al 20 % pese a los avances en imagen y antimicrobianos. Su diagnóstico exige un alto índice de sospecha ante fiebre persistente, soplos nuevos, embolias inexplicadas o prótesis valvulares. El internista R2 debe dominar la toma adecuada de hemocultivos antes del antibiótico, los criterios Duke-ISCVID 2023, la elección precisa de esquemas para válvula nativa y protésica y el reconocimiento inmediato de las indicaciones quirúrgicas que salvan vidas.",
                "secciones": [
                    {
                        "titulo": "1. Epidemiología, patogenia y microbiología por escenario clínico",
                        "rotulos": [
                            "Válvula nativa aguda frente a subaguda",
                            "Endocarditis protésica precoz y tardía",
                            "Dispositivos CIED y usuarios de drogas IV",
                            "Asociaciones clásicas y cultivos negativos",
                        ],
                        "puntos": [
                            "La EI requiere daño endotelial previo que forma una vegetación trombótica no bacteriana colonizada durante bacteriemias transitorias. En válvula nativa, la forma aguda suele ser causada por Staphylococcus aureus (alta virulencia, capaz de destruir válvulas sanas con rápida falla cardiaca y embolias), mientras que la forma subaguda se asocia a estreptococos del grupo viridans (origen odontogénico) y Enterococcus faecalis (ancianos con manipulación genitourinaria o gastrointestinal).",
                            "En la endocarditis de válvula protésica (EVP), el tiempo desde la cirugía orienta el patógeno: la EVP precoz (<12 meses del implante) se debe a contaminación nosocomial por estafilococos coagulasa negativos (S. epidermidis, habitualmente resistentes a meticilina y productores de biopelícula), S. aureus, bacilos gramnegativos y hongos (Candida); la EVP tardía (>12 meses) recupera un perfil microbiológico similar al de la válvula nativa.",
                            "La EI derecha (válvula tricúspide) predomina en usuarios de drogas intravenosas y portadores de catéteres centrales de larga estancia, siendo S. aureus el agente principal y manifestándose con fiebre, neumonía necrotizante y émbolos sépticos pulmonares cavitados. Las infecciones de dispositivos cardiacos implantables (CIED: marcapasos/DAI) requieren siempre descartar compromiso de electrodos además del bolsillo.",
                            "Dos asociaciones clínicas son obligatorias en exámenes y práctica: el aislamiento de Streptococcus gallolyticus (antes S. bovis) o Enterococcus faecalis obliga a realizar colonoscopía para descartar cáncer o pólipos colorrectales. En EI con hemocultivos negativos (hasta 10–20 %), la causa más común es exposición previa a antibióticos; tras excluirla, investiga patógenos fastidiosos (Coxiella burnetii, Bartonella, Brucella, Tropheryma whipplei) mediante serologías y PCR.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-endocarditis",
                            "Resumen operativo de criterios Duke-ISCVID 2023, microbiología por contexto, esquemas antimicrobianos y las tres indicaciones quirúrgicas.",
                        ),
                    },
                    {
                        "titulo": "2. Hemocultivos, criterios Duke-ISCVID 2023 y diagnóstico clínico",
                        "rotulos": [
                            "Regla de los tres juegos de hemocultivos",
                            "Criterios mayores microbiológicos 2023",
                            "Criterios mayores de imagen e intraoperatorios",
                            "Criterios menores vasculares e inmunológicos",
                        ],
                        "puntos": [
                            "La bacteriemia en la EI es continua, por lo que NO es necesario esperar picos febriles: antes de administrar la primera dosis de antibiótico deben tomarse obligatoriamente 3 juegos de hemocultivos (frasco aerobio y anaerobio, 20 mL por venopunción) de sitios periféricos distintos separados por al menos 30 minutos (excepto choque séptico donde se toman simultáneamente de 3 sitios sin demorar terapia).",
                            "La actualización Duke-ISCVID 2023 amplió los criterios mayores microbiológicos: se consideran patógenos típicos de EI (bastan >=2 juegos positivos) S. aureus, S. lugdunensis, Enterococcus faecalis, todos los estreptococos (excepto S. pneumoniae y S. pyogenes), bacterias del grupo HACEK y, específicamente en presencia de material protésico intracardiaco, estafilococos coagulasa negativos y Cutibacterium acnes; también son criterio mayor la PCR positiva o serología de Coxiella (IgG fase I >=1:800).",
                            "En el criterio mayor de imagen, Duke-ISCVID 2023 equipara la ecocardiografía (vegetación móvil, perforación, absceso, pseudoaneurisma, fístula o dehiscencia protésica) con hallazgos metabólicos anormales en PET-TC con 18F-FDG (especialmente en prótesis >3 meses y CIED) y angio-TC cardiaca (excelente para abscesos perivalvulares y pseudoaneurismas), además de incorporar la inspección quirúrgica directa como criterio mayor.",
                            "Los criterios menores incluyen predisposición cardiaca o uso de drogas IV, fiebre >38 °C, fenómenos vasculares (émbolos arteriales mayores, infartos pulmonares sépticos, aneurisma micótico, hemorragia intracraneal o conjuntival y lesiones de Janeway indoloras), fenómenos inmunológicos (glomerulonefritis, nódulos de Osler dolorosos, manchas de Roth y factor reumatoide positivo) y evidencia microbiológica menor. El diagnóstico definitivo requiere 2 mayores, 1 mayor + 3 menores o 5 menores.",
                        ],
                    },
                    {
                        "titulo": "3. Imagen multimodal y detección de complicaciones sistémicas",
                        "rotulos": [
                            "Cuándo basta ETT y cuándo es obligatoria ETE",
                            "PET-TC 18F-FDG y angio-TC cardiaca",
                            "Extensión perivalvular y bloqueos de conducción",
                            "Embolias cerebrales, esplénicas y espondilodiscitis",
                        ],
                        "puntos": [
                            "El ecocardiograma transtorácico (ETT) es siempre el estudio inicial inmediato por su disponibilidad y evaluación hemodinámica, pero su sensibilidad es limitada (~50–70 % en válvula nativa y <50 % en prótesis). La ecocardiografía transesofágica (ETE) es OBLIGATORIA ante prótesis valvular, dispositivo CIED, ventana transtorácica subóptima, bacteriemia por S. aureus, ETT negativo con sospecha clínica alta o sospecha de complicación perivalvular; si el primer ETE es negativo pero la sospecha persiste, debe repetirse en 5–7 días.",
                            "Cuando el ETE resulta inconcluso en prótesis valvulares (debido a sombra acústica metálica) o en CIED, la PET-TC con 18F-FDG aumenta drásticamente la sensibilidad diagnóstica (>85 %) y además detecta focos embólicos silenciosos extracardiacos; la angio-TC cardiaca sincronizada supera a la eco en delimitar anatomía de abscesos, pseudoaneurismas y arterias coronarias antes de quirófano.",
                            "La extensión perivalvular (absceso de raíz aórtica, fístula aorto-cavitaria o pseudoaneurisma) complica sobre todo la EI aórtica y protésica. Su señal electrocardiográfica más importante en el pase de visita diario es la prolongación progresiva del intervalo PR o un bloqueo AV nuevo, hallazgo que exige ETE urgente y evaluación quirúrgica inmediata.",
                            "Entre 20 y 40 % de los pacientes sufren eventos embólicos, principalmente en las primeras dos semanas antes y al inicio del antibiótico: el cerebro es el órgano más afectado (EVC isquémico, transformación hemorrágica o aneurisma micótico — pedir neuroimagen ante síntomas neurológicos o antes de cirugía), seguido del bazo (infarto o absceso esplénico que mantiene fiebre persistente) y la columna vertebral (espondilodiscitis ante lumbalgia focal).",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b1-endocarditis-vegetacion",
                            "Anatomía de la vegetación endocardítica, destrucción valvular, absceso perivalvular aórtico y fenómenos embólicos sistémicos.",
                        ),
                    },
                    {
                        "titulo": "4. Terapia antimicrobiana empírica, dirigida y transición oral (POET)",
                        "rotulos": [
                            "Esquemas empíricos: nativa vs protésica precoz",
                            "Tratamiento dirigido de MSSA y MRSA",
                            "Estreptococos y sinergia en Enterococcus faecalis",
                            "Duración de terapia y estrategia oral POET",
                        ],
                        "puntos": [
                            "Tras tomar 3 juegos de hemocultivos, en pacientes subagudos estables puede aguardarse el aislamiento 24–48 h; en enfermos agudos o sépticos se inicia empirismo inmediato: en válvula nativa o prótesis tardía (>12 m), ampicilina + oxacilina/cloxacilina + gentamicina (o vancomicina + ceftriaxona si hay riesgo de MRSA). En válvula protésica precoz (<12 m) o asociada a cuidados de salud: vancomicina + gentamicina + rifampicina (iniciando rifampicina tras 3–5 días de bacteriemia controlada para evitar resistencia y antagonismo).",
                            "En EI por Staphylococcus aureus sensible a meticilina (MSSA), los betalactámicos antiestafilocócicos (oxacilina/dicloxacilina o cefazolina) son MUY superiores a vancomicina en aclaramiento de bacteriemia y mortalidad; usar vancomicina para MSSA es un error grave que solo se contempla ante anafilaxia documentada a betalactámicos. En MRSA se utiliza vancomicina (AUC/CMI 400–600) o daptomicina a dosis altas (8–10 mg/kg/día). Ya NO se añade gentamicina en EI nativa por S. aureus por nefrotoxicidad sin beneficio.",
                            "Para estreptococos viridans o S. gallolyticus altamente sensibles a penicilina (CMI <=0.125 mg/L), el esquema estándar es penicilina G o ceftriaxona por 4 semanas (o 2 semanas con gentamicina en nativa no complicada). Para Enterococcus faecalis, el régimen de elección en la mayoría de los adultos (especialmente con daño renal o edad avanzada) es el doble betalactámico ampicilina 2 g c/4 h + ceftriaxona 2 g c/12 h por 6 semanas, tan eficaz como ampicilina + gentamicina pero sin nefrotoxicidad ni ototoxicidad.",
                            "La duración habitual es de 4 semanas en válvula nativa (6 semanas en prótesis y en enterococo), contadas desde el primer día con hemocultivos de control negativos (repetir hemocultivos cada 48–72 h hasta documentar aclaramiento). En pacientes cuidadosamente seleccionados con EI izquierda estable sin absceso tras >=10 días de terapia IV y ETE de control favorable, el ensayo POET demostró no inferioridad al completar el esquema con combinaciones orales de alta biodisponibilidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 71 años con tasa de filtrado glomerular de 38 mL/min desarrolla endocarditis de válvula mitral nativa por Enterococcus faecalis sensible a ampicilina. ¿Qué esquema antimicrobiano de 6 semanas eliges para lograr efecto bactericida sin deteriorar su función renal?",
                            "respuesta": "Ampicilina 2 g IV cada 4 horas combinada con ceftriaxona 2 g IV cada 12 horas durante 6 semanas (doble bloqueo sinérgico de proteínas fijadoras de penicilina), evitando la nefrotoxicidad y ototoxicidad de gentamicina.",
                        },
                    },
                    {
                        "titulo": "5. Indicaciones de cirugía cardiaca temprana y manejo de CIED",
                        "rotulos": [
                            "Indicación 1: falla cardiaca y destrucción valvular",
                            "Indicación 2: infección localmente no controlada",
                            "Indicación 3: prevención de embolias mayores",
                            "Momento quirúrgico tras EVC y extracción de CIED",
                        ],
                        "puntos": [
                            "Alrededor del 50 % de los pacientes con EI requieren cirugía cardiaca, la cual reduce mortalidad cuando se ejecuta sin demoras ante cualquiera de las tres indicaciones clásicas ESC/AHA. La primera es la insuficiencia cardiaca o disfunción hemodinámica grave: regurgitación aórtica o mitral aguda severa, obstrucción valvular o fístula que cause edema pulmonar refractario o choque cardiogénico (cirugía emergente en <24 horas, o urgente en pocos días si hay IC controlada).",
                            "La segunda indicación es la infección no controlada: extensión local perivalvular (absceso, pseudoaneurisma, fístula o vegetación en crecimiento), bloqueo AV nuevo, infección por microorganismos difíciles de erradicar médicamente (hongos, bacterias multirresistentes) o bacteriemia/fiebre persistente mayor a 5–7 días pese a antibiótico dirigido apropiado y tras excluir otros focos como absceso esplénico.",
                            "La tercera indicación es la prevención de eventos embólicos: vegetación en válvula izquierda (aórtica o mitral) >10 mm que ya produjo al menos un episodio embólico pese a antibiótico adecuado o que se acompaña de estenosis/insuficiencia valvular grave en paciente de bajo riesgo quirúrgico, así como vegetación móvil aislada muy grande (>15 mm; la guía ESC 2023 incluso sugiere valorar cirugía temprana desde >10 mm en escenarios seleccionados).",
                            "En EI asociada a CIED con infección de electrodos o bacteriemia por S. aureus, el antibiótico aislado fracasa: es obligatoria la extracción completa del generador y todos los cables (usualmente percutánea). Si ocurrió un EVC isquémico sin transformación hemorrágica ni coma, la cirugía cardiaca indicada NO debe retrasarse; en cambio, tras una hemorragia intracraneal mayor suele diferirse >=4 semanas salvo emergencia vital.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 58 años con EI mitral nativa por S. aureus presenta un EVC isquémico pequeño sin hemorragia en TC cerebral; al tercer día desarrolla insuficiencia mitral severa con edema pulmonar y vegetación móvil de 14 mm. ¿Debe retrasarse la cirugía 4 semanas por el infarto cerebral?",
                            "respuesta": "No. Ante un EVC isquémico sin transformación hemorrágica ni coma y con indicación quirúrgica urgente por insuficiencia cardiaca (y vegetación >10 mm tras embolia), la cirugía cardiaca temprana no debe diferirse; la espera de >=4 semanas aplica solo a hemorragia intracraneal.",
                        },
                        "figura": fig_png(
                            "mi-r2-nb3-b1-endocarditis-vegetacion",
                            "Las tres indicaciones mayores de cirugía cardiaca temprana (insuficiencia cardiaca, infección perivalvular no controlada y vegetaciones embolígenas).",
                        ),
                    },
                    {
                        "titulo": "6. Profilaxis antibiótica, anticoagulación y Endocarditis Team",
                        "rotulos": [
                            "Pacientes de alto riesgo que requieren profilaxis",
                            "Procedimientos indicados y esquema antibiótico",
                            "Manejo de anticoagulación durante EI activa",
                            "Endocarditis Team y seguimiento post-alta",
                        ],
                        "puntos": [
                            "La profilaxis antibiótica contra EI se restringe estrictamente a pacientes de ALTO riesgo de desenlace fatal: portadores de válvula protésica (quirúrgica o TAVI) o material protésico de reparación valvular, antecedente previo de EI, cardiopatía congénita cianógena no reparada, cardiopatía congénita reparada con material protésico durante los primeros 6 meses (o de por vida si persiste defecto residual) y receptores de trasplante cardiaco con valvulopatía.",
                            "Incluso en esos pacientes de alto riesgo, la profilaxis SOLO está indicada en procedimientos dentales que manipulen tejido gingival, región periapical o perforen la mucosa oral (amoxicilina 2 g VO 30–60 min antes; si alergia a penicilina, cefalexina 2 g, azitromicina 500 mg o doxiciclina 100 mg, evitando clindamicina por riesgo de C. difficile). NO se indica profilaxis para endoscopías digestivas, colonoscopías, broncoscopías ni procedimientos genitourinarios.",
                            "La EI por sí sola NO es indicación de iniciar anticoagulación ni antiagregación (aumentan el riesgo de hemorragia cerebral sin prevenir embolias sépticas). Si el paciente ya recibía warfarina por prótesis mecánica, suele continuarse estrechamente monitorizada o cambiarse temporalmente a heparina no fraccionada si hay cirugía próxima, pero debe suspenderse de inmediato por al menos 1–2 semanas ante cualquier hemorragia intracraneal.",
                            "Las guías ESC 2023 enfatizan el manejo obligatorio mediante un Endocarditis Team multidisciplinario (internista/infectólogo, cardiólogo, ecocardiografista, cirujano cardiotorácico y neurólogo), lo cual reduce la mortalidad a un año en casi 50 %. Al alta, asegúrate de erradicar focos odontológicos, realizar ETT basal post-tratamiento, completar colonoscopía si hubo S. gallolyticus/E. faecalis y educar en higiene bucal estricta.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-endocarditis",
                            "Síntesis de decisiones del Endocarditis Team: manejo de prótesis, profilaxis dental restringida y seguimiento post-hospitalario.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida de microbiología, terapia antimicrobiana y cirugía en endocarditis infecciosa",
                    "columnas": ["Escenario / Patógeno", "Terapia de elección (adultos)", "Duración / clave práctica", "Alerta diagnóstica o quirúrgica"],
                    "filas": [
                        ["MSSA (válvula nativa)", "Oxacilina/dicloxacilina 2 g c/4 h o cefazolina 2 g c/8 h", "4–6 sem; NO agregar gentamicina", "NUNCA usar vancomicina si es MSSA (mayor mortalidad)"],
                        ["MRSA (nativa / protésica)", "Vancomicina (AUC/CMI 400–600) o daptomicina 8–10 mg/kg/d", "6 sem; en prótesis + rifampicina (día 3–5) + genta", "Repetir hemocultivos c/48–72 h; si persiste >5–7 d -> cirugía"],
                        ["S. viridans / S. gallolyticus", "Penicilina G o ceftriaxona 2 g/día (si CMI <=0.125)", "4 sem (2 sem + genta en nativa simple)", "S. gallolyticus exige colonoscopía (cáncer de colon)"],
                        ["Enterococcus faecalis", "Ampicilina 2 g c/4 h + ceftriaxona 2 g c/12 h", "6 sem (doble betalactámico sin nefrotoxicidad)", "Asociado a vías urinarias/colon; evaluar colonoscopía"],
                        ["EVP precoz (<12 meses)", "Vancomicina + gentamicina (2 sem) + rifampicina (día 3–5)", "6 sem (ajustar al aislamiento)", "ETE + PET-TC 18F-FDG; vigilar bloqueo AV por absceso"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar antibióticos empíricos en un paciente estable con sospecha de EI antes de tomar tres juegos de hemocultivos de sitios distintos: obscurece el patógeno e impide desescalar con seguridad.",
                    "Mantener vancomicina como tratamiento definitivo de una endocarditis por S. aureus sensible a meticilina (MSSA): ofrece menor capacidad bactericida y mayor mortalidad que oxacilina o cefazolina.",
                    "Ignorar un PR prolongado o bloqueo AV nuevo en una endocarditis aórtica: traduce extensión perivalvular o absceso septal y constituye una emergencia quirúrgica.",
                    "Iniciar anticoagulación 'preventiva' ante una vegetación grande para evitar embolias: no previene los émbolos sépticos y multiplica el riesgo de hemorragia intracraneal fatal.",
                ],
                "perlas": [
                    "Toma siempre 3 juegos de hemocultivos de venopunciones distintas antes del antibiótico; la bacteriemia en EI es continua y no requiere esperar fiebre.",
                    "Para MSSA usa siempre oxacilina o cefazolina (jamás vancomicina); para Enterococcus faecalis el estándar sin nefrotoxicidad es ampicilina más ceftriaxona por 6 semanas.",
                    "En endocarditis protésica precoz (<12 m) la rifampicina se inicia hasta 3–5 días después de controlar la bacteriemia para evitar selección rápida de resistencia.",
                    "Memoriza las 3 indicaciones de cirugía temprana: 1) insuficiencia cardiaca/disfunción valvular aguda, 2) infección no controlada (absceso/BAV nuevo/hongos/bacteriemia >5–7 d) y 3) prevención de embolias (vegetación izquierda >10 mm tras embolia o >15 mm).",
                    "El aislamiento de S. gallolyticus o E. faecalis obliga a colonoscopía; la profilaxis dental (amoxicilina 2 g) se limita a pacientes de alto riesgo únicamente en procedimientos dentales invasivos.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al tercer tema de Cardiología Clínica Intermedia: endocarditis infecciosa. Esta enfermedad sigue poniendo a prueba el criterio del internista en cada guardia: hoy revisarás cómo aplicar los nuevos criterios Duke-ISCVID 2023, elegir el esquema bactericida correcto sin dañar el riñón y reconocer a tiempo las tres indicaciones que llevan al paciente a quirófano.",
                "puentes": [
                    "Empecemos por la epidemiología y microbiología: por qué cambia el patógeno entre válvula nativa, prótesis precoz y dispositivos intracardiacos.",
                    "Veamos ahora el pilar diagnóstico: la regla inquebrantable de los tres juegos de hemocultivos y las novedades clave de los criterios Duke-ISCVID 2023.",
                    "Pasemos a la imagen multimodal: cuándo exige ETE obligatoria, el papel de la PET-TC en prótesis y cómo detectar complicaciones perivalvulares y embólicas.",
                    "Revisemos a fondo los esquemas antimicrobianos: por qué nunca tratar MSSA con vancomicina, la sinergia ampicilina-ceftriaxona en enterococo y la transición oral POET.",
                    "Ahora llega la decisión que más vidas salva: las tres indicaciones clásicas de cirugía cardiaca temprana y el manejo de dispositivos CIED y eventos cerebrales.",
                    "Cerraremos con la profilaxis antibiótica restringida, el manejo seguro de la anticoagulación durante EI activa y el valor del Endocarditis Team.",
                ],
                "cierre": "Graba estas cuatro ideas antes del caso clínico: toma siempre tres juegos de hemocultivos previos al antibiótico, cambia inmediatamente a oxacilina o cefazolina si es MSSA, vigila el intervalo PR diario buscando absceso aórtico y remite temprano a cirugía ante falla cardiaca, infección no controlada o vegetaciones embolígenas.",
            },
            "guias": [
                {"nombre": "ESC Guidelines for the Management of Endocarditis (Eur Heart J 2023)", "anio": 2023, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Endocarditis-Guidelines"},
                {"nombre": "2023 Duke-ISCVID Criteria for Infective Endocarditis (Clin Infect Dis 2023)", "anio": 2023, "url": "https://academic.oup.com/cid/article/77/4/518/7151107"},
                {"nombre": "AHA Scientific Statement — Infective Endocarditis in Adults: Diagnosis, Antimicrobial Therapy, and Management of Complications (Circulation 2015)", "anio": 2015, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000000296"},
                {"nombre": "POET Trial — Partial Oral versus Intravenous Antibiotic Treatment of Endocarditis (NEJM 2019)", "anio": 2019, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1808312"},
            ],
            "tarjetas": [
                card("¿Cuántos hemocultivos deben obtenerse antes de iniciar antibióticos en sospecha de endocarditis infecciosa y se requiere esperar fiebre?", "Tres juegos (aerobio + anaerobio) de venopunciones periféricas distintas separados >=30 min (simultáneos si choque séptico); NO se espera fiebre porque la bacteriemia es continua."),
                card("¿Qué microorganismos se incorporaron o confirmaron como patógenos típicos (criterio mayor) en Duke-ISCVID 2023?", "S. aureus, S. lugdunensis, Enterococcus faecalis, estreptococos viridans/gallolyticus, HACEK y, en presencia de material protésico intracardiaco, estafilococos coagulasa negativos y Cutibacterium acnes."),
                card("¿Qué nuevas modalidades de imagen se reconocen como criterio mayor en Duke-ISCVID 2023 además de ETT/ETE?", "PET-TC con 18F-FDG (captación anormal en prótesis >3 meses o CIED) y angio-TC cardiaca (excelente para abscesos perivalvulares y pseudoaneurismas)."),
                card("¿Qué estudio gastrointestinal es obligatorio cuando una endocarditis es causada por Streptococcus gallolyticus (S. bovis)?", "Colonoscopía completa para descartar adenocarcinoma colorrectal o adenomas avanzados (también recomendada en EI por Enterococcus faecalis sin otro foco claro)."),
                card("¿Qué esquema empírico se recomienda en endocarditis de válvula protésica precoz (<12 meses del implante) y cuándo se inicia la rifampicina?", "Vancomicina + gentamicina + rifampicina; la rifampicina se inicia diferida a los 3–5 días tras aclarar la bacteriemia para evitar selección de resistencia y antagonismo."),
                card("¿Cuál es el antibiótico de elección para endocarditis por S. aureus sensible a meticilina (MSSA) y por qué debe evitarse vancomicina?", "Oxacilina/dicloxacilina o cefazolina; vancomicina tiene menor actividad bactericida frente a MSSA, mayor falla terapéutica y mayor mortalidad."),
                card("¿Cuál es el esquema sinérgico de elección para endocarditis por Enterococcus faecalis que evita nefrotoxicidad?", "Ampicilina 2 g IV c/4 h más ceftriaxona 2 g IV c/12 h durante 6 semanas (doble betalactámico con eficacia equivalente a ampicilina + gentamicina pero sin daño renal ni ototoxicidad)."),
                card("¿Qué hallazgo electrocardiográfico en una endocarditis aórtica alerta sobre absceso perivalvular o extensión septal?", "Prolongación progresiva del intervalo PR o aparición de un bloqueo auriculoventricular nuevo (Mobitz I/II o completo), lo cual exige ETE urgente y cirugía cardiaca."),
                card("¿Cuáles son las tres indicaciones clásicas de cirugía cardiaca temprana en endocarditis infecciosa?", "1) Insuficiencia cardiaca/disfunción valvular aguda severa; 2) Infección no controlada (absceso/fístula/BAV, hongos o bacteriemia >5–7 d); 3) Prevención de embolias (vegetación izquierda >10 mm tras embolia o >15 mm móvil)."),
                card("¿Cómo afecta la presencia de un EVC isquémico frente a uno hemorrágico el momento de la cirugía cardiaca indicada en EI?", "En EVC isquémico sin hemorragia ni coma la cirugía NO debe diferirse; tras una hemorragia intracraneal mayor suele retrasarse >=4 semanas salvo emergencia vital."),
                card("¿Qué pacientes y qué procedimientos requieren profilaxis antibiótica contra endocarditis infecciosa?", "Solo alto riesgo (prótesis/reparación valvular, EI previa, cardiopatía congénita cianógena no reparada o primeros 6 m posreparación) y SOLO en procedimientos dentales invasivos (amoxicilina 2 g VO 30–60 min antes)."),
                card("¿Cuál es el manejo obligatorio de una endocarditis confirmada asociada a marcapasos o DAI (CIED)?", "Antibioticoterapia IV dirigida MÁS extracción completa del generador y de todos los electrodos (habitualmente por vía percutánea), pues el tratamiento médico aislado fracasa."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 68 años con bioprótesis aórtica de 4 meses ingresa con fiebre de 38.9 °C y escalofríos; sus signos vitales muestran PA 118/72 mmHg y FC 96 lpm. Al revisar el ECG ves un PR que alargó de 160 ms al ingreso a 280 ms en 24 horas. ¿Cuál es la interpretación y acción más urgente?",
                    [
                        "Cambiar metoprolol por digoxina y observar el ECG en 72 horas",
                        "Sospechar extensión perivalvular/absceso de raíz aórtica; obtener 3 juegos de hemocultivos, iniciar empirismo de prótesis precoz, solicitar ETE urgente y activar cirugía cardiaca",
                        "Solicitar únicamente un ETT ambulatorio en una semana",
                        "Iniciar anticoagulación plena con enoxaparina para prevenir trombosis protésica",
                    ],
                    1,
                    "En EI aórtica (especialmente protésica), la prolongación progresiva del PR o un BAV nuevo traduce invasión del sistema de conducción por absceso perivalvular y exige ETE y valoración quirúrgica urgente.",
                ),
                preg(
                    "En una endocarditis de válvula mitral nativa causada por Staphylococcus aureus sensible a meticilina (MSSA), el paciente recibió empíricamente vancomicina; al recibir el antibiograma sin alergia a betalactámicos, ¿cuál es el cambio obligatorio?",
                    [
                        "Continuar vancomicina porque el paciente ya está afebril",
                        "Cambiar de inmediato a oxacilina (o cefazolina) IV sin añadir gentamicina",
                        "Cambiar a vancomicina más gentamicina más rifampicina por 6 semanas",
                        "Cambiar a linezolid oral por 14 días",
                    ],
                    1,
                    "Oxacilina o cefazolina logran aclaramiento más rápido y menor mortalidad que vancomicina en MSSA; además, añadir gentamicina en EI nativa estafilocócica solo agrega nefrotoxicidad.",
                ),
                preg(
                    "Una mujer de 74 años con ERC estadio 3b (TFG 36 mL/min) tiene endocarditis aórtica nativa por Enterococcus faecalis sensible a ampicilina. ¿Qué esquema dirigido de 6 semanas es el de elección?",
                    [
                        "Ampicilina 2 g IV cada 4 horas más ceftriaxona 2 g IV cada 12 horas",
                        "Ampicilina más gentamicina a dosis altas por 6 semanas",
                        "Ceftriaxona en monoterapia 2 g diarios por 4 semanas",
                        "Ciprofloxacino oral 500 mg cada 12 horas",
                    ],
                    0,
                    "Ampicilina más ceftriaxona logra sinergia bactericida contra E. faecalis con eficacia equivalente al aminoglucósido y sin riesgo de nefrotoxicidad ni ototoxicidad.",
                ),
                preg(
                    "Un hombre de 62 años consulta por fiebre subaguda de 3 semanas y soplo mitral nuevo; tres hemocultivos aíslan Streptococcus gallolyticus subsp. gallolyticus y el ETE confirma vegetación mitral de 8 mm. Además de ceftriaxona IV por 4 semanas, ¿qué estudio es indispensable programar?",
                    [
                        "Broncoscopía con lavado broncoalveolar",
                        "Colonoscopía completa para descartar neoplasia colorrectal",
                        "Biopsia renal percutánea de rutina",
                        "Esplenectomía profiláctica",
                    ],
                    1,
                    "Existe una fuerte asociación entre bacteriemia/endocarditis por S. gallolyticus (antes S. bovis) y cáncer o adenomas avanzados de colon, haciendo obligatoria la colonoscopía.",
                ),
                preg(
                    "Un varón de 56 años con válvula aórtica protésica mecánica de hace 3 años requiere una colonoscopía diagnóstica de tamizaje y, la semana siguiente, una extracción molar con curetaje gingival. ¿En cuál de los dos procedimientos está indicada la profilaxis antibiótica contra EI?",
                    [
                        "En ambos procedimientos con amoxicilina 2 g VO",
                        "Únicamente en la extracción molar (procedimiento dental invasivo), administrando amoxicilina 2 g VO 30–60 minutos antes; NO en la colonoscopía",
                        "Únicamente en la colonoscopía con ciprofloxacino",
                        "En ninguno de los dos procedimientos porque la prótesis tiene más de un año",
                    ],
                    1,
                    "La profilaxis en pacientes de alto riesgo (prótesis valvular) se indica exclusivamente en procedimientos dentales invasivos; ya no se recomienda para endoscopías digestivas ni colonoscopías.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes con endocarditis infecciosa cumple una indicación clara de cirugía cardiaca temprana para prevención de embolias?",
                    [
                        "Vegetación tricuspídea de 8 mm en usuario de drogas IV con buena respuesta antibiótica",
                        "Vegetación mitral de 13 mm tras un primer episodio embólico periférico pese a antibiótico dirigido apropiado",
                        "Vegetación aórtica de 5 mm sin insuficiencia valvular y hemocultivos negativos al día 2",
                        "Fiebre persistente al día 2 de iniciar cefazolina por MSSA sin absceso en ETE",
                    ],
                    1,
                    "Una vegetación izquierda >10 mm tras al menos un evento embólico (o asociada a valvulopatía severa) o una vegetación móvil aislada >15 mm constituyen indicaciones quirúrgicas por riesgo embólico.",
                ),
                preg(
                    "Un paciente de 69 años con válvula aórtica mecánica desde hace 6 meses presenta fiebre persistente y hemocultivos positivos para Staphylococcus epidermidis resistente a meticilina; el ETT es no concluyente y el ETE muestra engrosamiento dudoso del anillo por sombra acústica. ¿Qué estudio complementario de Duke-ISCVID 2023 aporta mayor rendimiento diagnóstico?",
                    [
                        "Radiografía simple de tórax lateral",
                        "PET-TC con 18F-FDG (y/o angio-TC cardiaca sincronizada)",
                        "Gammagrama de ventilación/perfusión pulmonar",
                        "Prueba de esfuerzo en banda sin fin",
                    ],
                    1,
                    "En prótesis valvulares >3 meses con ETE inconcluso, la PET-TC 18F-FDG y la angio-TC cardiaca son criterios mayores Duke-ISCVID 2023 con alta sensibilidad para infección protésica y abscesos.",
                ),
                preg(
                    "Un paciente con endocarditis tricuspídea y vegetaciones adheridas al electrodo de su marcapasos bicameral presenta bacteriemia por MRSA. ¿Cuál es el pilar terapéutico indispensable además de vancomicina o daptomicina IV?",
                    [
                        "Mantener los electrodos y prolongar vancomicina oral de por vida",
                        "Extracción completa del generador y de todos los electrodos del sistema CIED",
                        "Administrar anticoagulación plena con warfarina para disolver la vegetación",
                        "Cambiar únicamente la batería del generador dejando los cables antiguos",
                    ],
                    1,
                    "La biopelícula en los electrodos impide la curación con antibióticos solos; la EI asociada a CIED obliga a retirar por completo generador y cables.",
                ),
            ],
            "caso": {
                "titulo": "Endocarditis protésica precoz con absceso aórtico y bloqueo AV",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresas a piso a un varón de 64 años con reemplazo valvular aórtico biológico hace 5 meses por estenosis aórtica. Consulta por 4 días de fiebre de 39.0 °C, escalofríos y astenia. PA 112/70 mmHg, FC 102 lpm, soplo diastólico suave nuevo en foco aórtico accesorio. El ECG inicial muestra ritmo sinusal con PR de 220 ms. Aún no ha recibido antibióticos. ¿Cuál es tu secuencia diagnóstica y terapéutica inmediata?",
                        "opciones": [
                            {
                                "t": "Tomar 3 juegos de hemocultivos de sitios periféricos distintos antes del antibiótico, iniciar empirismo de EVP precoz (vancomicina + gentamicina; planificando rifampicina tras 3–5 días de control) y solicitar ETT seguido de ETE obligatorio",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Secuencia magistral: aseguras aislamiento microbiológico con 3 hemocultivos previos, cubres patógenos de EVP precoz (<12 m) sin precipitar resistencia a rifampicina y programas ETE obligado por prótesis.",
                            },
                            {
                                "t": "Iniciar ceftriaxona en monoterapia de inmediato sin tomar hemocultivos y dar seguimiento ambulatorio con ETT en 10 días",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error crítico: omitir hemocultivos previos impide identificar el patógeno, ceftriaxona sola no cubre estafilococos resistentes de prótesis precoz y un PR de 220 ms exige vigilancia estrecha.",
                            },
                            {
                                "t": "Esperar una semana sin antibióticos ni ecocardiograma para ver si la fiebre cede espontáneamente",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Inaceptable: un paciente con prótesis aórtica reciente, fiebre alta, soplo diastólico nuevo y PR prolongado tiene alta probabilidad de EI destructiva.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "A las 36 horas, los tres juegos de hemocultivos reportan Staphylococcus aureus sensible a meticilina (MSSA). El ETE revela una vegetación móvil de 12 mm en la bioprótesis aórtica, insuficiencia aórtica moderada y un engrosamiento ecolúcido de la raíz compatible con absceso perivalvular incipiente. En la telemetría el PR progresó a 280 ms con episodios de bloqueo AV Mobitz II. ¿Cómo ajustas los antibióticos?",
                        "opciones": [
                            {
                                "t": "Desescalar vancomicina inmediatamente a oxacilina (o cefazolina) IV como eje bactericida para MSSA, manteniendo gentamicina por 2 semanas y añadiendo rifampicina una vez controlada la bacteriemia (día 3–5)",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Ajuste antimicrobiano impecable: oxacilina/cefazolina supera ampliamente a vancomicina en MSSA, y en prótesis estafilocócica la rifampicina (diferida 3–5 días) penetra la biopelícula.",
                            },
                            {
                                "t": "Mantener vancomicina en monoterapia durante 6 semanas porque ya se había iniciado",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error grave: continuar vancomicina en MSSA aumenta significativamente la mortalidad y la persistencia de bacteriemia frente a betalactámicos antiestafilocócicos.",
                            },
                            {
                                "t": "Suspender antibióticos IV y cambiar de inmediato a amoxicilina oral ambulatoria",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Peligroso: el paciente tiene una EI protésica complicada con absceso perivalvular y no cumple criterios de transición oral POET.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Con el diagnóstico confirmado de EI protésica aórtica por MSSA complicada con absceso perivalvular, vegetación de 12 mm y bloqueo AV Mobitz II progresivo, el Endocarditis Team discute la conducta intervencionista. ¿Qué decides?",
                        "opciones": [
                            {
                                "t": "Activar cirugía cardiaca urgente (reemplazo valvular y desbridamiento/reconstrucción del absceso de raíz) con monitoreo de marcapasos temporal listo y repetir hemocultivos cada 48 h para documentar aclaramiento",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Decisión que salva la vida: el absceso perivalvular y el bloqueo AV nuevo representan infección localmente no controlada, una indicación Clase I de cirugía urgente.",
                            },
                            {
                                "t": "Completar primero 6 semanas de antibióticos médicos y operar únicamente si el paciente sobrevive y persiste fiebre",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: los abscesos perivalvulares no se esterilizan solo con antibióticos y progresan hacia bloqueo AV completo, dehiscencia protésica o ruptura aórtica fatal.",
                            },
                            {
                                "t": "Iniciar warfarina a dosis plenas para disolver la vegetación de 12 mm y evitar la cirugía",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Contraindicado: la anticoagulación no disuelve vegetaciones infecciosas y aumenta drásticamente el riesgo de hemorragia intracraneal.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El paciente es intervenido quirúrgicamente a las 48 horas con desbridamiento del absceso y nueva prótesis aórtica. Completa 6 semanas de terapia dirigida con hemocultivos negativos desde el día 3 y egresa estable con seguimiento por el Endocarditis Team.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Hipertensión pulmonar y síncope
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b1-hipertension-pulmonar-sincope",
            "titulo": "Hipertensión pulmonar y síncope",
            "anio": "R2",
            "bloque": 1,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Definición hemodinámica ESC/ERS 2022 y 5 grupos de hipertensión pulmonar junto al algoritmo de estratificación de riesgo y manejo del síncope",
            "minutos": 18,
            "preguntaInicial": "Una mujer de 69 años con ICFEp, fibrilación auricular y disnea progresiva tiene un ecocardiograma con PSAP estimada en 58 mmHg y relación E/e' elevada; por otro lado, en la cama vecina un varón de 61 años ingresa tras sufrir un síncope súbito sin pródromos mientras caminaba y su ECG muestra bloqueo bifascicular: ¿qué error terapéutico mortal debes evitar en la paciente con HP y cuál es la conducta obligatoria ante el paciente con síncope?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "La hipertensión pulmonar (HP) y el síncope son motivos cotidianos de interconsulta y hospitalización en Medicina Interna donde la precisión fisiopatológica evita iatrogenia y muertes súbitas prevenibles. El R2 debe dominar la definición hemodinámica ESC/ERS 2022, clasificar rigurosamente los cinco grupos de HP —sabiendo por qué los vasodilatadores pulmonares están prohibidos en el Grupo 2— y estratificar sistemáticamente todo síncope desde la historia clínica y el ECG de doce derivaciones.",
                "secciones": [
                    {
                        "titulo": "1. Definición hemodinámica ESC/ERS 2022 y tamizaje ecocardiográfico de HP",
                        "rotulos": [
                            "Nuevos umbrales hemodinámicos en CCD",
                            "HP precapilar frente a poscapilar",
                            "Tamizaje ecocardiográfico (VRT y signos VD)",
                            "Cateterismo derecho y prueba de vasorreactividad",
                        ],
                        "puntos": [
                            "La guía ESC/ERS 2022 actualizó la definición hemodinámica de hipertensión pulmonar confirmada por cateterismo cardiaco derecho (CCD) en reposo: presión arterial pulmonar media (PAPm) >20 mmHg (previamente >=25 mmHg). Además redujo el punto de corte de resistencia vascular pulmonar (RVP) a >2 Unidades Wood (UW) para captar enfermedad vascular pulmonar en etapas más tempranas.",
                            "La distinción hemodinámica clave separa la HP precapilar (PAPm >20 mmHg, presión capilar pulmonar en cuña PCP <=15 mmHg y RVP >2 UW, característica de los grupos 1, 3 y 4) de la HP poscapilar aislada (PCP >15 mmHg y RVP <=2 UW, típica de cardiopatía izquierda Grupo 2) y la HP poscapilar y precapilar combinada (PCP >15 mmHg y RVP >2 UW).",
                            "La ecocardiografía transtorácica (ETT) es la herramienta de tamizaje de primera línea, pero NO establece el diagnóstico definitivo de HAP: asigna probabilidad baja, intermedia o alta combinando la velocidad pico de regurgitación tricuspídea (VRT <=2.8, 2.9–3.4 o >3.4 m/s) con signos indirectos de sobrecarga derecha (relación VD/VI >1, aplanamiento septal en 'D', dilatación de AD/VCI o tiempo de aceleración pulmonar corto).",
                            "El cateterismo cardiaco derecho es obligatorio para confirmar HP antes de prescribir terapias específicas del Grupo 1 o 4. La prueba aguda de vasorreactividad (con óxido nítrico inhalado o iloprost) se realiza ÚNICAMENTE en HAP idiopática, hereditaria o inducida por fármacos (criterio positivo: descenso de PAPm >=10 mmHg hasta <=40 mmHg con gasto cardiaco estable o aumentado) para identificar al <10 % que responde a calcioantagonistas.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-hp-sincope",
                            "Umbrales hemodinámicos ESC/ERS 2022, clasificación en cinco grupos de hipertensión pulmonar y algoritmo de estratificación del síncope.",
                        ),
                    },
                    {
                        "titulo": "2. Los cinco grupos clínicos de HP y algoritmo diagnóstico sistemático",
                        "rotulos": [
                            "Grupo 1 (HAP) y causas asociadas clave",
                            "Grupos 2 y 3: las causas más frecuentes",
                            "Grupo 4 (HPTEC) y gammagrama V/Q obligatorio",
                            "Grupo 5 y ruta escalonada de estudio",
                        ],
                        "puntos": [
                            "El Grupo 1 corresponde a la hipertensión arterial pulmonar (HAP) precapilar verdadera: incluye formas idiopática, hereditaria (mutación BMPR2), inducida por fármacos/toxinas (metanfetaminas, dasatinib) y asociada a enfermedades del tejido conectivo (especialmente esclerosis sistémica, que exige tamizaje anual con algoritmo DETECT), infección por VIH, hipertensión portal (síndrome portopulmonar), cardiopatías congénitas (Eisenmenger) y esquistosomiasis.",
                            "El Grupo 2 (HP asociada a cardiopatía izquierda: ICFEr, ICFEp o valvulopatía mitral/aórtica) representa cerca del 70 % de todos los casos de HP en Medicina Interna; su mecanismo es la transmisión retrógrada de presión venosa pulmonar (PCP >15 mmHg). El Grupo 3 se debe a neumopatías crónicas o hipoxemia (EPOC, EPID, SAOS, hipoventilación o altitud elevada).",
                            "El Grupo 4 comprende la hipertensión pulmonar tromboembólica crónica (HPTEC) y otras obstrucciones arteriales pulmonares. Todo paciente con HP precapilar inexplicada DEBE someterse a un gammagrama pulmonar de ventilación/perfusión (V/Q), ya que posee mayor sensibilidad (>95 %) que la angio-TC para detectar defectos de perfusión crónicos periféricos; un V/Q normal prácticamente descarta HPTEC.",
                            "El Grupo 5 agrupa mecanismos multifactoriales o poco claros (anemias hemolíticas crónicas, sarcoidosis, trastornos mieloproliferativos, ERC en diálisis). El orden diagnóstico correcto busca primero las causas comunes (Grupo 2 con ETT y Grupo 3 con espirometría/DLCO/TC tórax/gasometría), luego descarta HPTEC con V/Q y finalmente deriva a un centro experto para CCD, serologías (VIH, autoinmunidad, hepático) y confirmación de Grupo 1.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-hp-sincope",
                            "Ruta diagnóstica de los cinco grupos de HP: priorizar descarte de cardiopatía izquierda, neumopatía y HPTEC mediante gammagrama V/Q.",
                        ),
                    },
                    {
                        "titulo": "3. Manejo terapéutico específico de la HP y la regla prohibida en Grupo 2",
                        "rotulos": [
                            "Terapia combinada inicial en Grupo 1 (HAP)",
                            "Prostanoides, sotatercept y medidas generales",
                            "Tratamiento curativo y médico en HPTEC (Grupo 4)",
                            "Manejo de Grupos 2 y 3: prohibición de vasodilatadores",
                        ],
                        "puntos": [
                            "En el Grupo 1 (HAP) sin vasorreactividad positiva (más del 90 % de los casos), la estrategia estándar en riesgo bajo o intermedio sin comorbilidades cardiopulmonares graves es iniciar terapia oral combinada dual desde el diagnóstico: un antagonista del receptor de endotelina (ambrisentán o macitentán) más un inhibidor de fosfodiesterasa-5 (sildenafilo o tadalafilo), ajustando en el seguimiento con estratificación de 4 estratos (clase funcional, caminata de 6 minutos y BNP/NT-proBNP).",
                            "En HAP de alto riesgo inicial o deterioro progresivo se requiere terapia triple incluyendo un prostanoide parenteral (epoprostenol o treprostinil IV/SC); recientemente, sotatercept (trampa de ligandos de activina que revierte remodelado vascular, ensayo STELLAR) se consolidó como terapia adicional eficaz. Las medidas generales incluyen diuréticos para congestión derecha, oxígeno si PaO2 <60 mmHg, vacunación, corrección de ferropenia y consejería contraceptiva estricta (el embarazo conlleva altísima mortalidad).",
                            "En el Grupo 4 (HPTEC), todos los pacientes requieren anticoagulación indefinida (tradicionalmente AVK) y evaluación en un equipo multidisciplinario: el tratamiento de elección potencialmente curativo es la tromboendarterectomía pulmonar (PEA) quirúrgica; en lesiones distales inoperables o HP residual se indican angioplastia pulmonar con balón (BPA) y riociguat (estimulador de guanilato ciclasa soluble; nunca combinar riociguat con iPDE-5 por hipotensión severa).",
                            "En el Grupo 2 (cardiopatía izquierda), el tratamiento es optimizar la ICFEr/ICFEp o corregir la valvulopatía; está ESTRICTAMENTE CONTRAINDICADO prescribir vasodilatadores pulmonares (sildenafilo, bosentán, macitentán, riociguat o prostanoides), porque al vasodilatar arteriolas pulmonares frente a una aurícula izquierda hipertensa aumentan súbitamente el flujo hacia capilares congestionados provocando edema agudo pulmonar mortal. En el Grupo 3 se trata la neumopatía y se administra oxígeno suplementario.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 72 años con ICFEp, FEVI 58 %, dilatación auricular izquierda y PSAP estimada en 62 mmHg por ETT presenta cateterismo derecho con PAPm 36 mmHg, PCP 24 mmHg y RVP 1.8 UW. ¿A qué grupo pertenece y por qué NO debes prescribir sildenafilo?",
                            "respuesta": "Pertenece al Grupo 2 (HP poscapilar aislada: PCP >15 mmHg y RVP <=2 UW secundaria a cardiopatía izquierda). Los vasodilatadores pulmonares como sildenafilo están contraindicados en Grupo 2 porque incrementan la inundación capilar pulmonar y desencadenan edema agudo pulmonar y mayor mortalidad.",
                        },
                    },
                    {
                        "titulo": "4. Fisiopatología del síncope y diferenciación de sus tres mecanismos",
                        "rotulos": [
                            "Definición precisa y diagnósticos diferenciales",
                            "Síncope reflejo (vasovagal, situacional, carotídeo)",
                            "Síncope por hipotensión ortostática",
                            "Síncope cardiaco arrítmico y estructural",
                        ],
                        "puntos": [
                            "El síncope se define como una pérdida transitoria del estado de conciencia debida a hipoperfusión cerebral global transitoria, caracterizada por inicio rápido, duración breve y recuperación completa y espontánea. Debe distinguirse desde el interrogatorio de crisis epilépticas (fase tónico-clónica prolongada, mordedura lateral de lengua, confusión posictal >5 min), hipoglucemia, accidente isquémico transitorio vertebrobasilar, caídas mecánicas y pseudosíncope psicógeno.",
                            "El síncope reflejo (neuromediado) es la causa más frecuente y conlleva pronóstico benigno en ausencia de traumatismo. Incluye el vasovagal (desencadenado por bipedestación prolongada, calor, dolor o estrés emocional, precedido de pródromos autonómicos como diaforesis, náusea, palidez y visión en túnel), el situacional (micción, defecación, tos, deglución) y el síndrome del seno carotídeo (adultos mayores al girar el cuello o afeitarse).",
                            "La hipotensión ortostática (HO) ocurre por falla en la vasoconstricción compensatoria al incorporarse: se define por una caída sostenida de la PAS >=20 mmHg o de la PAD >=10 mmHg (o PAS <90 mmHg) en los primeros 1 a 3 minutos de bipedestación. Las causas más comunes en pisos de Medicina Interna son depleción de volumen (hemorragia, deshidratación), fármacos (antihipertensivos, diuréticos, bloqueadores alfa, antidepresivos) y falla autonómica (neuropatía diabética, enfermedad de Parkinson, amiloidosis).",
                            "El síncope cardiaco es la categoría de mayor mortalidad a un año (hasta 20–30 % sin tratamiento) y se divide en arrítmico —bradiarritmias (enfermedad del nodo sinusal, bloqueo AV avanzado), taquiarritmias (TV, torsades de pointes, TSV rápida) o canalopatías (QT largo, Brugada)— y estructural/obstructivo (estenosis aórtica severa, MCH obstructiva, tromboembolia pulmonar masiva, taponamiento cardiaco o disección aórtica).",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-hp-sincope",
                            "Clasificación clínica del síncope (reflejo, ortostático y cardiaco) con sus detonantes y claves semiológicas.",
                        ),
                    },
                    {
                        "titulo": "5. Evaluación inicial obligatoria y estratificación de riesgo en síncope",
                        "rotulos": [
                            "Los cuatro pilares de la valoración inicial",
                            "Banderas rojas clínicas de alto riesgo",
                            "Hallazgos ECG de alto riesgo obligatorios",
                            "Criterios de ingreso frente a egreso seguro",
                        ],
                        "puntos": [
                            "Todo paciente con síncope exige cuatro pasos iniciales ineludibles que establecen la etiología o el riesgo en más del 50 % de los casos: 1) anamnesis exhaustiva incluyendo testigos (posición, actividad, pródromos, duración, recuperación, fármacos e historia familiar de muerte súbita); 2) exploración cardiovascular y neurológica focal; 3) medición de presión arterial en decúbito supino y tras 1–3 minutos de pie; y 4) electrocardiograma de 12 derivaciones.",
                            "Las banderas rojas clínicas de alto riesgo que señalan origen cardiaco u otras emergencias vitales son: síncope durante el esfuerzo físico o en decúbito supino, ausencia total de pródromos con traumatismo grave, palpitaciones súbitas inmediatamente previas, antecedente de cardiopatía estructural o IC, historia familiar de muerte súbita prematura (<40–50 años), anemia significativa/sangrado digestivo o dolor torácico/disnea acompañante (descartar TEP, IAM o disección).",
                            "El ECG de 12 derivaciones debe escrutarse metódicamente buscando marcadores de alto riesgo arrítmico: bradicardia sinusal <40 lpm o pausas >3 s, bloqueo AV de segundo grado Mobitz II o completo, bloqueo bifascicular o QRS >=120 ms, taquicardia ventricular no sostenida, preexcitación ventricular (onda delta/WPW), intervalo QTc prolongado (>460 ms), patrón de Brugada tipo 1 (elevación ST en silla/coved en V1–V2), signos de MAVD (ondas T invertidas V1–V3, onda épsilon), isquemia aguda o hipertrofia ventricular grave.",
                            "Los pacientes con cualquier criterio clínico o ECG de alto riesgo deben hospitalizarse en telemetría continua para estudio diagnóstico rápido. Por el contrario, un adulto joven sin cardiopatía, con pródromos vasovagales típicos en bipedestación, exploración y ECG rigurosamente normales corresponde a bajo riesgo y puede egresarse desde urgencias con educación, evitando tomografías craneales, EEG o Doppler carotídeo rutinarios (rendimiento <1 % sin focalización neurológica).",
                        ],
                        "ejercicio": {
                            "pregunta": "Varón de 59 años con antecedente de hipertensión ingresa tras desmayarse súbitamente mientras subía una pendiente, sin pródromos, sufriendo fractura nasal. Su PA de pie no cae, pero el ECG muestra bloqueo de rama derecha más hemibloqueo anterior izquierdo y PR de 230 ms. ¿Puede egresarse con Holter ambulatorio?",
                            "respuesta": "No. Presenta múltiples criterios de alto riesgo (síncope en esfuerzo, sin pródromos con trauma y trastorno avanzado de conducción —bloqueo trifascicular/bifascicular con PR largo—). Requiere ingreso inmediato con monitorización telemétrica, ecocardiograma (descartar EA/cardiopatía) y evaluación electrofisiológica/marcapasos.",
                        },
                        "figura": fig_svg(
                            "mi-r2-b1-svg-hp-sincope",
                            "Criterios de alto riesgo clínico y electrocardiográfico que obligan a hospitalización y telemetría en el abordaje del síncope.",
                        ),
                    },
                    {
                        "titulo": "6. Estudios dirigidos de segunda línea y tratamiento según mecanismo",
                        "rotulos": [
                            "Ecocardiograma y selección del monitor cardiaco",
                            "Mesa inclinada y masaje del seno carotídeo",
                            "Manejo práctico del síncope vasovagal y ortostático",
                            "Terapia definitiva del síncope cardiaco",
                        ],
                        "puntos": [
                            "El ecocardiograma se indica ante cualquier sospecha de cardiopatía estructural, soplo, ECG anormal o síncope de esfuerzo. La monitorización del ritmo debe ajustarse a la frecuencia de los episodios: Holter de 24–48 horas solo si los síntomas son casi diarios; parche/monitor externo de 14–30 días si son semanales o mensuales; y grabador de eventos implantable (ILR, batería de 3 años) para síncopes recurrentes inexplicados de alto riesgo o esporádicos.",
                            "La prueba de mesa inclinada (tilt test) no es necesaria cuando la historia vasovagal es típica, pero resulta útil para confirmar susceptibilidad refleja, diferenciar hipotensión ortostática tardía o desenmascarar pseudosíncope. El masaje del seno carotídeo se reserva para mayores de 40 años con síncope inexplicado compatible (positivo si pausa >=3 s o caída PAS >=50 mmHg con síntomas), siempre descartando antes soplo carotídeo o EVC/AIT en los últimos 3 meses.",
                            "El manejo del síncope vasovagal es fundamentalmente no farmacológico: tranquilizar, evitar gatillos, hidratación generosa (2–3 L/día), liberalización de sodio si no hay HTA/IC y maniobras isométricas de contrapresión física (cruzar piernas, apretar puños/tracción de brazos) al notar los primeros pródromos. En la hipotensión ortostática el paso más efectivo es deprescribir diuréticos/vasodilatadores, elevar la cabecera de la cama, usar medias compresivas hasta la cintura y, en casos neurogénicos refractarios, prescribir midodrina (agonista alfa-1; evitar antes de dormir por hipertensión supina) o fludrocortisona.",
                            "El síncope cardiaco se trata atacando directamente su mecanismo: implante de marcapasos definitivo en bradiarritmias sintomáticas o bloqueo AV avanzado, desfibrilador automático implantable (DAI) en riesgo elevado de muerte súbita (TV/FV, cardiopatía estructural con FEVI <=35 %, Brugada/QT largo de alto riesgo), ablación con catéter en TSV/WPW o TV focal, y corrección valvular o revascularización en lesiones estructurales.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Síntesis operativa: clasificación de hipertensión pulmonar y estratificación del síncope",
                    "columnas": ["Categoría / Perfil", "Criterio diagnóstico clave", "Estudio confirmatorio / clave", "Conducta terapéutica o error a evitar"],
                    "filas": [
                        ["HP Grupo 1 (HAP)", "PAPm >20, PCP <=15, RVP >2 UW (precapilar)", "Cateterismo derecho + prueba vasorreactividad", "Terapia dual inicial (ERA + iPDE-5); prostanoides/sotatercept si alto riesgo"],
                        ["HP Grupo 2 (Izquierda)", "PAPm >20 y PCP >15 mmHg (~70 % de los casos)", "ETT (FEVI, diástole, válvulas) +/- CCD", "Tratar IC/valvulopatía. PROHIBIDO vasodilatadores pulmonares (causan EAP)"],
                        ["HP Grupo 4 (HPTEC)", "Precapilar con trombos crónicos organizados", "Gammagrama V/Q (tamizaje) + angio-TC/CCD", "Anticoagulación indefinida + PEA curativa (o BPA + riociguat si inoperable)"],
                        ["Síncope reflejo bajo riesgo", "Bipedestación, calor/estrés, pródromos, ECG normal", "Historia + PA ortostática + ECG 12 derivaciones", "Egreso seguro + agua/sal + contrapresión física; evitar TC craneal/EEG inútiles"],
                        ["Síncope ortostático", "Caída PAS >=20 o PAD >=10 mmHg a 1–3 min de pie", "PA decúbito/bipedestación + revisión de fármacos", "Deprescribir hipotensores, medias compresivas; midodrina o fludrocortisona"],
                        ["Síncope cardiaco / alto riesgo", "En esfuerzo/supino, sin pródromos, cardiopatía o ECG anormal", "Ingreso con telemetría + ETT +/- ILR / EEF", "Marcapasos, DAI, ablación o cirugía valvular según mecanismo"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir sildenafilo, macitentán, riociguat o prostanoides en hipertensión pulmonar Grupo 2 por cardiopatía izquierda: induce congestión capilar aguda, edema agudo pulmonar y mayor mortalidad.",
                    "Confiar únicamente en una angio-TC pulmonar 'negativa' para descartar HPTEC en un paciente con HP precapilar sin realizar gammagrama V/Q: puede pasar por alto tromboembolia crónica distal curable.",
                    "Dar de alta desde urgencias a un paciente con síncope ocurrido durante el esfuerzo físico, en decúbito supino, sin pródromos o con bloqueo bifascicular/QTc >460 ms/Brugada en el ECG.",
                    "Solicitar rutinariamente tomografía de cráneo, electroencefalograma y Doppler carotídeo en un síncope vasovagal típico sin déficit neurológico focal ni traumatismo craneal.",
                ],
                "perlas": [
                    "La guía ESC/ERS 2022 define hipertensión pulmonar por PAPm >20 mmHg en cateterismo derecho y enfermedad vascular precapilar por PCP <=15 mmHg con RVP >2 UW.",
                    "El gammagrama pulmonar V/Q es obligatorio para tamizar HPTEC en toda HP precapilar; un estudio V/Q normal excluye prácticamente el Grupo 4.",
                    "En HP Grupo 2 jamás prescribas vasodilatadores pulmonares; y en HP Grupo 4 jamás combines riociguat con inhibidores de PDE-5 por riesgo de hipotensión severa.",
                    "Todo síncope se evalúa inicialmente con cuatro herramientas obligatorias: historia con testigos, exploración física, presión arterial decúbito/bipedestación (1–3 min) y ECG de 12 derivaciones.",
                    "Elige el monitor cardiaco según la frecuencia del síncope: el Holter de 24 horas rara vez sirve para eventos esporádicos, donde el grabador implantable (ILR) ofrece el mayor rendimiento.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al cuarto tema de Cardiología Clínica Intermedia: hipertensión pulmonar y síncope. Dos síndromes distintos que comparten una exigencia común para el internista R2: no dejarte llevar por etiquetas superficiales. Hoy aprenderás a separar los cinco grupos hemodinámicos de la hipertensión pulmonar y a detectar en segundos al paciente con síncope en riesgo real de muerte súbita.",
                "puentes": [
                    "Comencemos por la base hemodinámica de la hipertensión pulmonar: los nuevos umbrales ESC/ERS 2022 y el papel complementario del ecocardiograma y el cateterismo derecho.",
                    "Recorramos ahora los cinco grupos clínicos de HP y el orden lógico de estudios donde el gammagrama V/Q no puede faltar.",
                    "Pasemos al tratamiento específico de la HP: cuándo iniciar terapia oral combinada, cuándo operar HPTEC y por qué jamás usar vasodilatadores pulmonares en el Grupo 2.",
                    "Cambiamos ahora al segundo gran tema de la sesión: fisiopatología del síncope y cómo distinguir clínicamente sus mecanismos reflejo, ortostático y cardiaco.",
                    "Entremos al punto decisivo en urgencias y hospitalización: los cuatro pilares de la evaluación inicial y las banderas rojas clínicas y del ECG que obligan a ingresar.",
                    "Cerraremos con la selección inteligente de estudios de segunda línea —desde la mesa inclinada hasta el grabador implantable— y el tratamiento específico de cada tipo de síncope.",
                ],
                "cierre": "Conserva estas reglas prácticas para tu rotación: confirma la HP precapilar con cateterismo y V/Q, prohíbe vasodilatadores pulmonares en cardiopatía izquierda, y ante cada síncope revisa presión ortostática, banderas rojas de esfuerzo y cada milímetro del ECG antes de decidir egreso o telemetría.",
            },
            "guias": [
                {"nombre": "ESC/ERS Guidelines for the Diagnosis and Treatment of Pulmonary Hypertension (Eur Heart J 2022)", "anio": 2022, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Pulmonary-Hypertension-Guidelines"},
                {"nombre": "ESC Guidelines for the Diagnosis and Management of Syncope (Eur Heart J 2018)", "anio": 2018, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/Syncope-Guidelines-on-Diagnosis-and-Management-of"},
                {"nombre": "ACC/AHA/HRS Guideline for the Evaluation and Management of Patients With Syncope (Circulation 2017)", "anio": 2017, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000000499"},
                {"nombre": "STELLAR Trial — Phase 3 Trial of Sotatercept for Treatment of Pulmonary Arterial Hypertension (NEJM 2023)", "anio": 2023, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2213558"},
            ],
            "tarjetas": [
                card("¿Qué valores en cateterismo cardiaco derecho definen hipertensión pulmonar y HP precapilar según ESC/ERS 2022?", "HP: PAPm >20 mmHg en reposo. HP precapilar: PAPm >20 mmHg, PCP <=15 mmHg y RVP >2 Unidades Wood (UW)."),
                card("¿Qué parámetro ecocardiográfico inicial estima la probabilidad de hipertensión pulmonar en el tamizaje?", "La velocidad pico de regurgitación tricuspídea (VRT >2.8 m/s sugiere probabilidad intermedia-alta, >3.4 m/s alta) integrada con signos indirectos de sobrecarga del ventrículo derecho."),
                card("¿Qué estudio de imagen es obligatorio en toda HP precapilar inexplicada para descartar HPTEC (Grupo 4)?", "Gammagrama pulmonar de ventilación/perfusión (V/Q), por su sensibilidad superior (>95 %) frente a la angio-TC para enfermedad tromboembólica crónica distal."),
                card("¿Cuál es la causa más frecuente de hipertensión pulmonar en hospitalización y qué fármacos están estrictamente prohibidos en ella?", "Grupo 2 (cardiopatía izquierda, ~70 % de los casos). Están prohibidos los vasodilatadores pulmonares (iPDE-5, ERA, riociguat, prostanoides) porque desencadenan edema agudo pulmonar."),
                card("¿En qué pacientes con HP se realiza prueba aguda de vasorreactividad durante el cateterismo derecho?", "Exclusivamente en Grupo 1 HAP idiopática, hereditaria o inducida por fármacos/toxinas, para identificar a la minoría (<10 %) candidata a bloqueadores de canales de calcio a dosis altas."),
                card("¿Cuál es el tratamiento de primera elección en HPTEC (Grupo 4) operable y qué opciones existen si es inoperable?", "Anticoagulación indefinida + tromboendarterectomía pulmonar quirúrgica (PEA, potencialmente curativa). Si es inoperable o persiste HP residual: angioplastia pulmonar con balón (BPA) y riociguat."),
                card("¿Qué terapia farmacológica inicial se recomienda en HAP (Grupo 1) de riesgo bajo o intermedio sin vasorreactividad?", "Terapia oral combinada dual desde el inicio con un antagonista del receptor de endotelina (macitentán o ambrisentán) más un inhibidor de PDE-5 (tadalafilo o sildenafilo)."),
                card("¿Cuáles son los cuatro pilares obligatorios en la evaluación inicial de todo paciente con síncope?", "1) Historia clínica detallada (incluyendo testigos), 2) exploración cardiovascular y neurológica, 3) PA en decúbito supino y a los 1–3 min de bipedestación, y 4) ECG de 12 derivaciones."),
                card("¿Qué criterio define la hipotensión ortostática clásica durante la evaluación del síncope?", "Caída sostenida de la presión arterial sistólica >=20 mmHg o diastólica >=10 mmHg (o descenso de PAS <90 mmHg) en los primeros 1 a 3 minutos al pasar de decúbito a bipedestación."),
                card("¿Qué cinco signos electrocardiográficos de alto riesgo obligan a hospitalizar con telemetría a un paciente con síncope?", "Bloqueo AV Mobitz II/completo o pausa >3 s, bloqueo bifascicular/QRS >=120 ms, QTc >460 ms, patrón de Brugada tipo 1 y preexcitación WPW (también MAVD, isquemia o TVNS)."),
                card("¿Qué maniobras de primera línea reducen recurrencias en el síncope vasovagal y qué fármacos se reservan en hipotensión ortostática neurogénica refractaria?", "Vasovagal: educación, agua 2–3 L/d, sal y contrapresión física isométrica. Ortostática refractaria tras deprescribir hipotensores: medias compresivas, midodrina (agonista alfa-1) o fludrocortisona."),
                card("¿Qué dispositivo de monitorización cardiaca tiene mayor rendimiento diagnóstico en un paciente con síncopes inexplicados que ocurren cada 3 a 6 meses?", "Grabador de eventos cardiacos implantable (ILR), que vigila continuamente el ritmo hasta por 3 años; un Holter de 24–48 horas tiene rendimiento muy bajo en eventos esporádicos."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 48 años con esclerosis sistémica limitada presenta disnea progresiva. Su cateterismo cardiaco derecho muestra PAPm de 34 mmHg, PCP de 9 mmHg y RVP de 5.6 UW; el gammagrama V/Q es normal y la TC pulmonar sin EPID significativa. ¿Cómo clasificas esta HP y qué terapia inicial eliges?",
                    [
                        "HP poscapilar Grupo 2; iniciar solo furosemida",
                        "HP precapilar Grupo 1 (HAP asociada a esclerosis sistémica); iniciar terapia oral combinada dual con antagonista de receptor de endotelina más inhibidor de PDE-5",
                        "HP Grupo 4; indicar tromboendarterectomía pulmonar inmediata",
                        "Presión pulmonar normal porque la PAPm es menor a 40 mmHg",
                    ],
                    1,
                    "Cumple criterios ESC/ERS 2022 de HP precapilar (PAPm >20, PCP <=15, RVP >2 UW) en contexto de esclerosis sistémica sin EPID ni HPTEC (Grupo 1); la primera línea es terapia dual ERA + iPDE-5.",
                ),
                preg(
                    "Un paciente de 66 años con antecedente de tromboembolia pulmonar hace 2 años persiste con disnea clase III y VRT de 3.6 m/s en ETT; una angio-TC externa se reportó 'sin trombos proximales evidentes'. ¿Cuál es el siguiente paso diagnóstico obligado para descartar HPTEC?",
                    [
                        "Descartar definitivamente HPTEC y diagnosticar HAP idiopática",
                        "Realizar gammagrama pulmonar de ventilación/perfusión (V/Q) por su sensibilidad superior para enfermedad tromboembólica crónica distal",
                        "Solicitar una prueba de mesa inclinada",
                        "Iniciar sildenafilo empíricamente sin cateterismo derecho",
                    ],
                    1,
                    "El gammagrama V/Q es la prueba de elección de tamizaje para HPTEC (>95 % sensibilidad) porque detecta defectos crónicos segmentarios/subsegmentarios que a menudo escapan a una angio-TC rutinaria.",
                ),
                preg(
                    "Un varón de 74 años con estenosis mitral moderada y FEVI de 55 % presenta PSAP estimada en 60 mmHg; en su CCD tiene PAPm 38 mmHg, PCP 25 mmHg y RVP 2.2 UW. Un colega sugiere añadir macitentán y sildenafilo para bajar la presión pulmonar. ¿Cuál es la postura correcta?",
                    [
                        "Aceptar sildenafilo únicamente por vía oral",
                        "Contraindicar categóricamente vasodilatadores pulmonares específicos (es HP Grupo 2) por alto riesgo de edema agudo pulmonar y enfocar el manejo en la cardiopatía izquierda",
                        "Iniciar epoprostenol IV en bomba continua",
                        "Añadir riociguat combinado con tadalafilo",
                    ],
                    1,
                    "Los vasodilatadores pulmonares están contraindicados en la HP Grupo 2 por cardiopatía izquierda; además, la combinación riociguat + iPDE-5 está formalmente contraindicada en cualquier escenario.",
                ),
                preg(
                    "Una estudiante de 22 años sana sufre un desmayo de 20 segundos mientras esperaba de pie en el metro caluroso; sintió calor, náusea, visión borrosa y sudoración antes de caer, y recuperó lucidez total en segundos sin déficit. Su exploración, PA ortostática y ECG de 12 derivaciones son normales. ¿Cuál es el manejo apropiado?",
                    [
                        "Hospitalizar en telemetría y solicitar TC de cráneo, EEG y Doppler carotídeo",
                        "Diagnosticar síncope vasovagal de bajo riesgo, egresar con educación sobre hidratación, sal y maniobras de contrapresión física sin estudios neurológicos innecesarios",
                        "Implantar de inmediato un grabador de eventos implantable (ILR)",
                        "Iniciar midodrina y fludrocortisona en urgencias",
                    ],
                    1,
                    "Cuadro clásico de síncope vasovagal de bajo riesgo; no requiere ingreso ni neuroimagen/EEG, y se maneja con educación, hidratación y maniobras isométricas de contrapresión.",
                ),
                preg(
                    "¿Cuál de los siguientes pacientes con síncope tiene una indicación INMEDIATA de hospitalización con monitorización telemétrica?",
                    [
                        "Joven de 20 años con desmayo tras punción venosa, pródromos típicos y ECG normal",
                        "Varón de 53 años que se desplomó sin pródromos mientras corría y presenta en el ECG elevación del ST tipo coved >2 mm con onda T negativa en V1–V2 (patrón Brugada tipo 1)",
                        "Mujer de 31 años con mareo y visión negra al permanecer 40 minutos de pie en ceremonia bajo el sol, con recuperación instantánea",
                        "Adulto de 45 años con síncope tras tos intensa en crisis de bronquitis y ECG normal",
                    ],
                    1,
                    "Síncope en esfuerzo sin pródromos sumado a patrón electrocardiográfico de Brugada tipo 1 constituye altísimo riesgo de muerte súbita arrítmica y exige ingreso inmediato y evaluación para DAI.",
                ),
                preg(
                    "Un varón de 76 años con diabetes mellitus de 20 años de evolución e hipertensión sufre síncope al levantarse de la cama por las mañanas. Toma hidroclorotiazida, tamsulosina, amlodipino y losartán. Su PA pasa de 146/84 mmHg en decúbito a 108/64 mmHg a los 2 minutos de pie sin taquicardia compensatoria. ¿Cuál es el primer paso terapéutico?",
                    [
                        "Iniciar amiodarona oral por probable arritmia oculta",
                        "Deprescribir o ajustar fármacos hipotensores/diuréticos/alfa-bloqueadores (hidroclorotiazida y tamsulosina), indicar medidas posturales/medias compresivas y considerar midodrina si persiste falla autonómica",
                        "Realizar cardioversión eléctrica sincronizada",
                        "Indicar restricción estricta de agua y sodio a <1 L/día",
                    ],
                    1,
                    "Cumple definición de hipotensión ortostática neurogénica agravada por polifarmacia (caída >=20/10 mmHg sin respuesta cronotrópica). El primer paso es retirar fármacos causantes y aplicar medidas físicas antes de midodrina.",
                ),
                preg(
                    "Un hombre de 64 años con HPTEC distal considerada inoperable por el equipo quirúrgico ya recibe anticoagulación indefinida, pero persiste en clase funcional III con PAPm de 42 mmHg. ¿Qué fármaco específico está aprobado para mejorar su hemodinámica y capacidad de ejercicio?",
                    [
                        "Riociguat (estimulador de la guanilato ciclasa soluble), combinado con valoración de angioplastia pulmonar con balón (BPA)",
                        "Verapamilo 480 mg diarios",
                        "Riociguat combinado simultáneamente con sildenafilo 20 mg cada 8 horas",
                        "Dexametasona oral crónica",
                    ],
                    0,
                    "En HPTEC inoperable o persistente tras PEA, riociguat (junto con BPA) es el tratamiento médico de elección; jamás debe combinarse con iPDE-5 por hipotensión severa.",
                ),
                preg(
                    "Una mujer de 63 años con cardiopatía estructural leve (FEVI 52 %) sufrió tres síncopes inexplicados sin pródromos en los últimos 14 meses; el ETT, prueba de esfuerzo y Holter de 48 horas no detectaron la causa. ¿Qué estudio ofrece el mayor rendimiento para documentar una arritmia intermitente?",
                    [
                        "Repetir un Holter de 24 horas cada semana",
                        "Implante de un grabador de eventos cardiacos subcutáneo (ILR)",
                        "Electroencefalograma de sueño de 30 minutos",
                        "Angio-TC de vasos carotídeos",
                    ],
                    1,
                    "Ante síncopes recurrentes inexplicados de baja frecuencia (cada varios meses) tras evaluación inicial negativa, el grabador implantable (ILR) ofrece el máximo rendimiento diagnóstico de correlación síntoma-ritmo.",
                ),
            ],
            "caso": {
                "titulo": "Síncope de alto riesgo en piso: estratificación ECG y prevención de muerte súbita",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Te llaman a urgencias para valorar a un varón de 63 años que perdió súbitamente el conocimiento durante 30 segundos mientras caminaba rápido hacia su consulta, sin pródromos autonómicos, sufriendo una herida cortante en la ceja; recuperó el estado de alerta completo de inmediato sin confusión posictal ni incontinencia. Tiene antecedente de hipertensión y un hermano fallecido súbitamente a los 49 años. PA decúbito 132/78 mmHg, PA a 2 min de pie 128/76 mmHg, FC 54 lpm, sin soplos. ¿Cuál es tu acción diagnóstica inicial obligatoria?",
                        "opciones": [
                            {
                                "t": "Realizar de inmediato un ECG de 12 derivaciones e identificar el cuadro como síncope de alto riesgo (esfuerzo, ausencia de pródromos, trauma e historia familiar de muerte súbita) que requiere monitorización telemétrica",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Evaluación de libro: completaste los cuatro pilares iniciales (historia, exploración, PA ortostática negativa y ECG inmediato) y reconociste de entrada las banderas rojas de origen cardiaco.",
                            },
                            {
                                "t": "Solicitar primero tomografía de cráneo y electroencefalograma antes de tomar un ECG por sospecha de crisis convulsiva",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Enfoque incorrecto: la recuperación inmediata sin fase posictal ni movimientos tónico-clónicos apunta a síncope; el ECG de 12 derivaciones es obligatorio e inmediato en todo síncope.",
                            },
                            {
                                "t": "Suturar la ceja y egresar a casa con diagnóstico de síncope vasovagal porque la PA ortostática fue normal",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Peligroso: el síncope durante el esfuerzo, sin pródromos y con antecedente familiar de muerte súbita tiene alto riesgo de mortalidad cardiaca y prohíbe el egreso sin estudio.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "El ECG de 12 derivaciones muestra ritmo sinusal a 52 lpm, intervalo PR de 240 ms, bloqueo completo de rama derecha (QRS 144 ms) y desviación extrema del eje a la izquierda (-60°, hemibloqueo anterior izquierdo). Los laboratorios generales (Hb 14.2, K+ 4.3, troponina normal) no muestran alteraciones agudas. ¿Cuál es el plan diagnóstico hospitalario correcto?",
                        "opciones": [
                            {
                                "t": "Ingresar en cama con telemetría continua, realizar ecocardiograma transtorácico (para descartar cardiopatía estructural/valvulopatía) y solicitar valoración por electrofisiología dado el bloqueo bifascicular con PR prolongado",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Exacto: el bloqueo bifascicular más PR prolongado ('trifascicular') en un paciente con síncope sin pródromos señala altísima probabilidad de bloqueo AV paroxístico de alto grado.",
                            },
                            {
                                "t": "Dar de alta con un Holter de 24 horas ambulatorio programado para dentro de dos semanas",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Inseguro: dejar salir del hospital a un paciente con bloqueo bifascicular y síncope inexplicado de alto riesgo lo expone a un bloqueo AV completo con asistolia en casa.",
                            },
                            {
                                "t": "Iniciar metoprolol 50 mg cada 12 horas para protegerlo contra arritmias rápidas",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Contraproducente y riesgoso: administrar un betabloqueador ante enfermedad severa del sistema de conducción His-Purkinje puede precipitar un bloqueo AV completo.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "El ecocardiograma descarta estenosis aórtica y reporta FEVI preservada de 60 % sin hipertrofia severa. Durante la primera noche en telemetría, el paciente presenta un nuevo episodio presincopal acompañado en el trazo de un bloqueo AV completo paroxístico con pausa ventricular de 5.2 segundos. ¿Cuál es el tratamiento definitivo?",
                        "opciones": [
                            {
                                "t": "Implante de marcapasos definitivo bicameral (DDD) con monitoreo intrahospitalario y disponibilidad de marcapasos transcutáneo/transvenoso hasta el procedimiento",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Resolución definitiva: el bloqueo AV completo paroxístico sintomático es indicación Clase I de marcapasos definitivo, previniendo recurrencias y muerte súbita bradiarrítmica.",
                            },
                            {
                                "t": "Realizar una prueba de mesa inclinada para confirmar componente vasovagal antes de decidir dispositivo",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Innecesario y riesgoso: la telemetría ya demostró correlación diagnóstica definitiva con bloqueo AV completo paroxístico de 5.2 segundos.",
                            },
                            {
                                "t": "Egresar con midodrina oral y medias de compresión elástica",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Inadecuado: la midodrina trata la hipotensión ortostática y no protege contra la asistolia por bloqueo AV infrahisiano.",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El paciente recibe un marcapasos definitivo bicameral al día siguiente sin complicaciones. Egresa asintomático con función de marcapasos óptima y sin nuevos episodios sincopales en su seguimiento.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Cardiología preventiva avanzada y síndromes aórticos agudos
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r2-b1-preventiva-sindromes-aorticos",
            "titulo": "Cardiología preventiva avanzada y síndromes aórticos agudos",
            "anio": "R2",
            "bloque": 1,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Algoritmo emergente de síndromes aórticos agudos (Stanford A/B y terapia anti-impulso) y escalera hipolipemiante de muy alto riesgo (LDL <55/<40, PCSK9, bempedoico, Lp(a) e IPE)",
            "minutos": 18,
            "preguntaInicial": "Un varón hipertenso de 58 años llega con dolor interescapular desgarrante súbito, PA de 196/108 mmHg en brazo derecho frente a 162/90 mmHg en brazo izquierdo y FC de 112 lpm; semanas después, otro paciente de 56 años que sufrió dos infartos en 18 meses mantiene LDL-C de 88 mg/dL pese a atorvastatina 80 mg más ezetimiba: ¿cuál es el orden exacto de fármacos IV en el síndrome aórtico y qué meta de LDL-C y terapia avanzada corresponden al paciente de riesgo extremo?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Esta lección integra dos extremos de la cardiología clínica intermedia indispensables para el R2: por un lado, los síndromes aórticos agudos —la emergencia vascular más letal de urgencias, donde cada hora sin diagnóstico ni terapia anti-impulso incrementa la mortalidad— y, por otro, la cardiología preventiva avanzada de muy alto riesgo, donde el dominio de metas intensivas de LDL-C, inhibidores de PCSK9, ácido bempedoico, lipoproteína (a) y riesgo residual transforma la sobrevida a largo plazo.",
                "secciones": [
                    {
                        "titulo": "1. Síndromes aórticos agudos: espectro clínico, ADD-RS y diagnóstico por imagen",
                        "rotulos": [
                            "Tríada patológica: disección, HIM y UAP",
                            "Presentación clínica y signos de malperfusión",
                            "Score ADD-RS y papel del dímero D",
                            "Angio-TC sincronizada y ETE en inestables",
                        ],
                        "puntos": [
                            "Los síndromes aórticos agudos (SAA) engloban tres entidades interrelacionadas que comparten riesgo de ruptura y manejo inicial: la disección aórtica clásica (~80 %, desgarro intimal que crea una luz falsa con colgajo intimal), el hematoma intramural (HIM, hemorragia de vasa vasorum en la capa media sin desgarro intimal visible) y la úlcera aterosclerótica penetrante (UAP, placa ulcerada que penetra la lámina elástica interna en ancianos hipertensos).",
                            "El síntoma cardinal es dolor torácico anterior (aorta ascendente) o interescapular (descendente) de inicio súbito, intensidad máxima desde el primer segundo y carácter desgarrante o lancinante. Los factores predisponentes mayores son hipertensión crónica no controlada (~75 %), aorta bicúspide, síndrome de Marfan/Loeys-Dietz/Ehlers-Danlos vascular, cocaína y embarazo. Busca déficit de pulsos, diferencia de PAS >20 mmHg entre brazos, soplo diastólico nuevo (IAo), taponamiento o déficit neurológico/mesentérico/renal por malperfusión.",
                            "La probabilidad clínica se estratifica con el score ADD-RS (0–3 puntos: condición de alto riesgo, dolor típico y hallazgos físicos de alto riesgo). Si ADD-RS es 0–1 (probabilidad baja-intermedia), un dímero D <500 ng/mL presenta sensibilidad >95 % para descartar SAA de forma segura; si ADD-RS es >=2 o existe alta sospecha clínica, se omite el dímero D y se solicita imagen aórtica inmediata sin demoras.",
                            "El estándar de oro en pacientes estables es la angio-TC aórtica sincronizada con ECG desde troncos supraaórticos hasta arterias femorales (sensibilidad y especificidad >98 %), que delimita colgajo intimal, luz verdadera/falsa y malperfusión de ramas. En pacientes hemodinámicamente inestables que no pueden trasladarse al tomógrafo, la ecocardiografía transesofágica (ETE) a pie de cama confirma disección proximal, IAo aguda y taponamiento.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b1-diseccion-aortica",
                            "Anatomía de los síndromes aórticos agudos (disección Stanford A y B, hematoma intramural y úlcera penetrante) y complicaciones inmediatas.",
                        ),
                    },
                    {
                        "titulo": "2. Clasificación de Stanford, terapia anti-impulso y cirugía frente a TEVAR",
                        "rotulos": [
                            "Stanford A (emergencia quirúrgica) vs Stanford B",
                            "Orden estricto de terapia anti-impulso IV",
                            "Errores letales: vasodilatador aislado y trombólisis",
                            "Indicaciones de TEVAR en Stanford B complicada",
                        ],
                        "puntos": [
                            "La clasificación de Stanford define la conducta inmediata: el tipo A compromete la aorta ascendente (con o sin extensión descendente, equivalente a DeBakey I y II) y es una EMERGENCIA QUIRÚRGICA ABSOLUTA por mortalidad de 1–2 % por hora secundaria a taponamiento, ruptura libre, insuficiencia aórtica aguda, oclusión coronaria (más frecuente coronaria derecha simulando IAMCEST inferior) o EVC. El tipo B afecta exclusivamente la aorta distal a la arteria subclavia izquierda (DeBakey III).",
                            "Antes y durante la confirmación diagnóstica debe iniciarse terapia anti-impulso en ORDEN ESTRICTO para reducir la fuerza de cizallamiento (dP/dt): 1) analgesia opioide IV (morfina o fentanilo para frenar la descarga adrenérgica); 2) betabloqueador IV titulable (esmolol o labetalol; si contraindicado, diltiazem o verapamilo IV) hasta alcanzar frecuencia cardiaca <60 lpm; y 3) solo DESPUÉS de lograr control de FC, añadir un vasodilatador IV (nicardipino, clevidipino o nitroprusiato) si la PAS sigue >120 mmHg, buscando meta de PAS 100–120 mmHg.",
                            "Dos errores en urgencias resultan catastróficos: administrar un vasodilatador puro (nitroprusiato o nicardipino) antes del betabloqueador induce taquicardia refleja, dispara dP/dt y propaga la disección; y anticoagular o trombolizar un dolor torácico con supuesto IAMCEST o TEP sin haber descartado una disección aórtica provoca hemorragia pericárdica fatal.",
                            "La disección Stanford B no complicada se maneja inicialmente con terapia anti-impulso médica intensiva y vigilancia estrecha; en cambio, la Stanford B complicada (síndrome de malperfusión visceral, renal o de extremidades, ruptura o hematoma periaórtico, dolor o hipertensión refractarios, o expansión rápida >5 mm/año) requiere reparación endovascular torácica (TEVAR) urgente para sellar el desgarro proximal y reexpandir la luz verdadera.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 60 años con disección aórtica Stanford A confirmada llega con PA 188/104 mmHg y FC 108 lpm; un interno propone iniciar de inmediato infusión de nitroprusiato IV para bajar la presión a 110 mmHg antes de avisar a cirugía. ¿Qué le corriges?",
                            "respuesta": "Nunca se administra un vasodilatador aislado antes del betabloqueador porque desencadena taquicardia refleja y aumenta el estrés de pared (dP/dt), propagando la disección. El orden obligatorio es: 1) analgesia opioide IV, 2) betabloqueador IV (esmolol/labetalol) hasta FC <60 lpm, 3) solo entonces vasodilatador IV para PAS 100–120 mmHg, mientras se activa cirugía cardiaca emergente.",
                        },
                        "figura": fig_svg(
                            "mi-r2-b1-svg-aorticos-preventiva",
                            "Protocolo anti-impulso paso a paso en síndromes aórticos agudos y escalera hipolipemiante de muy alto riesgo cardiovascular.",
                        ),
                    },
                    {
                        "titulo": "3. Estratificación avanzada del riesgo cardiovascular y metas intensivas de LDL-C",
                        "rotulos": [
                            "Muy alto riesgo y riesgo extremo (ESC/EAS)",
                            "Metas duales de LDL-C (<55 y <40 mg/dL)",
                            "ApoB y colesterol no-HDL en riesgo metabólico",
                            "Score de calcio coronario (CAC) en reclasificación",
                        ],
                        "puntos": [
                            "En cardiología preventiva avanzada, las metas lipídicas dependen de la categoría de riesgo global (ESC/EAS y ACC/AHA): pertenecen a MUY ALTO RIESGO los pacientes con enfermedad cardiovascular aterosclerótica (ECVA) clínica documentada (IAM, SCA, EVC isquémico, enfermedad arterial periférica o placa significativa por imagen), diabetes con daño a órgano blanco o >=3 factores mayores, ERC grave (TFG <30 mL/min) o hipercolesterolemia familiar con ECVA.",
                            "La premisa fisiopatológica demostrada en múltiples ensayos aleatorizados es que 'cuanto más bajo y más temprano el LDL-C, mayor beneficio sin límite inferior de toxicidad': en muy alto riesgo la meta dual obligatoria es LDL-C <55 mg/dL Y una reducción >=50 % desde el valor basal. En pacientes de RIESGO EXTREMO (segundo evento vascular en <2 años pese a estatina máxima tolerada) se recomienda una meta aún más agresiva de LDL-C <40 mg/dL.",
                            "En pacientes con hipertrigliceridemia, diabetes mellitus, obesidad o síndrome metabólico, el LDL-C calculado suele subestimar el número real de partículas aterogénicas pequeñas y densas. En ese perfil, medir apolipoproteína B (ApoB, meta <65 mg/dL en muy alto riesgo) y calcular colesterol no-HDL (colesterol total menos HDL, meta <85 mg/dL) captura con precisión toda la carga lipoproteica aterogénica.",
                            "En prevención primaria de riesgo limítrofe o intermedio (donde existe duda sobre iniciar estatina), el score de calcio coronario (CAC) por TC sin contraste reclasifica poderosamente el riesgo: un CAC = 0 permite diferir estatinas de forma segura durante 3–5 años (salvo diabetes, tabaquismo activo o historia familiar prematura), mientras que un CAC >=100 Unidades Agatston (o >=percentil 75) reclasifica hacia alto riesgo e indica estatina.",
                        ],
                    },
                    {
                        "titulo": "4. Escalera hipolipemiante moderna: estatinas, ezetimiba, iPCSK9 e inclisirán",
                        "rotulos": [
                            "Estatinas de alta intensidad como base",
                            "Combinación temprana con ezetimiba",
                            "Anticuerpos iPCSK9 (evolocumab y alirocumab)",
                            "Inclisirán (siARN) y adherencia semestral",
                        ],
                        "puntos": [
                            "El primer escalón en alto y muy alto riesgo es una estatina de alta intensidad (atorvastatina 40–80 mg o rosuvastatina 20–40 mg diarios), capaz de reducir el LDL-C en ~50 %. Sin embargo, más de la mitad de los pacientes post-SCA no alcanzan <55 mg/dL con monoterapia, por lo que las guías actuales respaldan la terapia combinada inicial (estatina alta intensidad + ezetimiba) desde el alta hospitalaria cuando el LDL-C basal supera 110–120 mg/dL.",
                            "Ezetimiba 10 mg diarios inhibe el transportador intestinal NPC1L1, aporta una reducción adicional de 18–24 % del LDL-C (alcanzando ~65 % en combinación con estatina alta), tiene un perfil de seguridad excelente y demostró reducción adicional de eventos cardiovasculares mayores en el ensayo IMPROVE-IT.",
                            "Si tras 4 a 6 semanas de estatina máxima tolerada más ezetimiba el LDL-C persiste por encima de la meta (<55 o <40 mg/dL), el siguiente escalón son los anticuerpos monoclonales inhibidores de PCSK9 (evolocumab 140 mg SC c/2 sem o 420 mg c/mes; alirocumab 75–150 mg SC c/2 sem). Al impedir la degradación lisosomal del receptor de LDL, reducen el LDL-C otro ~55–60 % (hasta ~85 % en triple terapia) y disminuyen IAM, EVC y revascularización (ensayos FOURIER y ODYSSEY OUTCOMES).",
                            "Inclisirán es un ARN pequeño de interferencia (siARN) que silencia específicamente la síntesis hepática de PCSK9: logra una reducción sostenida de ~50 % del LDL-C con solo dos inyecciones subcutáneas al año en mantenimiento (día 1, mes 3 y luego cada 6 meses administradas por personal de salud), representando una alternativa estratégica en pacientes con baja adherencia crónica.",
                        ],
                        "figura": fig_svg(
                            "mi-r2-b1-svg-aorticos-preventiva",
                            "Escalera hipolipemiante basada en metas: estatina de alta intensidad, ezetimiba, anticuerpos iPCSK9 e inclisirán.",
                        ),
                    },
                    {
                        "titulo": "5. Intolerancia a estatinas, ácido bempedoico y riesgo residual: Lp(a) e IPE",
                        "rotulos": [
                            "Evaluación objetiva de intolerancia a estatinas",
                            "Ácido bempedoico y evidencia CLEAR Outcomes",
                            "Lipoproteína (a): tamizaje único y significado",
                            "Icosapento de etilo en hipertrigliceridemia residual",
                        ],
                        "puntos": [
                            "Ante síntomas musculares asociados a estatinas (SAMS), la mayoría de los pacientes toleran una reexposición estructurada (descartar hipotiroidismo/interacciones, suspender 2–4 semanas, reiniciar otra estatina hidrófila o a dosis bajas/intermitentes como rosuvastatina 5–10 mg 2–3 veces/semana). Solo se define intolerancia real tras fracasar al menos dos estatinas distintas (una en su dosis mínima diaria).",
                            "El ácido bempedoico (180 mg VO diarios) es un profármaco inhibidor de la ATP-citrato liasa en la misma vía del colesterol que las estatinas, pero su enzima activadora (ACSVL1) solo existe en hígado y NO en músculo esquelético, por lo que NO produce miopatía. En el ensayo CLEAR Outcomes (pacientes intolerantes a estatinas) redujo LDL-C ~21 % y eventos cardiovasculares mayores en 13 %; vigila hiperuricemia/gota, elevación leve de creatinina y riesgo raro de ruptura tendinosa.",
                            "La lipoproteína (a) [Lp(a)] es una partícula similar al LDL unida covalentemente a apo(a), determinada >90 % por genética, altamente aterogénica, protrombótica y promotora de estenosis aórtica calcificada. Debe medirse al menos UNA VEZ en la vida adulta (especialmente ante ECVA prematura o historia familiar): valores >50 mg/dL (>125 nmol/L) elevan significativamente el riesgo y obligan a intensificar al máximo el control de LDL-C y factores modificables (terapias dirigidas como pelacarsén/olpasirán están en fase 3).",
                            "En pacientes de muy alto riesgo (ECVA o diabetes más >=2 factores) con LDL-C ya controlado en estatina pero triglicéridos residuales de 150–499 mg/dL, el icosapento de etilo (EPA purificado 2 g VO cada 12 h con alimentos) redujo eventos cardiovasculares mayores en 25 % en el ensayo REDUCE-IT (vigilar leve aumento de fibrilación auricular y sangrado menor). En contraste, los suplementos mixtos de omega-3 (EPA+DHA) y los fibratos (PROMINENT) NO reducen eventos cardiovasculares sobre estatinas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 62 años con ECVA coronaria e intolerancia documentada a tres estatinas distintas (mialgias incapacitantes) presenta LDL-C de 114 mg/dL con ezetimiba 10 mg, ácido úrico basal normal de 4.8 mg/dL y Lp(a) de 84 mg/dL. ¿Qué fármaco oral libre de miopatía puedes añadir y cómo impacta la Lp(a) en su manejo?",
                            "respuesta": "Puedes añadir ácido bempedoico 180 mg diarios (activado solo en hígado, sin miopatía; vigilar ácido úrico/gota) y valorar un inhibidor de PCSK9 si no alcanza <55 mg/dL. Su Lp(a) >50 mg/dL potencia el riesgo aterotrombótico y exige agresividad máxima sobre el LDL-C y control estricto de todos los factores de riesgo.",
                        },
                    },
                    {
                        "titulo": "6. Prevención secundaria integral y vigilancia a largo plazo post-SAA",
                        "rotulos": [
                            "Colchicina antiinflamatoria y protección cardiometabólica",
                            "Terapia antitrombótica dual de vía vascular (COMPASS)",
                            "Control de PA y vigilancia de imagen post-SAA",
                            "Aortopatías genéticas y tamizaje familiar",
                        ],
                        "puntos": [
                            "La prevención secundaria moderna ataca simultáneamente lípidos, inflamación y metabolismo: en pacientes con ECVA de alto riesgo e inflamación residual pese a control lipídico, colchicina a dosis bajas (0.5 mg/día, ensayos LoDoCo2 y COLCOT) reduce ~25–30 % los eventos isquémicos recurrentes (evitar si TFG <30 mL/min). Además, los aGLP-1 (semaglutida 2.4 mg en obesidad con ECVA sin diabetes, ensayo SELECT) e iSGLT2 reducen eventos mayores y mortalidad.",
                            "En pacientes con cardiopatía isquémica crónica o enfermedad arterial periférica de alto riesgo isquémico y bajo riesgo hemorrágico, la estrategia de doble vía (COMPASS: ácido acetilsalicílico 100 mg/día más rivaroxabán dosis vascular de 2.5 mg cada 12 horas) reduce significativamente el compuesto de muerte CV, IAM y EVC frente a aspirina sola.",
                            "Todos los sobrevivientes de un síndrome aórtico agudo (operados de Stanford A o manejados médica/endovascularmente por Stanford B) conservan riesgo elevado de dilatación aneurismática de la luz falsa y reintervención: requieren control estricto de PA (<120–130/80 mmHg con betabloqueador como eje), prohibición de tabaquismo y levantamiento isométrico extremo, y vigilancia seriada con angio-TC o angio-RM al mes 1, 6, 12 y luego anualmente.",
                            "Ante un SAA en menores de 60 años sin hipertensión grave, aorta torácica dilatada o historia familiar de disección, solicita evaluación genética para aortopatías hereditarias (síndrome de Marfan [FBN1], Loeys-Dietz [TGFBR1/2], Ehlers-Danlos vascular [COL3A1] y válvula bicúspide) e indica tamizaje ecocardiográfico de la raíz aórtica en todos los familiares de primer grado.",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b1-diseccion-aortica",
                            "Seguimiento crónico con angio-TC, control estricto de la presión arterial y detección de aortopatías hereditarias tras un síndrome aórtico agudo.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen ejecutivo: síndromes aórticos agudos y metas/fármacos en prevención avanzada",
                    "columnas": ["Escenario clínico", "Meta o umbral decisivo", "Primera línea / acción inmediata", "Regla de seguridad / alternativa clave"],
                    "filas": [
                        ["Disección Stanford A", "Aorta ascendente afectada (angio-TC / ETE)", "Anti-impulso IV + CIRUGÍA EMERGENTE", "NUNCA trombolizar/anticoagular; BB antes de vasodilatador"],
                        ["Disección Stanford B", "Distal a subclavia izquierda", "Anti-impulso (FC <60, PAS 100–120)", "TEVAR urgente si malperfusión, ruptura, dolor/HTA refractarios"],
                        ["Muy alto riesgo CV", "LDL-C <55 mg/dL y >=50 % de reducción", "Estatina alta intensidad + ezetimiba", "Escalar a iPCSK9 (evolocumab/alirocumab) o inclisirán"],
                        ["Riesgo CV extremo", "LDL-C <40 mg/dL (2o evento <2 años)", "Estatina máxima + ezetimiba + iPCSK9", "Añadir colchicina 0.5 mg/d o esquema COMPASS si procede"],
                        ["Intolerancia estatinas", "Falla real a >=2 estatinas distintas", "Ezetimiba + ácido bempedoico 180 mg", "Sin miopatía (CLEAR Outcomes); vigilar ácido úrico y gota"],
                        ["Riesgo residual (TG / Lp(a))", "TG 150–499 mg/dL · Lp(a) >50 mg/dL", "Icosapento de etilo 2 g c/12 h (REDUCE-IT)", "Medir Lp(a) una vez en la vida; NO usar fibratos/omega-3 mixto"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar nitroprusiato o nicardipino IV antes de controlar la frecuencia cardiaca con un betabloqueador en un síndrome aórtico agudo: la taquicardia refleja eleva dP/dt y acelera la propagación de la disección.",
                    "Iniciar fibrinolisis o anticoagulación plena ante un dolor torácico con supradesnivel del ST inferior sin evaluar asimetría de pulsos/PA ni descartar disección aórtica con extensión a la arteria coronaria derecha.",
                    "Conformarse con un LDL-C de 85–95 mg/dL en un paciente post-infarto o con enfermedad arterial periférica bajo estatina sola sin escalar oportunamente a ezetimiba e inhibidores de PCSK9.",
                    "Indicar suplementos comerciales de aceite de pescado (EPA+DHA) o fibratos como terapia cardioprotectora en lugar de icosapento de etilo purificado para hipertrigliceridemia residual en muy alto riesgo.",
                ],
                "perlas": [
                    "En todo síndrome aórtico agudo el orden de la terapia anti-impulso es innegociable: 1) opioide IV, 2) betabloqueador IV hasta FC <60 lpm, y 3) solo después vasodilatador IV para PAS 100–120 mmHg.",
                    "Stanford A (aorta ascendente) siempre equivale a cirugía emergente inmediata; Stanford B se maneja médicamente salvo complicaciones (malperfusión, ruptura, dolor/HTA refractarios), que indican TEVAR.",
                    "En muy alto riesgo cardiovascular la meta dual es LDL-C <55 mg/dL y >=50 % de reducción basal (<40 mg/dL en riesgo extremo recurrente), escalando de estatina alta a ezetimiba y luego a iPCSK9 o inclisirán.",
                    "En intolerancia verdadera a estatinas, el ácido bempedoico reduce LDL-C y eventos mayores sin causar miopatía (CLEAR Outcomes), vigilando hiperuricemia y gota.",
                    "Mide Lp(a) al menos una vez en la vida (>50 mg/dL eleva riesgo CV y de estenosis aórtica) y usa icosapento de etilo 2 g c/12 h (REDUCE-IT) si persisten TG 150–499 mg/dL en muy alto riesgo.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al quinto y último tema de Cardiología Clínica Intermedia para R2: cardiología preventiva avanzada y síndromes aórticos agudos. Dominarás la secuencia que salva vidas en la disección aórtica durante tus guardias de urgencias y las herramientas más modernas para blindar el endotelio de pacientes con altísimo riesgo cardiovascular en consulta externa.",
                "puentes": [
                    "Iniciemos en la sala de choque con el espectro de los síndromes aórticos agudos, cómo calcular el score ADD-RS y cuándo elegir angio-TC sincronizada o ETE.",
                    "Ahora repasemos la decisión más crítica de urgencias vasculares: Stanford A frente a Stanford B, el orden exacto de la terapia anti-impulso y las indicaciones de TEVAR.",
                    "Giremos hacia la prevención secundaria de precisión: cómo definir muy alto riesgo y riesgo extremo y por qué perseguimos metas de LDL menores a 55 y 40 mg/dL.",
                    "Revisemos la escalera hipolipemiante contemporánea: cuándo combinar estatina con ezetimiba desde el inicio y cómo integrar anticuerpos PCSK9 e inclisirán.",
                    "Abordemos ahora dos retos cotidianos de consulta: la intolerancia real a estatinas con ácido bempedoico, y el riesgo residual mediado por lipoproteína (a) y triglicéridos.",
                    "Para cerrar, integraremos terapias más allá de los lípidos —colchicina, aGLP-1 y estrategia COMPASS— junto con el seguimiento crónico y genético del sobreviviente aórtico.",
                ],
                "cierre": "Lleva estas reglas a tu próxima guardia y consulta: en disección aórtica frena primero la frecuencia y luego la presión antes de operar Stanford A, y en prevención secundaria persigue metas agresivas de LDL con escalera combinada, mide Lp(a) una vez en la vida y aprovecha bempedoico e icosapento de etilo cuando corresponda.",
            },
            "guias": [
                {"nombre": "ACC/AHA Guideline for the Diagnosis and Management of Aortic Disease (Circulation 2022)", "anio": 2022, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001106"},
                {"nombre": "ESC/EAS Guidelines for the Management of Dyslipidaemias & Cardiovascular Disease Prevention (Eur Heart J 2019/2021)", "anio": 2021, "url": "https://www.escardio.org/Guidelines/Clinical-Practice-Guidelines/2021-ESC-Guidelines-on-cardiovascular-disease-prevention-in-clinical-practice"},
                {"nombre": "CLEAR Outcomes Trial — Bempedoic Acid and Cardiovascular Outcomes in Statin-Intolerant Patients (NEJM 2023)", "anio": 2023, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2215024"},
                {"nombre": "REDUCE-IT Trial — Cardiovascular Risk Reduction with Icosapent Ethyl for Hypertriglyceridemia (NEJM 2019)", "anio": 2019, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1812792"},
            ],
            "tarjetas": [
                card("¿Qué tres entidades integran el espectro de los síndromes aórticos agudos?", "Disección aórtica clásica (desgarro intimal con luz falsa), hematoma intramural (HIM, sangrado en capa media sin desgarro visible) y úlcera aterosclerótica penetrante (UAP)."),
                card("¿Cuál es la diferencia terapéutica inmediata entre disección aórtica Stanford A y Stanford B?", "Stanford A (involucra aorta ascendente) es emergencia quirúrgica absoluta; Stanford B (distal a subclavia izquierda) recibe manejo médico anti-impulso, o TEVAR si es complicada."),
                card("¿Cuál es el orden estricto de fármacos y metas hemodinámicas en la terapia anti-impulso de una disección aórtica?", "1) Analgesia opioide IV -> 2) Betabloqueador IV (esmolol/labetalol) hasta FC <60 lpm -> 3) Solo después vasodilatador IV (nicardipino/clevidipino/nitroprusiato) si PAS >120 para meta 100–120 mmHg."),
                card("¿Por qué está prohibido administrar un vasodilatador IV puro antes del betabloqueador en una disección aórtica?", "Porque induce taquicardia refleja e incrementa la fuerza de eyección ventricular (dP/dt), aumentando el estrés de cizallamiento y propagando la disección."),
                card("¿Qué situaciones convierten una disección Stanford B en 'complicada' con indicación urgente de TEVAR?", "Malperfusión visceral, renal o de extremidades, ruptura o hematoma periaórtico, dolor o hipertensión arterial refractarios al manejo IV óptimo o expansión aneurismática rápida."),
                card("¿Cuándo puede utilizarse el dímero D para descartar un síndrome aórtico agudo y cuál es el estudio de imagen de elección?", "Solo si la probabilidad clínica es baja-intermedia (score ADD-RS 0–1): un dímero D <500 ng/mL descarta con >95 % sensibilidad. El estándar de oro de imagen es la angio-TC aórtica sincronizada con ECG (o ETE si inestable)."),
                card("¿Cuáles son las metas de LDL-C en pacientes de muy alto riesgo cardiovascular y de riesgo extremo según guías ESC/EAS?", "Muy alto riesgo: LDL-C <55 mg/dL Y reducción >=50 % respecto al basal. Riesgo extremo (segundo evento vascular en <2 años pese a estatina máxima): LDL-C <40 mg/dL."),
                card("¿Cuánto reducen adicionalmente el LDL-C ezetimiba, los anticuerpos iPCSK9 (evolocumab/alirocumab) e inclisirán?", "Ezetimiba ~18–24 %; evolocumab y alirocumab ~55–60 % (SC c/2–4 sem); inclisirán (siARN hepático contra PCSK9) ~50 % con dosis SC de mantenimiento cada 6 meses."),
                card("¿Por qué el ácido bempedoico no causa miopatía en pacientes intolerantes a estatinas y qué efecto adverso exige vigilancia?", "Porque es un profármaco activado por la enzima ACSVL1 presente solo en el hígado y ausente en el músculo esquelético; reduce eventos mayores (CLEAR Outcomes), pero eleva el ácido úrico y puede precipitar gota."),
                card("¿Cuándo debe medirse la lipoproteína (a) [Lp(a)] y qué punto de corte indica aumento significativo del riesgo cardiovascular?", "Debe medirse al menos una vez en la vida adulta; concentraciones >50 mg/dL (>125 nmol/L) elevan de manera causal el riesgo de ECVA prematura y de estenosis valvular aórtica calcificada."),
                card("¿En qué perfil de pacientes está indicado el icosapento de etilo 2 g cada 12 horas según el ensayo REDUCE-IT?", "Pacientes con ECVA establecida o diabetes con >=2 factores de riesgo que, ya bajo estatina con LDL controlado, mantienen triglicéridos de 150–499 mg/dL (reduce MACE 25 %; sin beneficio con omega-3 mixtos o fibratos)."),
                card("¿Qué papel tiene la colchicina a dosis bajas (0.5 mg/día) en prevención secundaria cardiovascular?", "En pacientes con ECVA de alto riesgo e inflamación residual pese a control lipídico óptimo, colchicina 0.5 mg/día reduce ~25–30 % los eventos isquémicos recurrentes (ensayos LoDoCo2 y COLCOT; evitar si TFG <30)."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 61 años hipertenso acude con dolor interescapular desgarrante súbito, PA 198/110 mmHg, FC 114 lpm y asimetría de pulsos radiales; la angio-TC sincronizada confirma disección aórtica Stanford A. ¿Cuál es la secuencia farmacológica inicial obligatoria rumbo a quirófano?",
                    [
                        "Nitroprusiato IV inmediato hasta PAS 100 mmHg y solo después esmolol si persiste taquicardia",
                        "Analgésico opioide IV, seguido de betabloqueador IV (esmolol o labetalol) hasta FC <60 lpm, y únicamente después vasodilatador IV si PAS >120 mmHg, con cirugía emergente",
                        "Tenecteplasa IV más enoxaparina por probable síndrome coronario agudo posterior",
                        "Captopril sublingual y observación en urgencias durante 24 horas",
                    ],
                    1,
                    "La terapia anti-impulso exige frenar primero el inotropismo/frecuencia (opioide + betabloqueador IV, FC <60 lpm) antes de agregar vasodilatadores (PAS 100–120 mmHg), mientras se traslada a cirugía emergente.",
                ),
                preg(
                    "Un paciente de 66 años con disección aórtica Stanford B recibe esmolol y nicardipino IV con PA 112/68 mmHg y FC 56 lpm; a las 6 horas desarrolla dolor abdominal intenso, lactato de 5.2 mmol/L, oliguria y pérdida del pulso femoral izquierdo. ¿Cuál es la conducta indicada?",
                    [
                        "Continuar manejo médico conservador porque toda disección Stanford B es estrictamente no invasiva",
                        "Intervención endovascular torácica urgente (TEVAR) por disección Stanford B complicada con síndrome de malperfusión",
                        "Iniciar anticoagulación plena con heparina no fraccionada",
                        "Aumentar nicardipino hasta PAS de 70 mmHg",
                    ],
                    1,
                    "La malperfusión mesentérica, renal o de extremidades define una disección Stanford B complicada y constituye indicación urgente de TEVAR para sellar el desgarro proximal y restaurar el flujo distal.",
                ),
                preg(
                    "Un varón de 57 años que sufrió un IAMCEST hace 14 meses y un segundo IAMSEST hace 3 semanas toma atorvastatina 80 mg diarios y ezetimiba 10 mg con perfecta adherencia; su LDL-C actual es de 74 mg/dL. ¿Qué meta de LDL-C y qué ajuste farmacológico corresponden?",
                    [
                        "Su LDL-C ya es óptimo (<100 mg/dL) y no requiere cambios",
                        "Riesgo extremo (segundo evento en <2 años, meta LDL-C <40 mg/dL; al menos <55 mg/dL): añadir un inhibidor de PCSK9 (evolocumab o alirocumab) o inclisirán",
                        "Sustituir atorvastatina por fenofibrato 160 mg diarios",
                        "Duplicar ezetimiba a 20 mg diarios",
                    ],
                    1,
                    "Un evento vascular recurrente en <2 años clasifica al paciente en riesgo extremo (meta <40 mg/dL); con estatina máxima + ezetimiba insuficientes, se añade iPCSK9 (o inclisirán).",
                ),
                preg(
                    "Una mujer de 64 años con enfermedad arterial periférica sintomática e intolerancia documentada a atorvastatina, rosuvastatina y pravastatina (mialgias severas recurrentes) toma ezetimiba 10 mg y mantiene LDL-C en 108 mg/dL; su ácido úrico es de 5.0 mg/dL. ¿Qué fármaco oral ha demostrado reducir eventos cardiovasculares mayores sin causar miopatía en este escenario?",
                    [
                        "Ácido bempedoico 180 mg diarios (ensayo CLEAR Outcomes)",
                        "Niacina de liberación prolongada 2 g diarios",
                        "Gemfibrozilo 600 mg cada 12 horas",
                        "Colestiramina en monoterapia",
                    ],
                    0,
                    "El ácido bempedoico se activa exclusivamente en el hígado (no en músculo), por lo que no causa miopatía y redujo MACE en 13 % en intolerantes a estatinas (CLEAR Outcomes); vigilar ácido úrico.",
                ),
                preg(
                    "Un varón de 63 años con cardiopatía isquémica crónica estable y DM2 recibe rosuvastatina 40 mg + ezetimiba 10 mg; su perfil lipídico muestra LDL-C de 48 mg/dL, HDL-C de 38 mg/dL y triglicéridos de 268 mg/dL en ayuno. ¿Qué intervención basada en evidencia reduce eventos cardiovasculares adicionales?",
                    [
                        "Añadir fenofibrato 160 mg diarios",
                        "Añadir icosapento de etilo purificado 2 g VO cada 12 horas con alimentos (ensayo REDUCE-IT)",
                        "Añadir cápsulas comerciales de omega-3 mixto (EPA+DHA) 1 g diario",
                        "Reducir rosuvastatina a 10 mg porque el LDL-C está por debajo de 55 mg/dL",
                    ],
                    1,
                    "Con ECVA/DM2, LDL-C controlado y TG 150–499 mg/dL, el icosapento de etilo 4 g/día redujo MACE en 25 % en REDUCE-IT; ni los fibratos ni el omega-3 mixto demostraron ese beneficio.",
                ),
                preg(
                    "Un varón de 49 años con antecedente de infarto agudo de miocardio sin diabetes ni tabaquismo presenta LDL-C basal de 112 mg/dL y una determinación de lipoproteína (a) [Lp(a)] de 96 mg/dL. ¿Cuál es el significado clínico de esta Lp(a)?",
                    [
                        "Es un hallazgo benigno sin relación con aterosclerosis ni valvulopatías",
                        "Es un factor genético causal de alto riesgo aterotrombótico y de estenosis aórtica calcificada que exige metas muy intensivas de LDL-C y control estricto de todo riesgo modificable",
                        "Se normaliza completamente con dieta baja en grasas saturadas y fenofibrato",
                        "Contraindica el uso de estatinas de alta intensidad",
                    ],
                    1,
                    "Lp(a) >50 mg/dL (>125 nmol/L) está genéticamente determinada, no responde a dieta ni estatinas y aumenta el riesgo de ECVA y estenosis aórtica, exigiendo intensificar al máximo el resto del perfil de riesgo.",
                ),
                preg(
                    "Un varón de 56 años asintomático, no diabético y no fumador tiene riesgo cardiovascular a 10 años limítrofe/intermedio (9 %) y dudas sobre iniciar estatinas. Se realiza un score de calcio coronario (CAC) por TC sin contraste que resulta en 245 Unidades Agatston. ¿Cómo modifica este hallazgo su manejo?",
                    [
                        "Confirma ausencia de aterosclerosis y permite diferir estatinas 5 años",
                        "Reclasifica al paciente hacia mayor riesgo aterosclerótico (CAC >=100 UA) y respalda iniciar terapia con estatina",
                        "Indica angiografía coronaria invasiva emergente y colocación de stents",
                        "Contraindica el ejercicio aeróbico moderado",
                    ],
                    1,
                    "Un CAC >=100 UA (o >=percentil 75) demuestra carga aterosclerótica coronaria subclínica significativa y reclasifica al paciente de riesgo intermedio a candidato claro a estatina (no a cateterismo si está asintomático).",
                ),
                preg(
                    "Un hombre de 41 años sin hipertensión crónica sobrevive a una reparación urgente de disección aórtica Stanford A; mide 1.94 m, tiene aracnodactilia y un padre que falleció súbitamente a los 44 años. Además del seguimiento con angio-TC y betabloqueador, ¿qué intervención preventiva es esencial?",
                    [
                        "Dar de alta definitiva sin estudios familiares al completar 6 meses postoperatorios",
                        "Realizar evaluación genética de aortopatías hereditarias (ej. FBN1/síndrome de Marfan, TGFBR1/2) y tamizaje ecocardiográfico aórtico en todos los familiares de primer grado",
                        "Recomendar levantamiento isométrico de pesas de alta intensidad para fortalecer el tórax",
                        "Mantener PA objetivo de 150/95 mmHg para asegurar perfusión renal",
                    ],
                    1,
                    "Un SAA en menores de 60 años con fenotipo marfanoide e historia familiar obliga a panel genético de aortopatías hereditarias, tamizaje en cascada de familiares de primer grado, control estricto de PA y evitar esfuerzos isométricos extremos.",
                ),
            ],
            "caso": {
                "titulo": "Dolor interescapular súbito en urgencias: manejo anti-impulso y prevención de errores",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "A las 3:00 a. m. ingresa a urgencias un varón de 59 años con hipertensión arterial abandonada desde hace dos años, refiriendo dolor torácico anterior irradiado a región interescapular de inicio súbito e intensidad 10/10 desde el primer segundo, tipo desgarrante. Está diaforético: PA brazo derecho 204/112 mmHg, PA brazo izquierdo 170/94 mmHg, FC 116 lpm, SpO2 97 %. Auscultas un soplo diastólico suave en borde esternal izquierdo. El ECG muestra hipertrofia ventricular izquierda y depresión inespecífica del ST sin elevación clara. ¿Cuál es tu sospecha principal y estudio diagnóstico inmediato?",
                        "opciones": [
                            {
                                "t": "Sospechar síndrome aórtico agudo de alta probabilidad (ADD-RS >=2: dolor desgarrante súbito + diferencia PA >20 mmHg + soplo diastólico nuevo), omitir dímero D e iniciar terapia anti-impulso IV rumbo a angio-TC aórtica sincronizada urgente",
                                "ok": True,
                                "ir": "n2",
                                "fb": "Criterio clínico de especialista: con ADD-RS de alta probabilidad jamás esperas dímero D; inicias control hemodinámico inmediato y confirmas con angio-TC sincronizada.",
                            },
                            {
                                "t": "Administrar carga de aspirina, ticagrelor y enoxaparina plena por probable IAMSEST y pedir troponinas seriadas antes de la imagen",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Error catastrófico: la asimetría de PA >20 mmHg, el dolor desgarrante máximo desde el inicio y el soplo diastólico nuevo son banderas rojas de disección; anticoagular puede desencadenar ruptura o taponamiento fatal.",
                            },
                            {
                                "t": "Solicitar un dímero D y, mientras llega el resultado en 2 horas, esperar sin medicamentos para no alterar la exploración",
                                "ok": False,
                                "ir": "n1",
                                "fb": "Peligroso: el dímero D solo descarta SAA en probabilidad baja (ADD-RS 0–1) y retrasar el control de FC/PA eleva la mortalidad cada hora.",
                            },
                        ],
                    },
                    "n2": {
                        "texto": "Mientras el paciente pasa a tomografía, su PA sigue en 200/110 mmHg y su FC en 114 lpm con dolor persistente. La enfermera tiene listos fentanilo IV, esmolol IV y nicardipino IV. ¿En qué orden estricto indicas los fármacos y con qué metas?",
                        "opciones": [
                            {
                                "t": "1) Fentanilo IV para analgesia y control simpático; 2) infusión de esmolol IV hasta lograr FC <60 lpm; y 3) solo después, si la PAS persiste >120 mmHg, añadir nicardipino IV titulable para meta PAS 100–120 mmHg",
                                "ok": True,
                                "ir": "n3",
                                "fb": "Secuencia anti-impulso perfecta: bajas primero dP/dt frenando la frecuencia cardiaca y el estímulo adrenérgico antes de introducir el vasodilatador.",
                            },
                            {
                                "t": "Iniciar únicamente nicardipino IV a dosis altas para bajar la PAS a 100 mmHg de golpe y evitar betabloqueadores por el soplo diastólico",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Error peligroso: el vasodilatador aislado causa taquicardia refleja, incrementa el cizallamiento aórtico y agrava la disección.",
                            },
                            {
                                "t": "Administrar morfina oral y amlodipino 10 mg VO esperando respuesta en 60 minutos",
                                "ok": False,
                                "ir": "n2",
                                "fb": "Inadecuado: una emergencia aórtica exige fármacos IV de acción ultracorta y titulación minuto a minuto.",
                            },
                        ],
                    },
                    "n3": {
                        "texto": "Con FC de 58 lpm y PA de 114/68 mmHg, la angio-TC sincronizada confirma disección aórtica Stanford A (colgajo intimal desde la raíz aórtica extendiéndose al arco y aorta descendente, con insuficiencia aórtica moderada y sin taponamiento aún). ¿Cuál es la decisión definitiva inmediata y una clave esencial del seguimiento si sobrevive?",
                        "opciones": [
                            {
                                "t": "Traslado inmediato a quirófano para reparación quirúrgica emergente de aorta ascendente; tras el alta requerirá control crónico estricto de PA (<120–130/80 mmHg con betabloqueador), vigilancia seriada con angio-TC (1, 6, 12 meses y anual) y control intensivo de riesgo cardiovascular",
                                "ok": True,
                                "ir": "fin",
                                "fb": "Conducta impecable de principio a fin: toda disección Stanford A se opera de emergencia y el seguimiento aórtico con imagen seriada previene rupturas tardías de la luz falsa.",
                            },
                            {
                                "t": "Mantener manejo médico conservador en piso por 7 días dado que la PA y FC ya están controladas y no hay taponamiento",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Mortal: el manejo médico aislado en Stanford A supera el 50 % de mortalidad a 48 horas por riesgo impredecible de ruptura libre o taponamiento súbito.",
                            },
                            {
                                "t": "Programar TEVAR electivo en dos semanas para sellar la aorta descendente",
                                "ok": False,
                                "ir": "n3",
                                "fb": "Incorrecto: el TEVAR es la opción para Stanford B complicada, no el tratamiento estándar de la disección aguda de aorta ascendente (Stanford A).",
                            },
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Gracias al diagnóstico sin anticoagulación errónea y a la terapia anti-impulso exacta, el paciente llega estable a quirófano, recibe reemplazo exitoso de aorta ascendente con resuspensión valvular y egresa en vigilancia aórtica y preventiva estricta.",
                    },
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(1, build_lessons(), anio="R2")
