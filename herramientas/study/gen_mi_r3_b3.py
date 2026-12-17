"""Generador de Medicina Interna R3 Bloque 3: Enfermedades Sistémicas Complejas y Diagnóstico Difícil.
Produce apps/study/galeria/mi-r3-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r3-b3-svg-hlh-igg4",
        "Enfermedades autoinflamatorias, HLH y enfermedad por IgG4",
        "Still del adulto (AOSD) · HLH/MAS (HScore) · Fiebre mediterránea familiar · IgG4-RD",
        [
            ("Still Adulto", "Criterios de Yamaguchi, ferritina y bloqueadores IL-1/IL-6", "Fiebre en picos vespertinos, exantema asalmonado evanescente, artritis y ferritina extrema con fracción glucosilada <=20 %. Terapia: esteroides, anakinra/canakinumab o tocilizumab."),
            ("HLH y MAS", "HScore >169, tormenta IFN-gamma y trampa de VSG baja", "Fiebre, organomegalia, citopenias, hiperferritinemia, hipofibrinogenemia (VSG baja paradójica) y sCD25 alto. Descarta linfoma/VEB; inicia dexametasona + etopósido (HLH-94) o anakinra."),
            ("FMF y VEXAS", "Gen MEFV (pirina), colchicina obligatoria y gen UBA1", "FMF: episodios de 1-3 d de fiebre y serositis; colchicina previene amiloidosis AA (anti-IL-1 si resistencia). VEXAS: varón >50 a, macrocitosis, condritis, vasculitis y vacuolas en médula."),
            ("IgG4-RD", "Tríada histológica, criterios ACR/EULAR y rituximab", "Infiltrado linfoplasmocítico, fibrosis estoriforme y flebitis obliterativa. IgG4 sérica sola NO diagnostica; excluye cáncer/linfoma. Trata con prednisona 0.6 mg/kg y rituximab/inebilizumab."),
        ],
        nota="Las enfermedades autoinflamatorias carecen de autoanticuerpos a títulos altos; confirmar histología y descartar infección o linfoma evita inmunosupresión catastrófica.",
    )
    write_clinical_svg(
        "mi-r3-b3-svg-amiloidosis-deposito",
        "Amiloidosis sistémica (AL, AA, ATTR) y enfermedades por depósito",
        "Tipificación obligatoria · Gammagrafía 99mTc-PYP · Gaucher · Fabry · Hemocromatosis",
        [
            ("Amiloidosis AL", "Discrasia monoclonal urgente y esquema Dara-CyBorD", "Tamiza SIEMPRE con 3 pruebas: IFE sérica, IFE urinaria y cadenas ligeras libres kappa/lambda. Confirmación con rojo Congo + espectrometría (LMD-MS). Tratamiento: Dara-CyBorD."),
            ("Amiloidosis ATTR/AA", "99mTc-PYP Perugini 2-3 sin gammapatía y estabilizadores", "Si IFE/CLL son negativas, gammagrafía 99mTc-PYP grado 2-3 diagnostica ATTR sin biopsia; secuencia gen TTR (ATTRv vs ATTRwt). Trata con tafamidis/acoramidis o silenciadores ARN; AA: controla inflamación."),
            ("Gaucher y Fabry", "Enzimas lisosomales, Lyso-Gb1/Lyso-Gb3 y terapia dirigida", "Gaucher (GBA1): esplenomegalia, citopenias, fémur en matraz de Erlenmeyer -> imiglucerasa/eliglustat. Fabry (GLA, ligado al X): acroparestesias, angioqueratomas, HVI, ERC e ictus -> agalsidasa/migalastat."),
            ("Hemocromatosis", "IST >=45 %, gen HFE C282Y y flebotomías hasta ferritina 50", "Confirma sobrecarga real con RM hepática T2*/R2* y gen HFE. Vigila cirrosis/CHC, artropatía 2a-3a MCF y diabetes. Flebotomía semanal hasta ferritina ~50 ng/mL y mantenimiento <50-100."),
        ],
        nota="Nunca inicies terapia de amiloidosis sin tipificar la proteína precursora: confundir AL con ATTR retrasa quimioterapia vital o expone al paciente a toxicidad injustificada.",
    )
    write_clinical_svg(
        "mi-r3-b3-svg-paraneoplasicos",
        "Síndromes paraneoplásicos neurológicos, endocrinos y cutáneos",
        "PNS-Care 2021 · Encefalitis autoinmune · SIADH/Cushing ectópico · Dermatomiositis",
        [
            ("PNS-Care 2021", "Antígenos intracelulares (T) vs superficie neuronal (IgG)", "Intracelulares (Hu, Yo, Ri, Ma2): >70-90 % cáncer, daño citotóxico T y respuesta limitada. Superficie (NMDAR, LGI1, CASPR2, GABABR): mediados por IgG y excelente respuesta a inmunoterapia."),
            ("Encefalitis y LEMS", "Inmunoterapia precoz sin esperar reporte de anticuerpos", "Tras descartar VHS-1, inicia metilprednisolona + IGIV/plasmaféresis. Anti-NMDAR: teratoma ovárico; anti-LGI1: crisis faciobraquiales + hiponatremia. LEMS (anti-VGCC): CPCP y amifampridina."),
            ("Endocrinos", "SIADH, Cushing ectópico, PTHrP e hipoglucemia IGF-2", "CPCP causa SIADH y Cushing ectópico fulminante (hipokalemia severa, alcalosis, ACTH alta sin supresión; bloquea esteroidogénesis + profilaxis PJP). PTHrP: Ca alto con PTH baja."),
            ("Dermatológicos", "Dermatomiositis (TIF1-gamma/NXP2) y acantosis maligna", "Dermatomiositis >40 a con anti-TIF1-gamma/NXP2 o disfagia exige tamizaje oncológico intensivo. Acantosis nigricans maligna + palmas en tripa + Leser-Trélat sugieren adenocarcinoma gástrico."),
        ],
        nota="Más de 60 % de los síndromes paraneoplásicos preceden al diagnóstico oncológico: un PET-TC negativo inicial obliga a vigilancia seriada cada 4-6 meses durante 2 años.",
    )
    write_clinical_svg(
        "mi-r3-b3-svg-pulmonares-raras",
        "Enfermedades pulmonares y vasculares raras y síndrome riñón-pulmón",
        "LAM (VEGF-D/sirolimus) · PAP (anti-GM-CSF) · HAD · Riñón-pulmón · HHT y PVOD",
        [
            ("LAM y Quistes", "Quistes difusos finos, VEGF-D >=800 y sirolimus (MILES)", "Mujer en edad fértil con neumotórax recurrente, quilotórax o angiomiolipoma renal (TSC1/TSC2-mTOR). VEGF-D >=800 pg/mL evita biopsia; sirolimus estabiliza VEF1 y resuelve quilotórax."),
            ("PAP Autoinmune", "Patrón en empedrado (crazy-paving) y anti-GM-CSF", "Disociación clínico-radiológica, LBA lechoso PAS+ y anti-GM-CSF sérico (>95 % sensibilidad). Estándar de oro: lavado pulmonar total secuencial; GM-CSF inhalado y vigilar Nocardia."),
            ("HAD y Riñón-Pulmón", "Alícuotas hemorrágicas en LBA, ANCA y anti-MBG", "Hemoptisis falta en 33 %. LBA muestra sangre creciente y siderófagos >20 %. Panel urgente: PR3/MPO-ANCA, anti-MBG, ANA/C3/C4. Pulsos de metilprednisolona sin retraso; PEX en anti-MBG/Cr >3.4."),
            ("Vascular Rara", "HHT (Curaçao/MAV) y peligro de vasodilatadores en PVOD", "HHT: MAV pulmonares causan hipoxemia y abscesos cerebrales -> embolizar si arteria >=2-3 mm. PVOD: HAP con DLCO muy baja y edema pulmonar fatal con vasodilatadores -> trasplante urgente."),
        ],
        nota="En hemorragia alveolar difusa con glomerulonefritis rápidamente progresiva, iniciar esteroides en pulsos tras excluir infección salva pulmón y riñón antes de la biopsia.",
    )
    write_clinical_svg(
        "mi-r3-b3-svg-diagnostico-complejo",
        "Síntomas médicamente inexplicables, sobrediagnóstico y manejo empático",
        "Taxonomía moderna · Grandes imitadores · Prevención cuaternaria · Comunicación NURSE",
        [
            ("Taxonomía Actual", "Diagnóstico positivo en TNF y criterios DSM-5 de TSS", "Evita el dualismo 'todo es psicológico'. Los trastornos neurológicos funcionales se diagnostican por signos positivos (Hoover, arrastre); el TSS se define por carga afectivo-conductual desproporcionada."),
            ("Seguridad Clínica", "Descartar camaleones orgánicos sin cascadas iatrogénicas", "Considera porfiria, Addison, miastenia, celiaquía, neuropatía de fibras pequeñas o amiloidosis. En pretest <5 %, los paneles autoinmunes en escopeta multiplican falsos positivos e incidentalomas."),
            ("Prevención Cuaternaria", "Evitar sobrediagnóstico, radiación y cascadas de fármacos", "Acuerda un plan acotado con fecha de cierre; explica qué es un incidentaloma y evita escalar opioides, benzodiacepinas o esteroides empíricos sin diagnóstico objetivo."),
            ("Alianza y Plan", "Validación empática, explicación biopsicosocial y citas fijas", "Nunca digas 'no tiene nada'. Valida el sufrimiento real, explica sensibilización central/software-hardware y agenda consultas regulares a intervalos fijos con metas funcionales y TCC."),
        ],
        nota="La consulta programada regular con un internista coordinador que valida el síntoma y fija metas funcionales reduce urgencias, estudios innecesarios y sufrimiento del paciente.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Enfermedades autoinflamatorias y síndromes hiperinflamatorios
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b3-autoinflamatorias-hlh-igg4",
            "numero": 1,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Enfermedades autoinflamatorias y síndromes hiperinflamatorios",
            "subtitulo": "Enfermedad de Still del adulto, linfohistiocitosis hemofagocítica (HLH), fiebre mediterránea familiar y enfermedad relacionada con IgG4",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Espectro autoinflamatorio e hiperinflamatorio del adulto: enfermedad de Still, HLH/MAS (HScore), fiebre mediterránea familiar, síndrome VEXAS y enfermedad relacionada con IgG4",
            "preguntaInicial": "Un varón de 31 años con tres semanas de fiebre vespertina en picos de 39.5 °C, exantema asalmonado evanescente, odinofagia y ferritina de 18,400 ng/mL evoluciona súbitamente con pancitopenia, triglicéridos de 480 mg/dL, fibrinógeno de 110 mg/dL y descenso paradójico de la VSG: ¿qué complicación hiperinflamatoria se ha desencadenado y qué decisiones diagnósticas y terapéuticas son inmediatas?",
            "resumen": {
                "intro": "Las enfermedades autoinflamatorias y los síndromes hiperinflamatorios representan un reto diagnóstico mayor para el residente de Medicina Interna. A diferencia de las enfermedades autoinmunes clásicas mediadas por autoanticuerpos, surgen de la activación desregulada de la inmunidad innata o de procesos fibroinflamatorios que imitan sepsis, tuberculosis o linfoma. Dominar el reconocimiento precoz de la enfermedad de Still del adulto, la linfohistiocitosis hemofagocítica (HLH), la fiebre mediterránea familiar y la enfermedad relacionada con IgG4 permite instaurar terapia dirigida antes del daño orgánico irreversible.",
                "secciones": [
                    {
                        "titulo": "1. Inmunidad innata, inflamasoma y espectro clínico autoinflamatorio",
                        "rotulos": [
                            "Autoinflamación frente a autoinmunidad clásica",
                            "Inflamasoma NLRP3, pirina y eje IL-1/IL-18/IFN-gamma",
                            "Pistas sindromáticas de sospecha en el adulto",
                            "Descarte obligatorio de infección y neoplasia oculta",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-hlh-igg4",
                            "Mapa diagnóstico y terapéutico integrado de las principales enfermedades autoinflamatorias e hiperinflamatorias en Medicina Interna.",
                        ),
                        "puntos": [
                            "El continuo inmunológico de McGonagle ubica en un extremo a las enfermedades autoinflamatorias puras, impulsadas por monocitos, macrófagos y neutrófilos sin autoanticuerpos a títulos altos ni células T autorreactivas, y en el otro a las autoinmunes adaptativas como el lupus. Clínicamente producen episodios recurrentes o persistentes de fiebre estéril, serositis, exantemas neutrofílicos, artritis y elevación desproporcionada de PCR, amiloide A sérico y ferritina.",
                            "En su núcleo molecular operan los inflamasomas (NLRP3 y pirina), complejos citosólicos cuya activación escinde procaspasa-1 y libera interleucina-1 beta (IL-1beta) e IL-18. Mientras IL-1beta dispara fiebre, neutrofilia y fase aguda hepática, IL-18 potencia la liberación de interferón gamma (IFN-gamma) por células NK y linfocitos T, puente directo hacia tormentas hiperinflamatorias como el síndrome de activación macrofágica.",
                            "Sospechar una enfermedad autoinflamatoria en el adulto exige identificar patrones temporales claros: crisis estereotipadas autolimitadas con intervalos asintomáticos (fiebre mediterránea familiar), fiebre cotidiana vespertina con exantema fugaz (Still del adulto), hiperinflamación fulminante con citopenias y coagulopatía (HLH/MAS) o masas fibroinflamatorias indoloras que simulan neoplasias sólidas (enfermedad relacionada con IgG4).",
                            "Regla de seguridad: los trastornos autoinflamatorios son diagnósticos de exclusión activa que exigen descartar primero infecciones ocultas (endocarditis con cultivo negativo, tuberculosis extrapulmonar, VEB, CMV, micosis endémicas) y neoplasias hematológicas (especialmente linfomas T/NK). Administrar corticosteroides empíricos sin biopsia previa puede lisar transitoriamente un linfoma y retrasar meses el diagnóstico.",
                        ],
                    },
                    {
                        "titulo": "2. Enfermedad de Still del adulto (AOSD): criterios y manejo dirigido",
                        "rotulos": [
                            "Tríada clínica clásica y hallazgos acompañantes",
                            "Criterios de Yamaguchi, Fautrel y ferritina glucosilada",
                            "Fenotipos evolutivos y guías EULAR/PReS 2024",
                            "Tratamiento escalonado anti-IL-1 y anti-IL-6",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b3-hlh-still-igg4",
                            "Algoritmo clínico-biológico comparativo de enfermedad de Still del adulto, HLH/MAS, fiebre mediterránea familiar y enfermedad relacionada con IgG4.",
                        ),
                        "puntos": [
                            "La enfermedad de Still del adulto (AOSD) es un síndrome autoinflamatorio poligénico en continuidad biológica con la artritis idiopática juvenil sistémica. Su presentación cardinal combina fiebre alta en picos vespertinos (>=39 °C, patrón cotidiano o doble cotidiano), exantema maculopapular asalmonado evanescente coincidente con la fiebre (con fenómeno de Koebner), artritis o artralgias y odinofagia prodrómica estéril.",
                            "Los criterios de Yamaguchi (sensibilidad >93 % tras excluir infecciones, neoplasias y conectivopatías) exigen >=5 criterios con >=2 mayores (fiebre >=39 °C >=1 semana, artralgias >=2 semanas, exantema típico, leucocitos >=10,000 con >=80 % neutrófilos) y menores (odinofagia, linfadenopatía/esplenomegalia, disfunción hepática, FR y ANA negativos). Los criterios de Fautrel añaden ferritina glucosilada <=20 %, de alta especificidad junto a hiperferritinemia extrema.",
                            "Se reconocen tres cursos: monocíclico, policíclico intermitente y articular crónico erosivo (con predilección por anquilosis carpometacarpiana). Las guías EULAR/PReS 2024 unifican el abordaje y destacan vigilar complicaciones letales: síndrome de activación macrofágica (10–15 %), miocarditis, taponamiento pericárdico, hipertensión arterial pulmonar y neumopatía intersticial.",
                            "La primera línea inicia con glucocorticoides (prednisona 0.5–1 mg/kg/día o pulsos IV en cuadros graves), pero EULAR/PReS 2024 recomienda introducir tempranamente bloqueadores de IL-1 (anakinra o canakinumab) o del receptor de IL-6 (tocilizumab) como ahorradores de esteroides. Anakinra destaca en fenotipos sistémicos o MAS inminente; tocilizumab y metotrexato sobresalen en el patrón articular crónico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 27 años con fiebre vespertina de 39.6 °C por 12 días, odinofagia con cultivo faríngeo negativo, exantema asalmonado fugaz en tronco, artritis de muñecas, leucocitos 17,200/mcL (88 % neutrófilos), ALT 142 U/L, ANA/FR negativos y ferritina de 9,800 ng/mL. ¿Qué diagnóstico cumple criterios de Yamaguchi y qué exclusiones son indispensables antes de tratar?",
                            "respuesta": "Cumple criterios de Yamaguchi para enfermedad de Still del adulto (4 mayores y 4 menores). Antes de iniciar glucocorticoides y bloqueo de IL-1/IL-6 es obligatorio excluir infecciones (hemocultivos, VIH, VEB/CMV, tuberculosis), neoplasias hematológicas (TC contrastada y biopsia ganglionar si existe adenopatía sospechosa) y otras vasculitis o conectivopatías.",
                        },
                    },
                    {
                        "titulo": "3. Linfohistiocitosis hemofagocítica (HLH) y síndrome de activación macrofágica",
                        "rotulos": [
                            "Fisiopatología citotóxica y detonantes en el adulto",
                            "Criterios HLH-2004, HScore y trampas diagnósticas",
                            "Diferenciación entre HLH primaria, secundaria y MAS",
                            "Protocolo HLH-94, anakinra y terapias de rescate",
                        ],
                        "puntos": [
                            "La linfohistiocitosis hemofagocítica (HLH) es un estado hiperinflamatorio fulminante por falla citotóxica mediada por perforina/granzima de células NK y linfocitos T CD8+. La incapacidad para destruir células infectadas o tumorales perpetúa una tormenta de IFN-gamma, CXCL9, IL-18, IL-6 y TNF-alfa que activa masivamente macrófagos y culmina en disfunción orgánica múltiple.",
                            "En adultos predominan formas secundarias (sHLH): neoplasias hematológicas en 40–50 % (linfomas T/NK, linfoma B difuso de células grandes, Hodgkin), infecciones (VEB, CMV, VIH, tuberculosis diseminada, histoplasmosis, leishmaniasis) y enfermedades autoinmunes o autoinflamatorias (Still, lupus), donde se denomina síndrome de activación macrofágica (MAS).",
                            "Además de HLH-2004 (5 de 8: fiebre, esplenomegalia, >=2 citopenias, triglicéridos >=265 mg/dL o fibrinógeno <=150 mg/dL, hemofagocitosis, actividad NK baja, ferritina >=500 y sCD25 >=2,400 U/mL), en adultos destaca el HScore de Fardet (>169 ofrece sensibilidad ~93 % y especificidad ~86 %). Dos trampas: la ausencia de hemofagocitosis medular NO descarta HLH, y el descenso paradójico de VSG delata hipofibrinogenemia grave.",
                            "El manejo trata simultáneamente hiperinflamación y detonante. En HLH grave no asociada a MAS o ligada a VEB/linfoma se usa HLH-94 adaptado (dexametasona + etopósido ajustado, más rituximab en VEB); en MAS por Still o lupus el pilar son pulsos de metilprednisolona + anakinra a dosis altas y ciclosporina, reservando ruxolitinib o emapalumab para refractarios.",
                        ],
                    },
                    {
                        "titulo": "4. Fiebre mediterránea familiar (FMF), síndromes periódicos y VEXAS",
                        "rotulos": [
                            "Genética MEFV y cuadro clínico estereotipado de FMF",
                            "Colchicina preventiva, amiloidosis AA y bloqueo IL-1",
                            "Diagnóstico diferencial con TRAPS, MKD y CAPS",
                            "Síndrome VEXAS: autoinflamación somática por UBA1",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-hlh-igg4",
                            "Contraste fisiopatológico y terapéutico entre FMF (pirina/colchicina), síndromes periódicos hereditarios y síndrome VEXAS somático.",
                        ),
                        "puntos": [
                            "La fiebre mediterránea familiar (FMF) es la enfermedad autoinflamatoria monogénica más frecuente en el mundo, causada por mutaciones en el gen MEFV (cromosoma 16p) que codifica la proteína pirina, habitualmente con herencia autosómica recesiva (aunque existen portadores heterocigotos sintomáticos). Se manifiesta mediante episodios recurrentes y autolimitados de 1 a 3 días de fiebre alta, peritonitis estéril que simula abdomen agudo quirúrgico, pleuritis o pericarditis, monoartritis de grandes articulaciones y eritema erisipeloide doloroso en dorso del pie o tobillo.",
                            "El diagnóstico se sustenta en los criterios de Tel-Hashomer y Eurofever/PRINTO integrando clínica típica y estudio molecular de MEFV. La colchicina diaria de por vida (1–2 mg/día en adultos, ajustada a función renal) constituye el tratamiento obligatorio de primera línea porque reduce drásticamente las crisis y, sobre todo, previene la complicación más temida: la amiloidosis sistémica AA con nefropatía proteinúrica. En el 5–10 % de pacientes verdaderamente resistentes o intolerantes a colchicina se añaden inhibidores de IL-1 (anakinra o canakinumab).",
                            "Cuando las crisis febriles periódicas duran más de 3 días o no responden a colchicina, el internista debe considerar otros síndromes monogénicos: TRAPS (mutación TNFRSF1A, autosómico dominante, brotes de 1 a 3 semanas con edema periorbitario y mialgias migratorias), deficiencia de mevalonato cinasa o HIDS (brotes de 3–7 días con linfadenopatía cervical, diarrea y úlceras aftosas tras vacunas) y criopirinopatías o CAPS (mutación NLRP3, urticaria inducida por frío, hipoacusia neurosensorial y excelente respuesta a bloqueo de IL-1).",
                            "El síndrome VEXAS (Vacuolas, enzima E1, ligado al X, Autoinflamatorio, Somático), descrito en 2020 por mutaciones somáticas adquiridas en el gen UBA1 de células madre hematopoyéticas, revolucionó la Medicina Interna del adulto mayor. Afecta casi exclusivamente a varones mayores de 50 años y combina fiebre refractaria, anemia macrocítica o síndrome mielodisplásico, condritis auricular/nasal, dermatosis neutrofílica (síndrome de Sweet), infiltrados pulmonares, trombosis venosa recurrente y vacuolas características en precursores mieloides y eritroides en médula ósea.",
                        ],
                    },
                    {
                        "titulo": "5. Enfermedad relacionada con IgG4 (IgG4-RD): clínica y criterios ACR/EULAR",
                        "rotulos": [
                            "Fenotipos fibroinflamatorios y órganos diana",
                            "Tríada histopatológica e inmunohistoquímica diagnóstica",
                            "Criterios ACR/EULAR 2019 y exclusiones obligatorias",
                            "Trampa de la IgG4 sérica aislada en el diagnóstico",
                        ],
                        "puntos": [
                            "La enfermedad relacionada con IgG4 (IgG4-RD) es un trastorno fibroinflamatorio inmunomediado que produce lesiones pseudotumorales en casi cualquier órgano, frecuentemente sincrónicas o metacrónicas. Se describen cuatro fenotipos clásicos: pancreato-hepato-biliar (pancreatitis autoinmune tipo 1 con páncreas 'en salchicha' y colangitis esclerosante), fibrosis retroperitoneal y aortitis (con riesgo de hidronefrosis obstructiva), enfermedad limitada a cabeza y cuello (sialoadenitis de Mikulicz/Küttner, pseudotumor orbitario, paquimeningitis) y síndrome de Mikulicz con afección sistémica incluyendo nefritis tubulointersticial con hipocomplementemia.",
                            "El pilar diagnóstico indiscutible es la biopsia de tejido afectado, que demuestra la tríada histopatológica clásica: infiltrado linfoplasmocítico denso policlonal, fibrosis con patrón en remolino o estoriforme y flebitis obliterativa (frecuentemente con eosinofilia tisular leve). La inmunohistoquímica confirma un número elevado de células plasmáticas IgG4+ (>10 a >50 por campo de gran aumento según el órgano) y una razón IgG4+/IgG+ superior a 40 %, sin necrosis geográfica, granulomas bien formados ni infiltrado neutrofílico dominante.",
                            "Los criterios de clasificación ACR/EULAR 2019 emplean un algoritmo en tres pasos: presencia de afección en un órgano típico, ausencia estricta de criterios de exclusión (fiebre documentada recurrente, falta de respuesta a esteroides, ANCA/anti-Ro/anti-La/anti-dsDNA positivos, leucopenia/trombocitopenia inexplicada, malignidad o infección) y obtención de >=20 puntos ponderados entre histología, inmunotinción, nivel sérico de IgG4 e imagen característica. Su especificidad cercana al 99 % protege contra el sobrediagnóstico.",
                            "Una trampa clínica ubicua es diagnosticar IgG4-RD apoyándose únicamente en una IgG4 sérica elevada, ya que hasta 15–30 % de las neoplasias pancreatobiliares, vasculitis ANCA (especialmente EGPA y GPA), enfermedad de Castleman multicéntrica e infecciones crónicas elevan este marcador; inversamente, hasta 30 % de los pacientes con IgG4-RD comprobada por biopsia (especialmente fibrosis retroperitoneal) cursan con IgG4 sérica completamente normal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 63 años presenta ictericia obstructiva indolora, pérdida ponderal de 7 kg, engrosamiento difuso del páncreas en TC con halo hipodenso y elevación sérica de IgG4 en 310 mg/dL (2.2 veces el límite superior). ¿Basta este resultado para iniciar prednisona inmediatamente sin más estudios?",
                            "respuesta": "No. La IgG4 sérica moderadamente elevada (<3–4 veces el límite superior) ocurre en adenocarcinoma pancreático y colangiocarcinoma. Es indispensable realizar ultrasonido endoscópico con biopsia (EUS-FNB) y descartar malignidad pancreatobiliar antes de iniciar glucocorticoides, pues un ensayo empírico retrasa cirugía curativa.",
                        },
                    },
                    {
                        "titulo": "6. Terapia inmunomoduladora, mantenimiento y seguridad en IgG4-RD e hiperinflamación",
                        "rotulos": [
                            "Inducción con glucocorticoides y terapias anti-células B",
                            "Estrategias ahorradoras de esteroides y remisión sostenida",
                            "Prevención de daño orgánico irreversible y vigilancia",
                            "Tamizaje infeccioso y profilaxis antes de inmunosuprimir",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b3-hlh-still-igg4",
                            "Esquema terapéutico escalonado y monitoreo de seguridad infecciosa en enfermedad relacionada con IgG4, enfermedad de Still y HLH/MAS.",
                        ),
                        "puntos": [
                            "La enfermedad relacionada con IgG4 activa con afección de órganos vitales (páncreas, vía biliar, retroperitoneo, aorta, riñón, órbita o meninges) requiere tratamiento precoz para evitar fibrosis irreversible; una linfadenopatía aislada asintomática puede observarse. La inducción clásica emplea prednisona 0.6 mg/kg/día (30–40 mg/día) por 2–4 semanas seguida de descenso gradual en 3–6 meses, con rápida respuesta clínico-radiológica.",
                            "Como 30–60 % recaen al suspender esteroides —especialmente con enfermedad multiorgánica, IgG4 basal muy alta, eosinofilia o IgE elevada—, las terapias anti-células B son decisivas. Rituximab (anti-CD20) induce remisiones duraderas y ahorra esteroides (ideal en diabetes por pancreatitis), y el ensayo fase 3 MITIGATE (2024) demostró que inebilizumab (anti-CD19) reduce en 87 % los brotes en IgG4-RD.",
                            "Cuando no hay acceso inmediato a biológicos, azatioprina, micofenolato o metotrexato funcionan como ahorradores tras la inducción, aunque con menor eficacia que la depleción B. Además, deben tratarse secuelas crónicas: enzimas pancreáticas en insuficiencia exocrina, diabetes tipo 3c, derivación ureteral en hidronefrosis por fibrosis retroperitoneal y vigilancia de aneurismas aórticos inflamatorios.",
                            "Antes de iniciar rituximab, inebilizumab, anti-IL-1, anti-IL-6, etopósido o esteroides prolongados es obligatorio completar tamizaje infeccioso: panel completo de VHB (HBsAg, anti-HBc y anti-HBs, con profilaxis con entecavir/tenofovir ante riesgo de reactivación con anti-CD20), VIH, VHC, IGRA/radiografía para TB latente, profilaxis de PJP con TMP-SMX si prednisona >=20 mg/d >=4 semanas y vacunación inactivada.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparativa clínica de síndromes autoinflamatorios, hiperinflamatorios e IgG4-RD",
                    "columnas": ["Entidad", "Pista clínica / biomarcador", "Diagnóstico clave", "Primera línea terapéutica"],
                    "filas": [
                        ["Still del adulto (AOSD)", "Fiebre vespertina, rash asalmonado, ferritina extrema (glucosilada <=20 %)", "Yamaguchi / Fautrel tras excluir infección y linfoma", "Glucocorticoides + anakinra/canakinumab o tocilizumab"],
                        ["HLH / MAS adulto", "Citopenias, esplenomegalia, fibrinógeno bajo (VSG baja), sCD25 alto", "HScore >169 y HLH-2004; buscar linfoma T/NK o VEB", "Dexametasona + etopósido (HLH-94); pulsos + anakinra en MAS"],
                        ["FMF", "Crisis 1–3 d de fiebre, serositis y eritema erisipeloide en tobillo", "Tel-Hashomer / Eurofever + gen MEFV (pirina)", "Colchicina diaria vitalicia; anti-IL-1 si resistencia"],
                        ["Síndrome VEXAS", "Varón >50 a, anemia macrocítica, condritis, Sweet y trombosis", "Secuenciación somática UBA1 + vacuolas en médula ósea", "Glucocorticoides, ruxolitinib/azacitidina, evaluar TPH"],
                        ["IgG4-RD", "Masas fibroinflamatorias (páncreas en salchicha, retroperitoneo, Mikulicz)", "Biopsia (tríada + IgG4+/IgG+ >40 %) y ACR/EULAR >=20", "Prednisona 0.6 mg/kg/d; rituximab o inebilizumab en recaídas"],
                    ],
                },
                "banderas_rojas": [
                    "Descartar HLH o MAS únicamente porque el aspirado de médula ósea inicial no reporta hemofagocitosis, cuando el paciente cumple HScore >169 con caída de fibrinógeno y plaquetas.",
                    "Iniciar glucocorticoides empíricos ante fiebre prolongada con linfadenopatía o masa pancreática con IgG4 sérica elevada sin biopsia previa, enmascarando un linfoma o un cáncer de páncreas.",
                    "Ignorar el descenso brusco de la VSG acompañado de empeoramiento clínico y ferritina ascendente en un paciente con Still o lupus: es el signo clásico de hipofibrinogenemia por MAS incipiente.",
                    "Suspender la colchicina en un paciente con fiebre mediterránea familiar por sentirse asintomático, exponiéndolo a amiloidosis renal AA irreversible.",
                    "Administrar rituximab o biológicos sin tamizaje previo de hepatitis B (anti-HBc total) y tuberculosis latente, arriesgando hepatitis fulminante o reactivación diseminada.",
                ],
                "perlas": [
                    "En enfermedad de Still del adulto, una ferritina muy elevada con fracción glucosilada <=20 % aumenta drásticamente la especificidad diagnóstica frente a sepsis o neoplasias.",
                    "El descenso paradójico de la VSG con elevación de PCR y ferritina en un paciente hiperinflamado delata hipofibrinogenemia por consumo en el seno de un MAS/HLH.",
                    "Casi la mitad de los casos de HLH en adultos se deben a linfomas ocultos (especialmente T/NK): la búsqueda histológica intensiva es tan urgente como la inmunosupresión.",
                    "En la enfermedad relacionada con IgG4, la fiebre documentada persistente y la positividad de ANCA o anti-Ro son criterios de exclusión ACR/EULAR 2019 que obligan a replantear el diagnóstico.",
                    "Varón mayor de 50 años con policondritis, dermatosis neutrofílica, trombosis y anemia macrocítica inexplicable debe hacer pensar de inmediato en síndrome VEXAS por mutación somática en UBA1.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al tercer bloque de Medicina Interna R3: Enfermedades Sistémicas Complejas y Diagnóstico Difícil. Abrimos con las enfermedades autoinflamatorias y los síndromes hiperinflamatorios, donde la inmunidad innata se desborda y cada decisión diagnóstica define la supervivencia del paciente.",
                "puentes": [
                    "Comencemos diferenciando la autoinflamación mediada por inflamasoma de la autoinmunidad adaptativa clásica y revisando sus señales de alerta en el adulto.",
                    "Abordemos ahora la enfermedad de Still del adulto, sus criterios de Yamaguchi y Fautrel, y el papel temprano de los bloqueadores de IL-1 e IL-6.",
                    "Entremos en terreno crítico con la linfohistiocitosis hemofagocítica y el síndrome de activación macrofágica, aplicando el HScore sin caer en trampas de laboratorio.",
                    "Exploremos después la fiebre mediterránea familiar, otros síndromes periódicos monogénicos y el emergente síndrome somático VEXAS.",
                    "Pasemos a la gran simuladora tumoral: la enfermedad relacionada con IgG4, su tríada histopatológica y los criterios ACR/EULAR 2019.",
                    "Cerremos consolidando la terapia de inducción y mantenimiento anti-células B en IgG4-RD junto con el blindaje de seguridad infecciosa obligatorio.",
                ],
                "cierre": "Recuerda siempre esta brújula R3: en autoinflamación e hiperinflamación, la histología manda sobre los marcadores aislados, descartar linfoma e infección es prioritario y el bloqueo dirigido de citocinas o células B cambia por completo el pronóstico.",
            },
            "guias": [
                {"nombre": "Fautrel B et al. — EULAR/PReS Recommendations for the Diagnosis and Management of Still's Disease (Ann Rheum Dis)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/39317413/"},
                {"nombre": "La Rosée P et al. — Recommendations for the Management of Hemophagocytic Lymphohistiocytosis in Adults (Blood)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30992265/"},
                {"nombre": "Wallace ZS et al. — The 2019 ACR/EULAR Classification Criteria for IgG4-Related Disease (Arthritis Rheumatol)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31793250/"},
                {"nombre": "Ozen S et al. — EULAR Recommendations for the Management of Familial Mediterranean Fever (Ann Rheum Dis)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26802180/"},
            ],
            "tarjetas": [
                card("¿Qué diferencia fisiopatológicamente a las enfermedades autoinflamatorias de las autoinmunes clásicas según el espectro de McGonagle?", "Las autoinflamatorias dependen de activación desregulada de la inmunidad innata (inflamasomas, IL-1beta, IL-18, macrófagos/neutrófilos) sin autoanticuerpos a títulos altos ni células T autorreactivas."),
                card("¿Cuáles son los cuatro criterios mayores de Yamaguchi para diagnosticar enfermedad de Still del adulto (AOSD)?", "Fiebre >=39 °C por >=1 semana, artralgias/artritis >=2 semanas, exantema maculopapular asalmonado evanescente y leucocitosis >=10,000/mcL con >=80 % neutrófilos (tras excluir infección, neoplasia y conectivopatías)."),
                card("¿Qué valor diagnóstico aporta la ferritina glucosilada <=20 % en la enfermedad de Still del adulto?", "Incluida en los criterios de Fautrel, una fracción glucosilada <=20 % combinada con hiperferritinemia extrema posee alta especificidad para AOSD frente a sepsis o neoplasias."),
                card("¿Qué terapias biológicas de primera elección recomiendan las guías EULAR/PReS 2024 como ahorradores de esteroides en enfermedad de Still?", "Inhibidores de IL-1 (anakinra o canakinumab, preferidos en fenotipo sistémico/MAS) e inhibidores del receptor de IL-6 (tocilizumab, especialmente eficaz en patrón articular crónico)."),
                card("¿Cuál es la causa más frecuente de HLH secundaria en adultos y qué virus destaca entre las causas infecciosas?", "Las neoplasias hematológicas (~40–50 %, sobre todo linfomas de células T/NK y B agresivos); entre las infecciones destaca el virus de Epstein-Barr (VEB)."),
                card("¿Por qué puede descender paradójicamente la VSG cuando un paciente con enfermedad de Still desarrolla síndrome de activación macrofágica (MAS)?", "Por consumo intenso de fibrinógeno (hipofibrinogenemia <=150 mg/dL), principal determinante plasmático de la velocidad de sedimentación globular, pese a PCR y ferritina en ascenso."),
                card("¿Qué puntaje del HScore de Fardet orienta con alta precisión al diagnóstico de HLH secundaria en adultos, y es obligatoria la hemofagocitosis medular?", "Un HScore >169 ofrece sensibilidad ~93 % y especificidad ~86 % (>200 supera 90 % de probabilidad); la hemofagocitosis en médula ósea NO es obligatoria ni patognomónica."),
                card("¿Cuál es el defecto genético de la fiebre mediterránea familiar (FMF) y cuál es el tratamiento obligatorio para prevenir su complicación más grave?", "Mutaciones en el gen MEFV (proteína pirina, cromosoma 16p); la colchicina diaria de por vida es obligatoria para reducir crisis y prevenir amiloidosis sistémica AA (anti-IL-1 si resistencia)."),
                card("¿Qué perfil clínico y hallazgo hematológico caracterizan al síndrome VEXAS del adulto mayor?", "Varón >50 años con mutación somática en UBA1, fiebre refractaria, anemia macrocítica/SMD, condritis, dermatosis neutrofílica, trombosis y vacuolas citoplasmáticas en precursores mieloides/eritroides en médula ósea."),
                card("¿Cuál es la tríada histopatológica clásica de la enfermedad relacionada con IgG4 (IgG4-RD)?", "Infiltrado linfoplasmocítico denso policlonal, fibrosis estoriforme (en remolino) y flebitis obliterativa, acompañados de incremento de células IgG4+ y cociente IgG4+/IgG+ >40 %."),
                card("¿Por qué la IgG4 sérica elevada por sí sola NO confirma IgG4-RD y qué hallazgos clínicos son criterios de exclusión ACR/EULAR 2019?", "Se eleva en cáncer pancreático, vasculitis ANCA y Castleman (y es normal en ~30 % de IgG4-RD). Fiebre recurrente, ANCA/anti-Ro positivos o falta de respuesta a esteroides excluyen IgG4-RD."),
                card("¿Qué terapias anti-células B han demostrado mayor eficacia para inducir y mantener remisión en la enfermedad relacionada con IgG4 recidivante?", "Rituximab (anti-CD20) como estándar consolidado y el anticuerpo anti-CD19 inebilizumab, que demostró reducción de 87 % en recaídas en el ensayo fase 3 MITIGATE (2024)."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 29 años cursa con 18 días de fiebre vespertina en picos de 39.8 °C, odinofagia sin exudado, poliartritis de rodillas y muñecas, exantema maculopapular asalmonado fugaz coincidente con la fiebre, leucocitos 19,500/mcL (90 % neutrófilos), ferritina 14,200 ng/mL, ANA y FR negativos, y estudios infecciosos y TC contrastada negativos. ¿Cuál es el diagnóstico y manejo inicial óptimo según EULAR/PReS 2024?",
                    [
                        "Enfermedad de Still del adulto; iniciar glucocorticoides sistémicos con introducción temprana de bloqueo de IL-1 (anakinra/canakinumab) o IL-6 (tocilizumab)",
                        "Lupus eritematoso sistémico seronegativo; iniciar hidroxicloroquina en monoterapia y observar 3 meses",
                        "Fiebre mediterránea familiar clásica; iniciar colchicina aislada sin esteroides",
                        "Artritis reumatoide de inicio agudo; iniciar únicamente naproxeno y sulfasalazina",
                    ],
                    0,
                    "Cumple criterios de Yamaguchi y Fautrel para AOSD; las guías EULAR/PReS 2024 recomiendan glucocorticoides e inicio temprano de anti-IL-1 o anti-IL-6 para controlar inflamación y evitar toxicidad esteroidea.",
                ),
                preg(
                    "Un varón de 34 años hospitalizado por enfermedad de Still del adulto en tratamiento con prednisona deteriora bruscamente al día 5 con fiebre continua, hepatosplenomegalia, Hb 8.1 g/dL, plaquetas 58,000/mcL, ferritina 42,000 ng/mL, triglicéridos 510 mg/dL, fibrinógeno 95 mg/dL y caída de la VSG de 98 a 14 mm/h. El aspirado medular inicial no muestra hemofagocitosis. ¿Cuál es la interpretación correcta?",
                    [
                        "La ausencia de hemofagocitosis y el descenso de la VSG descartan complicación hiperinflamatoria y sugieren mejoría",
                        "Desarrolló síndrome de activación macrofágica (MAS/sHLH); la caída de VSG refleja hipofibrinogenemia grave y debe iniciarse de inmediato metilprednisolona en pulsos más anakinra",
                        "Se trata de púrpura trombocitopénica inmune aislada; basta transfundir plaquetas",
                        "Representa resistencia a esteroides de Still no complicada; suspender prednisona y esperar biopsia hepática",
                    ],
                    1,
                    "La hemofagocitosis no es indispensable y puede aparecer tardíamente; la tríada de citopenias, hiperferritinemia extrema e hipofibrinogenemia (que desploma la VSG) confirma MAS y exige pulsos de metilprednisolona + anakinra urgente.",
                ),
                preg(
                    "Un varón de 56 años ingresa por fiebre persistente, bicitopenia, esplenomegalia masiva, ferritina de 26,000 ng/mL, sCD25 de 9,200 U/mL y HScore de 234 puntos (probabilidad de HLH >98 %). No tiene antecedentes autoinmunes y los hemocultivos bacterianos son negativos. ¿Qué búsqueda etiológica prioritaria debe realizarse en paralelo a la estabilización hiperinflamatoria?",
                    [
                        "Únicamente anticuerpos anti-peptidasa citrulinada y radiografía de manos",
                        "Mutación del gen MEFV para fiebre mediterránea familiar como primera posibilidad",
                        "Búsqueda intensiva de linfoma oculto (PET-TC, biopsia ganglionar/medular/hepática) e infección por VEB/CMV/VIH/TB antes de perder rendimiento diagnóstico",
                        "Biopsia de glándula salival menor para síndrome de Sjögren",
                    ],
                    2,
                    "En adultos sin enfermedad reumatológica previa, las neoplasias hematológicas (especialmente linfomas T/NK y B) y las infecciones virales como VEB explican la mayoría de los casos de sHLH.",
                ),
                preg(
                    "Un paciente de 24 años de ascendencia mediterránea refiere desde la adolescencia episodios de 48 horas cada 1–2 meses de fiebre de 39 °C, dolor abdominal intenso con defensa peritoneal que ya motivó una apendicectomía blanca y monoartritis de tobillo con eritema erisipeloide, quedando totalmente sano entre crisis. Se confirma mutación patogénica homocigota en MEFV. ¿Cuál es la intervención más importante para su pronóstico vital a largo plazo?",
                    [
                        "Indicar paracetamol y AINEs únicamente durante las crisis para evitar efectos adversos diarios",
                        "Realizar laparoscopias exploradoras en cada episodio doloroso",
                        "Iniciar prednisona 40 mg/día de manera indefinida",
                        "Administrar colchicina oral diaria de por vida (ajustada a tolerancia/función renal) para prevenir crisis y amiloidosis sistémica AA",
                    ],
                    3,
                    "La colchicina continua en FMF reduce las crisis autoinflamatorias y es la única terapia de primera línea demostrada para prevenir el depósito renal de amiloide AA.",
                ),
                preg(
                    "Un varón de 68 años presenta 10 meses de fiebre recurrente refractaria, inflamación recurrente del pabellón auricular y tabique nasal, lesiones cutáneas compatibles con síndrome de Sweet, trombosis venosa profunda bilateral y anemia macrocítica progresiva (VCM 108 fL). La médula ósea muestra displasia leve y prominentes vacuolas en precursores mieloides y eritroides. ¿Qué entidad explica integralmente el cuadro?",
                    [
                        "Síndrome VEXAS causado por mutación somática adquirida en el gen UBA1",
                        "Fiebre mediterránea familiar de inicio tardío por mutación en MEFV",
                        "Enfermedad relacionada con IgG4 con afección hematológica primaria",
                        "Síndrome periódico asociado al receptor de TNF (TRAPS)",
                    ],
                    0,
                    "La combinación en varón >50 años de condritis, dermatosis neutrofílica, trombosis, anemia macrocítica y vacuolas en precursores hematopoyéticos es la firma característica del síndrome VEXAS (UBA1).",
                ),
                preg(
                    "Un varón de 61 años acude por tumefacción bilateral indolora de glándulas submandibulares y lagrimales, fibrosis retroperitoneal con hidronefrosis derecha e IgG4 sérica de 620 mg/dL. La biopsia submandibular descarta linfoma y muestra infiltrado linfoplasmocítico denso, fibrosis estoriforme, flebitis obliterativa y cociente IgG4+/IgG+ de 55 %. ¿Cuál hallazgo habría obligado a EXCLUIR el diagnóstico de IgG4-RD según ACR/EULAR 2019?",
                    [
                        "Presencia de hipocomplementemia leve (C3 y C4 bajos)",
                        "Fiebre documentada persistente >38 °C, positividad de PR3-ANCA o falta absoluta de respuesta a dosis adecuadas de glucocorticoides",
                        "Eosinofilia periférica leve con elevación de IgE sérica",
                        "Niveles normales de IgG4 sérica en un paciente con fibrosis retroperitoneal",
                    ],
                    1,
                    "Fiebre persistente, autoanticuerpos específicos (ANCA, anti-Ro/La, anti-dsDNA) y ausencia de respuesta a esteroides son criterios de exclusión en ACR/EULAR 2019, mientras que hipocomplementemia y eosinofilia pueden verse en IgG4-RD.",
                ),
                preg(
                    "Una paciente de 58 años con enfermedad relacionada con IgG4 multiorgánica (pancreatitis autoinmune con diabetes secundaria y colangitis esclerosante) recae al bajar prednisona a 10 mg/día tras 4 meses de tratamiento. Su panel viral muestra HBsAg negativo, anti-HBc total positivo y anti-HBs negativo. ¿Cuál es la conducta terapéutica y de seguridad óptima?",
                    [
                        "Mantener prednisona 40 mg/día de forma indefinida y evitar agentes biológicos",
                        "Iniciar rituximab inmediatamente sin profilaxis antiviral porque HBsAg es negativo",
                        "Inducir remisión sostenida con rituximab (o inebilizumab donde esté disponible) iniciando profilaxis antiviral obligatoria contra reactivación de VHB (entecavir o tenofovir)",
                        "Suspender toda inmunosupresión porque el anti-HBc positivo contraindica absolutamente cualquier terapia",
                    ],
                    2,
                    "La depleción de células B con rituximab es altamente eficaz en IgG4-RD recidivante y ahorra esteroides en pacientes diabéticos, pero un perfil HBsAg-/anti-HBc+ conlleva alto riesgo de reactivación de VHB con anti-CD20 y exige profilaxis con entecavir o tenofovir.",
                ),
                preg(
                    "¿Cuál de las siguientes afirmaciones sobre el diagnóstico diferencial de una masa en cabeza de páncreas con elevación discreta de IgG4 sérica (190 mg/dL) es la más acertada?",
                    [
                        "Una IgG4 sérica >135 mg/dL tiene 100 % de especificidad para pancreatitis autoinmune tipo 1 y hace innecesaria la biopsia",
                        "Debe indicarse un ciclo diagnóstico de dexametasona 4 semanas antes de realizar imagen o ultrasonido endoscópico",
                        "La ausencia de fiebre confirma adenocarcinoma y descarta IgG4-RD",
                        "Hasta 15–20 % de los carcinomas pancreáticos elevan levemente la IgG4 sérica; es indispensable descartar malignidad mediante imagen dedicada y biopsia por ultrasonido endoscópico antes de esteroides",
                    ],
                    3,
                    "La IgG4 sérica aislada (especialmente <2–3 veces el límite superior) carece de especificidad suficiente para distinguir pancreatitis autoinmune de cáncer pancreático; siempre se requiere descartar malignidad primero.",
                ),
            ],
            "caso": {
                "titulo": "Interconsulta R3: fiebre prolongada, hiperferritinemia extrema y tormenta citocínica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 31 años sin antecedentes relevantes ingresa por 3 semanas de fiebre diaria vespertina de 39.5 °C, odinofagia intensa inicial, poliartralgias de muñecas y rodillas y un exantema rosado-asalmonado que desaparece al ceder la fiebre. Tiene leucocitos 18,400/mcL (89 % neutrófilos), ALT 156 U/L, PCR 210 mg/L, ferritina 16,500 ng/mL, ANA y FR negativos, hemocultivos negativos y ecocardiograma normal. ¿Cuál es la acción diagnóstica y terapéutica inicial más rigurosa?",
                        "opciones": [
                            {"t": "Integrar sospecha de enfermedad de Still del adulto (criterios de Yamaguchi), completar exclusión rápida de infecciones ocultas y linfoma (TC toracoabdominopélvica, panel viral VEB/CMV/VIH, IGRA) antes de iniciar glucocorticoides dirigidos", "ok": True, "ir": "n2", "fb": "Conducta R3 impecable: reconoces la firma clínica de AOSD y cumples el requisito innegociable de excluir infección oculta y neoplasia hematológica antes de inmunosuprimir."},
                            {"t": "Iniciar vancomicina y meropenem por 21 días asumiendo sepsis oculta sin reevaluar el diagnóstico", "ok": False, "ir": "n1", "fb": "Hemocultivos negativos, ecocardiograma normal, patrón febril cotidiano típico y ferritina >16,000 ng/mL exigen evaluar síndrome autoinflamatorio en lugar de antibióticos prolongados a ciegas."},
                            {"t": "Diagnosticar fiebre mediterránea familiar e iniciar únicamente colchicina ambulatoria", "ok": False, "ir": "n1", "fb": "Incorrecto: la FMF produce crisis autolimitadas de 1–3 días con serositis, no fiebre continua de 3 semanas con exantema asalmonado y ferritina de 16,500 ng/mL."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras descartar infección y neoplasia en TC, inicia prednisona 1 mg/kg/día. Sin embargo, al tercer día el paciente presenta confusión leve, fiebre persistente de 39.8 °C, esplenomegalia palpable, caída de plaquetas de 320,000 a 54,000/mcL, Hb 8.6 g/dL, fibrinógeno 105 mg/dL, triglicéridos 495 mg/dL, ferritina 48,000 ng/mL y descenso brusco de la VSG de 94 a 16 mm/h (HScore = 228). El hematólogo te comenta que el aspirado medular preliminar no vio hemofagocitosis. ¿Qué decides de inmediato?",
                        "opciones": [
                            {"t": "Descartar MAS porque no se observó hemofagocitosis en el aspirado medular y mantener igual la prednisona oral", "ok": False, "ir": "n2", "fb": "Error potencialmente mortal: la hemofagocitosis puede estar ausente al inicio hasta en 30–40 % de los casos; un HScore de 228 con caída de VSG/fibrinógeno confirma MAS."},
                            {"t": "Diagnosticar síndrome de activación macrofágica (MAS/sHLH) secundario a Still e iniciar de urgencia pulsos de metilprednisolona IV más anakinra (bloqueador de IL-1), solicitando carga viral de VEB y soporte estrecho", "ok": True, "ir": "n3", "fb": "Excelente manejo de urgencia hiperinflamatoria: pulsos de metilprednisolona combinados con anakinra frenan rápidamente la tormenta citocínica del MAS con excelente perfil de seguridad."},
                            {"t": "Suspender los esteroides por sospecha de coagulación intravascular diseminada bacteriana y transfundir plaquetas profilácticas", "ok": False, "ir": "n2", "fb": "Suspender la inmunosupresión en un MAS activo acelera el choque y la falla multiorgánica."},
                        ],
                    },
                    "n3": {
                        "texto": "Con los pulsos de metilprednisolona y anakinra, la fiebre cede en 36 horas y el fibrinógeno, las plaquetas y la ferritina mejoran progresivamente. Una semana después planeas el seguimiento ambulatorio de consolidación y la seguridad de su terapia biológica prolongada. ¿Cuál plan es el correcto?",
                        "opciones": [
                            {"t": "Suspender abruptamente esteroides y anakinra al normalizarse la temperatura para evitar recaída", "ok": False, "ir": "n3", "fb": "La suspensión brusca desencadena rebote hiperinflamatorio grave y recurrencia inmediata del MAS."},
                            {"t": "Mantener bloqueo de IL-1 como ahorrador de esteroides con descenso gradual supervisado de prednisona, vigilar ferritina/biometría/PFH, asegurar profilaxis de PJP mientras reciba dosis altas de esteroide y verificar estatus de VHB/TB", "ok": True, "ir": "fin", "fb": "Plan integral de excelencia que previene recaídas de MAS, reduce toxicidad glucocorticoide y protege contra infecciones oportunistas."},
                            {"t": "Cambiar inmediatamente a monoterapia con AINEs y citar en 6 meses", "ok": False, "ir": "n3", "fb": "Los AINEs solos son totalmente insuficientes tras un episodio de MAS y conllevan riesgo renal y de recaída fatal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso resuelto con criterio de internista R3. Integraste la enfermedad de Still del adulto, detectaste a tiempo el síndrome de activación macrofágica sin dejarte engañar por la VSG baja ni la ausencia inicial de hemofagocitosis, y consolidaste terapia dirigida segura.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 2: Amiloidosis sistémica y enfermedades por depósito
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b3-amiloidosis-enfermedades-deposito",
            "numero": 2,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Amiloidosis sistémica y enfermedades por depósito",
            "subtitulo": "Diferenciación entre amiloidosis AL, AA y ATTR; enfermedad de Gaucher, Fabry y hemocromatosis hereditaria",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo de tipificación obligatoria de amiloidosis AL, ATTR y AA (inmunofijación, cadenas ligeras, 99mTc-PYP y LMD-MS) junto al abordaje de Gaucher, Fabry y hemocromatosis hereditaria",
            "preguntaInicial": "Un varón de 71 años con insuficiencia cardiaca con FEVI preservada, hipertrofia biventricular en ecocardiograma con bajo voltaje relativo en ECG y antecedente de cirugía bilateral de túnel carpiano presenta gammagrafía con 99mTc-PYP grado 3 de Perugini, pero su ensayo de cadenas ligeras libres muestra lambda muy elevada con cociente kappa/lambda de 0.08: ¿puedes diagnosticar amiloidosis ATTR sin biopsia o qué peligro oculta este hallazgo?",
            "resumen": {
                "intro": "Las amiloidosis sistémicas y las enfermedades por depósito lisosomal o metálico se presentan como cuadros frecuentes de Medicina Interna —insuficiencia cardiaca con FEVI preservada, síndrome nefrótico, esplenomegalia, cirrosis o ictus juvenil— y suelen diagnosticarse tarde. Hoy existen terapias modificadoras que transforman la supervivencia, pero exigen una regla innegociable: tipificar con precisión molecular el sustrato acumulado antes de tratar. Esta lección aborda amiloidosis AL, AA y ATTR, enfermedad de Gaucher, Fabry y hemocromatosis hereditaria.",
                "secciones": [
                    {
                        "titulo": "1. Fisiopatología del amiloide y banderas rojas clínicas de sospecha",
                        "rotulos": [
                            "Estructura fibrilar beta-plegada y tinción rojo Congo",
                            "Banderas rojas cardiacas y disociación ECG-eco",
                            "Señales extracardiacas musculoesqueléticas y autonómicas",
                            "Manifestaciones renales, hepáticas y neuropáticas",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-amiloidosis-deposito",
                            "Arquitectura diagnóstica de las amiloidosis sistémicas (AL, ATTR, AA) y enfermedades por depósito del adulto (Gaucher, Fabry y hemocromatosis).",
                        ),
                        "puntos": [
                            "La amiloidosis sistémica deriva del mal plegamiento de proteínas precursoras que forman fibrillas extracelulares insolubles en lámina beta-plegada, positivas a tinción rojo Congo con birrefringencia verde manzana bajo luz polarizada. Más de 95 % de la práctica clínica corresponde a amiloidosis de cadenas ligeras (AL), por transtiretina (ATTR) y reactiva secundaria (AA).",
                            "Las banderas rojas cardiacas incluyen insuficiencia cardiaca con FEVI preservada e hipertrofia ventricular izquierda inexplicable (>=12 mm) discordante con voltajes bajos o pseudoinfarto en el ECG, intolerancia a betabloqueadores o IECA por hipotensión ortostática, estenosis aórtica de bajo flujo/bajo gradiente y strain longitudinal en ecocardiograma con preservación apical ('patrón en cereza').",
                            "Las pistas musculoesqueléticas preceden en 5–10 años a la cardiopatía por ATTR: síndrome de túnel carpiano bilateral (especialmente en varones mayores), estenosis espinal lumbar y rotura atraumática del tendón del bíceps ('signo de Popeye'). En cambio, la macroglosia y la púrpura periorbitaria espontánea ('ojos de mapache') son casi patognomónicas de amiloidosis AL.",
                            "Extracardiacamente, AL y AA producen proteinuria nefrótica con riñones de tamaño normal o grande, y la infiltración hepática cursa con hepatomegalia firme y elevación marcada de fosfatasa alcalina. La polineuropatía de fibras finas y la disautonomía grave (hipotensión ortostática, gastroparesia) son claves en AL y en ATTR hereditaria (ATTRv).",
                        ],
                    },
                    {
                        "titulo": "2. Algoritmo obligatorio para diferenciar amiloidosis AL, ATTR y AA",
                        "rotulos": [
                            "Tríada obligatoria de tamizaje de discrasia monoclonal",
                            "Gammagrafía ósea 99mTc-PYP y su regla de oro",
                            "Biopsia tisular y espectrometría de masas (LMD-MS)",
                            "Distinción genética ATTRv vs ATTRwt y amiloidosis AA",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b3-amiloidosis-deposito",
                            "Flujo diagnóstico paso a paso para diferenciar amiloidosis AL, ATTR y AA, junto a marcadores clave de Gaucher, Fabry y hemocromatosis.",
                        ),
                        "puntos": [
                            "El primer paso obligatorio ante sospecha de amiloidosis es descartar AL —urgencia hematológica con supervivencia <6 meses en falla cardiaca avanzada sin terapia— solicitando SIEMPRE tres pruebas: inmunofijación sérica, inmunofijación urinaria y cadenas ligeras libres séricas (kappa/lambda). La electroforesis convencional sola falla hasta en 30 % de los casos.",
                            "Si esas tres pruebas son completamente negativas, la gammagrafía ósea (99mTc-PYP, DPD o HMDP) con captación miocárdica Perugini grado 2–3 confirmada en SPECT diagnostica ATTR cardiaca con especificidad ~100 % SIN biopsia endomiocárdica. Pero ante cualquier proteína monoclonal positiva la gammagrafía NO es concluyente (hasta 20 % de AL captan trazador) y exige biopsia.",
                            "Ante sospecha de AL o gammapatía monoclonal se toma biopsia tisular (grasa abdominal —sensibilidad 70–80 % en AL—, glándula salival menor u órgano comprometido) y se tipifica definitivamente por espectrometría de masas con microdisección láser (LMD-MS), estándar de oro superior a la inmunohistoquímica rutinaria.",
                            "Confirmada ATTR, siempre debe secuenciarse el gen TTR independientemente de la edad para diferenciar ATTRv hereditaria (Val30Met, Val122Ile) de ATTRwt senil, definiendo asesoría familiar y acceso a silenciadores de ARN. La amiloidosis AA se origina por amiloide A sérico (SAA) en inflamación crónica (AR, FMF, EII, bronquiectasias) con tropismo renal predominante.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 74 años con hipertrofia ventricular concéntrica y túnel carpiano bilateral tiene captación miocárdica grado 3 en 99mTc-PYP, pero su inmunofijación sérica detecta una banda IgG kappa con cociente kappa/lambda de 6.4. ¿Es seguro iniciar tafamidis directamente?",
                            "respuesta": "No. La presencia de una proteína monoclonal invalida el algoritmo no invasivo con 99mTc-PYP porque podría tratarse de amiloidosis AL (que también puede captar trazador óseo) o de ATTR coexistente con GMSI. Es obligatorio realizar biopsia tisular con tipificación por espectrometría de masas (LMD-MS) y valoración hematológica antes de tratar.",
                        },
                    },
                    {
                        "titulo": "3. Terapia modificadora y soporte hemodinámico en AL, ATTR y AA",
                        "rotulos": [
                            "Esquema Dara-CyBorD y estadificación en amiloidosis AL",
                            "Estabilizadores y silenciadores de ARN en ATTR",
                            "Control de la fuente inflamatoria en amiloidosis AA",
                            "Particularidades hemodinámicas y anticoagulación cardiaca",
                        ],
                        "puntos": [
                            "En amiloidosis AL el objetivo es erradicar rápidamente el clon plasmático (monitoreando dFLC y pronóstico Mayo con troponina/NT-proBNP). El ensayo ANDROMEDA estableció como primera línea estándar Dara-CyBorD (daratumumab SC + ciclofosfamida + bortezomib + dexametasona), reservando trasplante autólogo para pacientes seleccionados de bajo riesgo.",
                            "En ATTR cardiaca, los estabilizadores del tetrámero —tafamidis (ATTR-ACT) y acoramidis (ATTRibute-CM)— reducen mortalidad y hospitalizaciones cardiovasculares, sobre todo en NYHA I–II. Para polineuropatía ATTRv existen silenciadores hepáticos de ARN (patisirán, vutrisirán, eplontersén), y HELIOS-B (2024) demostró beneficio cardiovascular de vutrisirán también en miocardiopatía por ATTR.",
                            "En amiloidosis AA la meta es suprimir de forma sostenida el amiloide A sérico (SAA <10 mg/L) controlando la causa subyacente (colchicina o anti-IL-1 en FMF, anti-TNF o tocilizumab en artritis inflamatorias y erradicación de infecciones crónicas), lo cual estabiliza o revierte parcialmente la proteinuria.",
                            "Hemodinámicamente, en el corazón amiloide restrictivo los pilares son diuréticos de asa (torasemida/bumetanida) y ARM cuidadosos; calcioantagonistas no dihidropiridínicos y digoxina están contraindicados (unión a fibrillas y toxicidad) y los betabloqueadores a dosis altas se toleran mal. La fibrilación auricular exige anticoagulación permanente independientemente del CHA2DS2-VASc.",
                        ],
                    },
                    {
                        "titulo": "4. Enfermedad de Gaucher en el adulto: lisosoma, hueso y sangre",
                        "rotulos": [
                            "Deficiencia de beta-glucocerebrosidasa y tipo 1 adulto",
                            "Fenotipo visceromegalia, citopenias y enfermedad ósea",
                            "Diagnóstico enzimático/genético y biomarcador Lyso-Gb1",
                            "Terapia de reemplazo enzimático y reducción de sustrato",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-amiloidosis-deposito",
                            "Claves bioquímicas, clínicas y terapéuticas de la enfermedad de Gaucher, la enfermedad de Fabry y la hemocromatosis hereditaria.",
                        ),
                        "puntos": [
                            "La enfermedad de Gaucher es el trastorno de depósito lisosomal más común, de herencia autosómica recesiva, causado por mutaciones bialélicas en el gen GBA1 que originan deficiencia de la enzima beta-glucocerebrosidasa ácida. La acumulación progresiva de glucosilceramida en los lisosomas de macrófagos tisulares forma las clásicas células de Gaucher (citoplasma fibrilar en 'papel arrugado'), afectando bazo, hígado, médula ósea y hueso; más de 90 % de los adultos presentan el tipo 1 no neuronopático.",
                            "Clínicamente se manifiesta con esplenomegalia masiva (frecuentemente con hiperesplenismo), hepatomegalia, trombocitopenia y anemia crónicas, fatiga y enfermedad ósea incapacitante: osteopenia, crisis de dolor óseo agudo, infartos medulares, necrosis avascular de cabeza femoral y la remodelación distal del fémur en 'matraz de Erlenmeyer'. Los pacientes adultos presentan además mayor incidencia de gammapatía monoclonal, mieloma múltiple, colelitiasis y enfermedad de Parkinson (incluso en portadores heterocigotos de GBA1).",
                            "El diagnóstico definitivo NO requiere biopsia de médula ósea (procedimiento invasivo que puede arrojar falsos negativos o pseudo-células de Gaucher en leucemias); se confirma demostrando actividad deficiente de beta-glucocerebrosidasa (<15–30 % de lo normal) en leucocitos periféricos o muestra de sangre seca en papel filtro, complementada con secuenciación de GBA1 y medición del biomarcador altamente específico glucosilesfingosina (Lyso-Gb1) para diagnóstico y monitoreo terapéutico.",
                            "Las dos modalidades terapéuticas modificadoras altamente efectivas son la terapia de reemplazo enzimático intravenoso (imiglucerasa, velaglucerasa alfa o taliglucerasa alfa cada 2 semanas) y la terapia oral de reducción de sustrato con eliglustat (inhibidor de la glucosilceramida sintasa que exige genotipificación previa de CYP2D6 para dosificación segura y descartar metabolizadores ultrarrápidos). Debe evitarse la esplenectomía siempre que sea posible, ya que agrava la enfermedad ósea y predispone a hipertensión pulmonar.",
                        ],
                    },
                    {
                        "titulo": "5. Enfermedad de Fabry: nefropatía, miocardiopatía e ictus juvenil",
                        "rotulos": [
                            "Herencia ligada al X y afectación real en mujeres",
                            "Fenotipo clásico frente a variantes de inicio tardío",
                            "Diagnóstico bioquímico, gen GLA y Lyso-Gb3",
                            "Reemplazo enzimático, chaperona migalastat y soporte",
                        ],
                        "puntos": [
                            "La enfermedad de Fabry es una glucoesfingolipidosis ligada al cromosoma X causada por variantes patogénicas en el gen GLA que reducen la actividad de la enzima lisosomal alfa-galactosidasa A, provocando acumulación progresiva de globotriaosilceramida (Gb3) y su derivado soluble Lyso-Gb3 en células endoteliales, podocitos, cardiomiocitos y neuronas. Un error conceptual crítico es asumir que las mujeres heterocigotas son solo portadoras sanas: por inactivación aleatoria del cromosoma X (lionización), la mayoría desarrolla manifestaciones cardiacas, renales o neurológicas relevantes.",
                            "El fenotipo clásico (típico de varones sin actividad residual) inicia en infancia o adolescencia con acroparestesias quemantes en manos y pies desencadenadas por calor o ejercicio, hipohidrosis, angioqueratomas violáceos en zona de calzón, córnea verticillata en lámpara de hendidura y dolor abdominal, evolucionando en el adulto a proteinuria con ERC terminal, hipertrofia ventricular izquierda concéntrica con realce tardío inferolateral basal y valores bajos de T1 nativo en resonancia cardiaca, e ictus isquémico criptogénico en menores de 50 años. Las variantes de inicio tardío pueden debutar en la quinta o sexta década exclusivamente como miocardiopatía hipertrófica inexplicable o nefropatía.",
                            "El algoritmo diagnóstico depende del sexo: en varones basta demostrar actividad marcadamente disminuida de alfa-galactosidasa A en leucocitos o gota seca y confirmar la mutación en el gen GLA; en mujeres la actividad enzimática resulta normal en hasta 40–50 % de los casos, por lo que la secuenciación directa del gen GLA es obligatoria, apoyada por la determinación plasmática de Lyso-Gb3.",
                            "El manejo específico comprende terapia de reemplazo enzimático intravenoso (agalsidasa beta, agalsidasa alfa o pegunigalsidasa alfa) o terapia oral con la chaperona farmacológica migalastat, indicada exclusivamente en pacientes con mutaciones 'susceptibles' (amenable) comprobadas y TFG >=30 mL/min/1.73 m2. El soporte integral incluye antiproteinúricos (IECA/ARA-II), control estricto de factores vasculares, carbamazepina/pregabalina para el dolor neuropático y tamizaje familiar en cascada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 46 años con antecedente familiar de ERC temprana en su padre acude por hipertrofia ventricular concéntrica sin hipertensión arterial, proteinuria de 1.2 g/día y antecedente de un AIT hace 2 años. Su medición de actividad enzimática de alfa-galactosidasa A resultó dentro de rango normal. ¿Descarta esto enfermedad de Fabry?",
                            "respuesta": "No. Al ser una enfermedad ligada al X con inactivación aleatoria (lionización), hasta 40–50 % de las mujeres afectadas presentan actividad enzimática periférica normal. Es obligatorio realizar secuenciación genética del gen GLA y medir Lyso-Gb3 plasmático para confirmar o excluir Fabry.",
                        },
                    },
                    {
                        "titulo": "6. Hemocromatosis hereditaria y sobrecarga sistémica de hierro",
                        "rotulos": [
                            "Eje HFE-hepcidina y tamizaje con saturación de transferrina",
                            "Confirmación por genotipo HFE y RM hepática T2*/R2*",
                            "Órganos diana: hígado, articulaciones, páncreas y corazón",
                            "Flebotomía terapéutica (EASL 2022) y vigilancia de CHC",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b3-amiloidosis-deposito",
                            "Resumen terapéutico comparativo de las enfermedades por depósito: objetivos de flebotomía en hemocromatosis y terapias dirigidas en amiloidosis, Gaucher y Fabry.",
                        ),
                        "puntos": [
                            "La hemocromatosis hereditaria clásica se debe en más de 80 % de los casos a la mutación homocigota C282Y en el gen HFE (autosómica recesiva de penetrancia clínica incompleta, mayor en varones por ausencia de pérdidas menstruales), que suprime la síntesis hepática de hepcidina y permite absorción intestinal inapropiada y continua de hierro. El tamizaje inicial exige medir simultáneamente índice de saturación de transferrina (IST >=45 % es el marcador temprano más sensible) y ferritina sérica (>300 ng/mL en varones o >200 ng/mL en mujeres).",
                            "Ante ferritina elevada, el internista debe distinguir sobrecarga férrica verdadera de causas secundarias mucho más prevalentes (esteatosis hepática metabólica, consumo de alcohol, síndrome metabólico e inflamación crónica, donde la IST suele ser normal). Conforme a la guía EASL 2022, cuando IST >=45 % y ferritina elevada se solicita genotipo HFE (C282Y homocigoto o heterocigoto compuesto C282Y/H63D) y resonancia magnética hepática T2*/R2* para cuantificar el hierro hepático de forma no invasiva; la biopsia hepática se reserva para evaluar fibrosis/cirrosis si la ferritina supera 1,000 ng/mL o existen transaminasas elevadas cuando la elastografía no es concluyente.",
                            "La tríada histórica de 'diabetes bronceada' corresponde a enfermedad muy tardía que debemos prevenir. Las manifestaciones cardinales incluyen fibrosis/cirrosis hepática con elevado riesgo de carcinoma hepatocelular, artropatía degenerativa característica de segunda y tercera articulaciones metacarpofalángicas con condrocalcinosis (que frecuentemente no revierte con flebotomías), diabetes mellitus, hipogonadismo hipogonadotrópico, miocardiopatía dilatada/restrictiva con arritmias y predisposición a infecciones graves por Vibrio vulnificus y Yersinia enterocolitica.",
                            "La flebotomía terapéutica es el tratamiento de elección (400–500 mL semanales mientras la hemoglobina se mantenga >=11–12 g/dL) durante la fase de inducción hasta alcanzar una ferritina objetivo de 50 ng/mL, seguida de flebotomías de mantenimiento (habitualmente cada 2 a 4 meses) para conservar ferritina entre 50 y 100 ng/mL. Se reservan quelantes de hierro (deferasirox) para intolerancia o anemia severa; además, todo paciente cirrótico requiere vigilancia ecográfica semestral de CHC de por vida (incluso tras normalizar el hierro) y tamizaje genético-bioquímico a familiares adultos de primer grado.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Matriz diagnóstica y terapéutica de amiloidosis y enfermedades por depósito",
                    "columnas": ["Entidad", "Prueba diagnóstica clave", "Hallazgo característico", "Terapia modificadora"],
                    "filas": [
                        ["Amiloidosis AL", "IFE suero/orina + CLL + biopsia con LMD-MS", "Macroglosia, púrpura periorbitaria, nefrótico, bajo voltaje ECG", "Dara-CyBorD +/- trasplante autólogo"],
                        ["Amiloidosis ATTR", "IFE/CLL negativas + 99mTc-PYP grado 2–3 + gen TTR", "ICFEp, túnel carpiano bilateral, estenosis lumbar, signo Popeye", "Tafamidis, acoramidis; silenciadores ARN (vutrisirán/patisirán)"],
                        ["Amiloidosis AA", "Biopsia (rojo Congo + LMD-MS) + SAA elevado", "Inflamación crónica/FMF con proteinuria nefrótica", "Control estricto de la causa (colchicina, anti-IL-1/IL-6/TNF)"],
                        ["Gaucher tipo 1", "Actividad beta-glucocerebrosidasa + GBA1 + Lyso-Gb1", "Esplenomegalia masiva, trombocitopenia, fémur en Erlenmeyer", "Imiglucerasa/velaglucerasa alfa o eliglustat (CYP2D6)"],
                        ["Fabry", "alfa-Gal A (varón) / gen GLA obligatorio (mujer) + Lyso-Gb3", "Acroparestesias, angioqueratomas, HVI (T1 bajo), ERC, ictus joven", "Agalsidasa alfa/beta, pegunigalsidasa o migalastat"],
                        ["Hemocromatosis HFE", "IST >=45 % + ferritina + HFE C282Y + RM T2*/R2*", "Cirrosis, artropatía 2a–3a MCF, diabetes, hipogonadismo", "Flebotomías hasta ferritina ~50 ng/mL (mantener 50–100)"],
                    ],
                },
                "banderas_rojas": [
                    "Descartar amiloidosis AL basándose solo en una electroforesis de proteínas séricas normal sin solicitar inmunofijación en suero, inmunofijación en orina y cadenas ligeras libres.",
                    "Diagnosticar amiloidosis ATTR con una gammagrafía 99mTc-PYP positiva sin haber descartado previamente una proteína monoclonal (riesgo fatal de omitir amiloidosis AL).",
                    "Prescribir calcioantagonistas no dihidropiridínicos (verapamilo/diltiazem) o digoxina para control de frecuencia en fibrilación auricular de un paciente con amiloidosis cardiaca.",
                    "Excluir enfermedad de Fabry en una mujer sintomática únicamente porque su actividad enzimática de alfa-galactosidasa A resultó normal sin secuenciar el gen GLA.",
                    "Suspender la vigilancia semestral de carcinoma hepatocelular en un paciente con hemocromatosis cirrótica solo porque sus flebotomías normalizaron la ferritina.",
                ],
                "perlas": [
                    "En amiloidosis cardiaca, la combinación de hipertrofia ventricular izquierda en ecocardiograma con preservación apical del strain y voltajes bajos o pseudoinfarto en el ECG debe activar de inmediato el algoritmo de descarte de AL y ATTR.",
                    "Toda amiloidosis ATTR confirmada requiere prueba genética del gen TTR sin importar la edad del paciente: detectar ATTRv cambia opciones terapéuticas y permite tamizaje familiar preventivo.",
                    "En amiloidosis cardiaca con fibrilación auricular se indica anticoagulación independientemente del CHA2DS2-VASc debido a la disfunción mecánica auricular y alto riesgo tromboembólico.",
                    "Para diagnosticar enfermedad de Gaucher basta medir actividad de beta-glucocerebrosidasa en leucocitos o gota seca más secuenciación GBA1; la biopsia medular es innecesaria y debe evitarse la esplenectomía.",
                    "En hemocromatosis hereditaria, la saturación de transferrina >=45 % detecta sobrecarga antes que la ferritina, y la artropatía de segunda y tercera metacarpofalángicas suele persistir pese a flebotomías exitosas.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al segundo tema de Medicina Interna R3 Bloque 3: Amiloidosis sistémica y enfermedades por depósito. Hoy aprenderás a descubrir las grandes simuladoras de cardiología, nefrología y hepatología antes de que el depósito tisular sea irreversible.",
                "puentes": [
                    "Empecemos revisando la biología de las fibrillas amiloides y las banderas rojas cardiacas y musculoesqueléticas que disparan la sospecha clínica.",
                    "Recorramos ahora el algoritmo de oro para diferenciar amiloidosis AL, ATTR y AA, evitando la trampa más peligrosa de la gammagrafía con pirofosfato.",
                    "Analicemos las terapias modificadoras actuales —de Dara-CyBorD a tafamidis y silenciadores de ARN— y los cuidados hemodinámicos específicos del corazón amiloide.",
                    "Pasemos a las enfermedades lisosomales del adulto, iniciando con la enfermedad de Gaucher tipo 1 y su diagnóstico bioquímico sin biopsia medular.",
                    "Abordemos después la enfermedad de Fabry, recordando por qué las mujeres heterocigotas enferman gravemente y requieren secuenciación directa del gen GLA.",
                    "Cerremos con la hemocromatosis hereditaria, diferenciando la sobrecarga real de hierro de la hiperferritinemia dismetabólica y dominando las metas de flebotomía EASL.",
                ],
                "cierre": "Cuando te enfrentes a hipertrofia ventricular sin hipertensión, esplenomegalia con citopenias o ferritina persistente con saturación elevada, piensa en depósito: tipificar con precisión molecular hoy significa prolongar décadas de vida útil.",
            },
            "guias": [
                {"nombre": "Kittleson MM et al. — 2023 ACC Expert Consensus Decision Pathway on Comprehensive Multidisciplinary Care for the Patient With Cardiac Amyloidosis (J Am Coll Cardiol)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/36697326/"},
                {"nombre": "Garcia-Pavia P et al. — Diagnosis and Treatment of Cardiac Amyloidosis: Position Statement of the ESC Working Group (Eur Heart J)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/33825853/"},
                {"nombre": "EASL — EASL Clinical Practice Guidelines on Haemochromatosis (J Hepatol)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35662478/"},
                {"nombre": "Ortiz A et al. — Fabry Disease Revisited: Management and Treatment Recommendations for Adult Patients (Mol Genet Metab)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29530533/"},
            ],
            "tarjetas": [
                card("¿Cuáles son las TRES pruebas obligatorias que deben solicitarse en conjunto para descartar amiloidosis AL antes de interpretar una gammagrafía 99mTc-PYP?", "Inmunofijación sérica, inmunofijación en orina y ensayo de cadenas ligeras libres séricas (kappa/lambda); la electroforesis de proteínas sola falla en ~30 % de los casos."),
                card("¿Bajo qué condiciones exactas permite la gammagrafía con 99mTc-PYP diagnosticar amiloidosis cardiaca ATTR sin biopsia endomiocárdica?", "Captación miocárdica grado 2 o 3 de Perugini confirmada por SPECT (descartando cavidad sanguínea) COMBINADA con ausencia total de proteína monoclonal en IFE sérica, IFE urinaria y CLL."),
                card("¿Cuál es el estándar de oro para tipificar la proteína precursora en una biopsia positiva para tinción rojo Congo?", "Espectrometría de masas con microdisección láser (LMD-MS), que supera en sensibilidad y especificidad a la inmunohistoquímica convencional."),
                card("¿Cuál es el esquema terapéutico de primera línea establecido por el ensayo ANDROMEDA para amiloidosis AL recién diagnosticada?", "Esquema cuádruple Dara-CyBorD: daratumumab subcutáneo combinado con ciclofosfamida, bortezomib y dexametasona."),
                card("¿Qué fármacos cardiovasculares están contraindicados o se toleran mal en la cardiopatía amiloide, y cuál es la regla de anticoagulación en fibrilación auricular?", "Evitar calcioantagonistas no dihidropiridínicos y digoxina (unión a fibrillas/toxicidad) y cautela con betabloqueadores; en FA se indica anticoagulación independientemente del puntaje CHA2DS2-VASc."),
                card("¿Qué terapias modificadoras están aprobadas para amiloidosis ATTR y por qué se exige secuenciar el gen TTR en todos los pacientes?", "Estabilizadores del tetrámero (tafamidis, acoramidis) y silenciadores de ARN (vutrisirán, patisirán, eplontersén); secuenciar TTR diferencia ATTRv de ATTRwt para definir terapia y tamizaje familiar."),
                card("¿Qué pistas musculoesqueléticas extracardiacas preceden frecuentemente a la miocardiopatía por ATTR y cuáles son casi patognomónicas de AL?", "ATTR: túnel carpiano bilateral, estenosis espinal lumbar y rotura atraumática del tendón del bíceps ('signo de Popeye'). AL: macroglosia y púrpura periorbitaria ('ojos de mapache')."),
                card("¿Cuál es la enzima deficiente, el método diagnóstico preferido y el biomarcador de monitoreo en la enfermedad de Gaucher tipo 1?", "Deficiencia de beta-glucocerebrosidasa ácida (gen GBA1); diagnóstico por actividad enzimática en leucocitos/gota seca + secuenciación GBA1 (sin biopsia medular) y biomarcador Lyso-Gb1."),
                card("¿Qué requisito farmacogenético exige eliglustat antes de prescribirlo en enfermedad de Gaucher y qué intervención quirúrgica debe evitarse?", "Requiere genotipificación de CYP2D6 para ajustar dosis y excluir metabolizadores ultrarrápidos; debe evitarse la esplenectomía por agravar enfermedad ósea e hipertensión pulmonar."),
                card("¿Por qué el algoritmo diagnóstico de la enfermedad de Fabry difiere entre varones y mujeres?", "Al ser ligada al cromosoma X con inactivación aleatoria, las mujeres afectadas pueden tener actividad normal de alfa-galactosidasa A en hasta 40–50 %; en ellas es obligatoria la secuenciación del gen GLA."),
                card("¿Qué hallazgos en resonancia magnética cardiaca sugieren enfermedad de Fabry y qué requisito exige el tratamiento oral con migalastat?", "Hipertrofia ventricular izquierda con T1 nativo miocárdico bajo (depósito lipídico de Gb3) y realce tardío inferolateral basal; migalastat solo sirve para mutaciones susceptibles (amenable) con TFG >=30."),
                card("¿Cuál es el umbral de tamizaje inicial y la meta de ferritina en las fases de inducción y mantenimiento de flebotomías en hemocromatosis hereditaria (EASL 2022)?", "Tamizaje positivo con IST >=45 % y ferritina elevada (>300 varones / >200 mujeres); inducción con flebotomías hasta ferritina ~50 ng/mL y mantenimiento conservándola entre 50 y 100 ng/mL."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 72 años consulta por disnea de esfuerzo, edema maleolar, antecedente de cirugía bilateral de túnel carpiano y estenosis lumbar. El ecocardiograma muestra pared septal de 16 mm, FEVI 55 % y strain longitudinal con preservación apical; el ECG muestra bajo voltaje en derivaciones de extremidades. ¿Cuál es el primer paso diagnóstico indispensable?",
                    [
                        "Solicitar simultáneamente inmunofijación sérica, inmunofijación en orina y cadenas ligeras libres séricas kappa/lambda para descartar amiloidosis AL antes de cualquier gammagrafía",
                        "Iniciar tafamidis de inmediato porque el túnel carpiano bilateral confirma ATTRwt",
                        "Realizar únicamente electroforesis de proteínas séricas y, si es normal, iniciar verapamilo",
                        "Solicitar biopsia hepática percutánea como primera prueba diagnóstica",
                    ],
                    0,
                    "Antes de interpretar una gammagrafía 99mTc-PYP siempre deben realizarse las 3 pruebas de discrasia monoclonal (IFE suero, IFE orina y CLL) para no pasar por alto una amiloidosis AL urgente.",
                ),
                preg(
                    "Un paciente de 76 años con miocardiopatía infiltrativa presenta IFE sérica, IFE urinaria y relación de cadenas ligeras libres completamente normales. La gammagrafía 99mTc-PYP con SPECT confirma captación miocárdica grado 3 de Perugini. ¿Cuál es el siguiente paso obligatorio según las guías ACC 2023 y ESC?",
                    [
                        "Realizar biopsia endomiocárdica obligatoria porque la gammagrafía no es suficiente sin histología",
                        "Confirmar el diagnóstico de amiloidosis cardiaca ATTR sin necesidad de biopsia, solicitar secuenciación del gen TTR (ATTRv vs ATTRwt) e iniciar terapia modificadora (tafamidis/acoramidis)",
                        "Iniciar esquema Dara-CyBorD por 6 ciclos de forma preventiva",
                        "Indicar digoxina y diltiazem para prevenir fibrilación auricular",
                    ],
                    1,
                    "Con proteína monoclonal ausente en las 3 pruebas, un 99mTc-PYP grado 2–3 con SPECT diagnostica ATTR de manera no invasiva; secuenciar el gen TTR es siempre obligatorio incluso en mayores de 70 años.",
                ),
                preg(
                    "Una mujer de 60 años con síndrome nefrótico (proteinuria 7.8 g/día), macroglosia, hipotensión ortostática y NT-proBNP de 4,200 pg/mL tiene cadena ligera libre lambda muy elevada y biopsia de grasa abdominal con rojo Congo positivo y tipificación LMD-MS positiva para amiloidosis AL. ¿Cuál es el tratamiento sistémico de primera línea?",
                    [
                        "Tafamidis 61 mg vía oral diario en monoterapia",
                        "Colchicina 1 mg cada 12 horas más prednisona a dosis bajas",
                        "Esquema cuádruple Dara-CyBorD (daratumumab, ciclofosfamida, bortezomib y dexametasona)",
                        "Flebotomías semanales combinadas con losartán",
                    ],
                    2,
                    "El ensayo ANDROMEDA consolidó a Dara-CyBorD como primera línea estándar en amiloidosis AL para lograr respuesta hematológica profunda y rápida protección orgánica.",
                ),
                preg(
                    "Un varón de 69 años con amiloidosis ATTRwt desarrolla fibrilación auricular paroxística con frecuencia ventricular de 116 lpm. Su puntaje CHA2DS2-VASc es de 1 punto. ¿Cuál es la decisión correcta respecto a anticoagulación y control de frecuencia?",
                    [
                        "No anticoagular por CHA2DS2-VASc de 1 y controlar la frecuencia con verapamilo intravenoso",
                        "Administrar digoxina en bolo de carga y aspirina 100 mg/día",
                        "Iniciar diltiazem oral de liberación prolongada sin anticoagulación",
                        "Iniciar anticoagulación oral permanente independientemente del CHA2DS2-VASc y evitar verapamilo, diltiazem y digoxina (considerar amiodarona si requiere control de ritmo/frecuencia)",
                    ],
                    3,
                    "La infiltración auricular causa estasis mecánica grave con altísimo riesgo de trombo en orejuela aun con CHA2DS2-VASc bajo, y los calcioantagonistas no DHP y la digoxina son tóxicos en corazón amiloide.",
                ),
                preg(
                    "Un varón de 36 años es referido por esplenomegalia masiva indolora de 20 cm, trombocitopenia de 72,000/mcL, anemia normocítica, fractura por fragilidad de cadera y radiografía distal de fémur con deformidad en 'matraz de Erlenmeyer'. ¿Cuál es la estrategia diagnóstica y terapéutica óptima?",
                    [
                        "Medir actividad de beta-glucocerebrosidasa en leucocitos/gota seca + secuenciación GBA1 + Lyso-Gb1; confirmar Gaucher tipo 1 y tratar con reemplazo enzimático (imiglucerasa/velaglucerasa) o eliglustat tras genotipo CYP2D6",
                        "Realizar esplenectomía laparoscópica urgente como tratamiento curativo",
                        "Solicitar únicamente biopsia de médula ósea repetida y observar sin terapia",
                        "Iniciar deferasirox oral y flebotomías quincenales",
                    ],
                    0,
                    "La enfermedad de Gaucher tipo 1 se diagnostica de forma no invasiva mediante actividad enzimática y GBA1, evitando biopsia medular y esplenectomía; la TRE o eliglustat revierten visceromegalia y citopenias.",
                ),
                preg(
                    "Un varón de 33 años con antecedentes de dolor quemante en palmas y plantas desde la niñez, angioqueratomas periumbilicales, hipohidrosis y proteinuria de 1.8 g/día sufre un ictus isquémico lacunar. La resonancia cardiaca muestra hipertrofia concéntrica con T1 nativo marcadamente disminuido y realce tardío inferolateral. ¿Cuál diagnóstico y prueba confirmatoria corresponden?",
                    [
                        "Amiloidosis AA secundaria; solicitar proteína amiloide A sérica",
                        "Enfermedad de Fabry; confirmar actividad deficiente de alfa-galactosidasa A, secuenciación del gen GLA y Lyso-Gb3 plasmático",
                        "Enfermedad de Gaucher tipo 3; solicitar actividad de beta-glucocerebrosidasa",
                        "Hemocromatosis juvenil; solicitar saturación de transferrina y gen HJV",
                    ],
                    1,
                    "El cuadro clásico (acroparestesias, angioqueratomas, hipohidrosis, proteinuria, ictus juvenil y HVI con T1 nativo bajo por depósito de Gb3) es patognomónico de enfermedad de Fabry.",
                ),
                preg(
                    "Una mujer de 48 años cuya hermana fue diagnosticada con enfermedad de Fabry presenta hipertrofia ventricular izquierda y microalbuminuria, pero su actividad enzimática de alfa-galactosidasa A en gota seca se reporta normal. ¿Qué conducta debe tomar el internista?",
                    [
                        "Descartar definitivamente enfermedad de Fabry y darla de alta",
                        "Iniciar migalastat empíricamente sin estudio genético",
                        "Solicitar secuenciación directa del gen GLA y medición de Lyso-Gb3, pues las mujeres heterocigotas enferman y frecuentemente tienen actividad enzimática periférica normal",
                        "Repetir la enzima en 5 años porque las mujeres solo son portadoras asintomáticas",
                    ],
                    2,
                    "En mujeres con sospecha de Fabry, el análisis genético del gen GLA es obligatorio debido a la inactivación aleatoria del cromosoma X; además, migalastat requiere conocer la mutación específica.",
                ),
                preg(
                    "Un varón de 54 años con dolor crónico de 2.ª y 3.ª articulaciones metacarpofalángicas, diabetes reciente y AST/ALT en 1.8 veces el límite normal presenta IST de 78 %, ferritina de 1,450 ng/mL y homocigosidad C282Y en HFE. La elastografía y biopsia confirman cirrosis compensada. ¿Cuál es el manejo integral correcto según EASL 2022?",
                    [
                        "Restringir carne roja únicamente porque la cirrosis contraindica las flebotomías",
                        "Iniciar deferasirox de primera línea y suspender vigilancia hepática al bajar la ferritina",
                        "Realizar flebotomías hasta alcanzar ferritina de 500 ng/mL y dar de alta definitiva",
                        "Iniciar flebotomías semanales hasta ferritina ~50 ng/mL (mantener 50–100 ng/mL), tamizar familiares adultos de primer grado y mantener vigilancia ecográfica semestral de carcinoma hepatocelular de por vida",
                    ],
                    3,
                    "Las flebotomías detienen la progresión hepática (meta inducción 50 ng/mL, mantenimiento 50–100), pero la cirrosis establecida mantiene riesgo elevado de CHC de por vida y exige tamizaje semestral permanente.",
                ),
            ],
            "caso": {
                "titulo": "Consulta R3 de Cardiología-Medicina Interna: la hipertrofia que esconde una urgencia",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 68 años consulta por disnea progresiva de 6 meses, ortopnea, pérdida de 6 kg, edema bilateral de piernas y parestesias en pies. Tiene antecedente de síndrome de túnel carpiano bilateral operado hace 4 años. El ecocardiograma muestra septo de 17 mm, FEVI 52 % y patrón en cereza (preservación apical) en el strain longitudinal; el ECG exhibe bajos voltajes y ondas Q en V1–V3 sin historia de infarto. Un colega sugiere solicitar de inmediato únicamente una gammagrafía con 99mTc-PYP. ¿Cuál es tu indicación inicial correcta?",
                        "opciones": [
                            {"t": "Solicitar simultáneamente inmunofijación sérica, inmunofijación en orina y ensayo de cadenas ligeras libres séricas kappa/lambda para descartar amiloidosis AL antes de interpretar cualquier gammagrafía", "ok": True, "ir": "n2", "fb": "Decisión clave: nunca se interpreta una gammagrafía 99mTc-PYP sin las tres pruebas de discrasia monoclonal, pues pasar por alto una AL es fatal en meses."},
                            {"t": "Aceptar realizar solo la gammagrafía 99mTc-PYP y una electroforesis de proteínas séricas convencional", "ok": False, "ir": "n1", "fb": "Trampa clásica: la electroforesis convencional sola pierde ~30 % de las amiloidosis AL y una gammagrafía positiva puede verse en AL."},
                            {"t": "Iniciar verapamilo y digoxina para mejorar la relajación diastólica y citar en 3 meses", "ok": False, "ir": "n1", "fb": "Error peligroso: tanto verapamilo como digoxina están contraindicados en sospecha de amiloidosis cardiaca por riesgo de bloqueo y toxicidad grave."},
                        ],
                    },
                    "n2": {
                        "texto": "Los resultados muestran inmunofijación sérica positiva para banda IgG lambda, inmunofijación urinaria positiva para cadenas ligeras lambda libres y relación kappa/lambda de 0.06 (dFLC 340 mg/L), con proteinuria de 4.2 g/día. Además, el paciente había traído de otro centro una gammagrafía 99mTc-PYP reportada como grado 2 de Perugini. ¿Cómo procedes ahora?",
                        "opciones": [
                            {"t": "Diagnosticar amiloidosis ATTR por la gammagrafía grado 2 y comenzar tafamidis de inmediato", "ok": False, "ir": "n2", "fb": "Error crítico: hasta 20 % de las amiloidosis AL captan 99mTc-PYP grado 2–3; la presencia de gammapatía monoclonal prohíbe el diagnóstico no invasivo de ATTR."},
                            {"t": "Realizar biopsia tisular urgente (grasa abdominal o endomiocárdica/renal según rendimiento) con tinción rojo Congo y tipificación por espectrometría de masas (LMD-MS), más biopsia de médula ósea para cuantificar células plasmáticas", "ok": True, "ir": "n3", "fb": "Excelente rigor diagnóstico: la biopsia con LMD-MS diferencia con certeza entre amiloidosis AL y una ATTR coexistente con GMSI incidental."},
                            {"t": "Asumir que la banda IgG lambda es una GMSI benigna sin realizar biopsia y repetir laboratorios en 6 meses", "ok": False, "ir": "n2", "fb": "Con proteinuria nefrótica, dFLC de 340 mg/L y cardiopatía infiltrativa, retrasar la confirmación de AL expone a muerte súbita o falla cardiaca terminal."},
                        ],
                    },
                    "n3": {
                        "texto": "La biopsia confirma depósitos rojo Congo positivos y la espectrometría de masas (LMD-MS) identifica amiloide de cadenas ligeras lambda (amiloidosis AL) con 18 % de células plasmáticas clonales en médula ósea y sin lesiones líticas. Además, durante el ingreso el paciente presenta un episodio de fibrilación auricular con respuesta ventricular de 118 lpm. ¿Cuál es el plan terapéutico integral óptimo?",
                        "opciones": [
                            {"t": "Iniciar esquema cuádruple Dara-CyBorD en conjunto con Hematología, ajustar diuréticos de asa cuidadosamente, iniciar anticoagulación oral permanente para la fibrilación auricular y evitar digoxina/calcioantagonistas no DHP", "ok": True, "ir": "fin", "fb": "Manejo de primer nivel: Dara-CyBorD ataca el clon plasmático de inmediato, mientras la anticoagulación obligatoria y el cuidado hemodinámico previenen embolia y choque."},
                            {"t": "Iniciar tafamidis más diltiazem IV y evitar anticoagulación por riesgo de sangrado", "ok": False, "ir": "n3", "fb": "Tafamidis no sirve en amiloidosis AL, diltiazem es peligroso y la FA en amiloidosis cardiaca conlleva altísimo riesgo tromboembólico."},
                            {"t": "Indicar únicamente prednisona oral y esperar 3 meses para evaluar respuesta renal", "ok": False, "ir": "n3", "fb": "Monoterapia con esteroides es obsoleta e ineficaz frente a la agresividad de la amiloidosis AL con compromiso cardiaco."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con precisión de especialista. Evitaste la trampa mortal de la gammagrafía 99mTc-PYP ante gammapatía monoclonal, tipificaste amiloidosis AL por LMD-MS e instauraste Dara-CyBorD junto con manejo hemodinámico y antitrombótico seguro.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 3: Síndromes paraneoplásicos neurológicos, endocrinos y dermatológicos
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b3-sindromes-paraneoplasicos",
            "numero": 3,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Síndromes paraneoplásicos neurológicos, endocrinos y dermatológicos",
            "subtitulo": "Encefalitis autoinmune, SIADH, Cushing ectópico, dermatomiositis paraneoplásica y acantosis nigricans maligna",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mapa integrado de síndromes paraneoplásicos neurológicos (PNS-Care 2021, encefalitis autoinmune y LEMS), endocrinos (SIADH, Cushing ectópico, PTHrP, IGF-2) y dermatológicos (dermatomiositis y acantosis nigricans maligna)",
            "preguntaInicial": "Una mujer de 25 años sin antecedentes psiquiátricos desarrolla en tres semanas psicosis aguda, crisis convulsivas focales, discinesias orofaciales, rigidez catatónica e inestabilidad autonómica con PCR negativa para virus herpes simple en LCR: ¿por qué no debes esperar el reporte de anticuerpos anti-NMDAR para iniciar inmunoterapia y qué tumor oculto debes buscar de inmediato?",
            "resumen": {
                "intro": "Los síndromes paraneoplásicos son manifestaciones a distancia de una neoplasia maligna que NO se explican por invasión directa, metástasis, infección ni toxicidad terapéutica, sino por mecanismos inmunomediados o secreción hormonal ectópica. En más de 60 % de los casos preceden en meses o años al diagnóstico del cáncer, ofreciendo una oportunidad única de detección precoz. En esta lección integrarás los criterios PNS-Care 2021, la encefalitis autoinmune, el SIADH, el Cushing ectópico, la dermatomiositis paraneoplásica y la acantosis nigricans maligna.",
                "secciones": [
                    {
                        "titulo": "1. Fisiopatología inmunológica y criterios PNS-Care 2021",
                        "rotulos": [
                            "Mecanismos inmunomediados frente a secreción hormonal",
                            "Anticuerpos onconeuronales intracelulares (riesgo alto)",
                            "Anticuerpos contra superficie neuronal y sinapsis",
                            "Criterios PNS-Care 2021 y tamizaje oncológico seriado",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-paraneoplasicos",
                            "Clasificación operativa PNS-Care 2021 y correlación tumoral de los principales síndromes paraneoplásicos neurológicos, endocrinos y dermatológicos.",
                        ),
                        "puntos": [
                            "Los síndromes paraneoplásicos emergen por dos grandes vías biológicas: la síntesis ectópica de hormonas o citocinas por células tumorales (predominante en síndromes endocrinos como SIADH, Cushing ectópico o hipercalcemia por PTHrP) y la reactividad inmune cruzada frente a antígenos compartidos por el tumor y el sistema nervioso o la piel (típica de síndromes neurológicos y dermatomiositis).",
                            "En neurología, los criterios PNS-Care 2021 dividen los anticuerpos según la localización del antígeno y su riesgo tumoral. Los anticuerpos contra antígenos intracelulares (onconeuronales clásicos: anti-Hu/ANNA-1, anti-Yo/PCA-1, anti-Ri, anti-Ma2, anti-CV2/CRMP5, anti-KLHL11 y anti-Tr/DNER) conllevan una asociación oncológica superior a 70–90 %; el daño neuronal es ejecutado por linfocitos T CD8+ citotóxicos, generando pérdida neuronal irreversible y pobre respuesta a la inmunoterapia aislada.",
                            "En el polo opuesto, los anticuerpos contra proteínas de superficie neuronal o receptores sinápticos (anti-NMDAR, anti-LGI1, anti-CASPR2, anti-GABABR, anti-AMPAR, anti-DPPX) son directamente patogénicos por internalización o bloqueo reversible de receptores mediados por IgG. Su asociación con cáncer es intermedia o baja (según antígeno y edad) y responden extraordinariamente bien a la inmunoterapia temprana y a la resección del tumor cuando está presente.",
                            "El sistema PNS-Care 2021 asigna un puntaje basado en fenotipo clínico (alto riesgo: encefalitis límbica, degeneración cerebelosa rápidamente progresiva, neuronopatía sensitiva, opsoclono-mioclono, Lambert-Eaton y encefalomielitis), tipo de anticuerpo y presencia de cáncer compatible. Ante un anticuerpo de alto riesgo con TC toracoabdominopélvica negativa, se solicita 18F-FDG PET-TC corporal total y, si resulta negativo, se repite el tamizaje cada 4 a 6 meses durante al menos 2 años (con ultrasonido pélvico/testicular y mamografía según perfil).",
                        ],
                    },
                    {
                        "titulo": "2. Encefalitis autoinmune y paraneoplásica: reconocimiento y terapia precoz",
                        "rotulos": [
                            "Criterios de Graus 2016 para encefalitis posible",
                            "Fenotipos anti-NMDAR, anti-LGI1 y anti-GABABR",
                            "Encefalitis límbica anti-Hu, anti-Ma2 y diagnóstico diferencial",
                            "Regla de inmunoterapia temprana sin esperar anticuerpos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b3-paraneoplasicos-encefalitis",
                            "Algoritmo clínico-terapéutico de la encefalitis autoinmune y paraneoplásica, síndromes endocrinos ectópicos y marcadores cutáneos de malignidad.",
                        ),
                        "puntos": [
                            "Los criterios de Graus 2016 definen 'encefalitis autoinmune posible' en la primera semana sin esperar anticuerpos: inicio subagudo (<3 meses) de déficit de memoria de trabajo, alteración mental o síntomas psiquiátricos más al menos un hallazgo objetivo (focalidad nueva, crisis inexplicadas, pleocitosis LCR >5 células/mcL o hiperintensidad temporal medial bilateral en RM FLAIR), excluyendo infecciones (PCR de VHS-1 en LCR).",
                            "Cada anticuerpo tiene una firma distintiva: anti-NMDAR afecta mujeres jóvenes con pródromo pseudoviral, psicosis aguda, discinesias orofaciales, catatonia, disautonomía e hipoventilación (buscar teratoma ovárico; EEG con patrón 'extreme delta brush'). Anti-LGI1 predomina en varones >60 años con crisis distónicas faciobraquiales breves que preceden a la amnesia e hiponatremia por SIADH.",
                            "Entre los perfiles de alto vínculo oncológico destacan anti-GABABR (crisis refractarias de inicio agudo asociadas en ~50 % a CPCP), anti-AMPAR (CPCP, timoma o mama), anti-Hu (encefalitis límbica + neuronopatía sensitiva en fumadores con CPCP) y anti-Ma2 (compromiso diencefálico/tronco con narcolepsia y parálisis de mirada vertical en varones jóvenes con tumor testicular).",
                            "Regla terapéutica central: iniciar inmunoterapia de primera línea tras descartar infección activa SIN esperar el reporte de anticuerpos: metilprednisolona 1 g IV/día × 5 días combinada con IGIV (2 g/kg en 5 días) o plasmaféresis, además de resección tumoral precoz. Sin respuesta clínica en 2 semanas, escalar a segunda línea con rituximab o ciclofosfamida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 66 años presenta durante 5 semanas episodios breves (2 segundos, 30 veces al día) de contracción distónica de hemicara y brazo derecho, deterioro de memoria reciente y sodio sérico de 124 mEq/L con osmolalidad urinaria de 420 mOsm/kg. La PCR para VHS-1 en LCR es negativa. ¿Cuál anticuerpo sospechas y qué acción terapéutica es prioritaria?",
                            "respuesta": "Se trata de una encefalitis autoinmune anti-LGI1 clásica (crisis distónicas faciobraquiales + hiponatremia por SIADH + amnesia subaguda). Debe iniciarse inmunoterapia temprana (metilprednisolona en pulsos + IGIV/plasmaféresis) sin esperar el reporte serológico, ya que los antiepilépticos solos controlan mal estas crisis y el retraso conlleva atrofia hipocampal permanente.",
                        },
                    },
                    {
                        "titulo": "3. Otros síndromes paraneoplásicos neurológicos: LEMS, cerebelo y nervio periférico",
                        "rotulos": [
                            "Síndrome miasténico de Lambert-Eaton (LEMS) y CPCP",
                            "Degeneración cerebelosa paraneoplásica (anti-Yo/Tr)",
                            "Neuronopatía sensitiva subaguda y encefalomielitis",
                            "Electrofisiología discriminativa y tratamiento sintomático",
                        ],
                        "puntos": [
                            "El síndrome miasténico de Lambert-Eaton (LEMS) es un trastorno presináptico de la unión neuromuscular mediado por anticuerpos contra canales de calcio dependientes de voltaje tipo P/Q (anti-VGCC), asociado en 50–60 % a cáncer pulmonar de células pequeñas. A diferencia de la miastenia gravis (debilidad ocular/bulbar predominante que empeora con el esfuerzo), LEMS produce debilidad proximal de cintura pélvica, hiporreflexia o arreflexia que mejora transitoriamente tras ejercicio breve (facilitación postejercicio) y disautonomía prominente (xerostomía, estreñimiento, disfunción eréctil).",
                            "El estudio electrofisiológico confirma LEMS al demostrar potenciales de acción muscular compuestos (CMAP) basales reducidos que incrementan >60–100 % tras ejercicio máximo breve o estimulación nerviosa repetitiva de alta frecuencia (20–50 Hz). Además de buscar y tratar el CPCP (mediante puntaje DELTA-P y TC/PET-TC), el tratamiento sintomático de elección es amifampridina (3,4-diaminopiridina), que bloquea canales de potasio presinápticos y prolonga la liberación de acetilcolina.",
                            "La degeneración cerebelosa rápidamente progresiva incapacita al paciente en semanas a pocos meses con ataxia troncal/apendicular grave, disartria escandida y nistagmo vertical inferior, inicialmente con RM cerebral normal (desarrollando atrofia cerebelosa tardía). Se vincula clásicamente con anti-Yo en mujeres con cáncer de ovario o mama, anti-Tr/DNER en linfoma de Hodgkin y anti-Hu o anti-VGCC en CPCP.",
                            "La neuronopatía sensitiva subaguda (ganglionopatía de raíces dorsales) cursa con parestesias dolorosas asimétricas, pérdida severa de sensibilidad propioceptiva y ataxia sensitiva incapacitante con fuerza relativamente preservada; su asociación con anti-Hu y CPCP supera el 80 %. Debido al daño citotóxico mediado por células T en anti-Yo y anti-Hu, el pronóstico depende sobre todo del diagnóstico y tratamiento oncológico más precoz posible para estabilizar la progresión.",
                        ],
                    },
                    {
                        "titulo": "4. Síndromes paraneoplásicos endocrinos: SIADH y Cushing ectópico",
                        "rotulos": [
                            "SIADH paraneoplásico: criterios y corrección segura",
                            "Cushing por ACTH ectópica: fenotipo fulminante vs indolente",
                            "Localización diagnóstica y cateterismo de senos petrosos",
                            "Bloqueo rápido de esteroidogénesis y profilaxis obligatoria",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-paraneoplasicos",
                            "Diferenciación fisiopatológica y manejo urgente de los síndromes endocrinos paraneoplásicos: SIADH, Cushing ectópico, PTHrP e hipoglucemia por IGF-2.",
                        ),
                        "puntos": [
                            "El SIADH es el trastorno endocrino paraneoplásico más común (~70 % por CPCP). Cumple criterios de Bartter-Schwartz: hiponatremia hipotónica (<275 mOsm/kg) con euvolemia clínica, osmolalidad urinaria >100 mOsm/kg, sodio urinario >30–40 mEq/L, ácido úrico bajo y exclusión de hipotiroidismo e insuficiencia suprarrenal.",
                            "El manejo combina tratamiento tumoral, restricción hídrica, solutos orales (urea o sal más furosemida) o tolvaptán, reservando bolos de NaCl 3 % para síntomas neurológicos graves. Es obligatorio limitar el ascenso de sodio a <=6–8 mEq/L en 24 h (<=4–6 mEq/L si hay malnutrición, alcoholismo o hipokalemia) para prevenir desmielinización osmótica.",
                            "El Cushing por ACTH ectópica (10–15 % de los Cushing) tiene dos caras: los tumores agresivos (CPCP, carcinoma medular tiroideo) causan un cuadro fulminante de hipokalemia profunda, alcalosis metabólica, hiperglucemia, hipertensión, miopatía e hiperpigmentación SIN hábito cushingoide clásico; los carcinoides bronquiales o tímicos cursan indolentemente imitando enfermedad de Cushing hipofisaria.",
                            "El diagnóstico demuestra ACTH muy elevada sin supresión con 8 mg de dexametasona y ausencia de gradiente central-periférico en cateterismo de senos petrosos inferiores cuando la RM hipofisaria es negativa (<6 mm). Se inicia control bioquímico inmediato (metirapona, osilodrostat, ketoconazol o etomidato en UCI), potasio, profilaxis de PJP con TMP-SMX y tromboprofilaxis.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón fumador de 62 años ingresa por debilidad proximal severa de 4 semanas, psicosis aguda, TA 176/104 mmHg, glucosa 340 mg/dL, potasio 2.3 mEq/L, bicarbonato 34 mEq/L, cortisol libre urinario 12 veces lo normal y ACTH de 290 pg/mL. La TC torácica revela una masa hiliar izquierda. ¿Por qué no tiene obesidad central ni estrías y qué medidas urgentes salvan su vida?",
                            "respuesta": "Se trata de síndrome de Cushing ectópico fulminante probablemente por CPCP: la progresión ultrarrápida impide desarrollar el hábito cushingoide crónico, predominando el efecto mineralocorticoide del exceso masivo de cortisol (saturación de 11-beta-HSD2 renal -> hipokalemia y alcalosis). Salvan la vida el bloqueo inmediato de esteroidogénesis (osilodrostat/metirapona/ketoconazol), reposición intensiva de potasio/espironolactona, profilaxis de PJP y tromboprofilaxis mientras se confirma biopsia.",
                        },
                    },
                    {
                        "titulo": "5. Hipercalcemia humoral, hipoglucemia por IGF-2 y osteomalacia oncogénica",
                        "rotulos": [
                            "Hipercalcemia humoral mediada por PTHrP y calcitriol",
                            "Manejo agudo escalonado de la crisis hipercalcémica",
                            "Hipoglucemia no mediada por células beta (NICTH / IGF-2)",
                            "Osteomalacia inducida por tumor mediada por FGF-23",
                        ],
                        "puntos": [
                            "La hipercalcemia humoral maligna explica alrededor de 80 % de las hipercalcemias asociadas a cáncer y se debe a secreción tumoral de péptido relacionado con la hormona paratiroidea (PTHrP), clásicamente en carcinomas epidermoides (pulmón, cabeza/cuello, esófago, cérvix) y carcinoma renal o urotelial. Su perfil bioquímico muestra calcio corregido/ionizado alto, PTH intacta suprimida (<20 pg/mL), fósforo bajo y PTHrP elevada; por el contrario, en linfomas (Hodgkin y no Hodgkin) la hipercalcemia suele mediarse por producción extrarrenal de 1,25-dihidroxivitamina D (calcitriol), que responde de manera espectacular a glucocorticoides.",
                            "La hipercalcemia grave (>14 mg/dL o sintomática) es una urgencia médica que exige expansión rápida de volumen con solución salina isotónica (200–300 mL/h según estado cardiovascular para restaurar TFG y calciuresis), bifosfonatos intravenosos (ácido zoledrónico 4 mg IV, efecto máximo a 48–72 horas) o denosumab (preferible en insuficiencia renal grave o refractariedad) y calcitonina subcutánea/IM como puente inmediato durante las primeras 48 horas por su inicio rápido (4–6 h) y taquifilaxia subsecuente.",
                            "La hipoglucemia por tumor no derivado de células de los islotes (NICTH) ocurre en tumores mesenquimales voluminosos (tumor fibroso solitario pleural o retroperitoneal, sarcomas, hepatocarcinoma) que secretan 'big' IGF-2 incompletamente procesada, la cual activa receptores de insulina. Durante la hipoglucemia documentada (tríada de Whipple) se observa supresión profunda de insulina, péptido C, proinsulina y beta-hidroxibutirato, junto con IGF-1 baja y una relación IGF-2/IGF-1 superior a 10; responde a resección tumoral o glucocorticoides (prednisona) cuando es irresecable.",
                            "La osteomalacia inducida por tumor (TIO) es un síndrome paraneoplásico raro pero curable provocado por pequeños tumores mesenquimales fosfatúricos benignos que secretan factor de crecimiento fibroblástico 23 (FGF-23). Provoca hipofosfatemia renal severa (baja reabsorción tubular de fosfato), 1,25-(OH)2D inapropiadamente baja, dolor óseo incapacitante y fracturas de insuficiencia; la localización exige imagen funcional con receptores de somatostatina (PET-TC 68Ga-DOTATATE) y la resección completa cura el síndrome (con burosumab anti-FGF-23 para casos no localizados o irresecables).",
                        ],
                    },
                    {
                        "titulo": "6. Síndromes paraneoplásicos dermatológicos: dermatomiositis y marcadores cutáneos",
                        "rotulos": [
                            "Dermatomiositis del adulto y estratificación IMACS 2023",
                            "Acantosis nigricans maligna, palmas en tripa y Leser-Trélat",
                            "Eritema gyratum repens y eritema necrolítico migratorio",
                            "Síndrome de Sweet y pénfigo paraneoplásico",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b3-paraneoplasicos-encefalitis",
                            "Correlación entre marcadores dermatológicos paraneoplásicos de alto riesgo, autoanticuerpos de miositis y protocolos de tamizaje oncológico dirigido.",
                        ),
                        "puntos": [
                            "La dermatomiositis del adulto (pápulas de Gottron, eritema en heliotropo, signo del chal/V y debilidad proximal) se asocia a cáncer en 15–30 % dentro de los 3 años circundantes. Las guías IMACS 2023 definen riesgo oncológico ALTO con >=2 factores: edad >40 años, anti-TIF1-gamma o anti-NXP2, disfagia, necrosis cutánea o enfermedad refractaria, indicando tamizaje intensivo (TC/PET-TC, endoscopia, mamografía y ginecológico) anual por 3 años.",
                            "La acantosis nigricans maligna surge súbitamente en mayores de 40 años no obesos con afectación extensa de pliegues y mucosas, acompañada frecuentemente de 'palmas en tripa' (hiperqueratosis palmar aterciopelada) y signo de Leser-Trélat (brote súbito de queratosis seborreicas). Más de 60 % se vincula con adenocarcinoma gástrico u otro cáncer abdominal, exigiendo endoscopia alta y TC inmediatas.",
                            "El eritema gyratum repens —bandas eritematosas serpiginosas concéntricas en 'veta de madera' que migran hasta 1 cm/día— supera 80 % de asociación oncológica (pulmón, esófago, mama). El eritema necrolítico migratorio (placas eritematoerosivas periorificiales con glositis, diabetes y pérdida ponderal) señala un glucagonoma pancreático.",
                            "El síndrome de Sweet (dermatosis neutrofílica febril aguda con placas eritematovioláceas dolorosas y neutrofilia) se asocia en ~20 % a neoplasias hematológicas (especialmente LMA y SMD), mientras que el pénfigo paraneoplásico (estomatitis erosiva intratable con anti-plaquinas) obliga a buscar linfoma no Hodgkin, LLC o enfermedad de Castleman.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía de correlación tumor-marcador en síndromes paraneoplásicos",
                    "columnas": ["Síndrome paraneoplásico", "Anticuerpo / Mediador clave", "Neoplasia más asociada", "Intervención prioritaria"],
                    "filas": [
                        ["Encefalitis anti-NMDAR", "Anti-NMDAR (superficie IgG)", "Teratoma ovárico (mujeres jóvenes)", "Metilprednisolona + IGIV/PEX + resección tumoral"],
                        ["Encefalitis anti-LGI1", "Anti-LGI1 (crisis faciobraquiales + SIADH)", "Baja (<10–15 %, timoma ocasional)", "Inmunoterapia temprana (esteroides + IGIV/rituximab)"],
                        ["LEMS", "Anti-VGCC tipo P/Q", "Cáncer pulmonar de células pequeñas (50–60 %)", "Amifampridina (3,4-DAP) + búsqueda/tratamiento CPCP"],
                        ["Degeneración cerebelosa / Neuronopatía", "Anti-Yo / Anti-Hu (intracelulares T)", "Ovario/mama (Yo); CPCP (Hu)", "Tamizaje PET-TC + tratamiento tumoral urgente"],
                        ["SIADH / Cushing ectópico", "ADH ectópica / ACTH ectópica", "CPCP y tumores carcinoides bronquiales", "Restricción/tolvaptán (SIADH); metirapona/osilodrostat + TMP-SMX (Cushing)"],
                        ["Dermatomiositis / Acantosis maligna", "Anti-TIF1-gamma, anti-NXP2 / TGF-alfa", "Pulmón, ovario, GI (DM); gástrico (acantosis)", "Tamizaje IMACS 2023; endoscopia alta + TC abdominal"],
                    ],
                },
                "banderas_rojas": [
                    "Retrasar la inmunoterapia de primera línea en una encefalitis autoinmune probable mientras se espera durante 2 a 4 semanas el reporte del panel de anticuerpos neuronales.",
                    "Dar por descartado un tumor oculto tras una TC o PET-TC inicial normal en un paciente con anticuerpos de alto riesgo (anti-Hu, anti-Yo, anti-Ma2, anti-VGCC) sin programar vigilancia seriada cada 4–6 meses durante 2 años.",
                    "Corregir el sodio sérico a >8 mEq/L en 24 horas en un paciente desnutrido con SIADH paraneoplásico, precipitando síndrome de desmielinización osmótica.",
                    "Omitir la profilaxis contra Pneumocystis jirovecii (TMP-SMX) y la tromboprofilaxis en un paciente con síndrome de Cushing ectópico grave con cortisol masivamente elevado.",
                    "Atribuir una acantosis nigricans de aparición brusca con 'palmas en tripa' en un adulto mayor delgado a resistencia a la insulina sin realizar endoscopia digestiva alta y TC.",
                ],
                "perlas": [
                    "Los anticuerpos contra superficie neuronal (NMDAR, LGI1, GABABR) responden de forma excelente a inmunoterapia, mientras los intracelulares (Hu, Yo, Ma2) causan daño irreversible por células T y dependen sobre todo de tratar el cáncer.",
                    "En LEMS la fuerza y los reflejos mejoran tras contracción breve (facilitación postejercicio) y hay disautonomía marcada, rasgos que lo distinguen de la miastenia gravis.",
                    "Un paciente fumador con hipokalemia profunda, alcalosis metabólica, hiperglucemia y debilidad aguda sin hábito cushingoide clásico tiene Cushing ectópico por CPCP hasta demostrar lo contrario.",
                    "En hipoglucemia severa con insulina, péptido C y cuerpos cetónicos suprimidos frente a una masa pleural o retroperitoneal, calcula la relación IGF-2/IGF-1 (>10 confirma NICTH).",
                    "La presencia de anti-TIF1-gamma o anti-NXP2 en un adulto >40 años con dermatomiositis es una bandera roja de alto riesgo oncológico que exige tamizaje estructurado conforme a IMACS 2023.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al tercer tema del Bloque 3 de R3: los síndromes paraneoplásicos neurológicos, endocrinos y dermatológicos. Aprenderás a leer estas pistas clínicas a distancia que, reconocidas a tiempo, revelan neoplasias ocultas meses antes de que den síntomas locales.",
                "puentes": [
                    "Iniciemos dominando los criterios PNS-Care 2021 y la diferencia crucial entre anticuerpos contra antígenos intracelulares y los dirigidos contra la superficie neuronal.",
                    "Abordemos ahora la encefalitis autoinmune y paraneoplásica, sus fenotipos estrella anti-NMDAR y anti-LGI1 y la regla de oro de tratar sin esperar los anticuerpos.",
                    "Revisemos después el síndrome miasténico de Lambert-Eaton, la degeneración cerebelosa rápidamente progresiva y la neuronopatía sensitiva subaguda.",
                    "Pasemos al terreno endocrino con los dos grandes clásicos del cáncer pulmonar de células pequeñas: el SIADH y el síndrome de Cushing ectópico fulminante.",
                    "Analicemos luego tres urgencias metabólicas paraneoplásicas de alto nivel: hipercalcemia humoral por PTHrP, hipoglucemia por IGF-2 y osteomalacia por FGF-23.",
                    "Cerremos con la piel como ventana al cáncer oculto: dermatomiositis bajo la guía IMACS 2023, acantosis nigricans maligna, palmas en tripa y eritema gyratum repens.",
                ],
                "cierre": "Cuando una encefalitis subaguda, una hipokalemia grave con ACTH alta o una dermatomiositis anti-TIF1-gamma lleguen a tu guardia, actúa en dos frentes paralelos: estabiliza el síndrome hoy y busca el tumor oculto con rigor sostenido.",
            },
            "guias": [
                {"nombre": "Graus F et al. — Updated Diagnostic Criteria for Paraneoplastic Neurologic Syndromes (PNS-Care Panel, Neurol Neuroimmunol Neuroinflamm)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34006622/"},
                {"nombre": "Graus F et al. — A Clinical Approach to Diagnosis of Autoimmune Encephalitis (Lancet Neurol)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/26906964/"},
                {"nombre": "Oldroyd AGS et al. — International Guideline for Idiopathic Inflammatory Myopathy-Associated Cancer Screening (IMACS, Nat Rev Rheumatol)", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37945796/"},
                {"nombre": "Fleseriu M et al. — Consensus on Diagnosis and Management of Cushing's Disease and Ectopic ACTH Syndrome (Lancet Diabetes Endocrinol)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34687601/"},
            ],
            "tarjetas": [
                card("Según los criterios PNS-Care 2021, ¿qué diferencia el pronóstico y respuesta a inmunoterapia entre anticuerpos onconeuronales intracelulares y de superficie neuronal?", "Intracelulares (Hu, Yo, Ma2): >70–90 % cáncer, daño neuronal irreversible por células T CD8+ y pobre respuesta a inmunoterapia. Superficie (NMDAR, LGI1, GABABR): IgG patogénica reversible y excelente respuesta a inmunoterapia."),
                card("¿Durante cuánto tiempo y con qué frecuencia debe repetirse el tamizaje oncológico si la TC y el PET-TC iniciales son negativos en un síndrome neurológico de alto riesgo?", "Cada 4 a 6 meses durante al menos 2 años, ya que el síndrome paraneoplásico frecuentemente precede a la detección radiológica del tumor primario."),
                card("¿Cuál es la conducta terapéutica inmediata cuando se cumplen criterios de Graus para encefalitis autoinmune posible y se descarta infección por VHS-1?", "Iniciar inmunoterapia de primera línea SIN esperar el reporte de anticuerpos: metilprednisolona 1 g IV/d × 5 d más IGIV (2 g/kg) o plasmaféresis; si falla en 2 semanas, escalar a rituximab o ciclofosfamida."),
                card("¿Qué tríada clínica orienta a encefalitis anti-NMDAR en una mujer joven y qué tumor debe buscarse de inmediato?", "Psicosis/alteración conductual subaguda, discinesias orofaciales/catatonia e inestabilidad autonómica con hipoventilación; buscar teratoma ovárico con RM/ultrasonido pélvico."),
                card("¿Qué manifestación motora altamente específica y qué trastorno electrolítico distinguen a la encefalitis autoinmune anti-LGI1?", "Crisis distónicas faciobraquiales muy breves y frecuentes que preceden al deterioro amnésico, acompañadas de hiponatremia por SIADH."),
                card("¿Cómo se distingue clínica y electrofisiológicamente el síndrome de Lambert-Eaton (LEMS) de la miastenia gravis?", "LEMS (anti-VGCC P/Q, 50–60 % CPCP): debilidad proximal pélvica, arreflexia con facilitación postejercicio, disautonomía (xerostomía) e incremento >60–100 % en estimulación repetitiva de alta frecuencia; se trata con amifampridina."),
                card("¿Por qué el síndrome de Cushing ectópico por cáncer pulmonar de células pequeñas suele carecer de obesidad central y estrías violáceas?", "Por su instauración fulminante en semanas: domina la sobrecarga mineralocorticoide del exceso masivo de cortisol (hipokalemia profunda, alcalosis metabólica, hiperglucemia, miopatía e hipertensión) antes de cambios fenotípicos crónicos."),
                card("¿Qué dos profilaxis médicas son obligatorias junto al bloqueo de esteroidogénesis en un síndrome de Cushing ectópico grave?", "Profilaxis contra Pneumocystis jirovecii con TMP-SMX (inmunosupresión severa por hipercortisolismo extremo) y tromboprofilaxis farmacológica por estado protrombótico elevado."),
                card("¿Cómo se diferencia bioquímicamente la hipercalcemia humoral por PTHrP de la hipercalcemia mediada por calcitriol en linfomas?", "Ambas cursan con PTH intacta suprimida (<20 pg/mL), pero en PTHrP el fósforo está bajo y la 1,25-(OH)2D baja/normal; en linfoma la 1,25-(OH)2D está elevada con fósforo normal-alto y responde espectacularmente a esteroides."),
                card("¿Cuál es el perfil hormonal diagnóstico de la hipoglucemia no mediada por células beta (NICTH) asociada a tumores fibrosos solitarios?", "Glucosa baja con insulina, péptido C, proinsulina y beta-hidroxibutirato suprimidos, IGF-1 baja y relación IGF-2/IGF-1 superior a 10."),
                card("Según las guías IMACS 2023, ¿qué factores ubican a un adulto con dermatomiositis en riesgo oncológico ALTO?", "Al menos dos de los siguientes: edad >40 años, positividad de anti-TIF1-gamma o anti-NXP2, disfagia, necrosis cutánea o enfermedad refractaria, exigiendo tamizaje oncológico intensivo anual durante 3 años."),
                card("¿Qué neoplasia visceral se asocia con mayor frecuencia a la tríada cutánea de acantosis nigricans maligna, palmas en tripa (tripe palms) y signo de Leser-Trélat?", "Adenocarcinoma gástrico (y otros carcinomas intraabdominales), por lo que exige endoscopia digestiva alta y TC abdominal inmediatas."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 24 años ingresa por dos semanas de insomnio, paranoia aguda, crisis convulsivas focales, movimientos repetitivos de chupeteo orofacial, taquicardia alternante con bradicardia e hipoventilación que requiere UCI. El LCR tiene 28 linfocitos/mcL y PCR negativa para VHS-1 y enterovirus. ¿Cuál es la conducta inmediata más adecuada?",
                    [
                        "Iniciar de inmediato metilprednisolona 1 g IV/día por 5 días más IGIV (o plasmaféresis) sin esperar el resultado de anti-NMDAR y realizar imagen pélvica dirigida para descartar teratoma ovárico",
                        "Mantener únicamente antipsicóticos típicos y aguardar 3 semanas el reporte definitivo del panel de anticuerpos",
                        "Administrar únicamente levetiracetam y dar alta a consulta externa de psiquiatría",
                        "Realizar biopsia cerebral estereotáxica antes de considerar cualquier esteroide",
                    ],
                    0,
                    "Cumple criterios de Graus para encefalitis autoinmune anti-NMDAR probable; el inicio precoz de inmunoterapia de primera línea y resección del teratoma ovárico determina el pronóstico neurológico.",
                ),
                preg(
                    "Un varón de 64 años con tabaquismo intenso presenta durante 8 semanas ataxia progresiva severa con parestesias asimétricas en brazos y piernas, pérdida de propiocepción con fuerza distal conservada y amnesia episódica. El panel paraneoplásico reporta anticuerpos anti-Hu (ANNA-1) positivos, pero la TC torácica simple resulta normal. ¿Qué conducta recomienda el consenso PNS-Care 2021?",
                    [
                        "Descartar neoplasia de forma definitiva por la TC normal y dar de alta",
                        "Solicitar 18F-FDG PET-TC corporal total para localizar un probable CPCP oculto y, si resulta negativo, repetir tamizaje cada 4–6 meses durante al menos 2 años",
                        "Atribuir los anti-Hu a un falso positivo benigno en fumadores",
                        "Limitarse a administrar piridostigmina oral sin más estudios",
                    ],
                    1,
                    "Anti-Hu es un anticuerpo de alto riesgo (>85 % asociado a CPCP); una TC inicial negativa obliga a realizar PET-TC y vigilancia seriada cada 4–6 meses por 2 años.",
                ),
                preg(
                    "Un varón de 67 años refiere dificultad progresiva para levantarse de la silla, boca muy seca y estreñimiento. A la exploración tiene debilidad proximal en muslos y arreflexia rotuliana que mejora transitoriamente tras pedirle contraer el cuádriceps durante 15 segundos. ¿Qué hallazgo electrofisiológico y qué fármaco sintomático corresponden?",
                    [
                        "Decremento >15 % a 3 Hz y tratamiento exclusivo con metotrexato",
                        "Velocidad de conducción abolida por desmielinización y tratamiento con pregabalina",
                        "Incremento >60–100 % en amplitud del CMAP tras ejercicio breve o estimulación de alta frecuencia (LEMS anti-VGCC) y tratamiento sintomático con amifampridina (3,4-DAP)",
                        "Actividad denervatoria generalizada en miotomas y tratamiento con riluzol",
                    ],
                    2,
                    "La tríada de debilidad proximal, disautonomía y facilitación postejercicio es clásica de LEMS; la amifampridina es el tratamiento sintomático de primera línea junto a la búsqueda de CPCP.",
                ),
                preg(
                    "Una mujer de 59 años con cáncer pulmonar de células pequeñas recién diagnosticado acude por somnolencia leve, euvolemia clínica, sodio sérico de 119 mEq/L, osmolalidad plasmática 252 mOsm/kg, osmolalidad urinaria 510 mOsm/kg, sodio urinario 64 mEq/L, TSH y cortisol matutino normales. ¿Cuál es la regla de seguridad más crítica durante la corrección de este SIADH?",
                    [
                        "Corregir el sodio a 135 mEq/L en las primeras 12 horas con solución salina hipertónica continua",
                        "Administrar solución salina isotónica al 0.9 % en infusión rápida de 3 litros/día",
                        "Indicar restricción de sodio dietético sin limitar líquidos",
                        "Limitar estrictamente el incremento del sodio sérico a <=6–8 mEq/L en 24 horas (<=4–6 mEq/L si existe desnutrición o hipokalemia) para evitar síndrome de desmielinización osmótica",
                    ],
                    3,
                    "En hiponatremia crónica por SIADH paraneoplásico la solución isotónica puede empeorar la hiponatremia (fenómeno de desalación) y sobrecorregir >8 mEq/L/24 h precipita mielinólisis pontina.",
                ),
                preg(
                    "Un varón de 57 años con sospecha de carcinoma pulmonar neuroendocrino ingresa con TA 184/106 mmHg, potasio 2.1 mEq/L, bicarbonato 36 mEq/L, glucosa 380 mg/dL, cortisol sérico matutino de 68 mcg/dL y ACTH de 340 pg/mL sin supresión con 8 mg de dexametasona. ¿Qué paquete terapéutico inmediato reduce su mortalidad hospitalaria?",
                    [
                        "Bloqueo rápido de esteroidogénesis (osilodrostat, metirapona o ketoconazol), reposición intensiva de potasio + espironolactona, profilaxis de PJP con TMP-SMX y tromboprofilaxis",
                        "Esperar 4 semanas la programación de hipofisectomía transesfenoidal antes de dar fármacos",
                        "Administrar pulsos de hidrocortisona intravenosa por sospecha de crisis suprarrenal",
                        "Iniciar únicamente dieta hiposódica y enalapril ambulatorio",
                    ],
                    0,
                    "El Cushing ectópico fulminante conlleva altísima letalidad inmediata por infecciones oportunistas (PJP), tromboembolia y arritmias hipokalémicas; exige control bioquímico rápido y profilaxis.",
                ),
                preg(
                    "Un paciente de 63 años con masa retroperitoneal fibrosa solitaria de 14 cm ingresa por crisis recurrentes de confusión matutina con glucemia venosa de 34 mg/dL que revierten con dextrosa IV. Las muestras tomadas durante la hipoglucemia muestran insulina <1 mcU/mL, péptido C <0.1 ng/mL, beta-hidroxibutirato <0.2 mmol/L e IGF-1 baja. ¿Cuál es el mecanismo diagnóstico más probable?",
                    [
                        "Insulinoma pancreático ectópico productor de proinsulina",
                        "Hipoglucemia paraneoplásica no mediada por células beta (NICTH) por secreción tumoral de 'big' IGF-2 (relación IGF-2/IGF-1 >10)",
                        "Insuficiencia suprarrenal primaria aislada por metástasis bilateral",
                        "Consumo subrepticio de sulfonilureas de acción prolongada",
                    ],
                    1,
                    "Hipoglucemia hipoinsulinémica con supresión de péptido C y cuerpos cetónicos (efecto insulínico-like) asociada a tumor mesenquimal grande es la firma diagnóstica de NICTH por 'big' IGF-2.",
                ),
                preg(
                    "Una mujer de 54 años presenta debilidad proximal simétrica de 3 meses, eritema en heliotropo, pápulas de Gottron, disfagia orofaríngea progresiva, CPK de 4,200 U/L y anticuerpo anti-TIF1-gamma positivo. Según la guía IMACS 2023, ¿cuál es su estratificación y conducta oncológica?",
                    [
                        "Riesgo oncológico bajo; no requiere estudios adicionales de cáncer",
                        "Riesgo intermedio; basta una radiografía simple de tórax única al diagnóstico",
                        "Riesgo oncológico ALTO (>40 años, anti-TIF1-gamma y disfagia); requiere tamizaje oncológico intensivo inicial (TC contrastada/PET-TC, mamografía, endoscopia/ginecológico) y seguimiento anual durante 3 años",
                        "Descarta malignidad porque anti-TIF1-gamma es protector contra cáncer",
                    ],
                    2,
                    "Edad >40 años, disfagia y anti-TIF1-gamma son marcadores mayores de alto riesgo de malignidad en dermatomiositis según IMACS 2023 y obligan a tamizaje exhaustivo sostenido.",
                ),
                preg(
                    "Un varón de 68 años con IMC de 21 kg/m2 acude por aparición rápida en 3 meses de placas aterciopeladas hiperpigmentadas en cuello, axilas y labios, hiperqueratosis rugosa aterciopelada en palmas ('palmas en tripa') y brote súbito de decenas de queratosis seborreicas pruriginosas en espalda. ¿Qué estudio diagnóstico es prioritario?",
                    [
                        "Curva de tolerancia a la glucosa únicamente para descartar diabetes tipo 2",
                        "Biopsia cutánea y crema de urea al 10 % sin estudios sistémicos",
                        "Prueba de parches epicutáneos para dermatitis alérgica de contacto",
                        "Endoscopia digestiva alta y TC toracoabdominopélvica contrastada para descartar adenocarcinoma gástrico u otra neoplasia visceral oculta",
                    ],
                    3,
                    "La tríada de acantosis nigricans maligna de progresión rápida, palmas en tripa y signo de Leser-Trélat en un adulto mayor delgado apunta poderosamente a adenocarcinoma gástrico.",
                ),
            ],
            "caso": {
                "titulo": "Piso de Medicina Interna R3: psicosis, hiponatremia y una pista oculta en el tórax",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 65 años, fumador de 45 paquetes-año, ingresa por 4 semanas de confusión subaguda, fallas marcadas de memoria reciente, dos crisis tónico-clónicas generalizadas y sodio sérico de 121 mEq/L (euvolémico, osmolalidad urinaria 480 mOsm/kg, sodio urinario 58 mEq/L). La RM cerebral muestra hiperintensidad bilateral en lóbulos temporales mediales en FLAIR y el LCR tiene 18 linfocitos/mcL con glucosa normal y PCR negativa para VHS-1/VHS-2. ¿Cuál es tu decisión terapéutica inmediata?",
                        "opciones": [
                            {"t": "Solicitar panel de anticuerpos de encefalitis autoinmune/paraneoplásica en suero y LCR, e iniciar DE INMEDIATO metilprednisolona 1 g IV/día × 5 d más IGIV (o plasmaféresis) sin esperar el resultado, junto a restricción hídrica cuidadosa", "ok": True, "ir": "n2", "fb": "Manejo excelente conforme a Graus 2016: tras descartar infección por VHS-1, la inmunoterapia temprana mejora el pronóstico neurológico sin aguardar semanas por los anticuerpos."},
                            {"t": "Esperar 3 semanas el reporte del panel de anticuerpos antes de administrar cualquier inmunosupresor para no sesgar el diagnóstico", "ok": False, "ir": "n1", "fb": "Error grave: demorar la inmunoterapia en encefalitis límbica permite inflamación sostenida y secuelas amnésicas irreversibles."},
                            {"t": "Administrar solución salina hipertónica al 3 % buscando normalizar el sodio a 136 mEq/L en las próximas 12 horas", "ok": False, "ir": "n1", "fb": "Peligroso: una sobrecorrección >8 mEq/L en 24 horas en hiponatremia crónica desencadena síndrome de desmielinización osmótica."},
                        ],
                    },
                    "n2": {
                        "texto": "A los 10 días mejora parcialmente la orientación, pero el laboratorio reporta anticuerpos anti-GABABR positivos en suero y LCR (con anti-Hu negativo). La TC de tórax inicial con contraste reportó únicamente enfisema centrolobulillar y un ganglio paratraqueal subcentimétrico inespecífico. ¿Cuál es el siguiente paso obligatorio según los criterios PNS-Care 2021?",
                        "opciones": [
                            {"t": "Dar por descartado un origen paraneoplásico gracias a la TC negativa y suspender la búsqueda tumoral", "ok": False, "ir": "n2", "fb": "Incorrecto: los anticuerpos anti-GABABR se asocian en ~50 % a cáncer pulmonar de células pequeñas, que frecuentemente pasa inadvertido en una TC inicial."},
                            {"t": "Solicitar 18F-FDG PET-TC corporal total para buscar un tumor oculto (especialmente CPCP) y, si resulta negativo, programar vigilancia seriada cada 4–6 meses durante al menos 2 años", "ok": True, "ir": "n3", "fb": "Conducta impecable según PNS-Care 2021: el PET-TC aumenta sustancialmente la detección de tumores pequeños ocultos y la vigilancia por 2 años cierra la brecha temporal."},
                            {"t": "Cambiar el diagnóstico a enfermedad de Alzheimer rápidamente progresiva", "ok": False, "ir": "n2", "fb": "La presencia de hiperintensidad temporal medial, pleocitosis en LCR y anti-GABABR positivos descarta Alzheimer."},
                        ],
                    },
                    "n3": {
                        "texto": "El 18F-FDG PET-TC identifica una lesión hipermetabólica hiliar izquierda oculta cuya biopsia por EBUS confirma cáncer pulmonar de células pequeñas en etapa limitada. Además, dos semanas después desarrolla hipokalemia severa de 2.4 mEq/L, alcalosis metabólica, hiperglucemia de 330 mg/dL y ACTH de 260 pg/mL sin supresión. ¿Cómo integras el manejo multidisciplinario?",
                        "opciones": [
                            {"t": "Coordinar quimiorradioterapia oncológica precoz (clave para controlar ambos síndromes paraneoplásicos), iniciar bloqueo rápido de esteroidogénesis (metirapona/osilodrostat), reponer potasio con espironolactona y añadir profilaxis de PJP y tromboprofilaxis", "ok": True, "ir": "fin", "fb": "Integración R3 magistral: el tratamiento oncológico definitivo ataca la raíz del problema mientras el control bioquímico del Cushing ectópico y sus profilaxis evitan complicaciones letales."},
                            {"t": "Posponer toda quimioterapia hasta que el paciente cumpla 6 meses de esteroides por la encefalitis", "ok": False, "ir": "n3", "fb": "En síndromes paraneoplásicos con CPCP confirmado, retrasar el tratamiento antitumoral empeora tanto el pronóstico oncológico como el neurológico y endocrino."},
                            {"t": "Tratar la hipokalemia únicamente con potasio oral y evitar anticoagulación o profilaxis infecciosa", "ok": False, "ir": "n3", "fb": "El Cushing ectópico severo requiere inhibición enzimática de cortisol, profilaxis contra PJP y tromboprofilaxis para evitar sepsis fatal o TEP."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso paraneoplásico resuelto con excelencia. Aplicaste criterios de Graus sin demorar inmunoterapia, utilizaste el PET-TC guiado por PNS-Care 2021 para detectar un CPCP en etapa limitada y manejaste de forma integral un Cushing ectópico sobreagregado.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 4: Enfermedades pulmonares y vasculares raras
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b3-pulmonares-vasculares-raras",
            "numero": 4,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Enfermedades pulmonares y vasculares raras",
            "subtitulo": "Linfangioleiomiomatosis, proteinosis alveolar, hemorragia alveolar difusa y síndrome riñón-pulmón",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmos de diagnóstico y terapia dirigida en linfangioleiomiomatosis (VEGF-D/sirolimus), proteinosis alveolar (anti-GM-CSF/lavado pulmonar), hemorragia alveolar difusa, síndrome riñón-pulmón, HHT y PVOD",
            "preguntaInicial": "Una mujer de 34 años no fumadora ingresa con su tercer neumotórax espontáneo en dos años y una TC de alta resolución muestra múltiples quistes bilaterales de paredes finas y distribución difusa junto a un angiomiolipoma renal de 4 cm: ¿qué biomarcador sérico evita la biopsia pulmonar quirúrgica y qué fármaco inhibidor de mTOR modifica la evolución de su función pulmonar?",
            "resumen": {
                "intro": "Las enfermedades pulmonares y vasculares raras ponen a prueba el ojo tomográfico y la rapidez clínica del residente de Medicina Interna. Mientras la linfangioleiomiomatosis y la proteinosis alveolar suelen diagnosticarse tarde tras etiquetarse como asma o neumonía persistente, la hemorragia alveolar difusa y el síndrome riñón-pulmón pueden ser fatales en horas si se retrasa la inmunosupresión o la plasmaféresis. Esta lección integra algoritmos diagnósticos no invasivos y protocolos terapéuticos vigentes para estas entidades.",
                "secciones": [
                    {
                        "titulo": "1. Enfermedad pulmonar quística difusa y linfangioleiomiomatosis (LAM)",
                        "rotulos": [
                            "Diagnóstico diferencial tomográfico de quistes difusos",
                            "Biología TSC1/TSC2-mTOR y presentación clínica de LAM",
                            "Biomarcador VEGF-D >=800 pg/mL sin biopsia quirúrgica",
                            "Sirolimus (ensayo MILES) y asesoría clínica en LAM",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-pulmonares-raras",
                            "Mapa integrador de patologías pulmonares y vasculares raras: LAM, PAP autoinmune, HAD, síndrome riñón-pulmón, HHT y PVOD.",
                        ),
                        "puntos": [
                            "Ante quistes pulmonares difusos en TC de alta resolución (TCAR), la morfología y distribución acotan el diferencial: la linfangioleiomiomatosis (LAM) produce quistes redondos, uniformes, de pared fina y distribución difusa en mujeres en edad fértil; la histiocitosis de células de Langerhans pulmonar origina quistes bizarros y nódulos cavitados respetando las bases en fumadores; el síndrome de Birt-Hogg-Dubé causa quistes elípticos basales y subpleurales con fibrofoliculomas y tumores renales; y la neumonía intersticial linfocítica (Sjögren) combina quistes dispersos con vidrio despulido.",
                            "La LAM es una neoplasia destructiva de bajo grado originada por mutaciones inactivadoras en los genes TSC1 o TSC2 (ya sea esporádica o asociada al complejo de esclerosis tuberosa), lo que activa constitutivamente la vía mTOR y promueve proliferación de células musculares lisas atípicas positivas para HMB-45 y receptores de estrógeno/progesterona. Cursa con disnea progresiva (frecuentemente mal diagnosticada como asma), neumotórax espontáneos recurrentes, quilotórax y angiomiolipomas renales sangrantes.",
                            "Las guías ATS/JRS revolucionaron el diagnóstico al validar un algoritmo no invasivo: en una mujer con quistes característicos en TCAR, basta cualquiera de los siguientes criterios para confirmar LAM SIN necesidad de biopsia pulmonar quirúrgica: esclerosis tuberosa, angiomiolipoma renal, quilotórax/ascitis quilosa, linfangioleiomioma o un nivel sérico de factor de crecimiento endotelial vascular D (VEGF-D) >=800 pg/mL (especificidad cercana al 100 %).",
                            "El ensayo clínico MILES demostró que sirolimus (inhibidor de mTOR) estabiliza el descenso del VEF1, reduce los síntomas y resuelve quilotórax y linfangioleiomiomas; está indicado cuando el VEF1 es <=70 % del predicho, existe caída anual acelerada (>=90 mL/año) o derrame quiloso sintomático (niveles valle 5–15 ng/mL, con efecto supresor que se pierde al suspenderlo). Además, se prohíben anticonceptivos con estrógenos, se realiza pleurodesis temprana tras el primer neumotórax (evitando comprometer un futuro trasplante) y se orienta sobre riesgo en embarazo.",
                        ],
                    },
                    {
                        "titulo": "2. Proteinosis alveolar pulmonar (PAP): patrón empedrado y lavado pulmonar",
                        "rotulos": [
                            "Clasificación y fisiopatología anti-GM-CSF",
                            "Disociación clínico-radiológica y patrón crazy-paving",
                            "LBA lechoso PAS+ y serología anti-GM-CSF (ERS 2024)",
                            "Lavado pulmonar total, GM-CSF inhalado e infecciones",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b3-lam-had-rinon-pulmon",
                            "Claves tomográficas, broncoscópicas y terapéuticas de LAM, proteinosis alveolar pulmonar, hemorragia alveolar difusa y síndrome riñón-pulmón.",
                        ),
                        "puntos": [
                            "La proteinosis alveolar pulmonar (PAP) consiste en la acumulación intraalveolar de surfactante por falla del aclaramiento macrofágico. Más de 90 % en adultos es PAP autoinmune por anticuerpos neutralizantes anti-GM-CSF; el resto es secundaria (leucemias mieloides, SMD, silicoproteinosis) o congénita.",
                            "Sobresale una marcada disociación clínico-radiológica: pacientes (predominio masculino y tabaquismo) consultan por disnea insidiosa y tos seca pese a infiltrados bilaterales extensos. La TCAR muestra el patrón clásico en 'empedrado' (crazy-paving: vidrio despulido parcheado más engrosamiento septal interlobulillar), que debe diferenciarse de edema pulmonar, HAD y neumocistosis.",
                            "Según la guía ERS 2024, la PAP autoinmune se confirma sin biopsia quirúrgica combinando TCAR típica, anticuerpos séricos anti-GM-CSF positivos (sensibilidad y especificidad >95 %) y LBA característico: líquido lechoso que sedimenta con glóbulos acelulares PAS-positivos diastasa-resistentes y macrófagos espumosos.",
                            "El estándar de oro ante hipoxemia o limitación funcional es el lavado pulmonar total secuencial (WLL) bajo anestesia general con tubo de doble lumen (15–30 L de solución salina tibia por pulmón). En casos persistentes o moderados, GM-CSF inhalado (sargramostim/molgramostim) mejora el intercambio gaseoso; además deben vigilarse infecciones oportunistas por Nocardia, micobacterias atípicas y hongos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón fumador de 44 años consulta por 6 meses de disnea progresiva moderada con auscultación casi limpia, pero su TCAR revela patrón difuso en empedrado (crazy-paving) y su LBA obtiene líquido lechoso con sedimento PAS-positivo. ¿Qué prueba serológica confirma el subtipo más frecuente y qué patógeno oportunista debes vigilar especialmente?",
                            "respuesta": "Los anticuerpos séricos anti-GM-CSF confirman proteinosis alveolar pulmonar autoinmune (>90 % de los casos) con especificidad >95 % sin requerir biopsia quirúrgica. Por la alteración funcional de macrófagos y neutrófilos mediada por anti-GM-CSF, existe alto riesgo de infecciones oportunistas graves por Nocardia (incluyendo absceso cerebral), micobacterias no tuberculosas y hongos.",
                        },
                    },
                    {
                        "titulo": "3. Hemorragia alveolar difusa (HAD): tríada, broncoscopia y capilaritis",
                        "rotulos": [
                            "Tríada clínica y la trampa de la hemoptisis ausente",
                            "Capilaritis pulmonar frente a hemorragia blanda y DAD",
                            "Confirmación por fibrobroncoscopia y LBA secuencial",
                            "Estabilización respiratoria y descarte de infección",
                        ],
                        "puntos": [
                            "La hemorragia alveolar difusa (HAD) es una urgencia médica potencialmente mortal causada por sangrado difuso procedente de arteriolas, capilares y vénulas alveolares. Su tríada clásica consiste en hemoptisis, caída aguda de hemoglobina (>=1.5–2 g/dL) e infiltrados alveolares difusos bilaterales con hipoxemia aguda (y elevación transitoria de la DLCO >30 % por unión del monóxido de carbono a la hemoglobina intraalveolar); sin embargo, hasta un tercio de los pacientes NO presentan hemoptisis, lo que exige alto índice de sospecha ante infiltrados nuevos y anemización súbita.",
                            "Histopatológicamente la HAD se agrupa en tres patrones que guían el tratamiento: capilaritis pulmonar neutrofílica (el más frecuente y grave, característico de vasculitis asociadas a ANCA, enfermedad anti-MBG, lupus eritematoso sistémico, síndrome antifosfolípido catastrófico y crioglobulinemia), hemorragia pulmonar blanda sin inflamación vascular (coagulopatía grave, sobredosis de anticoagulantes, estenosis mitral severa, inhalación de cocaína/crack) y daño alveolar difuso (SDRA, fármacos citotóxicos, trasplante de médula ósea).",
                            "La fibrobroncoscopia flexible urgente con lavado broncoalveolar (LBA) secuencial es el método diagnóstico definitivo: confirma HAD cuando las alícuotas sucesivas instiladas en un mismo segmento bronquial retornan progresivamente más hemorrágicas (sin aclaramiento), excluyendo sangrado localizado de vía aérea superior o bronquial. A partir de las 48–72 horas del inicio del sangrado, la presencia de >20 % de macrófagos cargados de hemosiderina (siderófagos en tinción de azul de Prusia) corrobora hemorragia subaguda.",
                            "Paralelamente a la confirmación broncoscópica, la prioridad es asegurar oxigenación (evitando presiones excesivas y corrigiendo coagulopatía/trombocitopenia para mantener plaquetas >50,000/mcL e INR normal) y procesar el LBA para cultivos bacterianos, baciloscopia/PCR de tuberculosis, hongos, Pneumocystis y virus respiratorios. Nunca se debe confundir una infección necrosante grave con capilaritis pura, pero tampoco retrasar esteroides cuando el perfil es claramente inmunomediado.",
                        ],
                    },
                    {
                        "titulo": "4. Síndrome riñón-pulmón: vasculitis ANCA, enfermedad anti-MBG y lupus",
                        "rotulos": [
                            "Definición sindromática y sedimento urinario activo",
                            "Vasculitis asociadas a ANCA (MPA y GPA)",
                            "Enfermedad anti-MBG (Goodpasture) y doble positividad",
                            "Panel serológico urgente y momento de la biopsia",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-pulmonares-raras",
                            "Diagnóstico diferencial serológico e histopatológico del síndrome riñón-pulmón: vasculitis ANCA, enfermedad anti-MBG y lupus sistémico.",
                        ),
                        "puntos": [
                            "El síndrome riñón-pulmón define la coexistencia simultánea o secuencial de hemorragia alveolar difusa y glomerulonefritis rápidamente progresiva (GNRP), manifestada por elevación acelerada de creatinina, hipertensión y un sedimento urinario nefrítico activo con eritrocitos dismórficos, acantocitos y cilindros hemáticos. Constituye una emergencia de Medicina Interna en la que el pronóstico renal y vital depende de horas.",
                            "Las vasculitis asociadas a anticuerpos anticitoplasma de neutrófilos (ANCA) explican 60–70 % de los casos: poliangeítis microscópica (MPA, predominio MPO-ANCA) y granulomatosis con poliangeítis (GPA, predominio PR3-ANCA, frecuentemente con sinusitis destructiva, nódulos pulmonares cavitados o estenosis subglótica). Ambas producen glomerulonefritis crescéntica pauciinmune en inmunofluorescencia renal.",
                            "La enfermedad por anticuerpos contra la membrana basal glomerular (anti-MBG, dirigida contra el dominio NC1 de la cadena alfa-3 del colágeno tipo IV) produce depósitos lineales continuos de IgG en capilares glomerulares y alveolares, afectando con mayor gravedad el pulmón en fumadores activos. Entre 20 y 30 % de los pacientes con anti-MBG son 'doblemente positivos' (también tienen ANCA, usualmente MPO): en agudo se comportan agresivamente como enfermedad anti-MBG (exigiendo plasmaféresis urgente) y a largo plazo recaen como vasculitis ANCA (requiriendo terapia de mantenimiento).",
                            "En la primera hora debe solicitarse el panel completo urgente: PR3-ANCA y MPO-ANCA por ELISA, anticuerpos anti-MBG, ANA, anti-dsDNA, complemento C3/C4 (bajos en LES y crioglobulinemia; normales en ANCA y anti-MBG), anticuerpos antifosfolípidos y serologías virales (VHB, VHC, VIH). La biopsia renal aporta información diagnóstica y pronóstica invaluable, pero JAMÁS debe retrasar el inicio inmediato de pulsos de metilprednisolona en un paciente con HAD o GNRP progresiva.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón fumador de 52 años ingresa con hemoptisis, infiltrados alveolares bilaterales, creatinina en ascenso de 1.1 a 4.6 mg/dL en 6 días y cilindros hemáticos en orina. Su serología urgente resulta doblemente positiva para anti-MBG y MPO-ANCA. ¿Cómo modifica esta doble positividad el manejo agudo y a largo plazo?",
                            "respuesta": "Los pacientes doblemente positivos combinan ambos riesgos: en la fase aguda requieren manejo agresivo como enfermedad anti-MBG (pulsos de metilprednisolona + ciclofosfamida + plasmaféresis diaria inmediata hasta negativizar anti-MBG), y tras lograr remisión precisan terapia de mantenimiento prolongada (ej. rituximab o azatioprina) porque, a diferencia del anti-MBG puro, tienen alta tasa de recaída como vasculitis ANCA.",
                        },
                    },
                    {
                        "titulo": "5. Terapia de inducción, papel de la plasmaféresis y rescate (KDIGO 2024)",
                        "rotulos": [
                            "Pulsos de metilprednisolona y pauta reducida PEXIVAS",
                            "Rituximab, ciclofosfamida y avacopán en vasculitis ANCA",
                            "Indicaciones actuales de plasmaféresis (anti-MBG vs ANCA)",
                            "Prevención de infecciones y soporte en terapia intensiva",
                        ],
                        "puntos": [
                            "Descartada infección dominante, toda HAD por capilaritis o síndrome riñón-pulmón recibe pulsos de metilprednisolona (500–1,000 mg IV/día × 3 días) seguidos de prednisona oral en descenso rápido tipo PEXIVAS, que logra igual eficacia con menos infecciones graves.",
                            "Para inducción en vasculitis ANCA grave, KDIGO 2024 recomienda rituximab (375 mg/m2 semanal × 4 o 1 g días 1 y 15) o ciclofosfamida (preferida o combinada en enfermedad fulminante con creatinina muy alta o ventilación). Avacopán (antagonista oral del receptor C5a, ensayo ADVOCATE) ahorra glucocorticoides en pacientes con alto riesgo esteroideo.",
                            "La plasmaféresis (PEX) es OBLIGATORIA e inmediata en enfermedad anti-MBG (intercambios diarios con plasma fresco congelado si hay HAD hasta negativizar anti-MBG) y en doble positividad. En vasculitis ANCA, KDIGO 2024 recomienda considerar PEX si la creatinina supera 3.4 mg/dL (300 mcmol/L) o requiere diálisis para reducir riesgo de ERC terminal, y como rescate en HAD hipoxémica refractaria.",
                            "El soporte crítico incluye ventilación protectora con PEEP moderada, evitar anticoagulación sistémica (circuitos con citrato), profilaxis universal contra Pneumocystis jirovecii con TMP-SMX durante inducción y mantenimiento y tamizaje previo de hepatitis B antes de rituximab.",
                        ],
                    },
                    {
                        "titulo": "6. Patología vascular pulmonar rara: HHT, PVOD y microangiopatía tumoral",
                        "rotulos": [
                            "Telangiectasia hemorrágica hereditaria (HHT) y MAV pulmonares",
                            "Riesgo neurológico y embolización de MAV pulmonares",
                            "Enfermedad venooclusiva pulmonar (PVOD) y trampa terapéutica",
                            "Microangiopatía trombótica tumoral pulmonar (PTTM)",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b3-lam-had-rinon-pulmon",
                            "Comparativa de urgencias vasculares pulmonares raras: embolización de MAV en HHT, peligro de vasodilatadores en PVOD y algoritmos de HAD.",
                        ),
                        "puntos": [
                            "La telangiectasia hemorrágica hereditaria (HHT o síndrome de Rendu-Osler-Weber, autosómica dominante por mutaciones en ENG, ACVRL1 o SMAD4) se diagnostica mediante los criterios de Curaçao (epistaxis espontáneas recurrentes, telangiectasias mucocutáneas en labios/lengua/dedos, malformaciones arteriovenosas viscerales y familiar de primer grado afectado; >=3 criterios confirman el diagnóstico). Hasta 30–50 % de los pacientes portan malformaciones arteriovenosas pulmonares (MAVP).",
                            "Las MAVP crean un cortocircuito anatómico derecha-izquierda que omite el filtro capilar pulmonar, produciendo hipoxemia refractaria al oxígeno suplementario, síndrome de ortodeoxia-platipnea (mayor disnea y desaturación al incorporarse) y complicaciones neurológicas devastadoras como ictus isquémicos embólicos paradójicos y abscesos cerebrales polimicrobianos. El tamizaje inicial se realiza con ecocardiograma transtorácico con burbujas agitadas seguido de angio-TC; las MAVP con arteria nutricia >=2–3 mm requieren embolización endovascular preventiva y profilaxis antibiótica antes de procedimientos dentales.",
                            "La enfermedad venooclusiva pulmonar (PVOD) y la hemangiomatosis capilar pulmonar (causadas por mutaciones bialélicas en EIF2AK4 o exposición a agentes alquilantes/solventes orgánicos) imitan clínicamente la hipertensión arterial pulmonar idiopática precapilar, pero ofrecen tres pistas de alerta cruciales: DLCO extremadamente baja (<50 %), desaturación marcada al ejercicio y tríada tomográfica de engrosamiento septal interlobulillar, nódulos centrolobulillares en vidrio despulido y adenopatías mediastinales. Reconocerla salva la vida porque los vasodilatadores arteriales pulmonares (prostaciclinas, bosentán, sildenafil) precipitan edema pulmonar agudo fulminante; la única terapia curativa es la derivación inmediata a trasplante pulmonar.",
                            "Finalmente, la microangiopatía trombótica tumoral pulmonar (PTTM, asociada sobre todo a adenocarcinoma gástrico oculto) provoca proliferación fibrocelular intimal mediada por PDGF/VEGF en arteriolas pulmonares con cor pulmonale agudo, hipoxemia fulminante, anemia hemolítica microangiopática y angio-TC negativa para trombos macroscópicos, debiendo sospecharse ante hipertensión pulmonar catastrófica de evolución en días o semanas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Síntesis diagnóstica y terapéutica de enfermedades pulmonares y vasculares raras",
                    "columnas": ["Entidad", "Pista imagen / fisiología", "Prueba confirmatoria clave", "Intervención de primera línea"],
                    "filas": [
                        ["LAM", "Quistes finos difusos en mujer fértil + neumotórax/quilotórax", "VEGF-D sérico >=800 pg/mL (evita biopsia)", "Sirolimus si VEF1 <=70 %, caída rápida o quilotórax"],
                        ["PAP autoinmune", "Patrón en empedrado (crazy-paving) + disociación clínica", "Anticuerpos anti-GM-CSF séricos + LBA lechoso PAS+", "Lavado pulmonar total secuencial; GM-CSF inhalado"],
                        ["HAD por vasculitis ANCA", "Infiltrados difusos + caída Hb +/- hemoptisis + GNRP", "LBA hemorrágico creciente + PR3/MPO-ANCA + biopsia", "Metilprednisolona pulsos + rituximab/ciclofosfamida (+/- PEX si Cr >3.4)"],
                        ["Enfermedad anti-MBG", "HAD (fumadores) + GNRP fulminante", "Anti-MBG sérico + IF lineal IgG en biopsia renal", "Pulsos metilprednisolona + ciclofosfamida + PEX diaria obligatoria"],
                        ["HHT con MAV pulmonar", "Epistaxis, telangiectasias, hipoxemia/absceso cerebral", "Eco con burbujas agitadas + angio-TC torácica", "Embolización endovascular si arteria nutricia >=2–3 mm"],
                        ["PVOD", "HAP grave + DLCO <50 % + septos/vidrio despulido/ganglios", "TCAR + genética EIF2AK4 (EVITAR biopsia pulmonar)", "Evitar vasodilatadores pulmonares + trasplante pulmonar urgente"],
                    ],
                },
                "banderas_rojas": [
                    "Descartar hemorragia alveolar difusa únicamente por ausencia de hemoptisis cuando el paciente presenta caída aguda de hemoglobina e infiltrados alveolares bilaterales nuevos.",
                    "Retrasar los pulsos de metilprednisolona (y la plasmaféresis en sospecha de anti-MBG) esperando varios días por la biopsia renal o la serología definitiva en un síndrome riñón-pulmón.",
                    "Administrar vasodilatadores pulmonares específicos (epoprostenol, sildenafil, bosentán) en un paciente con sospecha de enfermedad venooclusiva pulmonar (PVOD), desencadenando edema pulmonar fatal.",
                    "Indicar anticonceptivos combinados con estrógenos a una paciente con linfangioleiomiomatosis o realizar biopsia quirúrgica sin medir antes VEGF-D sérico.",
                    "Omitir la búsqueda de malformaciones arteriovenosas pulmonares en un paciente con HHT que sufre un absceso cerebral polimicrobiano o un ictus criptogénico.",
                ],
                "perlas": [
                    "Un VEGF-D sérico >=800 pg/mL en una mujer con quistes pulmonares típicos en TCAR tiene especificidad cercana al 100 % para LAM y evita una biopsia pulmonar quirúrgica innecesaria.",
                    "En la proteinosis alveolar pulmonar, los anticuerpos anti-GM-CSF séricos confirman la forma autoinmune (>90 %) y explican la susceptibilidad especial a infecciones por Nocardia.",
                    "En el lavado broncoalveolar de una hemorragia alveolar difusa, el retorno progresivamente más rojo en alícuotas sucesivas confirma el sangrado distal y >20 % de siderófagos lo corrobora tras 48 horas.",
                    "Los pacientes con doble positividad ANCA y anti-MBG se tratan en agudo agresivamente como anti-MBG (con plasmaféresis obligatoria) pero requieren mantenimiento prolongado como vasculitis ANCA.",
                    "Hipertensión arterial pulmonar con DLCO desproporcionadamente baja (<50 %) y engrosamiento septal en TCAR señala PVOD: los vasodilatadores pueden matar al paciente por edema pulmonar agudo.",
                ],
            },
            "guion": {
                "entrada": "Entramos al cuarto tema del Bloque 3 de R3: Enfermedades pulmonares y vasculares raras. Hoy afinarás el diagnóstico por TCAR, biomarcadores no invasivos y broncoscopia para reconocer desde quistes en LAM y patrón en empedrado hasta el síndrome riñón-pulmón y la PVOD.",
                "puentes": [
                    "Empecemos diferenciando las enfermedades pulmonares quísticas difusas y el algoritmo no invasivo con VEGF-D y sirolimus en la linfangioleiomiomatosis.",
                    "Pasemos a la proteinosis alveolar pulmonar autoinmune, donde el patrón en empedrado, el LBA lechoso y los anticuerpos anti-GM-CSF guían el lavado pulmonar total.",
                    "Abordemos ahora la hemorragia alveolar difusa, aprendiendo a confirmarla con lavado broncoalveolar secuencial incluso cuando falta la hemoptisis.",
                    "Subamos el nivel hacia el síndrome riñón-pulmón, comparando vasculitis ANCA, enfermedad anti-MBG, doble positividad y lupus sistémico.",
                    "Consolidemos la terapéutica de inducción KDIGO 2024 y las indicaciones precisas actuales de la plasmaféresis tras los resultados de PEXIVAS.",
                    "Cerremos explorando las urgencias vasculares pulmonares raras: malformaciones arteriovenosas en HHT, enfermedad venooclusiva pulmonar y microangiopatía tumoral.",
                ],
                "cierre": "Dominar estas patologías raras tiene un impacto clínico inmediato: un VEGF-D evita una cirugía, unos pulsos precoces con plasmaféresis salvan un riñón y reconocer una PVOD evita una catástrofe terapéutica.",
            },
            "guias": [
                {"nombre": "McCormack FX et al. — Official ATS/JRS Clinical Practice Guideline: Diagnosis and Management of Lymphangioleiomyomatosis (Am J Respir Crit Care Med)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27628078/"},
                {"nombre": "McCarthy C et al. — European Respiratory Society Guidelines for the Diagnosis and Management of Pulmonary Alveolar Proteinosis (Eur Respir J)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/39174082/"},
                {"nombre": "KDIGO — KDIGO 2024 Clinical Practice Guideline for the Management of ANCA-Associated Vasculitis (Kidney Int)", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38388102/"},
                {"nombre": "Faughnan ME et al. — Second International Guidelines for the Diagnosis and Management of Hereditary Hemorrhagic Telangiectasia (Ann Intern Med)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32894695/"},
            ],
            "tarjetas": [
                card("¿Qué biomarcador sérico y qué punto de corte permiten confirmar linfangioleiomiomatosis (LAM) en una mujer con quistes típicos en TCAR sin biopsia pulmonar?", "VEGF-D sérico >=800 pg/mL (especificidad ~100 % según guías ATS/JRS), al igual que la presencia de angiomiolipoma renal, esclerosis tuberosa o quilotórax."),
                card("¿Cuáles son las indicaciones principales de iniciar sirolimus (inhibidor de mTOR) en linfangioleiomiomatosis según el ensayo MILES?", "VEF1 <=70 % del predicho, descenso anual acelerado del VEF1 (>=90 mL/año) o presencia de quilotórax/linfangioleiomiomas sintomáticos; además deben evitarse estrógenos."),
                card("¿Qué hallazgo tomográfico y qué prueba serológica no invasiva confirman la proteinosis alveolar pulmonar (PAP) autoinmune según ERS 2024?", "Patrón en empedrado (crazy-paving) en TCAR + LBA lechoso con material acelular PAS-positivo + anticuerpos séricos anti-GM-CSF (sensibilidad y especificidad >95 %)."),
                card("¿Cuál es el estándar de oro terapéutico en la proteinosis alveolar pulmonar con hipoxemia y qué infección oportunista es clásica en estos pacientes?", "Lavado pulmonar total secuencial bajo anestesia general con tubo de doble lumen (GM-CSF inhalado en persistentes/moderados); vigilar infecciones por Nocardia, micobacterias atípicas y hongos."),
                card("¿Cómo confirma la fibrobroncoscopia una hemorragia alveolar difusa (HAD) y en qué porcentaje de pacientes puede estar AUSENTE la hemoptisis?", "Alícuotas secuenciales del LBA progresivamente más hemorrágicas (y >20 % de siderófagos tras 48–72 h); la hemoptisis falta hasta en 33 % de los pacientes con HAD."),
                card("¿Qué hallazgos en inmunofluorescencia renal distinguen las tres principales causas de síndrome riñón-pulmón (ANCA, anti-MBG y LES)?", "Vasculitis ANCA: glomerulonefritis crescéntica pauciinmune (sin depósitos); enfermedad anti-MBG: depósito lineal continuo de IgG; LES: patrón granular 'casa llena' (IgG, IgA, IgM, C3, C1q)."),
                card("¿Qué implicaciones clínicas tiene la doble positividad de anticuerpos anti-MBG y ANCA (20–30 % de casos anti-MBG)?", "En fase aguda evoluciona gravemente como enfermedad anti-MBG (exige plasmaféresis diaria + ciclofosfamida + pulsos) y a largo plazo recae como vasculitis ANCA (exige mantenimiento prolongado)."),
                card("Según KDIGO 2024 y el ensayo PEXIVAS, ¿en qué escenarios específicos está indicada la plasmaféresis en el síndrome riñón-pulmón?", "Obligatoria en enfermedad anti-MBG y doble positividad; en vasculitis ANCA se considera con creatinina >3.4 mg/dL (300 mcmol/L) o requerimiento de diálisis para preservar función renal, y como rescate en HAD hipoxémica refractaria."),
                card("¿Cuál es el mecanismo de acción de avacopán y su papel en las guías KDIGO 2024 para vasculitis asociada a ANCA?", "Antagonista oral del receptor C5a del complemento (ensayo ADVOCATE) que actúa como ahorrador potente de glucocorticoides junto a rituximab o ciclofosfamida."),
                card("¿Cuáles son los cuatro criterios de Curaçao para diagnosticar telangiectasia hemorrágica hereditaria (HHT)?", "Epistaxis espontáneas recurrentes, telangiectasias mucocutáneas características, malformaciones arteriovenosas viscerales (pulmón, hígado, cerebro, GI) y familiar de primer grado con HHT (>=3 confirman)."),
                card("¿Por qué las malformaciones arteriovenosas pulmonares en HHT causan abscesos cerebrales y cuándo deben embolizarse?", "Por cortocircuito derecha-izquierda que omite el filtro capilar pulmonar permitiendo embolias sépticas o trombóticas paradójicas; deben embolizarse preventivamente si la arteria nutricia mide >=2–3 mm."),
                card("¿Qué pistas orientan a enfermedad venooclusiva pulmonar (PVOD) frente a HAP idiopática y qué ocurre si se administran vasodilatadores pulmonares?", "DLCO muy baja (<50 %), desaturación severa al ejercicio y TCAR con líneas septales, nódulos en vidrio despulido y adenopatías mediastinales; los vasodilatadores pulmonares precipitan edema pulmonar agudo fatal."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 35 años sin antecedente de tabaquismo acude tras su segundo neumotórax espontáneo. La TCAR muestra quistes pulmonares redondos de paredes finas distribuidos uniformemente en todos los lóbulos y la TC abdominal revela un angiomiolipoma renal de 3.2 cm. Su VEF1 es 64 % del predicho y su VEGF-D sérico es 1,420 pg/mL. ¿Cuál es la conducta diagnóstica y terapéutica correcta?",
                    [
                        "Confirmar linfangioleiomiomatosis sin biopsia quirúrgica (TCAR + VEGF-D >=800 + angiomiolipoma), iniciar sirolimus (VEF1 <=70 %), evitar estrógenos y planear manejo de neumotórax recurrente",
                        "Realizar biopsia pulmonar por videotoracoscopia obligatoria antes de considerar tratamiento",
                        "Iniciar prednisona 1 mg/kg/día más azatioprina y anticonceptivos combinados",
                        "Observar sin terapia hasta que el VEF1 descienda por debajo de 30 %",
                    ],
                    0,
                    "Cumple criterios ATS/JRS no invasivos para LAM; el ensayo MILES respalda iniciar sirolimus cuando el VEF1 es <=70 % para estabilizar la función pulmonar.",
                ),
                preg(
                    "Un varón de 46 años fumador presenta 7 meses de disnea progresiva con saturación de 86 % al esfuerzo, exploración pulmonar sorprendentemente limpia, TCAR con patrón geográfico en empedrado (crazy-paving) y LBA con líquido lechoso que sedimenta con glóbulos PAS-positivos. Los anticuerpos anti-GM-CSF séricos resultan fuertemente positivos. ¿Cuál es el tratamiento de elección?",
                    [
                        "Pulsos de metilprednisolona 1 g/día por 3 días más ciclofosfamida",
                        "Lavado pulmonar total secuencial bajo anestesia general (estándar de oro) considerando GM-CSF inhalado y cesación tabáquica, evitando glucocorticoides empíricos",
                        "Embolización endovascular bilateral de arterias bronquiales",
                        "Sirolimus oral continuo por 12 meses",
                    ],
                    1,
                    "El lavado pulmonar total es la terapia de elección en PAP autoinmune hipoxémica; los glucocorticoides sistémicos NO son eficaces y aumentan el riesgo de infecciones oportunistas (como Nocardia).",
                ),
                preg(
                    "Una mujer de 48 años con lupus eritematoso sistémico ingresa con hipoxemia aguda severa (PaO2/FiO2 135), infiltrados alveolares bilaterales nuevos y descenso de hemoglobina de 11.4 a 8.2 g/dL en 24 horas, SIN hemoptisis. ¿Cuál es el procedimiento diagnóstico definitivo para confirmar sospecha de hemorragia alveolar difusa?",
                    [
                        "Descartar HAD porque la ausencia de hemoptisis la hace imposible",
                        "Solicitar únicamente dímero D y ecografía venosa de miembros inferiores",
                        "Realizar fibrobroncoscopia urgente con lavado broncoalveolar secuencial (buscando alícuotas progresivamente más hemorrágicas y descartando infección)",
                        "Esperar 5 días a que aparezca hemoptisis franca antes de intervenir",
                    ],
                    2,
                    "Hasta un tercio de las HAD cursan sin hemoptisis; el LBA secuencial con retorno hemorrágico creciente confirma HAD y descarta concomitantemente infecciones oportunistas.",
                ),
                preg(
                    "Un varón fumador de 38 años acude por hemoptisis de 4 días, infiltrados alveolares bilaterales, creatinina sérica de 5.2 mg/dL (normal hace 3 semanas), sedimento con cilindros hemáticos y títulos muy altos de anticuerpos anti-MBG con ANCA negativos y C3/C4 normales. ¿Cuál es la intervención terapéutica inmediata indispensable?",
                    [
                        "Iniciar únicamente rituximab en monoterapia y esperar biopsia renal en 5 días",
                        "Aplicar exclusivamente pulsos de metilprednisolona sin plasmaféresis por los resultados de PEXIVAS",
                        "Iniciar diálisis crónica y suspender inmunosupresión porque el riñón no se recupera",
                        "Iniciar inmediatamente pulsos de metilprednisolona IV, ciclofosfamida y plasmaféresis diaria (con plasma fresco congelado por HAD) hasta negativizar títulos anti-MBG",
                    ],
                    3,
                    "La enfermedad anti-MBG es una emergencia inmunológica donde la plasmaféresis diaria combinada con pulsos de esteroides y ciclofosfamida es obligatoria y salva tanto pulmón como riñón.",
                ),
                preg(
                    "Una paciente de 64 años con granulomatosis con poliangeítis (PR3-ANCA positiva) presenta síndrome riñón-pulmón con creatinina de 4.1 mg/dL y hemorragia alveolar moderada sin ventilación mecánica. ¿Qué esquema de inducción concuerda con la guía KDIGO 2024?",
                    [
                        "Pulsos de metilprednisolona seguidos de pauta reducida de glucocorticoide (PEXIVAS) + rituximab o ciclofosfamida (considerando plasmaféresis por Cr >3.4 mg/dL y avacopán si alto riesgo esteroideo) más profilaxis de PJP",
                        "Prednisona 60 mg/día en monoterapia durante 6 meses sin segundo agente",
                        "Metotrexato oral semanal como única terapia de inducción",
                        "Sirolimus combinado con azatioprina y vasodilatadores pulmonares",
                    ],
                    0,
                    "KDIGO 2024 recomienda pauta reducida de esteroides (PEXIVAS) + rituximab o ciclofosfamida, considerar PEX cuando Cr >3.4 mg/dL para reducir riesgo de ERC terminal y administrar profilaxis contra PJP.",
                ),
                preg(
                    "Un varón de 42 años con antecedentes de epistaxis frecuentes desde la adolescencia y múltiples telangiectasias en labios y lengua ingresa por fiebre y un absceso cerebral frontal izquierdo por estreptococos del grupo anginosus, además de SpO2 de 91 % que desciende a 85 % al ponerse de pie (ortodeoxia). ¿Qué anomalía pulmonar subyacente explica ambos hallazgos y cómo se trata?",
                    [
                        "Embolia pulmonar crónica por déficit de proteína C; anticoagular con warfarina",
                        "Malformaciones arteriovenosas pulmonares asociadas a HHT (Rendu-Osler-Weber); confirmar con eco de burbujas y angio-TC y embolizar endovascularmente toda MAV con arteria nutricia >=2–3 mm",
                        "Linfangioleiomiomatosis esporádica; iniciar sirolimus",
                        "Proteinosis alveolar pulmonar complicada con Nocardia; realizar lavado pulmonar total",
                    ],
                    1,
                    "Las MAV pulmonares en HHT provocan cortocircuito derecha-izquierda con ortodeoxia-platipnea y permiten el paso de bacterias orales directamente al cerebro sin filtro capilar; la embolización previene recurrencias.",
                ),
                preg(
                    "Una mujer de 41 años con disnea rápidamente progresiva y diagnóstico hemodinámico de hipertensión pulmonar precapilar (PAPm 48 mmHg, PCP 10 mmHg) tiene una DLCO de 34 % del predicho, hipoxemia severa y TCAR con líneas septales interlobulillares, nódulos centrolobulillares en vidrio despulido y adenopatías mediastinales. Al iniciar una prueba de epoprostenol IV desarrolla súbitamente edema pulmonar agudo florido. ¿Cuál es el diagnóstico y conducta urgente?",
                    [
                        "Hipertensión arterial pulmonar idiopática respondedora; duplicar la dosis de epoprostenol",
                        "Tromboembolia pulmonar aguda masiva; trombolizar con alteplasa",
                        "Enfermedad venooclusiva pulmonar (PVOD); suspender inmediatamente vasodilatadores pulmonares, dar soporte diurético/oxígeno y referir con urgencia a trasplante pulmonar",
                        "Hemorragia alveolar difusa por MPA; iniciar pulsos de metilprednisolona",
                    ],
                    2,
                    "La tríada de HAP precapilar, DLCO <50 %, hallazgos septales/nodulares/ganglionares en TCAR y edema pulmonar desencadenado por vasodilatadores es patognomónica de PVOD; el trasplante pulmonar urgente es la única terapia eficaz.",
                ),
                preg(
                    "Un varón de 56 años fumador de 30 paquetes-año consulta por tos seca y neumotórax espontáneo; su TCAR muestra nódulos estrellados y quistes de formas bizarras e irregulares predominantes en lóbulos superiores que respetan completamente los ángulos costofrénicos. ¿Cuál es el diagnóstico más probable y la primera medida terapéutica?",
                    [
                        "Linfangioleiomiomatosis esporádica; iniciar sirolimus de inmediato",
                        "Síndrome de Birt-Hogg-Dubé; solicitar gen FLCN únicamente",
                        "Proteinosis alveolar pulmonar; realizar lavado pulmonar total",
                        "Histiocitosis pulmonar de células de Langerhans; la cesación estricta y definitiva del tabaquismo es la intervención terapéutica primordial",
                    ],
                    3,
                    "Quistes bizarros más nódulos confinados a lóbulos superiores respetando las bases en un fumador caracterizan la histiocitosis pulmonar de células de Langerhans, cuya medida fundamental es abandonar el tabaco.",
                ),
            ],
            "caso": {
                "titulo": "Urgencias R3: hemoptisis, falla renal acelerada y carrera contra el reloj",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 49 años, fumador activo, ingresa a urgencias por 5 días de disnea progresiva, esputo hemoptoico escaso y edema palpebral. Tiene SpO2 87 % con puntas a 4 L/min, caída de Hb de 13.1 a 9.4 g/dL en 48 horas, creatinina de 4.4 mg/dL (previa de 0.9 mg/dL hace un mes), radiografía con infiltrados alveolares difusos bilaterales y EGO con abundantes acantocitos y cilindros hemáticos. ¿Cuál es tu acción diagnóstica y terapéutica de primera hora?",
                        "opciones": [
                            {"t": "Integrar síndrome riñón-pulmón, solicitar de urgencia PR3/MPO-ANCA, anti-MBG, ANA/C3/C4 y cultivos, estabilizar vía aérea/LBA y administrar el primer pulso de metilprednisolona IV (500–1,000 mg) sin esperar la biopsia renal", "ok": True, "ir": "n2", "fb": "Decisión que salva vida y riñón: ante HAD con GNRP rápidamente progresiva se solicita el panel urgente y se inician pulsos de metilprednisolona inmediatamente tras cobertura/descarte razonable de infección."},
                            {"t": "Aguardar 5 días hasta contar con biopsia renal reportada y resultados de ANCA/anti-MBG antes de administrar cualquier inmunosupresor", "ok": False, "ir": "n1", "fb": "Error catastrófico: en horas o días la GNRP evoluciona a semilunas fibrosas irreversibles y la HAD a falla respiratoria fatal."},
                            {"t": "Iniciar heparina no fraccionada terapéutica asumiendo tromboembolia pulmonar masiva sin revisar la caída de Hb ni el sedimento", "ok": False, "ir": "n1", "fb": "Anticoagular una hemorragia alveolar difusa activa agrava dramáticamente el sangrado pulmonar y puede ser letal."},
                        ],
                    },
                    "n2": {
                        "texto": "La fibrobroncoscopia muestra alícuotas progresivamente más hemorrágicas (confirmando HAD) con tinción negativa para BAAR y PJP. A las 18 horas el laboratorio reporta anticuerpos anti-MBG fuertemente positivos (180 U/mL) Y MPO-ANCA también positivos (doble positividad), con complemento C3/C4 normal. La creatinina sube a 5.1 mg/dL pero aún mantiene diuresis de 900 mL/día. ¿Cuál régimen agudo instauras de inmediato?",
                        "opciones": [
                            {"t": "Mantener únicamente prednisona oral 1 mg/kg/día por 4 semanas y evitar plasmaféresis", "ok": False, "ir": "n2", "fb": "Totalmente insuficiente: la enfermedad anti-MBG y la doble positividad exigen remoción extracorpórea inmediata de los anticuerpos circulantes."},
                            {"t": "Completar pulsos de metilprednisolona IV, iniciar ciclofosfamida e instaurar plasmaféresis diaria inmediata (reponiendo con plasma fresco congelado por la HAD activa) hasta negativizar títulos anti-MBG, más profilaxis con TMP-SMX", "ok": True, "ir": "n3", "fb": "Protocolo de excelencia: en doble positividad el manejo agudo sigue las reglas estrictas de anti-MBG con plasmaféresis diaria usando PFC para no agotar factores de coagulación durante una HAD."},
                            {"t": "Iniciar únicamente avacopán oral sin plasmaféresis ni ciclofosfamida", "ok": False, "ir": "n2", "fb": "Avacopán no reemplaza a la plasmaféresis ni a la ciclofosfamida en enfermedad anti-MBG aguda."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras 14 sesiones de plasmaféresis, los títulos de anti-MBG se negativizan, la hemorragia alveolar se resuelve y la creatinina se estabiliza en 1.9 mg/dL. Al planear el egreso tras completar la inducción, un residente propone suspender toda inmunosupresión porque 'la enfermedad anti-MBG casi nunca recae'. ¿Qué le corriges basándote en el perfil serológico de este paciente?",
                        "opciones": [
                            {"t": "Tiene razón: la doble positividad garantiza ausencia de recaídas y no requiere mantenimiento", "ok": False, "ir": "n3", "fb": "Error conceptual importante: solo el anti-MBG puro recae raramente; la coexistencia de MPO-ANCA confiere riesgo de recaída equivalente a una vasculitis ANCA."},
                            {"t": "Explicarle que los pacientes doblemente positivos (anti-MBG + MPO-ANCA) tienen alto riesgo de recaída a largo plazo como vasculitis ANCA, por lo que requiere terapia de mantenimiento supervisada (ej. rituximab o azatioprina), cesación absoluta del tabaco y seguimiento estrecho de creatinina/sedimento", "ok": True, "ir": "fin", "fb": "Corrección docente de nivel R3: combinas el manejo agudo tipo anti-MBG con la prevención de recaídas a largo plazo tipo vasculitis ANCA y eliminación del tabaco."},
                            {"t": "Dejar únicamente metilprednisolona en pulsos mensuales de por vida sin mantenimiento ahorrador", "ok": False, "ir": "n3", "fb": "Exceso de toxicidad glucocorticoide sin apego a las guías KDIGO 2024 de mantenimiento en vasculitis ANCA."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Emergencia riñón-pulmón superada con precisión R3. Confirmaste HAD sin demorar esteroides, aplicaste plasmaféresis con PFC en doble positividad anti-MBG/MPO-ANCA y protegiste al paciente de recaídas tardías con mantenimiento adecuado.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 5: Abordaje del paciente con síntomas médicamente inexplicables y diagnóstico complejo
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b3-sintomas-inexplicables-diagnostico-complejo",
            "numero": 5,
            "anio": "R3",
            "bloque": 3,
            "titulo": "Abordaje del paciente con síntomas médicamente inexplicables y diagnóstico complejo",
            "subtitulo": "Prevención de sobrediagnóstico, iatrogenia y manejo empático centrado en el paciente",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Abordaje clínico seguro del paciente con síntomas persistentes no explicados: diagnóstico positivo, exclusión de grandes imitadores, prevención cuaternaria, comunicación NURSE y consultas programadas fijas",
            "preguntaInicial": "Una mujer de 39 años acude a su cuarta interconsulta en un año con dolor musculoesquelético difuso, fatiga incapacitante, mareo ortostático y parestesias migratorias; trae tres carpetas de estudios normales salvo un ANA 1:80 moteado que generó angustia extrema: ¿cómo descartas enfermedades raras genuinas sin disparar una cascada iatrogénica, desactivas el sobrediagnóstico y construyes una alianza terapéutica restauradora?",
            "resumen": {
                "intro": "Entre 20 y 35 % de las consultas de Medicina Interna involucran síntomas físicos persistentes —fatiga, dolor difuso, mareo, palpitaciones o debilidad— sin una lesión estructural única evidente. Este escenario exige la máxima madurez del residente R3: evitar tanto omitir enfermedades raras tratables como disparar cascadas de sobrediagnóstico e iatrogenia, ofreciendo un manejo científico, empático y centrado en la persona.",
                "secciones": [
                    {
                        "titulo": "1. Taxonomía contemporánea: trastornos funcionales y de síntomas somáticos",
                        "rotulos": [
                            "Superación del dualismo cartesiano mente-cuerpo",
                            "Trastorno de síntomas somáticos en el DSM-5",
                            "Diagnóstico positivo de trastornos neurológicos funcionales",
                            "Diferenciación frente a trastorno facticio y simulación",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-diagnostico-complejo",
                            "Marco integral para evaluar y acompañar al paciente con síntomas persistentes complejos: taxonomía actual, seguridad diagnóstica y prevención cuaternaria.",
                        ),
                        "puntos": [
                            "La medicina contemporánea ha abandonado la etiqueta reduccionista de 'síntomas médicamente inexplicables = todo está en su cabeza'. Hoy se reconoce un continuo neurobiológico donde coexisten factores predisponentes, precipitantes (infecciones virales, trauma físico o estrés severo) y perpetuantes (sensibilización central, hipervigilancia interoceptiva, desacondicionamiento e iatrogenia), abarcando síndromes somáticos funcionales bien caracterizados como fibromialgia, síndrome de intestino irritable, encefalomielitis miálgica/síndrome de fatiga crónica (EM/SFC) y disautonomía/POTS.",
                            "Un giro conceptual trascendental del DSM-5 fue sustituir el antiguo 'trastorno de somatización' por el trastorno de síntomas somáticos (TSS): su diagnóstico ya NO exige la ausencia de explicación médica, sino la presencia de uno o más síntomas somáticos angustiantes acompañados de pensamientos, sentimientos o conductas excesivos y desproporcionados relacionados con la salud por al menos 6 meses. Por tanto, un paciente con lupus o diabetes también puede coexistir con un TSS que amplifica la discapacidad.",
                            "De manera análoga, los trastornos neurológicos funcionales (TNF: debilidad funcional, temblor, crisis funcionales disociativas) NO se diagnostican por mera exclusión tras resonancias normales, sino mediante signos clínicos POSITIVOS de inconsistencia interna y congruencia anatómica alterada: el signo de Hoover (la extensión involuntaria de la cadera parética se normaliza al flexionar la cadera contralateral contra resistencia), el signo del abductor, el arrastre del temblor (entrainment) o la ausencia de respuesta a la distracción en temblores orgánicos.",
                            "Es ético y clínicamente indispensable distinguir los trastornos funcionales y el TSS —donde el sufrimiento es completamente involuntario y real— del trastorno facticio (producción deliberada de signos o falsificación de datos para asumir el rol de enfermo sin incentivo externo evidente) y de la simulación o malingering (fabricación intencional motivada por ganancia secundaria externa como incapacidad económica o litigio).",
                        ],
                    },
                    {
                        "titulo": "2. Seguridad diagnóstica: descartar 'grandes imitadores' sin caer en cascadas",
                        "rotulos": [
                            "Los dos errores opuestos: cierre prematuro vs sobrestudio",
                            "Lista sistemática de camaleones orgánicos tratables",
                            "Trampa bayesiana de los paneles autoinmunes en escopeta",
                            "Plan de estudio acotado y pactado con fecha de cierre",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-diagnostico-complejo",
                            "Equilibrio bayesiano entre la exclusión rigurosa de camaleones orgánicos y la prevención de falsos positivos en probabilidad pretest baja.",
                        ),
                        "puntos": [
                            "El internista enfrenta dos precipicios simétricos: el cierre prematuro psiquiátrico (etiquetar apresuradamente como 'ansiedad' a una paciente —con sesgo documentado contra mujeres y personas con historial psiquiátrico— pasando por alto una enfermedad orgánica grave) y la cascada diagnóstica interminable que multiplica pruebas inespecíficas ante cada visita. Ambos extremos producen daño profundo y prolongan el sufrimiento.",
                            "Antes de consolidar un diagnóstico funcional o de TSS, una historia clínica exhaustiva y una exploración física completa deben descartar activamente los grandes imitadores orgánicos según el patrón predominante: insuficiencia suprarrenal primaria (Addison), disfunción tiroidea o hiperparatiroidismo, porfiria aguda intermitente, enfermedad celíaca, deficiencia de vitamina B12/hierro sin anemia, miastenia gravis, neuropatía de fibras pequeñas, amiloidosis, apnea obstructiva del sueño, efectos adversos farmacológicos y depresión mayor enmascarada.",
                            "Desde el teorema de Bayes, solicitar baterías amplias ('paneles en escopeta': ANA, factor reumatoide, ANCA, anticuerpos antifosfolípidos, IgG4, marcadores tumorales CA-125/CEA o resonancias de cuerpo entero) cuando la probabilidad pretest es inferior a 5 % produce una catástrofe predictiva: por ejemplo, hasta 15–20 % de las mujeres jóvenes sanas tienen ANA positivos a títulos bajos (1:80), generando diagnósticos falsos de lupus, ansiedad debilitante y prescripciones injustificadas de esteroides.",
                            "La estrategia óptima es diseñar un 'plan de estudio acotado, racional y con fecha de cierre': revisar meticulosamente todos los estudios previos para evitar duplicaciones, ordenar únicamente las pruebas faltantes con alto valor discriminativo y pactar por adelantado con el paciente que, si resultan normales, se cerrará la fase de búsqueda extensiva (salvo aparición de nuevas banderas rojas objetivas) para enfocar toda la energía en el alivio sintomático y la recuperación funcional.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 34 años con fatiga, mialgias generalizadas de 2 años, sueño no reparador y exploración articular completamente normal (sin sinovitis, rash, serositis ni citopenias) llega angustiada porque un laboratorio particular le reportó ANA 1:80 patrón moteado fino denso (DFS70). ¿Cómo aplicas el razonamiento bayesiano para explicar este hallazgo?",
                            "respuesta": "Con probabilidad pretest muy baja (<2–5 %) por ausencia de signos objetivos de conectivopatía, un ANA 1:80 (especialmente anti-DFS70, asociado negativamente a enfermedades autoinmunes sistémicas) tiene un valor predictivo positivo mínimo y representa un falso positivo frecuente en población sana. No justifica iniciar esteroides ni pedir paneles ampliados en cascada; conviene tranquilizar explicando el concepto y enfocar el abordaje en fibromialgia/trastorno del sueño.",
                        },
                    },
                    {
                        "titulo": "3. Sobrediagnóstico, prevención cuaternaria e iatrogenia en consulta compleja",
                        "rotulos": [
                            "Definición rigurosa de sobrediagnóstico e incidentalomas",
                            "Prevención cuaternaria (Jamoulle) y efecto Ulises",
                            "Cascada de prescripción, radiación y polifarmacia",
                            "Principios Choosing Wisely en diagnóstico difícil",
                        ],
                        "puntos": [
                            "El sobrediagnóstico no es simplemente un 'error diagnóstico', sino la identificación de una alteración biológica o lesión real que nunca habría causado síntomas, discapacidad ni muerte durante la vida natural del paciente (ej. microcarcinomas papilares tiroideos indolentes, quistes hepáticos/renales simples, protrusiones discales lumbares asintomáticas en resonancia). En pacientes con síntomas persistentes, cada tomografía o resonancia 'para tranquilizar' tiene entre 20 y 40 % de probabilidad de revelar un incidentaloma.",
                            "La prevención cuaternaria —acuñada por Marc Jamoulle— se define como el conjunto de acciones para identificar a los pacientes en riesgo de sobremedicalización, protegerlos de nuevas intervenciones invasivas innecesarias y ofrecerles alternativas éticamente aceptables. Su opuesto es el 'síndrome de Ulises' o cascada diagnóstica: un hallazgo incidental benigno desencadena estudios adicionales, biopsias con riesgo de hemorragia o neumotórax, cirugías innecesarias, gastos catastróficos y ansiedad severa, dejando al paciente peor que al inicio.",
                            "Otra forma silenciosa de iatrogenia es la cascada de prescripción y la polifarmacia empírica: iniciar ciclos repetidos de glucocorticoides 'de prueba' sin diagnóstico (causando síndrome de Cushing iatrogénico, miopatía y osteoporosis), escalar opioides crónicos o benzodiacepinas para dolor nociplástico o mareo inespecífico (generando hiperalgesia inducida por opioides, dependencia y caídas), o administrar múltiples cursos de antibióticos por diagnósticos no validados como 'enfermedad de Lyme crónica'.",
                            "Aplicar medicina basada en valor (Choosing Wisely) en diagnóstico complejo significa recordar que 'hacer menos estudios de bajo valor es hacer mejor medicina': documentar con transparencia por qué NO se solicita una nueva resonancia o un panel autoinmune, revisar sistemáticamente la lista completa de fármacos y suplementos herbolarios para desprescribir agentes sin beneficio y proteger al paciente de cirugías exploradoras innecesarias.",
                        ],
                    },
                    {
                        "titulo": "4. Comunicación terapéutica empática y explicación biopsicosocial compartida",
                        "rotulos": [
                            "El daño de invalidar ('sus estudios salieron normales')",
                            "Protocolo en cuatro pasos para entregar resultados",
                            "Explicaciones fisiológicas positivas y metáfora software-hardware",
                            "Habilidades NURSE de respuesta empática estructurada",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-diagnostico-complejo",
                            "Secuencia práctica de comunicación empática (protocolo NURSE y entrega positiva de diagnósticos funcionales) para fortalecer la alianza terapéutica.",
                        ),
                        "puntos": [
                            "La frase más destructiva en consulta —'todos sus estudios salieron normales, no tiene nada'— hace sentir al paciente juzgado o abandonado, disparando el 'doctor shopping' y terapias no probadas. El paciente busca primordialmente ser escuchado, creído y acompañado con un plan claro.",
                            "La entrega de resultados normales sigue cuatro pasos: 1) validar el sufrimiento real ('sus síntomas son reales y agotadores'); 2) encuadrar los estudios normales como excelentes noticias protectoras que descartan cáncer o daño destructivo; 3) ofrecer una explicación fisiológica positiva y sin culpa; y 4) pactar metas funcionales medibles.",
                            "Un modelo explicativo concreto mejora la adherencia: en fibromialgia ayuda explicar la 'sensibilización central' (un amplificador del volumen nervioso ante estímulos cotidianos); en trastornos neurológicos funcionales, la metáfora 'software frente a hardware' (cableado intacto con programación desincronizada reentrenable por rehabilitación) reduce el estigma.",
                            "Para responder al llanto o enojo en consultas difíciles, el acróstico NURSE guía respuestas empáticas precisas: Nombrar la emoción, Comprender (Understanding), Respetar su resiliencia, Apoyar (Supporting: 'trabajaremos juntos paso a paso') y Explorar sus temores ocultos (frecuentemente miedo a cáncer o parálisis).",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 45 años con dolor torácico atípico y palpitaciones de 10 meses, tras dos cateterismos/angio-TC coronarias y Holter completamente normales, responde molesto en consulta: 'Entonces usted también cree que me lo estoy inventando y me va a mandar al psiquiatra'. ¿Cuál respuesta estructurada desactiva el conflicto y construye alianza?",
                            "respuesta": "Validar primero sin confrontar ('De ninguna manera pienso que se lo inventa; el dolor que siente es totalmente real y muy angustiante'), reencuadrar los estudios como una gran noticia ('la buena noticia es que sus arterias coronarias están sanas y no hay riesgo de infarto'), explicar el papel de la hipersensibilidad visceral/autonómica y proponer un plan conjunto con citas programadas, metas funcionales y apoyo interdisciplinario sin abandonarlo.",
                        },
                    },
                    {
                        "titulo": "5. Manejo longitudinal centrado en el paciente: citas fijas, rehabilitación y fármacos",
                        "rotulos": [
                            "Consultas programadas a intervalos fijos (pilar estructural)",
                            "Exploración física focalizada y un solo coordinador",
                            "Terapia cognitivo-conductual y rehabilitación adaptada",
                            "Farmacoterapia racional y desprescripción compasiva",
                        ],
                        "puntos": [
                            "La intervención de Medicina Interna con mayor respaldo clínico en trastornos de síntomas somáticos es programar consultas regulares a intervalos fijos (ej. cada 4–6 semanas) independientes de la intensidad del síntoma. Desacopla la atención de las crisis, reduce 30–50 % las visitas a urgencias y los estudios innecesarios, y brinda seguridad continua.",
                            "Un único médico coordinador (internista o médico familiar) centraliza interconsultas y evita mensajes contradictorios. Cada cita incluye una breve exploración física dirigida al síntoma principal (validación sin pedir laboratorios) y monitoreo de metas funcionales tangibles —sueño, caminata, retorno laboral— en vez de perseguir 'cero síntomas'.",
                            "El eje no farmacológico ofrece la mayor eficacia sostenida: terapia cognitivo-conductual (TCC), fisioterapia especializada en trastornos neurológicos funcionales y ejercicio gradual individualizado. Matiz clave de guías NICE/CDC en EM/SFC: si existe malestar posesfuerzo (PEM), NO debe forzarse ejercicio gradual rígido sino aplicar gestión de energía (pacing).",
                            "En farmacoterapia para dolor nociplástico, fibromialgia o ansiedad-depresión destacan IRSN (duloxetina, venlafaxina), tricíclicos a dosis bajas (amitriptilina) o gabapentinoides seleccionados, explicando su rol neuromodulador central. Deben evitarse opioides crónicos, benzodiacepinas y esteroides empíricos, implementando desprescripción gradual compasiva cuando ya estén prescritos.",
                        ],
                    },
                    {
                        "titulo": "6. Contratransferencia, incertidumbre clínica y trabajo en equipo interdisciplinario",
                        "rotulos": [
                            "Reconocimiento de contratransferencia en el internista",
                            "Humildad epistemológica y red de seguridad (safety-netting)",
                            "Referencia colaborativa sin sensación de abandono",
                            "Prevención del burnout y metas clínicas sostenibles",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b3-svg-diagnostico-complejo",
                            "Gestión de la contratransferencia médica, red de seguridad diagnóstica y coordinación interdisciplinaria para el manejo longitudinal del paciente complejo.",
                        ),
                        "puntos": [
                            "Los encuentros con pacientes que arrastran años de sufrimiento sin diagnóstico claro suelen despertar reacciones emocionales intensas en el médico (contratransferencia): frustración, sensación de incompetencia, irritabilidad, cinismo o impulso inconsciente de pedir un estudio innecesario o referir apresuradamente para terminar rápido la consulta. Reconocer estas emociones en uno mismo como un marcador diagnóstico de la complejidad relacional —y jamás como un defecto moral del paciente— es un signo distintivo del internista maduro.",
                            "Manejar profesionalmente la incertidumbre clínica exige humildad epistemológica y una 'red de seguridad' explícita (safety-netting): admitir con serenidad que la medicina no siempre posee una etiqueta anatómica definitiva hoy, detallar qué enfermedades graves se descartaron con altísima certeza y acordar claramente qué síntomas o signos objetivos nuevos (pérdida ponderal involuntaria >10 %, fiebre documentada, déficit neurológico focal orgánico, hemorragia o alteraciones analíticas nuevas) sí justificarían reabrir el estudio diagnóstico.",
                            "La referencia a psiquiatría de enlace, psicología clínica, rehabilitación o clínica del dolor fracasa casi siempre cuando el paciente la percibe como un rechazo ('ya no es problema mío, vaya con el psiquiatra'). El internista eficaz realiza una referencia colaborativa y cálida: explica que la salud mental y el manejo del sistema nervioso son parte integral del tratamiento de cualquier enfermedad médica compleja y asegura explícitamente que continuará siendo su médico internista de cabecera con próxima cita ya agendada.",
                            "Finalmente, cuidar al paciente complejo implica cuidar al equipo tratante: discutir los casos difíciles en sesiones clínicas multidisciplinarias o grupos Balint, celebrar avances funcionales pequeños pero significativos (dormir mejor, reducir una visita a urgencias, recuperar una actividad familiar) y redefinir el éxito profesional desde 'curar siempre con una pastilla' hacia aliviar el sufrimiento, prevenir daño iatrogénico y acompañar con rigor humano.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Brújula práctica del internista ante síntomas médicamente inexplicables y diagnóstico complejo",
                    "columnas": ["Dimensión clínica", "Conducta de alto riesgo (EVITAR)", "Conducta basada en evidencia (APLICAR)"],
                    "filas": [
                        ["Diagnóstico de TNF / TSS", "Diagnosticar solo por exclusión o llamar 'imaginario' al síntoma", "Buscar signos positivos (Hoover, arrastre) y evaluar impacto afectivo-conductual (DSM-5)"],
                        ["Estudios de laboratorio e imagen", "Solicitar paneles autoinmunes en escopeta o TC repetidas 'para tranquilizar'", "Descartar imitadores dirigidos con plan acotado y explicar falsos positivos/incidentalomas"],
                        ["Comunicación de resultados", "Decir 'todos sus estudios salieron normales, no tiene nada'", "Validar sufrimiento, encuadrar lo normal como protección y dar explicación fisiológica positiva"],
                        ["Seguimiento longitudinal", "Citar 'solo si empeora' o fragmentar en 6 especialistas desconectados", "Un médico coordinador con citas programadas fijas (c/4–6 sem) y metas funcionales"],
                        ["Farmacoterapia", "Iniciar opioides crónicos, benzodiacepinas o esteroides 'de prueba'", "TCC, rehabilitación/pacing, IRSN o tricíclicos dosis bajas si indicado y desprescripción empática"],
                    ],
                },
                "banderas_rojas": [
                    "Etiquetar prematuramente a un paciente como 'psiquiátrico' o 'funcional' sin haber descartado grandes imitadores orgánicos (Addison, porfiria, miastenia, celiaquía, neuropatía de fibras pequeñas) o ante nuevos signos objetivos de alarma.",
                    "Solicitar paneles autoinmunes extensos (ANA, ANCA, FR) o resonancias de cuerpo entero en pacientes con probabilidad pretest <5 %, desencadenando falsos positivos, incidentalomas y cascadas invasivas.",
                    "Decirle al paciente que 'no tiene nada' o derivarlo a psiquiatría dando de alta de Medicina Interna, rompiendo la alianza terapéutica y fomentando la peregrinación médica.",
                    "Prescribir ciclos empíricos de glucocorticoides, opioides crónicos o benzodiacepinas para síntomas somáticos crónicos sin un diagnóstico objetivo que los justifique.",
                    "Imponer programas rígidos de ejercicio gradual en pacientes con encefalomielitis miálgica/síndrome de fatiga crónica que presentan malestar posesfuerzo (PEM) en lugar de aplicar gestión de energía (pacing).",
                ],
                "perlas": [
                    "En el DSM-5 el trastorno de síntomas somáticos ya no requiere ausencia de enfermedad médica: se define por la carga cognitiva, emocional y conductual desproporcionada asociada a los síntomas.",
                    "Los trastornos neurológicos funcionales se confirman mediante signos positivos exploratorios (signo de Hoover, arrastre del temblor) y se explican eficazmente con la metáfora del software frente al hardware.",
                    "Un ANA 1:80 aislado (especialmente anti-DFS70) en ausencia de signos clínicos objetivos de conectivopatía es un falso positivo frecuente en población sana y jamás justifica inmunosupresión.",
                    "Agendar consultas regulares a intervalos fijos con un único médico internista coordinador es la medida estructural más eficaz para reducir visitas a urgencias, estudios innecesarios y angustia del paciente.",
                    "Practicar prevención cuaternaria —proteger activamente al paciente de sobrediagnóstico, incidentalomas y cascadas terapéuticas— constituye una competencia clínica y ética central del internista R3.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 3 de Medicina Interna R3 con una de las habilidades más refinadas y humanas de nuestra especialidad: el abordaje del paciente con síntomas médicamente inexplicables y diagnóstico complejo. Hoy aprenderás a combinar rigor bayesiano, prevención cuaternaria y comunicación terapéutica de alto nivel.",
                "puentes": [
                    "Empecemos actualizando nuestra taxonomía: de las etiquetas peyorativas al diagnóstico positivo de trastornos neurológicos funcionales y los criterios DSM-5 del trastorno de síntomas somáticos.",
                    "Analicemos ahora cómo caminar con seguridad sobre la cuerda floja diagnóstica: descartar grandes imitadores orgánicos sin caer en paneles en escopeta ni cascadas de falsos positivos.",
                    "Profundicemos en el sobrediagnóstico, los incidentalomas y la prevención cuaternaria para frenar la iatrogenia por radiación, biopsias innecesarias y polifarmacia.",
                    "Entrenemos después el arte de la comunicación terapéutica: cómo validar el sufrimiento, entregar estudios normales como buenas noticias y aplicar el protocolo NURSE.",
                    "Revisemos la arquitectura del seguimiento longitudinal exitoso: consultas programadas fijas, un solo internista coordinador, rehabilitación adaptada y farmacoterapia racional.",
                    "Cerremos reflexionando sobre la contratransferencia, el manejo honesto de la incertidumbre con red de seguridad y la referencia colaborativa que nunca abandona al paciente.",
                ],
                "cierre": "Recuerda esta enseñanza para el resto de tu carrera: incluso cuando una enfermedad no tenga un nombre anatómico sencillo, siempre tienes herramientas médicas poderosas —rigor diagnóstico, prevención cuaternaria, empatía estructurada y acompañamiento continuo— para transformar la vida del paciente.",
            },
            "guias": [
                {"nombre": "Henningsen P — Management of Somatic Symptom Disorder (Dialogues Clin Neurosci)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29946208/"},
                {"nombre": "Espay AJ et al. — Current Concepts in Diagnosis and Treatment of Functional Neurological Disorders (JAMA Neurol)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29868890/"},
                {"nombre": "Olde Hartman TC et al. — Medically Unexplained Symptoms, Somatisation Disorder and Hypochondriasis: European Primary Care Guidance (J Psychosom Res)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28899506/"},
                {"nombre": "Ganguli I et al. — Prevalence and Consequences of Cascades of Care After Incidental Findings (JAMA Intern Med)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31617873/"},
            ],
            "tarjetas": [
                card("¿Qué cambio conceptual fundamental introdujo el DSM-5 al definir el trastorno de síntomas somáticos (TSS)?", "Eliminó el requisito de 'ausencia de explicación médica': el TSS se diagnostica por síntomas somáticos angustiantes asociados a pensamientos, emociones o conductas desproporcionados por >=6 meses, pudiendo coexistir con enfermedad orgánica."),
                card("¿Cómo se diagnostican actualmente los trastornos neurológicos funcionales (TNF) y qué demuestra el signo de Hoover?", "Por signos clínicos POSITIVOS de inconsistencia interna (no solo por exclusión). En el signo de Hoover, la extensión involuntaria de la cadera aparentemente parética se normaliza al flexionar la cadera contralateral contra resistencia."),
                card("¿Qué diferencia a los trastornos funcionales y de síntomas somáticos del trastorno facticio y de la simulación (malingering)?", "En los trastornos funcionales y TSS los síntomas son completamente involuntarios y reales; en el trastorno facticio se producen deliberadamente para asumir el rol de enfermo sin ganancia externa; en la simulación existe fabricación intencional por beneficio externo."),
                card("Mencione al menos seis 'grandes imitadores' orgánicos tratables que deben considerarse antes de atribuir síntomas multisistémicos persistentes a un trastorno funcional.", "Insuficiencia suprarrenal primaria (Addison), enfermedad celíaca, porfiria aguda intermitente, miastenia gravis, neuropatía de fibras pequeñas, amiloidosis, hiperparatiroidismo, déficit de B12/hierro y apnea del sueño."),
                card("¿Por qué solicitar un panel autoinmune amplio (ANA, FR, ANCA) en un paciente con probabilidad pretest <5 % suele perjudicar más que ayudar?", "Por teorema de Bayes, en prevalencia muy baja predominan los falsos positivos (hasta 15–20 % de mujeres sanas tienen ANA 1:80, sobre todo anti-DFS70), disparando sobrediagnóstico, angustia y prescripción iatrogénica de esteroides."),
                card("¿Cómo se define rigurosamente el 'sobrediagnóstico' y en qué se distingue de la 'prevención cuaternaria' de Jamoulle?", "Sobrediagnóstico es detectar una lesión real que nunca habría causado síntomas ni muerte (ej. incidentalomas benignos). Prevención cuaternaria son las acciones médicas para proteger al paciente de sobremedicalización e intervenciones dañinas innecesarias."),
                card("¿Qué es el 'efecto Ulises' o cascada diagnóstica tras un incidentaloma en el paciente con síntomas persistentes?", "La cadena de estudios adicionales, biopsias, cirugías, radiación, gastos y ansiedad disparada por un hallazgo incidental irrelevante hallado en una imagen ordenada sin indicación sólida."),
                card("¿Por qué debe evitarse la frase 'sus estudios salieron normales, usted no tiene nada' y qué cuatro pasos la reemplazan?", "Invalida el sufrimiento y dispara el 'doctor shopping'. Se reemplaza por: 1) validar la realidad del síntoma, 2) encuadrar lo normal como noticia protectora, 3) dar explicación fisiológica positiva (sensibilización central / software-hardware) y 4) pactar metas funcionales."),
                card("¿Qué significan las cinco letras del acróstico NURSE para respuestas empáticas en consultas de diagnóstico complejo?", "Naming (nombrar la emoción), Understanding (comprender), Respecting (respetar resiliencia/esfuerzo), Supporting (ofrecer apoyo continuo) y Exploring (explorar temores o expectativas ocultas)."),
                card("¿Cuál es la intervención estructural de Medicina Interna con mayor evidencia para reducir urgencias y estudios innecesarios en el trastorno de síntomas somáticos?", "Designar un único médico coordinador y programar consultas regulares a intervalos fijos (ej. cada 4–6 semanas) independientes de la severidad del síntoma, con exploración física focalizada y metas funcionales."),
                card("¿Qué precaución específica recomiendan las guías actuales respecto al ejercicio en pacientes con encefalomielitis miálgica/síndrome de fatiga crónica (EM/SFC)?", "En pacientes con malestar posesfuerzo (PEM) debe evitarse imponer terapia de ejercicio gradual rígida que empeora los brotes, priorizando la gestión de energía adaptada (pacing)."),
                card("¿Cómo debe realizarse una referencia a psiquiatría o psicología en un paciente con síntomas somáticos complejos para que sea exitosa?", "De manera colaborativa sin dar de alta de Medicina Interna: explicar que el abordaje integral del sistema nervioso y el estrés potencia la recuperación física, manteniendo próxima cita programada con el internista."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 32 años consulta por debilidad súbita de la pierna derecha de 3 semanas tras una caída leve, con resonancia cerebral y lumbar normales. Al explorarla acostada, no logra extender la cadera derecha voluntariamente contra tu mano, pero cuando le pides flexionar la cadera izquierda contra resistencia sientes una extensión fuerte y normal del talón derecho sobre tu palma. ¿Cuál es la interpretación diagnóstica correcta?",
                    [
                        "Signo de Hoover positivo, que aporta evidencia clínica positiva directa para diagnosticar un trastorno neurológico funcional sin etiquetarla de simuladora",
                        "Confirmación de simulación consciente (malingering) con fines laborales",
                        "Signo patognomónico de lesión piramidal cortical izquierda aguda",
                        "Hallazgo inespecífico que obliga a repetir tres resonancias magnéticas más",
                    ],
                    0,
                    "El signo de Hoover positivo demuestra discrepancia entre movimiento voluntario y automático, constituyendo un criterio diagnóstico positivo validado para trastorno neurológico funcional (involuntario y tratable con rehabilitación especializada).",
                ),
                preg(
                    "Un varón de 41 años con 14 meses de fatiga, mareo y dolores migratorios sin fiebre, pérdida ponderal ni sinovitis insiste en hacerse un panel completo de anticuerpos autoinmunes y una tomografía de cuerpo entero 'para quedarse tranquilo'. Su probabilidad pretest de enfermedad autoinmune sistémica o cáncer oculto es <2 %. ¿Cuál es la conducta clínica más segura y basada en evidencia?",
                    [
                        "Solicitar la TC de cuerpo entero y todos los anticuerpos para ahorrar tiempo y darle tranquilidad inmediata",
                        "Practicar prevención cuaternaria: revisar estudios previos, descartar selectivamente imitadores pertinentes con pruebas de alto rendimiento, explicar el alto riesgo de falsos positivos/incidentalomas y acordar un plan diagnóstico acotado con fecha de cierre",
                        "Negarle atención médica hasta que sea valorado primero por psiquiatría",
                        "Iniciar un ciclo de prednisona 30 mg/día por 2 semanas como prueba terapéutica",
                    ],
                    1,
                    "En probabilidad pretest <2 %, los paneles en escopeta y las TC de cuerpo entero generan hasta 20–40 % de falsos positivos e incidentalomas que empeoran la ansiedad y disparan cascadas iatrogénicas.",
                ),
                preg(
                    "Una mujer de 37 años con antecedentes de ansiedad generalizada consulta durante 8 meses por fatiga extrema, mareo al levantarse, pérdida involuntaria de 7 kg, náuseas matutinas y avidez intensa por sal. Dos médicos previos le dijeron que todo era estrés sin pedir electrolitos. En urgencias tiene TA 86/54 mmHg, sodio 129 mEq/L, potasio 5.4 mEq/L e hiperpigmentación en pliegues palmares. ¿Qué error cognitivo ocurrió y cuál es el gran imitador orgánico?",
                    [
                        "Prevención cuaternaria exitosa; se trata de un trastorno de síntomas somáticos clásico",
                        "Efecto Ulises; se trata de una fibromialgia refractaria",
                        "Cierre prematuro psiquiátrico (sesgo de anclaje en ansiedad previa); el cuadro corresponde a insuficiencia suprarrenal primaria (enfermedad de Addison)",
                        "Sobrediagnóstico; basta reforzar hidratación oral sin estudios hormonales",
                    ],
                    2,
                    "El antecedente psiquiátrico jamás excluye enfermedad orgánica grave: pérdida ponderal, hipotensión, hiponatremia, hiperkalemia e hiperpigmentación son banderas rojas clásicas de enfermedad de Addison.",
                ),
                preg(
                    "Una paciente de 44 años con diagnóstico confirmado de fibromialgia y trastorno de síntomas somáticos ha acudido 9 veces a urgencias en los últimos 6 meses por picos de dolor difuso, acumulando 4 tomografías normales y prescripción progresiva de tramadol y clonazepam. ¿Cuál intervención estructural de Medicina Interna tiene mayor respaldo para romper este ciclo?",
                    [
                        "Indicarle que acuda únicamente a consulta cuando presente una crisis insoportable",
                        "Duplicar la dosis de tramadol y añadir oxicodona de rescate para evitar visitas a urgencias",
                        "Referirla simultáneamente a reumatología, neurología, cardiología y gastroenterología sin un médico coordinador",
                        "Establecer un único internista coordinador con consultas programadas a intervalos fijos (cada 4–6 semanas), iniciar desprescripción gradual de opioide/benzodiacepina y combinar TCC con duloxetina o amitriptilina y metas funcionales",
                    ],
                    3,
                    "Las citas programadas a intervalos fijos con un solo médico coordinador desacoplan la atención de las crisis agudas, reducen urgencias y pruebas innecesarias y permiten una rehabilitación y desprescripción seguras.",
                ),
                preg(
                    "Al entregar los resultados completamente normales de un estudio completo por fatiga y dolor crónico a un paciente de 48 años, ¿cuál de las siguientes formulaciones comunicacionales se alinea mejor con la evidencia en manejo empático centrado en el paciente?",
                    [
                        "'Sus síntomas son completamente reales y sé cuánto han limitado su vida; la excelente noticia es que estos estudios descartan cáncer o daño inflamatorio, y ahora podemos trabajar sobre la hipersensibilidad del sistema nervioso con metas claras y citas programadas'",
                        "'Todos sus análisis están perfectos, así que usted no tiene absolutamente nada y no requiere volver a Medicina Interna'",
                        "'Como no encontramos ninguna lesión orgánica, su problema es puramente psicológico y debe tratarlo exclusivamente con el psiquiatra'",
                        "'No sé qué tiene, pero si quiere podemos repetir la resonancia y pedir treinta anticuerpos nuevos el próximo mes'",
                    ],
                    0,
                    "Validar el sufrimiento, encuadrar lo normal como noticia protectora, ofrecer un modelo fisiológico comprensible y comprometerse a un seguimiento estructurado maximiza la alianza terapéutica.",
                ),
                preg(
                    "Una mujer de 36 años con dolor musculoesquelético generalizado sin artritis, rash ni alteraciones hematológicas presenta un resultado externo de ANA 1:80 con patrón nuclear moteado fino denso (anti-DFS70 positivo) y anti-dsDNA/ENA negativos. ¿Cuál es la conducta correcta del internista?",
                    [
                        "Iniciar hidroxicloroquina y prednisona por lupus eritematoso sistémico temprano",
                        "Explicar que el patrón anti-DFS70 a título bajo sin signos clínicos es un hallazgo frecuente en personas sanas que incluso se asocia negativamente a conectivopatía sistémica, evitando inmunosupresión y sobrediagnóstico",
                        "Solicitar biopsia renal percutánea preventiva para descartar nefritis lúpica silenciosa",
                        "Repetir el panel de ANA mensualmente hasta que se negativice",
                    ],
                    1,
                    "Los anticuerpos anti-DFS70 aislados son el patrón típico de falsos positivos de ANA en individuos sanos sin enfermedad autoinmune; reconocerlo previene iatrogenia esteroidea grave.",
                ),
                preg(
                    "Un paciente de 31 años con encefalomielitis miálgica/síndrome de fatiga crónica (EM/SFC) bien documentada tras una infección viral presenta empeoramiento severo de fatiga, disfunción cognitiva y mialgias durante 72 horas cada vez que intenta caminar 30 minutos (malestar posesfuerzo). ¿Qué recomendación de rehabilitación es la adecuada?",
                    [
                        "Imponer un programa rígido de ejercicio aeróbico incremental ignorando las recaídas posteriores",
                        "Indicar reposo absoluto en cama permanente sin seguimiento",
                        "Aplicar gestión personalizada de energía (pacing) respetando su umbral de malestar posesfuerzo, junto a manejo de intolerancia ortostática, higiene del sueño y apoyo psicológico",
                        "Administrar pulsos mensuales de metilprednisolona intravenosa",
                    ],
                    2,
                    "En EM/SFC con malestar posesfuerzo (PEM), los programas rígidos de ejercicio incremental provocan recaídas clínicas significativas; el pacing adaptado es el enfoque recomendado por guías actuales.",
                ),
                preg(
                    "Durante una consulta larga con un paciente con síntomas somáticos complejos que expresa rabia porque 'ningún médico me resuelve nada en dos años', notas en ti mismo irritación intensa y el impulso de terminar la consulta rápido pidiendo una interconsulta innecesaria. ¿Cuál es la aplicación más madura del concepto de contratransferencia y habilidades NURSE?",
                    [
                        "Confrontar al paciente señalándole que su actitud hostil impide que los médicos lo ayuden",
                        "Ceder y ordenar tres estudios caros innecesarios únicamente para acabar la consulta en 5 minutos",
                        "Dar por concluida la relación médico-paciente de inmediato sin explicar motivos",
                        "Reconocer internamente tu propia frustración como señal de la complejidad del caso, respirar y responder con empatía estructurada ('entiendo que dos años sin respuestas claras resulten profundamente frustrantes; quiero revisar juntos un plan paso a paso')",
                    ],
                    3,
                    "La autorregulación de la contratransferencia combinada con el nombramiento empático de la emoción (NURSE) desescala la tensión en minutos y evita conductas defensivas iatrogénicas.",
                ),
            ],
            "caso": {
                "titulo": "Consulta Externa R3: desarmando una cascada diagnóstica con rigor y empatía",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 39 años acude a tu consulta de Medicina Interna con una carpeta gruesa de estudios del último año por fatiga crónica, dolor difuso en cuello, espalda y piernas, mareo ocasional y hormigueo intermitente en manos. Ha visitado cinco médicos y trae tres biometrías, PFH, creatinina, TSH, HbA1c, ECG, ecocardiograma y una RM cerebral normales, además de un ANA 1:80 (patrón DFS70) pedido en un laboratorio privado que le causó pánico de tener lupus. La exploración física completa no muestra sinovitis, lesiones cutáneas, déficit motor, alteración sensitiva objetiva ni hipotensión ortostática; refiere insomnio severo y agotamiento emocional. ¿Cuál es tu primer paso clínico más seguro?",
                        "opciones": [
                            {"t": "Revisar detenidamente los estudios previos para evitar duplicaciones, verificar que se hayan descartado grandes imitadores pertinentes (ej. ferritina, vitamina B12, calcio, serología celíaca si hay síntomas GI, tamizaje de depresión/sueño), explicar con claridad el valor bayesiano benigno del ANA 1:80 DFS70 y pactar un plan acotado con fecha de cierre", "ok": True, "ir": "n2", "fb": "Excelente equilibrio R3: aseguras no omitir imitadores tratables (como ferropenia o déficit de B12), desactivas el miedo al ANA falso positivo y evitas una nueva cascada de pruebas."},
                            {"t": "Solicitar inmediatamente un panel de 20 autoanticuerpos, PET-TC corporal total y electromiografía de cuatro extremidades para tranquilizarla", "ok": False, "ir": "n1", "fb": "Error de prevención cuaternaria: en probabilidad pretest muy baja, una batería masiva disparará incidentalomas y falsos positivos que agravarán la ansiedad y la iatrogenia."},
                            {"t": "Decirle de entrada que sus estudios previos ya prueban que no tiene nada médico y darle alta inmediata a psiquiatría", "ok": False, "ir": "n1", "fb": "Doble error: no verificaste imitadores básicos no evaluados (ferritina/B12/calcio) y la invalidación abrupta destruye la alianza terapéutica."},
                        ],
                    },
                    "n2": {
                        "texto": "Los pocos estudios focalizados faltantes (ferritina, B12, calcio, perfil tiroideo completo y cortisol matutino) resultan completamente normales. Al regresar a consulta la paciente rompe en llanto y te dice: 'Ya sabía que todo iba a salir normal; todos los doctores creen que estoy loca y yo cada día me siento peor y no puedo ni trabajar bien'. ¿Cuál respuesta comunicacional y explicativa es la más terapéutica?",
                        "opciones": [
                            {"t": "Responder: 'Señora, tranquilícese, si los exámenes están normales debería estar feliz porque no está enferma'", "ok": False, "ir": "n2", "fb": "Invalidación clásica que minimiza su sufrimiento real y la empuja a buscar otro médico o terapias no validadas."},
                            {"t": "Aplicar NURSE: validar su sufrimiento y frustración ('sus síntomas son completamente reales y entiendo lo abrumador que es llevar un año así'), encuadrar los resultados normales como una gran noticia que descarta daño inflamatorio o cáncer, y explicar con claridad la sensibilización central y su vínculo con el sueño y el estrés fisiológico", "ok": True, "ir": "n3", "fb": "Comunicación clínica magistral: validas sin patologizar, ofreces un modelo neurobiológico comprensible y abres la puerta al tratamiento activo."},
                            {"t": "Prescribir un ciclo empírico de prednisona 20 mg/día más tramadol para demostrarle que le crees", "ok": False, "ir": "n2", "fb": "Iatrogenia grave: nunca se 'valida' a un paciente prescribiendo esteroides ni opioides sin indicación objetiva."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente se siente escuchada por primera vez y acepta trabajar contigo en un plan de recuperación funcional de fibromialgia/dolor nociplástico y trastorno de síntomas somáticos. También te pregunta si tendrá que ir a urgencias cada vez que le duela más y si la dejarás de ver si acude a psicología. ¿Qué plan longitudinal estableces?",
                        "opciones": [
                            {"t": "Dejar consulta abierta solo 'si empeora mucho' y cerrar su seguimiento en Medicina Interna una vez que inicie terapia psicológica", "ok": False, "ir": "n3", "fb": "Dejar citas 'por razón necesaria' refuerza las crisis para acceder al médico y el alta simultánea se percibe como abandono."},
                            {"t": "Asumir el rol de médico internista coordinador con consultas programadas fijas cada 4 semanas (independientes del nivel de dolor), fijar metas funcionales concretas (sueño y caminata progresiva), iniciar duloxetina o amitriptilina a dosis bajas explicando su acción neuromoduladora, coordinar TCC colaborativa y acordar una red de seguridad clara de signos de alarma", "ok": True, "ir": "fin", "fb": "Plan longitudinal de oro basado en evidencia: citas fijas, coordinador único, tratamiento multimodal racional y red de seguridad honesta."},
                            {"t": "Iniciar clonazepam cada 8 horas más pregabalina a dosis máxima y citar en 8 meses", "ok": False, "ir": "n3", "fb": "Las benzodiacepinas crónicas aumentan dependencia, somnolencia y caídas sin tratar el mecanismo del dolor nociplástico, y un intervalo de 8 meses impide acompañar la evolución."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Consulta compleja culminada con maestría R3. Protegiste a la paciente de una cascada de sobrediagnóstico sin omitir imitadores orgánicos, desactivaste la invalidación mediante comunicación empática NURSE y construiste un plan longitudinal centrado en recuperación funcional.",
                    },
                },
            },
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(3, build_lessons(), anio="R3")
