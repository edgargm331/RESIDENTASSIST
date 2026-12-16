"""Generador de TyO R4 Bloque 1: Cirugía de Revisión de Artroplastia de Cadera y Rodilla.
Produce apps/study/galeria/tyo-r4-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r4_helpers import card, fig_png, fig_svg, preg, save_r4_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r4-rev-dolorosa-algoritmo",
        "Evaluación sistemática de la artroplastia dolorosa de cadera y rodilla",
        "Descartar infección SIEMPRE primero · Extrínseco vs intrínseco · Metalosis (ALTR)",
        [
            ("1. Infección (IPP)", "VSG + PCR séricas (sensibilidad >95 % combinadas) -> si elevadas o duda: artrocentesis sin ATB 14 d", "Conteo celular sinovial (>3,000 leucos y >80 % PMN en crónica), alfa-defensina y cultivos prolongados (aerobio/anaerobio)."),
            ("2. Mecánico / Afloj.", "Dolor de arranque ('start-up pain') en muslo o tibia · Líneas radiolúcidas progresivas >2 mm (Gruen/DeLee)", "Evaluar migración de componentes, hundimiento del vástago, osteólisis retroacetabular y desgaste del polietileno."),
            ("3. Inestab. / Malrot.", "Inestabilidad en flexión en ATR (dolor al bajar escaleras, derrame recurrente) · TC rotacional (Berger)", "Malrotación interna combinada femoral+tibial en ATR causa dolor anterior, subluxación rotuliana y rigidez."),
            ("4. Metalosis / Ref.", "Par metal-metal o corrosión modular (trunnionosis): niveles séricos de Cobalto y Cromo + RM MARS", "Descartar SIEMPRE causas extrínsecas: radiculopatía lumbar, insuficiencia vascular, fractura por estrés o pinzamiento del iliopsoas."),
        ],
        nota="Regla suprema en prótesis dolorosa: NUNCA operes una revisión 'sin diagnóstico' y NUNCA descartes infección sin VSG, PCR y aspirado si hay duda.",
    )
    write_clinical_svg(
        "r4-rev-cadera-paprosky",
        "Revisión de cadera: defectos acetabulares y femorales (Paprosky) y ETO",
        "Paprosky acetabular I–IIIB · Paprosky femoral I–IV · Osteotomía trocantérica extendida (ETO)",
        [
            ("Acetábulo Paprosky", "I: borde intacto · IIA-C: migración <3 cm, columnas intactas · IIIA ('up and out') · IIIB ('up and in', Kohler roto)", "Evaluar 4 referencias en AP: migración superior (>3 cm), osteólisis isquiática, lágrima (teardrop) y línea de Kohler."),
            ("Reconst. Acetabular", "I–IIB: copa hemisférica porosa + tornillos · IIC–IIIA: copa trabecular + cuñas/aumentos metálicos", "IIIB o discontinuidad pélvica: técnica 'cup-cage' (copa trabecular + caja antiprotrusión), distracción acetabular o implante triflange 3D."),
            ("Fémur Paprosky", "I: metáfisis intacta · II: metáfisis dañada, diáfisis sana · IIIA (>=4 cm istmo sano) · IIIB (<4 cm istmo) · IV (tubo ancho)", "IIIA: vástago cilíndrico poroso o cónico estriado modular; IIIB: vástago cónico estriado de titanio (Wagner); IV: aloinjerto/impacción o reemplazo femoral proximal."),
            ("ETO (Trocantérica)", "Osteotomía trocantérica extendida (12–15 cm, ~1/3 circunferencia): preserva glúteo medio y vasto lateral", "Facilita retirar vástagos bien fijos o cemento distal, evita perforación cortical en fémur en varo y se cierra con 2–3 cables de cerclaje."),
        ],
        nota="En discontinuidad pélvica (Paprosky IIIB con fractura de ambas columnas), una copa hemisférica sola fracasa: requiere puenteo rígido ('cup-cage' o placa posterior).",
    )
    write_clinical_svg(
        "r4-rev-rodilla-aori",
        "Revisión de rodilla: clasificación AORI, fijación zonal y niveles de constricción",
        "Fijación en >=2 de 3 zonas (Morgan-Jones) · Conos metafisarios · Escalera de constricción",
        [
            ("Defectos AORI", "Tipo 1: hueso metafisario intacto (<5 mm) · Tipo 2A: 1 cóndilo/meseta · Tipo 2B: ambos · Tipo 3: pérdida masiva + ligamentos", "Planificar reconstrucción restaurando la LÍNEA ARTICULAR (a ~25–30 mm distal al epicóndilo medial y ~10–15 mm proximal a la cabeza del peroné)."),
            ("3 Zonas Fijación", "Zona 1: epífisis (suele estar dañada en revisión) · Zona 2: metáfisis (conos/mangas porosas) · Zona 3: diáfisis (vástagos)", "Principio de Morgan-Jones: lograr fijación sólida en al menos DOS de las tres zonas (en revisión típicamente Zona 2 + Zona 3)."),
            ("Constricción", "CR/PS (colaterales íntegros) -> VVC / CCK (laxitud parcial LCM/LCL, poste grueso) -> Bisagra rotatoria (RHK: falla total colateral)", "A mayor nivel de constricción, mayor transmisión de torsión a la interfaz hueso-implante -> exige SIEMPRE vástagos intramedulares."),
            ("Exposición Segura", "Secuencia anti-avulsión del tendón rotuliano: sinovectomía -> rectus snip -> cuadriceplastia V-Y -> osteotomía TAT (6–8 cm)", "Si el tendón rotuliano se avulsiona en revisión, las secuelas son devastadoras; usa rectus snip u osteotomía TAT temprano sin forzar."),
        ],
        nota="Elevar la línea articular >5–8 mm en una revisión de rodilla genera pseudo-patela baja, inestabilidad en flexión media y dolor anterior crónico.",
    )
    write_clinical_svg(
        "r4-rev-ipp-cronica",
        "Manejo de la infección periprotésica crónica (IPP): MSIS 2018, DAIR y 1 vs 2 tiempos",
        "Criterios mayores y menores MSIS · DAIR (<3-4 sem) · Recambio en 2 tiempos con espaciador articulado",
        [
            ("Diagnóstico MSIS", "Criterios MAYORES (1 basta): fístula comunicante o 2 cultivos positivos para el mismo organismo", "Menores (puntuación >=6 = infectado): PCR/dímero D, VSG, leucos sinoviales >3,000, PMN >80 %, alfa-defensina/esterasa, histología >5 PMN/campo."),
            ("DAIR (Retención)", "Solo en infección AGUDA (<3–4 sem posop o <3 sem hematógena), implante fijo, buena piel y germen sensible", "Exige desbridamiento radical + recambio OBLIGATORIO de polietileno/cabeza + rifampicina (si S. aureus/S. epidermidis con implante retenido)."),
            ("Recambio 1 Tiempo", "Candidato estricto: organismo conocido preoperatoriamente de alta sensibilidad, buena piel SIN fístula y huésped sano", "Desbridamiento tipo oncológico + reimplante inmediato con cemento antibiótico dirigido; evita segunda cirugía con tasas de erradicación 85–90 % en centros expertos."),
            ("Recambio 2 Tiempos", "Estándar de oro en IPP crónica, fístula, cultivo negativo, SARM/hongos o mala cobertura de tejidos blandos", "Tiempo 1: explantación total + cemento + espaciador articulado con vancomicina/tobramicina (2–4 g/40 g) + 6 sem ATB IV/oral -> reimplante tras control."),
        ],
        nota="La rifampicina penetra biopelícula estafilocócica, pero NUNCA se usa en monoterapia (genera resistencia en días) ni antes de secar la herida.",
    )
    write_clinical_svg(
        "r4-rev-fracturas-ucs",
        "Fracturas periprotésicas complejas (UCS) y procedimientos de salvamento",
        "Sistema Unificado UCS (A–F) · Estabilidad del implante decide ORIF vs Revisión · Salvamento",
        [
            ("Sistema UCS", "A: apófisis/trocánter · B: alrededor del vástago (B1 fijo, B2 aflojado + buen hueso, B3 aflojado + mal hueso) · C: distal al vástago", "D: interprotésica (entre ATC y ATR, altísimo concentrador de estrés) · E: ambos huesos de la articulación · F: superficie articular no reemplazada."),
            ("B1 vs B2 vs B3", "B1 (vástago fijo): placa bloqueada lateral larga + tornillos monocorticales/cables (evitar stress riser)", "B2 (vástago aflojado, hueso sano): REVISIÓN a vástago cónico estriado largo puenteando >=2 diámetros corticales + cables. B3: vástago distal + APC/megaprótesis."),
            ("Interprotésica (D)", "Fractura entre prótesis de cadera y rodilla: puentear ambos implantes solapando placas o convertir a reemplazo femoral total", "Dejar un puente óseo desprotegido entre dos implantes rígidos provoca refractura por estrés casi inevitable."),
            ("Salvamento Final", "Infección intratable o pérdida ósea masiva: artrodesis de rodilla (clavo modular largo), artroplastia de resección Girdlestone", "Reemplazo femoral total (TFR) en fémur destruido no reconstruible; amputación transfemoral solo ante sepsis mortal o isquemia irreversible."),
        ],
        nota="Hasta 20–30 % de las fracturas aparentemente Vancouver/UCS B1 tienen un vástago aflojado oculto: prueba SIEMPRE la estabilidad del vástago antes de decidir placa sola.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Evaluación de la artroplastia dolorosa
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rev-artroplastia-dolorosa",
            "titulo": "Evaluación de la artroplastia dolorosa",
            "anio": "R4",
            "bloque": 1,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Algoritmo sistemático para infección, aflojamiento mecánico, inestabilidad, metalosis y dolor referido",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 66 años acude 2 años después de una artroplastia total de cadera con dolor inguinal y de muslo progresivo; sus radiografías muestran un vástago aparentemente fijo con osteólisis leve en zona 1 de Gruen y una cabeza metálica de gran diámetro sobre copa metálica: ¿qué secuencia diagnóstica obligatoria debes completar antes de proponer una revisión y qué dos estudios descartan reacción tisular adversa al metal (ALTR)?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La evaluación de una artroplastia total de cadera o rodilla dolorosa representa una de las pruebas más exigentes de criterio diagnóstico del residente de cuarto año. Hasta 15–20 % de los pacientes con ATR y ~5–10 % con ATC presentan dolor residual o tardío; sin embargo, revisar una prótesis dolorosa SIN haber identificado una causa mecánica o infecciosa concreta fracasa en más del 60 % de los casos y deja al paciente peor que al inicio. En esta clase dominarás el algoritmo diagnóstico escalonado para descartar primero infección, separar causas intrínsecas de extrínsecas, diagnosticar malrotación e inestabilidad y detectar a tiempo la metalosis y la trunnionosis.",
                "secciones": [
                    {
                        "h": "1. Regla suprema del diagnóstico: anamnesis temporal y exclusión obligatoria de infección",
                        "rotulos": ["Nunca revisar sin diagnóstico", "Cronología del dolor", "Tamizaje VSG y PCR"],
                        "puntos": [
                            "La historia clínica cronológica del dolor orienta inmediatamente el diagnóstico diferencial: un dolor continuo desde el primer día posoperatorio ('nunca estuvo bien') sugiere infección temprana, malposición/malrotación de componentes, inestabilidad oculta, pinzamiento del tendón del iliopsoas o diagnóstico extrínseco original equivocado (ej. estenosis lumbar operada como gonartrosis); en cambio, un periodo libre de dolor de años seguido de dolor nuevo orienta hacia aflojamiento aséptico, osteólisis/desgaste del polietileno, fractura por estrés o infección hematógena tardía.",
                            "Las características mecánicas del dolor afinan la sospecha: dolor en el muslo anterior al levantarse de la silla y dar los primeros pasos ('start-up pain') es clásico de aflojamiento del vástago femoral no cementado (o desajuste de módulo elástico de la punta en vástagos rígidos grandes); dolor inguinal al flexionar activamente la cadera contra resistencia (subir al automóvil o escaleras) sugiere pinzamiento del iliopsoas contra una copa anterior sobresaliente; y dolor difuso al bajar escaleras con sensación de fallo y derrames repetidos en ATR apunta a inestabilidad en flexión.",
                            "Mandamiento absoluto #1 en toda prótesis dolorosa: DESCARTAR INFECCIÓN PERIPROTÉSICA (IPP) antes de asumir cualquier causa mecánica. Solicita siempre VSG y PCR séricas (su sensibilidad combinada supera el 95 %; un dímero D o fibrinógeno elevado refuerza la sospecha). Si ambas son completamente normales en un paciente sin fístula ni sospecha alta, la infección es muy improbable (salvo gérmenes de baja virulencia como Cutibacterium acnes o Staphylococcus epidermidis).",
                            "Ante VSG o PCR elevadas (o alta sospecha clínica aun con reactantes normales), el paso obligatorio es la ARTROCENTESIS bajo técnica estéril estricta (guiada por fluoroscopía o ultrasonido en cadera), asegurando idealmente al menos 14 días SIN antibióticos previos, enviando el líquido a conteo celular con diferencial de PMN, cultivos aerobios/anaerobios prolongados (en frascos de hemocultivo para mayor rendimiento) y, cuando está disponible, alfa-defensina sinovial o esterasa leucocitaria.",
                            "Nunca inicies antibióticos orales empíricos 'de prueba' ante una prótesis dolorosa o con drenaje crónico: no curan una IPP y arruinan la sensibilidad de los cultivos diagnósticos.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-dolorosa-algoritmo.svg",
                            "Algoritmo diagnóstico escalonado en la artroplastia dolorosa: exclusión de infección, evaluación mecánica, rotacional y metalosis.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Evaluación radiográfica seriada: aflojamiento aséptico, osteólisis y desgaste",
                        "rotulos": ["Zonas de Gruen y DeLee", "Radiografías seriadas", "Migración y osteólisis"],
                        "puntos": [
                            "Comparar las radiografías actuales en bipedestación con las radiografías posoperatorias inmediatas es la maniobra de imagen más poderosa y barata del especialista: permite detectar migración sutil del implante, hundimiento progresivo del vástago femoral (>2–3 mm), cambio en el ángulo de inclinación de la copa o descentramiento excéntrico de la cabeza femoral (signo directo de desgaste del polietileno).",
                            "En ATC, las líneas radiolúcidas se localizan sistemáticamente en las 7 zonas de Gruen (AP) y zonas 8–14 (lateral) para el fémur, y las 3 zonas de DeLee-Charnley para el acetábulo (I superolateral, II superomedial, III inferomedial). Una línea radiolúcida delgada <1–2 mm paralela y ESTABLE en un vástago no cementado con soldadura cortical distal ('spot welds') puede ser benigna; en cambio, una línea progresiva >2 mm, continua en las tres zonas acetabulares o rodeando todo el manto de cemento (o cemento fracturado) confirma aflojamiento mecánico.",
                            "En ATR, se utilizan las zonas de la Knee Society (fémur, tibia AP/lateral y rótula) evaluando líneas radiolúcidas progresivas, colapso en varo de la bandeja tibial, sobrevuelo ('overhang') medial o lateral >3 mm (causa frecuente de irritación de partes blandas y tendinitis del poplíteo) y altura rotuliana (índice de Insall-Salvati o Caton-Deschamps para detectar patela baja).",
                            "La tomografía computarizada con protocolo de reducción de artefacto metálico (MAR-CT) es muy superior a la radiografía simple para cuantificar el volumen real de quistes osteolíticos retroacetabulares o metafisarios y descartar fracturas periprotésicas ocultas (por ejemplo, fractura por estrés de rama púbica tras ATC).",
                            "El gammagrama óseo trifásico con Tc-99m tiene muy baja especificidad durante los primeros 12–24 meses posoperatorios (remodelación fisiológica normal), pero su valor predictivo NEGATIVO es altísimo pasados 2 años; ante duda entre infección y aflojamiento aséptico, la combinación de leucocitos marcados con In-111 + médula ósea con sulfuro coloidal aumenta la especificidad.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis-atc.png",
                            "Pérdida ósea periacetabular y aflojamiento mecánico que exigen reconstrucción con aumentos trabeculares y fijación estable.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "3. Malrotación de componentes e inestabilidad sutil en artroplastia de rodilla",
                        "rotulos": ["Protocolo TC de Berger", "Inestabilidad en flexión", "Síndrome clunk patelar"],
                        "puntos": [
                            "La malrotación en rotación INTERNA de los componentes femoral y/o tibial es una causa mayor y frecuentemente omitida de ATR dolorosa, rigidez anterior y subluxación rotuliana; no se ve en radiografías convencionales y exige una TC rotacional (protocolo de Berger).",
                            "En la TC de Berger: el componente femoral se mide respecto al eje transepicondíleo quirúrgico (normalmente paralelo, 0° ± 3°; la rotación interna >3°–4° eleva el ángulo Q y provoca dolor anterior e inestabilidad patelar) y el componente tibial se mide respecto al centro/tercio medial de la tuberosidad tibial (normal ~18° de rotación interna respecto a la línea intermaleolar/centro tuberositario). Una malrotación interna combinada (>5°–10°) justifica revisión de componentes.",
                            "La inestabilidad en flexión en una ATR con retención de cruzado (CR) o posteroestabilizada (PS) —frecuente tras una insuficiencia tardía del LCP o una resección tibial excesiva con brecha de flexión laxa— se presenta con dolor anterior difuso, derrames recurrentes, dificultad para bajar escaleras y signo de cajón anterior/posterior aumentado a 90° de flexión (se suele confirmar al levantar al paciente desde sentado con el pie fijo).",
                            "El síndrome del 'clunk' patelar ocurre en prótesis PS por la formación de un nódulo fibroso sinovial inmediatamente proximal al polo superior de la rótula que se atrapa dentro de la caja intercondílea al flexionar y salta bruscamente con un chasquido doloroso al extender la rodilla entre 30° y 45°; se resuelve eficazmente con desbridamiento artroscópico simple.",
                            "Otras causas locales tratables en ATR dolorosa incluyen bursitis anserina, neuromas de la rama infrarrotuliana del nervio safeno (dolor urente punzante en la cicatriz medial que alivia con bloqueo diagnóstico), tendinopatía del poplíteo sobre un componente femoral sobredimensionado y rigidez/artrofibrosis.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-atr.png",
                            "Evaluación de estabilidad, fijación zonal y alineación de componentes en la artroplastia total de rodilla.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Reacción tisular adversa local (ALTR), metalosis y trunnionosis en cadera",
                        "rotulos": ["Metal-metal y trunnionosis", "Cobalto y Cromo séricos", "RM con protocolo MARS"],
                        "puntos": [
                            "La reacción tisular adversa local (ALTR / ARMD, también llamada pseudotumor o metalosis) es una respuesta inflamatoria necrosante periprotésica desencadenada por detritos metálicos e iones de cobalto y cromo; ocurre clásicamente en dos escenarios: 1) Prótesis de par de fricción METAL-METAL (MoM, especialmente cabezas grandes o resurfacing mal posicionadas con inclinación >50° que generan carga en el borde 'edge loading'); y 2) Corrosión mecánicamente asistida del cono Morse ('TRUNNIONOSIS') en prótesis metal-polietileno convencionales (especialmente cabezas de cobalto-cromo >=36–40 mm sobre cuellos finos de titanio o aleaciones disímiles).",
                            "Un hallazgo de laboratorio altamente sospechoso de trunnionosis en una ATC metal-polietileno es una elevación desproporcionada del COBALTO sérico respecto al cromo (relación Co/Cr >2–5, con Co >1–5 ppb según guías de estratificación de riesgo); en pares metal-metal, niveles de Co o Cr >7 ppb (o >3 ppb en sintomáticos) indican alto riesgo de daño tisular.",
                            "El estudio de imagen de elección para detectar pseudotumores sólidos o quísticos y necrosis de los músculos abductores (glúteo medio y menor) es la resonancia magnética con secuencia de reducción de artefacto metálico (MARS-MRI); ¡trampa clásica!: la metalosis puede producir líquido sinovial purulento-grisáceo con conteo falsamente elevado de leucocitos en el contador automatizado (siempre pedir conteo MANUAL y descartar infección concomitante porque ambas pueden coexistir).",
                            "El diagnóstico precoz de ALTR es urgente: la necrosis masiva del glúteo medio produce inestabilidad irreconstructible y cojera permanente tras la revisión. Ante ALTR confirmada con necrosis muscular o pseudotumor progresivo, está indicada la revisión temprana cambiando a cabeza de CERÁMICA con manguito adaptador de titanio ('ceramic head with titanium sleeve' sobre cono intacto) y polietileno altamente entrecruzado (eliminando la fuente de cobalto-cromo).",
                            "También debe vigilarse la toxicidad sistémica por cobalto ('cobaltismo': miocardiopatía, neuropatía periférica, hipoacusia, alteraciones visuales y cognitivas) cuando el cobalto sérico supera niveles muy altos (ej. tras fractura de cabeza cerámica revisada erróneamente con cabeza metálica sobre fragmentos cerámicos retenidos).",
                        ],
                        "figura": fig_svg(
                            "r4-rev-dolorosa-algoritmo.svg",
                            "Protocolo diagnóstico de metalosis y trunnionosis: relación Co/Cr, MARS-MRI y cambio a cabeza cerámica con adaptador de titanio.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Causas extrínsecas de dolor y pruebas diagnósticas selectivas",
                        "rotulos": ["Columna lumbar y sacroilíaca", "Pinzamiento del iliopsoas", "Infiltración diagnóstica"],
                        "puntos": [
                            "Una proporción significativa de las artroplastias dolorosas con radiografías impecables y laboratorios normales tienen su origen FUERA de la articulación protésica: radiculopatía lumbar (L3–L4 simula dolor anterior de rodilla o muslo; L5–S1 simula dolor glúteo/lateral de cadera), estenosis del canal lumbar, artrosis de cadera referida a la rodilla (¡explora SIEMPRE la cadera ipsilateral en toda ATR dolorosa!), enfermedad arterial periférica (claudicación vascular), bursitis trocantérea o fractura de insuficiencia pélvica/sacra.",
                            "El pinzamiento del tendón del iliopsoas tras ATC se caracteriza por dolor inguinal profundo al elevar activamente la pierna extendida (signo de Stinchfield positivo) o entrar al automóvil; en la radiografía lateral cruzada o TC se observa que el borde anterior de la copa acetabular sobresale ('prominencia anterior') respecto a la pared ósea anterior.",
                            "La infiltración diagnóstica guiada por ultrasonido o fluoroscopía (lidocaína/bupivacaína +/- esteroide en la vaina del tendón del iliopsoas en cadera, o bloqueo selectivo de nervios geniculados o raíz lumbar) ayuda a confirmar el origen exacto del dolor: un alivio inmediato >70–80 % tras infiltrar el iliopsoas confirma pinzamiento. Si la copa sobresale <8 mm se maneja conservadoramente o con tenotomía artroscópica del psoas; si sobresale >=8–10 mm o está retrovertida, requiere revisión de la copa.",
                            "La hipersensibilidad cutánea a metales (níquel, cobalto) en ATR sigue siendo un diagnóstico controvertido de EXCLUSIÓN absoluta: las pruebas de parche cutáneo no se correlacionan de forma confiable con el dolor intraarticular y jamás justifican revisar una prótesis bien fija sin descartar primero infección, malrotación e inestabilidad.",
                            "Evaluar también factores psicosociales y sensibilización central al dolor (catastrofismo, depresión no tratada, fibromialgia o uso crónico de opioides preoperatorios), los cuales predicen persistencia de dolor neuropático tras una cirugía mecánicamente perfecta y se benefician de clínica del dolor multimodal, NO de reoperaciones innecesarias.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-atc.png",
                            "Diferenciación crítica entre dolor extrínseco y causas intrínsecas infecciosas o mecánicas antes de planificar revisión.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Integración clínica antes de indicar una cirugía de revisión",
                        "rotulos": ["Lista de verificación pre-revisión", "Identificar implante previo", "Expectativas de revisión"],
                        "puntos": [
                            "Antes de firmar la programación de cualquier cirugía de revisión, el R4 completa una lista de verificación obligatoria: 1) Diagnóstico etiológico inequívoco; 2) Infección descartada por algoritmo MSIS; 3) Expediente quirúrgico original y calcomanías/lotes del implante previo (marca, talla, cono Morse 12/14 vs 11/13, tipo de bloqueo del polietileno) para contar con los extractores exactos y componentes compatibles; y 4) Estudio de imagen completo (radiografías panorámicas en carga, TC MAR/rotacional o MARS-MRI según sospecha).",
                            "En una artroplastia de rodilla o cadera dolorosa donde todos los estudios (infección, radiografías seriadas, TC rotacional, estabilidad y causas extrínsecas) resultan completamente normales, la conducta más sabia y ética es NO OPERAR: realizar una revisión exploratoria 'a ver qué encontramos' tiene resultados desastrosos y tasas de satisfacción menores al 25 %.",
                            "En esos casos sin causa mecánica identificable, el manejo apropiado incluye rehabilitación enfocada, control del dolor neuropático (duloxetina, neuromoduladores), bloqueo/radiofrecuencia de nervios geniculados en casos seleccionados y seguimiento longitudinal (repitiendo radiografías y reactantes a los 6 meses por si evoluciona una lesión oculta).",
                            "La comunicación franca con el paciente sobre por qué es imprescindible investigar antes de reoperar y sobre el pronóstico realista de una cirugía de revisión (mayor tasa de complicaciones y recuperación más lenta que la primaria) construye confianza sólida.",
                            "La documentación meticulosa de todos los parámetros evaluados —VSG, PCR, conteo sinovial, ángulos de componentes y exploración neurovascular— protege al paciente y respalda la indicación ante el comité de artroplastia.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-dolorosa-algoritmo.svg",
                            "Lista de verificación final pre-revisión: diagnóstico confirmado, trazabilidad del implante previo y contraindicación de revisión sin causa.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Causa de prótesis dolorosa", "Síntoma / signo típico", "Estudio confirmatorio clave", "Manejo dirigido"],
                    "filas": [
                        ["Infección (IPP)", "Dolor continuo/nocturno, fístula, derrame", "VSG/PCR + artrocentesis (MSIS 2018)", "DAIR (<3-4 sem) o recambio 1–2 tiempos"],
                        ["Aflojamiento aséptico", "Start-up pain al iniciar la marcha", "Rx seriadas (Gruen/DeLee) + TC MAR", "Revisión con fijación zonal estable"],
                        ["Malrotación ATR", "Dolor anterior, rigidez, sublux. patela", "TC rotacional (protocolo de Berger)", "Revisión de componentes malrotados"],
                        ["Metalosis / trunnionosis", "MoM o cabeza grande CoCr + dolor/masa", "Cobalto/Cromo séricos + RM MARS", "Revisión a cerámica + adaptador Ti"],
                    ],
                },
                "banderas_rojas": [
                    "Revisar una artroplastia dolorosa sin diagnóstico etiológico claro ('cirugía exploratoria'): fracasa en >60–75 % de los casos y expone al paciente a complicaciones graves.",
                    "Confiar en un contador automatizado de células sinoviales en sospecha de metalosis (ALTR): los detritos metálicos simulan leucocitos y dan falsos positivos; exigir conteo manual + descartar infección coexistente.",
                    "Colocar una cabeza metálica sobre fragmentos retenidos de una cabeza cerámica fracturada: la cerámica residual lima el metal liberando niveles letales de cobalto sistémico ('cobaltismo').",
                    "Indicar antibióticos orales empíricos ante una prótesis con dolor o secreción antes de hacer artrocentesis: negativiza cultivos y retrasa el tratamiento curativo.",
                ],
                "perlas": [
                    "La primera pregunta frente a TODA artroplastia dolorosa es siempre la misma: ¿está infectada? (VSG + PCR -> artrocentesis libre de antibióticos >=14 días).",
                    "Dolor de arranque ('start-up pain') en el muslo orienta a aflojamiento del vástago; dolor inguinal al flexionar contra resistencia (Stinchfield +) orienta a pinzamiento del iliopsoas.",
                    "Para diagnosticar malrotación de componentes en ATR no sirven las radiografías simples: solicita una TC rotacional siguiendo el protocolo de Berger.",
                    "En trunnionosis (corrosión del cono Morse en ATC metal-polietileno), el cobalto sérico se eleva desproporcionadamente respecto al cromo (relación Co/Cr alta) y la RM MARS evalúa daño de abductores.",
                    "Si una cabeza de cerámica se fractura, revisa SIEMPRE a una nueva cabeza de CERÁMICA con adaptador de titanio tras sinovectomía exhaustiva (JAMÁS a cabeza metálica).",
                ],
            },
            "guion": {
                "entrada": "Cuando un paciente vuelve a consulta diciendo que su prótesis de cadera o rodilla le duele, tu mayor tentación como residente puede ser buscar el defecto en la radiografía y programar una revisión. Hoy vas a aprender la disciplina de oro del cirujano de revisión: cómo ejecutar un algoritmo diagnóstico impecable que descarte primero infección, detecte malrotación y metalosis y te impida operar jamás sin un diagnóstico claro.",
                "puentes": [
                    "Arrancamos por la regla número uno: cómo leer la cronología del dolor y cómo descartar infección periprotésica sin arruinar los cultivos.",
                    "Pasemos ahora a la lectura comparativa de radiografías seriadas y zonas de Gruen, DeLee-Charnley y la Knee Society para confirmar aflojamiento mecánico.",
                    "Entremos a los enemigos silenciosos de la prótesis de rodilla: la malrotación en la TC de Berger, la inestabilidad en flexión y el síndrome de clunk patelar.",
                    "Analicemos un problema crítico de la cadera moderna: la metalosis, la trunnionosis, los niveles de cobalto y cromo y la resonancia MARS.",
                    "No olvides mirar fuera de la articulación: revisemos las causas extrínsecas como la columna lumbar y el pinzamiento del iliopsoas.",
                    "Cerramos con la lista de verificación pre-revisión y por qué no operar una prótesis dolorosa sin diagnóstico es una decisión de verdadera madurez quirúrgica.",
                ],
                "cierre": "Llévate esta secuencia grabada: descarta infección primero, compara siempre con las radiografías originales, pide TC de Berger si sospechas malrotación en rodilla y pide cobalto, cromo y RM MARS ante sospecha de metalosis en cadera. Ponlo a prueba en el caso clínico.",
            },
            "guias": [
                {"t": "Parvizi et al. — The 2018 Definition of Periprosthetic Hip and Knee Infection (MSIS/ICM, J Arthroplasty 2018)", "u": "https://pubmed.ncbi.nlm.nih.gov/29685413/"},
                {"t": "Kwon et al. — Risk Stratification Algorithm for Management of Patients with Metal-on-Metal Hip Arthroplasty (JBJS Am 2014)", "u": "https://pubmed.ncbi.nlm.nih.gov/24382732/"},
                {"t": "Berger et al. — Malrotation Causing Patellofemoral Complications After Total Knee Arthroplasty (CORR 1998)", "u": "https://pubmed.ncbi.nlm.nih.gov/9812132/"},
                {"t": "AAOS Clinical Practice Guideline — Diagnosis and Prevention of Periprosthetic Joint Infections (2019)", "u": "https://www.aaos.org/quality/quality-programs/lower-extremity-programs/periprosthetic-joint-infections/"},
            ],
            "tarjetas": [
                card("¿Cuál es la regla diagnóstica #1 frente a toda artroplastia de cadera o rodilla dolorosa?", "Descartar SIEMPRE infección periprotésica primero (VSG y PCR séricas; si elevadas o duda, artrocentesis tras >=14 días sin antibióticos)."),
                card("¿Qué sugiere el dolor de arranque ('start-up pain') en el muslo al iniciar la marcha tras una ATC?", "Aflojamiento mecánico del vástago femoral (o desajuste de rigidez de la punta del vástago no cementado)."),
                card("¿Qué maniobra clínica y hallazgo radiológico sugieren pinzamiento del tendón del iliopsoas tras una ATC?", "Dolor inguinal al flexionar activamente la cadera contra resistencia (signo de Stinchfield +) y prominencia anterior de la copa acetabular fuera de la pared anterior."),
                card("¿Qué estudio de imagen confirma malrotación de componentes en una ATR dolorosa?", "Tomografía computarizada rotacional (protocolo de Berger), midiendo el componente femoral respecto al eje transepicondíleo y el tibial respecto a la tuberosidad tibial."),
                card("¿Cómo se presenta la inestabilidad en flexión tras una artroplastia total de rodilla?", "Dolor anterior difuso, derrames recurrentes, dificultad para bajar escaleras y sensación de fallo al levantarse con aumento del cajón a 90° de flexión."),
                card("¿Qué es el síndrome del 'clunk' patelar en una ATR posteroestabilizada y cómo se trata?", "Nódulo fibroso suprarrotuliano que queda atrapado en la caja intercondílea y salta dolorosamente al extender (30°–45°); se trata con desbridamiento artroscópico."),
                card("¿Qué es la trunnionosis en una ATC metal-polietileno y qué patrón de iones metálicos produce?", "Corrosión mecánicamente asistida en la unión cabeza-cuello (cono Morse); eleva el COBALTO sérico desproporcionadamente respecto al cromo (relación Co/Cr >2–5)."),
                card("¿Cuál es el estudio de imagen de elección para detectar pseudotumores y necrosis de abductores en sospecha de metalosis (ALTR)?", "Resonancia magnética con secuencia de reducción de artefacto metálico (MARS-MRI)."),
                card("¿Por qué el conteo celular sinovial automatizado puede dar falso positivo de infección en la metalosis?", "Porque los detritos metálicos y macrófagos degenerados engañan al contador automático; se requiere conteo celular MANUAL además de cultivos."),
                card("¿Qué tipo de cabeza femoral debe colocarse al revisar una ATC por trunnionosis o por fractura de cabeza cerámica?", "Una cabeza de CERÁMICA con manguito adaptador de titanio (y polietileno altamente entrecruzado); JAMÁS cabeza metálica sobre fragmentos cerámicos retenidos."),
                card("¿Cuál es la conducta ante una artroplastia dolorosa cuando todos los estudios (infección, alineación, estabilidad, rotación y extrínsecos) son normales?", "NO realizar cirugía de revisión exploratoria (fracasa en >60–75 %); indicar manejo multimodal del dolor y seguimiento longitudinal."),
                card("¿Qué causa extrínseca debe explorarse SIEMPRE en un paciente con ATR dolorosa y radiografías normales?", "La cadera ipsilateral (dolor referido por coxartrosis) y la columna lumbar (radiculopatía L3–L4 / estenosis de canal)."),
            ],
            "preguntas": [
                preg("Un paciente de 66 años operado de ATC hace 4 años (par metal-polietileno con cabeza de cobalto-cromo de 40 mm) presenta dolor glúteo e inguinal progresivo. VSG y PCR ligeramente elevadas; aspirado con conteo manual de 600 leucos y cultivos negativos. Niveles séricos: Cobalto 14 ppb y Cromo 2.1 ppb. ¿Cuál es el diagnóstico más probable y estudio complementario clave?", ["Reacción tisular adversa local (ALTR) por trunnionosis del cono Morse; solicitar RM con protocolo MARS para evaluar pseudotumor y glúteo medio", "Aflojamiento séptico confirmado por estafilococo", "Pinzamiento aislado del iliopsoas sin daño metálico", "Síndrome del clunk patelar"], 0, "Una relación Co/Cr muy elevada con Co >5–10 ppb en una ATC metal-polietileno con cabeza grande es clásica de trunnionosis; la RM MARS define daño abductor urgente."),
                preg("Una mujer de 64 años consulta por dolor anterior severo y rigidez (flexión 80°) desde el primer mes tras una ATR hace 14 meses. VSG, PCR y aspirado sinovial son normales; las radiografías AP/lateral parecen bien alineadas en coronal. ¿Qué estudio es indispensable para diagnosticar malrotación de los componentes?", ["TC rotacional de rodilla con protocolo de Berger", "Gammagrama óseo con galio", "Radiografía simple de pelvis", "Electromiografía del nervio cubital"], 0, "La rotación interna de los componentes femoral o tibial no es visible en radiografías AP/lateral y se mide exactamente mediante TC rotacional de Berger."),
                preg("Un hombre de 69 años operado de ATC hace 5 meses acude con dolor inguinal agudo cada vez que sube al automóvil o eleva la pierna extendida contra resistencia (signo de Stinchfield positivo); VSG/PCR normales y la TC muestra la copa acetabular sobresaliendo 11 mm por delante de la pared ósea anterior. ¿Cuál es el diagnóstico y conducta definitiva si falla el manejo conservador?", ["Pinzamiento del tendón del iliopsoas por prominencia anterior excesiva (>=8–10 mm) de la copa; revisión/reorientación de la copa acetabular", "Infección aguda; recambio en dos tiempos", "Metalosis; solo niveles de cobalto", "Tenotomía del tendón de Aquiles"], 0, "Con prominencia anterior de la copa >=8–10 mm, la tenotomía aislada suele ser insuficiente o producir debilidad y el tratamiento definitivo es revisar la copa."),
                preg("Durante la evaluación de un paciente de 58 años cuya cabeza femoral de CERÁMICA se fracturó tras una caída, ¿por qué está estrictamente CONTRAINDICADO revisar colocando una cabeza de metal (cobalto-cromo) sobre un polietileno nuevo?", ["Porque las micropartículas cerámicas retenidas en los tejidos lijan rápidamente la cabeza metálica causando metalosis masiva y toxicidad sistémica mortal por cobalto", "Porque las cabezas metálicas no existen en tallas de revisión", "Porque el metal impide la cicatrización de la piel", "Porque provoca inmediatamente síndrome del clunk"], 0, "Toda fractura de componente cerámico exige sinovectomía exhaustiva y revisión a una nueva cabeza de CERÁMICA con adaptador de titanio."),
                preg("Una paciente de 71 años consulta por dolor difuso en su ATR de hace 3 años. VSG, PCR, aspirado articular, radiografías seriadas, estabilidad en flexo-extensión, TC rotacional de Berger y exploración de cadera/columna resultan completamente normales. ¿Cuál es la conducta ética y clínicamente más segura?", ["Evitar una cirugía de revisión exploratoria sin diagnóstico, explicar los hallazgos y ofrecer manejo multimodal del dolor con seguimiento", "Cambiar el inserto de polietileno 'a ver si mejora el dolor'", "Realizar una revisión a prótesis en bisagra rotatoria", "Iniciar 6 semanas de vancomicina IV empírica"], 0, "Las revisiones por dolor de causa desconocida tienen altísima tasa de fracaso (>60–75 %) y empeoran la función y complicaciones."),
                preg("¿Qué hallazgo en la evaluación inicial de una artroplastia dolorosa tiene un valor predictivo negativo >95 % para descartar infección periprotésica crónica en pacientes sin fístula?", ["VSG y PCR séricas simultáneamente dentro de rangos normales", "Ausencia de fiebre en la consulta", "Leucocitos en sangre periférica normales", "Radiografía AP sin fractura evidente"], 0, "La combinación de VSG y PCR normales es el tamizaje más sensible (>95 %) para descartar IPP, aunque la fiebre y leucocitosis suelen estar ausentes en infecciones crónicas."),
                preg("Un paciente con ATR posteroestabilizada (PS) nota un chasquido doloroso reproducible justo al extender la rodilla entre 35° y 45°, sin aflojamiento ni infección. ¿Cuál es el diagnóstico y tratamiento de elección?", ["Síndrome del clunk patelar por nódulo fibroso suprarrotuliano; desbridamiento artroscópico", "Inestabilidad global; revisión a bisagra", "Rotura del tendón rotuliano; aloinjerto", "Malrotación severa; revisar tibia"], 0, "El nódulo fibroso sobre el polo superior patelar se atrapa en la caja PS y se cura con resección artroscópica simple."),
                preg("Antes de programar cualquier cirugía de revisión de artroplastia por aflojamiento aséptico, ¿qué documento histórico es crítico obtener además de las imágenes y laboratorios?", ["La nota quirúrgica y etiquetas/calcomanías originales de los implantes (fabricante, talla, cono Morse y sistema de bloqueo) para llevar extractores y componentes compatibles", "Únicamente la receta de analgésicos del alta", "Una biopsia muscular del deltoides", "Prueba cutánea de parche de níquel obligatoria"], 0, "Conocer exactamente el implante previo evita sorpresas intraoperatorias imposibles de resolver (conos incompatibles o falta de destornilladores/extractores específicos)."),
            ],
            "caso": {
                "titulo": "Dolor progresivo y masa periprotésica en ATC con cabeza metálica de 40 mm",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 65 años operado hace 5 años de ATC derecha no cementada metal-polietileno con cabeza de cobalto-cromo de 40 mm. Presenta 4 meses de dolor glúteo profundo, cojera progresiva (signo de Trendelenburg positivo) y aumento de volumen sordo lateral. VSG 32 mm/h, PCR 14 mg/L. La radiografía muestra componentes aparentemente fijos con osteólisis focal en zona 1 de Gruen. ¿Cuál es el estudio escalonado correcto?",
                        "opciones": [
                            {"t": "Solicitar artrocentesis guiada (con conteo celular MANUAL y cultivos prolongados sin antibióticos) para descartar infección, MÁS niveles séricos de Cobalto/Cromo y RM MARS para investigar trunnionosis/ALTR", "ok": True, "ir": "n2", "fb": "Razonamiento diagnóstico de R4 sobresaliente: descarta infección con conteo manual (evitando falsos positivos por metalosis) mientras confirma trunnionosis y evalúa los glúteos en RM MARS."},
                            {"t": "Programar directamente infiltración con esteroides en el trocánter mayor asumiendo bursitis simple", "ok": False, "ir": "n1", "fb": "Peligroso: con Trendelenburg progresivo, osteólisis en Gruen 1 y VSG/PCR elevadas, infiltrar sin descartar infección ni ALTR puede destruir irreversiblemente los abductores o sembrar bacterias."},
                            {"t": "Dar 14 días de cefalexina oral antes de hacer la artrocentesis", "ok": False, "ir": "n1", "fb": "Error clásico: los antibióticos previos a la punción generan cultivos falsos negativos y retrasan el diagnóstico definitivo."},
                        ],
                    },
                    "n2": {
                        "texto": "Los cultivos resultan negativos (conteo manual 450 células/uL), el cobalto sérico es de 16 ppb (cromo 1.9 ppb) y la RM MARS muestra un pseudotumor quístico de 5 cm con edema incipiente pero integridad conservada del glúteo medio. En quirófano compruebas que el vástago femoral está firmemente osteointegrado, el cono Morse muestra corrosión leve-moderada sin daño estructural grave y la copa está bien posicionada. ¿Cuál es la reconstrucción correcta?",
                        "opciones": [
                            {"t": "Desbridamiento exhaustivo del tejido necrótico/pseudotumor, limpieza del cono, recambio del inserto de polietileno y colocación de una cabeza de CERÁMICA con manguito adaptador de titanio", "ok": True, "ir": "fin", "fb": "Solución óptima: elimina la fuente galvánica de cobalto-cromo, conserva un vástago bien osteointegrado sin morbilidad de ETO y detiene la destrucción abductor."},
                            {"t": "Colocar otra cabeza nueva de cobalto-cromo de 40 mm directamente sobre el cono corroído", "ok": False, "ir": "n2", "fb": "Error grave: montar una nueva cabeza de cobalto-cromo sobre un cono dañado dispara de nuevo la corrosión y la metalosis en meses."},
                            {"t": "Cerrar sin cambiar componentes y vigilar el cobalto en 2 años", "ok": False, "ir": "n2", "fb": "Esperar permite la necrosis irreversible del glúteo medio, dejando inestabilidad permanente y cojera severa."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras el desbridamiento, recambio de inserto y cabeza cerámica con adaptador de titanio, los niveles séricos de cobalto descienden a <1 ppb en 6 meses, el dolor desaparece y el paciente conserva completa la potencia de los abductores sin luxación.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Revisión de cadera (defectos acetabulares y femorales)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rev-cadera-defectos",
            "titulo": "Revisión de cadera (defectos acetabulares y femorales)",
            "anio": "R4",
            "bloque": 1,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Clasificación de Paprosky, osteotomía trocantérica extendida, copas trabeculares y vástagos modulares",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 72 años presenta aflojamiento aséptico severo de su ATC de hace 19 años: en la radiografía AP la copa migró 3.5 cm hacia superior y medial rompiendo la línea de Kohler con osteólisis severa del isquion y la lágrima (Paprosky IIIB), y el fémur conserva solo 3 cm de hueso diafisario sano en el istmo (Paprosky femoral IIIB): ¿qué reconstrucción acetabular y qué tipo de vástago femoral están indicados, y cuándo realizas una osteotomía trocantérica extendida?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La cirugía de revisión de artroplastia total de cadera exige restaurar simultáneamente dos objetivos difíciles cuando el hueso nativo ha sido devorado por la osteólisis o el aflojamiento: reconstruir el centro de rotación anatómico de la cadera con fijación biológica duradera y extraer implantes previos sin fracturar el capital óseo remanente. Dominar las clasificaciones de Paprosky (acetabular y femoral), la técnica de la osteotomía trocantérica extendida (ETO), las copas de metal trabecular con aumentos/cajas y los vástagos cónicos estriados modulares es el sello del residente de cuarto año.",
                "secciones": [
                    {
                        "h": "1. Clasificación acetabular de Paprosky y lectura de las cuatro referencias pélvicas",
                        "rotulos": ["4 referencias en AP", "IIIA 'up and out'", "IIIB 'up and in'"],
                        "puntos": [
                            "El sistema de Paprosky clasifica los defectos acetabulares según la capacidad del hueso huésped remanente para brindar estabilidad mecánica inicial a una copa hemisférica porosa, leyendo 4 referencias en la radiografía AP de pelvis: 1) Migración superior del centro de rotación (>3 cm indica pérdida del techo); 2) Osteólisis del isquion (evalúa columna posterior); 3) Osteólisis de la lágrima radiográfica ('teardrop', evalúa pared medial e inferior); y 4) Integridad de la línea ilioisquiática de Kohler (su ruptura indica migración medial intrapélvica).",
                            "Tipo I: reborde acetabular y columnas completamente intactos, sin migración ni osteólisis significativa (se comporta casi como una ATC primaria).",
                            "Tipo II (distorsión hemisférica pero columnas anterior y posterior íntegras con migración <3 cm): IIA (migración superior leve con borde superior íntegro), IIB (defecto del borde superolateral <1/3 de la circunferencia con migración superolateral <3 cm) y IIC (defecto aislado de la pared medial que viola la línea de Kohler con techo intacto).",
                            "Tipo III (pérdida ósea severa con migración >3 cm y falla de soporte hemisférico simple): IIIA ('UP AND OUT' —migración superolateral >3 cm, osteólisis isquiática moderada, lágrima parcialmente conservada, línea de Kohler INTACTA, <50 % de hueso huésped viable—) y IIIB ('UP AND IN' —migración superomedial >3 cm, osteólisis severa del isquion, desaparición total de la lágrima y ruptura de la línea de Kohler, <40 % de contacto óseo y alto riesgo de DISCONTINUIDAD PÉLVICA oculta—).",
                            "Regla de seguridad vascular obligatoria en defectos Paprosky IIC y IIIB con copa migrada medialmente más allá de la línea de Kohler: solicitar SIEMPRE angio-TC pélvica preoperatoria para localizar los vasos ilíacos externos/internos (frecuentemente adheridos a la copa o tornillos intrapélvicos) y coordinar respaldo vascular antes de traccionar la copa.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis-atc.png",
                            "Reconstrucción acetabular de revisión con aumento metálico trabecular, copa multiorificio y osteotomía trocantérica extendida fijada con cables.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Estrategias de reconstrucción acetabular y manejo de la discontinuidad pélvica",
                        "rotulos": ["Copas trabeculares + aumentos", "Técnica Cup-Cage", "Implantes triflange 3D"],
                        "puntos": [
                            "El advenimiento de metales altamente porosos (metal trabecular de tantalio o titanio impreso poroso, con coeficiente de fricción altísimo y porosidad ~70–80 % similar al hueso esponjoso) transformó la revisión acetabular permitiendo osteointegración incluso con <50 % de hueso huésped vivo.",
                            "Algoritmo reconstructivo por Paprosky: Tipos I, IIA y IIB -> copa hemisférica porosa 'jumbo' (sobredimensionada para lograr contacto con ambas columnas) fijada con múltiples tornillos en la zona segura posterosuperior de Wasielewski + injerto esponjoso impactado en defectos contenidos; Tipo IIC -> injerto medial (malla o hueso) + copa porosa grande apoyada en el reborde intacto.",
                            "Tipo IIIA ('up and out'): la copa hemisférica porosa se combina con un AUMENTO METÁLICO TRABECULAR (cuña o 'flying buttress') atornillado al defecto superolateral del ilion y unido con cemento a la copa, restaurando el centro de rotación anatómico (evitar elevar excesivamente el centro de rotación >2 cm 'high hip center' salvo casos limitados porque debilita los abductores y eleva la luxación).",
                            "Tipo IIIB y DISCONTINUIDAD PÉLVICA (separación completa entre la hemipelvis superior —ilion— y la inferior —isquion/pubis— a través de las columnas): una copa hemisférica sola fracasa por micromovimiento; existen tres soluciones modernas principales: 1) Técnica 'CUP-CAGE' (se impacta primero una copa trabecular gigante para lograr fijación biológica y se atornilla por encima una caja antiprotrusión ilioisquiática que puentea la discontinuidad protegiendo la copa mientras osteointegra, cementando un inserto de polietileno o doble movilidad dentro); 2) Distracción acetabular con copa jumbo trabecular en discontinuidad crónica fibrosa; y 3) Implante triflange personalizado impreso en 3D a partir de TC.",
                            "En toda revisión acetabular con riesgo elevado de inestabilidad (abductores débiles, múltiples cirugías previas o copa dentro de caja), los insertos de DOBLE MOVILIDAD (cabeza pequeña articulada dentro de una esfera grande móvil de polietileno que articula contra un recubrimiento metálico pulido) reducen la tasa de luxación posrevisión de ~10–15 % a <2–3 %.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-cadera-paprosky.svg",
                            "Mapa completo de Paprosky acetabular y femoral, zonas de fijación y técnica de osteotomía trocantérica extendida.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Extracción segura de implantes y osteotomía trocantérica extendida (ETO)",
                        "rotulos": ["Sistema Explant acetabular", "Indicaciones de ETO", "Preservar vasto lateral"],
                        "puntos": [
                            "El principio maestro al retirar componentes de una cadera previa es 'preservar el hueso huésped por encima de todo': para retirar una copa hemisférica bien osteointegrada sin arrancar el techo acetabular, las hojas curvas oscilantes guiadas por la cabeza (tipo Explant) cortan exactamente en la interfaz hueso-metal con mínima pérdida ósea.",
                            "Para vástagos femorales bien osteointegrados, mantos largos de cemento distal o fémures con remodelación en varo (riesgo altísimo de perforar la cortical lateral al fresar recto), la OSTEOTOMÍA TROCANTÉRICA EXTENDIDA (ETO, descrita por Younger y Paprosky) es la herramienta salvadora del cirujano de revisión.",
                            "Anatomía y técnica exacta de la ETO: se labra un fragmento óseo lateral de aproximadamente 1/3 de la circunferencia femoral que incluye el trocánter mayor y se extiende 12 a 15 cm hacia distal (hasta justo por debajo del extremo del recubrimiento poroso o del manto de cemento, dejando al menos 4–5 cm de istmo diafisario intacto distalmente para fijar el nuevo vástago). Regla biológica vital: mantener INTACTAS las inserciones del glúteo medio (proximal) y del vasto lateral (anterior-lateral) sobre el fragmento óseo para preservar su vascularización y lograr consolidación >95 %.",
                            "Antes de labrar el corte distal transverso de la ETO, se realizan perforaciones de esquina redondeadas (evitando cortes en ángulo agudo de 90° que actúan como concentradores de estrés y propagan fracturas espirales) y se recomienda colocar un cable de cerclaje profiláctico inmediatamente distal al corte.",
                            "Al finalizar la implantación del nuevo vástago de fijación diafisaria distal, la ETO se reduce anatómicamente y se fija firmemente con 2 a 3 cables de cerclaje (o placa trocantérica en garra si hay osteopenia severa), permitiendo rehabilitación rápida y manteniendo la tensión del glúteo medio.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis-atc.png",
                            "Geometría de la osteotomía trocantérica extendida (ETO) preservando la bisagra muscular y cerrada con cables de cerclaje.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Clasificación femoral de Paprosky y selección del vástago de revisión",
                        "rotulos": ["Paprosky femoral I–IV", "Regla de los 4 cm de istmo", "Vástago cónico estriado modular"],
                        "puntos": [
                            "La clasificación femoral de Paprosky guía directamente la selección del vástago según el remanente metafisario y la longitud del istmo diafisario intacto: Tipo I (pérdida ósea metafisaria mínima, istmo completamente sano -> acepta un vástago primario estándar); Tipo II (pérdida extensa del hueso esponjoso metafisario, pero istmo diafisario intacto -> vástago no cementado de fijación metafiso-diafisaria o cónico estriado).",
                            "Tipo IIIA (metáfisis destruida no soportante, pero se conservan >=4 cm de hueso cortical sano en el istmo diafisario): permite fijación diafisaria estable con vástago cilíndrico extensamente poroso ('extensively porous-coated') O, actualmente más preferido, un VÁSTAGO CÓNICO ESTRIADO DE TITANIO (monobloque tipo Wagner o modular).",
                            "Tipo IIIB (metáfisis destruida Y <4 cm de istmo diafisario sano, canal dilatado): los vástagos cilíndricos porosos fracasan por falta de ajuste por fricción y alto estrés por rigidez; el estándar de oro es el VÁSTAGO CÓNICO ESTRIADO MODULAR DE TITANIO (logra anclaje axial con su geometría cónica y estabilidad rotacional con sus estrías longitudinales en apenas 2–3 cm de hueso distal, permitiendo ajustar independientemente versión, longitud y offset con el cuerpo proximal modular).",
                            "Tipo IV (destrucción masiva metafisaria y diafisaria con canal sumamente ancho 'en chimenea' sin istmo alguno donde fijar): requiere técnica de injerto óseo impactado con cemento ('impaction bone grafting' en jóvenes para restaurar capital óseo), vástago largo cementado, compuesto aloinjerto-prótesis (APC) o reemplazo femoral proximal (megaprótesis) en ancianos.",
                            "Ventajas clave de los vástagos cónicos estriados de titanio sobre los cilíndricos de cobalto-cromo: menor módulo de elasticidad (menos dolor de muslo y menos reabsorción por estrés 'stress shielding') y excelente capacidad de osteointegración distal incluso tras ETO; su principal riesgo histórico (fractura por fatiga en la unión modular proximal en pacientes obesos sin soporte medial) se ha reducido drásticamente con aleaciones reforzadas y diseños modernos o monobloque.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-cadera-paprosky.svg",
                            "Algoritmo de selección del vástago femoral de revisión según los tipos I a IV de Paprosky.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Prevención de inestabilidad, discrepancia y lesión neurovascular en revisión de cadera",
                        "rotulos": ["Doble movilidad en revisión", "Nervio ciático y obturador", "Seguridad de tornillos"],
                        "puntos": [
                            "La LUXACIÓN es la complicación mecánica más frecuente tras cirugía de revisión de cadera (incidencia histórica 10–25 % por debilidad de abductores, fibrosis capsular y pérdida de referencias óseas). Se previene restaurando el centro de rotación anatómico, el offset femoral y la longitud, logrando anteversión combinada segura (25°–45°), utilizando cabezas grandes (>=36 mm) o insertos de DOBLE MOVILIDAD y reparando el aparato abductor/cápsula.",
                            "Los insertos constreñidos ('constrained liners' que atrapan mecánicamente la cabeza) deben reservarse únicamente como recurso de salvamento en ancianos de muy baja demanda con luxación recurrente por insuficiencia abductor irreconstructible (nunca en pacientes activos ni copas mal posicionadas, porque transmiten fuerzas enormes de palanca que arrancan la copa del hueso).",
                            "Regla de los cuadrantes de Wasielewski al colocar tornillos acetabulares de revisión: traza una línea desde la EIAS pasando por el centro del acetábulo y otra perpendicular: el cuadrante POSTEROSUPERIOR es la zona segura de elección (hueso denso del ilion hacia la articulación SI); el cuadrante ANTEROSUPERIOR es la 'zona de la muerte' (arteria y vena ilíacas externas); y el cuadrante ANTEROINFERIOR contiene el paquete obturador. El cuadrante POSTEROINFERIOR contiene el nervio ciático y vasos glúteos inferiores (solo tornillos cortos dirigidos al isquion bajo cuidado extremo).",
                            "La lesión del nervio ciático ocurre en 1–3 % de las revisiones (hasta 5–8 % en secuelas de acetábulo o alargamientos >3–4 cm): identificarlo y protegerlo sin retracción agresiva, evitar hematomas tensos y evitar alargar bruscamente más de 3–4 cm reducen esta secuela.",
                            "La hemorragia en revisiones mayores de cadera puede ser significativa: es obligatorio planificar ácido tranexámico, recuperador celular ('cell saver'), tipificación cruzada de sangre y control estricto de normotermia.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis-atc.png",
                            "Relación entre centro de rotación, orientación segura de tornillos acetabulares y estabilidad protésica en revisión.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Rehabilitación posoperatoria y seguimiento de reconstrucciones complejas de cadera",
                        "rotulos": ["Carga protegida en ETO/cup-cage", "Precauciones de luxación", "Vigilancia radiográfica"],
                        "puntos": [
                            "A diferencia de la ATC primaria (carga total libre inmediata), tras reconstrucciones acetabulares complejas (cup-cage, injertos estructurales masivos o discontinuidad pélvica) o tras una ETO, suele indicarse carga parcial protegida con andadera (20–50 % del peso) durante las primeras 6 semanas, evitando abducción activa contra resistencia durante 6–8 semanas para proteger la consolidación de la osteotomía trocantérea.",
                            "A diferencia de la ATC primaria estándar, en las revisiones de cadera SÍ se mantienen precauciones estrictas contra luxación durante las primeras 6 a 12 semanas (evitar flexión >90°, aducción más allá de la línea media y rotación interna forzada).",
                            "Se requiere profilaxis tromboembólica formal (HBPM o DOAC durante 28–35 días) y vigilancia estrecha de la herida (uso creciente de apósitos de presión negativa incisional cerrada en pacientes obesos o con múltiples cicatrices previas para reducir dehiscencias e infección).",
                            "El seguimiento radiográfico a las 6 semanas, 3 meses, 6 meses y anualmente evalúa tres indicadores de éxito: consolidación de la ETO, ausencia de migración o fractura de tornillos/cables (signo de osteointegración biológica de la copa trabecular y del vástago cónico) y ausencia de hundimiento progresivo (>3–5 mm en los primeros meses).",
                            "La coordinación con medicina interna y geriatría en el paciente añoso sometido a revisión compleja disminuye de forma medible el delirio, la insuficiencia renal aguda y las complicaciones cardiopulmonares.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-cadera-paprosky.svg",
                            "Protocolo de protección posoperatoria y criterios radiográficos de osteointegración en revisión de cadera.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Defecto (Paprosky)", "Hallazgo radiográfico clave", "Implante de elección", "Alerta quirúrgica"],
                    "filas": [
                        ["Acetabular I–IIB", "Columnas íntegras, migración <3 cm", "Copa hemisférica porosa jumbo + tornillos", "Colocar tornillos en cuadrante posterosuperior"],
                        ["Acetabular IIIA", "Migración >3 cm 'up and out', Kohler intacto", "Copa trabecular + aumento metálico sup.", "Restaurar centro de rotación anatómico"],
                        ["Acetabular IIIB / Disc.", "'Up and in', Kohler roto, discontinuidad", "Cup-cage, distracción o triflange 3D", "Angio-TC previa (vasos ilíacos intrapélvicos)"],
                        ["Femoral IIIB", "<4 cm de istmo diafisario sano", "Vástago cónico estriado de titanio", "Usar ETO si cemento distal o fémur en varo"],
                    ],
                },
                "banderas_rojas": [
                    "Extraer una copa migrada intrapélvicamente (Paprosky IIC/IIIB con línea de Kohler rota) sin angio-TC previa: riesgo mortal de desgarro de los vasos ilíacos externos o internos.",
                    "Colocar tornillos acetabulares en el cuadrante anterosuperior de Wasielewski ('zona de la muerte'): lesiona directamente la arteria o vena ilíaca externa.",
                    "Intentar fijar una discontinuidad pélvica con una copa hemisférica convencional sola: el micromovimiento impide la osteointegración y provoca fracaso rápido.",
                    "Implantar un inserto constreñido ('constrained liner') sobre una copa mal orientada o en un paciente activo: el choque del cuello arranca la copa del hueso.",
                ],
                "perlas": [
                    "Paprosky acetabular IIIA = 'up and out' (Kohler intacto); IIIB = 'up and in' (Kohler roto, buscar siempre discontinuidad pélvica).",
                    "Paprosky femoral IIIA tiene >=4 cm de istmo sano; IIIB tiene <4 cm de istmo -> estándar de oro: vástago cónico estriado de titanio.",
                    "En la osteotomía trocantérica extendida (ETO), preserva siempre las inserciones del glúteo medio y el vasto lateral y redondea la esquina distal para evitar fracturas.",
                    "Cuadrante seguro de tornillos acetabulares (Wasielewski): POSTEROSUPERIOR; prohibido el cuadrante anterosuperior (vasos ilíacos externos).",
                    "En revisión de cadera con alto riesgo de luxación, los insertos de DOBLE MOVILIDAD reducen la inestabilidad de ~15 % a <3 % sin las fuerzas de arrancamiento de los constreñidos.",
                ],
            },
            "guion": {
                "entrada": "La cirugía de revisión de cadera es una partida de ajedrez tridimensional donde cada centímetro de hueso remanente vale oro. Hoy vas a aprender a leer los defectos acetabulares y femorales con los ojos de Paprosky, a ejecutar una osteotomía trocantérica extendida sin perder el hueso ni los abductores y a elegir con seguridad entre copas trabeculares, cup-cage y vástagos cónicos estriados.",
                "puentes": [
                    "Empecemos leyendo las cuatro referencias pélvicas en la radiografía AP para dominar la clasificación acetabular de Paprosky del tipo I al IIIB.",
                    "Con el defecto clasificado, revisemos las reconstrucciones acetabulares modernas: copas jumbo, aumentos de metal trabecular, cup-cage y doble movilidad.",
                    "Pasemos ahora a la extracción atraumática de implantes y a la técnica paso a paso de la osteotomía trocantérica extendida.",
                    "Entremos al fémur: la regla clave de los cuatro centímetros de istmo en Paprosky femoral y por qué el vástago cónico estriado de titanio domina la revisión actual.",
                    "Blindemos tu cirugía frente a los tres grandes peligros intraoperatorios: luxación, vasos ilíacos en los cuadrantes de Wasielewski y nervio ciático.",
                    "Cerramos definiendo la rehabilitación protegida y el seguimiento radiográfico que confirman osteointegración duradera.",
                ],
                "cierre": "Grábate estas cuatro referencias clave: IIIA sube afuera y IIIB entra rompiendo Kohler (pide angio-TC), los tornillos seguros van posterosuperiores, la ETO preserva glúteo medio y vasto lateral, y con menos de 4 centímetros de istmo femoral el vástago cónico estriado de titanio es tu mejor aliado. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "Paprosky WG, Perona PG, Lawrence JM — Acetabular Defect Classification and Surgical Reconstruction in Revision THA (J Arthroplasty 1994)", "u": "https://pubmed.ncbi.nlm.nih.gov/8163974/"},
                {"t": "Valle CJ, Paprosky WG — Classification and an Algorithmic Approach to the Reconstruction of Femoral Deficiency in Revision THA (JBJS Am 2003)", "u": "https://pubmed.ncbi.nlm.nih.gov/12925602/"},
                {"t": "Wasielewski et al. — Acetabular Anatomy and the Transacetabular Fixation of Screws in Total Hip Arthroplasty (JBJS Am 1990)", "u": "https://pubmed.ncbi.nlm.nih.gov/2324135/"},
                {"t": "AAOS / OrthoInfo — Revision Total Hip Replacement", "u": "https://orthoinfo.aaos.org/en/treatment/revision-total-hip-replacement/"},
            ],
            "tarjetas": [
                card("¿Cuáles son las 4 referencias radiográficas en AP de pelvis que definen la clasificación acetabular de Paprosky?", "1) Migración superior (>3 cm); 2) Osteólisis del isquion; 3) Integridad de la lágrima (teardrop); y 4) Integridad de la línea ilioisquiática de Kohler."),
                card("¿Qué diferencia a un defecto acetabular Paprosky IIIA de un IIIB?", "IIIA ('up and out'): migración superolateral >3 cm con línea de Kohler INTACTA; IIIB ('up and in'): migración superomedial >3 cm con ruptura de Kohler, lisis isquiática severa y alto riesgo de discontinuidad pélvica."),
                card("¿Qué estudio vascular es obligatorio antes de revisar una copa migrada medialmente rompiendo la línea de Kohler?", "Angio-TC pélvica para localizar los vasos ilíacos externos/internos respecto a la copa y los tornillos intrapélvicos."),
                card("¿En qué consiste la técnica 'Cup-Cage' para discontinuidad pélvica (Paprosky IIIB)?", "Impactar una copa hemisférica trabecular porosa y atornillar encima una caja antiprotrusión ilioisquiática que puentea las columnas y protege la copa mientras se osteointegra."),
                card("¿Cuál es el cuadrante seguro y cuál es la 'zona de la muerte' para colocar tornillos acetabulares (Wasielewski)?", "Seguro: POSTEROSUPERIOR; 'Zona de la muerte': ANTEROSUPERIOR (vasos ilíacos externos)."),
                card("¿Qué distingue a un defecto femoral Paprosky IIIA de un IIIB?", "En ambos la metáfisis está destruida, pero IIIA conserva >=4 cm de istmo diafisario sano, mientras que IIIB conserva <4 cm de istmo sano."),
                card("¿Cuál es el vástago femoral de elección actual en defectos Paprosky femoral IIIB?", "Vástago cónico estriado de titanio (modular o monobloque tipo Wagner), que logra fijación axial y rotacional en apenas 2–3 cm de hueso distal sano."),
                card("¿Qué inserciones musculares deben mantenerse intactas sobre el fragmento óseo de una osteotomía trocantérica extendida (ETO)?", "El glúteo medio (proximal) y el vasto lateral (anterior-lateral) para preservar su vascularización y lograr consolidación >95 %."),
                card("¿Qué precaución geométrica previene fracturas espirales femorales al realizar el corte distal de una ETO?", "Redondear con broca las esquinas del corte distal (nunca ángulos rectos agudos) y colocar un cable de cerclaje profiláctico inmediatamente distal al corte."),
                card("¿Cuál es la complicación mecánica más frecuente tras revisión de cadera y cómo ayudan los insertos de doble movilidad?", "La luxación (10–25 % histórica); los insertos de doble movilidad aumentan la distancia de salto y reducen la luxación a <2–3 % sin las cargas de arrancamiento de los constreñidos."),
                card("¿Por qué deben evitarse los insertos constreñidos ('constrained liners') en pacientes jóvenes activos o copas mal posicionadas?", "Porque el choque repetitivo del cuello contra el anillo constreñido transmite cargas enormes que arrancan y aflojan la copa acetabular."),
                card("¿Qué es el defecto femoral Paprosky tipo IV y qué opciones reconstructivas requiere?", "Canal femoral completamente dilatado 'en chimenea' sin istmo distal utilizable; requiere injerto impactado + cemento, APC o reemplazo femoral proximal (megaprótesis)."),
            ],
            "preguntas": [
                preg("En una radiografía AP de pelvis de un paciente con aflojamiento aséptico de ATC, observas migración de la copa de 4 cm hacia superior y medial, ruptura completa de la línea de Kohler, desaparición de la lágrima y gran lisis isquiática. ¿Qué grado de Paprosky tiene y qué estudio preoperatorio es indispensable antes de operar?", ["Paprosky IIIB (alta sospecha de discontinuidad pélvica); solicitar TC 3D Y angio-TC pélvica para localizar los vasos ilíacos", "Paprosky tipo I; basta radiografía simple", "Paprosky IIA; solo gammagrama óseo", "Paprosky IIIA; no requiere TC"], 0, "Migración >3 cm 'up and in' con Kohler roto es Paprosky IIIB; la angio-TC previene lesiones vasculares mortales al retirar la copa intrapélvica."),
                preg("¿En qué cuadrante de Wasielewski deben colocarse preferentemente los tornillos de fijación de una copa acetabular de revisión?", ["Cuadrante posterosuperior", "Cuadrante anterosuperior", "Cuadrante anteroinferior", "Indistintamente en los cuatro cuadrantes"], 0, "El cuadrante posterosuperior ofrece el mayor stock óseo ilíaco lejos de los vasos ilíacos externos (anterosuperior) y obturadores (anteroinferior)."),
                preg("Un paciente con aflojamiento femoral severo presenta destrucción total de la metáfisis proximal y únicamente 2.5 cm de cortical diafisaria sana en el istmo (Paprosky femoral IIIB). ¿Qué tipo de vástago femoral ofrece la fijación más confiable?", ["Vástago cónico estriado de titanio (modular o monobloque)", "Vástago primario corto de fijación metafisaria", "Vástago cementado estándar corto", "Hemiartroplastia bipolar primaria"], 0, "En Paprosky IIIB (<4 cm de istmo), el vástago cónico estriado logra anclaje axial y rotacional seguro con menor stress shielding y excelente supervivencia."),
                preg("Durante una revisión de cadera para extraer un vástago extensamente poroso bien fijo distalmente en un fémur remodelado en varo, decides realizar una osteotomía trocantérica extendida (ETO). ¿Qué error técnico debes evitar para no provocar una necrosis del fragmento ni una fractura femoral distal?", ["No despegar el vasto lateral ni el glúteo medio del fragmento óseo y evitar cortes distales en ángulo recto agudo (usar perforaciones redondeadas y cerclaje profiláctico distal)", "Desperiostizar por completo el fragmento para verlo mejor", "Hacer la osteotomía a solo 3 cm del trocánter", "Dejar la ETO sin cables de fijación al final"], 0, "Conservar el pedículo muscular del glúteo medio y vasto lateral asegura vascularización y unión >95 %; redondear esquinas + cerclaje previene fracturas."),
                preg("En una revisión acetabular por discontinuidad pélvica crónica en un paciente de 71 años, ¿cuál es el principio biomecánico de la construcción 'Cup-Cage'?", ["Combinar una copa de metal trabecular (para osteointegración biológica) protegida mecánicamente por una caja ilioisquiática que puentea la discontinuidad", "Colocar únicamente injerto esponjoso sin implantes metálicos", "Fijar una copa de polietileno cementada sola sin soporte", "Resecar completamente el isquion y el pubis"], 0, "La caja protege inicialmente la copa trabecular contra el micromovimiento de la discontinuidad hasta lograr fijación biológica definitiva."),
                preg("¿Qué ventaja biomecánica clave ofrecen los insertos de DOBLE MOVILIDAD en cirugía de revisión de cadera frente a un inserto constreñido tradicional?", ["Reducen drásticamente la luxación al aumentar el diámetro efectivo de la cabeza y la distancia de salto sin generar fuerzas extremas de arrancamiento sobre la copa", "No necesitan copa acetabular", "Eliminan la necesidad de restaurar el offset", "Sirven solo para fracturas de tobillo"], 0, "La doble movilidad brinda gran estabilidad funcional preservando la interfaz hueso-copa de cargas de palanca destructivas."),
                preg("Un defecto acetabular muestra migración superolateral de 3.5 cm ('up and out'), lisis isquiática moderada y línea de Kohler INTACTA. ¿Qué grado de Paprosky corresponde y qué implante suele resolverlo?", ["Paprosky IIIA; copa hemisférica de metal trabecular combinada con aumento metálico trabecular superolateral", "Paprosky I; inserto solo", "Paprosky IIC; malla medial aislada", "Paprosky IV; amputación"], 0, "Paprosky IIIA ('up and out', Kohler intacto) es la indicación clásica de copa porosa + aumento trabecular superior restaurando el centro de rotación."),
                preg("¿Qué músculo debe protegerse evitando abducción activa contra resistencia durante las primeras 6–8 semanas tras una osteotomía trocantérica extendida?", ["Glúteo medio (y menor)", "Cuádriceps distal", "Gastrocnemio medial", "Tibial anterior"], 0, "La abducción activa temprana tracciona el trocánter mayor hacia proximal y puede desplazar o provocar pseudoartrosis de la ETO."),
            ],
            "caso": {
                "titulo": "Revisión compleja de cadera con defecto acetabular Paprosky IIIB y fémur IIIB",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un hombre de 72 años presenta aflojamiento aséptico (VSG, PCR y artrocentesis negativos) de una ATC colocada hace 19 años. La radiografía AP muestra la copa migrada 4 cm hacia superomedial rompiendo la línea de Kohler, ausencia de lágrima y lisis isquiática grave (Paprosky IIIB), y el fémur tiene un manto de cemento roto con solo 3 cm de istmo distal sano (Paprosky femoral IIIB). ¿Qué estudios preoperatorios inmediatos solicitas antes de entrar a quirófano?",
                        "opciones": [
                            {"t": "TC pélvica 3D (para confirmar discontinuidad pélvica y planear aumento/cup-cage) Y angio-TC pélvica para definir la cercanía exacta de los vasos ilíacos externos/internos a la copa intrapélvica", "ok": True, "ir": "n2", "fb": "Planeación de especialista: la TC 3D cuantifica las columnas y la angio-TC previene una hemorragia vascular catastrófica al extraer la copa."},
                            {"t": "Ningún estudio adicional; entrar mañana y traccionar la copa con un gancho extractor rápidamente", "ok": False, "ir": "n1", "fb": "Riesgo vital: jalar una copa intrapélvica que rompió Kohler sin conocer su relación con la arteria/vena ilíaca puede causar exanguinación fatal en minutos."},
                            {"t": "Solicitar solo resonancia de columna lumbar", "ok": False, "ir": "n1", "fb": "El aflojamiento masivo con migración intrapélvica está demostrado en la pelvis; la prioridad es angio-TC y TC 3D pélvica."},
                        ],
                    },
                    "n2": {
                        "texto": "La angio-TC muestra vasos ilíacos separados por un plano seguro de fibrosis y la TC 3D confirma discontinuidad pélvica. En quirófano realizas una ETO para extraer el cemento distal y preparas el acetábulo. ¿Qué combinación reconstructiva ofrece la mejor estabilidad biológica y mecánica?",
                        "opciones": [
                            {"t": "Construcción Cup-Cage (copa de metal trabecular + caja ilioisquiática puenteando la discontinuidad) con inserto cementado de doble movilidad, más vástago femoral cónico estriado modular de titanio y cierre de la ETO con cables", "ok": True, "ir": "fin", "fb": "Reconstrucción maestra: el cup-cage estabiliza la discontinuidad, la doble movilidad blinda contra luxación y el vástago cónico estriado ancla con seguridad en los 3 cm de istmo."},
                            {"t": "Copa cementada simple de polietileno y vástago primario corto apoyado en la metáfisis vacía", "ok": False, "ir": "n2", "fb": "Fracaso mecánico inmediato: ni el acetábulo discontinuo ni el fémur Paprosky IIIB ofrecen soporte para implantes primarios."},
                            {"t": "Tornillos acetabulares exclusivamente en el cuadrante anterosuperior y dejar la ETO sin fijar", "ok": False, "ir": "n2", "fb": "Doble peligro: perforación de vasos ilíacos externos en el cuadrante anterosuperior y migración proximal del trocánter mayor."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La reconstrucción Cup-Cage + doble movilidad + vástago cónico estriado modular restaura el centro de rotación y la longitud sin lesión vascular ni neurológica. Tras 6 semanas de carga parcial protegida, la ETO consolida y el paciente camina independiente con bastón en exteriores.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Revisión de rodilla (manejo de defectos óseos y restricción)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rev-rodilla-defectos",
            "titulo": "Revisión de rodilla (manejo de defectos óseos y restricción)",
            "anio": "R4",
            "bloque": 1,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Clasificación AORI, conos y mangas metafisarias, vástagos intramedulares, prótesis constreñidas y bisagras",
            "minutos": 19,
            "preguntaInicial": "Durante una revisión aséptica de ATR observas destrucción ósea de ambos cóndilos femorales y de la meseta tibial medial (AORI tipo 2B), con un ligamento colateral medial parcialmente laxo pero presente: ¿cómo aplicas el principio de fijación zonal de Morgan-Jones, qué nivel de constricción protésica necesitas y qué referencias anatómicas te aseguran NO elevar la línea articular?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "A diferencia de la artroplastia primaria de rodilla —donde casi siempre existe hueso metafisario sólido y ligamentos íntegros—, la cirugía de revisión de rodilla obliga a reconstruir simultáneamente tres pilares comprometidos: una exposición segura que no arranque el tendón rotuliano, el manejo de defectos óseos mediante fijación zonal moderna (conos/mangas y vástagos) y la restauración precisa de la línea articular y el balance de brechas eligiendo el mínimo nivel de constricción necesario.",
                "secciones": [
                    {
                        "h": "1. Exposición quirúrgica segura y secuencia anti-avulsión del aparato extensor",
                        "rotulos": ["Respetar cicatriz previa", "Rectus snip", "Osteotomía de TAT"],
                        "puntos": [
                            "La piel anterior de la rodilla recibe irrigación predominante de vasos perforantes mediales que cruzan hacia lateral; por ello, ante múltiples cicatrices longitudinales previas, utiliza SIEMPRE la incisión más LATERAL que sea utilizable (o deja al menos 6–7 cm de puente cutáneo sano) y evita disecciones subcutáneas amplias para prevenir necrosis cutánea catastrófica.",
                            "La avulsión iatrogénica del tendón rotuliano durante la eversión de una rodilla rígida es una de las peores complicaciones de la revisión de rodilla. Para prevenirla, aplica de manera estricta la escalera progresiva de exposición segura:",
                            "Paso 1: Sinovectomía completa y vaciamiento profundo de las goteras medial y lateral + liberación subperióstica medial amplia hasta la esquina posteromedial + resección del tejido fibroso bajo el tendón rotuliano (y subluxación lateral de la rótula en lugar de eversión forzada). Paso 2: Si el tendón rotuliano aún se tensa al flexionar, realiza un 'RECTUS SNIP' (corte oblicuo proximal a 45° hacia superolateral a través del tendón del cuádriceps en el vértice de la artrotomía): aporta gran exposición y NO altera en absoluto la rehabilitación posoperatoria.",
                            "Paso 3 (si persiste anquilosis severa o patela baja extrema): OSTEOTOMÍA DE LA TUBEROSIDAD ANTERIOR DE LA TIBIA (TTO/TAT) larga (6–8 cm de longitud y >=1 cm de espesor, preservando la bisagra perióstica lateral del compartimento anterior y fijándola al cierre con 2–3 tornillos o cables) —preferida hoy sobre la cuadriceplastia en V-Y de Coonse-Adams porque evita el retraso extensor crónico—.",
                            "Para retirar los componentes previos sin destrozar los cóndilos, utiliza sierras finas, osteotomos delgados flexibles y sierra de Gigli trabajando estrictamente en la interfaz cemento-implante (nunca hagas palanca directa contra hueso osteoporótico hasta liberar por completo todo el contorno).",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-atr.png",
                            "Reconstrucción de defectos metafisarios AORI 2B/3 mediante conos porosos metafisarios, vástagos intramedulares y articulación constreñida.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Clasificación AORI y el concepto revolucionario de fijación zonal (Morgan-Jones)",
                        "rotulos": ["AORI 1, 2A, 2B y 3", "3 zonas de Morgan-Jones", "Conos vs mangas porosas"],
                        "puntos": [
                            "La clasificación AORI (Anderson Orthopaedic Research Institute) categoriza la pérdida ósea de fémur (F) y tibia (T) tras retirar los implantes: Tipo 1 (hueso metafisario intacto con defectos menores <5 mm -> cemento con tornillos o autoinjerto); Tipo 2A (pérdida metafisaria de UN solo cóndilo femoral o una hemimeseta tibial -> cuñas metálicas modulares o cono metafisario); Tipo 2B (pérdida de AMBOS cóndilos o ambas mesetas -> conos/mangas metafisarios + cuñas + vástagos); y Tipo 3 (pérdida masiva metafisaria con compromiso de inserciones colaterales o tendón rotuliano -> conos/mangas grandes, aloinjerto estructural o megaprótesis/bisagra).",
                            "El concepto de FIJACIÓN ZONAL de Morgan-Jones divide tanto el fémur distal como la tibia proximal en tres zonas anatómicas: Zona 1 = epífisis (superficie articular, habitualmente destruida o esclerótica en revisión); Zona 2 = metáfisis (hueso trabecular esponjoso proximal/distal); y Zona 3 = diáfisis (canal medular cortical).",
                            "Principio biomecánico fundamental: para lograr supervivencia a largo plazo en una revisión de rodilla es obligatorio obtener fijación sólida en al menos DOS de las tres zonas (como la Zona 1 suele estar perdida, el objetivo en revisión es fijación robusta en ZONA 2 + ZONA 3).",
                            "Los CONOS METAFISARIOS de metal trabecular (tantalio o titanio poroso 3D, independientes del implante —se impactan primero a presión en el hueso metafisario y luego se cementa el vástago a través de ellos—) y las MANGAS METAFISARIAS (sleeves, acopladas mecánicamente mediante cono Morse al componente de revisión) han sustituido casi por completo a los antiguos aloinjertos estructurales masivos en defectos AORI 2B y 3, logrando tasas de osteointegración >95 % sin riesgo de reabsorción ni transmisión viral.",
                            "Los vástagos intramedulares (Zona 3) pueden ser CEMENTADOS (ideales en canales anchos osteoporóticos tipo Dorr C o tibias curvas, permitiendo libertad de posicionamiento) o NO CEMENTADOS DE AJUSTE DIAFISARIO ('press-fit' con técnica híbrida: cemento en la metáfisis/epífisis y ajuste por fricción en la diáfisis, requiriendo al menos 4–5 cm de contacto cortical y usando acopladores 'offset' si el canal tibial/femoral está excéntrico respecto a la meseta).",
                        ],
                        "figura": fig_svg(
                            "r4-rev-rodilla-aori.svg",
                            "Clasificación AORI, fijación en al menos 2 de 3 zonas de Morgan-Jones y escalera progresiva de constricción.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Reglas de oro del balance de brechas y restauración de la línea articular",
                        "rotulos": ["Construir la tibia primero", "Referencias línea articular", "Matriz de 3×3 brechas"],
                        "puntos": [
                            "La secuencia sistemática clásica de 3 pasos en revisión de rodilla (Vince / Whiteside) evita perderse en quirófano: Paso 1 = Reconstruir primero la PLATAFORMA TIBIAL perpendicular al eje mecánico (base común de ambas brechas); Paso 2 = Equilibrar la BRECHA DE FLEXIÓN eligiendo la talla anteroposterior correcta del fémur (usando vástago offset posterior si hace falta llenar la flexión sin sobredimensionar adelante) y rotación externa correcta respecto al eje transepicondíleo; y Paso 3 = Igualar la BRECHA DE EXTENSIÓN ajustando la altura distal del fémur mediante cuñas/aumentos femorales distales para restaurar la línea articular.",
                            "El error técnico más común en revisión de rodilla es elegir un componente femoral DEMASIADO PEQUEÑO (engañado por la pérdida ósea posterior de los cóndilos), lo que deja la brecha de flexión suelta y obliga a poner un inserto de polietileno muy grueso que empuja la línea articular hacia proximal ('elevación de la línea articular').",
                            "Elevar la línea articular >5–8 mm genera pseudo-patela baja, pinzamiento del tendón rotuliano contra el polietileno, debilidad extensora y paradójica inestabilidad en flexión media (30°–60°).",
                            "Referencias anatómicas confiables para reconstruir la altura exacta de la LÍNEA ARTICULAR en quirófano: 1) ~25–30 mm distal al epicóndilo medial (o ~25 mm distal al tubérculo del aductor —la referencia ósea más constante, relación 0.54 respecto al ancho transepicondíleo—); 2) ~10–15 mm proximal a la punta de la cabeza del peroné; y 3) ~10 mm distal al polo inferior de la rótula en extensión.",
                            "Conocer la matriz de balanceo de brechas es obligatorio: apretada en extensión y bien en flexión -> resecar fémur distal o liberar cápsula posterior; floja en flexión y bien en extensión -> aumentar talla femoral (o desplazar fémur posterior con offset); floja en ambas -> aumentar grosor del inserto tibial; apretada en ambas -> resecar tibia proximal.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-atr.png",
                            "Restauración de la altura de la línea articular mediante aumentos femorales distales/posteriores y soporte metafisario.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Escalera de constricción protésica: PS, VVC/CCK y bisagra rotatoria (RHK)",
                        "rotulos": ["Mínima constricción útil", "VVC / CCK", "Bisagra rotatoria (RHK)"],
                        "puntos": [
                            "Regla biomecánica universal: elegir siempre el MENOR nivel de constricción que proporcione estabilidad completa en todo el arco de flexoextensión, ya que mayor constricción transfiere mayores fuerzas de cizallamiento y torsión a la interfaz hueso-cemento y acelera el aflojamiento (exigiendo siempre vástagos largos y soporte metafisario).",
                            "Nivel 1 — Posteroestabilizada (PS): indicada en revisiones sencillas (ej. recambio aislado o pérdida ósea AORI 1) cuando ambos ligamentos colaterales (LCM y LCL) están completamente intactos y las brechas de flexión y extensión están balanceadas simétricamente.",
                            "Nivel 2 — Constreñida en varo-valgo (VVC / CCK, Constrained Condylar Knee): posee un poste tibial central más alto y grueso que encaja estrechamente dentro de una caja femoral profunda, ofreciendo estabilidad coronal (varo-valgo) y rotacional. Es el caballo de batalla de la mayoría de las revisiones de rodilla cuando existe laxitud parcial del LCM o LCL o una leve asimetría de brechas que no se pudo equilibrar al 100 %.",
                            "Nivel 3 — Bisagra rotatoria (RHK, Rotating Hinge Knee): une mecánicamente fémur y tibia mediante un eje articulado con rotación axial libre sobre la bandeja tibial. Indicada formalmente ante INSUFICIENCIA COMPLETA del ligamento colateral medial (LCM ausente o arrancado), deficiencia global de ambos colaterales, desbalance severo irreversible entre flexión y extensión, pérdida ósea masiva AORI tipo 3 / resección oncológica o genu recurvatum neuromuscular severo.",
                            "En una bisagra rotatoria, un punto técnico crucial es evitar la hiperextensión excesiva y comprobar que la altura de la rótula sea adecuada para prevenir luxación del pivote o fractura periprotésica por encima del vástago.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-rodilla-aori.svg",
                            "Criterios de indicación de implantes PS, VVC/CCK y bisagra rotatoria según integridad del LCM y brechas.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Manejo de la rótula y reconstrucción de la ruptura crónica del aparato extensor",
                        "rotulos": ["Rótula delgada <12 mm", "Malla de Marlex", "Aloinjerto extensor completo"],
                        "puntos": [
                            "Durante una revisión de rodilla, si el botón rotuliano previo de polietileno está bien fijo, sin desgaste severo y es compatible en geometría con la tróclea femoral de revisión, frecuentemente es más seguro DEJARLO IN SITU para no fracturar una rótula fina.",
                            "Cuando el botón rotuliano está aflojado y el remanente óseo patelar mide <10–12 mm de espesor, re-cementar un botón estándar conlleva altísimo riesgo de fractura: las opciones son pateloplastia ('gull-wing' o resección-modelado dejando la cáscara ósea articular sin botón), botón trabecular metálico cementable si hay soporte periférico o injerto óseo.",
                            "La ruptura crónica del mecanismo extensor (tendón rotuliano o cuadricipital) tras una ATR es una complicación devastadora porque la sutura primaria directa fracasa sistemáticamente (>75–90 % de re-rotura).",
                            "Las dos reconstrucciones modernas de elección para ruptura crónica del aparato extensor en ATR son: 1) Reconstrucción con MALLA SINTÉTICA DE POLIPROPILENO (técnica de Browne y Hanssen con malla de Marlex tubularizada y anclada en un canal tibial con cemento y suturada al cuádriceps/vasto medial a tensión máxima en extensión completa —excelente disponibilidad, bajo costo y ~80–85 % de éxito—); y 2) Aloinjerto completo del aparato extensor (tuberosidad tibial + tendón rotuliano + rótula + tendón cuadricipital) fijado en extensión completa.",
                            "Regla innegociable tras reconstruir el aparato extensor (malla de Marlex o aloinjerto): tensar el injerto al MÁXIMO en extensión completa de 0° (si queda algo flojo producirá retraso extensor severo) e inmovilizar estrictamente en extensión 0° durante 6 semanas antes de iniciar flexión gradual de 30° en 30°.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-atr.png",
                            "Integración entre estabilidad rotuliana, altura de la línea articular y protección del aparato extensor en revisión de rodilla.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Complicaciones mayores y vigilancia posoperatoria en revisión de ATR",
                        "rotulos": ["Infección y necrosis cutánea", "Colgajo gastrocnemio", "Rigidez y rehabilitación"],
                        "puntos": [
                            "La tasa de infección periprotésica tras una revisión de ATR (3–8 %, y hasta 10–15 % en re-revisiones) triplica a la de la ATR primaria; optimizar glucemia, tabaco, nutrición y usar cierre hermético por planos + apósito de presión negativa incisional reduce dehiscencias.",
                            "Ante una necrosis cutánea de espesor completo sobre la cara anterior de la rodilla tras revisión (con o sin exposición del tendón rotuliano o prótesis), NO esperes con curaciones ni coloques un injerto cutáneo directo: interconsulta de inmediato a cirugía reconstructiva para cobertura precoz con colgajo muscular rotacional de GASTROCNEMIO MEDIAL antes de que la prótesis se colonice profundamente.",
                            "La fractura cortical intraoperatoria durante la inserción de vástagos 'press-fit' se previene fresando con cuidado hasta el contacto cortical suave, comprobando la curvatura femoral anterior en la radiografía lateral larga (un vástago recto demasiado largo perfora la cortical anterior del fémur!) y usando vástagos curvos o cortos cementados cuando la anatomía lo exige.",
                            "La rehabilitación posoperatoria busca recuperar precozmente la extensión completa (0°) y una flexión funcional (>=90°–105°), modulando el protocolo si se realizó osteotomía de la tuberosidad tibial (restringir flexión >60°–90° y extensión activa contra resistencia 6 semanas) o reconstrucción del aparato extensor.",
                            "Las revisiones de ATR por causa mecánica clara (aflojamiento aséptico o inestabilidad) logran supervivencias a 10 años del 80–90 % cuando se respeta la fijación zonal de Morgan-Jones y la altura correcta de la línea articular.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-rodilla-aori.svg",
                            "Prevención de complicaciones cutáneas, fracturas de vástago y pautas de rehabilitación diferenciadas en revisión de ATR.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Clasificación AORI", "Pérdida ósea metafisaria", "Reconstrucción zonal", "Constricción típica"],
                    "filas": [
                        ["AORI Tipo 1", "Intacta (<5 mm contenido)", "Cemento + tornillos o autoinjerto", "PS (si colaterales íntegros)"],
                        ["AORI Tipo 2A", "Un cóndilo o una hemimeseta", "Cuñas metálicas / cono + vástago", "PS o VVC/CCK"],
                        ["AORI Tipo 2B", "Ambos cóndilos o ambas mesetas", "Cono/manga metafisaria + vástago", "VVC/CCK (estándar revisión)"],
                        ["AORI Tipo 3", "Masiva + daño inserciones ligam.", "Cono grande / megaprótesis + vástago", "Bisagra rotatoria (RHK)"],
                    ],
                },
                "banderas_rojas": [
                    "Forzar la eversión de la rótula en una rodilla rígida sin realizar rectus snip u osteotomía de la tuberosidad tibial: avulsión catastrófica del tendón rotuliano.",
                    "Elegir un componente femoral demasiado pequeño en revisión y compensar con un inserto tibial grueso: eleva la línea articular >5–8 mm generando inestabilidad en flexión media y dolor anterior.",
                    "Usar un vástago femoral recto largo sin verificar la curvatura anterior del fémur en la radiografía lateral: perforación cortical anterior intraoperatoria.",
                    "Tratar con curaciones simples una necrosis cutánea anterior de espesor completo tras revisión de ATR: alto riesgo de infección profunda; requiere cobertura temprana con gastrocnemio medial.",
                ],
                "perlas": [
                    "Principio de Morgan-Jones: logra fijación estable en al menos 2 de las 3 zonas (en revisión de rodilla típicamente Zona 2 metafisaria con cono/manga + Zona 3 diafisaria con vástago).",
                    "El 'rectus snip' da amplia exposición en rodillas rígidas SIN modificar la rehabilitación; si aún falta exposición, realiza una osteotomía larga de la tuberosidad tibial (6–8 cm).",
                    "Referencia ósea más constante para restaurar la línea articular en revisión: ~25 mm distal al tubérculo del aductor (o ~25–30 mm distal al epicóndilo medial) y ~10–15 mm sobre la cabeza del peroné.",
                    "Ante insuficiencia completa del ligamento colateral medial (LCM), una prótesis VVC/CCK fallará: exige una bisagra rotatoria (RHK).",
                    "La ruptura crónica del tendón rotuliano en ATR se reconstruye con malla sintética de Marlex o aloinjerto extensor tensados al máximo en 0° de extensión, inmovilizando 6 semanas en extensión.",
                ],
            },
            "guion": {
                "entrada": "La cirugía de revisión de rodilla pone a prueba tu método quirúrgico más que casi cualquier otra intervención: no hay anatomía intacta que te guíe, la piel anterior perdona muy poco y cada milímetro de la línea articular cuenta. Hoy vas a dominar la exposición segura sin arrancar el tendón rotuliano, el principio de fijación zonal de Morgan-Jones con conos metafisarios y la escalera exacta de constricción protésica.",
                "puentes": [
                    "Empecemos por la puerta de entrada: cómo respetar las cicatrices previas y aplicar la escalera de exposición segura desde el rectus snip hasta la osteotomía tibial.",
                    "Pasemos al manejo de los defectos óseos con la clasificación AORI y la regla de oro de fijar en al menos dos de las tres zonas de Morgan-Jones.",
                    "Entremos al corazón biomecánico de la revisión: los tres pasos del balance de brechas y cómo restaurar la línea articular usando el tubérculo del aductor.",
                    "Ahora revisemos cómo elegir la constricción mínima necesaria entre PS, VVC y bisagra rotatoria según la integridad del ligamento colateral medial.",
                    "Abordemos dos problemas temibles del compartimento anterior: la rótula delgada y la reconstrucción con malla de Marlex ante ruptura del aparato extensor.",
                    "Cerramos repasando las complicaciones cutáneas y de vástagos, y el manejo posoperatorio que protege la osteointegración.",
                ],
                "cierre": "Guarda esta brújula para toda revisión de rodilla: cuida el tendón rotuliano con rectus snip temprano, fija en Zona 2 y Zona 3, reconstruye la tibia primero sin elevar la línea articular y reserva la bisagra rotatoria para la falla total de los colaterales. Ponlo a prueba en el caso clínico.",
            },
            "guias": [
                {"t": "Morgan-Jones et al. — Zonal Fixation in Revision Total Knee Arthroplasty (Bone Joint J 2015)", "u": "https://pubmed.ncbi.nlm.nih.gov/25628273/"},
                {"t": "Browne JA, Hanssen AD — Reconstruction of Patellar Tendon Disruption After TKA Using Synthetic Mesh (JBJS Am 2011)", "u": "https://pubmed.ncbi.nlm.nih.gov/21776550/"},
                {"t": "Engh GA — Bone Defect Classification (AORI) in Revision Total Knee Arthroplasty (Instr Course Lect / CORR)", "u": "https://pubmed.ncbi.nlm.nih.gov/10599220/"},
                {"t": "AAOS / OrthoInfo — Revision Total Knee Replacement", "u": "https://orthoinfo.aaos.org/en/treatment/revision-total-knee-replacement/"},
            ],
            "tarjetas": [
                card("¿Qué incisión previa debe elegirse cuando un paciente candidato a revisión de ATR tiene múltiples cicatrices longitudinales anteriores?", "La incisión más LATERAL que resulte utilizable (por el predominio vascular medial-a-lateral de la piel anterior de la rodilla), manteniendo puentes cutáneos >=6–7 cm."),
                card("¿Cuál es la ventaja principal del 'rectus snip' durante la exposición de una revisión de ATR rígida?", "Proporciona excelente exposición sin riesgo de avulsión del tendón rotuliano y NO requiere modificar ni retrasar el protocolo de rehabilitación."),
                card("¿Qué caracteriza a los defectos óseos AORI tipo 1, 2A, 2B y 3 en revisión de rodilla?", "1: metáfisis intacta (<5 mm); 2A: pérdida de 1 cóndilo/hemimeseta; 2B: pérdida de ambos cóndilos/mesetas; 3: pérdida metafisaria masiva con daño de inserciones ligamentarias."),
                card("¿Cuáles son las 3 zonas de fijación de Morgan-Jones en revisión de ATR y cuántas deben anclarse como mínimo?", "Zona 1 (epífisis), Zona 2 (metáfisis) y Zona 3 (diáfisis); se requiere fijación sólida en al menos DOS de las tres zonas (en revisión típicamente Zona 2 + Zona 3)."),
                card("¿Qué ventajas ofrecen los conos y mangas metafisarios porosos frente a los aloinjertos estructurales en defectos AORI 2B–3?", "Fijación biológica directa en Zona 2 con tasas de osteointegración >95 %, disponibilidad inmediata y ausencia de reabsorción o fractura de aloinjerto."),
                card("¿Cuál es la consecuencia clínica de elevar la línea articular >5–8 mm durante una revisión de rodilla?", "Pseudo-patela baja, dolor anterior, debilidad del cuádriceps e inestabilidad en flexión media (30°–60°)."),
                card("¿Cuáles son las referencias anatómicas más confiables para reconstruir la altura exacta de la línea articular en revisión de ATR?", "~25 mm distal al tubérculo del aductor (o ~25–30 mm distal al epicóndilo medial) y ~10–15 mm proximal a la punta de la cabeza del peroné."),
                card("¿Cuál es la diferencia fundamental en indicación entre una prótesis VVC/CCK y una bisagra rotatoria (RHK)?", "VVC/CCK se usa ante laxitud parcial de colaterales; la bisagra rotatoria (RHK) está indicada ante insuficiencia COMPLETA del LCM/colaterales, desbalance severo o AORI 3 masivo."),
                card("¿Por qué el aumento de constricción protésica (VVC o RHK) obliga SIEMPRE a utilizar vástagos intramedulares?", "Porque las mayores fuerzas coronales y torsionales se transmiten directamente a la interfaz hueso-implante y provocarían aflojamiento precoz sin vástagos."),
                card("¿Cuál es la técnica quirúrgica de elección para una ruptura crónica del tendón rotuliano tras ATR?", "Reconstrucción con malla sintética de polipropileno (Marlex, técnica de Browne-Hanssen) o aloinjerto completo del aparato extensor, tensados al máximo en 0° de extensión."),
                card("¿Cuál es la conducta ante un botón rotuliano bien fijo sin desgaste severo durante una revisión aséptica de ATR?", "Dejarlo in situ si es compatible con la tróclea femoral para preservar el capital óseo y evitar fracturar la rótula."),
                card("¿Cuál es la cobertura de emergencia ante una necrosis cutánea de espesor completo sobre la cara anterior tras una revisión de ATR?", "Desbridamiento temprano y colgajo muscular rotacional del GASTROCNEMIO MEDIAL (nunca injerto cutáneo directo ni espera prolongada)."),
            ],
            "preguntas": [
                preg("Durante una revisión aséptica de ATR por aflojamiento tibial y femoral, retiras los implantes y encuentras pérdida ósea metafisaria en ambos cóndilos femorales y en toda la meseta tibial medial y lateral (AORI 2B), con ligamentos colaterales parcialmente laxos pero presentes. ¿Qué estrategia cumple el principio de fijación zonal de Morgan-Jones?", ["Conos o mangas metafisarias porosas (Zona 2) + vástagos intramedulares (Zona 3) + articulación constreñida VVC/CCK", "Cementar una prótesis primaria CR directamente sobre el hueso esponjoso residual sin vástagos", "Usar solo cuñas epifisarias sin soporte metafisario ni diafisario", "Artrodesis de rodilla de entrada sin intentar prótesis"], 0, "En AORI 2B, la Zona 1 está destruida; fijar en Zona 2 (conos/mangas) + Zona 3 (vástagos) con constricción VVC logra estabilidad duradera."),
                preg("Al exponer una ATR rígida con 65° de flexión máxima para revisión, notas que al intentar subluxar la rótula el tendón rotuliano comienza a despegar fibras en la tuberosidad tibial. ¿Cuál es el siguiente paso escalonado más seguro?", ["Realizar un corte oblicuo proximal en el tendón cuadricipital ('rectus snip'), y si aún falta exposición, una osteotomía larga de la tuberosidad tibial de 6–8 cm", "Forzar la eversión de la rótula rápidamente hasta que ceda", "Seccionar transversalmente el tendón rotuliano a la mitad y suturarlo al final", "Abortar la cirugía y cerrar"], 0, "El rectus snip (sin alterar la rehabilitación) y la osteotomía larga de TAT evitan la devastadora avulsión del tendón rotuliano."),
                preg("En una revisión de ATR, la brecha en extensión está bien balanceada pero la brecha en flexión a 90° resulta 8 mm más amplia (inestabilidad en flexión). ¿Cuál es la corrección biomecánica correcta?", ["Aumentar la talla anteroposterior del componente femoral (o usar aumentos femorales posteriores / vástago con offset posterior) manteniendo la altura de la línea articular", "Colocar un inserto de polietileno 8 mm más grueso y resecar 8 mm adicionales de fémur distal", "Resecar 6 mm adicionales de tibia proximal", "Bajar dos tallas el componente femoral"], 0, "Aumentar el tamaño/desplazamiento posterior femoral cierra selectivamente la brecha en flexión sin elevar la línea articular ni apretar la extensión."),
                preg("¿Qué hallazgo intraoperatorio durante una revisión de rodilla constituye la indicación más clara para escalar de una prótesis VVC/CCK a una bisagra rotatoria (RHK)?", ["Insuficiencia completa o ausencia del ligamento colateral medial (LCM) con apertura medial incontrolable", "Defecto óseo contenido de 4 mm en la meseta lateral", "Presencia de un botón rotuliano sano", "Edad de 68 años"], 0, "Sin LCM funcional, el poste de una VVC se luxa o sobrecarga hasta romperse; la bisagra rotatoria sustituye mecánicamente la estabilidad colateral."),
                preg("¿Qué referencia ósea constante en la cara medial del fémur distal permite verificar que NO has elevado la línea articular en una revisión de rodilla?", ["Aproximadamente 25 mm distal al tubérculo del aductor (o ~25–30 mm distal al epicóndilo medial)", "A 5 mm distal al trocánter menor", "Al nivel exacto de la cabeza del peroné", "A 60 mm proximal al epicóndilo lateral"], 0, "El tubérculo del aductor suele permanecer intacto incluso en pérdidas óseas severas y se ubica ~25 mm proximal a la línea articular medial."),
                preg("Una paciente de 70 años presenta ruptura crónica del tendón rotuliano 1 año después de una revisión de ATR con retraso extensor de 45°. ¿Cuál es el procedimiento reconstructivo con mayor tasa de éxito?", ["Reconstrucción con malla sintética de polipropileno (Marlex) o aloinjerto completo del aparato extensor, tensada al máximo en extensión completa de 0° e inmovilizada 6 semanas", "Sutura primaria término-terminal simple con nylon", "Movilización pasiva inmediata hasta 120° tras coser la cápsula", "Recambio aislado del inserto de polietileno por uno más grueso"], 0, "La sutura directa fracasa casi siempre en rupturas crónicas de ATR; la malla de Marlex o el aloinjerto tensados en 0° logran ~80–85 % de éxito."),
                preg("Al planificar una revisión de ATR en una rodilla con dos cicatrices previas longitudinales (una medial antigua de 15 años y una lateral más reciente separadas por 4 cm), ¿cuál debes elegir?", ["La incisión más LATERAL (evitando dejar un colgajo cutáneo avascular entre dos incisiones cercanas)", "La incisión más medial", "Una nueva incisión justo en el centro entre ambas", "Una incisión transversal horizontal sobre la rótula"], 0, "La vascularización cutánea de la rodilla corre de medial a lateral; entrar por la cicatriz más lateral preserva la perfusión del colgajo medial."),
                preg("Diez días después de una revisión compleja de ATR, aparece una escara negra de necrosis cutánea de espesor completo de 4×3 cm sobre la cicatriz anterior exponiendo la cápsula suturada. ¿Cuál es la conducta prioritaria?", ["Desbridamiento quirúrgico precoz y cobertura vascularizada inmediata con colgajo muscular de gastrocnemio medial antes de que se infecte profundamente la prótesis", "Dejar cicatrizar por segunda intención con gasas húmedas durante 3 meses", "Aplicar un injerto cutáneo de espesor parcial directamente sobre la cápsula expuesta", "Dar antibiótico oral 10 días y citar en 1 mes"], 0, "La cobertura precoz con gastrocnemio medial salva la prótesis al aportar tejido vascularizado sobre la cara anterior de la rodilla."),
            ],
            "caso": {
                "titulo": "Revisión de ATR con defecto AORI 2B e insuficiencia del LCM",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Operas una revisión aséptica de ATR en una mujer de 73 años con aflojamiento severo en valgo. Al retirar los implantes encuentras pérdida ósea metafisaria en ambos cóndilos femorales y en ambas hemimesetas tibiales (AORI tipo 2B) más una avulsión crónica irrecuperable del ligamento colateral medial (apertura en valgo >15° sin tope alguno). ¿Qué combinación de fijación y constricción protésica seleccionas?",
                        "opciones": [
                            {"t": "Fijación en Zona 2 y Zona 3 mediante conos/mangas metafisarias porosas + vástagos intramedulares, y prótesis en BISAGRA ROTATORIA (RHK) para sustituir la falla completa del LCM", "ok": True, "ir": "n2", "fb": "Elección impecable: los conos + vástagos cumplen Morgan-Jones en AORI 2B y la bisagra rotatoria es obligatoria ante ausencia completa del LCM."},
                            {"t": "Prótesis posteroestabilizada (PS) estándar sin vástagos con relleno de cemento en los defectos", "ok": False, "ir": "n1", "fb": "Fracaso inmediato: una PS sin LCM se luxa en el posoperatorio inmediato y sin soporte metafisario/diafisario se afloja rápidamente."},
                            {"t": "Prótesis VVC/CCK con un inserto de polietileno de 24 mm para 'apretar' el lado medial", "ok": False, "ir": "n1", "fb": "Error biomecánico: un inserto gigante sin LCM intacto eleva la línea articular, sobrecarga el poste central y lleva a rotura del poste o subluxación."},
                        ],
                    },
                    "n2": {
                        "texto": "Al realizar la prueba con los componentes de prueba de la bisagra rotatoria, verificas que la rodilla alcanza 0°–115°, pero notas que la línea articular quedó 10 mm más alta (proximal) de lo normal respecto al tubérculo del aductor y la rótula golpea contra el borde superior del polietileno. ¿Cómo corriges este problema antes de cementar?",
                        "opciones": [
                            {"t": "Añadir aumentos metálicos femorales distales (trasladando el componente femoral hacia distal ~10 mm hasta quedar a ~25 mm del tubérculo del aductor) y bajar el grosor del inserto tibial proporcionalmente", "ok": True, "ir": "fin", "fb": "Corrección maestra: bajas la línea articular a su posición anatómica, eliminas el choque rotuliano y mantienes la estabilidad de las brechas."},
                            {"t": "Dejar la línea articular elevada 10 mm y resecar la mitad inferior de la rótula para que no choque", "ok": False, "ir": "n2", "fb": "Error: mutilar la rótula no resuelve la alteración de la palanca extensora ni la pseudo-patela baja."},
                            {"t": "Colocar un inserto tibial todavía más grueso", "ok": False, "ir": "n2", "fb": "Aumentar el inserto tibial empeoraría todavía más la elevación de la línea articular."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con los aumentos femorales distales, conos metafisarios y vástagos largos, la bisagra rotatoria restaura la línea articular exacta y el recorrido rotuliano suave. La paciente camina el día 1 posoperatorio y alcanza 0°–110° sin dolor ni inestabilidad.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Manejo de infección periprotésica crónica
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rev-ipp-cronica",
            "titulo": "Manejo de infección periprotésica crónica",
            "anio": "R4",
            "bloque": 1,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "DAIR vs recambio en uno o dos tiempos, espaciadores articulados con antibiótico y manejo multidisciplinario",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 68 años presenta una fístula con drenaje seropurulento sobre su prótesis total de rodilla implantada hace 14 meses, con cultivos profundos positivos para Staphylococcus aureus resistente a meticilina (SARM): ¿por qué están contraindicados tanto el DAIR como el recambio en un tiempo, qué protocolo antibiótico local lleva el espaciador articulado y qué confirma que está listo para el segundo tiempo?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La infección periprotésica (IPP) crónica es la complicación más temida y costosa de la cirugía reconstructiva articular, con una mortalidad a 5 años (~20–25 %) superior a la de varios cánceres frecuentes como mama o próstata. Comprender la biología de la biopelícula bacteriana (biofilm), aplicar con exactitud los criterios diagnósticos MSIS/ICM 2018 y elegir rigurosamente entre desbridamiento con retención (DAIR), recambio en un tiempo y recambio en dos tiempos dentro de un equipo multidisciplinario con infectología define el estándar actual del especialista R4.",
                "secciones": [
                    {
                        "h": "1. Biología del biofilm, clasificación temporal y criterios diagnósticos MSIS/ICM 2018",
                        "rotulos": ["Biopelícula (biofilm)", "Aguda vs crónica", "Criterios MSIS 2018"],
                        "puntos": [
                            "El obstáculo biológico que hace incurable a una IPP crónica con antibióticos solos es el BIOFILM (biopelícula): en pocas semanas las bacterias adheridas al metal o polietileno secretan una matriz polimérica extracelular protectora y entran en estado metabólico sésil de baja replicación, volviéndose hasta 1,000 veces más resistentes a los antibióticos sistémicos y a los fagocitos.",
                            "Por esta maduración del biofilm, las infecciones se dividen operativamente en: 1) AGUDA posoperatoria temprana (<3–4 semanas desde la cirugía) o AGUDA hematógena (<3 semanas de síntomas agudos sobre una prótesis previamente sana); y 2) CRÓNICA (>4 semanas de evolución o infección tardía indolente con biofilm maduro). Los gérmenes más frecuentes son Staphylococcus aureus y estafilococos coagulasa negativos (S. epidermidis, ~50–60 % combinados), seguidos de estreptococos, enterococos y bacilos gramnegativos.",
                            "Los criterios validados MSIS / ICM 2018 establecen el diagnóstico de IPP cuando existe AL MENOS UN CRITERIO MAYOR (1: fístula comunicante con la prótesis o visualización directa del implante; o 2: dos cultivos periprotésicos positivos para el mismo microorganismo) O una suma >=6 puntos en los CRITERIOS MENORES (2–5 puntos = no concluyente, requiere datos intraoperatorios).",
                            "Puntuación de criterios menores MSIS 2018 en IPP CRÓNICA: PCR >10 mg/L o dímero D >860 ng/mL (2 pts), VSG >30 mm/h (1 pt), conteo leucocitario sinovial >3,000 células/uL o esterasa leucocitaria ++ (3 pts), alfa-defensina sinovial positiva (3 pts), PMN sinoviales >80 % (2 pts) y PCR sinovial >6.9 mg/L (1 pt). En quirófano suman: histología de corte congelado >5 PMN por campo de alto poder en >=5 campos (3 pts), purulencia franca (3 pts) y un cultivo positivo único (2 pts).",
                            "Nota crucial en IPP AGUDA (<6 semanas posop): debido a la inflamación quirúrgica normal, los umbrales diagnósticos sinoviales son mucho más altos: >10,000 leucocitos/uL y >90 % PMN (la VSG no es útil en fase posoperatoria temprana).",
                        ],
                        "figura": fig_svg(
                            "r4-rev-ipp-cronica.svg",
                            "Algoritmo diagnóstico MSIS 2018 y selección entre DAIR, recambio en 1 tiempo y recambio en 2 tiempos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Desbridamiento, antibióticos y retención del implante (DAIR): límites estrictos",
                        "rotulos": ["Ventana <3–4 semanas", "Recambio modular obligatorio", "Papel de la rifampicina"],
                        "puntos": [
                            "El procedimiento DAIR (Debridement, Antibiotics, and Implant Retention) busca salvar una prótesis bien fija evitando la morbilidad de extraer vástagos osteointegrados, pero su tasa de éxito (~65–80 % en candidatos ideales) cae por debajo del 30 % cuando se indica fuera de criterio.",
                            "Los cuatro requisitos obligatorios para indicar DAIR son: 1) Duración corta de síntomas (<3–4 semanas posoperatorias o <3 semanas en hematógena aguda, antes de que madure el biofilm); 2) Implante completamente bien fijo y alineado; 3) Cobertura de tejidos blandos sana SIN fístula establecida; y 4) Microorganismo sensible a antibióticos con actividad contra biofilm (pésimo resultado en hongos, SARM con fracaso previo o Pseudomonas resistente).",
                            "Regla técnica innegociable durante un DAIR: NUNCA hagas un 'lavado artroscópico' (fracasa casi siempre); debe realizarse artrotomía abierta completa, sinovectomía radical de todos los recesos, toma de al menos 5 muestras profundas de tejido para cultivo (en contenedores separados con instrumental limpio), lavado abundante (>=6–9 L con solución antiséptica diluida) y RECAMBIO OBLIGATORIO de todos los componentes modulares (polietileno tibial/acetabular y cabeza femoral) para eliminar el biofilm oculto detrás del inserto.",
                            "En infecciones estafilocócicas (S. aureus o S. epidermidis sensibles) tratadas con DAIR (implante retenido), la adición de RIFAMPICINA oral (único fármaco con alta penetración y actividad bactericida sobre el biofilm estafilocócico) combinada SIEMPRE con un fármaco compañero (fluoroquinolona, cotrimoxazol o doxiciclina) eleva sustancialmente las tasas de curación. Regla de oro: jamás prescribir rifampicina en monoterapia (genera resistencia en días) ni iniciarla mientras la herida siga drenando.",
                            "Si un primer DAIR fracasa y reaparece la infección, NO repitas un segundo DAIR: pasa directamente a un protocolo de explantación y recambio en dos tiempos.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-atc.png",
                            "Concepto de erradicación total del biofilm mediante explantación e implantación de espaciador articulado cargado con antibiótico.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "3. Recambio en un tiempo vs recambio en dos tiempos: criterios de selección",
                        "rotulos": ["1 tiempo (criterios estrictos)", "2 tiempos (estándar oro)", "Control local de biopelícula"],
                        "puntos": [
                            "El RECAMBIO EN DOS TIEMPOS continúa siendo el estándar de oro más ampliamente utilizado en América y el mundo para la IPP crónica (tasas de erradicación 80–90 %), siendo obligatorio ante: microorganismo desconocido (cultivo negativo), patógenos difíciles de tratar (SARM, enterococos resistentes, hongos como Candida, gramnegativos multirresistentes), fístula crónica, necrosis cutánea/mala cobertura que requiera colgajo, sepsis sistémica o fracaso de cirugía séptica previa.",
                            "El RECAMBIO EN UN TIEMPO (explantación radical + desbridamiento de tipo oncológico + cambio total de campos, batas e instrumental + reimplante inmediato definitivo en la misma anestesia con cemento antibiótico dirigido) ofrece menor morbilidad, menor costo y recuperación más rápida, logrando tasas de erradicación equivalentes (85–90 %) ÚNICAMENTE cuando se cumplen criterios estrictos (Endo-Klinik / ICM): germen aislado preoperatoriamente con alta sensibilidad a antibióticos orales y termoestables en cemento, tejidos blandos sanos sin fístula ni inmunosupresión severa y hueso adecuado para fijación inmediata.",
                            "Regla de muestreo microbiológico en ambos tiempos: al entrar a quirófano suspende la profilaxis antibiótica solo si el paciente no está séptico y todavía no hay germen aislado (si el germen ya está plenamente identificado y tipificado, administra profilaxis normal para proteger los tejidos); toma al menos 5 muestras de membrana interfaz hueso-implante y cápsula, enviándolas a cultivo aerobio, anaerobio (prolongado) y micobacterias/hongos si es cultivo negativo, más sonicación del implante explantado cuando el laboratorio disponga del equipo.",
                            "En IPP con cultivo negativo (~7–15 %, frecuentemente por antibióticos empíricos previos o microorganismos fastidiosos), la secuenciación metagenómica de nueva generación (mNGS) o PCR multiplex de líquido sinovial puede identificar el patógeno oculto, pero el manejo quirúrgico seguro sigue siendo recambio en dos tiempos con cobertura empírica dual (vancomicina + agente anti-gramnegativos).",
                            "En el ensayo aleatorizado multicéntrico OVIVA (NEJM 2019), la terapia antibiótica ORAL de alta biodisponibilidad dirigida por susceptibilidad (tras una fase IV inicial corta de ~7 días) demostró ser no inferior a 6 semanas de terapia IV continua en infecciones osteoarticulares y periprotésicas, disminuyendo complicaciones de catéteres centrales y costos.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-ipp-cronica.svg",
                            "Comparación detallada de indicaciones y resultados entre DAIR, recambio en 1 tiempo y recambio en 2 tiempos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "4. Técnica del recambio en dos tiempos y diseño de espaciadores cargados con antibióticos",
                        "rotulos": ["Espaciador articulado vs estático", "Dosis termoestables en PMMA", "Toxicidad renal (AKI)"],
                        "puntos": [
                            "El Primer Tiempo consiste en: 1) Resección de la fístula y tejido necrótico; 2) Retiro completo de TODOS los componentes metálicos, polietileno y 100 % del cemento previo (cualquier fragmento de cemento retenido mantiene el biofilm); 3) Desbridamiento mecánico radical e irrigación abundante; y 4) Colocación de un espaciador de cemento PMMA cargado con altas dosis de antibióticos locales.",
                            "Elección del espaciador: los espaciadores ARTICULADOS (dinámicos: en cadera vástago metálico recubierto con cemento o moldeado; en rodilla componentes cementados moldeados o prótesis nueva autoclavada/recubierta sin fijación rígida) mantienen la tensión de partes blandas, preservan mejor movilidad articular, facilitan enormemente la exposición en el segundo tiempo y mejoran el confort del paciente. Los espaciadores ESTÁTICOS (bloque fijo de cemento sobre varillas) se reservan para pérdida ósea masiva (AORI 3), ausencia de ligamentos colaterales, ruptura del aparato extensor o defecto cutáneo que requiera colgajo libre/gastrocnemio.",
                            "Fórmula segura de antibióticos en cemento PMMA (deben ser en POLVO, hidrosolubles y TERMOESTABLES para resistir la polimerización exotérmica): combinación dual estándar sinérgica por cada bolsa de 40 g de cemento = 2 a 4 g de VANCOMICINA (cubre grampositivos/SARM) + 2.4 a 3.6 g de TOBRAMICINA o gentamicina (cubre gramnegativos y mejora la elución por porosidad); en infecciones fúngicas añadir anfotericina B o voriconazol en polvo. No superar ~10–15 % del peso en antibiótico en cemento estructural para evitar fractura del espaciador.",
                            "Alerta nefrológica vital: las altas dosis locales de vancomicina y aminoglucósidos eluyen masivamente durante las primeras 48–72 horas y pueden provocar LESIÓN RENAL AGUDA (AKI, incidencia 5–15 %) especialmente si se suman a vancomicina IV y AINE; monitoriza creatinina sérica y niveles valle de vancomicina diariamente en la primera semana.",
                            "Tras 6 semanas de antibióticos dirigidos en conjunto con infectología, se evalúa el momento óptimo del Segundo Tiempo (reimplante): herida completamente seca y sana, tendencia descendente sostenida hacia la normalización de VSG y PCR (hoy muchos centros ya no obligan a 'vacaciones antibióticas' prolongadas ni aspirado rutinario si los marcadores normalizaron limpiamente, aunque ante duda clínica se realiza aspirado previo al reimplante) y toma de cultivos de control intraoperatorios al reimplantar.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-atc.png",
                            "Espaciador articular de cadera cargado con antibiótico de alta elución que preserva longitud y espacio articular entre ambos tiempos.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "5. Manejo multidisciplinario (Equipo IPP) y terapias de rescate/supresión",
                        "rotulos": ["Comité de infecciones", "Supresión antibiótica crónica", "Artrodesis / Girdlestone"],
                        "puntos": [
                            "El manejo de la IPP crónica dentro de un equipo multidisciplinario formal (cirujano de revisión, infectólogo especialista en infecciones osteoarticulares, microbiólogo, cirujano plástico y nutriólogo) mejora objetivamente las tasas de erradicación y reduce la duración de hospitalización y el uso inapropiado de antibióticos.",
                            "La optimización del huésped (clasificación de McPherson: huésped A sano, B comprometido, C severamente inmunocomprometido/malnutrido/diabético descontrolado) es decisiva: mejorar albúmina, HbA1c, suspender tabaco y corregir enfermedad vascular antes del reimplante reduce la reinfección.",
                            "¿Qué hacer cuando un paciente anciano, muy frágil o con altísimo riesgo anestésico NO es candidato a un recambio en dos tiempos pero mantiene la prótesis fija? En casos seleccionados con un germen susceptible a un antibiótico oral bien tolerado (doxiciclina, cotrimoxazol o cefadroxilo), la TERAPIA ANTIBIÓTICA SUPRESORA CRÓNICA (tras un DAIR o control inicial) busca mantener la infección dormida sin curarla, aceptando toxicidad acumulada y vigilancia periódica.",
                            "Cuando fracasan múltiples recambios en dos tiempos (infección persistente refractaria, pérdida masiva del aparato extensor o huésped tipo C inviable), las cirugías de salvamento definitivas salvan la vida y eliminan el dolor séptico: en rodilla la ARTRODESIS DE RODILLA (con clavo intramedular largo modular o fijador externo circular), en cadera la artroplastia de resección de GIRDLESTONE (extracción definitiva dejando cadera colgante con acortamiento de 4–6 cm pero indolora y libre de metal) y, ante sepsis incontrolable o isquemia crítica, la amputación transfemoral.",
                            "En el reimplante del segundo tiempo, añadir antibiótico profiláctico de dosis baja (1 g de vancomicina o tobramicina por bolsa de 40 g) en el cemento de fijación definitiva (sin debilitar las propiedades mecánicas) aporta protección local adicional contra la recolonización.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-ipp-cronica.svg",
                            "Opciones de salvamento definitivo (artrodesis, Girdlestone, supresión) y factores pronósticos del huésped (McPherson).",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Prevención de reinfección tras el segundo tiempo y seguimiento a largo plazo",
                        "rotulos": ["Antibiótico oral extendido", "Cicatrización y cobertura", "Vigilancia a 2 años"],
                        "puntos": [
                            "Ensayos clínicos aleatorizados recientes (como el ensayo de Frank et al. en JBJS) mostraron que añadir un ciclo corto de antibióticos ORALES dirigidos (usualmente 3 meses tras un segundo tiempo de reimplante en pacientes de alto riesgo) redujo significativamente la tasa de reinfección temprana, aunque su indicación se individualiza con infectología sopesando toxicidad y microbiota.",
                            "Cuando los cultivos tomados durante el segundo tiempo (en un paciente que parecía curado) crecen inesperadamente positivos ('cultivos positivos inesperados'): un solo cultivo positivo por un contaminante común suele vigilarse, pero >=2 cultivos positivos para el mismo patógeno exigen un ciclo formal de tratamiento dirigido (6 semanas +/- rifampicina) en coordinación con infectología.",
                            "En rodillas con múltiples cirugías previas y piel tensa o cicatricial adherida, planificar preventivamente con cirugía plástica un colgajo muscular de gastrocnemio medial al momento del primer o segundo tiempo evita dehiscencias que arruinan todo el esfuerzo reconstructivo.",
                            "Tras completar el recambio en dos tiempos, el éxito se define por la ausencia de reinfección, herida intacta y preservación del implante a un mínimo de 1 a 2 años (criterios de consenso Delphi de Díaz-Ledezma).",
                            "Acompañar emocionalmente al paciente durante los meses con espaciador —explicando con claridad que el objetivo es erradicar definitivamente la infección antes de implantar la prótesis final— reduce la depresión y mejora la adherencia al tratamiento antibiótico.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-atc.png",
                            "Transición ordenada desde el control infeccioso con espaciador articulado hacia el reimplante definitivo seguro.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Estrategia IPP", "Indicación estricta", "Gesto técnico obligado", "Tasa de éxito esperada"],
                    "filas": [
                        ["DAIR", "Aguda <3–4 sem, fija, sin fístula", "Artrotomía + recambio modular + rifamp.", "~65–80 % en candidatos ideales"],
                        ["Recambio 1 tiempo", "Crónica germen sensible, sin fístula, sano", "Desbrid. oncológico + cambio total campos", "~85–90 % en centros expertos"],
                        ["Recambio 2 tiempos", "Crónica, fístula, SARM, cultivo -, mala piel", "Explantar todo + espaciador PMMA + 6 s ATB", "~80–90 % (estándar de oro)"],
                        ["Salvamento / Supresión", "Falla múltiple o huésped C inoperable", "Artrodesis, Girdlestone o ATB oral supresor", "Control séptico y alivio dolor"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar un DAIR o lavado artroscópico en una IPP crónica (>4 semanas) con fístula comunicante: el biofilm maduro garantiza fracaso >75–85 %.",
                    "Prescribir rifampicina en monoterapia o con la herida aún drenando en una infección estafilocócica: induce resistencia bacteriana rápida e irreversible.",
                    "No monitorizar la función renal (creatinina) durante la primera semana tras implantar un espaciador de cemento con altas dosis de vancomicina y tobramicina: riesgo de lesión renal aguda severa.",
                    "Dejar restos de cemento antiguo dentro del canal femoral o acetabular durante el primer tiempo: perpetúa el biofilm y provoca reinfección del segundo tiempo.",
                ],
                "perlas": [
                    "Criterios mayores MSIS 2018 (basta 1 para confirmar IPP): fístula comunicante con la prótesis o 2 cultivos profundos positivos para el mismo germen.",
                    "Umbrales sinoviales de IPP crónica: >3,000 leucocitos/uL y >80 % PMN; en aguda (<6 sem): >10,000 leucocitos/uL y >90 % PMN.",
                    "En DAIR el recambio de todos los componentes modulares (polietileno y cabeza) es OBLIGATORIO, y la rifampicina (siempre combinada) ataca el biofilm estafilocócico.",
                    "Fórmula típica de espaciador PMMA por bolsa de 40 g: 2–4 g de vancomicina + 2.4–3.6 g de tobramicina/gentamicina en polvo termoestable.",
                    "El ensayo OVIVA (NEJM 2019) demostró que los antibióticos orales dirigidos de alta biodisponibilidad son no inferiores a la terapia IV prolongada tras la fase inicial.",
                ],
            },
            "guion": {
                "entrada": "La infección periprotésica crónica es el mayor desafío humano, microbiológico y quirúrgico de la cirugía articular. Aquí no basta con lavar y dar antibiótico: peleas contra un biofilm maduro que exige estrategia militar y trabajo estrecho con infectología. Hoy vas a dominar los criterios MSIS 2018, los límites estrictos del DAIR, cuándo elegir uno o dos tiempos y cómo formular un espaciador seguro.",
                "puentes": [
                    "Empecemos por el enemigo biológico: cómo madura el biofilm y cómo aplicar paso a paso la puntuación MSIS 2018 en infección aguda frente a crónica.",
                    "Revisemos cuándo se puede rescatar una prótesis con DAIR, por qué el recambio del polietileno es obligatorio y cómo usar correctamente la rifampicina.",
                    "Comparemos ahora el recambio en un tiempo frente al estándar de oro en dos tiempos, integrando el impacto del ensayo OVIVA sobre antibióticos orales.",
                    "Entremos al detalle técnico del primer tiempo: cómo fabricar un espaciador articulado con dosis termoestables de vancomicina y tobramicina sin lesionar el riñón.",
                    "Analicemos el manejo en equipo multidisciplinario y los recursos de salvamento definitivo como la artrodesis de rodilla, el Girdlestone y la supresión crónica.",
                    "Cerramos con el paso al segundo tiempo, el manejo de cultivos positivos inesperados y la vigilancia a dos años.",
                ],
                "cierre": "Llévate estas reglas que salvan articulaciones y vidas: nunca hagas DAIR sobre una fístula crónica, retira hasta el último gramo de cemento antiguo en el primer tiempo, combina siempre antibióticos termoestables en el espaciador vigilando la creatinina y decide siempre junto a infectología. Resuelve el caso clínico ahora.",
            },
            "guias": [
                {"t": "Parvizi et al. — 2018 Definition of Periprosthetic Hip and Knee Infection (MSIS/ICM, J Arthroplasty 2018)", "u": "https://pubmed.ncbi.nlm.nih.gov/29685413/"},
                {"t": "Li HK et al. — Oral versus Intravenous Antibiotics for Bone and Joint Infection (OVIVA Trial, NEJM 2019)", "u": "https://pubmed.ncbi.nlm.nih.gov/30699315/"},
                {"t": "ICM Philadelphia 2018 — International Consensus on Orthopedic Infections (Hip & Knee Section)", "u": "https://pubmed.ncbi.nlm.nih.gov/30343967/"},
                {"t": "IDSA Clinical Practice Guidelines — Diagnosis and Management of Prosthetic Joint Infection (Osmon et al., CID 2013)", "u": "https://pubmed.ncbi.nlm.nih.gov/23223583/"},
            ],
            "tarjetas": [
                card("¿Cuáles son los dos criterios MAYORES de MSIS 2018 que confirman por sí solos una infección periprotésica?", "1) Fístula comunicante con la prótesis; o 2) Dos cultivos periprotésicos positivos para el mismo microorganismo."),
                card("¿Cuál es el umbral de leucocitos y PMN sinoviales para IPP crónica vs IPP aguda (<6 semanas)?", "Crónica: >3,000 leucos/uL y >80 % PMN; Aguda (<6 sem): >10,000 leucos/uL y >90 % PMN."),
                card("¿Qué hace que una IPP crónica sea incurable solo con antibióticos o lavado simple?", "La formación de un BIOFILM (biopelícula) maduro sobre el metal/polietileno donde las bacterias sésiles resisten hasta 1,000 veces más a los antibióticos."),
                card("¿Cuáles son las condiciones obligatorias para indicar un procedimiento DAIR?", "Infección aguda (<3–4 sem posop o <3 sem hematógena), implante bien fijo, tejidos blandos sanos SIN fístula y germen sensible."),
                card("¿Qué dos reglas son obligatorias respecto al uso de rifampicina en IPP estafilocócica con implante retenido?", "1) NUNCA usarla en monoterapia (siempre combinada para evitar resistencia rápida); 2) Iniciarla solo cuando la herida esté seca y sin drenaje."),
                card("¿En qué escenarios está estrictamente indicado el recambio en DOS TIEMPOS (y contraindicado el recambio en 1 tiempo)?", "Fístula crónica, SARM/hongos/organismos resistentes, cultivo negativo, mala cobertura cutánea o fracaso de cirugía séptica previa."),
                card("¿Qué ventaja tiene un espaciador ARTICULADO frente a uno ESTÁTICO durante un recambio en dos tiempos?", "Mantiene la movilidad y longitud de tejidos blandos, mejora la función durante el intervalo y facilita la exposición quirúrgica en el segundo tiempo."),
                card("¿Cuándo se prefiere un espaciador ESTÁTICO en una IPP de rodilla?", "En pérdida ósea masiva (AORI 3), ausencia de ligamentos colaterales, ruptura del aparato extensor o defecto cutáneo que requiera colgajo."),
                card("¿Qué dosis típica de antibióticos termoestables en polvo se mezcla por cada bolsa de 40 g de cemento PMMA en un espaciador?", "2 a 4 g de vancomicina + 2.4 a 3.6 g de tobramicina o gentamicina (vigilando función renal por riesgo de lesión renal aguda)."),
                card("¿Qué demostró el ensayo clínico aleatorizado OVIVA (NEJM 2019) en infecciones osteoarticulares y periprotésicas?", "Que la terapia antibiótica ORAL dirigida de alta biodisponibilidad (tras ~7 días iniciales IV) es no inferior a 6 semanas de terapia IV continua."),
                card("¿Qué cirugía de salvamento se indica en una IPP de cadera refractaria a múltiples recambios en un paciente sin opción de reimplante?", "Artroplastia de resección de Girdlestone (extracción total definitiva sin implante metálico, logrando control séptico y cadera colgante indolora)."),
                card("¿Qué cirugía de salvamento se indica en una IPP de rodilla refractaria múltiple o con destrucción irreversible del aparato extensor?", "Artrodesis de rodilla (con clavo intramedular largo modular o fijador externo circular)."),
            ],
            "preguntas": [
                preg("Un paciente de 68 años acude con una fístula productiva sobre su ATR implantada hace 15 meses; los cultivos profundos aíslan SARM. ¿Cuál es el tratamiento quirúrgico estándar de oro?", ["Recambio en dos tiempos: explantación total, desbridamiento radical, espaciador con vancomicina/tobramicina, 6 semanas de antibiótico dirigido y reimplante al erradicar infección", "Lavado artroscópico y 14 días de cefalexina oral", "DAIR con retención de todos los componentes metálicos", "Recambio en un tiempo inmediato"], 0, "Una IPP crónica (>4 sem) con fístula y SARM tiene biofilm maduro y contraindicación absoluta para DAIR o 1 tiempo; el recambio en 2 tiempos es el estándar."),
                preg("Una mujer de 64 años presenta súbitamente fiebre de 38.6 °C y derrame tenso en su ATR de hace 4 años (previamente asintomática y bien fija) a las 48 horas de una celulitis dental; el aspirado muestra 38,000 leucos/uL, 94 % PMN y S. aureus sensible a meticilina, piel sana sin fístula. ¿Cuál es la intervención quirúrgica adecuada?", ["DAIR abierto de urgencia con sinovectomía radical, recambio OBLIGATORIO del inserto de polietileno y antibiótico dirigido incluyendo rifampicina combinada", "Observación con antibióticos orales sin entrar a quirófano", "Artrodesis inmediata de rodilla", "Lavado artroscópico sin cambiar el polietileno"], 0, "Infección hematógena aguda (<3 sem de síntomas, 48 h), implante fijo, buena piel y germen sensible es la indicación ideal de DAIR abierto + recambio modular."),
                preg("Durante la fabricación de un espaciador articulado de cadera para el primer tiempo de una IPP por SARM, ¿qué propiedad física deben cumplir los antibióticos añadidos al cemento PMMA y qué complicación sistémica debes vigilar en la primera semana?", ["Deben ser en polvo, hidrosolubles y termoestables (ej. vancomicina + tobramicina), vigilando creatinina sérica por riesgo de lesión renal aguda (AKI)", "Deben añadirse en solución líquida para ablandar el cemento, sin riesgo sistémico", "Debe usarse rifampicina en polvo dentro del PMMA porque endurece mejor el cemento", "Solo se requiere 0.1 g por bolsa sin vigilar riñón"], 0, "La rifampicina impide polimerizar el PMMA; los antibióticos en polvo termoestables eluyen en altas concentraciones y pueden inducir AKI en la primera semana."),
                preg("¿En qué situación está formalmente indicado un recambio en UN TIEMPO en lugar de dos tiempos en una IPP crónica?", ["Paciente inmunocompetente, tejidos blandos sanos SIN fístula, buen capital óseo y microorganismo identificado preoperatoriamente de alta sensibilidad antibiótica en un centro con experiencia", "Paciente con fístula crónica, inmunosupresión y cultivo negativo", "Infección fúngica por Candida albicans", "Falla previa de dos recambios en dos tiempos"], 0, "El recambio en 1 tiempo exige germen conocido sensible, piel sana sin fístula y huésped adecuado; con fístula, hongos o cultivo negativo se hace 2 tiempos."),
                preg("Según el ensayo clínico aleatorizado OVIVA (NEJM 2019), ¿qué cambió en el tratamiento antibiótico de las infecciones periprotésicas y osteoarticulares complejas?", ["Demostró que la terapia antibiótica ORAL de alta biodisponibilidad dirigida por cultivo es no inferior a 6 semanas de terapia IV continua tras una fase inicial breve", "Demostró que 5 días de antibiótico bastan para curar toda IPP", "Prohibió el uso de vancomicina en espaciadores", "Demostró que los antibióticos sustituyen a la cirugía en IPP crónica"], 0, "OVIVA demostró no inferioridad de antibióticos orales bien seleccionados frente a IV prolongada, reduciendo complicaciones de catéteres y estancia."),
                preg("¿Qué hallazgo en un corte congelado intraoperatorio de membrana periprotésica suma 3 puntos como criterio menor en MSIS 2018?", ["Más de 5 neutrófilos (PMN) por campo de alto poder (400×) en al menos 5 campos diferentes", "Presencia de 1 linfocito aislado", "Presencia exclusiva de partículas de polietileno sin PMN", "Hueso trabecular normal"], 0, "La histología aguda (>5 PMN/campo de alto poder en >=5 campos) es uno de los criterios intraoperatorios más específicos de IPP."),
                preg("Un paciente de 62 años con IPP de rodilla ha fallado a tres recambios en dos tiempos por infección polimicrobiana resistente y presenta destrucción completa del tendón rotuliano y pérdida ósea masiva AORI 3. ¿Cuál es la cirugía de salvamento más confiable para erradicar el dolor séptico y permitirle caminar?", ["Artrodesis de rodilla (con clavo intramedular largo modular o fijador externo circular tras desbridamiento radical)", "Un cuarto recambio con prótesis primaria CR", "DAIR artroscópico", "Colocar una bisagra sin reconstruir el tendón rotuliano"], 0, "Ante infección refractaria múltiple y pérdida del aparato extensor, la artrodesis de rodilla ofrece control definitivo de la infección y marcha estable sin dolor."),
                preg("¿Por qué está contraindicado usar rifampicina en polvo mezclada dentro del cemento acrílico (PMMA) de un espaciador?", ["Porque la rifampicina inhibe la polimerización del PMMA impidiendo que el cemento fragüe y adquiera resistencia mecánica", "Porque la rifampicina no actúa contra Staphylococcus", "Porque vuelve radiopaco el cemento", "Porque cuesta más que la prótesis"], 0, "La rifampicina interfiere químicamente con los radicales libres de polimerización del PMMA y deja un cemento blando inservible; se administra por vía sistémica combinada."),
            ],
            "caso": {
                "titulo": "IPP crónica de rodilla por SARM con fístula comunicante",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 69 años diabético (HbA1c 7.4 %) con una ATR implantada hace 16 meses que desde hace 3 meses presenta dolor creciente y una fístula con drenaje seropurulento sobre la cicatriz medial. Los cultivos profundos por artrocentesis aislaron Staphylococcus aureus resistente a meticilina (SARM). La prótesis tiene defecto óseo moderado (AORI 2A) y aparato extensor intacto. ¿Cuál es la conducta terapéutica correcta?",
                        "opciones": [
                            {"t": "Indicar recambio en dos tiempos: explantación total de prótesis y cemento, resección de la fístula, desbridamiento radical, espaciador articulado cargado con vancomicina + tobramicina y 6 semanas de terapia dirigida con infectología", "ok": True, "ir": "n2", "fb": "Estándar de oro absoluto: la presencia de fístula (criterio mayor MSIS), cronicidad (>4 sem) y SARM obligan a recambio en dos tiempos con espaciador articulado."},
                            {"t": "Realizar DAIR abierto con recambio de polietileno y dar rifampicina sola por 6 semanas", "ok": False, "ir": "n1", "fb": "Triple error crítico: fístula crónica con SARM tiene fracaso altísimo con DAIR, y la rifampicina jamás se da en monoterapia ni con herida abierta."},
                            {"t": "Realizar recambio en un tiempo inmediato para evitar dos cirugías", "ok": False, "ir": "n1", "fb": "Contraindicado: fístula crónica activa y patógeno difícil (SARM) son contraindicaciones formales del recambio en 1 tiempo."},
                        ],
                    },
                    "n2": {
                        "texto": "Al cuarto día posoperatorio tras colocar el espaciador con 3 g de vancomicina + 3.6 g de tobramicina por bolsa de cemento y vancomicina IV sistémica, notas que la creatinina sérica subió de 0.9 a 2.1 mg/dL y el nivel valle de vancomicina está en 28 ug/mL. ¿Qué complicación está ocurriendo y cómo actúas en equipo con infectología?",
                        "opciones": [
                            {"t": "Lesión renal aguda (AKI) por nefrotoxicidad sumada (elución local de vancomicina/tobramicina del espaciador + vancomicina IV); ajustar inmediatamente el antibiótico sistémico (ej. cambiar a daptomicina o linezolid según antibiograma), hidratar y suspender AINE/nefrotóxicos", "ok": True, "ir": "fin", "fb": "Excelente manejo integral: la elución masiva de las primeras 72–96 h puede causar AKI; detectar pronto y rotar el esquema sistémico con infectología revierte el daño renal sin retirar el espaciador."},
                            {"t": "Retirar el espaciador hoy mismo en quirófano de urgencia sin cambiar los medicamentos IV", "ok": False, "ir": "n2", "fb": "Prematuro e innecesario en la gran mayoría de los casos; ajustar la terapia sistémica e hidratación resuelve la AKI en días."},
                            {"t": "Aumentar la dosis de vancomicina IV y añadir ketorolaco para el dolor", "ok": False, "ir": "n2", "fb": "Empeoraría gravemente la insuficiencia renal aguda hasta requerir diálisis."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Al cambiar a daptomicina sistémica e hidratación controlada, la creatinina normaliza a 1.0 mg/dL en 5 días. A las 8 semanas con herida impecable y PCR/VSG normalizadas, realizas el segundo tiempo con prótesis de revisión VVC + vástagos, logrando erradicación completa a los 2 años.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Fracturas periprotésicas complejas y salvamento
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rev-fracturas-periprotesicas",
            "titulo": "Fracturas periprotésicas complejas y salvamento",
            "anio": "R4",
            "bloque": 1,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Clasificación UCS, osteosíntesis con placas/cables vs revisión de vástago, artrodesis y reemplazo femoral total",
            "minutos": 19,
            "preguntaInicial": "Una mujer de 79 años con ATC derecha y ATR ipsilateral sufre caída desde su altura y llega con una fractura espiral desplazada en la diáfisis femoral justo entre la punta del vástago femoral cementado (aflojado con pérdida del manto de cemento) y el componente femoral de su prótesis de rodilla: ¿cómo clasifica el Sistema Unificado (UCS) esta lesión y por qué una placa corta que deje hueso libre entre ambos implantes está condenada al fracaso?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El crecimiento exponencial de las artroplastias y el envejecimiento poblacional han convertido a las fracturas periprotésicas complejas en una de las urgencias quirúrgicas de mayor mortalidad (~15–20 % al año, comparable a la fractura de cadera geriátrica) y complejidad técnica del hospital moderno. El residente de cuarto año debe dominar el Sistema Unificado de Clasificación (UCS), distinguir sin fallar un implante estable de uno aflojado, resolver fracturas interprotésicas evitando concentradores de estrés ('stress risers') y conocer cuándo escalar al reemplazo femoral proximal o total.",
                "secciones": [
                    {
                        "h": "1. Sistema Unificado de Clasificación (UCS) de fracturas periprotésicas",
                        "rotulos": ["Principio UCS (Duncan)", "Tipos A, B, C, D, E y F", "Regla de oro: ¿implante fijo?"],
                        "puntos": [
                            "El Sistema Unificado de Clasificación (UCS, Duncan y Haddad, 2014) extiende la lógica clásica de la clasificación de Vancouver (cadera) a TODAS las articulaciones protésicas (cadera, rodilla, hombro, codo y tobillo) mediante un código alfanumérico universal basado en tres preguntas: 1) ¿Dónde está la fractura respecto al implante?; 2) ¿El implante está FIJO o AFLOJADO?; y 3) ¿Cuál es la calidad del hueso huésped remanente?",
                            "Categorías anatómicas UCS: Tipo A (apofisaria: ej. trocánter mayor AG o menor AL, o epicóndilo); Tipo B (alrededor del lecho del implante o justo en su punta: B1 = implante FIJO + buen hueso; B2 = implante AFLOJADO + buen hueso; B3 = implante AFLOJADO + pérdida ósea grave o conminución osteoporótica severa); Tipo C (muy distal/lejos del implante, tratable como fractura convencional sin tocar la prótesis); Tipo D (fractura INTERPROTÉSICA en un hueso situado entre dos prótesis, ej. fémur entre ATC y ATR); Tipo E (fractura simultánea de AMBOS huesos de una articulación protésica, ej. acetábulo + fémur); y Tipo F (fractura de una superficie articular no reemplazada que articula con una hemiartroplastia, ej. acetábulo tras bipolar).",
                            "La pregunta diagnóstica más trascendental en una fractura tipo B es diferenciar B1 (implante fijo -> osteosíntesis ORIF) de B2 (implante aflojado -> REVISIÓN de vástago): ¡trampa clínica clásica!: entre el 20 % y el 35 % de las fracturas clasificadas inicialmente como B1 en radiografía tienen un vástago realmente AFLOJADO en quirófano (especialmente en vástagos cementados pulidos sin collar tipo Exeter/CPT donde la ruptura del manto de cemento produce inestabilidad aunque parezcan en su sitio).",
                            "Claves para detectar aflojamiento oculto antes de operar: historia de dolor de muslo previo a la caída, radiografías previas con osteólisis, fractura del manto de cemento, desplazamiento del trocánter menor rompiendo el soporte del calcar medial (en vástagos no cementados en cuña) y prueba directa de estabilidad del vástago en quirófano (abrir la articulación y comprobar si el vástago se mueve al girar/traccionar si existe cualquier duda).",
                            "Tratar una fractura B2 con placa y cables solos sin revisar el vástago aflojado tiene tasas de falla mecánica y pseudoartrosis del 30–50 %; en cambio, revisar el vástago a un vástago largo cónico estriado de fijación distal logra consolidación >90 % y carga inmediata.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-fracturas-ucs.svg",
                            "Sistema Unificado de Clasificación (UCS tipos A–F) y decisiones entre osteosíntesis, revisión de vástago y salvamento.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Fracturas periprotésicas de cadera: B1, B2, B3 y fracturas acetabulares",
                        "rotulos": ["Placa + cables en B1", "Vástago cónico estriado en B2", "Megaprótesis PFR en B3 anciano"],
                        "puntos": [
                            "UCS Tipo A (trocánter mayor AG): si el desplazamiento es <2 cm y la cadera está estable se trata conservadoramente con carga protegida; si hay desplazamiento >2 cm, inestabilidad o dolor abductor severo se fija con placa trocantérica en garra y cables. En tipo AL (trocánter menor): verificar SIEMPRE que no involucre el calcar medial desestabilizando un vástago no cementado (lo cual la convierte en una B2!).",
                            "UCS Tipo B1 (vástago indudablemente fijo): osteosíntesis con placa bloqueada lateral larga específica para periprotésicas, logrando fijación proximal con tornillos monocorticales bloqueados + accesorios de fijación bicortical tangencial ('locking attachment plate' que rodea el vástago) + cables/cerclajes, y al menos 8 corticales (4 tornillos bicorticales) distales a la fractura. Si la cortical medial está conminuta o hay mala calidad ósea, añadir un aloinjerto cortical estructural medial/anterior ('strut allograft') o doble placa ortogonal para evitar falla en varo.",
                            "UCS Tipo B2 (vástago aflojado, buen capital óseo): el estándar de oro es REVISIÓN del vástago a un vástago largo cónico estriado modular de titanio que puentee la fractura al menos 2 diámetros corticales (~4–6 cm) distal al trazo más bajo, reduciendo y fijando los fragmentos proximales alrededor del vástago con cables de cerclaje.",
                            "UCS Tipo B3 (vástago aflojado + hueso proximal destruido o osteopenia extrema): en pacientes jóvenes se puede reconstruir con aloinjerto compuesto (APC) o vástago largo + strut allograft para preservar stock óseo; en pacientes ancianos (>75–80 años) con baja reserva biológica y necesidad de carga total inmediata para sobrevivir, el REEMPLAZO FEMORAL PROXIMAL (megaprótesis tumoral/modular) acorta el tiempo quirúrgico y permite deambulación inmediata (usando copa de doble movilidad por el alto riesgo de luxación ~15–20 %).",
                            "Las fracturas periprotésicas del acetábulo (intraoperatorias durante la impactación de copas 'press-fit' o traumáticas tardías): si la copa queda estable y la columna posterior está intacta basta carga protegida; si la copa está inestable o hay fractura desplazada de la columna posterior, requiere fijación con placa posterior de reconstrucción (vía Kocher-Langenbeck) + copa de revisión multiorificio o cup-cage.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-vancouver.png",
                            "Estabilización de fractura periprotésica femoral mediante vástago cónico estriado largo de fijación distal, cerclajes y placa lateral.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "3. Fracturas periprotésicas de rodilla: fémur distal, tibia y rótula",
                        "rotulos": ["Supracondíleas (Rorabeck/Lewis)", "Placa bloqueada vs clavo retrógrado", "DFR en anciano conminuto"],
                        "puntos": [
                            "Las fracturas supracondíleas de fémur por encima de una ATR son las fracturas periprotésicas de rodilla más frecuentes (~0.5–2.5 %, factor de riesgo clásico: muesca cortical anterior 'notching' >3 mm durante la ATR primaria). En fracturas con prótesis bien fija y hueso distal suficiente para fijación (UCS B1 / Su tipo I–II), las dos opciones estándar con resultados equivalentes son la PLACA BLOQUEADA LATERAL DE FÉMUR DISTAL (técnica mínimamente invasiva preservando biología, ideal en prótesis con caja cerrada o si hay prótesis de cadera arriba) y el CLAVO INTRAMEDULAR RETRÓGRADO (requiere comprobar primero que el diseño de la ATR tenga caja intercondílea abierta suficientemente ancha —'open box'— y ausencia de vástago ipsilateral proximal).",
                            "En fracturas supracondíleas muy bajas (distales al reborde anterior del componente femoral, Su tipo III) con conminución extrema osteoporótica donde ni siquiera entran 2 tornillos en el fragmento distal, o cuando el componente femoral está aflojado (UCS B2–B3), las dos alternativas modernas son: 1) Doble placa (lateral + medial) si es reconstruible en un paciente más joven con prótesis fija; o 2) REEMPLAZO FEMORAL DISTAL (DFR, megaprótesis en bisagra rotatoria) en ancianos con hueso destruido o prótesis floja, permitiendo carga total inmediata el día 1.",
                            "Las fracturas periprotésicas de la TIBIA proximal (clasificación de Felix I–IV) son menos frecuentes pero muy delicadas: cuando la meseta está floja (tipo IB/IIB) exigen revisión con vástago largo tibial + conos metafisarios; las fracturas de la tuberosidad tibial (tipo IV) comprometen el aparato extensor y exigen fijación estable + protección en extensión.",
                            "Las fracturas periprotésicas de la RÓTULA (clasificación de Ortiguera y Berry): Tipo I (aparato extensor íntegro y botón fijo -> manejo CONSERVADOR con inmovilizador en extensión 4–6 sem); Tipo II (ruptura del aparato extensor -> reparación quirúrgica/fijación); y Tipo III (botón aflojado -> si queda >=10 mm de hueso sano, revisión/pateloplastia; si <10 mm, escisión del botón y preservación del caparazón óseo). Recordatorio: la osteosíntesis de fracturas rotulianas periprotésicas tiene altísima tasa de complicaciones y pseudoartrosis (~40–50 %), por lo que el manejo conservador en tipo I es obligatorio.",
                            "La osteosíntesis moderna con técnica 'nail-plate' (combinación de clavo retrógrado + placa lateral enlazada con tornillos a través del clavo) permite carga total inmediata en fracturas supracondíleas periprotésicas osteoporóticas muy frágiles del adulto mayor.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-fracturas-ucs.svg",
                            "Algoritmo de fracturas periprotésicas de fémur distal, tibia y rótula y criterios para megaprótesis DFR.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "4. Fracturas interprotésicas (UCS tipo D) y prevención del concentrador de estrés",
                        "rotulos": ["UCS Tipo D", "Regla de solapamiento", "Evitar 'stress riser'"],
                        "puntos": [
                            "Una fractura INTERPROTÉSICA (UCS tipo D, entre una ATC y una ATR en el mismo fémur) combina hueso cortical sumamente osteoporótico, irrigación endostal comprometida por dos implantes y enormes brazos de palanca mecánicos.",
                            "Regla biomecánica innegociable en fracturas interprotésicas y en cualquier placa periprotésica: NUNCA dejes un segmento corto de hueso desprotegido entre el extremo de una placa y la punta de una prótesis (ni entre dos vástagos rígidos cercanos sin puentear), porque ese espacio actúa como un concentrador extremo de estrés ('stress riser') que provoca una nueva fractura en semanas.",
                            "Si ambos implantes (ATC y ATR) están FIJOS: realizar fijación puente con una PLACA BLOQUEADA LATERAL LARGA que abarque TODO el fémur, SOLAPANDO proximalmente el vástago de cadera (mínimo 2 diámetros corticales con cables + tornillos monocorticales/tangenciales) y llegando distalmente hasta los cóndilos femorales sobre la prótesis de rodilla (a menudo suplementada con placa anterior o medial en hueso muy osteoporótico).",
                            "Si el vástago de cadera está aflojado y la rodilla está fija: revisar el vástago femoral a un vástago cónico largo que puentee la fractura + placa lateral que solape el nuevo vástago hasta la rodilla (evitando dejar puente libre sobre la ATR).",
                            "Si AMBOS implantes están aflojados o el fémur remanente es una cáscara osteoporótica irreconstructible tras múltiples fallos: el procedimiento definitivo de salvamento es el REEMPLAZO FEMORAL TOTAL (TFR, Total Femur Replacement), que elimina de golpe todas las interfaces fracturadas y permite bipedestación precoz.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-vancouver.png",
                            "Puenteo mecánico seguro sin concentradores de estrés entre prótesis proximales y distales.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "5. Salvamento extremo: reemplazo femoral total, artrodesis y manejo ortogeriátrico",
                        "rotulos": ["Reemplazo femoral total", "Mortalidad comparable a cadera", "Cirugía <48 h y carga precoz"],
                        "puntos": [
                            "El reemplazo femoral total (TFR) es una cirugía de salvamento mayor reservada para pérdida ósea femoral pan-diafisaria catastrófica (fracturas interprotésicas irreconstructibles, múltiples revisiones fallidas o tumores extensos): permite conservar la extremidad y la marcha asistida en pacientes que de otro modo sufrirían desarticulación de cadera, pero conlleva tasas elevadas de luxación de cadera (prevenible con copa de doble movilidad y reinserción cuidadosa de abductores al cuerpo proximal) e infección (~15–25 %).",
                            "Estudios poblacionales muestran que la mortalidad a 1 año tras una fractura periprotésica femoral en ancianos oscila entre 15 % y 22 %, prácticamente idéntica a la fractura de cadera geriátrica nativa; por ello, el retraso quirúrgico prolongado (>48–72 h) esperando un implante o sin manejo ortogeriátrico dispara la mortalidad.",
                            "La elección del método reconstructivo en el paciente mayor de 75–80 años debe priorizar SIEMPRE una construcción que permita CARGA TOTAL INMEDIATA (vástago de revisión distal, DFR, PFR o técnica nail-plate), ya que los adultos mayores frágiles rara vez logran cumplir 8–12 semanas de descarga en una pierna.",
                            "Al igual que en toda fractura por fragilidad del adulto mayor, el egreso hospitalario debe incluir manejo formal de la OSTEOPOROSIS secundaria (vitamina D, calcio y terapia antirresortiva o anabólica coordinada con medicina interna/geriatría) y prevención de caídas.",
                            "En el manejo intraoperatorio de cerclajes alrededor del fémur, pasa SIEMPRE el pasacables pegado estrictamente a la cortical ósea posterior-medial evitando atrapar los vasos femorales profundos o perforantes y el nervio ciático.",
                        ],
                        "figura": fig_svg(
                            "r4-rev-fracturas-ucs.svg",
                            "Principios ortogeriátricos y escalera de salvamento extremo ante pérdida ósea femoral masiva.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Protocolo perioperatorio de prevención de complicaciones en fracturas periprotésicas",
                        "rotulos": ["Sangrado y TXA", "Descartar infección oculta", "Vigilancia de consolidación"],
                        "puntos": [
                            "Un punto que frecuentemente se olvida en urgencias ante una fractura periprotésica: un implante previamente AFLOJADO que se fractura con un trauma mínimo puede esconder una INFECCIÓN PERIPROTÉSICA CRÓNICA subyacente (~10 % de las fracturas B2–B3); tomar siempre 5 muestras profundas para cultivo durante la cirugía permite tratarla oportunamente si resulta positiva.",
                            "El sangrado en revisiones por fractura periprotésica suele ser abundante por el hematoma de la fractura sumado al fresado femoral: planifica ácido tranexámico IV, tipificación cruzada de concentrados eritrocitarios, normotermia y manejo rápido de anticoagulantes previos (DOACs/warfarina).",
                            "En la osteosíntesis con placa bloqueada lateral (UCS B1), la rigidez excesiva con todos los tornillos llenos pegados al foco de fractura impide la micromovilidad necesaria para formar callo secundario y provoca pseudoartrosis y rotura de la placa; aplica principios modernos de puenteo biológico (placa larga con longitud de trabajo adecuada de 2–3 orificios libres sobre el foco de fractura y reducción indirecta sin desperiostizar).",
                            "La profilaxis tromboembólica formal durante 28–35 días y la rehabilitación respiratoria y motora desde el día 1 minimizan TEP, neumonía y delirio.",
                            "Toda fractura periprotésica operada requiere control radiográfico estrecho a las 6 semanas, 3 meses y 6 meses para confirmar formación de callo o estabilidad del vástago distal antes de retirar apoyos externos.",
                        ],
                        "figura": fig_png(
                            "r3-art-nb3-vancouver.png",
                            "Control biológico de la osteosíntesis en puente y verificación de estabilidad distal del vástago en el seguimiento.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Tipo UCS", "Estado del implante / hueso", "Tratamiento de elección", "Trampa crítica"],
                    "filas": [
                        ["UCS B1", "Implante FIJO, buen hueso", "Placa bloqueada larga + cables (+ strut)", "20–35 % tienen vástago aflojado oculto"],
                        ["UCS B2", "Implante AFLOJADO, buen hueso", "Revisión a vástago cónico largo (>=2 diam.)", "Fijar con placa sola -> falla 30–50 %"],
                        ["UCS B3", "Implante AFLOJADO + hueso destruido", "Vástago distal + APC o megaprótesis (PFR)", "Carga inmediata vital en ancianos frágiles"],
                        ["UCS D (Interprot.)", "Entre ATC y ATR mismo fémur", "Placa larga solapando ambos implantes / TFR", "Dejar puente libre -> stress riser seguro"],
                    ],
                },
                "banderas_rojas": [
                    "Tratar una fractura periprotésica UCS B2 (vástago aflojado) únicamente con placa lateral y cables sin revisar el vástago: tasa de falla mecánica y pseudoartrosis del 30–50 %.",
                    "Dejar un tramo corto de hueso femoral sin cubrir entre el extremo de una placa periprotésica y la punta de una prótesis vecina: crea un concentrador de estrés ('stress riser') con refractura precoz.",
                    "Intentar introducir un clavo retrógrado femoral a través de una ATR sin verificar previamente si el diseño tiene caja intercondílea abierta ('open box') suficientemente ancha.",
                    "Operar una fractura periprotésica rotuliana tipo I (aparato extensor intacto y botón fijo): el manejo conservador es muy superior por la altísima tasa de complicaciones de la cirugía.",
                ],
                "perlas": [
                    "Sistema UCS: A apófisis, B alrededor del vástago (B1 fijo, B2 flojo buen hueso, B3 flojo mal hueso), C distal, D interprotésica, E ambos huesos, F superficie no reemplazada.",
                    "En una fractura periprotésica B2, el vástago cónico estriado de revisión debe puentear la fractura al menos 2 diámetros corticales (~4–6 cm) hacia distal.",
                    "Ante una fractura interprotésica (UCS D) con prótesis fijas, la placa bloqueada debe ser lo bastante larga para SOLAPAR ambos implantes sin dejar un stress riser.",
                    "En fracturas supracondíleas muy bajas osteoporóticas o con prótesis de rodilla floja en ancianos, el reemplazo femoral distal (DFR) o el nail-plate permiten carga total inmediata.",
                    "Toma SIEMPRE cultivos profundos durante la cirugía de una fractura periprotésica con vástago aflojado: ~10 % esconden una infección periprotésica crónica previa.",
                ],
            },
            "guion": {
                "entrada": "Una fractura alrededor de una prótesis de cadera o rodilla es una de las emergencias más exigentes de toda la traumatología: tiene la misma mortalidad anual que una fractura de cadera geriátrica y exige dominar a la vez trauma complejo y cirugía de revisión. Hoy vas a dominar el Sistema Unificado UCS, cómo no equivocarte nunca entre B1 y B2, cómo puentear fracturas interprotésicas sin concentradores de estrés y cuándo escalar a megaprótesis.",
                "puentes": [
                    "Empecemos ordenando todas las articulaciones con el Sistema Unificado de Clasificación UCS y su pregunta reina: ¿el implante está fijo o está aflojado?",
                    "Entremos a las fracturas periprotésicas de cadera: cuándo basta placa y cables en B1, cuándo exige vástago cónico largo en B2 y cuándo escalar a megaprótesis en B3.",
                    "Pasemos ahora a la rodilla: supracondíleas con placa bloqueada frente a clavo retrógrado o reemplazo femoral distal, y las reglas clave de tibia y rótula.",
                    "Analicemos uno de los mayores retos mecánicos de la ortopedia: las fracturas interprotésicas UCS tipo D y cómo eliminar cualquier concentrador de estrés.",
                    "Revisemos las cirugías de salvamento extremo como el reemplazo femoral total y la urgencia ortogeriátrica de lograr carga inmediata.",
                    "Cerramos con las medidas perioperatorias de oro: descartar infección oculta con cultivos profundos, controlar el sangrado y aplicar fijación biológica.",
                ],
                "cierre": "Grábate estas cuatro reglas frente a toda fractura periprotésica: comprueba siempre si el vástago está aflojado, revisa toda B2 puenteando dos diámetros corticales, solapa siempre ambos implantes en las interprotésicas y prioriza construcciones de carga inmediata en el anciano frágil. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "Duncan CP, Haddad FS — The Unified Classification System (UCS): Improving Our Understanding of Periprosthetic Fractures (Bone Joint J 2014)", "u": "https://pubmed.ncbi.nlm.nih.gov/24891568/"},
                {"t": "AO Surgery Reference — Periprosthetic Fractures of the Hip and Knee (UCS)", "u": "https://surgeryreference.aofoundation.org/orthopedic-trauma/periprosthetic-fractures"},
                {"t": "Quah et al. — Management of Interprosthetic Femoral Fractures (Injury / Bone Joint J)", "u": "https://pubmed.ncbi.nlm.nih.gov/25261116/"},
                {"t": "AAOS / OrthoInfo — Fractures Around Joint Replacements", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/fractures-around-a-total-hip-replacement/"},
            ],
            "tarjetas": [
                card("¿Qué significan las seis letras (A a F) del Sistema Unificado de Clasificación (UCS) de fracturas periprotésicas?", "A: apofisaria; B: alrededor del implante (B1 fijo, B2 flojo buen hueso, B3 flojo mal hueso); C: distal al implante; D: interprotésica; E: ambos huesos; F: superficie no reemplazada."),
                card("¿Qué porcentaje aproximado de fracturas aparentemente B1 en radiografía tienen en realidad un vástago AFLOJADO (B2) en quirófano?", "Entre 20 % y 35 % (en especial vástagos cementados pulidos sin collar donde se fractura el manto de cemento)."),
                card("¿Cuál es la conducta estándar para una fractura periprotésica de cadera UCS B1 vs UCS B2?", "B1 (vástago fijo): placa bloqueada larga + tornillos monocorticales/tangenciales y cables; B2 (vástago aflojado): revisión a vástago largo cónico estriado puenteando >=2 diámetros corticales."),
                card("¿Qué ocurre si se fija una fractura UCS B2 únicamente con placa lateral sin revisar el vástago aflojado?", "Falla mecánica, aflojamiento persistente y pseudoartrosis en 30–50 % de los casos."),
                card("¿Qué opción de salvamento permite carga total inmediata en un anciano frágil con fractura de cadera UCS B3 con fémur proximal destruido?", "Reemplazo femoral proximal (megaprótesis modular) combinado preferentemente con copa de doble movilidad."),
                card("¿Qué debe comprobarse antes de planear un clavo intramedular retrógrado para una fractura supracondílea sobre ATR?", "Que el componente femoral de la ATR tenga caja intercondílea abierta ('open box') suficientemente ancha y que NO exista un vástago de cadera ipsilateral."),
                card("¿Cuál es el manejo de elección para una fractura periprotésica de rótula tipo I (aparato extensor íntegro y botón fijo)?", "Tratamiento CONSERVADOR con inmovilizador en extensión 4–6 semanas (la osteosíntesis tiene ~40–50 % de complicaciones)."),
                card("¿Qué es un 'stress riser' en una fractura interprotésica (UCS tipo D) y cómo se evita?", "Un tramo corto de hueso desprotegido entre el fin de una placa y la punta de una prótesis que concentra tensiones y se refractura; se evita SOLAPANDO ambos implantes con una placa larga."),
                card("¿Cuándo está indicado un Reemplazo Femoral Total (TFR) en cirugía de fracturas periprotésicas?", "En fracturas interprotésicas irreconstructibles con ambos implantes aflojados y pérdida ósea pan-diafisaria masiva."),
                card("¿Qué beneficio ofrece la técnica 'nail-plate' en fracturas supracondíleas periprotésicas osteoporóticas de rodilla?", "Combina la estabilidad axial del clavo retrógrado con el anclaje distal de la placa bloqueada permitiendo carga total inmediata en el anciano."),
                card("¿Por qué deben tomarse siempre cultivos profundos intraoperatorios al operar una fractura periprotésica con vástago aflojado?", "Porque ~10 % de las fracturas B2–B3 con aflojamiento previo esconden una infección periprotésica crónica subyacente."),
                card("¿Cuál es la mortalidad aproximada a 1 año tras una fractura periprotésica femoral en ancianos?", "Entre 15 % y 22 % (comparable a la fractura de cadera geriátrica), por lo que requiere cirugía oportuna (<48 h) y carga precoz."),
            ],
            "preguntas": [
                preg("Una mujer de 78 años con ATC cementada pulida sin collar sufre una caída y presenta fractura espiral alrededor del vástago con ruptura visible del manto de cemento y hundimiento del vástago de 4 mm, manteniendo buena cortical femoral distal. ¿Cómo se clasifica en UCS y cuál es el tratamiento de elección?", ["UCS B2 (vástago aflojado con buen hueso); revisión a vástago largo cónico estriado puenteando >=2 diámetros corticales + cables", "UCS B1; placa lateral corta sola sin tocar el vástago", "UCS C; yeso pelvipédico", "UCS A; reposo en cama 6 semanas"], 0, "La ruptura del manto de cemento con hundimiento confirma aflojamiento (B2); requiere revisión del vástago con anclaje diafisario distal."),
                preg("Un hombre de 81 años tiene ATC y ATR ipsilaterales (ambas bien fijas) y sufre una fractura diafisaria desplazada justo a mitad del fémur entre ambas prótesis (UCS tipo D). ¿Qué principio biomecánico debe cumplir la fijación?", ["Utilizar una placa bloqueada lateral larga que abarque todo el fémur SOLAPANDO tanto el vástago de cadera como los cóndilos de la ATR para eliminar cualquier 'stress riser'", "Colocar una placa corta de 6 orificios limitada exclusivamente al centro del fémur", "Introducir un clavo retrógrado que choque contra la punta del vástago de cadera", "Inmovilizar con tracción esquelética 12 semanas"], 0, "Dejar hueso libre entre el fin de la placa y las puntas protésicas provoca refractura segura por concentración de estrés."),
                preg("Una paciente de 82 años con osteoporosis severa presenta fractura supracondílea muy baja y multifragmentada por encima de una ATR cuyo componente femoral está completamente aflojado (UCS B3). ¿Qué opción quirúrgica permite carga total inmediata minimizando el riesgo de pseudoartrosis?", ["Reemplazo femoral distal (DFR, megaprótesis en bisagra rotatoria)", "Tornillos canulados percutáneos", "Fijador externo temporal por 6 meses", "Reposo absoluto sin cirugía"], 0, "Cuando el fémur distal está multifragmentado y la prótesis floja en un anciano, la megaprótesis DFR ofrece estabilidad inmediata y carga desde el día 1."),
                preg("Un paciente de 74 años cae sobre la rodilla 3 años después de una ATR y presenta fractura transversal no desplazada de la rótula; logra elevar activamente la pierna extendida sin retraso extensor (aparato extensor íntegro) y el botón rotuliano está bien fijo. ¿Cuál es la conducta recomendada?", ["Manejo conservador con inmovilizador de rodilla en extensión durante 4–6 semanas", "Cerclaje en banda de tensión inmediato con tornillos a través del botón", "Patelectomía total inmediata", "Revisión completa de toda la ATR"], 0, "En fracturas rotulianas periprotésicas tipo I (extensor intacto, botón fijo), el manejo conservador evita la altísima tasa de complicaciones de la cirugía."),
                preg("¿Qué hallazgo en una fractura aparentemente aislada del trocánter menor (UCS AL) alrededor de un vástago femoral no cementado en cuña la convierte en realidad en una fractura inestable UCS B2?", ["Que el fragmento incluya una porción significativa del calcar medial perdiendo el soporte metafisario y aflojando/hundiendo el vástago", "Que el paciente tenga 70 años", "Que exista un hematoma subcutáneo leve", "Que la copa sea de polietileno"], 0, "Una avulsión del trocánter menor que arrastra el calcar medial desestabiliza los vástagos en cuña metafisaria y exige revisión (B2)."),
                preg("En una fractura periprotésica femoral UCS B1 (vástago indudablemente fijo) con gran conminución de la cortical medial, ¿qué complemento biomecánico sobre la placa bloqueada lateral previene el colapso en varo y la rotura de la placa?", ["Añadir un aloinjerto cortical estructural ('strut allograft') medial/anterior o una segunda placa anterior/medial ortogonal", "Llenar todos los orificios de la placa exactamente dentro del foco de fractura", "Usar únicamente cables de acero sin tornillos", "Retirar los tornillos distales a las 3 semanas"], 0, "Sin soporte medial, una placa lateral aislada sufre flexión cíclica hasta romperse; el strut allograft o doble placa restituyen la columna medial."),
                preg("¿Qué complicación protésica es particularmente frecuente tras un reemplazo femoral proximal (PFR) o total (TFR) y qué componente acetabular ayuda a prevenirla?", ["Luxación de cadera (~15–20 %); se previene utilizando una copa o inserto de DOBLE MOVILIDAD y reinsertando los abductores", "Sinostosis radiocubital", "Síndrome del clunk patelar", "Ruptura del tendón de Aquiles"], 0, "La pérdida de la cápsula y debilidad abductor en PFR/TFR disparan la luxación; la doble movilidad reduce drásticamente este riesgo."),
                preg("Al operar una fractura periprotésica UCS B2 con antecedente de dolor de muslo en los meses previos a la caída, ¿qué precaución microbiológica intraoperatoria es obligatoria?", ["Tomar al menos 5 muestras profundas de tejido de la interfaz para cultivo aerobio y anaerobio para descartar infección periprotésica crónica oculta", "No tomar cultivos porque el trauma explica el dolor", "Dar solo un hisopado superficial de la piel", "Dejar los cultivos en formol"], 0, "Hasta ~10 % de las fracturas sobre vástagos previamente aflojados tienen una infección indolente oculta que debe identificarse."),
            ],
            "caso": {
                "titulo": "Fractura interprotésica UCS tipo D con vástago femoral aflojado",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa una mujer de 79 años con ATC derecha cementada (hace 14 años) y ATR ipsilateral (hace 7 años) tras resbalar en casa. Presenta fractura espiral desplazada en el tercio medio-distal del fémur justo entre la punta del vástago femoral y el componente femoral de la rodilla. En la TC observas el manto de cemento de la cadera fracturado con el vástago claramente aflojado y hundido, buena cortical en el istmo distal por encima de la ATR y una prótesis de rodilla completamente bien fija. ¿Cómo la clasificas y cuál es el plan quirúrgico correcto?",
                        "opciones": [
                            {"t": "Fractura interprotésica UCS tipo D con vástago proximal aflojado (equivalente B2); tomar cultivos profundos, revisar el vástago a un vástago cónico estriado largo que puentee la fractura Y complementar con placa lateral bloqueada larga que solape desde el fémur proximal hasta los cóndilos sobre la ATR", "ok": True, "ir": "n2", "fb": "Planificación impecable: resuelve el vástago aflojado, puentear la fractura y solapa el extremo distal sobre la ATR para eliminar cualquier concentrador de estrés."},
                            {"t": "Colocar una placa corta de 8 orificios en medio del fémur sin revisar el vástago aflojado", "ok": False, "ir": "n1", "fb": "Doble fracaso garantizado: el vástago aflojado impide consolidación (falla 30–50 %) y la placa corta deja dos stress risers letales."},
                            {"t": "Intentar pasar un clavo retrógrado a través de la rodilla chocando con el cemento de la cadera", "ok": False, "ir": "n1", "fb": "Imposible e inseguro: el vástago de cadera aflojado bloquea el canal y no resuelve la inestabilidad proximal."},
                        ],
                    },
                    "n2": {
                        "texto": "Al pasar los cables de cerclaje alrededor de la diáfisis femoral para reducir la fractura espiral sobre el vástago de revisión, ¿qué precaución anatómica evita una complicación vascular catastrófica intraoperatoria?",
                        "opciones": [
                            {"t": "Mantener la punta del pasacables pegada estrictamente en contacto continuo con el hueso subperióstico posteromedial (nunca alejarse hacia los tejidos blandos donde corren la arteria femoral superficial y las ramas perforantes de la femoral profunda)", "ok": True, "ir": "fin", "fb": "Técnica segura esencial: el paso subperióstico estricto con pasacables romo protege los vasos femorales y perforantes contra desgarro o pseudoaneurisma."},
                            {"t": "Pasar una pinza hemostática larga a ciegas 3 cm por detrás del fémur para abrazar músculo junto con el hueso", "ok": False, "ir": "n2", "fb": "Peligro extremo: abrazar tejidos blandos estrangula las ramas perforantes o la arteria femoral superficial provocando hemorragia masiva o isquemia."},
                            {"t": "Ligar profilácticamente la arteria femoral superficial antes de pasar los cables", "ok": False, "ir": "n2", "fb": "Absolutamente contraindicado: produce isquemia aguda y pérdida de la extremidad."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La combinación de vástago cónico estriado largo, cerclajes subperiósticos y placa lateral solapada hasta la rodilla logra estabilidad absoluta (cultivos negativos). La paciente inicia marcha asistida con carga protegida al día 2, recibe tratamiento antiosteoporótico y consolida limpiamente a las 14 semanas.",
                    },
                },
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r4_block(1, lessons)
    print("OK: tyo-r4-b1.json guardado (5 temas + pósteres SVG + lote en tyo.json).")


if __name__ == "__main__":
    main()
