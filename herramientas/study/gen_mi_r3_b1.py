"""Generador de Medicina Interna R3 Bloque 1: Medicina Crítica para el Internista.
Produce apps/study/galeria/mi-r3-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en mi.json (1,860–2,080 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from mi_helpers import card, fig_png, fig_svg, preg, save_mi_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "mi-r3-b1-svg-choque",
        "Choque avanzado, fenotipos hemodinámicos y soporte vasoactivo",
        "4 perfiles · Respuesta a volumen (PLR/VPP/VExUS) · Lactato y TLC · Norepinefrina/Vasopresina · SCAI",
        [
            ("4 Perfiles", "Distributivo, cardiogénico, hipovolémico y obstructivo", "Ecografía focalizada (RUSH) y gasto cardiaco separan bajo flujo (cardiogénico/hipovolémico/obstructivo) de vasodilatación (distributivo con RVS bajas)."),
            ("Respuesta Volumen", "Solo ~50 % responde: prioriza índices dinámicos", "PLR (+>=10 % en VTI/VS), VPP/VVS (>=12-13 % con VMI controlada sin arritmias) y oclusión teleespiratoria superan a la PVC. VExUS detecta congestión venosa."),
            ("Perfusión Tisular", "ANDROMEDA-SHOCK, brecha Pv-aCO2 y SvcO2", "Combina llenado capilar (<=3 s c/30 min) y depuración de lactato. Pv-aCO2 >6 mmHg indica flujo inadecuado para lavar CO2; SvO2 baja señala extracción aumentada."),
            ("Vasoactivos/SMC", "Norepinefrina 1a línea, vasopresina y fenotipo SCAI", "Meta PAM >=65 mmHg; agrega vasopresina 0.03 U/min si NE >=0.25-0.5 mcg/kg/min. En choque cardiogénico: dobutamina/milrinona, revascularización y SMC selectivo."),
        ],
        nota="Administrar volumen a un paciente no respondedor aumenta mortalidad por congestión orgánica: evalúa precarga, perfusión y congestión en cada ciclo.",
    )
    write_clinical_svg(
        "mi-r3-b1-svg-vmi-sdra",
        "Ventilación mecánica invasiva, protección pulmonar y SDRA",
        "Ecuación de movimiento · Vt 4-8 mL/kg PBW · Pmeseta <=30 / ΔP <15 · Prono PROSEVA · ECMO y destete",
        [
            ("Mecánica VMI", "Ppico - Pmeseta (resistencia) y ΔP (distensibilidad)", "Pausa inspiratoria separa resistencia de vía aérea (Ppico - Pmeseta >5 cmH2O) de distensibilidad estática (Vt/[Pmeseta - PEEP]). Vigila auto-PEEP y asincronías."),
            ("Protección SDRA", "Definición Global 2024, ARMA y poder mecánico", "Vt 6 mL/kg peso predicho (4-8), Pmeseta <=30 cmH2O, ΔP <15 cmH2O y SpO2 92-96 %. Evita maniobras de reclutamiento escalonadas agresivas (ensayo ART)."),
            ("Hipoxemia Grave", "Prono >=16 h (PROSEVA), BNM selectivo y VV-ECMO", "Si PaO2/FiO2 <150 mmHg: prono precoz >=16 h/día y balance hídrico conservador (FACTT). Evalúa VV-ECMO con criterios EOLIA (<50 >3 h, <80 >6 h o pH <7.25)."),
            ("Destete Seguro", "Tamizaje diario, PRE con PSV baja y fuga del globo", "PRE 30-120 min (PSV 5-8 cmH2O o tubo T), RSBI <105, tos eficaz y prueba de fuga en riesgo de edema laríngeo. Usa CNAF/VMNI preventiva pos-extubación en alto riesgo."),
        ],
        nota="La ventilación mecánica no cura el SDRA: compra tiempo evitando la lesión inducida por el ventilador (VILI) hasta que se resuelva la causa desencadenante.",
    )
    write_clinical_svg(
        "mi-r3-b1-svg-sepsis-dom",
        "Sepsis refractaria y disfunción orgánica múltiple (DOM)",
        "SIC/CID (ISTH) · Miocardiopatía séptica · Hidrocortisona (SCCM 2024) · SA-AKI/TRR · Control de foco",
        [
            ("SIC y CID", "Inmunotrombosis, puntajes ISTH y diferenciales", "SIC >=4 (TP-INR, plaquetas, SOFA) precede a CID manifiesta (>=5). Trata la sepsis; transfunde plaquetas solo si sangrado o <10,000/µL. Descarta PTT y HIT."),
            ("Miocardiopatía", "Disfunción biventricular reversible en 7-10 días", "Hipocinesia VI/VD difusa en ecocardiografía sin territorio coronario único. Evita sobrecarga de volumen y exceso de catecolaminas; dobutamina si bajo gasto."),
            ("Esteroides CIRCI", "ADRENAL, APROCCHSS y Guía SCCM 2024", "Hidrocortisona 200 mg/día IV (50 mg c/6 h o infusión continua) +/- fludrocortisona 50 mcg/d en choque refractario a vasopresores. Sin beneficio de vitamina C (LOVIT)."),
            ("Soporte Integrado", "STARRT-AKI, fluidos restrictivos y control de foco", "Control anatómico de foco <=6-12 h. No iniciar TRR precoz sin urgencia (K+, pH, edema refractario). Balance conservador posreanimación (CLASSIC) y glucemia 140-180 mg/dL."),
        ],
        nota="En choque séptico refractario, cada hora sin control de foco o antimicrobiano activo amplifica la endoteliopatía y acelera la disfunción orgánica múltiple.",
    )
    write_clinical_svg(
        "mi-r3-b1-svg-abcdef-uci",
        "Paquete ABCDEF, analgesia-sedación, delirium y nutrición en UCI",
        "BPS/CPOT · RASS 0 a -2 · CAM-ICU · Prevención ICUAW · Nutrición enteral temprana y realimentación",
        [
            ("Paquete ABCDEF", "Analgesia primero, SAT+SBT y familia (letra F)", "A: dolor (BPS/CPOT); B: despertar + respiración espontánea; C: sedación ligera RASS 0 a -2 sin benzodiacepinas; D: delirium; E: movilización; F: familia."),
            ("Delirium UCI", "Predominio hipoactivo, CAM-ICU y MIND-USA", "Tamizar c/turno con CAM-ICU. Tratar causas reversibles, sueño y reorientación. Haloperidol/antipsicóticos NO acortan delirium ni mortalidad (MIND-USA/AID-ICU)."),
            ("ICUAW y PICS", "Miopatía/polineuropatía crítica y escala MRC <48", "Controlar hiperglucemia, limitar esteroides/BNM y movilizar precozmente con límites de seguridad (TEAM). El síndrome pos-UCI impacta esfera física, cognitiva y mental."),
            ("Nutrición UCI", "Enteral <24-48 h, proteínas moderadas y fósforo", "Iniciar NE trófica tras estabilizar choque; evitar sobrealimentación inicial y dosis proteicas extremas en LRA (EFFORT). Vigilar fósforo/K+/Mg2+/tiamina por realimentación."),
        ],
        nota="Sedación profunda e inmovilización prolongada son lesiones iatrogénicas evitables: el paquete ABCDEF reduce mortalidad, días de ventilación y secuelas cognitivas.",
    )
    write_clinical_svg(
        "mi-r3-b1-svg-rcp-posparo",
        "RCP avanzada (ACLS), causas reversibles y cuidados posparo",
        "RCP alta calidad · Hs y Ts · Estabilización pos-RCE · Prevención de fiebre (TTM2) · Neuropronóstico >=72 h",
        [
            ("ACLS Calidad", "Compresiones 100-120/min, desfibrilación y fármacos", "5-6 cm, retroceso completo, CCF >80 %, ETCO2 >10 mmHg. FV/TVsp: descarga precoz + adrenalina tras 2a descarga + amiodarona/lidocaína. AESP/asistolia: adrenalina inmediata."),
            ("Hs, Ts y eCPR", "Búsqueda dirigida sin pausas >10 s en compresiones", "Hipovolemia, Hipoxia, Hidrogeniones, Hipo/hiperK+, Hipotermia; Neumotórax a Tensión, Taponamiento, Toxinas, Trombosis coronaria/pulmonar. Considerar eCPR en refractario."),
            ("Estabilidad RCE", "SpO2 92-98 %, PaCO2 35-45, PAM >=65 y cateterismo", "Evitar hiperoxia e hipocapnia (TAME). Coronariografía urgente en IAMCEST; en no-IAMCEST estable diferir (COACT/TOMAHAWK). Prevenir fiebre <=37.5 °C >=72 h (TTM2)."),
            ("Neuropronóstico", "Multimodal >=72 h pos-RCE sin confusores", "Esperar >=72 h sin sedantes. >=2 criterios ERC/ESICM: ausencia bilateral pupilar/corneal, N20 ausente en PESS, EEG maligno, NSE >60 a 48-72 h, mioclono precoz o lesión difusa TC/RM."),
        ],
        nota="La supervivencia con buen desenlace neurológico depende de compresiones ininterrumpidas, corrección de la causa reversible y evitar la neuropronosticación prematura.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Choque avanzado y monitoreo hemodinámico
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b1-choque-monitoreo-hemodinamico",
            "numero": 1,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Choque avanzado y monitoreo hemodinámico",
            "subtitulo": "Diferenciación de choque distributivo, cardiogénico, hipovolémico y obstructivo; vasopresores, inotrópicos y respuesta a volumen",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Perfiles hemodinámicos del choque (SCAI), respuesta dinámica a volumen (PLR/VPP/VExUS), perfusión tisular (ANDROMEDA-SHOCK) y escalamiento de vasopresores e inotrópicos",
            "preguntaInicial": "Un varón de 67 años con neumonía grave y cardiopatía isquémica previa persiste con PAM de 58 mmHg, lactato de 5.1 mmol/L, llenado capilar de 5 segundos y Pv-aCO2 de 9 mmHg pese a 30 mL/kg de cristaloides y norepinefrina a 0.35 mcg/kg/min: ¿cómo distingues un componente cardiogénico o congestivo sobreañadido, evalúas la respuesta real a volumen y escalas la terapia vasoactiva e inotrópica?",
            "resumen": {
                "intro": "El choque circulatorio es un síndrome de disoxia celular por aporte de oxígeno insuficiente o utilización tisular alterada, independientemente de la presión arterial aislada. Para el residente de tercer año de Medicina Interna, el desafío reside en fenotipificar con rapidez los choques puros y mixtos, evitar la sobrecarga hídrica iatrogénica mediante variables dinámicas y ecografía crítica, interpretar marcadores multimodales de perfusión y titular con precisión vasopresores, inotrópicos y soporte mecánico circulatorio.",
                "secciones": [
                    {
                        "titulo": "Taxonomía hemodinámica del choque, fisiología DO2/VO2 y estadios SCAI",
                        "rotulos": [
                            "Disoxia celular y gasto cardiaco",
                            "Cuatro perfiles clásicos y mixtos",
                            "Clasificación SCAI A–E",
                            "Ecografía RUSH al pie de cama",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-choque",
                            "Síntesis clínica de los perfiles de choque, evaluación dinámica de precarga, perfusión tisular y escalamiento vasoactivo.",
                        ),
                        "puntos": [
                            "El choque refleja un desequilibrio crítico entre el aporte sistémico de oxígeno (DO2 = gasto cardiaco × contenido arterial de O2) y el consumo metabólico tisular (VO2). La hipotensión arterial (PAS <90 o PAM <65 mmHg) es un signo frecuente pero no indispensable: en el choque críptico la vasoconstricción compensatoria sostiene temporalmente la presión mientras progresan la oliguria, la encefalopatía, el moteado cutáneo y la hiperlactatemia.",
                            "Fisiopatológicamente existen cuatro categorías mayores: distributivo (séptico, anafiláctico, neurogénico o vasoplejía posquirúrgica, con resistencias vasculares sistémicas bajas y gasto cardiaco alto o inapropiadamente normal), hipovolémico (precarga baja y RVS altas), cardiogénico (gasto bajo, presiones de llenado elevadas y RVS altas) y obstructivo (neumotórax a tensión, taponamiento cardiaco o TEP masiva). En pacientes pluripatológicos de UCI predominan los choques mixtos que exigen reevaluación seriada.",
                            "En el choque cardiogénico, la clasificación SCAI (estadios A en riesgo, B inicio, C clásico con hipoperfusión que requiere soporte, D deterioro refractario y E extremo en paro o soporte masivo) predice mortalidad intrahospitalaria con alta discriminación. Identificar tempranamente la transición del estadio B al C y la presencia de modificador A (paro cardiaco) activa al equipo multidisciplinario de choque antes de que se instaure falla orgánica irreversible.",
                            "La ecografía crítica focalizada bajo el protocolo RUSH ('bomba, tanque y tuberías') permite diferenciar los cuatro fenotipos en menos de cinco minutos al pie de cama: evalúa contractilidad biventricular, derrame pericárdico con colapso diastólico derecho, diámetro y colapsabilidad de vena cava inferior, deslizamiento pleural y líneas B pulmonares, además de líquido libre peritoneal o trombosis venosa proximal.",
                        ],
                    },
                    {
                        "titulo": "Respuesta a volumen, índices dinámicos y congestión venosa (VExUS)",
                        "rotulos": [
                            "Curva de Frank-Starling",
                            "PLR y oclusión teleespiratoria",
                            "VPP, VVS y sus limitaciones",
                            "Ultrasonido venoso VExUS",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Algoritmo visual de evaluación hemodinámica avanzada: diferenciación de choque, respuesta a precarga y escalamiento de soporte.",
                        ),
                        "puntos": [
                            "Aproximadamente la mitad de los pacientes hemodinámicamente inestables no aumentan su volumen sistólico tras un bolo de líquidos, situándose en la porción plana de la curva de Frank-Starling. Las presiones estáticas de llenado (PVC y presión de oclusión pulmonar) carecen de valor predictivo fiable para respuesta a precarga; administrar volumen sin demostrar precarga-dependencia incrementa edema pulmonar, hipertensión intraabdominal y mortalidad.",
                            "La elevación pasiva de piernas (PLR) moviliza de forma reversible cerca de 300 mL de sangre venosa hacia las cavidades derechas sin aportar agua libre: un incremento >=10 % del gasto cardiaco o de la integral velocidad-tiempo en el tracto de salida ventricular izquierdo (VTI-TSVI) identifica respondedores incluso en arritmias o ventilación espontánea. La prueba de oclusión teleespiratoria de 15 segundos (>=5 % en gasto) ofrece una alternativa rápida en pacientes ventilados.",
                            "La variación de la presión de pulso (VPP) y del volumen sistólico (VVS) superiores a 12–13 % predicen respuesta a volumen solo cuando se cumplen cuatro requisitos estrictos: ventilación mecánica controlada sin esfuerzo inspiratorio, volumen corriente >=8 mL/kg, ritmo sinusal regular y distensibilidad pulmonar conservada sin hipertensión intraabdominal. Ante ventilación protectora con Vt de 6 mL/kg, una prueba de reto de volumen corriente (subir transitoriamente a 8 mL/kg) mejora su rendimiento.",
                            "Responder a volumen no equivale siempre a necesitar líquidos si coexiste congestión venosa grave. El sistema VExUS integra una vena cava inferior dilatada (>=2 cm) con patrones Doppler pulsado en venas hepáticas, vena porta (pulsatilidad >=30–50 %) y venas interlobares renales (flujo monofásico); un grado 2 o 3 alerta sobre hipertensión venosa sistémica que compromete la perfusión renal y exige limitar cristaloides.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente ventilado con SDRA (Vt 6 mL/kg, fibrilación auricular con FC 115 lpm y PVC de 7 mmHg) tiene PAM de 60 mmHg. ¿Por qué no debes guiar líquidos con VPP ni PVC, y qué maniobra elegirías?",
                            "respuesta": "La PVC estática no predice respuesta a volumen y la VPP pierde validez por fibrilación auricular y volumen corriente bajo (6 mL/kg). La maniobra de elección es la elevación pasiva de piernas (PLR) midiendo el cambio en VTI-TSVI por ecocardiografía o gasto cardiaco continuo (positiva si sube >=10 %).",
                        },
                    },
                    {
                        "titulo": "Perfusión tisular multimodal y monitoreo hemodinámico invasivo",
                        "rotulos": [
                            "Llenado capilar y lactato",
                            "SvcO2 y brecha Pv-aCO2",
                            "Cociente Pv-aCO2/Ca-vO2",
                            "Termodilución y Swan-Ganz",
                        ],
                        "puntos": [
                            "La reanimación guiada por metas de perfusión periférica ganó respaldo sólido tras el ensayo ANDROMEDA-SHOCK: normalizar el tiempo de llenado capilar (<=3 segundos, evaluado cada 30 minutos) resultó al menos comparable —y con menor disfunción orgánica y menor balance hídrico a 72 horas— frente a la estrategia basada exclusivamente en depuración de lactato. Recuerda que el lactato también se eleva por estímulo beta-2 adrenérgico, insuficiencia hepática o déficit de tiamina.",
                            "La saturación venosa central de oxígeno (SvcO2 <70 %) refleja extracción aumentada por gasto cardiaco insuficiente, anemia severa o hipoxemia; sin embargo, en sepsis avanzada puede ser normal o alta (>80 %) por cortocircuitos microcirculatorios y disfunción mitocondrial. En ese escenario la brecha venosa-arterial de dióxido de carbono (Pv-aCO2 >6 mmHg) desenmascara un flujo sanguíneo insuficiente para depurar el CO2 tisular.",
                            "El cociente respiratorio subrogado Pv-aCO2 / Ca-vO2 (>1.4 a 1.8 mmHg/mL) diferencia hipoxia tisular anaeróbica verdadera de causas no hipóxicas de hiperlactatemia: cuando se eleva simultáneamente con lactato alto indica producción anaeróbica de CO2 por metabolismo anaerobio y justifica optimizar el aporte de oxígeno, evitando perseguir lactatos persistentes cuando el metabolismo aeróbico ya se restableció.",
                            "En choques refractarios o mixtos el monitoreo avanzado orienta cada intervención: la termodilución transpulmonar (PiCCO/VolumeView) estima índice cardiaco, volumen telediastólico global y agua pulmonar extravascular (EVLWI), mientras que el catéter de arteria pulmonar (Swan-Ganz) cobra valor específico en choque cardiogénico grave, hipertensión pulmonar o falla ventricular derecha para cuantificar presión pulmonar, cuña, índice de potencia cardiaca (CPO <0.6 W) e índice de pulsatilidad arterial pulmonar (PAPi <0.9).",
                        ],
                    },
                    {
                        "titulo": "Vasopresores avanzados, metas de presión y rescate en vasoplejía",
                        "rotulos": [
                            "Norepinefrina y vía periférica",
                            "Vasopresina temprana fija",
                            "Epinefrina y angiotensina II",
                            "Metas individualizadas de PAM",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-choque",
                            "Escalamiento escalonado de catecolaminas, vasopresores no adrenérgicos y metas de presión arterial media.",
                        ),
                        "puntos": [
                            "La norepinefrina es el vasopresor de primera elección en casi todos los tipos de choque con hipotensión severa por su potente agonismo alfa-1 con moderado soporte beta-1 y menor riesgo arritmogénico que dopamina o epinefrina. Para no demorar la recuperación de la PAM, puede iniciarse de forma segura a través de una vía venosa periférica proximal bien verificada (>=20G) durante horas mientras se obtiene acceso venoso central.",
                            "Cuando los requerimientos de norepinefrina alcanzan 0.25–0.5 mcg/kg/min, añadir vasopresina a dosis fija (0.03 unidades/min) ejerce un efecto ahorrador de catecolaminas mediante receptores V1 vasculares, preserva la resistencia arteriolar eferente renal y reduce la incidencia de fibrilación auricular sin incrementar isquemia mesentérica a dosis estándar (evidencia de VASST y VANISH). No debe titularse por encima de 0.04 U/min.",
                            "La epinefrina constituye una opción de segunda o tercera línea cuando coexiste bradicardia o componente inotrópico bajo, aunque induce hiperlactatemia metabólica beta-2 y taquiarritmias. En choque distributivo refractario con sobrecarga adrenérgica, la angiotensina II (ensayo ATHOS-3) eleva eficazmente la PAM en pacientes con alta actividad de renina; el azul de metileno (1–2 mg/kg) inhibe la guanilato ciclasa en vasoplejía grave pero conlleva riesgo de síndrome serotoninérgico si hay ISRS.",
                            "La meta inicial estándar es PAM >=65 mmHg. El ensayo SEPSISPAM demostró que perseguir 80–85 mmHg no reduce mortalidad y aumenta fibrilación auricular, aunque disminuyó la necesidad de diálisis en hipertensos crónicos; por su parte, el ensayo 65 Trial sugirió que en mayores de 65 años permitir 60–65 mmHg reduce exposición a vasopresores sin exceso de mortalidad. Individualiza siempre según perfusión renal y neurológica.",
                        ],
                    },
                    {
                        "titulo": "Inotrópicos, choque cardiogénico y soporte mecánico circulatorio",
                        "rotulos": [
                            "Dobutamina frente a milrinona",
                            "Revascularización CULPRIT-SHOCK",
                            "IABP, Impella y VA-ECMO",
                            "Falla ventricular derecha",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Integración de soporte inotrópico, manejo del choque cardiogénico por estadios SCAI y dispositivos mecánicos.",
                        ),
                        "puntos": [
                            "Ante evidencia objetiva de hipoperfusión con bajo gasto cardiaco y presiones de llenado adecuadas, la dobutamina (2.5–10 mcg/kg/min) es el inotrópico inicial habitual por su vida media corta y titulación ágil. El ensayo DOREMI mostró que milrinona (inhibidor de fosfodiesterasa-3) no difiere en mortalidad ni arritmias frente a dobutamina, resultando útil en pacientes con betabloqueo previo o hipertensión pulmonar, aunque su eliminación renal y vasodilatación prolongada requieren cautela.",
                            "En el choque cardiogénico secundario a infarto agudo de miocardio, la revascularización coronaria temprana es la intervención que más impacta la supervivencia. El ensayo CULPRIT-SHOCK estableció que intervenir inicialmente solo la arteria culpable (con revascularización diferida de vasos no culpables) reduce mortalidad y requerimiento de terapia de reemplazo renal a 30 días en comparación con la intervención multivaso inmediata.",
                            "El soporte mecánico circulatorio (SMC) temporal debe seleccionarse según la anatomía y el ensayo clínico: el balón de contrapulsación intraaórtico no redujo mortalidad en choque por infarto (IABP-SHOCK II) y queda reservado para complicaciones mecánicas; la bomba microaxial Impella CP disminuyó mortalidad a 180 días en IAMCEST sin coma posparo en DanGer Shock (a costa de sangrado e isquemia de extremidad); mientras que el VA-ECMO rutinario temprano no redujo mortalidad global en ECLS-SHOCK, reservándose para choque refractario biventricular o paro.",
                            "La falla ventricular derecha aguda exige una estrategia opuesta a la del ventrículo izquierdo: evita tanto la hipovolemia como la sobrecarga de volumen que desplaza el septo interventricular hacia la izquierda (interdependencia ventricular), reduce la poscarga pulmonar corrigiendo hipoxemia, hipercapnia y acidosis, mantiene PAM alta con norepinefrina o vasopresina para preservar la perfusión coronaria derecha y emplea inodilatadores o vasodilatadores pulmonares inhalados si persiste bajo gasto.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente con IAMCEST inferior e infarto de ventrículo derecho desarrolla hipotensión (PAM 54 mmHg), ingurgitación yugular, pulmones limpios y PVC de 19 mmHg. Tras 1,000 mL de salino empeora la presión arterial. ¿Cuál es la explicación fisiopatológica y la conducta inmediata?",
                            "respuesta": "El exceso de precarga sobredistiende el ventrículo derecho y desvía el tabique hacia el ventrículo izquierdo (interdependencia ventricular), reduciendo aún más el gasto sistémico. Debe suspenderse el volumen, iniciar norepinefrina para restaurar perfusión coronaria derecha, revascularizar urgentemente la arteria culpable y considerar inotrópico o diuresis guiada si persiste congestión.",
                        },
                    },
                    {
                        "titulo": "Choque obstructivo, hemorrágico masivo y modelo ROSE de fluidos",
                        "rotulos": [
                            "Descompresión en obstructivo",
                            "Reanimación hemostática 1:1:1",
                            "Modelo bifásico ROSE",
                            "Desescalamiento vasoactivo",
                        ],
                        "puntos": [
                            "El choque obstructivo responde exclusivamente a la liberación mecánica de la causa y empeora rápidamente si se retrasa por estudios innecesarios: descompresión torácica inmediata en neumotórax a tensión, pericardiocentesis guiada por ecografía en taponamiento cardiaco (manteniendo ventilación espontánea hasta drenar si es posible) y trombólisis sistémica o trombectomía en tromboembolia pulmonar de alto riesgo con inestabilidad sostenida.",
                            "En el choque hemorrágico masivo el objetivo es la reanimación hemostática controlada: activa el protocolo de transfusión masiva balanceada en relación cercana a 1:1:1 (eritrocitos, plasma fresco congelado y plaquetas), administra ácido tranexámico temprano (<=3 horas desde el sangrado en trauma/posparto), limita cristaloides para evitar coagulopatía dilucional, corrige activamente hipocalcemia (Ca ionizado >1.1 mmol/L) e hipotermia, y asegura control quirúrgico o endoscópico definitivo.",
                            "El modelo conceptual ROSE ordena la fluidoterapia a lo largo del tiempo en cuatro fases: Resucitación (bolos rápidos guiados por respuesta dinámica), Optimización (titular volumen fino en zona de incertidumbre), Estabilización (balance neutro, evitando líquidos de mantenimiento innecesarios) y Evacuación o deresucitación (balance negativo activo con diuréticos o ultrafiltración cuando el paciente está estable y presenta sobrecarga congestiva).",
                            "El destete de vasopresores comienza una vez resuelta la hipoperfusión tisular y con PAM estable: en pacientes tratados con norepinefrina más vasopresina, los estudios observacionales sugieren menor hipotensión de rebote al reducir primero la norepinefrina hasta dosis bajas antes de suspender la vasopresina, aunque debe individualizarse según la respuesta de frecuencias cardiacas y perfusión digital.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Perfiles hemodinámicos y soporte dirigido en choque avanzado",
                    "columnas": ["Tipo de choque", "GC / RVS / Precarga", "Pista ecográfica (RUSH)", "Intervención pivote"],
                    "filas": [
                        ["Distributivo (séptico)", "GC ↑ o normal / RVS ↓↓ / Precarga variable", "VI hiperdinámico, VCI colapsable o variable", "Antibiótico <1 h, control foco, NE ± vasopresina"],
                        ["Cardiogénico", "GC ↓↓ / RVS ↑↑ / Precarga ↑↑", "VI hipocinético, líneas B difusas, VCI pletórica", "Revascularización, dobutamina/milrinona, SMC selectivo"],
                        ["Hipovolémico", "GC ↓↓ / RVS ↑↑ / Precarga ↓↓", "VI 'besando paredes', VCI colapsada, líquido libre", "Control sangrado, transfusión 1:1:1 o cristaloides balanceados"],
                        ["Obstructivo", "GC ↓↓ / RVS ↑↑ / Precarga derecha ↑", "Derrame con colapso VD, VD dilatado o sin sliding", "Pericardiocentesis, descompresión pleural o trombólisis TEP"],
                    ],
                },
                "banderas_rojas": [
                    "Administrar bolos repetidos de cristaloides basándose solo en PVC baja o hipotensión sin comprobar respuesta dinámica a volumen ni descartar congestión venosa.",
                    "Interpretar un lactato persistentemente elevado como sinónimo automático de hipoperfusión cuando el llenado capilar, la diuresis y el cociente Pv-aCO2/Ca-vO2 ya se normalizaron.",
                    "Retrasar el inicio de norepinefrina por falta de catéter venoso central cuando puede infundirse transitoriamente por acceso periférico proximal verificado.",
                    "Indicar revascularización multivaso inmediata o balón de contrapulsación rutinario en choque cardiogénico isquémico sin complicación mecánica.",
                ],
                "perlas": [
                    "La ausencia de hipotensión no descarta choque: un llenado capilar >3 segundos y lactato >2 mmol/L exigen reanimación inmediata por choque críptico.",
                    "Solo la mitad de los pacientes críticos responde a volumen; la elevación pasiva de piernas con VTI-TSVI funciona incluso con arritmias y ventilación protectora.",
                    "Una brecha Pv-aCO2 >6 mmHg con SvcO2 normal o alta revela gasto cardiaco insuficiente para lavar CO2 tisular en sepsis avanzada.",
                    "Añadir vasopresina a dosis fija (0.03 U/min) ahorra catecolaminas y reduce fibrilación auricular cuando la norepinefrina escala a 0.25–0.5 mcg/kg/min.",
                    "En choque cardiogénico, estadificar precozmente con SCAI y aplicar CULPRIT-SHOCK más soporte mecánico seleccionado cambia radicalmente el pronóstico.",
                ],
            },
            "guion": {
                "entrada": "Bienvenido al primer tema de Medicina Interna R3: choque avanzado y monitoreo hemodinámico. Hoy pasaremos del manejo inicial de urgencias a la toma de decisiones de terapia intensiva basada en fisiología cardiovascular, ultrasonido crítico y ensayos clínicos contemporáneos.",
                "puentes": [
                    "Comenzaremos diferenciando los cuatro fenotipos hemodinámicos, la fisiología DO2/VO2 y la estadificación SCAI del choque cardiogénico.",
                    "A continuación veremos por qué la mitad de los pacientes no responde a volumen y cómo usar PLR, VPP y VExUS para evitar la congestión iatrogénica.",
                    "Profundizaremos ahora en la perfusión tisular multimodal con llenado capilar, brecha Pv-aCO2 y monitoreo invasivo en choques mixtos.",
                    "Revisaremos el escalamiento moderno de vasopresores, desde norepinefrina periférica temprana hasta vasopresina, angiotensina II y metas de PAM.",
                    "Después abordaremos inotrópicos, el choque cardiogénico isquémico, la falla ventricular derecha y los dispositivos de soporte mecánico.",
                    "Cerraremos con el choque obstructivo, la reanimación hemostática 1:1:1 y las cuatro fases del modelo ROSE hasta el destete seguro.",
                ],
                "cierre": "Dominar la hemodinamia avanzada significa reanimar con precisión quirúrgica: dar el líquido, el vasopresor o el soporte mecánico exacto que exige la fisiología del paciente en cada hora y retirar lo que sobra tan pronto se recupere la perfusión.",
            },
            "tarjetas": [
                card("En el ensayo ANDROMEDA-SHOCK, ¿qué ventaja operativa mostró guiar la reanimación del choque séptico con tiempo de llenado capilar frente a lactato?", "Evaluar el llenado capilar cada 30 min (meta <=3 s) redujo la disfunción orgánica a 72 h y el aporte de volumen con tendencia a menor mortalidad a 28 días."),
                card("¿Qué cuatro condiciones son obligatorias para interpretar válidamente la variación de presión de pulso (VPP >=12-13 %) como predictor de respuesta a volumen?", "Ventilación mecánica controlada sin esfuerzo propio, volumen corriente >=8 mL/kg, ritmo sinusal regular y ausencia de hipertensión intraabdominal o baja distensibilidad."),
                card("¿Qué representa un incremento >=10 % del VTI en el tracto de salida del VI durante la elevación pasiva de piernas (PLR)?", "Precarga-dependencia positiva (paciente respondedor a volumen), con la ventaja de ser un reto reversible sin aporte neto de agua libre y válido en arritmias."),
                card("¿Qué hallazgos Doppler integran un grado alto de congestión venosa en la escala VExUS?", "Vena cava inferior >=2 cm sumada a alteraciones graves (pulsatilidad portal >=50 %, inversión sistólica hepática o flujo venoso intrarrenal monofásico)."),
                card("¿Qué traduce una brecha venosa-arterial de CO2 (Pv-aCO2) >6 mmHg en un paciente en choque séptico con SvcO2 >75 %?", "Gasto cardiaco insuficiente para depurar el CO2 producido en los tejidos (estancamiento del flujo microcirculatorio), pese a extracción baja por cortocircuitos."),
                card("¿Qué distingue al cociente Pv-aCO2 / Ca-vO2 >1.4-1.8 mmHg/mL frente al lactato aislado?", "Sugiere producción anaeróbica verdadera de CO2 por disoxia tisular, diferenciándola de hiperlactatemia no hipóxica (adrenérgica o por falla hepática)."),
                card("¿A qué umbral de norepinefrina se recomienda añadir vasopresina en choque séptico y cuál es su dosis fija?", "Cuando la norepinefrina alcanza 0.25–0.5 mcg/kg/min; se añade vasopresina a dosis fija de 0.03 unidades/min sin titular por encima de 0.04 U/min."),
                card("¿Cuál fue el hallazgo principal del ensayo CULPRIT-SHOCK en choque cardiogénico por infarto agudo de miocardio con enfermedad multivaso?", "Revascularizar inicialmente solo la arteria culpable redujo la mortalidad y la terapia de reemplazo renal a 30 días frente a la intervención multivaso inmediata."),
                card("¿Cómo difieren los resultados de DanGer Shock (Impella CP) frente a ECLS-SHOCK (VA-ECMO temprano) en choque cardiogénico por infarto?", "DanGer Shock mostró menor mortalidad a 180 días con Impella CP en IAMCEST seleccionado sin coma posparo; ECLS-SHOCK no redujo mortalidad con VA-ECMO rutinario temprano."),
                card("¿Qué parámetros del catéter de arteria pulmonar definen disfunción grave ventricular izquierda (CPO) y derecha (PAPi)?", "Índice de potencia cardiaca (CPO = [PAM × GC]/451) <0.6 Watts indica falla izquierda grave; índice de pulsatilidad pulmonar (PAPi = [PAPs-PAPd]/PVC) <0.9 indica falla derecha."),
                card("¿Por qué el exceso de líquidos empeora el gasto cardiaco en el infarto agudo de ventrículo derecho con PVC elevada?", "Por interdependencia ventricular: la sobredistensión del ventrículo derecho desplaza el tabique interventricular hacia la izquierda y reduce el llenado del VI."),
                card("¿Qué representan las cuatro etapas del acrónimo ROSE en la gestión longitudinal de fluidos del paciente crítico?", "Resucitación (bolos iniciales), Optimización (ajuste fino), Estabilización (balance neutro) y Evacuación o deresucitación (balance negativo activo)."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 71 años en choque séptico bajo ventilación mecánica protectora (Vt 6 mL/kg, sin esfuerzo espontáneo) presenta ritmo sinusal, VPP de 8 %, PVC de 12 mmHg y persiste con PAM de 60 mmHg y llenado capilar de 4.5 s. ¿Cuál es la mejor maniobra para decidir si administras un bolo de cristaloides?",
                    [
                        "Descartar respuesta a volumen definitivamente porque la PVC es mayor de 10 mmHg",
                        "Realizar elevación pasiva de piernas (PLR) midiendo el cambio en VTI-TSVI o ejecutar una prueba de reto de volumen corriente a 8 mL/kg",
                        "Administrar un bolo empírico de 2,000 mL de salino 0.9 % y observar la diuresis en 4 horas",
                        "Suspender la norepinefrina para evaluar la presión arterial basal sin interferencias",
                    ],
                    1,
                    "Con Vt bajo (6 mL/kg) la VPP puede arrojar falsos negativos y la PVC no predice respuesta; la PLR con VTI o el reto de volumen corriente evalúan precarga-dependencia con exactitud.",
                ),
                preg(
                    "Un paciente con choque séptico abdominal recibe norepinefrina a 0.35 mcg/kg/min, tiene SvcO2 de 78 %, lactato de 4.4 mmol/L, Pv-aCO2 de 10 mmHg y VTI-TSVI de 11 cm con FEVI de 30 % sin congestión venosa en VExUS. ¿Cuál es la interpretación hemodinámica más precisa?",
                    [
                        "La SvcO2 normal excluye hipoperfusión; solo debe mantenerse la dosis actual de norepinefrina",
                        "Existe gasto cardiaco bajo por componente miocárdico que impide lavar CO2 (Pv-aCO2 >6 mmHg); se beneficia de evaluar respuesta a precarga y/o añadir soporte inotrópico",
                        "La Pv-aCO2 elevada indica hiperventilación alveolar y requiere disminuir la frecuencia respiratoria",
                        "La hiperlactatemia es puramente hepática y contraindica cualquier intervención hemodinámica",
                    ],
                    1,
                    "Una Pv-aCO2 >6 mmHg con VTI bajo y FEVI deprimida confirma hipoflujo sistémico oculto tras una SvcO2 falsamente tranquilizadora.",
                ),
                preg(
                    "En un paciente de 62 años con choque séptico refractario a norepinefrina 0.4 mcg/kg/min que desarrolla fibrilación auricular rápida a 148 lpm, ¿qué ajuste vasoactivo cuenta con mejor respaldo clínico?",
                    [
                        "Cambiar norepinefrina por dopamina a dosis alfa para controlar la frecuencia cardiaca",
                        "Añadir epinefrina en infusión rápida como primera adición para potenciar el efecto beta-1",
                        "Añadir vasopresina a dosis fija de 0.03 U/min para reducir la carga adrenérgica de norepinefrina",
                        "Iniciar fenilefrina a dosis máxima y retirar abruptamente la norepinefrina",
                    ],
                    2,
                    "La vasopresina (0.03 U/min) actúa sobre receptores V1 sin estímulo beta-1, ahorra catecolaminas y reduce la carga arritmogénica (VASST/VANISH).",
                ),
                preg(
                    "Varón de 59 años ingresa por IAMCEST anterior extenso con choque cardiogénico estadio C de SCAI (lactato 4.8 mmol/L, PAM 58 mmHg en norepinefrina). La coronariografía muestra oclusión aguda de la descendente anterior y estenosis crónica de 85 % en circunfleja y coronaria derecha. Según CULPRIT-SHOCK, ¿cuál es la estrategia inicial óptima?",
                    [
                        "Angioplastia primaria únicamente de la arteria culpable (descendente anterior) con revascularización diferida de lesiones no culpables",
                        "Intervención percutánea simultánea de los tres vasos en el mismo procedimiento índice",
                        "Colocación rutinaria de balón de contrapulsación intraaórtico y diferir la angioplastia 48 horas",
                        "Trombólisis sistémica seguida de cirugía cardiaca electiva a la semana",
                    ],
                    0,
                    "CULPRIT-SHOCK demostró menor mortalidad y menor requerimiento de diálisis a 30 días con revascularización inicial exclusiva de la arteria culpable.",
                ),
                preg(
                    "En un paciente en choque séptico con hipertensión arterial crónica de larga evolución, ¿qué demostró el ensayo SEPSISPAM al comparar una meta de PAM alta (80–85 mmHg) frente a la estándar (65–70 mmHg)?",
                    [
                        "La meta alta redujo la mortalidad global en 20 % en todos los pacientes",
                        "No hubo diferencia en mortalidad global y aumentó la fibrilación auricular, pero en el subgrupo de hipertensos crónicos disminuyó el requerimiento de terapia de reemplazo renal",
                        "La meta alta eliminó completamente la necesidad de vasopresores al segundo día",
                        "La meta estándar aumentó significativamente el riesgo de hemorragia intracerebral",
                    ],
                    1,
                    "SEPSISPAM no mostró beneficio en supervivencia global y sí más fibrilación auricular con PAM alta, pero sugirió protección renal en hipertensos crónicos.",
                ),
                preg(
                    "Al realizar una evaluación VExUS en un paciente con choque cardiogénico que ha recibido 3 litros de líquidos en urgencias, encuentras vena cava inferior de 2.5 cm sin colapso, pulsatilidad portal de 60 % y flujo venoso intrarrenal monofásico en diástole. ¿Cuál es la implicación clínica directa?",
                    [
                        "Indica hipovolemia severa y obliga a administrar un bolo inmediato de albúmina",
                        "Refleja congestión venosa grave (VExUS grado 3) con alto riesgo de lesión renal aguda; debes suspender líquidos y considerar descongestión guiada",
                        "Es un hallazgo fisiológico normal en pacientes bajo ventilación con presión positiva",
                        "Confirma taponamiento pericárdico y exige toracotomía emergente",
                    ],
                    1,
                    "VCI dilatada más dos o más territorios venosos con anomalía grave definen VExUS grado 3, predictor robusto de congestión orgánica y lesión renal.",
                ),
                preg(
                    "Respecto al ensayo DOREMI que comparó milrinona frente a dobutamina en pacientes con choque cardiogénico, ¿cuál afirmación es correcta?",
                    [
                        "Milrinona redujo la mortalidad intrahospitalaria a la mitad frente a dobutamina",
                        "Dobutamina provocó el doble de paros cardiacos que milrinona",
                        "No existieron diferencias significativas en el desenlace compuesto primario ni en mortalidad entre ambos inotrópicos, por lo que la elección se individualiza por perfil clínico y función renal",
                        "Ambos fármacos están contraindicados en estadio C de SCAI",
                    ],
                    2,
                    "DOREMI no encontró superioridad de milrinona sobre dobutamina; la selección depende de betabloqueo previo, función renal, presión pulmonar y necesidad de titulación rápida.",
                ),
                preg(
                    "Un paciente politraumatizado con sangrado abdominal masivo lleva 6 unidades de concentrados eritrocitarios y 4 litros de cristaloides; ahora presenta hipotensión refractaria, alargamiento del QT en el monitor y sangrado en sábana por sitios de punción. ¿Qué alteración metabólica inducida por transfusión masiva debes corregir de inmediato?",
                    [
                        "Hipermagnesemia grave por exceso de bicarbonato en las bolsas",
                        "Hipocalcemia ionizada severa por quelación del calcio por el citrato de los hemoderivados",
                        "Alcalosis respiratoria hipocápnica por infusión de plasma fresco",
                        "Hipernatremia hiperosmolar por eritrocitos leucorreducidos",
                    ],
                    1,
                    "El citrato de los hemoderivados quela el calcio sérico; la hipocalcemia ionizada deprime la contractilidad miocárdica, perpetúa la vasoplejía y agrava la coagulopatía.",
                ),
            ],
            "caso": {
                "titulo": "Choque mixto en UCI: descifrando el componente oculto",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 68 años con colangitis aguda y cardiopatía isquémica antigua. Recibió 2,500 mL de cristaloides, antibiótico amplio y norepinefrina a 0.30 mcg/kg/min, pero persiste con PAM 59 mmHg, llenado capilar de 5 s, lactato 5.0 mmol/L y SvcO2 76 %. La ecografía muestra VI con hipocinesia difusa (FEVI 32 %), VCI de 2.2 cm con mínima variación y pulsatilidad portal de 55 %. ¿Cuál es tu diagnóstico hemodinámico y decisión inmediata sobre líquidos?",
                        "opciones": [
                            {"t": "Administrar otro bolo de 1,500 mL de solución salina porque el lactato sigue en 5.0 mmol/L", "ok": False, "ir": "n1", "fb": "Peligroso: VCI pletórica y pulsatilidad portal >=50 % muestran congestión venosa avanzada (VExUS alto); más volumen empeorará el edema pulmonar y la perfusión renal."},
                            {"t": "Identificar choque mixto (séptico + disfunción miocárdica con congestión venosa), detener bolos de volumen y calcular Pv-aCO2 más VTI-TSVI", "ok": True, "ir": "n2", "fb": "Exacto: integraste ecografía crítica y VExUS para frenar la sobrecarga hídrica y cuantificar el componente de bajo gasto."},
                            {"t": "Suspender la norepinefrina porque la SvcO2 de 76 % asegura perfusión tisular adecuada", "ok": False, "ir": "n1", "fb": "Error: en sepsis una SvcO2 normal o alta no descarta hipoperfusión ni bajo flujo; el llenado capilar de 5 s y PAM <65 mmHg exigen soporte activo."},
                        ],
                    },
                    "n2": {
                        "texto": "La gasometría pareada reporta Pv-aCO2 de 10 mmHg y el VTI-TSVI es de 11 cm (gasto cardiaco disminuido). Además, la dosis de norepinefrina ha subido a 0.45 mcg/kg/min con taquicardia sinusal de 128 lpm y rachas de extrasístoles ventriculares. ¿Cuál combinación farmacológica optimiza mejor su hemodinamia mientras se realiza la CPRE de drenaje biliar?",
                        "opciones": [
                            {"t": "Añadir vasopresina a dosis fija (0.03 U/min) para ahorrar catecolaminas e iniciar dobutamina a dosis baja vigilando VTI, llenado capilar y Pv-aCO2", "ok": True, "ir": "n3", "fb": "Estrategia de nivel experto: la vasopresina reduce la carga adrenérgica sobre la PAM y la dobutamina corrige el bajo gasto documentado por VTI y Pv-aCO2."},
                            {"t": "Subir norepinefrina a 1.2 mcg/kg/min y añadir fenilefrina para normalizar la presión arterial sin inotrópicos", "ok": False, "ir": "n2", "fb": "Vasoconstricción pura sin soporte inotrópico aumenta la poscarga sobre un VI con FEVI 32 %, empeorando el gasto cardiaco y el riesgo arritmogénico."},
                            {"t": "Iniciar milrinona en bolo rápido IV sin vasopresor adyuvante", "ok": False, "ir": "n2", "fb": "Un bolo de milrinona en paciente vasopléjica con PAM limítrofe precipita hipotensión severa prolongada."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras el drenaje biliar exitoso, a las 36 horas la paciente mantiene PAM de 72 mmHg, llenado capilar de 2 s, lactato de 1.5 mmol/L, Pv-aCO2 de 4 mmHg y dosis bajas de norepinefrina (0.06 mcg/kg/min) más vasopresina (0.03 U/min), pero acumula balance hídrico positivo de +5.2 L con líneas B bilaterales. ¿Cómo aplicas la fase final del modelo ROSE y el destete vasoactivo?",
                        "opciones": [
                            {"t": "Mantener balance positivo de +1 L/día hasta completar 7 días de antibiótico para proteger el riñón", "ok": False, "ir": "n3", "fb": "Incorrecto: la sobrecarga hídrica persistente deteriora el intercambio gaseoso y prolonga la ventilación mecánica."},
                            {"t": "Retirar abruptamente ambos vasopresores simultáneamente y suspender el monitoreo de perfusión", "ok": False, "ir": "n3", "fb": "Retirar bruscamente ambos agentes provoca hipotensión de rebote; el destete debe ser escalonado."},
                            {"t": "Reducir progresivamente los vasopresores (comenzando por norepinefrina hasta destete ordenado) e iniciar fase de evacuación con diurético de asa guiado por perfusión y balance", "ok": True, "ir": "fin", "fb": "Excelente aplicación de la fase de Evacuación (ROSE) y del desescalamiento hemodinámico seguro."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Manejo sobresaliente. Reconociste un choque mixto con congestión venosa, evitaste sobrecarga de líquidos, corregiste el bajo gasto confirmado por Pv-aCO2/VTI y ejecutaste un desescalamiento ordenado bajo el modelo ROSE.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESICM — Consensus on Circulatory Shock and Hemodynamic Monitoring (Cecconi M et al., Intensive Care Med)", "anio": 2014, "url": "https://link.springer.com/article/10.1007/s00134-014-3525-z"},
                {"nombre": "Surviving Sepsis Campaign — International Guidelines for Management of Sepsis and Septic Shock (Evans L et al., Intensive Care Med)", "anio": 2021, "url": "https://link.springer.com/article/10.1007/s00134-021-06506-y"},
                {"nombre": "SCAI — Shock Stage Classification Expert Consensus Update (Naidu SS et al., JACC)", "anio": 2022, "url": "https://www.jacc.org/doi/10.1016/j.jacc.2022.01.018"},
                {"nombre": "JAMA — ANDROMEDA-SHOCK Trial: Peripheral Perfusion vs Lactate-Targeted Resuscitation (Hernández G et al.)", "anio": 2019, "url": "https://jamanetwork.com/journals/jama/fullarticle/2724361"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 2: Ventilación mecánica invasiva y SDRA
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b1-ventilacion-mecanica-sdra",
            "numero": 2,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Ventilación mecánica invasiva y SDRA",
            "subtitulo": "Modos ventilatorios básicos, ventilación protectora, manejo de hipoxemia refractaria, posición prono y protocolos de destete",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mecánica respiratoria, ventilación protectora (Vt 6 mL/kg PBW, Pmeseta <=30, ΔP <15), posición prono (PROSEVA), criterios EOLIA de VV-ECMO y protocolos de destete",
            "preguntaInicial": "Un hombre de 54 años (talla 175 cm, peso real 102 kg) con neumonía grave por influenza evoluciona con PaO2/FiO2 de 95 mmHg en VCV con Vt 550 mL, PEEP 12 cmH2O, Ppico 38 cmH2O y Pmeseta 33 cmH2O: ¿cómo recalculas la ventilación protectora por peso predicho, interpretas la presión de conducción y decides prono, bloqueo neuromuscular o VV-ECMO?",
            "resumen": {
                "intro": "La ventilación mecánica invasiva salva vidas en la insuficiencia respiratoria aguda, pero una programación inapropiada genera lesión pulmonar inducida por el ventilador que multiplica la mortalidad. En el tercer año de Medicina Interna debes dominar la mecánica respiratoria al pie de cama, distinguir los modos ventilatorios convencionales, aplicar protección pulmonar rigurosa en el síndrome de dificultad respiratoria aguda, escalar oportunamente a decúbito prono o soporte extracorpóreo y ejecutar protocolos de liberación que minimicen el fracaso a la extubación.",
                "secciones": [
                    {
                        "titulo": "Mecánica respiratoria, ecuación de movimiento y modos ventilatorios",
                        "rotulos": [
                            "Ecuación de movimiento",
                            "Ppico frente a Pmeseta",
                            "Modos VCV, PCV y PSV",
                            "Auto-PEEP y asincronías",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-vmi-sdra",
                            "Resumen operativo de mecánica pulmonar, protección en SDRA, hipoxemia refractaria y protocolos de destete.",
                        ),
                        "puntos": [
                            "La ecuación de movimiento establece que la presión total del sistema respiratorio resulta de sumar la presión resistiva (flujo × resistencia de vía aérea), la presión elástica (volumen / distensibilidad) y la presión positiva al final de la espiración total (PEEP extrínseca más auto-PEEP). Comprender este equilibrio permite diagnosticar en segundos cualquier alarma de presión alta sin recurrir a cambios empíricos a ciegas.",
                            "Realizar una pausa inspiratoria de 0.3–0.5 segundos en flujo constante (VCV) revela la presión meseta (Pmeseta), que refleja la presión alveolar estática. Un gradiente Ppico − Pmeseta >5 cmH2O señala aumento de resistencia (broncoespasmo, secreciones, acodamiento del tubo), mientras que una Pmeseta elevada con gradiente normal indica caída de distensibilidad estática (Crs = Vt / [Pmeseta − PEEPtotal]) por SDRA, edema pulmonar, neumotórax o hipertensión intraabdominal.",
                            "Los modos controlados principales se diferencian por la variable independiente: en ventilación controlada por volumen (VCV) aseguras un volumen corriente constante mientras varía la presión, facilitando medir Pmeseta; en ventilación controlada por presión (PCV) fijas el límite de presión con flujo desacelerado pero el volumen fluctúa según la mecánica; y en presión soporte (PSV) el paciente dispara cada ciclo espontáneo para asistir el trabajo respiratorio durante el destete.",
                            "La pausa espiratoria cuantifica la auto-PEEP (atrapamiento aéreo), frecuente en EPOC o asma con tiempo espiratorio insuficiente: se corrige reduciendo frecuencia respiratoria, acortando tiempo inspiratorio y tratando el broncoespasmo. Asimismo, vigilar curvas de flujo-tiempo y presión-tiempo detecta asincronías dañinas como doble disparo (stacking de volumen que duplica el Vt), esfuerzo inefectivo y disparo reverso.",
                        ],
                    },
                    {
                        "titulo": "Definición global del SDRA, VILI y ventilación protectora",
                        "rotulos": [
                            "Berlín y Definición Global 2024",
                            "Mecanismos de VILI y poder",
                            "Vt 4–8 mL/kg peso predicho",
                            "Presión de conducción <15",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sdra-ventilacion-prono",
                            "Estrategia escalonada del SDRA: ventilación protectora por peso predicho, titulación de PEEP, posición prono y criterios de rescate.",
                        ),
                        "puntos": [
                            "El SDRA se caracteriza por insuficiencia respiratoria hipoxémica aguda (<7 días de un detonante), opacidades bilaterales no explicadas solo por sobrecarga cardiaca y alteración del intercambio gaseoso. La Nueva Definición Global 2024 amplió los criterios de Berlín incorporando pacientes en cánula nasal de alto flujo (>=30 L/min), el uso de ultrasonido pulmonar por operadores entrenados y la relación SpO2/FiO2 (<=315 con SpO2 <=97 %) cuando no se dispone de gasometría inmediata.",
                            "El pulmón con SDRA funciona como un 'baby lung' con un pequeño volumen aireado residual susceptible a cuatro mecanismos de lesión inducida por el ventilador (VILI): volutrauma (sobredistensión alveolar), barotrauma (estrés transpulmonar excesivo), atelectrauma (apertura y cierre cíclico de unidades alveolares) y biotrauma (liberación sistémica de citocinas que induce falla multiorgánica). El poder mecánico (<17 J/min) integra volumen, presión, flujo y frecuencia.",
                            "La piedra angular terapéutica desde el ensayo ARMA (ARDSNet) es la ventilación con volumen corriente bajo de 4–8 mL/kg de peso corporal predicho (PBW calculado exclusivamente con sexo y talla, nunca con peso real) manteniendo Pmeseta <=30 cmH2O. En varones PBW = 50 + 0.91 × (talla en cm − 152.4) y en mujeres 45.5 + 0.91 × (talla en cm − 152.4).",
                            "La presión de conducción (driving pressure, ΔP = Pmeseta − PEEP) equivale al cociente Vt / Crs y refleja la deformación cíclica (strain) aplicada al pulmón funcional restante. El análisis de Amato demostró que ΔP es la variable ventilatoria mejor correlacionada con la supervivencia en SDRA; mantenerla idealmente por debajo de 15 cmH2O (reduciendo Vt o ajustando PEEP) minimiza la sobrecarga mecánica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 175 cm de talla y 105 kg de peso real con SDRA moderado está ventilado con Vt 600 mL, PEEP 10 cmH2O y Pmeseta 31 cmH2O. ¿Cuál es su peso predicho, qué Vt objetivo debes programar (a 6 mL/kg) y cuánto mide su ΔP actual?",
                            "respuesta": "PBW = 50 + 0.91 × (175 − 152.4) = 70.6 kg. El Vt a 6 mL/kg PBW debe ser ~420 mL (no 600 mL). Su ΔP actual es 31 − 10 = 21 cmH2O (excesiva, >15 cmH2O), por lo que reducir el Vt disminuirá tanto Pmeseta como ΔP.",
                        },
                    },
                    {
                        "titulo": "Titulación de PEEP, reclutabilidad y metas de intercambio gaseoso",
                        "rotulos": [
                            "Balance reclutamiento vs sobredistensión",
                            "Lecciones del ensayo ART",
                            "Metas de SpO2 e hipercapnia",
                            "Manejo conservador de fluidos",
                        ],
                        "puntos": [
                            "La PEEP evita el colapso alveolar espiratorio y reduce el cortocircuito intrapulmonar, pero en pulmones poco reclutables eleva la presión meseta, sobredistiende zonas sanas y compromete el retorno venoso del ventrículo derecho. En SDRA moderado-grave pueden usarse las tablas PEEP/FiO2 de ARDSNet, la titulación decremental buscando la mejor distensibilidad o el índice reclutamiento/inflación (R/I >=0.5 sugiere alta reclutabilidad).",
                            "Las maniobras de reclutamiento prolongadas con aumentos escalonados de PEEP hasta presiones elevadas quedaron desaconsejadas tras el ensayo ART (2017), que documentó mayor mortalidad a 28 días, más barotrauma e inestabilidad hemodinámica grave frente a una estrategia convencional. Tanto la guía ESICM 2023 como la ATS 2024 recomiendan explícitamente en contra de maniobras de reclutamiento prolongadas de alta presión.",
                            "Evita la hiperoxia innecesaria titulando la FiO2 para sostener SpO2 entre 92 y 96 % (PaO2 60–80 mmHg), ya que niveles supra-fisiológicos favorecen atelectasias por reabsorción y toxicidad oxidativa. Al reducir el volumen corriente suele aparecer hipercapnia permisiva: resulta aceptable mientras el pH arterial se mantenga >=7.20–7.25 sin hipertensión intracraneal ni falla ventricular derecha descompensada.",
                            "Una vez superada la fase inicial de choque, una estrategia conservadora de líquidos guiada por balance neutro o negativo (ensayo FACTT) disminuye el agua pulmonar extravascular, acorta los días de ventilación mecánica y de estancia en UCI sin aumentar la incidencia de lesión renal aguda ni requerimiento de diálisis.",
                        ],
                    },
                    {
                        "titulo": "Hipoxemia refractaria: posición prono y terapias adyuvantes",
                        "rotulos": [
                            "Fisiología y ensayo PROSEVA",
                            "Ejecución segura del prono",
                            "Bloqueo neuromuscular (ROSE)",
                            "Vasodilatadores inhalados",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-vmi-sdra",
                            "Indicaciones, beneficios fisiológicos y protocolo de seguridad del decúbito prono y adyuvantes en hipoxemia severa.",
                        ),
                        "puntos": [
                            "En el SDRA moderado a grave persistente con PaO2/FiO2 <150 mmHg (con FiO2 >=0.6 y PEEP >=5 cmH2O tras 12–24 horas de estabilización), el decúbito prono temprano homogeneiza la distribución de presión transpulmonar, recluta los segmentos dorsales colapsados por el peso del corazón y del abdomen, y optimiza la relación ventilación-perfusión. En el ensayo PROSEVA, sesiones >=16 horas/día redujeron la mortalidad a 28 días de 32.8 % a 16.0 %.",
                            "El beneficio del prono depende de su ejecución protocolizada por un equipo entrenado que proteja tubo endotraqueal, catéteres, ojos y puntos de presión, manteniendo nutrición enteral con cabecera inclinada en Trendelenburg inverso. Las contraindicaciones absolutas son escasas (fractura espinal inestable, abdomen abierto no contenido o inestabilidad hemodinámica masiva no controlable), y debe continuarse en ciclos diarios hasta lograr PaO2/FiO2 >=150 mmHg en supino con PEEP <=10 y FiO2 <=0.6.",
                            "Respecto al bloqueo neuromuscular (BNM) continuo, aunque ACURASYS sugirió menor mortalidad temprana con cisatracurio por 48 horas, el ensayo ROSE (2019) con sedación más ligera en el grupo control no halló beneficio rutinario y mostró más debilidad muscular. Por ello, las guías actuales reservan el BNM selectivo (bolos o infusión breve <=48 h) para asincronías graves persistentes o esfuerzo inspiratorio excesivo que impidan mantener ventilación protectora.",
                            "Los vasodilatadores pulmonares inhalados (óxido nítrico inhalado o epoprostenol nebulizado) mejoran transitoriamente la oxigenación al dilatar solo arteriolas de unidades bien ventiladas sin provocar hipotensión sistémica, pero no disminuyen la mortalidad en SDRA. Su uso queda acotado a rescate temporal como puente a prono o ECMO, o en cor pulmonale agudo severo.",
                        ],
                    },
                    {
                        "titulo": "VV-ECMO (criterios EOLIA), corticosteroides y fenotipos del SDRA",
                        "rotulos": [
                            "Criterios estrictos EOLIA",
                            "Ventilación ultraprotectora",
                            "Corticosteroides (DEXA-ARDS)",
                            "Fenotipos biológicos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sdra-ventilacion-prono",
                            "Transición desde hipoxemia refractaria en prono hacia soporte extracorpóreo VV-ECMO y terapias inmunomoduladoras.",
                        ),
                        "puntos": [
                            "Cuando la hipoxemia o la acidosis respiratoria resultan refractarias pese a ventilación protectora y posición prono, debe evaluarse tempranamente la oxigenación por membrana extracorpórea venovenosa (VV-ECMO) en un centro experimentado. Los criterios del ensayo EOLIA definen la ventana óptima: PaO2/FiO2 <50 mmHg por >3 horas, PaO2/FiO2 <80 mmHg por >6 horas, o pH <7.25 con PaCO2 >=60 mmHg por >6 horas bajo ventilación optimizada.",
                            "Aunque el análisis primario de EOLIA mostró una reducción absoluta de mortalidad de 11 % (35 % vs 46 %, p=0.09) atenuada por un 28 % de cruce desde el grupo control, el análisis bayesiano y los metanálisis respaldan VV-ECMO en casos seleccionados con <7 días de ventilación mecánica invasiva. Su principal beneficio es permitir ventilación 'ultraprotectora' (Vt 2–4 mL/kg, frecuencia baja, ΔP <10 cmH2O) que reposa el pulmón.",
                            "Las guías ATS y SCCM 2024 emiten una recomendación condicional a favor de corticosteroides sistémicos en SDRA moderado a grave temprano (PaO2/FiO2 <200 mmHg), sustentada en ensayos como DEXA-ARDS (dexametasona 20 mg IV/día por 5 días seguida de 10 mg/día por 5 días) y estudios con metilprednisolona, demostrando más días libres de ventilador y menor mortalidad, con estrecha vigilancia glucémica e infecciosa.",
                            "La medicina de precisión ha identificado dos subfenotipos biológicos consistentes del SDRA: el hiperinflamatorio (IL-6, sTNFR1 elevados, bicarbonato bajo, choque frecuente y alta mortalidad) y el hipoinflamatorio. Reconocer estas trayectorias fisiopatológicas explica la respuesta heterogénea a PEEP alta, balance de fluidos y corticosteroides, evitando tratamientos monolíticos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 46 años en día 3 de ventilación mecánica por neumonía bacteriana grave lleva 18 horas en decúbito prono con FiO2 1.0, PEEP 14 cmH2O y Pmeseta 30 cmH2O; persiste con PaO2 de 64 mmHg (PaO2/FiO2 64) durante las últimas 7 horas. ¿Cumple criterios para valoración urgente de VV-ECMO?",
                            "respuesta": "Sí. Cumple el criterio EOLIA de PaO2/FiO2 <80 mmHg sostenida por más de 6 horas pese a ventilación protectora y decúbito prono, además de llevar <7 días en VMI sin contraindicación mayor, por lo que debe activarse al equipo de ECMO de inmediato.",
                        },
                    },
                    {
                        "titulo": "Liberación de la ventilación mecánica y prevención de falla pos-extubación",
                        "rotulos": [
                            "Tamizaje diario de preparación",
                            "Prueba de respiración espontánea",
                            "Fuga del globo y vía aérea",
                            "CNAF y VMNI pos-extubación",
                        ],
                        "puntos": [
                            "El retraso injustificado en la extubación incrementa neumonía asociada a ventilador, delirium y debilidad muscular, mientras que la reintubación eleva la mortalidad hasta 30–40 %. Todo paciente debe someterse a un tamizaje diario protocolizado: resolución parcial de la causa, PaO2/FiO2 >=150–200 mmHg con FiO2 <=0.4–0.5 y PEEP <=8 cmH2O, estabilidad hemodinámica (sin vasopresores o en dosis mínimas), nivel de conciencia adecuado y capacidad de proteger vía aérea.",
                            "Al cumplir criterios se realiza una prueba de respiración espontánea (PRE) de 30 a 120 minutos. Las guías ATS/CHEST sugieren iniciarla con soporte inspiratorio bajo (PSV 5–8 cmH2O con PEEP 0–5 cmH2O) frente a tubo en T porque logra mayores tasas de extubación exitosa sin elevar reintubaciones; el índice de respiración rápida superficial (RSBI = FR / Vt en litros <105) apoya la evaluación junto con estabilidad clínica.",
                            "Antes de retirar el tubo endotraqueal deben verificarse tres factores clave: tos eficaz con fuerza espiratoria adecuada, carga manejable de secreciones (aspiraciones espaciadas >2–4 horas) y permeabilidad de la vía aérea superior. En pacientes con riesgo de edema laríngeo (intubación >6 días, tubo grande, trauma de vía aérea o sexo femenino), realiza una prueba de fuga del globo; si la fuga es <110 mL o <12–15 %, administra metilprednisolona IV al menos 4 horas antes.",
                            "En pacientes de alto riesgo de fracaso a la extubación (edad >65 años, EPOC, insuficiencia cardiaca, hipercapnia previa o múltiples comorbilidades), la aplicación profiláctica inmediata de ventilación mecánica no invasiva (VMNI) o cánula nasal de alto flujo (CNAF) alternada con VMNI reduce significativamente las reintubaciones; por el contrario, usar VMNI como rescate tardío una vez establecida insuficiencia respiratoria pos-extubación sin EPOC suele retrasar una reintubación inevitable.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Metas de ventilación protectora y escalamiento en SDRA",
                    "columnas": ["Parámetro / Intervención", "Meta operativa", "Evidencia clave"],
                    "filas": [
                        ["Volumen corriente (Vt)", "6 mL/kg PBW (rango 4–8 mL/kg)", "ARMA (ARDSNet): reduce mortalidad absoluta ~9 %"],
                        ["Pmeseta y Driving Pressure", "Pmeseta <=30 cmH2O; ΔP <15 cmH2O", "Amato et al.: ΔP mejor predictor de supervivencia"],
                        ["Decúbito prono", "PaO2/FiO2 <150 mmHg, >=16 h/día precoz", "PROSEVA: mortalidad 16 % vs 32.8 % a 28 días"],
                        ["VV-ECMO (rescate)", "PaO2/FiO2 <50 (>3 h), <80 (>6 h) o pH <7.25", "EOLIA: permite ventilación ultraprotectora"],
                        ["Destete (PRE)", "PSV 5–8 cmH2O por 30–120 min + CNAF/VMNI en alto riesgo", "ATS/CHEST: mayor éxito de extubación sin más reintubación"],
                    ],
                },
                "banderas_rojas": [
                    "Calcular el volumen corriente con el peso real en pacientes con obesidad en lugar del peso corporal predicho (PBW) por talla y sexo.",
                    "Ejecutar maniobras de reclutamiento prolongadas con aumentos escalonados de PEEP >35–40 cmH2O (asociadas a mayor mortalidad y paro en el ensayo ART).",
                    "Retrasar el decúbito prono en SDRA con PaO2/FiO2 <150 mmHg esperando a que la hipoxemia sea extrema o emplear sesiones menores de 12 horas.",
                    "Indicar VMNI de rescate prolongada ante insuficiencia respiratoria pos-extubación progresiva en paciente no-EPOC retrasando la reintubación segura.",
                ],
                "perlas": [
                    "La pausa inspiratoria de 0.5 segundos es el estetoscopio del ventilador: separa al instante problemas de resistencia (Ppico − Pmeseta) de problemas alveolares (Pmeseta).",
                    "Programar 6 mL/kg sobre peso predicho (por talla) y vigilar una presión de conducción <15 cmH2O protege al 'baby lung' mejor que cualquier modo exótico.",
                    "El decúbito prono temprano durante >=16 horas/día es la intervención más costo-efectiva y con mayor impacto en mortalidad en el SDRA moderado-grave.",
                    "No uses bloqueo neuromuscular rutinario en todo SDRA (ensayo ROSE); resérvalo para asincronías refractarias que impidan mantener la protección pulmonar.",
                    "Evaluar diariamente criterios de PRE y aplicar VMNI o CNAF profiláctica tras extubar pacientes de alto riesgo evita reintubaciones letales.",
                ],
            },
            "guion": {
                "entrada": "En esta segunda clase de Medicina Crítica para el R3 profundizaremos en la ventilación mecánica invasiva y el manejo integral del SDRA, traduciendo la física pulmonar y los grandes ensayos clínicos en ajustes seguros al pie del ventilador.",
                "puentes": [
                    "Arrancaremos con la ecuación de movimiento, la diferenciación entre presión pico y meseta, los modos básicos y la detección de auto-PEEP.",
                    "Luego revisaremos la Definición Global 2024 del SDRA, la prevención de VILI y el cálculo exacto del volumen corriente por peso predicho y driving pressure.",
                    "Exploraremos después cómo titular la PEEP de forma segura, por qué abandonamos maniobras de reclutamiento agresivas y cómo manejar líquidos y gases.",
                    "Pasaremos al abordaje de la hipoxemia refractaria con el protocolo PROSEVA de posición prono, el papel selectivo del bloqueo neuromuscular y los vasodilatadores inhalados.",
                    "Revisaremos a continuación los criterios EOLIA para VV-ECMO, los corticosteroides actuales en SDRA y los subfenotipos inflamatorios.",
                    "Concluiremos con el protocolo diario de liberación, la prueba de respiración espontánea, la fuga del globo y el soporte pos-extubación.",
                ],
                "cierre": "Recuerda siempre que el ventilador es un soporte vital que puede sanar o lesionar según cómo lo titules: protege el pulmón con precisión matemática, gira temprano en prono cuando corresponda y libera al paciente tan pronto supere su causa aguda.",
            },
            "tarjetas": [
                card("¿Cómo diferencia una pausa inspiratoria en VCV un aumento de resistencia de la vía aérea frente a una caída de distensibilidad alveolar?", "Si aumenta Ppico con Pmeseta normal (Ppico − Pmeseta >5 cmH2O) hay problema resistivo; si suben ambas en paralelo con gradiente normal hay baja distensibilidad."),
                card("¿Cómo se calcula la presión de conducción (driving pressure, ΔP) y cuál es su umbral protector en SDRA?", "ΔP = Pmeseta − PEEP (equivale a Vt / distensibilidad estática); la meta protectora es mantenerla <15 cmH2O."),
                card("¿Qué tres novedades incorporó la Nueva Definición Global del SDRA (2024) sobre los criterios de Berlín 2012?", "Incluyó pacientes en CNAF >=30 L/min, aceptó SpO2/FiO2 <=315 (con SpO2 <=97 %) como alternativa a PaO2/FiO2 y validó el ultrasonido pulmonar por personal entrenado."),
                card("¿Cuál es la fórmula del peso corporal predicho (PBW) para programar el volumen corriente protector en SDRA?", "Varones: 50 + 0.91 × (talla cm − 152.4); mujeres: 45.5 + 0.91 × (talla cm − 152.4). Nunca usar el peso real."),
                card("¿Por qué las guías ESICM 2023 y ATS 2024 desaconsejan las maniobras de reclutamiento prolongadas escalonadas de alta presión en SDRA?", "Porque el ensayo ART demostró aumento significativo de mortalidad a 28 días, barotrauma e hipotensión severa frente a titulación convencional de PEEP."),
                card("¿Cuáles son los criterios y la duración diaria del decúbito prono establecidos por el ensayo PROSEVA en SDRA?", "PaO2/FiO2 <150 mmHg persistente (con FiO2 >=0.6 y PEEP >=5) en SDRA temprano, manteniendo sesiones continuas de al menos 16 horas por día."),
                card("¿Qué cambió el ensayo ROSE (2019) respecto al uso de bloqueo neuromuscular continuo en SDRA moderado-grave?", "Demostró que la infusión rutinaria de cisatracurio por 48 h no redujo mortalidad frente a sedación ligera sin BNM, reservándolo ahora para asincronías refractarias."),
                card("¿Qué tres criterios fisiológicos del ensayo EOLIA indican valorar VV-ECMO en SDRA refractario?", "PaO2/FiO2 <50 mmHg por >3 horas, PaO2/FiO2 <80 mmHg por >6 horas, o pH arterial <7.25 con PaCO2 >=60 mmHg por >6 horas pese a ventilación optimizada."),
                card("¿Qué beneficio demostró el manejo conservador de líquidos del ensayo FACTT en pacientes con SDRA tras salir del choque?", "Mejoró la oxigenación y aumentó los días libres de ventilación mecánica y de UCI sin incrementar falla renal aguda ni requerimiento de diálisis."),
                card("¿Cuál es el esquema evaluado en DEXA-ARDS respaldado en la recomendación condicional de corticosteroides para SDRA moderado-grave?", "Dexametasona 20 mg IV cada 24 horas por 5 días, seguida de 10 mg IV cada 24 horas por otros 5 días (inicio temprano con PaO2/FiO2 <200 mmHg)."),
                card("¿Qué valor de prueba de fuga del globo sugiere riesgo de edema laríngeo posextubación y cuál es la conducta preventiva?", "Volumen de fuga <110 mL (o <12–15 % del volumen corriente); en pacientes de riesgo se administra esteroide sistémico (p. ej. metilprednisolona) >=4 horas antes de extubar."),
                card("¿Qué soporte pos-extubación profiláctico recomiendan las guías en pacientes con alto riesgo de reintubación (EPOC, >65 años, falla cardiaca)?", "Inicio inmediato profiláctico de VMNI (o VMNI alternada con CNAF) tras la extubación, lo cual reduce significativamente las tasas de reintubación."),
            ],
            "preguntas": [
                preg(
                    "Un paciente en VCV presenta súbitamente alarma de presión alta: Ppico subió de 25 a 44 cmH2O, mientras que al realizar una pausa inspiratoria la Pmeseta permanece en 21 cmH2O (PEEP 8 cmH2O). ¿Cuál es la causa más probable?",
                    [
                        "Empeoramiento agudo del edema alveolar por SDRA",
                        "Neumotórax a tensión derecho con colapso pulmonar total",
                        "Obstrucción aguda de la vía aérea por tapón mucoso, broncoespasmo severo o acodamiento del tubo endotraqueal",
                        "Desarrollo súbito de hipertensión intraabdominal grado III",
                    ],
                    2,
                    "El aumento aislado del gradiente Ppico − Pmeseta (23 cmH2O) con Pmeseta estable identifica un incremento puro de resistencia en la vía aérea o el circuito.",
                ),
                preg(
                    "Una mujer de 162 cm de talla y 96 kg de peso real es intubada por SDRA grave secundario a sepsis urinaria. Su peso corporal predicho (PBW) es de 54.2 kg. ¿Qué volumen corriente inicial debes programar en el ventilador?",
                    [
                        "580 mL (6 mL/kg de peso real)",
                        "325 mL (6 mL/kg de peso predicho, rango permitido 215–435 mL)",
                        "750 mL para asegurar normocapnia desde el inicio",
                        "480 mL ajustado por índice de masa corporal",
                    ],
                    1,
                    "El volumen pulmonar depende de la talla y el sexo, nunca del tejido adiposo; 6 mL/kg × 54.2 kg = 325 mL.",
                ),
                preg(
                    "Un paciente con SDRA ventilado con Vt 420 mL, PEEP 14 cmH2O y Pmeseta 32 cmH2O presenta PaO2/FiO2 de 125 mmHg y pH de 7.31. Según el análisis de Amato y las guías actuales, ¿cuál ajuste prioritario reduce el riesgo de VILI?",
                    [
                        "Subir la PEEP a 22 cmH2O mediante una maniobra de reclutamiento escalonada prolongada",
                        "Aumentar el volumen corriente a 550 mL para mejorar la aireación alveolar",
                        "Reducir el volumen corriente (p. ej. hacia 4–5 mL/kg PBW) y reevaluar PEEP para llevar Pmeseta <=30 cmH2O y ΔP <15 cmH2O",
                        "Cambiar a FiO2 1.0 manteniendo exactamente los mismos parámetros mecánicos",
                    ],
                    2,
                    "La Pmeseta (>30) y la ΔP actual (18 cmH2O) exceden los límites protectores; reducir Vt disminuye ambas y evita sobredistensión.",
                ),
                preg(
                    "Varón de 58 años con SDRA por neumonía adquirida en la comunidad lleva 16 horas con ventilación protectora (Vt 6 mL/kg PBW, PEEP 12 cmH2O, FiO2 0.70) y mantiene PaO2 de 77 mmHg (PaO2/FiO2 110 mmHg). ¿Qué intervención posee la evidencia más sólida para reducir su mortalidad?",
                    [
                        "Iniciar decúbito prono temprano en sesiones de al menos 16 horas diarias",
                        "Iniciar óxido nítrico inhalado a 20 ppm en posición supina",
                        "Administrar bolos continuos de furosemida con lactato de 5 mmol/L en choque activo",
                        "Iniciar ventilación oscilatoria de alta frecuencia (HFOV) inmediata",
                    ],
                    0,
                    "Con PaO2/FiO2 <150 mmHg persistente, el decúbito prono temprano >=16 h/día demostró reducir a la mitad la mortalidad a 28 días en PROSEVA.",
                ),
                preg(
                    "Un paciente con EPOC exacerbado bajo VCV presenta en la curva de flujo-tiempo que el flujo espiratorio NO regresa a la línea de base antes del siguiente ciclo, con esfuerzos inspiratorios que no logran disparar el ventilador. ¿Cuál es el fenómeno y su corrección primaria?",
                    [
                        "Fuga del circuito; aumentar el volumen corriente a 10 mL/kg",
                        "Auto-PEEP (hiperinflación dinámica) con esfuerzo inefectivo; reducir frecuencia respiratoria, acortar tiempo inspiratorio, broncodilatar y titular PEEP extrínseca parcial",
                        "Sobreasistencia en PSV; subir la presión soporte a 22 cmH2O",
                        "Atelectasia masiva; aplicar maniobra de reclutamiento a 45 cmH2O",
                    ],
                    1,
                    "El flujo espiratorio truncado antes de llegar a cero indica atrapamiento aéreo (auto-PEEP), que impide disparar ciclos; prolongar el tiempo espiratorio lo corrige.",
                ),
                preg(
                    "Durante una junta de terapia intensiva se discute activar VV-ECMO en un hombre de 49 años con 4 días de VMI por SDRA grave refractario a prono. ¿Cuál de las siguientes gasometrías cumple estrictamente los criterios de inclusión del ensayo EOLIA?",
                    [
                        "PaO2/FiO2 de 135 mmHg durante 12 horas con pH 7.36",
                        "PaO2/FiO2 de 95 mmHg durante 4 horas antes de intentar decúbito prono",
                        "PaO2/FiO2 de 72 mmHg sostenida durante 7 horas pese a ventilación protectora y decúbito prono",
                        "PaO2/FiO2 de 160 mmHg con pH 7.30 y PaCO2 de 52 mmHg",
                    ],
                    2,
                    "EOLIA establece PaO2/FiO2 <50 mmHg por >3 h, <80 mmHg por >6 h o pH <7.25 con PaCO2 >=60 mmHg por >6 h tras optimizar VMI y prono.",
                ),
                preg(
                    "Una paciente de 70 años con antecedente de EPOC e insuficiencia cardiaca ha superado exitosamente una PRE de 60 minutos en PSV 6 cmH2O con RSBI de 58, tos fuerte y prueba de fuga adecuada. ¿Qué estrategia pos-extubación reduce mejor su riesgo de reintubación?",
                    [
                        "Oxígeno convencional por puntas nasales y esperar a que presente disnea para valorar VMNI",
                        "Aplicación profiláctica inmediata de VMNI (o VMNI alternada con CNAF) al momento de la extubación",
                        "Mantenerla intubada 72 horas adicionales con sedación ligera para 'consolidar' la mejoría",
                        "Administrar diurético masivo e hipoventilarla con opioides para reducir la ansiedad",
                    ],
                    1,
                    "En pacientes con alto riesgo de falla a la extubación (edad >65, EPOC, falla cardiaca), la VMNI profiláctica inmediata (o combinada con CNAF) disminuye significativamente la reintubación.",
                ),
                preg(
                    "¿Cuál de las siguientes afirmaciones resume correctamente la evidencia del ensayo ROSE (2019) sobre el bloqueo neuromuscular (BNM) temprano en SDRA moderado-grave?",
                    [
                        "El cisatracurio rutinario por 48 horas redujo la mortalidad en 15 % comparado con sedación ligera",
                        "La infusión sistemática temprana de cisatracurio no disminuyó la mortalidad a 90 días y se asoció a mayor debilidad muscular y eventos cardiovasculares",
                        "El BNM está absolutamente prohibido incluso cuando existen asincronías graves con doble disparo persistente",
                        "El rocuronio oral demostró ser superior a la ventilación en decúbito prono",
                    ],
                    1,
                    "ROSE no halló beneficio de supervivencia con BNM temprano sistemático frente a sedación ligera, limitando su uso a asincronías severas refractarias.",
                ),
            ],
            "caso": {
                "titulo": "SDRA grave en guardia R3: de la sobredistensión al destete exitoso",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en UCI a un varón de 56 años (talla 172 cm, PBW 67.8 kg, peso real 98 kg) intubado en urgencias por neumonía grave. Está programado en VCV con Vt 580 mL, FR 18, PEEP 10 cmH2O, FiO2 0.80. Presenta Ppico 37 cmH2O, Pmeseta 33 cmH2O y PaO2 84 mmHg (PaO2/FiO2 105 mmHg). ¿Cuál es tu primer ajuste ventilatorio prioritario?",
                        "opciones": [
                            {"t": "Mantener Vt en 580 mL porque equivale a 6 mL/kg de su peso real y subir FiO2 a 1.0", "ok": False, "ir": "n1", "fb": "Error crítico: usar peso real genera un Vt de 8.6 mL/kg PBW con Pmeseta 33 y ΔP 23 cmH2O, produciendo volutrauma severo."},
                            {"t": "Reducir Vt a ~400 mL (6 mL/kg PBW), ajustar FR para mantener ventilación minuto sin auto-PEEP y reevaluar Pmeseta (<=30) y ΔP (<15 cmH2O)", "ok": True, "ir": "n2", "fb": "Ajuste protector exacto: al basarte en el peso predicho por talla proteges al 'baby lung' y disminuyes la presión de conducción."},
                            {"t": "Realizar una maniobra de reclutamiento escalonada hasta PEEP 35 cmH2O durante 5 minutos", "ok": False, "ir": "n1", "fb": "Contraindicado por el ensayo ART: maniobras prolongadas de alta presión aumentan mortalidad, barotrauma y colapso hemodinámico."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 16 horas, ya con Vt 400 mL, PEEP 14 cmH2O, Pmeseta 28 cmH2O (ΔP 14 cmH2O) y FiO2 0.75, la gasometría muestra PaO2 82 mmHg (PaO2/FiO2 109 mmHg) y pH 7.31 sin asincronías mayores. ¿Cuál es la intervención prioritaria con mayor impacto en mortalidad?",
                        "opciones": [
                            {"t": "Iniciar sesiones tempranas de decúbito prono >=16 horas/día (PROSEVA) y considerar dexametasona temprana + balance hídrico conservador", "ok": True, "ir": "n3", "fb": "Excelente: con PaO2/FiO2 <150 mmHg persistente, el decúbito prono precoz >=16 h/día es la medida de mayor impacto en supervivencia."},
                            {"t": "Mantenerlo en supino e iniciar óxido nítrico inhalado como terapia definitiva", "ok": False, "ir": "n2", "fb": "El óxido nítrico inhalado mejora transitoriamente la PaO2 pero no reduce mortalidad ni sustituye al decúbito prono."},
                            {"t": "Iniciar infusión rutinaria de cisatracurio por 7 días aunque no tenga asincronías", "ok": False, "ir": "n2", "fb": "Sin asincronías graves, el BNM rutinario no mejora mortalidad (ensayo ROSE) y eleva el riesgo de miopatía del paciente crítico."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras cuatro sesiones de prono el paciente mejora notablemente (día 7 de intubación): está alerta (RASS 0), sin vasopresores, PaO2/FiO2 245 mmHg con FiO2 0.35 y PEEP 6 cmH2O. Supera una PRE de 60 minutos en PSV 6 cmH2O con FR 20 rpm y RSBI de 44, pero la prueba de fuga del globo muestra solo 60 mL (<10 %). ¿Qué conducta tomas?",
                        "opciones": [
                            {"t": "Extubarlo inmediatamente sin premedicación porque el RSBI de 44 garantiza éxito absoluto", "ok": False, "ir": "n3", "fb": "Riesgo alto de estridor pos-extubación y reintubación urgente por edema laríngeo tras 7 días intubado con fuga <110 mL."},
                            {"t": "Solicitar traqueostomía inmediata sin administrar esteroides", "ok": False, "ir": "n3", "fb": "Innecesario y prematuro: el edema laríngeo suele responder a esteroide sistémico breve."},
                            {"t": "Administrar metilprednisolona IV al menos 4 horas antes de la extubación, repetir evaluación y extubar con vigilancia estrecha más soporte profiláctico (CNAF/VMNI si alto riesgo)", "ok": True, "ir": "fin", "fb": "Conducta basada en guías ATS/CHEST: previenes obstrucción de vía aérea superior y aseguras una liberación sin complicaciones."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Excelente manejo integral del SDRA. Corregiste la programación a peso predicho, aplicaste prono temprano bajo protocolo PROSEVA y aseguraste una extubación sin estridor laríngeo.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESICM — Guidelines on Acute Respiratory Distress Syndrome: Definition, Phenotyping and Respiratory Support (Grasselli G et al., Intensive Care Med)", "anio": 2023, "url": "https://link.springer.com/article/10.1007/s00134-023-07050-7"},
                {"nombre": "ATS — Clinical Practice Guideline Update on Management of Adult Patients with ARDS (Qadir N et al., AJRCCM)", "anio": 2024, "url": "https://www.atsjournals.org/doi/10.1164/rccm.202311-2011ST"},
                {"nombre": "AJRCCM — A New Global Definition of Acute Respiratory Distress Syndrome (Matthay MA et al.)", "anio": 2024, "url": "https://www.atsjournals.org/doi/10.1164/rccm.202303-0558WS"},
                {"nombre": "NEJM — PROSEVA Trial: Prone Positioning in Severe ARDS (Guérin C et al.)", "anio": 2013, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1214103"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 3: Sepsis refractaria y disfunción orgánica múltiple
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b1-sepsis-refractaria-dom",
            "numero": 3,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Sepsis refractaria y disfunción orgánica múltiple",
            "subtitulo": "Coagulopatía séptica, miocardiopatía séptica, esteroides en choque refractario y soporte orgánico integrado",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Disfunción orgánica múltiple en sepsis refractaria: coagulopatía SIC/CID, miocardiopatía séptica, corticosteroides (SCCM 2024), SA-AKI/TRR y control de foco",
            "preguntaInicial": "Una mujer de 61 años con sepsis abdominal posperforación colónica persiste con norepinefrina a 0.6 mcg/kg/min y vasopresina a las 12 horas del drenaje, desarrollando plaquetas de 54,000/µL, INR 1.7, FEVI de 28 %, oliguria y bilirrubina de 4.2 mg/dL: ¿cómo integras el manejo de la coagulopatía séptica, la miocardiopatía séptica, los esteroides y la lesión renal aguda?",
            "resumen": {
                "intro": "Cuando la respuesta desregulada del huésped ante la infección supera los mecanismos compensadores iniciales, el paciente evoluciona hacia choque séptico refractario y síndrome de disfunción orgánica múltiple (DOM), escenario cuya mortalidad supera el 40–60 %. En este tema de R3 integrarás la fisiopatología endotelial y mitocondrial con el manejo especializado de la coagulopatía inducida por sepsis, la miocardiopatía séptica, los corticosteroides adyuvantes, la lesión renal aguda y el soporte orgánico coordinado.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología del choque refractario, endoteliopatía y disfunción multiorgánica",
                        "rotulos": [
                            "Hiperinflamación e inmunoparálisis",
                            "Lesión del glucocálix endotelial",
                            "Disfunción mitocondrial citopática",
                            "Trayectoria del puntaje SOFA",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-sepsis-dom",
                            "Arquitectura clínica de la sepsis refractaria: coagulopatía, miocardiopatía séptica, esteroides y soporte orgánico.",
                        ),
                        "puntos": [
                            "La sepsis refractaria no consiste únicamente en una tormenta inflamatoria sostenida; de forma simultánea se activan vías antiinflamatorias intensas con apoptosis linfocitaria, agotamiento de células T y disminución de HLA-DR monocitario (inmunoparálisis). Esta doble fase explica por qué los pacientes que sobreviven a la primera semana sufren infecciones nosocomiales oportunistas, reactivación viral y falla orgánica persistente.",
                            "El endotelio vascular es el órgano diana central de la DOM: las citocinas y las metaloproteinasas degradan el glucocálix endotelial (liberando sindecano-1), destruyen las uniones estrechas e inducen fuga capilar masiva, edema intersticial y pérdida de autorregulación microvascular. La sobrecarga excesiva de cristaloides isotónicos agrava mecánicamente el desprendimiento del glucocálix y empeora la hipoxia tisular.",
                            "Incluso cuando se restaura la presión arterial macrocirculatoria, las especies reactivas de oxígeno y el óxido nítrico inhiben complejos de la cadena respiratoria mitocondrial, produciendo 'hipoxia citopática'. Las células disminuyen su metabolismo a un estado de hibernación funcional que explica por qué órganos con necrosis histológica mínima —como el corazón o el riñón en sepsis— sufren disfunción severa pero potencialmente reversible.",
                            "En la práctica clínica, el choque refractario suele definirse por requerimientos crecientes de vasopresores (norepinefrina >0.5–1.0 mcg/kg/min) con hipoperfusión sostenida. Monitorizar la tendencia diaria del puntaje SOFA (respiratorio, coagulación, hepático, cardiovascular, neurológico y renal) evalúa mejor la respuesta terapéutica que una fotografía aislada al ingreso; un incremento >=2 puntos a las 48–72 horas obliga a buscar foco no controlado o resistencia antimicrobiana.",
                        ],
                    },
                    {
                        "titulo": "Coagulopatía inducida por sepsis (SIC), CID y diagnósticos diferenciales",
                        "rotulos": [
                            "Inmunotrombosis y criterios SIC",
                            "CID manifiesta (ISTH >=5)",
                            "Diferencial con PTT y HIT",
                            "Soporte transfusional racional",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Abordaje integrado de la disfunción orgánica séptica y estrategias protectoras en el paciente críticamente enfermo.",
                        ),
                        "puntos": [
                            "La activación del factor tisular monocitario, las trampas extracelulares de neutrófilos (NETs) y el bloqueo de la fibrinólisis por PAI-1 generan microtrombosis diseminada ('inmunotrombosis') que isquemiza órganos vitales. La Sociedad Internacional de Trombosis y Hemostasia (ISTH) definió el puntaje de Coagulopatía Inducida por Sepsis (SIC) combinando INR (>1.2–1.4), plaquetas (<150,000–<100,000/µL) y puntaje SOFA (>=2): un SIC >=4 identifica la fase temprana protrombótica antes del agotamiento de factores.",
                            "Si la sepsis progresa sin control se instaura la coagulación intravascular diseminada (CID) manifiesta (puntaje ISTH >=5 incorporando plaquetas, dímero D elevado, prolongación del TP y fibrinógeno <100 mg/dL), caracterizada por consumo masivo de factores y sangrado difuso simultáneo con trombosis microvascular. El pilar absoluto del tratamiento es erradicar la infección y controlar el foco, no normalizar el laboratorio cosméticamente.",
                            "Ante trombocitopenia severa en UCI jamás asumas automáticamente CID séptica: revisa el frotis periférico buscando esquistocitos (microangiopatía trombótica como PTT con puntaje PLASMIC alto), calcula las 4Ts para trombocitopenia inducida por heparina (HIT, caída >50 % entre días 5–10 con trombosis), considera hemofagocitosis secundaria (HLH con ferritina extrema) y descarta toxicidad por fármacos como linezolid o vancomicina.",
                            "La transfusión profiláctica de hemoderivados en CID sin sangrado no mejora la supervivencia y añade riesgo de TRALI y sobrecarga. Transfunde plaquetas solo si hay hemorragia activa (meta >50,000/µL), procedimiento invasivo de alto riesgo (<50,000/µL) o recuento <10,000/µL; administra crioprecipitado si el fibrinógeno cae <100–150 mg/dL con sangrado y mantén tromboprofilaxis farmacológica con heparina siempre que no exista hemorragia activa.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente en choque séptico por pielonefritis obstructiva tiene plaquetas 78,000/µL (2 pts), INR 1.5 (2 pts) y SOFA de 8 (2 pts para SIC), sin sangrado activo y fibrinógeno de 240 mg/dL. ¿Qué puntaje SIC tiene y debes transfundirle plasma fresco congelado?",
                            "respuesta": "Suma 6 puntos en SIC (>=4, positivo para coagulopatía inducida por sepsis temprana). NO debes transfundir plasma fresco congelado ni plaquetas en ausencia de sangrado activo o procedimiento invasivo de riesgo; la prioridad es desobstrucción urinaria urgente y antimicrobianos activos.",
                        },
                    },
                    {
                        "titulo": "Miocardiopatía séptica y disfunción cardiovascular asociada a sepsis",
                        "rotulos": [
                            "Definición y fenotipos ecográficos",
                            "Diferencia con síndrome coronario",
                            "Impacto de la poscarga y VD",
                            "Soporte inotrópico selectivo",
                        ],
                        "puntos": [
                            "La miocardiopatía séptica ocurre en 20 a 60 % de los choques sépticos y se define como una disfunción miocárdica aguda, intrínseca, no isquémica y potencialmente reversible en 7 a 10 días si el paciente sobrevive. Se manifiesta bajo tres fenotipos ecocardiográficos aislados o combinados: disfunción sistólica ventricular izquierda (FEVI <50 % o caída >=10 %), disfunción diastólica (asociada con fuerte valor pronóstico adverso) y disfunción ventricular derecha.",
                            "La elevación de troponina ultrasensible es casi universal en el choque séptico por lesión miocárdica tipo 2 (desequilibrio oferta-demanda, citocinas y catecolaminas) y no equivale por sí sola a infarto tipo 1. La ecocardiografía distingue la miocardiopatía séptica por hipocinesia global o biventricular difusa no confinada a un territorio coronario único; la coronariografía se reserva si hay elevación del ST o anomalía segmentaria clara.",
                            "Un error conceptual frecuente es sobreestimar la contractilidad izquierda en la fase vasopléjica inicial: una poscarga extremadamente baja enmascara una contractilidad deprimida, haciendo que la FEVI parezca normal hasta que la norepinefrina restaura la resistencia vascular y desenmascara la hipocinesia. La evaluación con deformación longitudinal global (strain) y VTI-TSVI detecta esta disfunción mucho antes.",
                            "El tratamiento consiste en evitar tanto la sobrecarga hídrica como el exceso tóxico de catecolaminas (ahorrando norepinefrina con vasopresina). La dobutamina se reserva exclusivamente para pacientes con hipoperfusión demostrada y bajo gasto cardiaco (VTI bajo, Pv-aCO2 alta) tras optimizar precarga; la administración rutinaria para 'supranormalizar' el gasto cardiaco aumenta arritmias y mortalidad, mientras que los betabloqueadores de acción ultracorta en taquicardia refractaria siguen siendo experimentales.",
                        ],
                    },
                    {
                        "titulo": "Corticosteroides (SCCM 2024) y terapias adyuvantes en choque refractario",
                        "rotulos": [
                            "Fisiopatología de CIRCI",
                            "Evidencia ADRENAL y APROCCHSS",
                            "Guía SCCM 2024 de esteroides",
                            "Terapias sin respaldo (LOVIT)",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-sepsis-dom",
                            "Algoritmo de corticosteroides en choque séptico refractario, soporte renal (SA-AKI) y terapias adyuvantes basadas en evidencia.",
                        ),
                        "puntos": [
                            "La insuficiencia corticosteroidea relacionada con la enfermedad crítica (CIRCI) resulta de la disfunción del eje hipotálamo-hipófisis-suprarrenal, resistencia periférica a receptores de glucocorticoides y metabolismo alterado del cortisol. El diagnóstico en choque séptico es estrictamente clínico (requerimiento sostenido de vasopresores): NO se recomiendan mediciones basales de cortisol ni pruebas de estimulación con ACTH para decidir el inicio del esteroide.",
                            "Dos ensayos monumentales definieron la práctica contemporánea: ADRENAL (3,800 pacientes con hidrocortisona 200 mg/día en infusión continua) demostró reversión más rápida del choque, menos días de ventilación y menor estancia en UCI sin reducir mortalidad a 90 días; APROCCHSS (1,241 pacientes más graves con hidrocortisona 50 mg IV cada 6 horas más fludrocortisona 50 mcg/día enteral por 7 días) sí demostró una reducción absoluta de mortalidad de 6 % a 90 días.",
                            "La actualización focalizada SCCM 2024 y la Campaña Sobreviviendo a la Sepsis sugieren iniciar corticosteroides en adultos con choque séptico que requieren dosis continuas moderadas-altas de vasopresores (p. ej., norepinefrina >=0.25 mcg/kg/min por >=4 horas). El régimen estándar es hidrocortisona 200 mg/día IV (50 mg cada 6 horas o infusión continua) durante 5–7 días o hasta suspender vasopresores, considerando agregar fludrocortisona 50 mcg/día si existe vía enteral funcional.",
                            "Varias terapias adyuvantes populares han fracasado en ensayos rigurosos: el ensayo LOVIT demostró que la vitamina C intravenosa a dosis altas aumentó el desenlace compuesto de muerte o disfunción orgánica persistente; las inmunoglobulinas policlonales y las columnas de hemoadsorción/polimixina B carecen de recomendación rutinaria por falta de beneficio reproducible en supervivencia y costos o riesgos asociados.",
                        ],
                    },
                    {
                        "titulo": "Lesión renal aguda séptica (SA-AKI), falla hepática y encefalopatía",
                        "rotulos": [
                            "Criterios KDIGO y SA-AKI",
                            "Momento de TRR (STARRT-AKI)",
                            "Modalidad TRRC frente a HDI",
                            "Hígado isquémico y encefalopatía",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Integración del soporte renal, hepático y neurológico en la disfunción orgánica múltiple séptica.",
                        ),
                        "puntos": [
                            "La lesión renal aguda asociada a sepsis (SA-AKI) afecta hasta a la mitad de los pacientes con choque séptico y responde más a inflamación microvascular, disfunción tubular y congestión venosa que a simple hipoperfusión global. Su prevención exige evitar nefrotóxicos (aminoglucósidos, contraste innecesario, combinación vancomicina más piperacilina-tazobactam), preferir cristaloides balanceados frente a grandes volúmenes de salino 0.9 % y evitar sobrecarga hídrica.",
                            "El momento óptimo para iniciar terapia de reemplazo renal (TRR) fue resuelto por AKIKI, IDEAL-ICU y STARRT-AKI: el inicio acelerado sistemático en KDIGO estadio 2–3 sin urgencia metabólica NO reduce mortalidad, pero sí aumenta la dependencia de diálisis a 90 días y los eventos adversos. Inicia TRR ante indicaciones absolutas (hiperkalemia refractaria, acidosis metabólica severa, edema pulmonar resistente a diuréticos, uremia sintomática) o anuria/oliguria prolongada (>72 h) sin recuperación.",
                            "En pacientes con choque séptico e inestabilidad hemodinámica o hipertensión intracraneal, la terapia de reemplazo renal continua (TRRC) ofrece mejor tolerancia hemodinámica y control gradual del balance hídrico frente a la hemodiálisis intermitente (HDI), manteniendo una dosis prescrita de efluente de 20–25 mL/kg/h (pautando 25–30 para compensar pausas). Recuerda ajustar antibióticos hidrofílicos según la depuración extracorpórea para evitar infradosificación fatal.",
                            "La disfunción hepática en sepsis adopta dos patrones: hepatitis hipóxica ('hígado de choque' con transaminasas >20 veces el límite superior y LDH altísima por bajo gasto y congestión venosa) y colestasis séptica (hiperbilirrubinemia conjugada por inhibición de transportadores canaliculares por citocinas). Paralelamente, la encefalopatía asociada a sepsis genera alteración aguda del estado mental por neuroinflamación y disrupción de la barrera hematoencefálica, siendo un diagnóstico de exclusión tras descartar hipoglucemia, neuroinfección o evento vascular.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón con choque séptico estable en norepinefrina 0.15 mcg/kg/min cumple KDIGO estadio 3 por creatinina (3.8 mg/dL) y oliguria de 18 horas, pero mantiene K+ 4.7 mEq/L, pH 7.33, HCO3 19 mEq/L y sin congestión pulmonar. Según STARRT-AKI, ¿debes iniciar TRR inmediata hoy?",
                            "respuesta": "No. En ausencia de urgencias dialíticas (hiperkalemia refractaria, acidosis severa, sobrecarga pulmonar o uremia clínica), la estrategia conservadora vigilante evita exposición innecesaria a catéteres, hipotensión intradialítica y mayor dependencia de diálisis a 90 días, ya que ~40 % recupera función renal espontáneamente.",
                        },
                    },
                    {
                        "titulo": "Soporte orgánico integrado, control de foco y fluidoterapia restrictiva",
                        "rotulos": [
                            "Control de foco <=6–12 horas",
                            "Ensayos CLASSIC y CLOVERS",
                            "Metas metabólicas y digestivas",
                            "Límites y proporcionalidad",
                        ],
                        "puntos": [
                            "Ningún vasopresor ni esteroide compensa un foco infeccioso no drenado: el control anatómico definitivo (drenaje percutáneo de abscesos, descompresión biliar o ureteral, desbridamiento de fascitis necrosante o retiro de catéteres/prótesis infectadas) debe ejecutarse tan pronto sea logísticamente posible, idealmente dentro de las primeras 6 a 12 horas. Ante choque refractario que no mejora a las 24 horas, reevalúa sistemáticamente foco residual, antibiótico inadecuado o patógeno resistente.",
                            "Tras la reanimación inicial, la evidencia reciente respalda evitar balances hídricos masivos: el ensayo CLASSIC (2022) y el ensayo CLOVERS (2023) mostraron que una estrategia restrictiva de líquidos con inicio temprano de vasopresores alcanza mortalidad equivalente a la estrategia liberal con menor sobrecarga de volumen, consolidando el manejo personalizado guiado por respuesta dinámica a precarga.",
                            "El soporte orgánico integrado incluye control glucémico con insulina IV ante dos glucemias >180 mg/dL buscando un rango seguro de 140–180 mg/dL (evitando control intensivo 81–108 mg/dL que incrementó hipoglucemia y mortalidad en NICE-SUGAR), profilaxis de úlcera de estrés solo en pacientes con factores de riesgo (coagulopatía, VMI >48 h, choque) y transfusión de eritrocitos con umbral restrictivo de Hb <7 g/dL (ensayo TRISS).",
                            "En pacientes con disfunción orgánica múltiple progresiva pese a soporte máximo y deterioro refractario de >=4 sistemas, la excelencia clínica del internista R3 incluye liderar conferencias familiares estructuradas y honestas sobre objetivos de cuidado, proporcionalidad terapéutica y transición oportuna hacia cuidados paliativos integrados cuando el tratamiento deja de ofrecer una recuperación acorde con los valores del paciente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Soporte dirigido por órgano en sepsis refractaria y DOM",
                    "columnas": ["Sistema afectado", "Diagnóstico clave", "Intervención basada en evidencia"],
                    "filas": [
                        ["Coagulación (SIC/CID)", "SIC >=4 / CID ISTH >=5; frotis para descartar PTT/HIT", "Control de foco + antibiótico; transfundir solo con sangrado o plaquetas <10,000"],
                        ["Corazón (miocardiopatía)", "Ecocardiografía: hipocinesia global VI/VD, VTI bajo", "Evitar sobrecarga y exceso de catecolaminas; dobutamina si bajo gasto"],
                        ["Eje suprarrenal (CIRCI)", "Clínico: choque dependiente de vasopresores >=4 h", "Hidrocortisona 200 mg/d IV ± fludrocortisona 50 mcg/d (SCCM 2024)"],
                        ["Riñón (SA-AKI)", "KDIGO seriado + vigilancia K+/pH/congestión", "Diferir TRR sin urgencia (STARRT-AKI); TRRC si choque inestable"],
                        ["Metabólico / Hematológico", "Glucemia >180 mg/dL; Hb en choque séptico", "Insulina meta 140–180 mg/dL (NICE-SUGAR); transfundir si Hb <7 g/dL (TRISS)"],
                    ],
                },
                "banderas_rojas": [
                    "Transfundir plasma fresco congelado o plaquetas para 'corregir' un INR de 1.7 o plaquetas de 60,000/µL en coagulopatía séptica sin sangrado activo ni procedimiento invasivo.",
                    "Solicitar cortisol sérico basal para decidir si inicias hidrocortisona en un choque séptico refractario con altas dosis de vasopresores.",
                    "Iniciar terapia de reemplazo renal profiláctica precoz por oliguria aislada sin urgencia metabólica ni congestión refractaria.",
                    "Administrar vitamina C intravenosa a dosis altas como rescate del choque séptico (daño demostrado en el ensayo LOVIT) o retrasar el control anatómico del foco.",
                ],
                "perlas": [
                    "El puntaje SIC (>=4) detecta la coagulopatía séptica antes de la CID hemorrágica; en todo trombocitopénico crítico mira el frotis y calcula las 4Ts de HIT.",
                    "La miocardiopatía séptica es reversible en 7–10 días y puede quedar oculta al inicio por la vasoplejía extrema hasta restaurar la poscarga.",
                    "Hidrocortisona 200 mg/día IV (± fludrocortisona 50 mcg/día) acelera la salida del choque refractario y no requiere dosificación previa de cortisol.",
                    "STARRT-AKI y AKIKI confirmaron que esperar indicaciones claras de diálisis evita TRR innecesaria y reduce la dependencia dialítica a largo plazo.",
                    "En sepsis refractaria sin mejoría a las 24 horas piensa siempre en tres culpables: foco no drenado, antibiótico subóptimo/resistencia o diagnóstico no infeccioso.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al tercer tema de Medicina Crítica R3: sepsis refractaria y disfunción orgánica múltiple. Hoy abordaremos el escenario más complejo del internista en terapia intensiva, donde varios órganos fallan en cascada y cada decisión terapéutica debe estar calibrada por la mejor evidencia.",
                "puentes": [
                    "Iniciaremos revisando cómo la endoteliopatía, la inmunoparálisis y la disfunción mitocondrial conducen a la falla multiorgánica y al choque refractario.",
                    "Analizaremos luego la coagulopatía inducida por sepsis, los puntajes SIC y CID de la ISTH y cómo evitar transfusiones inútiles sin omitir PTT o HIT.",
                    "Pasaremos después a la miocardiopatía séptica, su diagnóstico ecocardiográfico y el manejo prudente de la precarga y los inotrópicos.",
                    "Revisaremos a continuación la evidencia actual de corticosteroides (ADRENAL, APROCCHSS y SCCM 2024) y qué terapias adyuvantes debemos abandonar.",
                    "Abordaremos el soporte renal con las lecciones de STARRT-AKI, la disfunción hepática y la encefalopatía asociada a sepsis.",
                    "Finalizaremos integrando el control rápido del foco, la fluidoterapia restrictiva, las metas metabólicas y la comunicación proporcional con la familia.",
                ],
                "cierre": "Sobrevivir a la sepsis refractaria exige visión sistémica: controlar el foco sin demora, proteger cada órgano de la iatrogenia y aplicar con disciplina solo las intervenciones respaldadas por ensayos clínicos sólidos.",
            },
            "tarjetas": [
                card("¿Qué tres variables componen el puntaje ISTH de Coagulopatía Inducida por Sepsis (SIC) y qué umbral lo define?", "Tiempo de protrombina (INR), recuento plaquetario y puntaje SOFA (máximo 2 puntos); un puntaje total >=4 define SIC temprana."),
                card("¿Cuál es el pilar terapéutico de la CID asociada a sepsis y qué umbral de plaquetas justifica transfusión profiláctica sin sangrado?", "Control agresivo de la infección y del foco; sin hemorragia activa ni procedimiento invasivo solo se transfunden plaquetas si caen <10,000/µL."),
                card("¿Qué caracteriza ecocardiográficamente a la miocardiopatía séptica frente al choque cardiogénico isquémico?", "Disfunción sistólica o diastólica aguda biventricular o global no confinada a un territorio coronario único, potencialmente reversible en 7–10 días."),
                card("¿Por qué la FEVI inicial en un paciente con choque séptico vasopléjico puede subestimar la gravedad de una miocardiopatía séptica?", "Porque la poscarga (RVS) extremadamente baja facilita el vaciamiento ventricular; al restaurar la PAM con norepinefrina se desenmascara la hipocinesia real."),
                card("¿Qué diferencia principal arrojaron ADRENAL y APROCCHSS sobre los corticosteroides en choque séptico?", "ADRENAL (hidrocortisona sola) aceleró la reversión del choque sin bajar mortalidad; APROCCHSS (hidrocortisona + fludrocortisona en pacientes más graves) redujo mortalidad a 90 días."),
                card("Según la guía SCCM 2024, ¿se requiere medir cortisol sérico basal antes de iniciar hidrocortisona en choque séptico refractario?", "No; la indicación es puramente clínica (dependencia sostenida de dosis moderadas-altas de vasopresores) porque el cortisol sérico no predice respuesta terapéutica."),
                card("¿Cuál fue el resultado clave del ensayo LOVIT sobre vitamina C intravenosa en dosis altas en pacientes con sepsis en UCI?", "Incrementó significativamente el desenlace compuesto de muerte o disfunción orgánica persistente a los 28 días, por lo que no debe utilizarse."),
                card("¿Qué demostró el ensayo STARRT-AKI respecto al inicio precoz frente al estándar de terapia de reemplazo renal en LRA grave?", "El inicio precoz sin urgencia metabólica no redujo la mortalidad a 90 días, pero aumentó los eventos adversos y la dependencia persistente de diálisis."),
                card("¿Qué dosis de efluente se recomienda prescribir en terapia de reemplazo renal continua (TRRC) para lograr una dosis entregada óptima?", "Entregar 20–25 mL/kg/h (prescribiendo 25–30 mL/kg/h para compensar interrupciones técnicas), ajustando cuidadosamente las dosis de antibióticos hidrofílicos."),
                card("¿Cuál fue la conclusión práctica de los ensayos CLASSIC y CLOVERS en la fluidoterapia del choque séptico?", "La estrategia restrictiva de líquidos con vasopresores tempranos ofrece mortalidad similar a la estrategia liberal, evitando sobrecarga hídrica innecesaria."),
                card("¿Cuál es el umbral transfusional de hemoglobina respaldado por el ensayo TRISS en el choque séptico sin isquemia miocárdica activa?", "Umbral restrictivo de Hb <7.0 g/dL, que logró igual mortalidad a 90 días con reducción de ~50 % en unidades transfundidas frente al umbral de 9 g/dL."),
                card("¿Qué rango objetivo de glucemia estableció el ensayo NICE-SUGAR para pacientes críticamente enfermos con sepsis?", "Iniciar insulina IV si dos glucemias superan 180 mg/dL apuntando a 140–180 mg/dL; el control estricto (81–108 mg/dL) aumentó hipoglucemia grave y mortalidad."),
            ],
            "preguntas": [
                preg(
                    "Un varón de 65 años en choque séptico por peritonitis fecal presenta plaquetas de 48,000/µL, INR 1.8, dímero D muy elevado y fibrinógeno de 130 mg/dL sin sangrado clínico activo ni procedimientos pendientes en las próximas 24 horas. ¿Cuál es la conducta hematológica correcta?",
                    [
                        "Transfundir 4 unidades de plasma fresco congelado y 1 aféresis plaquetaria para normalizar el INR antes de que sangre",
                        "Priorizar el control quirúrgico del foco y antibióticos activos, manteniendo tromboprofilaxis si no hay hemorragia y reservando hemoderivados para sangrado activo o procedimientos invasivos",
                        "Iniciar infusión de ácido tranexámico continuo durante 72 horas para bloquear la fibrinólisis",
                        "Administrar complejo protrombínico de cuatro factores de forma profiláctica cada 12 horas",
                    ],
                    1,
                    "En CID séptica sin sangrado activo, la transfusión profiláctica de plasma o plaquetas (>10,000/µL) no mejora desenlaces; antifibrinolíticos están contraindicados en CID protrombótica.",
                ),
                preg(
                    "En un paciente en choque séptico tratado con norepinefrina 0.50 mcg/kg/min y vasopresina 0.03 U/min durante 8 horas que mantiene PAM de 62 mmHg, ¿cuál es el régimen corticosteroideo más acorde con APROCCHSS y la actualización SCCM 2024?",
                    [
                        "Esperar el resultado de una prueba de estimulación con 250 mcg de cosintropina antes de indicar esteroides",
                        "Hidrocortisona 200 mg/día IV (50 mg cada 6 h o infusión continua) considerando añadir fludrocortisona 50 mcg/día enteral",
                        "Metilprednisolona en pulsos de 1,000 mg IV cada 24 horas por 3 días",
                        "Dexametasona 4 mg IV dosis única semanal sin vigilancia glucémica",
                    ],
                    1,
                    "La indicación de hidrocortisona (200 mg/día ± fludrocortisona 50 mcg/día) en choque séptico refractario es clínica y no debe demorarse por pruebas de cortisol.",
                ),
                preg(
                    "Una paciente de 58 años en choque séptico por neumonía muestra al ingreso FEVI de 58 % con RVS muy bajas; a las 12 horas, tras restaurar PAM de 68 mmHg con norepinefrina, presenta VTI-TSVI de 10 cm, hipocinesia global con FEVI de 30 %, troponina moderadamente elevada sin cambios isquémicos localizados en el ECG y Pv-aCO2 de 9 mmHg. ¿Cuál es el diagnóstico más probable?",
                    [
                        "Infarto agudo de miocardio con elevación del ST de tronco coronario izquierdo que exige trombólisis inmediata",
                        "Miocardiopatía séptica desenmascarada al restaurar la poscarga con vasopresores",
                        "Ruptura aguda de músculo papilar por endocarditis bacteriana",
                        "Sobredosis iatrogénica de calcio intravenoso",
                    ],
                    1,
                    "La hipocinesia global no territorial desenmascarada tras normalizar la poscarga es característica de la miocardiopatía séptica reversible.",
                ),
                preg(
                    "Un paciente de 70 años en choque séptico con norepinefrina 0.40 mcg/kg/min desarrolla SA-AKI KDIGO 3 con hiperkalemia refractaria de 6.6 mEq/L con ensanchamiento del QRS y acidosis metabólica severa (pH 7.12). ¿Qué modalidad y prescripción de terapia de reemplazo renal es más apropiada?",
                    [
                        "Esperar otras 48 horas para ver si recupera diuresis espontánea según STARRT-AKI",
                        "Iniciar terapia de reemplazo renal continua (TRRC) con dosis objetivo entregada de 20–25 mL/kg/h (prescrita ~25–30 mL/kg/h) y ajustar antibióticos hidrofílicos",
                        "Realizar hemodiálisis intermitente ultrarrápida de 2 horas con ultrafiltración de 4 litros",
                        "Indicar diálisis peritoneal ambulatoria con recambios cada 12 horas",
                    ],
                    1,
                    "Ante urgencia vital (K+ 6.6 con cambios ECG y pH 7.12) en paciente inestable con vasopresores altos, la TRRC inmediata a 20–25 mL/kg/h es la modalidad de elección.",
                ),
                preg(
                    "Un residente propone agregar vitamina C 50 mg/kg cada 6 horas, tiamina e hidrocortisona ('protocolo HAT') a un paciente en choque séptico refractario para reducir la mortalidad. ¿Qué le respondes con base en la evidencia de ensayos aleatorizados (VICTAS y LOVIT)?",
                    [
                        "Que el protocolo HAT demostró reducir la mortalidad a la mitad y es obligatorio en toda UCI",
                        "Que la hidrocortisona tiene respaldo en choque refractario, pero la vitamina C en dosis altas no reduce mortalidad e incluso aumentó muerte o disfunción orgánica persistente en LOVIT",
                        "Que debe sustituirse la hidrocortisona por vitamina C aislada para evitar hiperglucemia",
                        "Que la vitamina C es la terapia de primera línea en la coagulopatía inducida por sepsis",
                    ],
                    1,
                    "VICTAS fue neutro y LOVIT mostró mayor riesgo de muerte o disfunción orgánica persistente con vitamina C IV en dosis altas; solo la hidrocortisona conserva indicación en choque refractario.",
                ),
                preg(
                    "Paciente en día 8 de UCI por sepsis abdominal que recibe enoxaparina profiláctica presenta caída súbita de plaquetas de 210,000 a 68,000/µL y trombosis venosa profunda iliofemoral derecha, con INR normal y fibrinógeno de 380 mg/dL. ¿Qué diagnóstico diferencial prioritario debes descartar antes de atribuirlo a CID séptica?",
                    [
                        "Trombocitopenia inducida por heparina (HIT) mediante puntaje 4Ts, suspensión inmediata de heparina y anticoagulación alternativa no heparínica",
                        "Deficiencia nutricional aguda de vitamina K por ayuno de 48 horas",
                        "Pseudotrombocitopenia por citrato que no requiere ninguna modificación terapéutica",
                        "Coagulopatía dilucional pura secundaria a transfusión de albúmina",
                    ],
                    0,
                    "Caída >50 % de plaquetas entre días 5–10 con trombosis nueva y TP/fibrinógeno normales otorga un puntaje 4Ts alto para HIT, exigiendo suspender heparina y cambiar a argatrobán/fondaparinux/bivalirudina.",
                ),
                preg(
                    "En un paciente en choque séptico sin hemorragia activa ni síndrome coronario agudo cuya hemoglobina desciende a 7.8 g/dL al tercer día de UCI, ¿cuál es la conducta transfusional respaldada por el ensayo TRISS?",
                    [
                        "Transfundir 2 concentrados eritrocitarios de inmediato para mantener Hb >=9.5 g/dL y elevar el DO2",
                        "No transfundir y mantener un umbral restrictivo de Hb <7.0 g/dL mientras no exista sangrado activo ni isquemia miocárdica aguda",
                        "Administrar eritropoyetina recombinante en bolo IV para elevar la hemoglobina en 6 horas",
                        "Transfundir sangre total fresca de rutina en todo choque séptico con lactato >2 mmol/L",
                    ],
                    1,
                    "El ensayo TRISS demostró que un umbral de transfusión de Hb <7.0 g/dL es igual de seguro que <9.0 g/dL en choque séptico y reduce a la mitad la exposición transfusional.",
                ),
                preg(
                    "Un paciente en choque séptico refractario muestra al día 2 elevación abrupta de AST a 3,400 U/L, ALT a 2,900 U/L y LDH a 4,800 U/L con INR 2.1, en contexto de hipoperfusión transitoria y congestión venosa derecha. ¿Cuál es el patrón hepático más probable?",
                    [
                        "Colestasis séptica pura mediada por endotoxinas sin necrosis celular",
                        "Hepatitis hipóxica ('hígado de choque') por combinación de bajo flujo arterial e hipertensión venosa hepática",
                        "Hepatotoxicidad idiosincrática por meropenem de aparición hiperaguda",
                        "Cirrosis biliar primaria descompensada por la estancia hospitalaria",
                    ],
                    1,
                    "Elevaciones masivas (>20x LSN) de aminotransferasas y LDH con caída rápida tras restaurar la hemodinamia definen clásicamente la hepatitis hipóxica o isquémica.",
                ),
            ],
            "caso": {
                "titulo": "Choque séptico refractario: conteniendo la cascada de DOM",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 63 años con sepsis por absceso retroperitoneal perirrenal que lleva 6 horas en UCI recibiendo meropenem, vancomicina y líquidos iniciales. Pese a norepinefrina 0.55 mcg/kg/min y vasopresina 0.03 U/min mantiene PAM de 60 mmHg, lactato 5.4 mmol/L, plaquetas 72,000/µL e INR 1.6 sin sangrado. La tomografía confirma una colección drenable de 8 cm. ¿Cuál es tu combinación de decisiones prioritarias?",
                        "opciones": [
                            {"t": "Gestionar drenaje percutáneo urgente (<=6–12 h) e iniciar hidrocortisona 200 mg/día IV (± fludrocortisona enteral si tolera) sin transfundir plasma ni plaquetas", "ok": True, "ir": "n2", "fb": "Decisión de primer nivel: atacas el foco causal, añades esteroide para choque refractario conforme a SCCM 2024 y evitas transfusiones profilácticas innecesarias en SIC sin sangrado."},
                            {"t": "Diferir el drenaje 48 horas hasta corregir el INR con 6 unidades de plasma fresco y esperar un cortisol sérico basal", "ok": False, "ir": "n1", "fb": "Doble error grave: retrasar el control del foco perpetúa la DOM y el cortisol basal no debe demorar la hidrocortisona en choque refractario."},
                            {"t": "Agregar vitamina C 50 mg/kg cada 6 horas y subir cristaloides a 6 litros en 3 horas", "ok": False, "ir": "n1", "fb": "La vitamina C en dosis altas empeoró desenlaces en LOVIT y los bolos indiscriminados empeoran el edema y el glucocálix."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras el drenaje percutáneo exitoso del absceso, a las 14 horas la PAM mejora a 68 mmHg pero el paciente presenta oliguria (0.25 mL/kg/h por 12 h), creatinina de 2.9 mg/dL (basal 1.0, KDIGO 2–3), potasio 4.8 mEq/L, pH 7.31, bicarbonato 18 mEq/L y radiografía pulmonar limpia. Además recibe vancomicina + piperacilina-tazobactam tras ajuste empírico previo. ¿Cuál es tu conducta renal óptima?",
                        "opciones": [
                            {"t": "Iniciar TRRC de inmediato de manera preventiva para 'limpiar citocinas' aunque no tenga urgencias metabólicas", "ok": False, "ir": "n2", "fb": "STARRT-AKI y AKIKI demostraron que la TRR precoz sin indicación urgente no mejora supervivencia y aumenta dependencia dialítica a 90 días."},
                            {"t": "Evitar nefrotóxicos (suspender vancomicina si no hay SARM o sustituir piperacilina-tazobactam por cefepime/meropenem según cultivo), evitar sobrecarga y vigilar estrechamente criterios reales de TRR", "ok": True, "ir": "n3", "fb": "Manejo nefroprotector basado en evidencia: eliminas sinergia nefrotóxica y evitas iniciar diálisis prematuramente."},
                            {"t": "Administrar dopamina a dosis renal (2 mcg/kg/min) y 2 litros de solución salina 0.9 % para forzar diuresis", "ok": False, "ir": "n2", "fb": "La 'dosis renal' de dopamina no previene LRA ni reduce mortalidad, y el salino hiperclorémico en exceso agrava la acidosis y la lesión renal."},
                        ],
                    },
                    "n3": {
                        "texto": "Al tercer día el paciente se encuentra con norepinefrina en descenso (0.10 mcg/kg/min), recuperación progresiva de la diuresis y glucemias de 225 y 240 mg/dL, con hemoglobina de 7.6 g/dL sin hemorragia ni isquemia cardiaca. ¿Cómo ajustas las metas metabólicas y hematológicas?",
                        "opciones": [
                            {"t": "Iniciar insulina IV apuntando a 80–110 mg/dL y transfundir 2 paquetes globulares para alcanzar Hb >9.5 g/dL", "ok": False, "ir": "n3", "fb": "Contradice NICE-SUGAR (control estricto aumenta hipoglucemia y mortalidad) y TRISS (no hay beneficio en transfundir con Hb >7 g/dL sin sangrado/isquemia)."},
                            {"t": "No tratar la hiperglucemia hasta superar 300 mg/dL y suspender la hidrocortisona bruscamente hoy", "ok": False, "ir": "n3", "fb": "Dos glucemias >180 mg/dL requieren insulina protocolizada; la hidrocortisona se mantiene hasta completar el curso corto o salir de vasopresores."},
                            {"t": "Iniciar protocolo de insulina IV con meta de 140–180 mg/dL y mantener estrategia transfusional restrictiva sin transfundir mientras Hb permanezca >=7.0 g/dL", "ok": True, "ir": "fin", "fb": "Cumplimiento impecable de NICE-SUGAR, TRISS y soporte orgánico integrado."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Excelente resolución de la sepsis refractaria. Ejecutaste control rápido del foco, iniciaste esteroides sin retrasos, aplicaste STARRT-AKI para evitar TRR innecesaria y cumpliste las metas seguras de glucemia y transfusión.",
                    },
                },
            },
            "guias": [
                {"nombre": "Surviving Sepsis Campaign — International Guidelines for Management of Sepsis and Septic Shock (Evans L et al., Intensive Care Med)", "anio": 2021, "url": "https://link.springer.com/article/10.1007/s00134-021-06506-y"},
                {"nombre": "SCCM — 2024 Focused Update: Guidelines on Use of Corticosteroids in Sepsis, ARDS, and CAP (Chaudhuri D et al., Crit Care Med)", "anio": 2024, "url": "https://journals.lww.com/ccmjournal/fulltext/2024/05000/2024_focused_update__guidelines_on_use_of.15.aspx"},
                {"nombre": "ISTH — Diagnosis and Management of Sepsis-Induced Coagulopathy and DIC (Iba T et al., J Thromb Haemost)", "anio": 2019, "url": "https://onlinelibrary.wiley.com/doi/10.1111/jth.14578"},
                {"nombre": "NEJM — STARRT-AKI Investigators: Timing of Initiation of Renal-Replacement Therapy in Acute Kidney Injury", "anio": 2020, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2000741"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 4: Sedación, analgesia, delirium y nutrición en el paciente grave
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b1-sedacion-delirium-nutricion-uci",
            "numero": 4,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Sedación, analgesia, delirium y nutrición en el paciente grave",
            "subtitulo": "Paquete ABCDEF, escalas RASS/CAM-ICU, prevención de miopatía del paciente crítico y soporte nutricional",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Paquete ABCDEF de liberación en UCI, escalas BPS/CPOT, RASS y CAM-ICU, prevención de ICUAW y soporte nutricional basado en ESPEN/ASPEN",
            "preguntaInicial": "Un varón de 66 años lleva 5 días bajo ventilación mecánica por neumonía grave recibiendo midazolam y fentanilo en infusión continua (RASS -4), con nutrición enteral suspendida por 'residuo gástrico de 250 mL' y glucemia de 235 mg/dL: ¿cómo rediseñas su plan aplicando el paquete ABCDEF, el tamizaje CAM-ICU, la prevención de ICUAW y la nutrición crítica moderna?",
            "resumen": {
                "intro": "Durante décadas la sedación profunda, la inmovilización estricta y el ayuno prolongado se consideraron inevitables en terapia intensiva; hoy sabemos que constituyen agresiones iatrogénicas que prolongan la ventilación mecánica, disparan el delirium y generan discapacidad grave a largo plazo. Para el residente de tercer año, dominar el paquete ABCDEF, la analgo-sedación ligera guiada por RASS, el manejo basado en evidencia del delirium, la prevención de la debilidad adquirida en UCI y la nutrición metabólicamente segura define la calidad asistencial moderna.",
                "secciones": [
                    {
                        "titulo": "Arquitectura del paquete ABCDEF y enfoque de analgesia primero",
                        "rotulos": [
                            "Impacto del paquete ABCDEF",
                            "Analgesia primero (A1)",
                            "Escalas BPS y CPOT",
                            "Analgesia multimodal ahorradora",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-abcdef-uci",
                            "Componentes del paquete ABCDEF, monitoreo neurológico (RASS/CAM-ICU), prevención de ICUAW y soporte nutricional.",
                        ),
                        "puntos": [
                            "El paquete ABCDEF (ICU Liberation) de la SCCM articula seis intervenciones diarias interdependientes: A (evaluar, prevenir y tratar el dolor), B (pruebas diarias coordinadas de despertar espontáneo y respiración espontánea, SAT+SBT), C (elección correcta de analgesia y sedación ligera), D (evaluación, prevención y manejo del delirium), E (movilización temprana y ejercicio) y F (involucramiento y empoderamiento familiar). En la cohorte multicéntrica de más de 15,000 pacientes de Pun y colaboradores, su cumplimiento completo mostró una reducción dosis-dependiente de mortalidad, días de ventilación y delirium.",
                            "La filosofía 'analgesia primero' (analgosedation) reconoce que hasta 50–70 % de los pacientes críticos experimentan dolor en reposo y casi todos durante procedimientos rutinarios como aspiración traqueal o cambios posturales. Tratar primero el dolor antes de añadir sedantes disminuye el requerimiento total de hipnóticos, acorta la duración de la ventilación mecánica y reduce la agitación secundaria a dolor no reconocido.",
                            "Cuando el paciente puede comunicarse, su autorreporte (escala numérica 0–10) es el estándar de oro. En pacientes intubados incapaces de expresarse, las guías PADIS recomiendan las dos escalas conductuales más validadas: BPS (Behavioral Pain Scale, rango 3–12; dolor significativo >=6) y CPOT (Critical-Care Pain Observation Tool, rango 0–8; dolor significativo >=3), basadas en expresión facial, movimientos corporales, tensión muscular y adaptación al ventilador; nunca confíes solo en taquicardia o hipertensión.",
                            "Aunque los opioides intravenosos (fentanilo, hidromorfona, morfina) siguen siendo la base para el dolor agudo intenso, la analgesia multimodal con acetaminofén programado, dosis subanestésicas de ketamina, gabapentinoides en dolor neuropático o bloqueos regionales en trauma torácico reduce la exposición opioide, el íleo, la depresión respiratoria y el riesgo de delirium.",
                        ],
                    },
                    {
                        "titulo": "Sedación ligera dirigida por RASS, SAT+SBT y selección de sedantes",
                        "rotulos": [
                            "Meta RASS 0 a -2",
                            "Coordinación SAT más SBT",
                            "Propofol y vigilancia PRIS",
                            "Dexmedetomidina vs benzodiacepinas",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Integración práctica del paquete ABCDEF, titulación de sedación ligera y protección orgánica en el paciente grave.",
                        ),
                        "puntos": [
                            "La sedación profunda temprana (RASS -4 a -5) se asocia de forma independiente con mayor mortalidad, estancia prolongada y disfunción cognitiva persistente. Salvo indicaciones puntuales (bloqueo neuromuscular, hipertensión intracraneal refractaria, estatus epiléptico o SDRA con asincronía severa), la meta universal es sedación ligera (RASS 0 a -2: paciente tranquilo, despierto o que despierta brevemente al llamado verbal manteniendo contacto visual).",
                            "El ensayo ABC demostró que emparejar diariamente una prueba de despertar espontáneo (SAT: suspender sedantes verificando seguridad) seguida inmediatamente de una prueba de respiración espontánea (SBT) redujo en 3 días la duración de la ventilación mecánica y disminuyó en 14 % la mortalidad absoluta al año. Realizar ambas pruebas de manera coordinada entre enfermería, terapia respiratoria y médicos es mucho más eficaz que hacerlas aisladas.",
                            "Las guías PADIS prefieren agentes no benzodiacepínicos (propofol o dexmedetomidina) sobre midazolam o lorazepam, ya que las benzodiacepinas se acumulan en grasa y disfunción renal/hepática, multiplican el delirium y prolongan el despertar. El propofol permite titulación ultrarrápida y control de presión intracraneal, pero a dosis altas (>4–5 mg/kg/h por >48 horas) obliga a vigilar el síndrome de infusión de propofol (PRIS: acidosis láctica, rabdomiólisis, hiperkalemia, hipertrigliceridemia y arritmias fatales).",
                            "La dexmedetomidina (agonista alfa-2 central) produce sedación cooperativa sin depresión respiratoria, útil en agitación durante el destete o ventilación no invasiva; sus principales efectos adversos son bradicardia e hipotensión. Los ensayos SPICE III y MENDS2 mostraron desenlaces globales similares frente a propofol (con mejor supervivencia en >65 años pero precaución en jóvenes en SPICE III), confirmando que ambos agentes superan claramente a las benzodiacepinas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente ventilado de 52 años lleva 60 horas con propofol a 5.5 mg/kg/h por agitación severa; desarrolla repentinamente lactato de 7.2 mmol/L sin sepsis activa, CK de 14,000 U/L, triglicéridos de 980 mg/dL y elevación del ST tipo Brugada en V1–V2. ¿Cuál es el diagnóstico y la acción inmediata?",
                            "respuesta": "Síndrome de infusión de propofol (PRIS). Debe suspenderse de inmediato el propofol, rotar a otro régimen analgo-sedante (p. ej., dexmedetomidina más analgesia multimodal), ofrecer soporte hemodinámico/cardiaco, corregir hiperkalemia y acidosis, y valorar TRRC si hay falla renal o acidosis refractaria.",
                        },
                    },
                    {
                        "titulo": "Delirium en el paciente crítico: CAM-ICU, fenotipos y evidencia MIND-USA",
                        "rotulos": [
                            "Predominio del fenotipo hipoactivo",
                            "Algoritmo diagnóstico CAM-ICU",
                            "Prevención no farmacológica",
                            "Antipsicóticos: MIND-USA y AID-ICU",
                        ],
                        "puntos": [
                            "El delirium es una falla cerebral aguda fluctuante que afecta al 30–50 % de los pacientes en UCI y hasta 70 % en ventilación mecánica, constituyendo un predictor independiente de mortalidad y deterioro cognitivo a un año. Más del 60 % corresponde al fenotipo hipoactivo (letargo, abulia, respuesta lenta), que pasa completamente desapercibido sin tamizaje formal pero conlleva peor pronóstico que el delirium hiperactivo agitado.",
                            "La herramienta CAM-ICU (junto con ICDSC) debe aplicarse al menos una vez por turno siempre que el paciente tenga RASS >=-3. Es positiva cuando coexisten dos criterios obligatorios —(1) cambio agudo o curso fluctuante del estado mental y (2) inatención (prueba de letras SAVEAHAART con >2 errores)— más al menos uno de dos criterios adicionales: (3) nivel de conciencia alterado (RASS distinto de 0) o (4) pensamiento desorganizado.",
                            "La intervención más efectiva contra el delirium es la prevención multicomponente no farmacológica: retirar benzodiacepinas y anticolinérgicos, corregir hipoxemia, sepsis, dolor, retención urinaria e hipoglucemia, proveer lentes y audífonos, orientar día y noche protegiendo el ciclo sueño-vigilia (reducir ruido y luces nocturnas), movilizar precozmente y facilitar la presencia familiar continua.",
                            "Dos ensayos aleatorizados definitivos —MIND-USA (haloperidol o ziprasidona frente a placebo) y AID-ICU (haloperidol frente a placebo)— demostraron que los antipsicóticos NO previenen el delirium, NO acortan su duración y NO reducen la mortalidad. Por ello, las guías PADIS desaconsejan su uso rutinario o profiláctico, reservando dosis bajas transitorias únicamente si existe agitación severa con riesgo de autoextubación o daño físico, vigilando estrictamente el intervalo QTc.",
                        ],
                    },
                    {
                        "titulo": "Debilidad adquirida en UCI (ICUAW), movilización temprana y síndrome pos-UCI",
                        "rotulos": [
                            "CIP, CIM y diagnóstico MRC",
                            "Factores de riesgo modificables",
                            "Movilización temprana y TEAM",
                            "Síndrome pos-UCI (PICS)",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-abcdef-uci",
                            "Prevención integrada de miopatía/polineuropatía del paciente crítico (ICUAW), rehabilitación y nutrición segura.",
                        ),
                        "puntos": [
                            "La debilidad adquirida en UCI (ICUAW) engloba la polineuropatía del paciente crítico (CIP, degeneración axonal sensitivo-motora), la miopatía del paciente crítico (CIM, pérdida selectiva de filamentos gruesos de miosina con preservación sensitiva) y su superposición frecuente (CINM). Se diagnostica clínicamente en pacientes despiertos y cooperadores mediante la escala MRC (Medical Research Council, 12 grupos musculares puntuados 0–5): un puntaje total <48/60 define ICUAW, afectando también al diafragma y prolongando el destete.",
                            "Los principales detonantes son sepsis y falla multiorgánica, hiperglucemia sostenida, inmovilización prolongada, sedación profunda y exposición acumulada a corticosteroides o bloqueadores neuromusculares. No existe ningún fármaco capaz de revertir la ICUAW una vez establecida; la prevención activa desde el primer día constituye la única estrategia eficaz.",
                            "La movilización temprana (letra E del paquete ABCDEF: ejercicios en cama, sedestación al borde, bipedestación y deambulación progresiva) mejora fuerza muscular, días sin delirium e independencia funcional al alta. No obstante, el ensayo TEAM (2022) advirtió que forzar intensidad máxima excesiva de forma prematura no superó al cuidado estándar activo y aumentó eventos adversos (desaturación, arritmias); debe aplicarse con criterios claros de seguridad hemodinámica y respiratoria.",
                            "Hasta la mitad de los sobrevivientes de UCI padece el síndrome pos-UCI (PICS), que combina secuelas físicas (ICUAW), cognitivas (demencia leve o déficit ejecutivo tras delirium prolongado) y psicológicas (ansiedad, depresión y trastorno de estrés postraumático), impactando también a la familia (PICS-F). El uso de diarios de UCI, la presencia familiar abierta (letra F) y el seguimiento ambulatorio estructurado atenúan estas secuelas.",
                        ],
                    },
                    {
                        "titulo": "Soporte nutricional crítico: vía enteral, calorías y proteínas (ESPEN/ASPEN)",
                        "rotulos": [
                            "Tamizaje NUTRIC y NRS-2002",
                            "Nutrición enteral <24–48 h",
                            "Energía: evitar sobrealimentación",
                            "Proteínas y ensayo EFFORT",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Esquema de soporte nutricional temprano, metas energéticas progresivas y prevención de complicaciones metabólicas en UCI.",
                        ),
                        "puntos": [
                            "La desnutrición previa y el hipercatabolismo agudo aceleran la pérdida de masa magra en la primera semana de UCI. Aunque herramientas como NRS-2002 y NUTRIC modificado (sin IL-6) identifican a los pacientes con mayor riesgo nutricional que más se benefician de soporte temprano, recuerda que los marcadores clásicos como albúmina y prealbúmina son reactantes negativos de fase aguda inflamatoria y NO reflejan el estado nutricional en el paciente crítico.",
                            "La nutrición enteral (NE) temprana (dentro de las primeras 24 a 48 horas) es la vía de elección frente a la parenteral porque preserva la integridad de la barrera mucosa intestinal, modula la inmunidad asociada a mucosas y reduce infecciones. Debe diferirse temporalmente solo en choque no controlado con vasopresores en ascenso rápido, hipoxemia o acidosis no compensada, sangrado digestivo activo o isquemia mesentérica; con vasopresores estables a dosis bajas-moderadas puede iniciarse NE trófica vigilando tolerancia (NUTRIREA-2).",
                            "En la fase aguda temprana (días 1–3) el organismo produce glucosa endógena no suprimible por catabolismo, por lo que administrar el 100 % de las calorías desde el día 1 resulta deletéreo (sobrealimentación). Las guías ESPEN 2023 recomiendan calorimetría indirecta cuando esté disponible o iniciar de forma hipocalórica progresiva (<70 % del gasto estimado, ~12–20 kcal/kg/día) avanzando hacia 20–25 kcal/kg/día entre los días 3 y 7 (respaldado también por NUTRIREA-3).",
                            "Las metas proteicas tradicionales de 1.2–2.0 g/kg/día fueron matizadas por el ensayo EFFORT Protein (2023): dosis altas (>=2.2 g/kg/día) no mejoraron desenlaces globales y aumentaron la mortalidad en pacientes con lesión renal aguda y puntajes SOFA elevados. Actualmente se favorece un aporte moderado y progresivo cercano a 1.2–1.3 g/kg/día (peso ajustado en obesidad), evitando sobrecargas proteicas tempranas en falla orgánica grave.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hombre de 70 kg en día 2 de UCI por choque séptico ya estabilizado con norepinefrina a 0.12 mcg/kg/min y LRA KDIGO 2 sin diálisis está listo para iniciar soporte nutricional. ¿Qué vía, meta calórica inicial y meta proteica eliges conforme a ESPEN 2023 y EFFORT Protein?",
                            "respuesta": "Nutrición enteral temprana por sonda gástrica (trófica a progresiva), con aporte energético inicial hipocalórico (~15–20 kcal/kg/día, evitando sobrealimentar en días 1–3) y proteína moderada (~1.2–1.3 g/kg/día), evitando dosis altas >=2.2 g/kg/día que resultaron dañinas en pacientes con LRA en EFFORT Protein.",
                        },
                    },
                    {
                        "titulo": "Nutrición parenteral, intolerancia enteral y síndrome de realimentación",
                        "rotulos": [
                            "Momento de NP (EPaNIC)",
                            "Residuo gástrico y procinéticos",
                            "Síndrome de realimentación",
                            "Tiamina y electrolitos clave",
                        ],
                        "puntos": [
                            "Si la vía enteral está absolutamente contraindicada (obstrucción mecánica, isquemia intestinal, fístula de alto gasto o síndrome compartimental abdominal), el momento de iniciar nutrición parenteral (NP) depende del riesgo nutricional basal: en pacientes previamente bien nutridos, el ensayo EPaNIC demostró que diferir la NP complementaria hasta después del día 7 redujo infecciones, días de ventilación y costos frente a iniciarla en las primeras 48 horas; en desnutridos graves puede considerarse más temprano (días 3–7).",
                            "La medición rutinaria del volumen residual gástrico (VRG) en pacientes asintomáticos conduce a suspensiones injustificadas de la alimentación y no reduce la neumonía aspirativa (ensayo REGANE/NUTRIREA-1). No suspendas la NE por residuos <500 mL en ausencia de vómito, distensión severa o dolor abdominal; ante intolerancia persistente agrega eritromicina o metoclopramida como procinéticos y, si fracasan, avanza una sonda pospilórica.",
                            "El síndrome de realimentación amenaza a pacientes con desnutrición crónica, alcoholismo, oncología o ayuno prolongado >5–7 días al reintroducir carbohidratos: la liberación brusca de insulina desplaza masivamente fósforo, potasio y magnesio al espacio intracelular, provocando hipofosfatemia severa (falla respiratoria por debilidad diafragmática, hemólisis, arritmias), edema por retención de sodio y encefalopatía de Wernicke por agotamiento agudo de tiamina.",
                            "La prevención y manejo exigen identificar el riesgo antes de alimentar, administrar tiamina 100–300 mg IV diarios durante al menos 3 días antes y durante la realimentación, iniciar con aporte calórico restringido (~50 % o 10–15 kcal/kg/día) y monitorizar electrolitos cada 12–24 horas. Una caída aguda de fosfato >0.5 mg/dL (o <2.0 mg/dL) durante las primeras 72 horas obliga a reponer electrolitos y reducir transitoriamente las calorías durante 48 horas (ensayo Refeeding Syndrome).",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Herramientas operativas del paquete ABCDEF y soporte nutricional en UCI",
                    "columnas": ["Dominio clínico", "Escala / Criterio", "Meta terapéutica en UCI"],
                    "filas": [
                        ["Dolor (A)", "BPS (3–12) / CPOT (0–8)", "BPS <6 y CPOT <3; analgesia multimodal primero"],
                        ["Sedación (C)", "RASS (+4 a -5)", "RASS 0 a -2; preferir propofol o dexmedetomidina (NO benzodiacepinas)"],
                        ["Delirium (D)", "CAM-ICU (c/turno si RASS >=-3)", "Medidas no farmacológicas; sin antipsicóticos rutinarios (MIND-USA)"],
                        ["Fuerza muscular (E)", "Escala MRC (0–60)", "MRC >=48; movilización temprana segura y control glucémico"],
                        ["Nutrición crítica", "NE <24–48 h; fosfato c/24 h", "Hipocalórica inicial (15–20 -> 25 kcal/kg/d), proteína ~1.2–1.3 g/kg/d"],
                    ],
                },
                "banderas_rojas": [
                    "Mantener infusiones continuas de midazolam o lorazepam con RASS -4/-5 cuando no existe indicación médica estricta de sedación profunda.",
                    "Prescribir haloperidol o quetiapina de rutina para 'tratar' delirium hipoactivo o prevenirlo en pacientes sin agitación peligrosa.",
                    "Suspender repetidamente la nutrición enteral por volúmenes residuales gástricos aislados de 200–350 mL sin vómito ni intolerancia clínica.",
                    "Alimentar a 100 % de requerimientos calóricos desde el día 1 en un paciente desnutrido grave sin tiamina previa ni monitoreo de fósforo sérico.",
                ],
                "perlas": [
                    "El paquete ABCDEF reduce mortalidad, días de ventilación y delirium de forma dosis-dependiente: cada letra omitida cuesta pronóstico.",
                    "Más del 60 % del delirium en UCI es hipoactivo y silencioso: si no aplicas CAM-ICU cada turno, lo pasarás por alto.",
                    "Los ensayos MIND-USA y AID-ICU enterraron el uso rutinario de antipsicóticos en delirium de UCI; el mejor fármaco es quitar sedantes, orientar y movilizar.",
                    "La albúmina y la prealbúmina no miden estado nutricional en UCI, sino magnitud de la respuesta inflamatoria sistémica.",
                    "En nutrición crítica menos es más durante los primeros 3 días: inicia enteral temprana hipocalórica, evita exceso proteico en LRA (EFFORT) y vigila fósforo y tiamina.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al cuarto tema de Medicina Crítica R3: sedación, analgesia, delirium y nutrición en el paciente grave. Veremos cómo las decisiones diarias de confort, movilización y metabolismo impactan tanto en la supervivencia como los propios vasopresores o el ventilador.",
                "puentes": [
                    "Comenzaremos desglosando el paquete ABCDEF y el principio de analgesia primero medido con las escalas BPS y CPOT.",
                    "Seguiremos con la sedación ligera dirigida a RASS 0 a -2, la sincronía SAT más SBT y el perfil de seguridad de propofol y dexmedetomidina.",
                    "Abordaremos luego el diagnóstico del delirium hipoactivo con CAM-ICU y por qué los ensayos MIND-USA y AID-ICU cambiaron el uso de antipsicóticos.",
                    "Continuaremos con la debilidad adquirida en UCI, el diagnóstico con escala MRC, los límites de la movilización temprana y el síndrome pos-UCI.",
                    "Revisaremos a continuación la nutrición enteral temprana, la prevención de la sobrealimentación y las lecciones del ensayo EFFORT Protein.",
                    "Terminaremos resolviendo cuándo usar nutrición parenteral, cómo manejar la intolerancia gástrica y cómo prevenir el síndrome de realimentación.",
                ],
                "cierre": "Cuidar el cerebro, el músculo y el metabolismo del paciente crítico es tan decisivo como reanimar el choque: mantenerlo despierto, sin dolor, bien nutrido y acompañado por su familia devuelve vidas con calidad y autonomía.",
            },
            "tarjetas": [
                card("¿Qué significan las seis letras del paquete ABCDEF (ICU Liberation) de la SCCM?", "A: dolor; B: despertar y respiración espontánea (SAT+SBT); C: elección de analgesia/sedación; D: delirium; E: movilización temprana; F: familia."),
                card("¿Qué puntuaciones indican dolor significativo en pacientes intubados no comunicativos según las escalas BPS y CPOT?", "BPS >=6 puntos (rango 3–12) o CPOT >=3 puntos (rango 0–8), evaluando facies, movimientos, tensión muscular y adaptación al ventilador."),
                card("¿Cuál es la meta estándar de sedación en la escala RASS para la mayoría de los pacientes en ventilación mecánica?", "Sedación ligera RASS 0 a -2 (despierto y tranquilo o despierta brevemente al llamado verbal con contacto visual), evitando sedación profunda rutinaria."),
                card("¿Qué cuadro clínico integra el síndrome de infusión de propofol (PRIS) en pacientes con infusiones prolongadas o altas (>4-5 mg/kg/h)?", "Acidosis láctica inexplicable, rabdomiólisis con CK elevada, hiperkalemia, hipertrigliceridemia, hepatomegalia y arritmias graves (patrón tipo Brugada) o falla cardiaca."),
                card("¿Qué criterios definen un resultado positivo en el algoritmo CAM-ICU (con RASS >=-3)?", "Inicio agudo/curso fluctuante + inatención (>2 errores en letras) + (nivel de conciencia alterado [RASS !=0] O pensamiento desorganizado)."),
                card("¿Qué demostraron los ensayos MIND-USA y AID-ICU sobre el uso de haloperidol o antipsicóticos atípicos en el delirium de UCI?", "No redujeron la duración del delirium, los días libres de ventilación ni la mortalidad frente a placebo; no deben usarse de rutina ni como profilaxis."),
                card("¿Cuál es el umbral clínico de la escala MRC (Medical Research Council) para diagnosticar debilidad adquirida en UCI (ICUAW)?", "Puntaje total <48 sobre 60 puntos evaluando 12 grupos musculares bilaterales (6 por hemicuerpo, cada uno de 0 a 5) en un paciente despierto y cooperador."),
                card("¿Cuál fue el aprendizaje clínico del ensayo TEAM (2022) sobre la intensidad de la movilización temprana en ventilación mecánica?", "Forzar movilización de máxima intensidad precoz no aumentó días vivos fuera del hospital y elevó eventos adversos frente al cuidado activo estándar seguro."),
                card("¿Por qué la albúmina y la prealbúmina séricas NO deben utilizarse para diagnosticar desnutrición ni monitorear eficacia nutricional en UCI?", "Porque son reactantes negativos de fase aguda cuyas concentraciones caen por inflamación y fuga capilar independientemente del estado nutricional real."),
                card("¿Qué hallazgo crítico arrojó el ensayo EFFORT Protein (2023) respecto a dosis altas de proteína (>=2.2 g/kg/día) en pacientes críticos?", "No mejoraron el egreso vivo y aumentaron la mortalidad en subgrupos con lesión renal aguda y puntajes SOFA altos, favoreciendo aportes moderados (~1.2–1.3 g/kg/d)."),
                card("¿Qué demostró el ensayo EPaNIC sobre el inicio temprano (<48 h) frente al tardío (>día 7) de nutrición parenteral complementaria en UCI?", "Diferir la NP complementaria hasta después del día 7 redujo infecciones nosocomiales, días de ventilación mecánica y estancia en UCI frente al inicio temprano."),
                card("¿Qué medida preventiva obligatoria debe administrarse antes de iniciar calorías en pacientes con alto riesgo de síndrome de realimentación?", "Tiamina 100–300 mg IV diaria (por >=3 días), inicio hipocalórico gradual y reposición proactiva de fósforo, potasio y magnesio con controles cada 12–24 h."),
            ],
            "preguntas": [
                preg(
                    "Una paciente de 69 años intubada en día 3 de UCI con RASS -1 permanece quieta en cama sin hablar, mira fijamente el techo y comete 5 errores en la prueba de letras SAVEAHAART; ayer estaba orientada. ¿Cuál es el diagnóstico correcto y la conducta inicial?",
                    [
                        "Sedación residual normal; aumentar propofol para asegurar descanso profundo",
                        "Delirium hipoactivo (CAM-ICU positivo); revisar desencadenantes reversibles, suspender fármacos deliriogénicos y aplicar medidas no farmacológicas del paquete ABCDEF",
                        "Depresión mayor intrahospitalaria; iniciar haloperidol 5 mg IV cada 6 horas de inmediato",
                        "Encefalopatía hipertensiva; iniciar infusión continua de midazolam",
                    ],
                    1,
                    "Cumple cambio agudo + inatención + RASS distinto de 0 (CAM-ICU positivo). Es delirium hipoactivo; el manejo es etiológico y no farmacológico, sin antipsicóticos rutinarios.",
                ),
                preg(
                    "Un paciente en ventilación mecánica recibe midazolam 6 mg/h y fentanilo 150 mcg/h con RASS -4 desde hace 72 horas sin indicación de sedación profunda. Según las guías PADIS y el ensayo ABC, ¿cuál es el cambio terapéutico más beneficioso?",
                    [
                        "Cambiar midazolam por lorazepam en infusión continua para evitar acumulación",
                        "Realizar prueba diaria de despertar espontáneo coordinada con respiración espontánea (SAT+SBT), rotar a analgo-sedación ligera sin benzodiacepinas (propofol o dexmedetomidina) con meta RASS 0 a -2",
                        "Añadir haloperidol profiláctico manteniendo el midazolam hasta el día de la extubación",
                        "Suspender por completo los analgésicos y dejar únicamente un hipnótico a dosis plena",
                    ],
                    1,
                    "Suspender benzodiacepinas, priorizar analgesia y coordinar SAT+SBT hacia RASS 0 a -2 disminuye mortalidad, delirium y días de ventilación mecánica.",
                ),
                preg(
                    "Durante la valoración de un paciente intubado de 55 años que no logra comunicarse verbalmente, enfermería nota taquicardia de 112 lpm y presión de 155/90 mmHg, pero la familia pregunta si tiene dolor. ¿Qué herramienta debes emplear conforme a las guías PADIS?",
                    [
                        "Asumir que los signos vitales son específicos de dolor y duplicar la infusión de propofol",
                        "Evaluar el dolor mediante escalas conductuales validadas (BPS o CPOT) y tratar primero el dolor con analgesia multimodal si puntúan >=6 o >=3 respectivamente",
                        "Esperar a que el paciente se extube para aplicar la escala visual análoga",
                        "Administrar un bloqueador neuromuscular para eliminar el gesto facial de dolor",
                    ],
                    1,
                    "Los signos vitales son inespecíficos; BPS y CPOT son las herramientas validadas de elección para detectar y titular analgesia en pacientes críticos no comunicativos.",
                ),
                preg(
                    "Un varón de 64 años con 12 días de estancia en UCI por choque séptico ya despierto (RASS 0) falla repetidamente en el destete ventilatorio. La exploración motora muestra debilidad flácida simétrica proximal y distal en las cuatro extremidades (MRC 34/60) con preservación de pares craneales y sensibilidad conservada. ¿Cuál es el diagnóstico más probable?",
                    [
                        "Síndrome de Guillain-Barré clásico posinfeccioso",
                        "Miopatía del paciente crítico (CIM / ICUAW)",
                        "Infarto agudo de tronco encefálico bilateral",
                        "Botulismo hospitalario por nutrición enteral",
                    ],
                    1,
                    "Debilidad simétrica de extremidades con MRC <48/60, afectación diafragmática (falla de destete), respeto de pares craneales y sensibilidad intacta caracteriza a la miopatía del paciente crítico (CIM).",
                ),
                preg(
                    "En un paciente crítico de 75 kg con nutrición enteral por sonda nasogástrica sin vómito, sin dolor ni distensión abdominal, enfermería aspira un volumen residual gástrico de 280 mL. ¿Cuál es la conducta recomendada por las guías ESPEN y ASPEN?",
                    [
                        "Suspender la nutrición enteral por 24 horas e iniciar nutrición parenteral total de inmediato",
                        "Continuar la nutrición enteral sin interrumpirla (no suspender por residuos aislados <500 mL en ausencia de intolerancia clínica)",
                        "Realizar endoscopia digestiva urgente para descartar obstrucción pilórica",
                        "Cambiar a dieta líquida oral con la sonda en su sitio",
                    ],
                    1,
                    "Los ensayos mostraron que interrumpir la NE por volúmenes residuales <500 mL sin signos clínicos de intolerancia solo provoca déficit calórico sin reducir aspiración.",
                ),
                preg(
                    "Un paciente de 59 años con choque séptico, lesión renal aguda KDIGO 3 sin diálisis y puntaje SOFA de 13 inicia nutrición enteral al día 2. El equipo discute prescribir 2.4 g/kg/día de proteínas para frenar el catabolismo. ¿Qué aporta la evidencia del ensayo EFFORT Protein (2023)?",
                    [
                        "Respalda 2.4 g/kg/día porque redujo la mortalidad en 25 % en pacientes con LRA",
                        "Advierte que dosis altas (>=2.2 g/kg/día) no mejoraron resultados globales y se asociaron a mayor mortalidad en pacientes con LRA y SOFA elevado; es preferible un aporte moderado (~1.2–1.3 g/kg/día)",
                        "Recomienda suspender completamente las proteínas hasta que la creatinina regrese a 1.0 mg/dL",
                        "Demostró que la proteína parenteral es obligatoria sobre la enteral en LRA",
                    ],
                    1,
                    "EFFORT Protein halló señal de daño (mayor mortalidad) con cargas proteicas >=2.2 g/kg/día en pacientes con lesión renal aguda y alta gravedad orgánica.",
                ),
                preg(
                    "Una mujer de 48 años con antecedente de alcoholismo crónico e ingesta casi nula durante 12 días ingresa a UCI y recibe nutrición enteral al 100 % de sus calorías desde las primeras 24 horas. Al día 3 presenta debilidad respiratoria súbita, confusión, fósforo sérico de 1.1 mg/dL, potasio de 2.8 mEq/L y magnesio de 1.1 mg/dL. ¿Qué síndrome ocurrió y qué tratamiento requiere?",
                    [
                        "Síndrome de realimentación; administrar tiamina IV inmediata, reponer fósforo/potasio/magnesio y reducir transitoriamente el aporte calórico durante 48 horas",
                        "Síndrome de lisis tumoral espontáneo; iniciar alopurinol y rasburicasa",
                        "Cetoacidosis alcohólica pura; aumentar la infusión de dextrosa al 50 % sin electrolitos",
                        "Intoxicación por nutrición enteral; suspender definitivamente el soporte y dejar en ayuno 7 días",
                    ],
                    0,
                    "La caída brusca de fósforo, potasio y magnesio con compromiso respiratorio y neurológico tras realimentar a una paciente de riesgo define síndrome de realimentación; exige tiamina IV, reposición y restricción calórica temporal.",
                ),
                preg(
                    "Un paciente previamente sano y bien nutrido ingresa a UCI por peritonitis con intestino abierto e íleo paralítico completo que impide usar la vía enteral. Al día 2 el residente propone iniciar nutrición parenteral total inmediata. Conforme al ensayo EPaNIC y las guías actuales, ¿cuál es el enfoque más seguro?",
                    [
                        "Iniciar NP total al 100 % desde el día 2 para evitar cualquier déficit calórico",
                        "En pacientes previamente bien nutridos sin alto riesgo nutricional basal, diferir la NP hasta después de los días 5–7 reduce infecciones y estancia en UCI mientras se reevalúa diariamente la vía enteral",
                        "Administrar únicamente soluciones glucosadas al 5 % durante tres semanas",
                        "Iniciar nutrición enteral forzada a 100 mL/h pese al íleo y abdomen abierto",
                    ],
                    1,
                    "EPaNIC demostró que la NP temprana en pacientes sin desnutrición basal previa incrementó infecciones nosocomiales y prolongó la ventilación mecánica.",
                ),
            ],
            "caso": {
                "titulo": "Rescatando el paquete ABCDEF y la nutrición en UCI",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante el pase de visita R3 evalúas a un hombre de 67 años en día 4 de ventilación mecánica por neumonía grave ya controlada (FiO2 0.35, PEEP 6, sin vasopresores). Recibe midazolam 5 mg/h y fentanilo 100 mcg/h con RASS -4, no se ha intentado SAT ni SBT y permanece inmóvil. ¿Cuál es tu intervención prioritaria del paquete ABCDEF?",
                        "opciones": [
                            {"t": "Suspender midazolam, realizar prueba coordinada de despertar y respiración espontánea (SAT+SBT), evaluar dolor con CPOT y fijar meta de sedación ligera RASS 0 a -2", "ok": True, "ir": "n2", "fb": "Ejecución ideal de las letras A, B y C: eliminas la benzodiacepina deliriogénica y activas la liberación del ventilador."},
                            {"t": "Mantener midazolam 48 horas más para evitar que el paciente sienta ansiedad por el tubo", "ok": False, "ir": "n1", "fb": "La sedación profunda innecesaria con benzodiacepinas duplica el riesgo de delirium, ICUAW y mortalidad."},
                            {"t": "Añadir haloperidol 5 mg IV cada 8 horas antes de bajar el midazolam para prevenir delirium", "ok": False, "ir": "n1", "fb": "Los antipsicóticos no previenen el delirium (MIND-USA) y prolongan el QTc sin beneficio clínico."},
                        ],
                    },
                    "n2": {
                        "texto": "Seis horas después el paciente despierta a RASS +1 con CPOT de 2 (sin dolor significativo), pero comete 6 errores en la prueba de letras SAVEAHAART y responde de forma incoherente (CAM-ICU positivo), sin agitación violenta ni intento de retirarse dispositivos. ¿Cómo manejas este cuadro?",
                        "opciones": [
                            {"t": "Reiniciar midazolam en infusión para sedarlo a RASS -3 hasta que pase la confusión", "ok": False, "ir": "n2", "fb": "Error: las benzodiacepinas perpetúan y agravan el delirium en UCI."},
                            {"t": "Prescribir haloperidol y olanzapina fijos cada 8 horas como tratamiento curativo del delirium", "ok": False, "ir": "n2", "fb": "AID-ICU y MIND-USA demostraron que los antipsicóticos no acortan el delirium; solo se usan brevemente ante agitación peligrosa."},
                            {"t": "Implementar medidas no farmacológicas (reorientación, lentes/audífonos, presencia familiar, higiene de sueño, movilización segura) y descartar causas reversibles (hipoxia, retención urinaria, electrolitos)", "ok": True, "ir": "n3", "fb": "Abordaje óptimo basado en PADIS para delirium sin agitación peligrosa."},
                        ],
                    },
                    "n3": {
                        "texto": "Al revisar el plan nutricional notas que lleva 4 días casi en ayuno porque enfermería suspendió la nutrición enteral ante un residuo gástrico de 240 mL sin vómito ni distensión; además tiene antecedente de desnutrición crónica (IMC 17.5) y fósforo basal de 2.4 mg/dL. ¿Cómo reinicias la alimentación de forma segura?",
                        "opciones": [
                            {"t": "Iniciar nutrición enteral a 100 % de las calorías (30 kcal/kg/d) y 2.5 g/kg/d de proteínas hoy mismo sin esperar laboratorios", "ok": False, "ir": "n3", "fb": "Alto riesgo de desencadenar un síndrome de realimentación letal con hipofosfatemia severa y encefalopatía de Wernicke."},
                            {"t": "Administrar tiamina IV (100–300 mg/día), reiniciar NE hipocalórica gradual (~10–15 kcal/kg/d) sin suspender por residuos <500 mL asintomáticos y monitorizar fósforo, K+ y Mg2+ cada 12–24 h", "ok": True, "ir": "fin", "fb": "Conducta impecable: reactivas la nutrición enteral temprana y proteges al paciente del síndrome de realimentación."},
                            {"t": "Dejarlo en ayuno otros 5 días e iniciar nutrición parenteral total con dextrosa concentrada sin tiamina", "ok": False, "ir": "n3", "fb": "Evitar la vía enteral funcionante aumenta infecciones y la dextrosa concentrada sin tiamina precipita Wernicke y realimentación."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Excelente integración del cuidado crítico moderno. Liberaste al paciente de la sedación profunda, abordaste el delirium sin fármacos inútiles y restauraste una nutrición enteral segura libre de realimentación.",
                    },
                },
            },
            "guias": [
                {"nombre": "SCCM — Clinical Practice Guidelines for Prevention and Management of Pain, Agitation/Sedation, Delirium, Immobility, and Sleep Disruption (PADIS, Devlin JW et al., Crit Care Med)", "anio": 2018, "url": "https://journals.lww.com/ccmjournal/fulltext/2018/09000/clinical_practice_guidelines_for_the_prevention.29.aspx"},
                {"nombre": "ESPEN — Practical and Partially Revised Guideline: Clinical Nutrition in the Intensive Care Unit (Singer P et al., Clin Nutr)", "anio": 2023, "url": "https://www.clinicalnutritionjournal.com/article/S0261-5614(23)00230-3/fulltext"},
                {"nombre": "ASPEN/SCCM — Guidelines for the Provision of Nutrition Support Therapy in the Adult Critically Ill Patient (Compher C et al., JPEN)", "anio": 2022, "url": "https://aspenjournals.onlinelibrary.wiley.com/doi/10.1002/jpen.2267"},
                {"nombre": "NEJM — MIND-USA Trial: Haloperidol and Ziprasidone for Treatment of Delirium in Critical Illness (Girard TD et al.)", "anio": 2018, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa1808217"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # =====================================================================
        # TEMA 5: Reanimación cardiopulmonar avanzada y cuidados posparo
        # =====================================================================
        {
            "esquema": 1,
            "slug": "mi-r3-b1-rcp-avanzada-posparo",
            "numero": 5,
            "anio": "R3",
            "bloque": 1,
            "titulo": "Reanimación cardiopulmonar avanzada y cuidados posparo",
            "subtitulo": "Causas reversibles (Hs y Ts), control dirigido de temperatura, manejo hemodinámico y pronóstico neurológico",
            "minutos": 20,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmos ACLS de alta calidad, Hs y Ts, estabilización pos-RCE (oxigenación, CO2, PAM, angiografía), prevención de fiebre (TTM2) y neuropronosticación multimodal >=72 h",
            "preguntaInicial": "Un hombre de 60 años sufre paro cardiaco intrahospitalario en fibrilación ventricular, logrando retorno a la circulación espontánea (RCE) a los 14 minutos en estado comatoso sin elevación del ST en el ECG posparo: ¿cómo garantizas la calidad de ACLS, defines la indicación de coronariografía y control térmico (TTM2), y evitas errores irreversibles al emitir pronóstico neurológico?",
            "resumen": {
                "intro": "El retorno a la circulación espontánea es apenas el comienzo de la fase más delicada del paro cardiaco: la mayoría de los pacientes hospitalizados que logran RCE fallecen posteriormente por lesión cerebral anóxica o falla hemodinámica del síndrome posparo. Como residente R3 líder de código azul y medicina crítica, debes dominar la ejecución de una RCP de alta calidad, la resolución sistemática de causas reversibles, la estabilización posparo guiada por evidencia actual (TTM2, TAME, BOX, TOMAHAWK) y la neuropronosticación multimodal ética.",
                "secciones": [
                    {
                        "titulo": "RCP de alta calidad, algoritmos ACLS y monitoreo fisiológico del paro",
                        "rotulos": [
                            "Métricas de RCP de calidad",
                            "Ritmos desfibrilables (FV/TVsp)",
                            "No desfibrilables (AESP/asistolia)",
                            "Capnografía y fármacos ACLS",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-rcp-posparo",
                            "Secuencia integral de ACLS de alta calidad, causas reversibles, cuidados posparo y neuropronosticación multimodal.",
                        ),
                        "puntos": [
                            "El determinante más poderoso de supervivencia en el paro cardiaco es la RCP de alta calidad con pausas mínimas: compresiones torácicas a 100–120/min con profundidad de 5–6 cm, retroceso torácico completo, fracción de compresión torácica (CCF) >80 %, cambio de compresor cada 2 minutos y ventilaciones controladas (10/min con vía aérea avanzada) evitando hiperventilación que eleva la presión intratorácica y desploma la presión de perfusión coronaria.",
                            "En ritmos desfibrilables (fibrilación ventricular y taquicardia ventricular sin pulso), la desfibrilación bifásica inmediata (120–200 J según fabricante) con reanudación instantánea de compresiones prima sobre cualquier fármaco. La epinefrina (1 mg IV/IO cada 3–5 min) se administra tras la segunda descarga fallida, mientras que amiodarona (300 mg IV primera dosis, 150 mg segunda) o lidocaína (1–1.5 mg/kg) se reservan para FV/TVsp refractaria tras la tercera descarga (equivalentes en supervivencia en el ensayo ALPS).",
                            "En ritmos no desfibrilables (actividad eléctrica sin pulso y asistolia) la desfibrilación está contraindicada: la administración temprana de epinefrina 1 mg IV/IO tan pronto se obtenga acceso vascular mejora la tasa de RCE (ensayo PARAMEDIC2, aunque sin incremento significativo de buen desenlace neurológico en paro extrahospitalario prolongado). El calcio y el bicarbonato de sodio NO se administran de rutina, solo ante hiperkalemia, hipocalcemia, intoxicación por bloqueadores de calcio o acidosis por tricíclicos.",
                            "La capnografía cuantitativa de onda (ETCO2) constituye el monitor fisiológico ideal durante ACLS: confirma la posición endotraqueal, evalúa la calidad de las compresiones (un ETCO2 <10 mmHg tras 20 minutos sugiere perfusión insuficiente y obliga a optimizar técnica) y detecta el RCE mediante un ascenso abrupto y sostenido (>=35–40 mmHg) antes de palpar pulso.",
                        ],
                    },
                    {
                        "titulo": "Causas reversibles (Hs y Ts), ultrasonido intraparo y papel de eCPR",
                        "rotulos": [
                            "Las 5 Hs críticas",
                            "Las 5 Ts críticas",
                            "POCUS sin pausas >10 s",
                            "Selección para eCPR",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-rcp-posparo",
                            "Flujo visual de reanimación avanzada, identificación de Hs y Ts, estabilización pos-RCE y evaluación neurológica.",
                        ),
                        "puntos": [
                            "Toda reanimación —especialmente en AESP— exige interrogar sistemáticamente las cinco Hs: Hipovolemia (sangrado, sepsis: bolos o transfusión), Hipoxia (asegurar oxigenación y tubo permeable), Hidrogeniones/acidosis grave (corregir causa y ventilación), Hipo o Hiperkalemia (gluconato de calcio 10 % + insulina/dextrosa + bicarbonato si hiperkalemia, o reposición rápida de K+/Mg2+ en hipokalemia/torsades) e Hipotermia (recalentamiento activo antes de declarar fallecimiento).",
                            "Las cinco Ts representan emergencias mecánicas o vasculares con intervenciones específicas: Neumotórax a Tensión (descompresión con aguja/toracostomía digital), Taponamiento cardiaco (pericardiocentesis inmediata), Toxinas (antídotos específicos: naloxona, emulsión lipídica 20 % en anestésicos locales, bicarbonato en tricíclicos), Trombosis coronaria (IAMCEST/oclusión aguda) y Trombosis pulmonar (TEP masiva: trombólisis sistémica intraparo manteniendo RCP al menos 60–90 minutos si se administra).",
                            "La ecografía focalizada intraparo puede identificar taponamiento, dilatación masiva del ventrículo derecho (TEP), ausencia de deslizamiento pleural o actividad cardiaca organizada ('pseudo-AESP'), pero existe un peligro documentado: prolongar las pausas de compresión. El transductor debe posicionarse en ventana subxifoidea durante los últimos segundos del ciclo para capturar un clip de 4–5 segundos estrictamente dentro de la pausa de chequeo de ritmo (<10 segundos).",
                            "En paros refractarios seleccionados (paro presenciado, RCP inmediata, ritmo inicial desfibrilable o causa reversible como intoxicación/hipotermia y tiempo estimado a canulación <60 minutos), la RCP extracorpórea con VA-ECMO (eCPR) mostró beneficio en centros expertos de alto volumen (ensayo ARREST), aunque resultados neutros en sistemas menos consolidados (INCEPTION), subrayando que requiere protocolos estrictos y logística entrenada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 54 años con enfermedad renal crónica estadio 5 en hemodiálisis entra súbitamente en AESP con complejos QRS muy anchos y ondas T picudas previas. Además de RCP de alta calidad y epinefrina temprana, ¿qué dos fármacos dirigidos debes administrar de inmediato?",
                            "respuesta": "Ante sospecha alta de hiperkalemia grave (una de las Hs), administra gluconato de calcio 10 % (o cloruro de calcio 10 % por vía central) para estabilizar la membrana miocárdica e insulina regular con dextrosa más bicarbonato de sodio IV para desplazar el potasio al espacio intracelular, preparando diálisis urgente tras lograr RCE.",
                        },
                    },
                    {
                        "titulo": "Síndrome posparo: estabilización ventilatoria y hemodinámica (TAME y BOX)",
                        "rotulos": [
                            "Fisiopatología posparo",
                            "Oxigenación sin hiperoxia",
                            "Normocapnia (ensayo TAME)",
                            "Meta de PAM (ensayo BOX)",
                        ],
                        "puntos": [
                            "El síndrome posparo cardiaco comprende cuatro componentes que determinan el pronóstico tras el RCE: lesión cerebral anóxica-isquémica, disfunción miocárdica posparo (aturdimiento transitorio que suele mejorar en 48–72 horas), respuesta sistémica por isquemia-reperfusión similar al choque séptico y persistencia de la patología precipitante. La atención intensiva protocolizada en las primeras 72 horas busca bloquear la lesión secundaria cerebral.",
                            "Una vez obtenido el RCE y confirmada una señal fiable de oximetría o gasometría arterial, desciende inmediatamente la FiO2 desde 1.0 para mantener SpO2 entre 92 y 98 % (PaO2 75–100 mmHg). Tanto la hipoxemia como la hiperoxia severa (PaO2 >300 mmHg) amplifican el estrés oxidativo mitocondrial y agravan el daño neuronal por reperfusión.",
                            "La hipocapnia (PaCO2 <35 mmHg) induce vasoconstricción cerebral intensa que empeora la isquemia anóxica; por otro lado, el ensayo TAME (2023) evaluó si inducir hipercapnia leve (50–55 mmHg) mejoraba el pronóstico neurológico frente a normocapnia (35–45 mmHg) y no encontró diferencia en desenlace funcional a 6 meses. Por ello, la meta universal es normocapnia estricta (PaCO2 35–45 mmHg) bajo ventilación protectora.",
                            "En el plano hemodinámico debe evitarse la hipotensión (PAS <90 o PAM <65 mmHg) porque la autorregulación cerebral está desplazada o perdida tras el paro. El ensayo BOX (2022) comparó una meta de PAM de 77 mmHg frente a 63 mmHg en paro extrahospitalario comatoso sin hallar diferencias en muerte ni discapacidad grave; así, se recomienda mantener PAM >=65 mmHg con norepinefrina e individualizar al alza si hay hipertensión crónica o hipoperfusión.",
                        ],
                    },
                    {
                        "titulo": "Coronariografía pos-RCE (COACT/TOMAHAWK) y control de crisis epilépticas",
                        "rotulos": [
                            "ECG de 12 derivaciones pos-RCE",
                            "IAMCEST: cateterismo emergente",
                            "Sin elevación ST: COACT/TOMAHAWK",
                            "Crisis y mioclonías posanóxicas",
                        ],
                        "figura": fig_svg(
                            "mi-r3-b1-svg-rcp-posparo",
                            "Algoritmo pos-RCE: estratificación coronaria urgente vs diferida, control térmico TTM2 y vigilancia neurológica.",
                        ),
                        "puntos": [
                            "Todo paciente que logra RCE requiere un electrocardiograma de 12 derivaciones de inmediato (repitiéndolo si inicialmente hay artefactos por reperfusión) para descartar oclusión coronaria aguda. Si el ECG muestra elevación del segmento ST o equivalente claro de IAMCEST, la angiografía coronaria emergente con intervención percutánea es obligatoria independientemente del estado comatoso del paciente.",
                            "Cuando el ECG posparo NO muestra elevación del segmento ST, dos ensayos aleatorizados —COACT (ritmos desfibrilables) y TOMAHAWK (todos los ritmos)— demostraron que la coronariografía inmediata rutinaria no mejora la supervivencia frente a una estrategia diferida o selectiva, y puede retrasar el diagnóstico de causas no cardiacas (TEP, hemorragia subaracnoidea). La angiografía inmediata en no-IAMCEST se reserva solo para inestabilidad hemodinámica, choque cardiogénico o tormenta eléctrica recurrente.",
                            "Las crisis epilépticas clínicas o electrográficas (estado epiléptico no convulsivo) ocurren en 10–30 % de los sobrevivientes comatosos y elevan el metabolismo cerebral. No se recomienda profilaxis anticonvulsiva rutinaria; ante crisis confirmadas clínica o electroencefalográficamente se trata con levetiracetam o valproato de sodio como primera línea, reservando sedantes adicionales si persiste actividad ictal.",
                            "Es fundamental distinguir las mioclonías aisladas de buen pronóstico (como el síndrome de Lance-Adams tardío, de aparición >48 horas en paciente con EEG reactivo) del estado mioclónico posanóxico precoz (mioclonías generalizadas continuas >30 minutos en las primeras 72 horas asociadas a EEG maligno), aunque el mioclono nunca debe emplearse de forma aislada para limitar el soporte vital.",
                        ],
                    },
                    {
                        "titulo": "Control dirigido de temperatura: evolución hacia TTM2 y prevención de fiebre",
                        "rotulos": [
                            "De HACA/TTM1 al ensayo TTM2",
                            "Prevención activa <=37.5 °C",
                            "Ritmos no desfibrilables (HYPERION)",
                            "Manejo de escalofrío y riesgos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-rcp-posparo",
                            "Evidencia contemporánea del control térmico posparo (TTM2) y criterios multimodales de neuropronosticación.",
                        ),
                        "puntos": [
                            "Tras los estudios históricos de hipotermia terapéutica (32–34 °C) y el ensayo TTM1 (33 °C vs 36 °C sin diferencia), el ensayo TTM2 (Dankiewicz 2021, 1,900 pacientes) comparó hipotermia dirigida a 33 °C frente a normotermia dirigida con tratamiento temprano de la fiebre (>=37.8 °C) y demostró resultados idénticos en mortalidad (50 % vs 48 %) y desenlace funcional a 6 meses, pero mayor incidencia de arritmias hemodinámicamente relevantes en el grupo de 33 °C.",
                            "Con base en TTM2, las actualizaciones conjuntas ERC-ESICM (2022) y AHA (2023/2024) recomiendan la monitorización continua de temperatura central (esofágica, vesical o intravascular) y la prevención activa y estricta de la fiebre (manteniendo temperatura <=37.5 °C durante al menos 72 horas pos-RCE) en todos los pacientes que permanecen comatosos tras el paro, independientemente del lugar o ritmo inicial.",
                            "Aunque el ensayo HYPERION (2019) había sugerido mejor desenlace neurológico a 90 días con 33 °C frente a 37 °C en paros con ritmo no desfibrilable, el metanálisis conjunto incluyendo TTM2 no confirmó superioridad definitiva de 33 °C sobre la prevención estricta de fiebre; en centros que opten por hipotermia leve (33–36 °C) debe garantizarse recalentamiento lento (0.25–0.5 °C/h) para evitar hiperkalemia y vasodilatación de rebote.",
                            "Tanto la fiebre como el escalofrío disparan el consumo cerebral de oxígeno y la presión intracraneal. El escalofrío se controla de forma escalonada (escala BSAS): contracalentamiento cutáneo, acetaminofén, sulfato de magnesio IV, buspirona, dexmedetomidina o meperidina, reservando bolos cortos de bloqueador neuromuscular solo si persiste. Si se induce hipotermia, vigila bradicardia, hipokalemia por redistribución, coagulopatía e hiperglucemia.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 63 años permanece comatosa a las 8 horas de RCE tras paro intrahospitalario por FV; desarrolla temperatura esofágica de 38.4 °C y escalofrío intenso. Según TTM2 y ERC-ESICM 2022, ¿cuál es la meta térmica prioritaria y qué medidas tomas?",
                            "respuesta": "La fiebre agrava drásticamente la lesión neuronal posanóxica. La meta obligatoria es prevención activa de fiebre <=37.5 °C durante >=72 horas mediante dispositivo de control térmico con retroalimentación (o medidas físicas + antipiréticos) y control escalonado del escalofrío (magnesio, dexmedetomidina/analgesia y BNM breve solo si es refractario), sin obligación de enfriar a 33 °C.",
                        },
                    },
                    {
                        "titulo": "Neuropronosticación multimodal (>=72 h) y toma de decisiones éticas",
                        "rotulos": [
                            "Regla de oro >=72 h sin confusores",
                            "Predictores ERC/ESICM (1–3)",
                            "Predictores ERC/ESICM (4–6)",
                            "Comunicación y donación de órganos",
                        ],
                        "puntos": [
                            "El error ético y clínico más grave en cuidados posparo es la 'profecía autocumplida': retirar soporte vital prematuramente antes de que el cerebro aturdido y los fármacos sedantes aclaren. La regla inviolable de las guías ERC-ESICM y AHA es esperar al menos 72 horas tras el RCE (y el retorno a normotermia), excluyendo estrictamente confusores como sedantes residuales, opioides, bloqueadores neuromusculares, hipotermia, hipotensión o alteraciones metabólicas severas.",
                            "La neuropronosticación debe ser siempre MULTIMODAL: nunca se declara mal pronóstico con un solo dato. El algoritmo ERC-ESICM exige al menos DOS de seis predictores concordantes en un paciente que permanece con respuesta motora ausente o extensora (M <=3) a >=72 horas: (1) ausencia bilateral de reflejos pupilares (idealmente por pupilometría cuantitativa) y corneales a >=72 h; (2) ausencia bilateral de onda cortical N20 en potenciales evocados somatosensoriales (PESS) a >=24–72 h; y (3) patrón EEG altamente maligno (supresión o brote-supresión sin descargas) tras >24 h sin sedación.",
                            "Los otros tres predictores concordantes de mal pronóstico neurológico son: (4) enolasa neuronal específica (NSE) >60 µg/L a las 48 y/o 72 horas con tendencia ascendente (descartando hemólisis o tumor neuroendocrino); (5) estado mioclónico precoz (<=72 h); y (6) lesión anóxica extensa y difusa en TC cerebral (pérdida de diferenciación sustancia gris-blanca, relación GWR reducida) o restricción difusa en RM cerebral (DWI) a los 2–5 días.",
                            "Cuando menos de dos predictores resultan positivos el pronóstico permanece indeterminado, obligando a prolongar la observación clínica y reevaluar con serenidad. Si se confirma mal pronóstico multimodal concordante o muerte encefálica, el internista conduce conversaciones empáticas y claras con la familia para alinear objetivos de cuidado y, en caso de adecuación terapéutica o muerte encefálica, activar oportunamente la coordinación de donación de órganos y tejidos conforme a la legislación vigente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Metas de cuidados posparo y criterios multimodales de neuropronóstico",
                    "columnas": ["Fase / Dominio", "Meta o criterio basado en evidencia", "Referencia / Ensayo clave"],
                    "filas": [
                        ["Oxigenación y CO2", "SpO2 92–98 % (sin hiperoxia); PaCO2 35–45 mmHg", "ERC-ESICM / Ensayo TAME (2023)"],
                        ["Hemodinamia", "PAM >=65 mmHg (sin beneficio rutinario de PAM 77)", "Ensayo BOX (NEJM 2022)"],
                        ["Coronariografía", "Inmediata en IAMCEST; diferida en no-IAMCEST estable", "COACT (2019) y TOMAHAWK (2021)"],
                        ["Control térmico", "Prevención activa de fiebre <=37.5 °C por >=72 h", "TTM2 (NEJM 2021) / ERC-ESICM 2022"],
                        ["Neuropronóstico", "Esperar >=72 h sin sedantes; exigir >=2 de 6 criterios", "ERC-ESICM 2021 (pupilas/PESS/EEG/NSE/TC-RM/mioclono)"],
                    ],
                },
                "banderas_rojas": [
                    "Interrumpir compresiones torácicas por más de 10 segundos para realizar ultrasonido intraparo, intubación o verificación repetida de pulso.",
                    "Retirar el soporte vital antes de las 72 horas pos-RCE o bajo efecto residual de sedantes/bloqueadores neuromusculares basándose en un único predictor.",
                    "Permitir fiebre (>37.7 °C), hiperoxia prolongada (FiO2 1.0 innecesaria) o hiperventilación hipocápnica (PaCO2 <30 mmHg) en las primeras 48 horas posparo.",
                    "Llevar de forma rutinaria a coronariografía inmediata a un paciente comatoso sin elevación del ST ni inestabilidad eléctrica/hemodinámica antes de descartar causas no cardiacas.",
                ],
                "perlas": [
                    "En FV/TVsp la desfibrilación precoz y compresiones ininterrumpidas salvan vidas; en AESP/asistolia la epinefrina temprana y resolver Hs y Ts marcan la diferencia.",
                    "Un aumento súbito del ETCO2 (>=35–40 mmHg) durante la RCP suele ser el primer indicador fisiológico de retorno a la circulación espontánea.",
                    "COACT y TOMAHAWK confirmaron que solo el IAMCEST (o el no-IAMCEST con choque/tormenta eléctrica) requiere coronariografía emergente inmediata posparo.",
                    "Tras TTM2, evitar rigurosamente la fiebre (<=37.5 °C durante >=72 h) sustituyó la obligación universal de enfriar a 33 °C con menos arritmias.",
                    "Nunca pronostiques en solitario ni antes de 72 horas sin sedantes: el algoritmo ERC-ESICM exige al menos dos de seis predictores concordantes.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el primer bloque de Medicina Interna R3 con reanimación cardiopulmonar avanzada y cuidados posparo. Hoy integraremos el liderazgo de código azul con la medicina crítica pos-RCE más actualizada para maximizar la recuperación neurológica intacta.",
                "puentes": [
                    "Empezaremos afinando las métricas de RCP de alta calidad, la secuencia de fármacos en ritmos desfibrilables y no desfibrilables, y el uso de capnografía.",
                    "Revisaremos luego la búsqueda sistemática de las Hs y Ts, el uso seguro del ultrasonido intraparo sin pausas y los criterios de eCPR.",
                    "Pasaremos al síndrome posparo y sus metas respiratorias y hemodinámicas a la luz de los ensayos TAME y BOX.",
                    "A continuación definiremos qué pacientes requieren coronariografía emergente tras el RCE según COACT y TOMAHAWK, y cómo tratar las crisis epilépticas.",
                    "Analizaremos la evolución del control térmico desde la hipotermia clásica hasta TTM2 y la prevención activa de la fiebre.",
                    "Concluiremos con la neuropronosticación multimodal después de 72 horas para evitar profecías autocumplidas y acompañar éticamente a la familia.",
                ],
                "cierre": "La excelencia en paro cardiaco se mide por pacientes que regresan a casa con su cerebro íntegro: lidera compresiones impecables, resuelve la causa reversible, blinda al encéfalo contra la fiebre y la hipoperfusión, y emite siempre pronósticos multimodales con rigor y humanidad.",
            },
            "tarjetas": [
                card("¿Cuáles son las métricas cuantitativas de una RCP de alta calidad según las guías AHA ACLS?", "Frecuencia 100–120/min, profundidad 5–6 cm, retroceso torácico completo, fracción de compresión >80 %, cambio c/2 min y 10 ventilaciones/min con vía aérea avanzada."),
                card("¿En qué momento del algoritmo ACLS se administra epinefrina en FV/TVsp frente a AESP/asistolia?", "En AESP/asistolia tan pronto se obtenga acceso IV/IO; en FV/TVsp después de la segunda descarga fallida (1 mg cada 3–5 min)."),
                card("¿Qué mostró el ensayo ALPS al comparar amiodarona frente a lidocaína en FV/TVsp refractaria a descargas?", "Ambos antiarrítmicos lograron supervivencia y desenlace neurológico similares (aunque sin superioridad global sobre placebo en paro no presenciado), siendo opciones equivalentes tras la 3a descarga."),
                card("¿Qué valor de ETCO2 en capnografía de onda durante RCP indica compresiones inadecuadas o muy baja probabilidad de RCE, y qué sugiere RCE inmediato?", "ETCO2 <10 mmHg tras 20 min de RCP indica perfusión crítica/técnica deficiente; un salto abrupto sostenido a >=35–40 mmHg suele anunciar RCE."),
                card("¿Cuánto tiempo mínimo se recomienda continuar la RCP si se administra trombólisis sistémica intraparo por sospecha de TEP masiva?", "Al menos 60 a 90 minutos tras la administración del trombolítico para dar oportunidad a la lisis del coágulo y al retorno de la circulación."),
                card("¿Cuál es la regla estricta de seguridad al utilizar ultrasonido focalizado (POCUS) durante un paro cardiaco?", "Colocar la sonda al final del ciclo y adquirir la imagen estrictamente dentro de la pausa programada de chequeo de ritmo, sin exceder jamás 10 segundos sin compresiones."),
                card("¿Qué metas de PaCO2 y PAM en cuidados posparo establecieron respectivamente los ensayos TAME (2023) y BOX (2022)?", "TAME respaldó normocapnia (PaCO2 35–45 mmHg sin beneficio de hipercapnia leve); BOX respaldó PAM >=65 mmHg sin beneficio rutinario de elevarla a 77 mmHg."),
                card("¿Qué demostraron los ensayos COACT y TOMAHAWK respecto a la coronariografía inmediata tras RCE sin elevación del segmento ST?", "No mejoró la supervivencia frente a la estrategia diferida/selectiva; la angiografía inmediata en no-IAMCEST se reserva para choque cardiogénico o inestabilidad eléctrica recurrente."),
                card("¿Qué hallazgo principal del ensayo TTM2 (2021) transformó las recomendaciones actuales de control térmico posparo?", "La hipotermia a 33 °C no redujo mortalidad ni discapacidad frente a normotermia con prevención temprana de fiebre, pero causó más arritmias hemodinámicamente relevantes."),
                card("¿Cuál es la meta térmica actual recomendada por ERC-ESICM (2022) y AHA en pacientes comatosos posparo?", "Monitorización continua de temperatura central con prevención activa y estricta de la fiebre (<=37.5 °C) durante al menos 72 horas pos-RCE."),
                card("¿Cuáles son los seis predictores multimodales de mal pronóstico neurológico del algoritmo ERC-ESICM (requiriendo >=2 concordantes a >=72 h sin sedantes)?", "Ausencia bilateral pupilar/corneal >=72 h, onda N20 ausente en PESS, EEG altamente maligno >24 h, NSE >60 µg/L a 48–72 h, estado mioclónico <=72 h y lesión anóxica difusa en TC/RM."),
                card("¿Qué diferencia al síndrome de Lance-Adams del estado mioclónico posanóxico precoz en pacientes posparo?", "Lance-Adams aparece tardíamente (>48 h), es mioclono de acción/intención con EEG reactivo preservado y conlleva buen pronóstico funcional, a diferencia del estado mioclónico precoz maligno."),
            ],
            "preguntas": [
                preg(
                    "Un paciente hospitalizado cae en fibrilación ventricular presenciada; recibe 2 descargas bifásicas de 200 J y 1 mg de epinefrina, pero al tercer chequeo de ritmo persiste en FV. ¿Cuál es la secuencia inmediata correcta tras administrar la tercera descarga?",
                    [
                        "Verificar el pulso durante 20 segundos antes de tocar el tórax y administrar 2 g de sulfato de magnesio",
                        "Reanudar compresiones inmediatamente por 2 minutos y administrar amiodarona 300 mg IV (o lidocaína 1–1.5 mg/kg IV)",
                        "Cambiar al algoritmo de asistolia y suspender descargas adicionales",
                        "Administrar 100 mEq de bicarbonato de sodio de rutina y suspender la epinefrina",
                    ],
                    1,
                    "Tras cada descarga se reanudan compresiones sin demora y, ante FV/TVsp refractaria a la tercera descarga, se administra amiodarona 300 mg o lidocaína 1–1.5 mg/kg.",
                ),
                preg(
                    "Durante una reanimación por AESP con paciente intubado, el ETCO2 se mantiene en 18 mmHg y súbitamente salta a 44 mmHg a mitad del ciclo de compresiones. ¿Cuál es la interpretación fisiológica más probable?",
                    [
                        "Desplazamiento accidental del tubo endotraqueal hacia el esófago",
                        "Probable retorno a la circulación espontánea (RCE) por incremento abrupto del flujo sanguíneo pulmonar",
                        "Desarrollo súbito de neumotórax a tensión bilateral",
                        "Hiperventilación excesiva por el operador de la bolsa-válvula-mascarilla",
                    ],
                    1,
                    "Un aumento brusco y sostenido del ETCO2 (>=35–40 mmHg) refleja la súbita llegada de sangre venosa rica en CO2 a los pulmones por recuperación del gasto cardiaco (RCE).",
                ),
                preg(
                    "Un varón de 64 años logra RCE a los 12 minutos tras paro extrahospitalario en FV, permanece comatoso (Glasgow 5), mantiene PAM de 72 mmHg con norepinefrina baja y su ECG de 12 derivaciones posparo muestra únicamente bloqueo de rama derecha antiguo sin elevación del ST ni inestabilidad eléctrica. Según COACT y TOMAHAWK, ¿cuál es la conducta coronaria apropiada?",
                    [
                        "Traslado inmediato obligatorio a sala de hemodinamia antes de estabilizarlo en UCI",
                        "Estabilización integral en UCI con evaluación etiológica completa y coronariografía diferida/selectiva en lugar de inmediata rutinaria",
                        "Trombólisis sistémica empírica en urgencias por si hubiera oclusión oculta",
                        "Descartar definitivamente enfermedad coronaria y no realizar ecocardiograma",
                    ],
                    1,
                    "Sin elevación del ST ni choque/tormenta eléctrica, COACT y TOMAHAWK mostraron ausencia de beneficio con coronariografía inmediata rutinaria.",
                ),
                preg(
                    "Una paciente de 58 años permanece comatosa a las 4 horas pos-RCE. La gasometría con FiO2 1.0 y FR 22 rpm reporta PaO2 365 mmHg (SpO2 100 %), PaCO2 26 mmHg y pH 7.52. ¿Qué ajuste ventilatorio es prioritario para evitar lesión cerebral secundaria?",
                    [
                        "Mantener FiO2 1.0 y PaCO2 26 mmHg para maximizar el oxígeno disuelto y disminuir el edema cerebral",
                        "Descender FiO2 para mantener SpO2 92–98 % y reducir la ventilación minuto buscando normocapnia (PaCO2 35–45 mmHg)",
                        "Inducir hipercapnia severa (PaCO2 65 mmHg) para dilatar las arterias cerebrales",
                        "Extubarla inmediatamente pese a Glasgow de 4 para evitar daño por ventilador",
                    ],
                    1,
                    "La hiperoxia severa genera radicales libres y la hipocapnia causa vasoconstricción cerebral isquémica; las metas son SpO2 92–98 % y PaCO2 35–45 mmHg (ensayo TAME).",
                ),
                preg(
                    "Respecto al control dirigido de temperatura en pacientes comatosos posparo tras la publicación del ensayo TTM2 (2021) y las guías ERC-ESICM 2022, ¿cuál afirmación es correcta?",
                    [
                        "Enfriar obligatoriamente a 33 °C redujo la mortalidad en 15 % respecto a evitar la fiebre",
                        "La prevención activa de la fiebre (<=37.5 °C durante >=72 h) demostró igual mortalidad y desenlace neurológico que la hipotermia a 33 °C, con menor incidencia de arritmias graves",
                        "No se requiere monitorizar la temperatura central si el paciente recibió acetaminofén",
                        "Permitir fiebre leve hasta 38.8 °C mejora la inmunidad posparo y protege el encéfalo",
                    ],
                    1,
                    "TTM2 no encontró ventaja de 33 °C frente a normotermia evitando fiebre y documentó más arritmias con hipotermia; prevenir fiebre <=37.5 °C >=72 h es el estándar actual.",
                ),
                preg(
                    "Un varón de 66 años comatoso posparo cumple 36 horas desde el RCE y aún recibe propofol y fentanilo en infusión continua; un familiar pregunta si ya puede declararse daño cerebral irreversible porque las pupilas responden lentamente y tuvo una sacudida mioclónica aislada. ¿Cuál es la respuesta profesional correcta?",
                    [
                        "Confirmar de inmediato mal pronóstico definitivo y recomendar retiro de soporte hoy mismo",
                        "Explicar que es demasiado pronto (<72 h) y existen confusores (sedación activa); la neuropronosticación ética exige esperar >=72 h sin sedantes y reunir al menos dos predictores multimodales concordantes",
                        "Basar el pronóstico definitivo únicamente en una tomografía simple de cráneo tomada a las 6 horas",
                        "Suspender la prevención de fiebre porque el desenlace ya es inevitable",
                    ],
                    1,
                    "Pronosticar antes de 72 horas o bajo sedación induce profecía autocumplida; ERC-ESICM exige esperar >=72 h sin confusores y confirmar >=2 de 6 criterios multimodales.",
                ),
                preg(
                    "A las 84 horas pos-RCE, tras 36 horas libres de sedantes y bloqueadores neuromusculares, un paciente permanece en coma profundo (M1) y presenta ausencia bilateral de reflejos pupilares y corneales, ausencia bilateral de onda N20 en potenciales evocados somatosensoriales, NSE de 112 µg/L a las 72 h y pérdida difusa de diferenciación sustancia gris-blanca en TC. ¿Cómo interpretas estos hallazgos?",
                    [
                        "Pronóstico indeterminado que impide tomar cualquier decisión clínica",
                        "Mal pronóstico neurológico confirmado con altísima especificidad al concurrir cuatro criterios concordantes del algoritmo multimodal ERC-ESICM (>=2 requeridos)",
                        "Signos compatibles con síndrome de Lance-Adams de excelente recuperación",
                        "Efecto esperado de la normotermia a 37 °C que se revertirá en una semana",
                    ],
                    1,
                    "La convergencia de >=2 criterios mayores (aquí 4: pupilar/corneal, N20 en PESS, NSE >60 y TC difusa) a >=72 h sin confusores predice mal pronóstico neurológico con especificidad cercana al 100 %.",
                ),
                preg(
                    "¿Cuál fue la conclusión principal del ensayo BOX (2022) al comparar una meta de PAM más alta (77 mmHg) frente a una estándar (63 mmHg) en sobrevivientes comatosos de paro cardiaco extrahospitalario?",
                    [
                        "La PAM de 77 mmHg redujo la mortalidad a 90 días a la mitad",
                        "No hubo diferencia significativa en muerte o discapacidad neurológica grave a 90 días entre ambas metas, respaldando sostener PAM >=65 mmHg evitando hipotensión",
                        "La PAM de 63 mmHg provocó accidente cerebrovascular isquémico en 40 % de los pacientes",
                        "Los vasopresores quedaron contraindicados en el síndrome posparo cardiaco",
                    ],
                    1,
                    "BOX mostró desenlaces equivalentes entre PAM 77 y 63 mmHg, consolidando la meta práctica de evitar hipotensión manteniendo PAM >=65 mmHg.",
                ),
            ],
            "caso": {
                "titulo": "Código azul y 72 horas críticas posparo en UCI",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Lideras un código azul en piso por un varón de 61 años que colapsa súbitamente con monitor mostrando fibrilación ventricular. Tras 2 minutos de RCP de calidad, 2 descargas de 200 J y 1 mg de epinefrina, el tercer análisis de ritmo muestra persistencia de FV; el paciente ya está intubado con ETCO2 de 24 mmHg. ¿Cuál es tu orden exacta en este instante?",
                        "opciones": [
                            {"t": "Administrar 3a descarga bifásica, reanudar compresiones sin pausa por 2 min, administrar amiodarona 300 mg IV (o lidocaína) y repasar activamente Hs y Ts", "ok": True, "ir": "n2", "fb": "Liderazgo ACLS impecable: priorizas desfibrilación, compresiones continuas, antiarrítmico tras la 3a descarga y búsqueda etiológica."},
                            {"t": "Detener compresiones 25 segundos para hacer un ecocardiograma detallado antes de la tercera descarga", "ok": False, "ir": "n1", "fb": "Error crítico: cualquier pausa >10 segundos desploma la presión de perfusión coronaria y cerebral."},
                            {"t": "Administrar bicarbonato de sodio 100 mEq y cloruro de calcio de rutina en lugar de desfibrilar", "ok": False, "ir": "n1", "fb": "Ni el bicarbonato ni el calcio son fármacos de rutina en FV refractaria sin hiperkalemia ni toxicidad específica."},
                        ],
                    },
                    "n2": {
                        "texto": "A los 14 minutos el ETCO2 salta a 43 mmHg y se confirma RCE con pulso carotídeo firme. El paciente está comatoso (Glasgow 4), PAM 60 mmHg, SpO2 100 % con FiO2 1.0, PaCO2 27 mmHg, temperatura esofágica 38.2 °C y el ECG de 12 derivaciones muestra elevación del ST de 4 mm en V1–V4. ¿Cuál paquete inmediato ejecutas?",
                        "opciones": [
                            {"t": "Mantener FiO2 1.0, diferir el cateterismo 48 horas por el estado comatoso y observar la fiebre sin dispositivo térmico", "ok": False, "ir": "n2", "fb": "Múltiples errores: IAMCEST posparo exige angiografía emergente sin importar el coma, y tanto la hiperoxia como la fiebre lesionan el encéfalo."},
                            {"t": "Activar hemodinamia emergente por IAMCEST, titular FiO2 a SpO2 92–98 %, ajustar ventilación a PaCO2 35–45 mmHg, iniciar norepinefrina (PAM >=65) y activar control térmico <=37.5 °C", "ok": True, "ir": "n3", "fb": "Paquete posparo de libro: resuelves la oclusión coronaria y blindas al cerebro contra hiperoxia, hipocapnia, hipotensión y fiebre."},
                            {"t": "Enfriar bruscamente con 4 litros de salino helado rápido para alcanzar 31 °C antes del cateterismo", "ok": False, "ir": "n2", "fb": "Los bolos masivos de líquido helado inducen edema pulmonar y re-paro, y TTM2 mostró que 33 °C (y menos aún 31 °C) no supera prevenir fiebre <=37.5 °C."},
                        ],
                    },
                    "n3": {
                        "texto": "Se revascularizó exitosamente la descendente anterior. A las 40 horas pos-RCE (con 6 horas desde que se bajó el propofol, aún con metabolitos residuales) el paciente abre ojos mínimamente al dolor pero no obedece órdenes; un colega sugiere hablar hoy con la familia para retirar ventilación mecánica por 'coma persistente'. ¿Cuál es tu decisión ética y clínica?",
                        "opciones": [
                            {"t": "Aprobar el retiro inmediato de soporte porque no despertó antes de las 48 horas", "ok": False, "ir": "n3", "fb": "Peligro de profecía autocumplida: antes de las 72 horas y con sedación reciente es ilegal y científicamente inválido concluir mal pronóstico."},
                            {"t": "Rechazar la pronosticación prematura, mantener soporte y normotermia (<=37.5 °C) hasta >=72 h libres de confusores, y aplicar evaluación multimodal ERC-ESICM si persiste en coma", "ok": True, "ir": "fin", "fb": "Criterio clínico y ético ejemplar: proteges la ventana real de recuperación neurológica y garantizas decisiones fundamentadas."},
                            {"t": "Solicitar únicamente una determinación aislada de NSE hoy a las 40 horas para decidir el retiro definitivo", "ok": False, "ir": "n3", "fb": "Ningún marcador aislado antes de las 72 horas basta para limitar el esfuerzo terapéutico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Resolución magistral del paro cardiaco y cuidados pos-RCE. Lideraste un ACLS sin pausas, revascularizaste el IAMCEST bajo normotermia y normocapnia, y protegiste al paciente de una pronosticación prematura.",
                    },
                },
            },
            "guias": [
                {"nombre": "AHA — 2023 American Heart Association Focused Update on Adult Advanced Cardiovascular Life Support (Perman SM et al., Circulation)", "anio": 2024, "url": "https://www.ahajournals.org/doi/10.1161/CIR.0000000000001194"},
                {"nombre": "ERC-ESICM — Guidelines 2021: Post-Resuscitation Care (Nolan JP et al., Intensive Care Med)", "anio": 2021, "url": "https://link.springer.com/article/10.1007/s00134-021-06368-4"},
                {"nombre": "ERC-ESICM — Temperature Control After Cardiac Arrest Update (Sandroni C et al., Intensive Care Med)", "anio": 2022, "url": "https://link.springer.com/article/10.1007/s00134-022-06620-5"},
                {"nombre": "NEJM — TTM2 Trial: Hypothermia versus Normothermia after Out-of-Hospital Cardiac Arrest (Dankiewicz J et al.)", "anio": 2021, "url": "https://www.nejm.org/doi/full/10.1056/NEJMoa2100591"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_mi_block(1, build_lessons(), anio="R3")
