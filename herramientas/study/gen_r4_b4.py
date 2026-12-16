"""Generador de TyO R4 Bloque 4: Subespecialidades Avanzadas (Hombro, Mano, Deporte y Pediatría).
Produce apps/study/galeria/tyo-r4-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r4_helpers import card, fig_png, fig_svg, preg, save_r4_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r4-sub-reversa-revision",
        "Artroplastia reversa de hombro compleja y cirugía de revisión glenohumeral",
        "Defectos glenoideos (Antuna/Seebauer) · BIO-RSA y aumentos · Inestabilidad · Infección C. acnes",
        [
            ("Defectos Glenoides", "Central (cavitario), periférico (posterior Walch B2/B3 o superior Favard E2/E3) o combinado masivo", "Opciones: injerto óseo autólogo de cabeza humeral (BIO-RSA), metaglena aumentada metálica o baseplate impreso en 3D (psi/custom)."),
            ("Inestabilidad RSA", "Complicación mecánica #1 en revisión (~5–10 %): causada por acortamiento humeral, tensión deltoidea baja o choque", "Corrección: restaurar longitud humeral (comparar húmero contralateral), lateralizar glenosfera, usar inserto más grueso o constreñido."),
            ("Fracturas Anciano", "Fracturas 3–4 partes / split cefálico en >70 años: RSA supera a hemiartroplastia en elevación y previsibilidad", "Regla clave: ¡REINSERTAR SIEMPRE las tuberosidades (troquíter y troquín) alrededor del vástago para recuperar rotación externa y estabilidad!"),
            ("Revisión / C. acnes", "Descartar SIEMPRE infección indolente (Cutibacterium acnes: 5 cultivos incubados 14 días aunque PCR/VSG sean normales)", "Fallas de TSA anatómica por rotura secundaria de manguito -> conversión directa a RSA usando plataformas modulares convertibles."),
        ],
        nota="La pérdida de longitud humeral tras una fractura o revisión de hombro desarma la tensión del deltoides y desencadena luxación recurrente de la prótesis reversa.",
    )
    write_clinical_svg(
        "r4-sub-mano-micro-avanzada",
        "Reconstrucción compleja de mano y microcirugía avanzada",
        "Reimplante digital · Transferencia pie-a-mano · Salvamento de muñeca · Plexo crónico",
        [
            ("Pulgar / Pie-a-Mano", "El pulgar aporta 40–50 % de la función de la mano: ante pérdida proximal a la IF -> transferencia microquirúrgica de dedo del pie", "Gran dedo (wrap-around / hallux recortado) da gran potencia y estética; 2.° dedo del pie deja mínima secuela donante (estándar en niños y pérdidas múltiples)."),
            ("Salvamento Muñeca", "Artrosis/destrucción severa: denervación selectiva (NIA + NIP), PRC, artrodesis parciales (4 esquinas / radiolunar)", "Artrodesis total de muñeca (10°–15° extensión, ligera desviación cubital) da fuerza indolora definitiva en trabajadores pesados."),
            ("Plexo Tardío", "Si pasaron >12–18 meses (placas motoras muertas): transferencia muscular libre funcionante de GRACILIS (FFMT)", "El gracilis libre reinervado por nervios intercostales o XI par devuelve flexión activa de codo y prensión básica de dedos en parálisis panplexular."),
            ("Reimplante Complejo", "En amputación multinivel o avulsión arterial ('signo cinta roja') -> puentes venosos autólogos fuera de la zona de lesión", "En amputaciones múltiples de dedos -> principio de 'bancos de partes' (usar partes no reimplantables como injertos de hueso, piel o nervio para el pulgar)."),
        ],
        nota="En mano catastrófica aplica el principio de 'piezas de repuesto' (spare parts): un dedo no reimplantable puede donar piel, nervio, hueso o tendón para reconstruir el pulgar.",
    )
    write_clinical_svg(
        "r4-sub-revision-lca-cartilago",
        "Revisión de cirugía ligamentaria, preservación condral/meniscal y osteotomía de cadera",
        "Revisión de LCA (túneles y pendiente) · Aloinjerto osteocondral · Trasplante meniscal · Ganz PAO",
        [
            ("Revisión de LCA", "Causa #1 de fracaso: error técnico (túnel femoral demasiado anterior/vertical) + lesiones asociadas no tratadas (EPL/rampa)", "TC 3D obligatoria: túneles ensanchados >12–14 mm -> 2 TIEMPOS (1.º injerto óseo de túneles; 2.º revisión a 4–6 m). Evaluar pendiente tibial (>12° -> deflexora) + LET."),
            ("Cartílago Focal", "Defectos condrales grado IV sintomáticos en joven: <2 cm² microfractura/OATS · >2–4 cm² MACI (condrocitos) o aloinjerto osteocondral fresco (OCA)", "El aloinjerto osteocondral fresco (OCA) resuelve defectos grandes y osteocondritis disecante profunda en un solo tiempo con cartílago hialino maduro."),
            ("Trasplante Meniscal", "Indicación estricta: paciente joven (<45–50 a) con síndrome posmeniscectomía doloroso, SIN artrosis avanzada, rodilla estable y alineada", "Corregir SIEMPRE primero (o simultáneamente) el eje mecánico (HTO/DFO) y la estabilidad ligamentaria (LCA), o el menisco trasplantado se desgarrará."),
            ("Ganz PAO (Cadera)", "Osteotomía periacetabular bernesa de Ganz: estándar de oro en displasia acetabular sintomática del adulto joven (LCEA <20°) sin artrosis", "Preserva íntegra la COLUMNA POSTERIOR (estabilidad inmediata, canal de parto intacto) y conserva irrigación acetabular al reorientar la cobertura."),
        ],
        nota="Toda cirugía de preservación biológica de rodilla (cartílago o trasplante meniscal) exige comprobar primero la tríada: ALINEACIÓN + ESTABILIDAD + MENISCO.",
    )
    write_clinical_svg(
        "r4-sub-pediatria-compleja",
        "Ortopedia pediátrica de alta complejidad: osteotomías pélvicas y columna de inicio temprano",
        "Salter · Pemberton · Dega · Ganz PAO · Escoliosis de inicio temprano (EOS) · Barras magnéticas",
        [
            ("Osteotomías Pélvicas", "Redireccionales (cartílago trirradiado abierto): Salter (completa, pivote sínfisis, 18 m–6 a); incompletas volumétricas: Pemberton y Dega (remodelan índice acetabular)", "Fisis cerrada (adolescente/adulto): Triple osteotomía o PAO de Ganz. Salvamento (cabeza incongruente): Chiari o Shelf (techo)."),
            ("Columna EOS", "Escoliosis de inicio temprano (<10 años): el objetivo supremo es el DESARROLLO PULMONAR (crecimiento de T1-T12 >18–22 cm evita insuficiencia torácica)", "Fusión precoz extensa en niños <8–10 años atrofia el tórax ('síndrome de insuficiencia torácica') y causa cor pulmonale mortal."),
            ("Técnicas EOS", "Yesos seriados de Mehta (infantil progresiva <2–3 a) · Barras de crecimiento magnéticas (MCGR: alargamiento externo sin quirófano)", "VEPTR (prótesis costal expansible) en fusiones costales congénitas; Shilla (crecimiento guiado). Fusión definitiva solo al acercarse a la madurez."),
            ("Salvamento Pediát.", "En secuelas severas de Perthes (cabeza en bisagra) o epifisiolistesis grave (SCFE): luxación quirúrgica segura de Ganz (preserva retinaculares)", "Osteotomía subcapital modificada de Dunn en SCFE severa inestable (en manos muy expertas) o osteotomía intertrocantérea de Imhäuser."),
        ],
        nota="En niños menores de 8–10 años, fusionar extensamente la columna torácica detiene el desarrollo alveolar pulmonar; prioriza siempre técnicas amigables con el crecimiento.",
    )
    write_clinical_svg(
        "r4-sub-ortobiologia-evidencia",
        "Ortobiología y medicina regenerativa basada en evidencia: PRP, BMAC y cartílago",
        "PRP pobre vs rico en leucocitos · BMAC (médula ósea) · MACI · Lectura crítica de evidencia",
        [
            ("PRP (Plaquetas)", "Concentrado autólogo de plaquetas (PDGF, TGF-beta, VEGF): distinguir LP-PRP (pobre en leucocitos) vs LR-PRP (rico en leucocitos)", "Evidencia más sólida (Nivel I): epicondilitis lateral crónica (superior a esteroide a 6–12 m) y artrosis leve-moderada de rodilla (LP-PRP alivia síntomas mejor que AH/placebo)."),
            ("Donde NO Sirve PRP", "Ensayos de alta calidad (PATH-2, JAMA/BMJ) demuestran que el PRP NO mejora la consolidación de roturas agudas del tendón de Aquiles ni fracturas simples", "Evidencia inconsistente o insuficiente como adyuvante rutinario para mejorar función clínica en reparaciones de LCA o manguito (aunque reduce levemente re-rotura en algunos subgrupos)."),
            ("BMAC y 'Células'", "Concentrado de aspirado de médula ósea (BMAC) y fracción vascular estromal adiposa (SVF): solo <0.01 % son verdaderas células madre mesenquimales", "Su mecanismo real es PARACRINO antiinflamatorio/inmunomodulador (no 'regeneran cartílago nuevo' en artrosis terminal hueso-sobre-hueso)."),
            ("Ética / Regulación", "Ingeniería tisular real probada para defectos focales jóvenes: MACI (implantación de condrocitos autólogos en matriz de colágeno)", "Prohibido comercializar 'células madre milagrosas' sin respaldo clínico ni autorización sanitaria (COFEPRIS/FDA) para artrosis severa."),
        ],
        nota="La honestidad científica en ortobiología protege al paciente: hoy ningún inyectable biológico 'regenera el cartílago' en una artrosis grado IV hueso-sobre-hueso.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Artroplastia reversa de hombro y revisiones
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-sub-artroplastia-reversa-revision",
            "titulo": "Artroplastia reversa de hombro y revisiones",
            "anio": "R4",
            "bloque": 4,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Artropatía de manguito, fracturas en ancianos, defectos glenoideos, inestabilidad y revisiones de hombro",
            "minutos": 19,
            "preguntaInicial": "Un hombre de 71 años con una artroplastia total anatómica de hombro implantada hace 9 años presenta ahora pseudoparálisis progresiva, ascenso de la cabeza humeral contra el acromion y pérdida ósea glenoidea posterior moderada con el vástago humeral firmemente osteointegrado: ¿qué estudio y protocolo microbiológico son obligatorios antes de convertirla a una prótesis reversa, y cómo reconstruyes el defecto glenoideo posterior?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El crecimiento exponencial de la artroplastia reversa de hombro (RSA) —que hoy representa más del 60 % de todas las prótesis de hombro implantadas— ha traído consigo un aumento paralelo en indicaciones complejas (defectos glenoideos graves, fracturas complejas del anciano) y en cirugías de revisión por inestabilidad, aflojamiento glenoideo o infección indolente por Cutibacterium acnes. En el cuarto año de residencia debes dominar la reconstrucción ósea glenoidea (BIO-RSA, aumentos metálicos e implantes 3D), la reinserción anatómica de tuberosidades en fracturas y el rescate algorítmico de la RSA inestable o infectada.",
                "secciones": [
                    {
                        "h": "1. Manejo avanzado de los defectos óseos glenoideos en RSA primaria y de revisión",
                        "rotulos": ["Clasificación Antuna / Favard", "BIO-RSA y aumentos metálicos", "Baseplate 3D personalizado"],
                        "puntos": [
                            "La supervivencia de la artroplastia reversa depende ante todo de lograr una fijación estable de la metaglena (baseplate) en hueso escapular viable con una orientación neutra o ligeramente inclinada hacia inferior (0°–10° de inclinación inferior y versión neutra ± 10°) para evitar fuerzas de cizallamiento superior y 'scapular notching'.",
                            "Los defectos glenoideos se clasifican según su localización (Antuna: central, periférico o combinado; Favard para erosión superior en artropatía de manguito: E0 normal, E1 concéntrica, E2 erosión superior parcial, E3 erosión superior global con inclinación superior de la glenoide; Walch B2/B3/C para erosión posterior).",
                            "Regla clave de corrección glenoidea: el fresado excéntrico agresivo del lado sano para corregir versiones >15° destruye la cortical subcondral y medializa peligrosamente el centro de rotación (aflojando la metaglena y acortando el brazo de palanca). Por ello, ante defectos moderados-severos (>15°–20° de erosión superior o posterior) se emplean hoy tres estrategias reconstructivas: 1) BIO-RSA (Bony Increased-Offset RSA, técnica de Boileau: autoinjerto cilíndrico o en cuña tomado de la propia cabeza humeral resecada, fijado detrás de una metaglena de poste central largo que atraviesa el injerto hasta la cortical medial escapular nativa); 2) Metaglenas AUMENTADAS METÁLICAS en cuña posterior o superior (evitan la reabsorción del injerto y agilizan la cirugía); y 3) En defectos cavitarios/combinados masivos de revisión (donde falta incluso la bóveda escapular), implantes glenoideos personalizados impresos en 3D con guías PSI (o protocolo en dos tiempos con injerto estructural primero).",
                            "Principio mecánico obligatorio de fijación glenoidea: el poste central o tornillo central de la metaglena debe anclar SIEMPRE en al menos 10–15 mm de hueso ESCAPULAR NATIVO (más allá del injerto), complementado con tornillos periféricos bloqueados dirigidos hacia las tres columnas óseas densas (base de la coracoides, espina de la escápula y pilar inferior escapular).",
                            "Evitar colocar la metaglena con inclinación SUPERIOR (error fatal que dispara las fuerzas de cizallamiento y el aflojamiento precoz de la baseplate) y asegurar que el borde inferior de la glenosfera sobresalga ~3–4 mm por debajo del reborde glenoideo inferior para prevenir el scapular notching.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hombro-latarjet.png",
                            "Anatomía glenoidea y principios de estabilidad ósea anterior/posterior y lateralización controlada en cirugía avanzada del hombro.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Artroplastia reversa en fracturas complejas de húmero proximal del anciano",
                        "rotulos": ["RSA vs Hemiartroplastia", "Reinserción de tuberosidades", "Altura humeral precisa"],
                        "puntos": [
                            "En adultos mayores (>70 años) con fracturas desplazadas de 3–4 partes, fracturas-luxaciones o fracturas con división de la cabeza humeral ('head-split') no reconstruibles con osteosíntesis, múltiples ensayos aleatorizados (como el ensayo DelPhi y metaanálisis contemporáneos) confirman que la RSA ofrece elevación activa superior, alivio doloroso más predecible y menores reoperaciones que la hemiartroplastia.",
                            "Mito superado que el R4 debe erradicar: 'en la prótesis reversa de fractura no importan las tuberosidades porque el deltoides hace todo'. La evidencia actual demuestra con contundencia que la REINSERCIÓN Y CONSOLIDACIÓN ANATÓMICA DEL TROQUÍTER (infraespinoso/redondo menor) Y DEL TROQUÍN alrededor de un vástago específico de fractura (con ventanas para autoinjerto esponjoso de la cabeza fracturada) mejora significativamente la rotación externa activa (esencial para peinarse y comer), disminuye la tasa de luxación y mejora la puntuación de Constant.",
                            "El mayor reto técnico en RSA por fractura es restablecer la LONGITUD HUMERAL exacta sin referencias proximales intactas: se utiliza el borde superior de la inserción del tendón del PECTORAL MAYOR (que se sitúa en promedio a ~5.6 cm distal al vértice superior de la cabeza humeral) o una radiografía calibrada del húmero contralateral sano.",
                            "Dejar el vástago humeral demasiado HUNDIDO (acortado) afloja el deltoides y desencadena luxación inmediata; dejarlo demasiado ALTO (alargado >2.5–3 cm) produce parálisis por tracción del plexo braquial/nervio axilar y fracturas por estrés del acromion o espina escapular.",
                            "Si se sospecha una fractura en un anciano con osteoporosis muy severa, los vástagos cementados (o no cementados específicos de fractura con ajuste metafisario-diafisario sólido) evitan la rotación del implante y permiten rehabilitación segura.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-reversa-revision.svg",
                            "Estrategias de reconstrucción glenoidea, reinserción de tuberosidades en fracturas y algoritmo de revisión de RSA.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Conversión de prótesis anatómica/hemiartroplastia fallida y pérdida ósea humeral",
                        "rotulos": ["Vástagos convertibles", "Ventana humeral / ETO", "Compuesto APC humeral"],
                        "puntos": [
                            "La causa más frecuente de revisión de una artroplastia total anatómica (TSA) es el aflojamiento del componente glenoideo seguido de la falla secundaria tardía del manguito rotador (especialmente subescapular o supraespinoso), mientras que en hemiartroplastias por fractura es la reabsorción o mala unión del troquíter.",
                            "Antes de entrar a quirófano en cualquier revisión de hombro, verifica en el expediente original si el vástago humeral implantado pertenece a una PLATAFORMA MODULAR CONVERTIBLE: si está bien osteointegrado, en buena versión y altura, y no hay infección, puedes retirar únicamente la cabeza humeral y montar el adaptador reverso sin extraer el vástago (ahorrando horas de cirugía, sangrado y fracturas humerales).",
                            "Cuando es necesario extraer un vástago humeral bien osteointegrado o un manto largo de cemento, emplea una osteotomía longitudinal controlada en ventana anterior o una osteotomía humeral en 'tapa de libro' ('episiotomía humeral' cerrada con cables de cerclaje) protegiendo estrictamente el NERVIO RADIAL en el surco espiral posterior/distal.",
                            "Ante pérdida ósea masiva del húmero proximal (>5 cm, típica tras múltiples revisiones o pseudoartrosis), las dos soluciones reconstruyen el brazo de palanca deltoideo y evitan la luxación: un compuesto aloinjerto-prótesis (APC humeral proximal fijado con placa/cerclajes al húmero remanente) o una megaprótesis reversa modular de húmero proximal.",
                            "Si durante la revisión se constata pérdida combinada de elevación Y de rotación externa activa (signo de la trompeta / lag sign severo por atrofia Goutallier 4 del infraespinoso y redondo menor), añadir una transferencia del tendón del DORSAL ANCHO (L'Episcopo modificado) a la cara posterolateral del húmero junto con la RSA restaura la rotación externa funcional.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hombro-latarjet.png",
                            "Principios de estabilidad de hombro y reconstrucción de la relación gleno-humeral en cirugía compleja.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Diagnóstico y rescate algorítmico de la RSA inestable (luxación recurrente)",
                        "rotulos": ["Tensión deltoidea y longitud", "Pinzamiento inferior", "Escalada de corrección"],
                        "puntos": [
                            "La inestabilidad (luxación, generalmente anterosuperior al extender, aducir y rotar internamente el brazo) es la complicación mecánica más común tras una RSA de revisión (~5–15 %, vs ~1–3 % en primarias).",
                            "El análisis sistemático busca siempre la causa mecánica raíz antes de reintervenir (nunca basta reducir bajo anestesia si la causa persiste): 1) Pérdida de longitud humeral y tensión insuficiente del deltoides (causa #1, visible comparando con radiografía del húmero contralateral); 2) Medialización excesiva del centro de rotación que reduce la envoltura deltoidea ('deltoid wrap'); 3) Pinzamiento óseo o cicatricial inferior/anterior (osteofitos, remanente del troquín o pilar escapular que hacen palanca y sacan el inserto al aducir); 4) Deficiencia del subescapular (factor contributivo especialmente en diseños muy medializados); y 5) Malversión severa de componentes o parálisis del nervio axilar.",
                            "Escalera quirúrgica de rescate en RSA inestable: primero descartar infección oculta; luego corregir la causa exacta -> aumentar el diámetro de la glenosfera (ej. de 36 a 40–42 mm) y LATERALIZAR la glenosfera para restaurar el 'deltoid wrap', restaurar la longitud humeral mediante espaciador metálico proximal o revisión del vástago, resecar todo punto de pinzamiento óseo inferior y, como complemento, usar un inserto de polietileno más profundo/retentivo ('constrained / high-wall liner').",
                            "¡Precaución crítica!: incrementar excesivamente la altura con insertos muy gruesos buscando estabilidad a la fuerza dispara el riesgo de fractura por estrés de la espina escapular y lesión del plexo braquial.",
                            "Si se presenta una luxación aguda temprana (<6 semanas) con componentes aparentemente bien posicionados, una reducción cerrada única bajo relajación seguida de 4–6 semanas de inmovilización en abducción/rotación neutra puede estabilizar ~40–50 % de los casos; una segunda luxación exige revisión quirúrgica formal.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-reversa-revision.svg",
                            "Algoritmo diagnóstico y escalera quirúrgica frente a la inestabilidad recurrente de la artroplastia reversa.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Infección periprotésica de hombro (Cutibacterium acnes) y manejo de fracturas del acromion",
                        "rotulos": ["Cutibacterium acnes (14 días)", "Recambio 1 vs 2 tiempos", "Fractura espina Levy I–III"],
                        "puntos": [
                            "La infección periprotésica de hombro tiene una microbiología singular: Cutibacterium acnes (anaerobio grampositivo que habita en las glándulas sebáceas pilosas de la axila y región pectoral, muy predominante en varones) representa el 40–60 % de los casos, seguido de S. epidermidis y S. aureus.",
                            "Presentación engañosa de C. acnes: dolor sordo inexplicable, rigidez o aflojamiento precoz SIN fiebre, SIN fístula y con VSG y PCR completamente NORMALES en más de la mitad de los pacientes. Por ello, los criterios específicos ICM 2018 para IPP de hombro exigen tomar >=5 muestras de tejido profundo (membrana periprotésica y cápsula, evitando tocar la piel con las pinzas) incubadas en medios aerobios y anaerobios durante un mínimo de 14 DÍAS.",
                            "Prevención eficaz contra C. acnes en hombro: aplicación preoperatoria tópica de gel de PERÓXIDO DE BENZOILO al 5 % en hombro y axila las 48 horas previas + antisepsia con clorhexidina alcohólica + cambio de bisturí tras piel + lavado con peróxido de hidrógeno o yodopovidona diluida (recordando que la profilaxis estándar de cefazolina cubre bien C. acnes, a diferencia de los antibióticos de piel superficial que no penetran los folículos sebáceos).",
                            "El tratamiento de la IPP crónica de hombro puede ser recambio en UN TIEMPO (con excelentes tasas de erradicación ~85–90 % en infecciones indolentes por C. acnes sin fístula ni destrucción blanda) o recambio en DOS TIEMPOS con espaciador articulado antibiótico (estándar ante SARM, fístula, absceso purulento o falla previa).",
                            "Fracturas por estrés del acromion y espina escapular tras RSA (clasificación de Levy: Tipo I lateral al acromion, Tipo II base del acromion, Tipo III raíz de la espina escapular —peor pronóstico funcional porque desinserta casi todo el deltoides—): los tipos I–II suelen tratarse conservadoramente con cabestrillo en abducción 6–8 semanas (muchos quedan en pseudoartrosis fibrosa tolerable con leve pérdida de elevación), mientras que el Tipo III desplazado tiene alto fracaso funcional y puede beneficiarse de doble placa bloqueada rígida si el hueso lo permite.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hombro-latarjet.png",
                            "Criterios de preservación del deltoides, control de la espina escapular y diagnóstico microbiológico de precisión.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Rehabilitación en revisiones de hombro y resultados esperables",
                        "rotulos": ["Protección de tuberosidades", "Movilidad progresiva", "Expectativas realistas"],
                        "puntos": [
                            "Tras una RSA por fractura con reinserción de tuberosidades o tras una revisión compleja con injerto óseo glenoideo (BIO-RSA), la prioridad de las primeras 4 a 6 semanas es proteger la consolidación ósea en cabestrillo en rotación neutra (evitando rotación interna forzada detrás de la espalda y apoyo con el brazo extendido), iniciando ejercicios activos de codo/mano desde el día 1 y elevación pasiva/activa asistida controlada entre las 4 y 6 semanas.",
                            "Informar honestamente al paciente antes de una revisión de prótesis de hombro: aunque el alivio del dolor suele ser muy bueno (~80 %), la elevación activa final (típicamente 100°–125°) y las tasas de complicación (~15–25 %) son inferiores a las de una artroplastia primaria.",
                            "En pacientes mayores con fractura periprotésica humeral alrededor de un vástago bien fijo (Wright-Cofield tipo B/C), las placas bloqueadas de periprotésicas con cables logran consolidación confiable; si el vástago está aflojado, se revisa a un vástago largo de revisión puenteando al menos 2 diámetros corticales.",
                            "El seguimiento radiográfico en proyección AP verdadera (Grashey) y axilar al mes, 3 meses, 6 meses y anualmente detecta precozmente reabsorción del injerto glenoideo, scapular notching progresivo o fracturas por estrés del acromion.",
                            "La planeación 3D preoperatoria con software de simulación de rango de movimiento (que predice el pinzamiento y la posición óptima de la metaglena) se ha convertido en el estándar de oro para toda artroplastia reversa compleja y de revisión.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-reversa-revision.svg",
                            "Guía de seguimiento radiográfico, precauciones de rehabilitación y criterios de éxito en revisiones de hombro.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario complejo RSA", "Hallazgo clave", "Táctica quirúrgica óptima", "Riesgo principal"],
                    "filas": [
                        ["Defecto glenoideo >15°", "Walch B2/B3 o Favard E2/E3", "BIO-RSA / metaglena aumentada / 3D", "Inclinación superior -> aflojamiento"],
                        ["Fractura 4 partes >70 a", "Osteoporosis / split cefálico", "RSA + reinsertar tuberosidades + altura PM", "No fijar tuberosidades -> sin RE"],
                        ["RSA luxada recurrente", "Acortamiento o medialización", "Aumentar/lateralizar glenosfera + longitud", "Sobre-alargar -> fractura espina / plexo"],
                        ["Dolor crónico post-TSA/RSA", "PCR/VSG normales posibles", "5 cultivos profundos incubados 14 días", "Cutibacterium acnes no detectado"],
                    ],
                },
                "banderas_rojas": [
                    "Implantar la metaglena de una prótesis reversa con inclinación SUPERIOR: dispara las fuerzas de cizallamiento y provoca aflojamiento rápido de la glenoide.",
                    "Omitir la reinserción anatómica del troquíter en una RSA por fractura de húmero proximal: deja al paciente sin rotación externa activa y eleva el riesgo de luxación.",
                    "Descartar infección en una revisión de hombro dolorosa porque PCR y VSG son normales o los cultivos a 72 horas no crecen: Cutibacterium acnes exige 14 días de incubación anaerobia.",
                    "Sobretensar excesivamente el deltoides al rescatar una RSA inestable (alargamiento >2.5–3 cm): causa parálisis del plexo braquial y fractura de la espina escapular (Levy III).",
                ],
                "perlas": [
                    "La referencia anatómica clave para restaurar la altura humeral en fracturas complejas tratadas con RSA es el borde superior del tendón del pectoral mayor (~5.6 cm bajo la cabeza humeral).",
                    "En BIO-RSA y aumentos glenoideos, el poste o tornillo central de la metaglena debe anclar SIEMPRE >=10–15 mm en hueso escapular nativo.",
                    "Aplicar gel tópico de peróxido de benzoilo al 5 % las 48 h previas a la cirugía de hombro reduce significativamente la carga dérmica profunda de Cutibacterium acnes.",
                    "Antes de extraer un vástago humeral bien osteointegrado en una conversión de TSA a RSA, verifica si es una plataforma modular convertible para evitar fracturas humerales.",
                    "La fractura por estrés de la raíz de la espina escapular (Levy Tipo III) tras RSA es la de peor pronóstico funcional porque desestabiliza casi toda la inserción deltoidea.",
                ],
            },
            "guion": {
                "entrada": "La artroplastia reversa de hombro dejó de ser un implante de nicho para convertirse en la columna vertebral de la cirugía reconstructiva del hombro en el adulto mayor y en las revisiones. Hoy vas a dominar cómo reconstruir defectos glenoideos severos con BIO-RSA o implantes 3D, por qué debes reinsertar siempre las tuberosidades en fracturas, cómo rescatar una reversa inestable y cómo cazar a Cutibacterium acnes.",
                "puentes": [
                    "Empecemos por la glenoide compleja: cómo leer los defectos de Walch y Favard y por qué la inclinación superior de la metaglena es un error que debes evitar siempre.",
                    "Pasemos a las fracturas complejas de húmero proximal en ancianos: cómo restaurar la altura usando el pectoral mayor y por qué consolidar las tuberosidades transforma la rotación externa.",
                    "Revisemos la conversión de prótesis anatómicas fallidas a reversas, el valor de las plataformas convertibles y el rescate de la pérdida ósea humeral.",
                    "Entremos a la complicación mecánica más temida de la revisión: el algoritmo para diagnosticar y corregir una prótesis reversa inestable sin fracturar el acromion.",
                    "Analicemos la biología particular de Cutibacterium acnes, el peróxido de benzoilo preoperatorio y las fracturas de la espina escapular de Levy.",
                    "Cerramos resumiendo las pautas de protección posoperatoria y las expectativas funcionales reales tras una revisión de hombro.",
                ],
                "cierre": "Grábate estas cuatro reglas de oro en hombro avanzado: ancla el poste central en hueso escapular nativo sin inclinación superior, reinserta siempre las tuberosidades en fracturas, verifica la longitud humeral en toda reversa luxada e incuba todos tus cultivos de revisión 14 días para Cutibacterium acnes. Resuelve el caso clínico.",
            },
            "guias": [
                {"t": "Boileau P et al. — Bony Increased-Offset Reversed Shoulder Arthroplasty (BIO-RSA, JBJS Am 2011/2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/31977822/"},
                {"t": "ICM Philadelphia 2018 — Periprosthetic Shoulder Infection Consensus & Cutibacterium acnes (JSES 2019)", "u": "https://pubmed.ncbi.nlm.nih.gov/31010715/"},
                {"t": "Fraser AN et al. — Reverse Shoulder Arthroplasty vs Plate Fixation in Elderly Proximal Humerus Fractures (DelPhi Trial, JBJS Am 2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/31977825/"},
                {"t": "Levy JC et al. — Acromial and Scapular Spine Fractures After Reverse Shoulder Arthroplasty (JSES)", "u": "https://pubmed.ncbi.nlm.nih.gov/23466171/"},
            ],
            "tarjetas": [
                card("¿Qué orientación en el plano coronal debe evitarse absolutamente al implantar la metaglena de una RSA?", "La inclinación SUPERIOR (genera fuerzas de cizallamiento que aflojan precozmente la metaglena; colocarla neutra o con 0°–10° de inclinación inferior)."),
                card("¿En qué consiste la técnica BIO-RSA de Boileau para defectos glenoideos?", "Bony Increased-Offset RSA: interponer autoinjerto de la cabeza humeral resecada detrás de una metaglena de poste central largo anclado en hueso escapular nativo para lateralizar y corregir erosión."),
                card("¿Qué profundidad mínima en hueso escapular NATIVO debe alcanzar el poste central de la metaglena al reconstruir un defecto glenoideo?", "Al menos 10 a 15 mm dentro del hueso escapular nativo (más allá del injerto óseo)."),
                card("¿Qué referencia anatómica del húmero ayuda a restablecer la altura correcta del vástago en una RSA por fractura de 4 partes?", "El borde superior de la inserción tendinosa del músculo PECTORAL MAYOR (~5.6 cm distal al borde superior de la cabeza humeral)."),
                card("¿Por qué es obligatoria la reinserción anatómica del troquíter en una RSA por fractura de húmero proximal?", "Porque su consolidación recupera la rotación externa activa (infraespinoso/redondo menor), mejora la función diaria y reduce la luxación."),
                card("¿Cuál es la causa más frecuente de luxación recurrente tras una RSA de revisión y cómo se corrige?", "Pérdida de longitud humeral y tensión insuficiente del deltoides (o medialización excesiva); se corrige restaurando longitud, lateralizando/ampliando glenosfera y eliminando pinzamientos."),
                card("¿Qué dos complicaciones graves produce el sobre-alargamiento excesivo del brazo (>2.5–3 cm) al intentar estabilizar una RSA?", "Parálisis por tracción del plexo braquial/nervio axilar y fractura por estrés de la espina escapular o acromion."),
                card("¿Qué preparación tópica preoperatoria de 48 horas reduce eficazmente la colonización dérmica profunda por Cutibacterium acnes?", "Gel tópico de peróxido de benzoilo al 5 % aplicado sobre hombro y axila durante las 48 horas previas a la cirugía."),
                card("¿Cuántos cultivos profundos y durante cuántos días deben incubarse en una revisión de artroplastia de hombro?", "Al menos 5 muestras de tejido profundo incubadas en aerobiosis y anaerobiosis durante un mínimo de 14 días."),
                card("¿Qué tipo de fractura escapular de Levy tras RSA tiene el peor pronóstico funcional y por qué?", "Levy Tipo III (fractura de la raíz de la espina escapular), porque desestabiliza casi toda la inserción funcional del músculo deltoides."),
                card("¿Qué transferencia tendinosa combinada con RSA (procedimiento de L'Episcopo modificado) restaura la rotación externa activa en atrofia irreversible del infraespinoso y redondo menor?", "Transferencia del tendón del dorsal ancho (con o sin redondo mayor) hacia la cara posterolateral del húmero proximal."),
                card("¿Cuándo puede tratarse una IPP crónica de hombro por C. acnes mediante recambio en UN TIEMPO?", "Cuando el germen indolente está identificado o altamente sospechado, no existe fístula ni destrucción blanda grave y el hueso permite fijación segura tras desbridamiento radical."),
            ],
            "preguntas": [
                preg("Un paciente de 71 años con una TSA anatómica de hace 9 años presenta pseudoparálisis, ascenso humeral (falla secundaria del manguito) y erosión glenoidea posterior Walch B3 de 22°, con vástago humeral convertible firmemente osteointegrado. VSG y PCR son normales. ¿Cuál es la estrategia más segura en la revisión a RSA?", ["Tomar 5 cultivos profundos incubados 14 días (descartar C. acnes), conservar el vástago convertible si está bien posicionado y corregir el defecto glenoideo posterior con metaglena aumentada metálica o injerto (anclando el poste >=10–15 mm en escápula nativa)", "Fresar agresivamente el lado anterior glenoideo hasta dejarlo plano sin aumento y desechar los cultivos porque PCR es normal", "Reemplazar la prótesis por otra TSA anatómica idéntica", "Colocar la metaglena con 15° de inclinación superior"], 0, "Conservar vástago convertible reduce morbilidad, el aumento/injerto evita destruir la cortical glenoidea y los cultivos a 14 días son obligatorios en toda revisión de hombro."),
                preg("Una mujer de 76 años sufre fractura conminuta de 4 partes con split cefálico del húmero proximal derecho. Se decide artroplastia reversa de hombro (RSA). ¿Qué dos pasos técnicos intraoperatorios son determinantes para su función y estabilidad final?", ["Establecer la longitud humeral correcta (referencia del borde superior del pectoral mayor ~5.6 cm) Y reinsertar anatómicamente el troquíter y troquín con autoinjerto alrededor del vástago", "Resecar y desechar ambas tuberosidades para evitar pinzamiento y hundir el vástago 3 cm", "Colocar una hemiartroplastia bipolar sin tocar el manguito", "Dejar el brazo sin cabestrillo con elevación forzada el día 1"], 0, "La altura correcta deltoidea previene luxación y la consolidación del troquíter devuelve rotación externa activa."),
                preg("Tres meses después de una RSA de revisión por aflojamiento, un paciente sufre su tercera luxación anterosuperior. La radiografía bilateral calibrada muestra que el húmero operado quedó 2 cm más corto que el sano y la glenosfera de 36 mm está muy medializada. ¿Cuál es la corrección mecánica adecuada?", ["Revisar para restaurar la longitud humeral (espaciador proximal o revisión de vástago), ampliar/lateralizar la glenosfera (ej. 40–42 mm), resecar pinzamientos inferiores y valorar inserto retentivo", "Realizar una cuarta reducción cerrada y mandar a fisioterapia libre", "Acortar 2 cm más el húmero para que no choque", "Seccionar el músculo deltoides anterior"], 0, "Corregir el acortamiento humeral y lateralizar la glenosfera restablece la tensión y envoltura deltoidea ('deltoid wrap')."),
                preg("¿Por qué el lavado cutáneo estándar con clorhexidina sola no elimina completamente Cutibacterium acnes antes de una prótesis de hombro y qué medida preoperatoria adicional tiene evidencia sólida?", ["Porque C. acnes reside profundamente dentro de las glándulas sebáceas y folículos pilosos; la aplicación tópica de gel de peróxido de benzoilo al 5 % las 48 h previas penetra los folículos y reduce significativamente la carga bacteriana", "Porque C. acnes es un virus resistente a antisépticos", "Porque solo vive en la articulación de la rodilla", "Basta tomar amoxicilina oral 1 mes antes"], 0, "El peróxido de benzoilo penetra las glándulas sebáceas donde la clorhexidina superficial no alcanza, reduciendo la colonización intraoperatoria por C. acnes."),
                preg("Un paciente de 74 años con RSA implantada hace 8 meses con evolución inicial excelente refiere dolor agudo posterior tras levantarse apoyado en los brazos de una silla y pierde de golpe la elevación activa. La TC muestra fractura desplazada en la raíz de la espina escapular (Levy Tipo III). ¿Por qué este tipo conlleva el peor pronóstico funcional?", ["Porque desestabiliza e interrumpe la inserción de casi todo el músculo deltoides (haces medio y posterior), anulando el motor único de la RSA", "Porque lesiona el nervio mediano", "Porque provoca inmediatamente luxación del codo", "Porque es idéntica a un esguince acromioclavicular grado I"], 0, "La fractura Levy Tipo III en la raíz de la espina desconecta mecánicamente el deltoides posterior y medio, generando pérdida severa de elevación."),
                preg("Un paciente de 68 años con artropatía de manguito presenta pseudoparálisis EN ELEVACIÓN y además un signo de la trompeta / incapacidad total para mantener la rotación externa activa (atrofia Goutallier 4 de infraespinoso Y redondo menor). ¿Qué gesto tendinoso añadido a la RSA recupera la rotación externa activa?", ["Transferencia del tendón del dorsal ancho (procedimiento de L'Episcopo modificado) hacia la cara posterolateral del húmero proximal", "Tenotomía aislada del bíceps", "Transferencia del pectoral mayor al acromion", "Liberación del túnel cubital"], 0, "La RSA por sí sola restaura elevación pero no rotación externa cuando falta también el redondo menor; la transferencia de dorsal ancho devuelve rotación externa activa."),
                preg("En una revisión de hombro donde es imprescindible extraer un vástago humeral largo cementado bien adherido, ¿qué nervio mayor corre grave peligro al realizar una ventana cortical u osteotomía humeral distal?", ["El nervio radial a su paso por el surco espiral posterior-lateral del húmero", "El nervio femoral", "El nervio ciático", "El nervio obturador"], 0, "Al extender una ventana u osteotomía humeral hacia la diáfisis media/distal o pasar cerclajes, el nervio radial corre pegado al hueso y debe protegerse."),
                preg("Al realizar una reconstrucción glenoidea tipo BIO-RSA (injerto de cabeza humeral detrás de la metaglena), ¿cuál es el requisito mecánico indispensable para que el injerto consolide sin aflojarse?", ["Que el poste o tornillo central largo de la metaglena atraviese el injerto y se ancle al menos 10–15 mm dentro del hueso escapular nativo con compresión firme", "Dejar el poste central flotando únicamente dentro del injerto esponjoso", "Colocar la metaglena en 20° de inclinación superior", "No usar tornillos periféricos"], 0, "Sin anclaje sólido en la bóveda escapular nativa, el injerto se reabsorbe y toda la metaglena se desprende."),
            ],
            "caso": {
                "titulo": "Conversión de TSA anatómica fallida a RSA con defecto glenoideo posterior",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 70 años operado hace 8 años de prótesis total anatómica (TSA) de hombro derecho. Desde hace 10 meses perdió la elevación activa (pseudoparálisis 35° activa, 140° pasiva) y refiere dolor nocturno sordo. Radiografías y TC 3D muestran aflojamiento del componente glenoideo de polietileno, erosión glenoidea posterior de 22° (Walch B3), ascenso cefálico y vástago humeral modular convertible completamente osteointegrado. VSG 10 mm/h y PCR 4 mg/L. ¿Cuál es tu preparación preoperatoria y plan de muestreo obligatorio?",
                        "opciones": [
                            {"t": "Indicar gel de peróxido de benzoilo 5 % las 48 h previas, planear conversión en 3D a RSA aprovechando el vástago humeral convertible y tomar obligatoriamente >=5 cultivos profundos de tejidos incubados durante 14 días para descartar Cutibacterium acnes pese a PCR/VSG normales", "ok": True, "ir": "n2", "fb": "Planificación impecable: nunca confíes en PCR/VSG normales para descartar C. acnes en hombro y aprovecha la plataforma convertible para evitar morbilidad humeral."},
                            {"t": "Omitir cultivos intraoperatorios porque VSG y PCR son completamente normales y realizar otra TSA anatómica", "ok": False, "ir": "n1", "fb": "Doble error grave: >50 % de las infecciones por C. acnes cursan con PCR/VSG normales, y sin manguito rotador una nueva TSA anatómica fracasará de inmediato."},
                            {"t": "Realizar una osteotomía humeral extensa para arrancar el vástago convertible bien fijo antes de probar si es compatible", "ok": False, "ir": "n1", "fb": "Morbilidad innecesaria: si el vástago es convertible, está bien alineado y no hay sepsis purulenta, conservarlo ahorra fracturas y sangrado."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano retiras el polietileno aflojado, confirmas ausencia de purulencia y observas el defecto óseo posterior de 22° en la glenoide. ¿Cómo reconstruyes la glenoide para garantizar la longevidad de la RSA?",
                        "opciones": [
                            {"t": "Corregir la retroversión usando una metaglena aumentada metálica en cuña posterior (o aloinjerto/autoinjerto estructural) anclando el poste central >=10–15 mm en hueso escapular nativo en versión neutra e inclinación 0°–5° inferior, con glenosfera lateralizada sobresaliendo 3 mm abajo", "ok": True, "ir": "fin", "fb": "Técnica glenoidea de libro: preserva el stock óseo subcondral, evita la inclinación superior y previene tanto el scapular notching como la inestabilidad."},
                            {"t": "Fresar agresivamente la mitad anterior de la glenoide hasta desaparecer la bóveda ósea medializando 15 mm el centro de rotación", "ok": False, "ir": "n2", "fb": "Error clásico: el fresado excéntrico extremo destruye el hueso subcondral de soporte y medializa el hombro provocando inestabilidad y aflojamiento."},
                            {"t": "Implantar la metaglena siguiendo la erosión en 22° de retroversión y 15° de inclinación superior", "ok": False, "ir": "n2", "fb": "La inclinación superior y retroversión severa causan cizallamiento continuo, aflojamiento precoz y luxación."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La conversión a RSA con metaglena aumentada posterior concluye limpiamente (los 5 cultivos a 14 días resultan negativos). Tras rehabilitación progresiva el paciente recupera 135° de elevación activa indolora y vuelve a todas sus actividades cotidianas.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Reconstrucción compleja de mano y microcirugía avanzada
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-sub-mano-microcirugia-avanzada",
            "titulo": "Reconstrucción compleja de mano y microcirugía avanzada",
            "anio": "R4",
            "bloque": 4,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Reimplantes digitales complejos, transferencia de dedo del pie a mano, salvamento de muñeca y plexo",
            "minutos": 19,
            "preguntaInicial": "Un mecánico de 27 años sufrió amputación por aplastamiento del pulgar derecho a nivel de la articulación metacarpofalángica (no reimplantable en el accidente hace 6 meses) conservando intacta la articulación trapeciometacarpiana y los músculos tenares: ¿qué procedimiento microquirúrgico devuelve la mejor pinza, longitud y sensibilidad al pulgar y qué dedo del pie se selecciona según la prioridad estética frente a morbilidad donante?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "En la cirugía reconstructiva avanzada de la mano y la extremidad superior, el residente de cuarto año aborda los escenarios más desafiantes de preservación funcional: reconstrucción de un pulgar amputado mediante transferencia microquirúrgica de dedo del pie a mano, manejo de manos mutiladas bajo el concepto de 'piezas de repuesto', rescate definitivo de muñecas destruidas y reconstrucción tardía de parálisis completas del plexo braquial mediante transferencias musculares libres funcionantes.",
                "secciones": [
                    {
                        "h": "1. Reconstrucción del pulgar amputado y transferencia microquirúrgica de dedo del pie a mano",
                        "rotulos": ["El pulgar = 40–50 % mano", "Niveles de amputación", "Hallux vs 2.° dedo del pie"],
                        "puntos": [
                            "El pulgar aporta entre el 40 % y el 50 % de la función global de la mano por su capacidad única de oposición contra los cuatro dedos largos; su reconstrucción se planifica sistemáticamente según el nivel de pérdida (tercio distal, tercio medio alrededor de la MCF y tercio proximal con pérdida de CMC-1).",
                            "En pérdidas del tercio DISTAL (distal a la articulación IF): suele bastar conservación de longitud con colgajos locales (avance volar de Moberg <1.5–2 cm, colgajo neurovascular en isla de Littler del borde cubital del dedo medio o colgajo en cometa de Foucher de la 1.ª arteria metacarpiana dorsal). En pérdidas a nivel de la IF o falange proximal (tercio medio) con articulación CMC-1 y músculos tenares sanos, el estándar de oro en adultos trabajadores es la TRANSFERENCIA MICROQUIRÚRGICA DE DEDO DEL PIE A MANO.",
                            "Elección del dedo donante del pie: 1) Transferencia del HALLUX (gran dedo del pie, especialmente la variante 'trimmed great toe' o colgajo 'wrap-around' de Morrison que envuelve un injerto óseo de cresta ilíaca): proporciona la fuerza de pinza, el ancho de pulpejo y la apariencia más cercanas al pulgar nativo, a costa de mayor alteración estética y de despegue en el pie donante; 2) Transferencia del SEGUNDO DEDO DEL PIE: ofrece excelente longitud, articulación móvil, mínima secuela cosmética y funcional en el pie (se cierra en V dejando un pie de 4 dedos casi imperceptible), siendo de elección en niños, amputaciones múltiples de dedos y pérdidas a nivel metacarpiano.",
                            "En amputaciones congénitas (aplasia del pulgar Blauth IIIB–V) o pérdidas traumáticas proximales con destrucción de la articulación CMC-1 y los músculos tenares (donde no hay motor basal para un dedo del pie), la POLICIZACIÓN DEL ÍNDICE (transposición neurovascular del dedo índice a la posición del pulgar manteniendo su función intrínseca) sigue siendo el procedimiento reconstructivo magistral.",
                            "La anatomía vascular crítica para toda transferencia de pie a mano es la primera arteria metatarsiana dorsal (FDMA, rama de la arteria pedia; su recorrido superficial o profundo respecto al primer músculo interóseo dorsal define la facilidad de disección; si es hipoplásica se usa la arteria metatarsiana plantar), unida a venas dorsales de la safena magna y coaptación de los nervios digitales plantares del pie a los nervios digitales del pulgar (logrando discriminación de 2 puntos de 8–12 mm).",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-microcirugia.png",
                            "Principios microquirúrgicos de anastomosis vascular arterial/venosa y neurorrafia en transferencia de dedo del pie a mano y reimplantes.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Mano catastrófica, reimplantes complejos y el principio de 'piezas de repuesto'",
                        "rotulos": ["Concepto 'spare parts'", "Reimplante heterotópico", "Puentes venosos en avulsión"],
                        "puntos": [
                            "Ante una mano gravemente mutilada por maquinaria industrial, prensa o explosión, la prioridad en las primeras horas es evaluar con frialdad qué dedos son realmente reimplantables y aplicar el principio estratégico de 'PIEZAS DE REPUESTO' ('spare parts surgery'): nunca deseches a la basura un dedo amputado no reimplantable antes de revisar si puede donar piel neurovascular intacta (colgajo en filete 'fillet flap'), injerto óseo, injerto tendinoso, injerto nervioso o un segmento vascular para reconstruir el pulgar o el resto de la mano.",
                            "El REIMPLANTE HETEROTÓPICO (reimplantar un dedo amputado mejor conservado —ej. el índice o el medio— sobre el muñón de un pulgar destruido por aplastamiento) es una maniobra salvadora que devuelve inmediatamente un pulgar funcional en una sola cirugía.",
                            "En lesiones por avulsión de anillo (clasificación de Urbaniak: Clase I circulación intacta; Clase II circulación comprometida pero hueso intacto; Clase III desguantamiento completo o amputación): la tracción rompe la íntima arterial a lo largo de varios centímetros ('signo de la cinta roja' o red ribbon sign). Intentar anastomosis directa dentro de la zona dañada fracasa por trombosis inmediata; el éxito exige resecar todo el vaso contuso y utilizar PUENTES VENOSOS AUTÓLOGOS (tomados de la cara volar de la muñeca o dorso del pie) o transferencia de la arteria digital de un dedo adyacente.",
                            "El concepto de 'mano básica aceptable' (Del Piñal / Wei) recuerda que una mano funcional requiere al menos un pulgar opuesto y dos dedos largos sensibles con espacio interdigital libre (primera comisura amplia sin contractura en aducción); si se retrae la primera comisura, requiere liberación del aductor/1.er interóseo dorsal y cobertura con Z-plastia de 4 colgajos o colgajo libre delgado (ALT o lateral de brazo).",
                            "En el posoperatorio de reimplantes complejos y transferencias pie-a-mano, la vigilancia horaria las primeras 48–72 h (color, temperatura >30–32 °C, llenado capilar, turgencia y saturación/Doppler), habitación cálida, analgesia regional continua con catéter infraclavicular (bloqueo simpático que evita vasoespasmo) y aspirina/heparina protocolizada maximizan la supervivencia (>85–90 % en transferencias electivas).",
                        ],
                        "figura": fig_svg(
                            "r4-sub-mano-micro-avanzada.svg",
                            "Algoritmos de reconstrucción del pulgar, mano catastrófica, salvamento de muñeca y colgajo libre de gracilis en plexo.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Salvamento definitivo de muñeca: denervación, artrodesis parciales y artrodesis total",
                        "rotulos": ["Denervación NIA + NIP", "Artrodesis parciales", "Artrodesis total (10°–15° ext.)"],
                        "puntos": [
                            "Ante una muñeca crónicamente dolorosa por artrosis postraumática compleja, Kienböck IV, SLAC/SNAC IV o artritis reumatoide avanzada, el algoritmo escalonado de salvamento busca equilibrar alivio doloroso, fuerza y preservación del arco funcional (el llamado 'movimiento de lanzamiento de dardos' —dart-thrower's motion— ocurre principalmente en la articulación mediocarpiana).",
                            "La DENERVACIÓN SELECTIVA DE MUÑECA (neurectomía del nervio interóseo posterior —NIP— y de la rama terminal del nervio interóseo anterior —NIA— a través de una única incisión dorsal distal antes de la membrana interósea) es un procedimiento paliativo ambulatorio excelente con mínima morbilidad y sin inmovilización que logra alivio duradero en 65–75 % de pacientes seleccionados sin quemar puentes para futuras cirugías.",
                            "Las artrodesis parciales específicas se adaptan al patrón exacto de daño: artrodesis radioscafolunar (RSL, secuela de fractura intraarticular de radio distal con mediocarpiana sana -> añadir escisión del polo distal del escafoides para ganar gran movilidad mediocarpiana); artrodesis radiolunar (Chamay, en muñeca reumatoide con traslación cubital); y artrodesis de cuatro esquinas (SLAC/SNAC II–III).",
                            "Cuando existe destrucción pancarpal (radiocarpiana Y mediocarpiana) o falla previa de cirugías preservadoras en un paciente activo/trabajador manual, el estándar definitivo es la ARTRODESIS TOTAL DE MUÑECA fijada con placa dorsal contorneada desde el radio hasta el 3.er metacarpiano (respetando la pronosupinación de la ARCD!).",
                            "Posición funcional óptima de la artrodesis total de muñeca unilateral: 10° a 15° de EXTENSIÓN (maximiza la fuerza de prensión de los flexores de los dedos) y 5°–10° de desviación cubital. Excepción crítica en artrodesis BILATERAL de muñeca (ej. artritis reumatoide): fijar la mano dominante en 10° de extensión (para prensión y escritura) y la mano NO dominante en neutro o 5°–10° de flexión palmar para facilitar la higiene perineal y abotonarse.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-rizartrosis-dupuytren.png",
                            "Equilibrio estructural del carpo, del primer radio y de los arcos de la mano en procedimientos de salvamento.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Cirugía tardía del plexo braquial: transferencia muscular libre funcionante (FFMT de gracilis)",
                        "rotulos": ["Ventana >12–18 meses", "Gracilis libre funcionante", "Doble gracilis (Doi)"],
                        "puntos": [
                            "Cuando un paciente con lesión completa (C5-T1) o superior del plexo braquial llega a consulta después de 12 a 18 meses del trauma (o tras fracaso de reconstrucciones nerviosas previas), sus músculos nativos del brazo están irreversiblemente fibrosados y ninguna transferencia nerviosa podrá reinervarlos.",
                            "La solución microquirúrgica de vanguardia en estas lesiones crónicas es la TRANSFERENCIA MUSCULAR LIBRE FUNCIONANTE (FFMT) del músculo GRACILIS (Mathes-Nahai tipo II, irrigado por la arteria circunfleja femoral medial e inervado por la rama anterior del nervio obturador): se trasplanta el músculo entero al brazo anclándolo proximalmente en la clavícula/acromion y distalmente al tendón del bíceps (o extensores/flexores de los dedos), se anastomosan sus vasos a los vasos toracoacromiales y se coapta su nervio obturador a un nervio donante vivo (nervio espinal accesorio XI o 2–3 nervios intercostales).",
                            "Al aportar placas motoras FRESCAS y cortas cerca del nervio donante, el músculo gracilis se reinerva en 4 a 6 meses y alcanza fuerza de flexión de codo MRC 4/5 en ~75–85 % de los pacientes, incluso años después de la lesión original.",
                            "En parálisis panplexulares completas, el procedimiento de doble transferencia libre de gracilis (técnica de Doi) logra devolver simultáneamente flexión de codo + extensión de dedos (gracilis #1 inervado por XI par) y flexión de dedos para prensión básica (gracilis #2 inervado por nervios intercostales), transformando un brazo inerte en una extremidad auxiliar funcional.",
                            "Como complemento estabilizador del hombro flácido sin donantes disponibles (especialmente cuando el trapecio y el serrato anterior están sanos), la artrodesis glenohumeral (en ~20°–30° de abducción, 20°–30° de flexión anterior y 30°–40° de rotación interna, permitiendo llevar la mano a la boca y al bolsillo) elimina la subluxación dolorosa y crea una base estable para la flexión del codo.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-mano-micro-avanzada.svg",
                            "Principio de la transferencia libre funcionante de gracilis (FFMT) y posición óptima de artrodesis de hombro y muñeca.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Manejo de la contractura isquémica de Volkmann y reconstrucción tendinosa en dos tiempos",
                        "rotulos": ["Volkmann (FDP/FPL)", "Deslizamiento de Scaglietti", "Varilla de silicona (Hunter)"],
                        "puntos": [
                            "La contractura isquémica de Volkmann (secuela devastadora de un síndrome compartimental no diagnosticado del antebrazo) afecta de forma más intensa a los músculos del compartimento flexor PROFUNDO (flexor profundo de los dedos FDP y flexor largo del pulgar FPL, irrigados por la arteria interósea anterior) y a los nervios mediano y cubital.",
                            "Clasificación de Tsuge para guiar el tratamiento de Volkmann: Leve (afecta 2–3 dedos sin pérdida sensitiva -> fisioterapia, férulas dinámicas o alargamiento tendinoso fraccionado); Moderada (todos los dedos + pulgar en flexión fija + déficit sensitivo -> operación de deslizamiento proximal de los flexores de Scaglietti/Page o neurolisis + transferencias); y Severa (infarto completo muscular + parálisis nerviosa severa -> escisión completa del tejido muscular infartado + transferencia muscular libre funcionante de GRACILIS reinervada por el nervio interóseo anterior).",
                            "En roturas antiguas de tendones flexores en zona II con vaina digital cicatricial colapsada y poleas destruidas (donde un injerto tendinoso en un tiempo se adheriría irremediablemente), se aplica la reconstrucción tendinosa en DOS TIEMPOS DE HUNTER: Etapa 1 = escisión de cicatriz, reconstrucción de poleas A2 y A4 e implantación de una varilla flexible de silicona (prótesis de Hunter) para formar una nueva vaina pseudosinovial lisa durante 3 meses; Etapa 2 = reemplazo de la varilla por un injerto tendinoso libre (palmar largo o plantar delgado).",
                            "El éxito de cualquier reconstrucción tendinosa secundaria exige SIEMPRE articulaciones IFP/IFD pasivamente móviles antes de la cirugía ('un tendón nuevo nunca dobla una articulación rígida').",
                            "La estrecha colaboración con terapia ocupacional de mano (férulas dinámicas, control de edema y protocolos de movilidad activa controlada) determina al menos la mitad del resultado funcional.",
                        ],
                        "figura": fig_png(
                            "r3-man-nb3-microcirugia.png",
                            "Precisión microquirúrgica en la reinervación vascularizada y rescate funcional de secuelas graves del miembro superior.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Monitorización, anticoagulación racional y prevención de complicaciones en microcirugía",
                        "rotulos": ["Monitorización clínica horaria", "Bloqueo simpático regional", "Rescate vascular precoz"],
                        "puntos": [
                            "A pesar de décadas de debate, ningún fármaco anticoagulante potente (heparina en infusión plena, dextrano) compensa una anastomosis técnicamente imperfecta y solo eleva el riesgo de hematomas compresivos: la mayoría de centros modernos utilizan aspirina (81–325 mg/día) +/- profilaxis estándar con HBPM, priorizando una técnica microquirúrgica atraumática sin tensión.",
                            "La monitorización clínica de la isla cutánea del dedo transferido o del colgajo libre de gracilis cada hora durante las primeras 48 horas (y cada 2 horas hasta las 72 h) detecta precozmente signos de trombosis arterial (pálido, frío, sin llenado) o congestión venosa (violáceo, tenso, llenado <1 s), permitiendo reexploración inmediata en quirófano.",
                            "En el paciente con transferencia muscular libre de gracilis sin isla cutánea visible, un sensor de Doppler implantable colocado sobre la vena anastomosada permite monitorización continua en piso.",
                            "Prohibir estrictamente tabaco, nicotina en cualquier forma (parches/vapeo) y cafeína durante las primeras 3–4 semanas, manteniendo hidratación generosa, habitación tibia y analgesia continua mediante bloqueo infraclavicular o supraclavicular (cuyo bloqueo simpático produce vasodilatación periférica beneficiosa).",
                            "Informar con claridad al paciente sobre la sensibilidad protectora esperada (que tarda 6–12 meses en madurar a ~1 mm/día) previene quemaduras accidentales en los dedos recién reimplantados o transferidos.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-mano-micro-avanzada.svg",
                            "Protocolo de vigilancia microquirúrgica y rehabilitación protectora en cirugía reconstructiva compleja de mano.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario complejo mano/MS", "Condición clave", "Procedimiento de elección", "Perla funcional"],
                    "filas": [
                        ["Pérdida pulgar nivel MCF", "CMC-1 y tenares sanos", "Transferencia pie-a-mano (hallux o 2.° dedo)", "2.° dedo: mínima secuela en el pie"],
                        ["Pérdida pulgar + CMC-1", "Sin motor basal tenar", "Policización del dedo índice", "También estándar en aplasia Blauth IIIB–V"],
                        ["Artrosis pancarpal trabajador", "Radiocarpiana + mediocarp.", "Artrodesis total (10°–15° ext. + 5°–10° DC)", "Si bilateral: no dominante en ligera flexión"],
                        ["Plexo completo >18 meses", "Placas motoras muertas", "Gracilis libre funcionante (FFMT) + XI/IC", "Aporta placas motoras nuevas -> 4–6 m"],
                    ],
                },
                "banderas_rojas": [
                    "Desechar dedos amputados no reimplantables en una mano catastrófica antes de evaluar su uso como 'piezas de repuesto' (colgajos en filete, injertos de hueso, nervio o vasos).",
                    "Intentar una anastomosis directa sin puente venoso en una amputación por avulsión de anillo con 'signo de la cinta roja': la lesión intimal extensa provoca trombosis segura.",
                    "Realizar una artrodesis bilateral de muñeca fijando AMBAS muñecas en 20° de extensión: el paciente pierde la capacidad básica de realizar higiene perineal y abotonarse.",
                    "Intentar una transferencia nerviosa simple sobre el bíceps en una lesión del plexo braquial de >18–24 meses de evolución: el músculo fibrosado no responderá (requiere gracilis libre funcionante).",
                ],
                "perlas": [
                    "El pulgar representa 40–50 % de la función de la mano: con CMC-1 sana, la transferencia microquirúrgica de pie a mano (hallux recortado o 2.° dedo) es el estándar de oro.",
                    "En amputaciones proximales del pulgar sin CMC-1 ni tenares, la policización del dedo índice supera a cualquier prótesis.",
                    "La denervación selectiva de muñeca (NIA + NIP) alivia el dolor en ~70 % sin sacrificar movilidad ni quemar puentes para futuras fusiones.",
                    "Cuando pasaron >12–18 meses de una lesión de plexo braquial o en un Volkmann severo, la transferencia libre funcionante de GRACILIS aporta músculo y placas motoras nuevas.",
                    "En artrodesis total unilateral de muñeca, fija en 10°–15° de extensión y 5°–10° de desviación cubital preservando siempre la pronosupinación.",
                ],
            },
            "guion": {
                "entrada": "La microcirugía reconstructiva avanzada de la mano demuestra hasta dónde puede llegar la ortopedia cuando se une biología, vascularización y creatividad quirúrgica: convertir un dedo del pie en un pulgar sensible, rescatar partes de un dedo perdido para salvar otro o trasplantar un músculo del muslo al brazo para devolver flexión del codo años después de una lesión de plexo. Hoy dominarás estas herramientas de cuarto año.",
                "puentes": [
                    "Empecemos por la reconstrucción del pulgar amputado: cuándo usar colgajos locales, cuándo transferir el hallux o el segundo dedo del pie y cuándo elegir policización.",
                    "Entremos a la mano catastrófica y el principio de piezas de repuesto, los reimplantes heterotópicos y el manejo con puentes venosos en lesiones por avulsión de anillo.",
                    "Pasemos a la muñeca destruida: desde la denervación selectiva hasta la posición exacta de la artrodesis total unilateral y bilateral.",
                    "Revisemos la solución moderna para lesiones tardías del plexo braquial (>18 meses): la transferencia muscular libre funcionante de gracilis y la artrodesis de hombro.",
                    "Analicemos la contractura isquémica de Volkmann y la reconstrucción tendinosa flexora en dos tiempos de Hunter.",
                    "Cerramos con el protocolo posoperatorio racional que protege las microanastomosis durante las primeras 72 horas críticas.",
                ],
                "cierre": "Llévate estas cuatro ideas clave: nunca tires un dedo no reimplantable sin evaluar piezas de repuesto, elige pie-a-mano si la CMC-1 está sana y policización si falta, fija la muñeca en 10 a 15 grados de extensión y recuerda al gracilis libre funcionante cuando el reloj de las placas motoras ya expiró. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "Wei FC et al. — Toe-to-Hand Transplantation: Principles and Long-Term Outcomes (Plast Reconstr Surg / Hand Clin)", "u": "https://pubmed.ncbi.nlm.nih.gov/11711955/"},
                {"t": "Doi K et al. — Free Functional Muscle Transfer (Double Gracilis) in Complete Brachial Plexus Avulsion (JBJS Am 2000)", "u": "https://pubmed.ncbi.nlm.nih.gov/10819276/"},
                {"t": "Del Piñal F — Extreme Thumb Losses and Spare-Parts Surgery in the Mutilated Hand (J Hand Surg)", "u": "https://pubmed.ncbi.nlm.nih.gov/20434022/"},
                {"t": "AAOS / OrthoInfo — Replantation, Wrist Fusion & Brachial Plexus Reconstruction", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/brachial-plexus-injuries/"},
            ],
            "tarjetas": [
                card("¿Qué dos requisitos basales debe conservar un muñón de pulgar para ser candidato ideal a transferencia microquirúrgica de pie a mano?", "Articulación trapeciometacarpiana (CMC-1) móvil e intacta y musculatura tenar funcionante."),
                card("¿Qué ventaja ofrece transferir el 2.° dedo del pie frente al gran dedo (hallux) en reconstrucción del pulgar?", "Mínima secuela funcional y estética en el pie donante (estándar en niños y amputaciones múltiples); el hallux recortado/wrap-around da mayor fuerza y ancho de pulpejo en adultos trabajadores."),
                card("¿Cuándo está indicada la policización del dedo índice en lugar de la transferencia de dedo del pie?", "En pérdidas proximales del pulgar con destrucción de la articulación CMC-1 y músculos tenares, y en aplasia congénita del pulgar Blauth IIIB–V."),
                card("¿En qué consiste el principio de 'piezas de repuesto' ('spare parts') en la mano catastrófica?", "Aprovechar piel neurovascular (colgajo en filete), hueso, tendones, nervios o vasos de dedos amputados no reimplantables para reconstruir el pulgar u otros dedos viables."),
                card("¿Qué es el 'signo de la cinta roja' en una avulsión digital por anillo y cómo se resuelve microquirúrgicamente?", "Equimosis longitudinal por avulsión y lesión intimal arterial extensa; exige resecar el segmento dañado y colocar puentes venosos autólogos fuera de la zona de lesión."),
                card("¿Qué dos nervios se seccionan en la denervación selectiva paliativa de la muñeca?", "La rama terminal del nervio interóseo posterior (NIP) y del nervio interóseo anterior (NIA), aliviando el dolor en ~70 % sin perder movilidad ni impedir cirugías futuras."),
                card("¿Cuál es la posición funcional óptima en una artrodesis total de muñeca unilateral vs bilateral?", "Unilateral: 10°–15° de extensión y 5°–10° de desviación cubital; Bilateral: mano dominante en ~10° de extensión y no dominante en neutro/ligera flexión palmar (higiene)."),
                card("¿Por qué la transferencia muscular libre funcionante (FFMT) de gracilis funciona en lesiones del plexo braquial de >2 años de evolución?", "Porque transfiere un músculo sano con placas motoras frescas (inervado por el nervio obturador coaptado al XI par o intercostales), superando la fibrosis irreversible del bíceps nativo."),
                card("¿Qué músculos del antebrazo son los más gravemente afectados en la contractura isquémica de Volkmann?", "El compartimento flexor PROFUNDO: flexor profundo de los dedos (FDP) y flexor largo del pulgar (FPL), irrigados por la arteria interósea anterior."),
                card("¿Cuál es el propósito de la varilla de silicona en la Etapa 1 de la reconstrucción tendinosa flexora en dos tiempos de Hunter?", "Inducir durante ~3 meses la formación de una nueva vaina pseudosinovial lisa y mantener el espacio bajo poleas reconstruidas A2/A4 antes de pasar el injerto tendinoso en la Etapa 2."),
                card("¿Cuál es la posición funcional recomendada en una artrodesis glenohumeral de salvamento tras parálisis completa del plexo braquial?", "Aproximadamente 20°–30° de abducción, 20°–30° de flexión anterior y 30°–40° de rotación interna (posición que permite llevar la mano a la boca y al bolsillo)."),
                card("¿Qué beneficio vascular adicional proporciona un catéter de bloqueo regional infraclavicular continuo tras un reimplante o transferencia pie-a-mano?", "Produce simpatectomía química regional que reduce el dolor y el vasoespasmo arterial reflejo durante las primeras 48–72 horas."),
            ],
            "preguntas": [
                preg("Un mecánico de 27 años sufrió amputación no reimplantable del pulgar derecho a nivel de la base de la falange proximal hace 6 meses; conserva intacta su articulación CMC-1 y los músculos tenares. ¿Qué procedimiento devuelve la mejor fuerza de pinza, longitud y sensibilidad discriminativa?", ["Transferencia microquirúrgica de dedo del pie a mano (hallux recortado/wrap-around o 2.° dedo del pie) con neurorrafia de nervios digitales", "Injerto cutáneo de espesor parcial sobre el muñón", "Artrodesis total de muñeca", "Amputación del índice sin policización"], 0, "Con CMC-1 y tenares sanos en un adulto trabajador, la transferencia microquirúrgica pie-a-mano es el estándar de oro reconstructivo."),
                preg("Un paciente de 26 años acude 22 meses después de una avulsión completa panplexular C5-T1 del plexo braquial (brazo completamente flácido, hombro inestable, sin ninguna recuperación previa). ¿Qué técnica microquirúrgica puede restaurar aún la flexión activa del codo?", ["Transferencia muscular libre funcionante (FFMT) del músculo gracilis anclado a clavícula y tendón bicipital, anastomosado a vasos toracoacromiales y reinervado por nervio espinal accesorio (XI) o intercostales", "Transferencia nerviosa de Oberlin sobre el bíceps fibrosado", "Neurorrafia directa en C5", "Infiltración de PRP en el bíceps"], 0, "Pasados 18–22 meses las placas motoras del bíceps están muertas; el gracilis libre aporta fibras musculares y placas motoras nuevas."),
                preg("Un operario sufre amputación por aplastamiento severo del pulgar y amputación limpia simultánea del dedo índice de la misma mano; el pulgar está completamente triturado e irreconstruible, pero el dedo índice amputado está íntegro y limpio. ¿Qué maniobra microquirúrgica creativa ofrece el mejor resultado funcional en urgencias?", ["Reimplante heterotópico del dedo índice sano sobre el muñón del pulgar (principio de piezas de repuesto)", "Desechar ambos dedos y cerrar los muñones", "Reimplantar solo el índice en su sitio original dejando la mano sin pulgar", "Guardar el índice en hielo seco para el mes siguiente"], 0, "El reimplante heterotópico prioriza el pulgar (40–50 % de la función manual) aprovechando la mejor pieza intacta disponible."),
                preg("Una paciente con artritis reumatoide severa y destrucción pancarpal dolorosa de AMBAS muñecas requiere artrodesis total bilateral. ¿En qué posición debes fijar la mano dominante y la mano no dominante?", ["Mano dominante en 10°–15° de extensión (fuerza de prensión/escritura) y mano NO dominante en neutro o 5°–10° de flexión palmar (higiene perineal)", "Ambas muñecas en 30° de hiperextensión", "Ambas muñecas en 45° de flexión palmar", "Ambas muñecas bloqueando también la pronosupinación en pronación fija"], 0, "Fijar ambas muñecas en extensión impide la higiene perineal; dejar la no dominante en neutro/ligera flexión preserva la autonomía personal."),
                preg("En una lesión por avulsión de anillo de dedo anular (Urbaniak III) que muestra el 'signo de la cinta roja' a lo largo de las arterias digitales, ¿qué detalle técnico es indispensable para lograr permeabilidad durante el reimplante?", ["Resecar toda la longitud de la arteria contusa hasta ver íntima sana bajo microscopio y reconstruir con un puente venoso autólogo (o transferencia arterial vecina)", "Suturar directamente los extremos arteriales contusos sin resecar el segmento lesionado", "Usar únicamente anticoagulación masiva sin reparar las venas", "Sumergir el dedo en hielo directo antes de operar"], 0, "Anastomosar dentro de la zona de lesión intimal por avulsión causa trombosis inmediata; los puentes venosos sortean la zona dañada."),
                preg("Un niño de 4 años con aplasia congénita completa del pulgar (Blauth tipo IV, 'pulgar flotante' sin metacarpiano ni CMC-1) es evaluado para reconstrucción. ¿Cuál es el procedimiento de elección mundial?", ["Policización del dedo índice (transposición neurovascular del índice a la posición del pulgar)", "Transferencia del gran dedo del pie sin CMC-1", "Férula nocturna hasta los 18 años", "Artrodesis de muñeca"], 0, "Ante ausencia congénita de CMC-1 y primer metacarpiano (Blauth IIIB–V), la policización del índice crea un pulgar móvil, fuerte y sensible."),
                preg("En un paciente con ruptura antigua de ambos flexores en zona II del dedo medio, vaina digital destruida y cicatriz severa (pero articulaciones IFP/IFD pasivamente móviles), ¿qué cirugía permite reconstruir la flexión evitando adherencias inmediatas?", ["Reconstrucción tendinosa en dos tiempos de Hunter (Etapa 1: reconstrucción de poleas A2/A4 + varilla de silicona 3 meses; Etapa 2: injerto tendinoso libre)", "Sutura directa forzada acortando 4 cm el tendón", "Artrodesis inmediata de MCF, IFP e IFD", "Fasciectomía palmar de Dupuytren"], 0, "La varilla de silicona de Hunter genera una nueva vaina pseudosinovial lisa que permite el deslizamiento del injerto tendinoso en el segundo tiempo."),
                preg("Un trabajador de 50 años tiene artrosis radiocarpiana dolorosa moderada pero desea evitar todavía cualquier rigidez por artrodesis y conservar toda su movilidad. ¿Qué procedimiento mínimamente invasivo alivia el dolor en ~70 % sin impedir futuras cirugías?", ["Denervación selectiva de la muñeca (neurectomía distal de NIP y NIA)", "Artrodesis total con placa dorsal", "Resección de toda la fila proximal y distal del carpo", "Liberación del túnel cubital"], 0, "La denervación selectiva de NIA y NIP se hace por una incisión dorsal pequeña, no requiere inmovilización ni impide fusiones posteriores."),
            ],
            "caso": {
                "titulo": "Reconstrucción tardía de avulsión panplexular mediante transferencia libre de gracilis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 25 años que sufrió una avulsión completa C5-T1 del plexo braquial izquierdo en accidente de moto hace 22 meses (nunca fue operado por haber estado en otro estado). Presenta extremidad superior izquierda flácida y atrófica sin flexión de codo ni función de hombro (músculos del brazo con fibrosis severa y silencio eléctrico en EMG), pero trapecio superior/medio intactos (XI par 5/5) y arcos pasivos completos en hombro y codo. ¿Qué estrategia reconstructiva puede devolverle flexión activa del codo hoy?",
                        "opciones": [
                            {"t": "Transferencia muscular libre funcionante (FFMT) del músculo gracilis (anclado a clavícula/acromion y tendón bicipital, anastomosado a vasos toracoacromiales y reinervado por el nervio espinal accesorio XI o nervios intercostales)", "ok": True, "ir": "n2", "fb": "Única solución biológica eficaz tras 22 meses: el gracilis libre trae fibras musculares vivas y placas motoras frescas listas para reinervarse en 4–6 meses."},
                            {"t": "Transferencia nerviosa aislada del XI par hacia el nervio musculocutáneo esperando que reviva el bíceps original", "ok": False, "ir": "n1", "fb": "Fracaso biológico garantizado: a los 22 meses las placas motoras del bíceps nativo ya degeneraron irreversiblemente."},
                            {"t": "Transferencia del pronador redondo al bíceps", "ok": False, "ir": "n1", "fb": "Imposible: en una lesión panplexular C5-T1 el pronador redondo también está completamente paralizado (0/5)."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 16 horas posoperatorias tras transferir el colgajo libre funcionante de gracilis (con pequeña isla cutánea monitora sobre el brazo medial), la enfermera te llama porque la isla cutánea cambió de rosada a pálida y fría, sin llenado capilar ni señal Doppler arterial audible. ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {"t": "Reexploración vascular de urgencia en quirófano de inmediato (evaluar acodamiento, hematoma compresivo o trombosis arterial, trombectomía y rehacer la anastomosis)", "ok": True, "ir": "fin", "fb": "Conducta salvadora: un colgajo pálido, frío y sin señal Doppler arterial es oclusión arterial aguda; solo el retorno inmediato a quirófano salva el músculo transferido."},
                            {"t": "Administrar una dosis oral de aspirina y volver a revisar la isla cutánea en 12 horas", "ok": False, "ir": "n2", "fb": "Error fatal para el colgajo: el músculo esquelético sufre necrosis irreversible en pocas horas de isquemia caliente."},
                            {"t": "Aplicar sanguijuelas medicinales sobre la isla cutánea pálida", "ok": False, "ir": "n2", "fb": "Contraindicado en isquemia arterial: las sanguijuelas tratan congestión venosa, jamás una arteria trombosada."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "En la reexploración inmediata evacúas un pequeño hematoma que comprimía el pedículo y rehaces la anastomosis arterial con flujo vigoroso (Acland positivo). El colgajo sobrevive al 100 % y a los 7 meses el paciente logra flexión activa del codo 4/5 contra resistencia.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Revisión de cirugía ligamentaria y preservación articular
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-sub-revision-lca-cartilago",
            "titulo": "Revisión de cirugía ligamentaria y preservación articular",
            "anio": "R4",
            "bloque": 4,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Revisión de LCA, trasplante alogénico osteocondral, trasplante meniscal y osteotomía de cadera Ganz PAO",
            "minutos": 19,
            "preguntaInicial": "Un futbolista de 24 años sufre su segunda ruptura del injerto de LCA; la TC 3D revela un túnel femoral mal posicionado (demasiado anterior y vertical) ensanchado a 16 mm y la radiografía lateral larga muestra una pendiente tibial posterior de 14°: ¿por qué debes hacer la revisión en DOS tiempos y qué dos gestos adicionales (osteotomía deflexora y tenodesis extraarticular lateral) previenen un tercer fracaso?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La preservación biológica articular en adultos jóvenes y activos representa una de las fronteras más apasionantes de la ortopedia de cuarto año. Cuando fracasa una reconstrucción previa de LCA, falta por completo un menisco, existe un defecto condral profundo o la cadera sufre displasia acetabular sintomática, el cirujano debe dominar el análisis sistémico de causas de falla (túneles, pendiente tibial, alineación coronal y lesiones periféricas), la cirugía de cartílago y menisco y la osteotomía periacetabular bernesa de Ganz.",
                "secciones": [
                    {
                        "h": "1. Revisión de ligamento cruzado anterior (LCA): análisis de falla, túneles y estrategia 1 vs 2 tiempos",
                        "rotulos": ["Error túnel femoral #1", "TC 3D de túneles (>12–14 mm)", "Pendiente tibial y LET"],
                        "puntos": [
                            "Antes de revisar un LCA fallido es obligatorio responder POR QUÉ falló el primero: la causa más frecuente (~50–60 %) es el ERROR TÉCNICO (túnel femoral demasiado ANTERIOR y VERTICAL —típica técnica transtibial antigua— que deja la rodilla inestable en rotación con pivot-shift positivo), seguida de lesiones periféricas NO diagnosticadas (esquina posterolateral EPL, lesión en rampa del menisco medial o raíz posterior meniscal), mala alineación ósea (varo o pendiente tibial posterior excesiva >12°–14°) y retorno deportivo prematuro (<9 meses).",
                            "Estudio preoperatorio innegociable en toda revisión de LCA: tele-radiografía en carga (eje varo/valgo), radiografía lateral larga de tibia (medir pendiente tibial posterior; normal ~7°–10°), RM (cartílago, meniscos, colaterales) y TOMOGRAFÍA COMPUTARIZADA 3D de rodilla para medir exactamente la posición y el diámetro de los túneles óseos previos.",
                            "Algoritmo 1 tiempo vs 2 tiempos según la TC 3D: 1) Revisión en UN TIEMPO si los túneles previos están completamente bien ubicados (reutilizables) O completamente mal ubicados lejos de la huella anatómica (sin chocar con los nuevos túneles) Y sin osteólisis severa; 2) Revisión en DOS TIEMPOS cuando los túneles previos se superponen parcialmente a los túneles anatómicos deseados O presentan ensanchamiento/osteólisis severa (>12–14 mm): Etapa 1 = retiro de implantes, desbridamiento e injerto óseo (autoinjerto o aloinjerto estructural impactado) en los túneles; Etapa 2 (4–6 meses después tras confirmar incorporación en TC) = reconstrucción anatómica definitiva.",
                            "Dos gestos modernos respaldados por ensayos aleatorizados (estudio STABILITY, Getgood et al.) que reducen a menos de la mitad la re-rotura en revisiones y atletas jóvenes con pivot-shift explosivo: 1) TENODESIS EXTRAARTICULAR LATERAL (LET, técnica modificada de Lemaire con banda de fascia lata pasada profunda al LCL) o reconstrucción del ligamento anterolateral (ALL); y 2) OSTEOTOMÍA TIBIAL DEFLEXORA DE CIERRE ANTERIOR cuando la pendiente tibial posterior supera 12°–14° en revisiones múltiples.",
                            "Selección de injerto en revisión de LCA: se prefieren autoinjertos de alta resistencia que no se hayan usado (hueso-tendón rotuliano-hueso HTH, tendón cuadricipital con taco óseo o isquiotibiales contralaterales), reservando aloinjertos no irradiados para casos multirevisión o pacientes de menor demanda (los aloinjertos irradiados tienen tasas de fracaso inaceptables en jóvenes <25 años).",
                        ],
                        "figura": fig_png(
                            "bases-nb3-artroscopia-rodilla.png",
                            "Anatomía artroscópica intraarticular de la rodilla: orientación anatómica de los túneles del LCA, superficies condrales y meniscos.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Restauración biológica de defectos condrales focales: microfractura, OATS, MACI y OCA",
                        "rotulos": ["Tríada: eje + ligamento + menisco", "Tamaño <2 vs >2–4 cm²", "Aloinjerto fresco (OCA) y MACI"],
                        "puntos": [
                            "Regla suprema de toda cirugía biológica de cartílago (y menisco): antes de reparar un defecto condral focal grado III–IV (ICRS), se DEBEN corregir las 'comorbilidades biomecánicas' de la rodilla —desalineación en varo/valgo (HTO/DFO), inestabilidad ligamentaria (LCA) y deficiencia meniscal—; de lo contrario, el cartílago nuevo se destruirá en meses.",
                            "Algoritmo según tamaño, profundidad subcondral y demanda en pacientes jóvenes (<45–50 años, SIN artrosis difusa en espejo ni estrechamiento articular):",
                            "1) Defectos pequeños (<2 cm²) sin pérdida ósea subcondral: estimulación medular (microfracturas/nanofracturas -> forma fibrocartílago tipo I, resultados decaen a los 2–5 años, contraindicada si se planea futura implantación de condrocitos porque daña el hueso subcondral) o autoinjerto osteocondral (OATS / mosaicoplastia tomada de bordes no carga trocleares -> aporta cartílago hialino verdadero inmediato).",
                            "2) Defectos medianos a grandes (>2–4 cm²) superficiales (hueso subcondral sano): IMPLANTACIÓN DE CONDROCITOS AUTÓLOGOS EN MATRIZ (MACI, tercera generación en 2 tiempos: Etapa 1 biopsia artroscópica de cartílago + expansión celular en laboratorio; Etapa 2 implantación de membrana sembrada fijada con fibrina -> excelente cartílago tipo hialino, ideal también en rótula y tróclea).",
                            "3) Defectos grandes (>2–4 cm²) con PÉRDIDA ÓSEA SUBCONDRAL profunda (osteocondritis disecante fallida, osteonecrosis focal o fractura impactada): ALOINJERTO OSTEOCONDRAL FRESCO (OCA, almacenado en medio nutritivo a 4 °C e implantado en <28 días para preservar condrocitos vivos, tallado a presión 'press-fit' sin tornillos en un solo acto quirúrgico): estándar de oro actual en lesiones osteocondrales masivas y fallas previas, sin necesidad de inmunosupresión sistémica (el cartílago es inmunoprivilegiado; lavar bien la médula del hueso donante con lavado pulsátil).",
                        ],
                        "figura": fig_svg(
                            "r4-sub-revision-lca-cartilago.svg",
                            "Algoritmos de revisión de LCA (1 vs 2 tiempos, LET, pendiente), cirugía de cartílago (MACI/OCA), trasplante meniscal y PAO de Ganz.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Trasplante alogénico de menisco (MAT): indicaciones estrictas y técnica",
                        "rotulos": ["Síndrome posmeniscectomía", "Fijación de raíces óseas", "No en artrosis avanzada"],
                        "puntos": [
                            "La pérdida total o subtotal de un menisco (especialmente el menisco LATERAL, donde el cóndilo convexo sobre meseta convexa dispara >200 % la presión de contacto) conduce a dolor compartimental precoz y osteoartrosis acelerada ('síndrome posmeniscectomía').",
                            "Indicaciones estrictas del Trasplante Alogénico de Menisco (MAT): paciente joven (<45–50 años), dolor unicompartimental incapacitante tras meniscectomía total/subtotal, rodilla ESTABLE (o estabilizada simultáneamente con LCA), eje mecánico ALINEADO (o corregido con HTO/DFO simultánea) y ausencia de artrosis avanzada (espacio articular conservado >=2 mm en proyección de Rosenberg a 45° de flexión y sin aplanamiento condilar ni grandes osteofitos).",
                            "El emparejamiento exacto del tamaño del menisco donante fresco-congelado (no irradiado) mediante mediciones calibradas en radiografías (método de Pollard) o RM (error máximo tolerado <5–10 %) es crucial: un menisco demasiado pequeño se desgarra por tensión excesiva; uno demasiado grande se extruye fuera de la articulación.",
                            "Principio técnico obligatorio: anclar firmemente AMBAS RAÍCES meniscales (anterior y posterior) en posición anatómica mediante puente óseo ('bone bridge in slot', preferido en menisco lateral donde las raíces están muy juntas) o tacos óseos en túneles ('bone plugs', común en menisco medial) + sutura periférica circunferencial a la cápsula; fijar solo partes blandas sin anclaje óseo radicular permite extrusión y pérdida de la tensión en aro ('hoop stress').",
                            "El MAT alivia el dolor y mejora la función en ~75–85 % de los pacientes a 5–10 años (permitiendo actividades recreativas de bajo-moderado impacto, aunque se desaconsejan deportes de contacto extremo), retrasando la prótesis años o décadas.",
                        ],
                        "figura": fig_png(
                            "bases-nb3-cartilago-capas.png",
                            "Microarquitectura del cartílago articular hialino y preservación de la interfaz osteocondral en trasplantes biológicos.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Osteotomía periacetabular bernesa de Ganz (PAO) en displasia de cadera del adulto joven",
                        "rotulos": ["Displasia LCEA <20°", "Columna posterior intacta", "4 cortes poligonales"],
                        "puntos": [
                            "La displasia acetabular del adulto joven (ángulo centro-borde lateral de Wiberg LCEA <20°, índice acetabular de Tönnis >10°–13°, rotura de la línea de Shenton) sobrecarga el borde superolateral del acetábulo generando hipertrofia/desgarro del labrum y artrosis terminal antes de los 40–50 años.",
                            "La OSTEOTOMÍA PERIACETABULAR BERNESA DE GANZ (PAO) es el estándar de oro mundial para adultos jóvenes sintomáticos (fisis trirradiada cerrada, típicamente 15–40 años) con displasia acetabular (LCEA <20°), articulación CONGRUENTE en abducción y SIN artrosis avanzada (Tönnis grado 0–1, espacio articular conservado >=2–3 mm).",
                            "Ventajas revolucionarias de la PAO de Ganz frente a osteotomías pélvicas anteriores: 1) Se ejecuta a través de un ÚNICO abordaje anterior (Smith-Petersen modificado preservando abductores); 2) Realiza cuatro cortes óseos poligonales (corte isquiático incompleto, osteotomía de rama superior del pubis, osteotomía supraacetabular ilíaca y corte retroacetabular) manteniendo COMPLETAMENTE INTACTA LA COLUMNA POSTERIOR -> aporta estabilidad mecánica inmediata del anillo pélvico permitiendo marcha con muletas temprana y mantiene intacto el diámetro del canal de parto vaginal en mujeres jóvenes; 3) Preserva la irrigación sanguínea del fragmento acetabular (arteria glútea inferior/obturatriz); y 4) Permite gran corrección tridimensional (cobertura lateral LCEA ~30°–35°, cobertura anterior y corrección de retroversión).",
                            "Regla de oro diagnóstica: en la displasia acetabular verdadera (LCEA <20°), una artroscopía de cadera aislada está CONTRAINDICADA (puede asociarse artroscopía solo como complemento de la PAO para reparar un labrum roto o resecar un Cam concomitante).",
                            "Complicaciones principales de la PAO (curva de aprendizaje empinada): neuropraxia del nervio femorocutáneo lateral (muy frecuente ~30 %, generalmente transitoria), lesión del nervio ciático o femoral (1–2 %), fractura intraarticular inadvertida, no unión de la rama púbica y sobrecorrección anterior creando pinzamiento tipo Pincer iatrogénico.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hto-cadera.png",
                            "Concepto de preservación articular de cadera y corrección biomecánica para descargar el cartílago antes de la artrosis terminal.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "5. Osteotomía femoral proximal, luxación quirúrgica segura de Ganz y preservación combinada",
                        "rotulos": ["Luxación segura de Ganz", "Preservar arteria CF medial", "Torsión femoral anormal"],
                        "puntos": [
                            "La luxación quirúrgica segura de la cadera (descrita por Ganz mediante abordaje lateral de Gibson + osteotomía trocantérea en 'flip' que preserva íntegro el músculo obturador externo y la rama profunda de la arteria circunfleja femoral medial) permite luxar la cabeza femoral con visión de 360° y riesgo mínimo de necrosis avascular (<1–2 %), siendo indispensable en deformidades severas de Perthes, deslizamientos epifisarios crónicos complejos, pinzamientos circunferenciales posteriores y trasplantes osteocondrales de cabeza femoral.",
                            "En adultos jóvenes con dolor de cadera por torsión femoral extrema (anteversión femoral >35°–40° que genera inestabilidad anterior, o retroversión femoral <0° que genera pinzamiento severo refractario a osteoplastia), la osteotomía femoral desrotatoria subtrocantérea o diafisaria con clavo intramedular corrige la causa mecánica real.",
                            "En la rodilla con lesión meniscal de la RAÍZ POSTERIOR (especialmente raíz posterior del menisco medial en adultos de 40–55 años que oyen un chasquido doloroso al agacharse -> biomecánicamente equivalente a una meniscectomía total con extrusión meniscal y osteonecrosis subcondral rápida), la reparación transtibial 'pull-out' con túneles óseos ha reemplazado a la meniscectomía logrando detener la progresión artrósica si no hay varo severo ni artrosis grado 3–4.",
                            "De igual modo, en toda reconstrucción de LCA revisa sistemáticamente el compartimento posteromedial con óptica de 70° (visión transcondílea de Gillquist) para no pasar por alto una LESIÓN EN RAMPA (desinserción meniscocapsular del cuerno posterior medial, presente en ~15–25 % de los LCA y causa oculta de inestabilidad rotacional residual).",
                            "Evaluar siempre el IMC, el tabaquismo y las expectativas deportivas antes de cirugías biológicas complejas: fumar reduce drásticamente el éxito de reparaciones meniscales, MACI, osteotomías y revisión de LCA.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-revision-lca-cartilago.svg",
                            "Criterios de preservación biológica avanzada en lesiones de raíz meniscal, lesiones en rampa y displasia de cadera.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Rehabilitación especializada y seguimiento longitudinal en preservación articular",
                        "rotulos": ["Protección de injertos biológicos", "Carga progresiva en PAO y OCA", "Resultados a 10–20 años"],
                        "puntos": [
                            "A diferencia de la prótesis (carga día 0), las cirugías de preservación biológica exigen disciplina estricta de descarga protegida durante 6 a 8 semanas para permitir la integración ósea de las osteotomías (PAO, HTO), los tacos óseos del OCA/MAT y la maduración temprana de los condrocitos en MACI.",
                            "En MACI y trasplante meniscal, el movimiento pasivo suave temprano (sin carga de cizallamiento en flexión profunda) nutre el cartílago por difusión sinovial y previene adherencias sin sobrecargar el implante.",
                            "En revisión de LCA (especialmente tras 2 tiempos o con osteotomía deflexora), el retorno deportivo al pivote competitivo suele diferirse a 10–12 meses exigiendo criterios funcionales estrictos (LSI >=90–95 % y evaluación psicológica).",
                            "Las series a 20 y 30 años de la PAO de Ganz (escuela de Berna y multicéntrico ANCHOR) demuestran preservación de la cadera nativa en ~60–75 % a 20 años en pacientes operados en estadio Tönnis 0–1, confirmando que intervenir ANTES de la artrosis cambia el destino de por vida.",
                            "La documentación prospectiva mediante PROMs específicos (IKDC/KOOS en rodilla; iHOT-12/HOS en cadera) permite validar el impacto real de estas técnicas de alta complejidad.",
                        ],
                        "figura": fig_png(
                            "bases-nb3-artroscopia-rodilla.png",
                            "Seguimiento funcional y criterios de protección biológica tras cirugía reconstructiva ligamentaria y condral.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario preservación", "Estudio clave previo", "Indicaciones / umbral", "Técnica de elección"],
                    "filas": [
                        ["Revisión de LCA", "TC 3D + Rx lateral larga", "Túnel >12–14 mm -> 2 tiempos; pend. >12°", "Injerto túnel -> revisión + LET (+/- deflexora)"],
                        ["Defecto condral >2–4 cm²", "Tele-Rx + RM cartílago", "Joven sin artrosis, eje/ligam. sanos", "MACI (superficial) u OCA fresco (subcondral)"],
                        ["Posmeniscectomía joven", "Rosenberg 45° + tele-Rx", "Dolor focal, espacio >=2 mm, estable", "Trasplante alogénico meniscal (raíces óseas)"],
                        ["Displasia cadera joven", "AP pelvis + falso perfil + RM", "LCEA <20°, congruente, Tönnis 0–1", "Osteotomía periacetabular de Ganz (PAO)"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una revisión de LCA en un solo tiempo a través de un túnel femoral previo ensanchado a 16 mm en posición parcialmente superpuesta: genera pérdida de fijación y re-rotura precoz.",
                    "Ejecutar un trasplante meniscal (MAT) o un aloinjerto osteocondral (OCA) en una rodilla con varo severo no corregido o LCA roto: la sobrecarga destruye el trasplante biológico en meses.",
                    "Indicar una artroscopía de cadera aislada (en vez de PAO de Ganz) en un adulto joven con displasia acetabular verdadera (LCEA <20°): provoca subluxación y artrosis acelerada.",
                    "Realizar meniscectomía simple en una rotura aguda de la raíz posterior del menisco medial en un adulto sin artrosis: equivale biomecánicamente a perder todo el menisco y acelera la artrosis.",
                ],
                "perlas": [
                    "La causa #1 de fracaso de un LCA primario es un túnel femoral mal colocado (demasiado anterior y vertical); solicita siempre TC 3D antes de revisar.",
                    "Añadir una tenodesis extraarticular lateral (LET, ensayo STABILITY) y corregir pendientes tibiales >12°–14° reducen drásticamente las re-roturas en revisiones de LCA.",
                    "Aloinjerto osteocondral fresco (OCA) = estándar en defectos condrales grandes (>2–4 cm²) con pérdida ósea subcondral en 1 solo tiempo (implantar <28 días sin inmunosupresión).",
                    "La PAO bernesa de Ganz conserva completamente INTACTA la columna posterior, dando estabilidad inmediata y preservando el canal de parto en mujeres jóvenes.",
                    "En toda cirugía biológica de rodilla verifica primero la tríada sagrada: alineación coronal (eje), estabilidad ligamentaria (LCA/EPL) e integridad meniscal.",
                ],
            },
            "guion": {
                "entrada": "Cuando un deportista de veinticinco años rompe por segunda vez su ligamento cruzado anterior, pierde su menisco o presenta displasia de cadera, poner una prótesis no es una opción: tu misión como R4 es salvar su articulación nativa con ciencia biomecánica y biología real. Hoy dominarás la revisión avanzada de LCA, el trasplante osteocondral y meniscal, y la osteotomía periacetabular de Ganz.",
                "puentes": [
                    "Empecemos analizando por qué fracasa un LCA primario, cómo usar la TC 3D para decidir uno o dos tiempos y por qué la tenodesis lateral y la pendiente tibial cambiaron la revisión moderna.",
                    "Pasemos a la restauración biológica del cartílago focal: cómo elegir entre OATS, MACI y aloinjerto osteocondral fresco respetando siempre el eje y la estabilidad.",
                    "Revisemos las indicaciones estrictas y los secretos técnicos de fijación radicular del trasplante alogénico de menisco.",
                    "Subamos a la cadera displásica del adulto joven para entender los cuatro cortes de la osteotomía periacetabular bernesa de Ganz y por qué conserva intacta la columna posterior.",
                    "Veamos también la luxación quirúrgica segura de Ganz, las lesiones de raíz meniscal y las lesiones en rampa ocultas.",
                    "Cerramos con los protocolos de descarga protegida y los resultados a veinte años de la preservación articular bien indicada.",
                ],
                "cierre": "Grábate la tríada de oro de la preservación biológica: alinea el hueso, estabiliza los ligamentos y protege el menisco antes de esperar que un injerto condral sobreviva; y ante una displasia verdadera de cadera con LCEA menor de 20 grados, la respuesta siempre es la PAO de Ganz, nunca una artroscopía aislada. Resuelve el caso clínico.",
            },
            "guias": [
                {"t": "Getgood AMJ et al. — Lateral Extra-Articular Tenodesis Reduces Failure of ACL Reconstruction (STABILITY Trial, AJSM 2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/31940222/"},
                {"t": "Ganz R et al. — A New Periacetabular Osteotomy for the Treatment of Hip Dysplasias (CORR 1988 / 30-Year Follow-Up)", "u": "https://pubmed.ncbi.nlm.nih.gov/27503179/"},
                {"t": "IMREF — International Meniscus Reconstruction Experts Forum Consensus on Meniscal Allograft Transplantation (AJSM 2015)", "u": "https://pubmed.ncbi.nlm.nih.gov/25934818/"},
                {"t": "Saris D et al. — Matrix-Applied Characterized Autologous Cultured Chondrocytes vs Microfracture (SUMMIT Trial, AJSM 2014)", "u": "https://pubmed.ncbi.nlm.nih.gov/24714783/"},
            ],
            "tarjetas": [
                card("¿Cuál es la causa técnica más frecuente de fracaso de una reconstrucción primaria de LCA?", "Malposición del túnel femoral (demasiado ANTERIOR y VERTICAL), que falla en controlar la estabilidad rotacional (pivot-shift)."),
                card("¿Qué estudio preoperatorio es indispensable antes de una revisión de LCA y qué diámetro de túnel suele indicar cirugía en DOS tiempos?", "TC 3D de rodilla (además de tele-Rx y lateral larga); túneles ensanchados >12–14 mm con osteólisis o superposición parcial indican revisión en 2 tiempos (1.° injerto óseo)."),
                card("¿Qué dos gestos complementarios reducen drásticamente la re-rotura en revisiones de LCA de alto riesgo?", "Tenodesis extraarticular lateral (LET, ensayo STABILITY) y corrección de pendiente tibial posterior >12°–14° mediante osteotomía deflexora."),
                card("¿Qué tres factores ('tríada de preservación') deben evaluarse y corregirse SIEMPRE antes o junto a un trasplante condral o meniscal?", "1) Alineación mecánica (eje coronal varo/valgo); 2) Estabilidad ligamentaria (LCA/LCP/EPL); y 3) Integridad del menisco."),
                card("¿Qué técnica biológica es el estándar de oro para un defecto osteocondral grande (>2–4 cm²) con pérdida ósea subcondral en un adulto joven?", "Aloinjerto osteocondral fresco (OCA, implantado en <28 días en un solo tiempo quirúrgico sin inmunosupresión sistémica)."),
                card("¿En qué consiste el MACI y cuál es su indicación principal en cirugía de cartílago?", "Implantación de condrocitos autólogos cultivados sobre membrana de colágeno en 2 etapas; indicado en defectos condrales grandes (>2–4 cm²) sin pérdida ósea subcondral profunda."),
                card("¿Por qué el trasplante alogénico de menisco (MAT) requiere fijación ósea de las raíces (puente o tacos óseos)?", "Para restaurar la tensión circunferencial en aro ('hoop stress') y evitar la extrusión radial del menisco trasplantado."),
                card("¿Cuál es la contraindicación principal del trasplante alogénico de menisco (MAT)?", "Artrosis avanzada con estrechamiento severo (<2 mm en proyección Rosenberg 45°), aplanamiento condilar u osteofitos grandes (o mala alineación/inestabilidad no corregidas)."),
                card("¿Cuál es la indicación de oro de la osteotomía periacetabular bernesa de Ganz (PAO)?", "Displasia acetabular sintomática del adulto joven (fisis cerrada, LCEA <20°) con articulación congruente y sin artrosis avanzada (Tönnis 0–1)."),
                card("¿Qué columna pélvica permanece COMPLETAMENTE INTACTA en la PAO de Ganz y qué dos beneficios produce?", "La COLUMNA POSTERIOR: proporciona estabilidad pélvica inmediata (permitiendo marcha con muletas temprana) y mantiene intacto el canal de parto en mujeres jóvenes."),
                card("¿Qué estructura vascular se protege al mantener intacto el músculo obturador externo durante la luxación quirúrgica segura de Ganz?", "La rama profunda de la arteria circunfleja femoral medial (principal irrigación de la cabeza femoral, manteniendo el riesgo de NAV <1–2 %)."),
                card("¿Qué es una 'lesión en rampa' del menisco medial y cómo se detecta en la artroscopía de LCA?", "Desinserción meniscocapsular posterior del cuerno posterior medial (15–25 % de LCA); se detecta inspeccionando el receso posteromedial a través de la escotadura intercondílea (visión de Gillquist con óptica de 70°)."),
            ],
            "preguntas": [
                preg("Un futbolista de 24 años sufre su segunda rotura del injerto de LCA; la TC 3D demuestra un túnel femoral anterior y vertical ensanchado a 16 mm que superpone parcialmente la huella anatómica, y la lateral larga mide una pendiente tibial posterior de 14°. ¿Cuál es la estrategia óptima?", ["Revisión en DOS tiempos: 1.° retiro de material, injerto óseo de túneles y valoración de osteotomía tibial deflexora de cierre anterior; 2.° a los 4–6 meses reconstrucción anatómica de LCA con autoinjerto + tenodesis extraarticular lateral (LET)", "Revisión inmediata en 1 tiempo reutilizando el túnel de 16 mm vertical con aloinjerto irradiado", "Meniscectomía total medial y alta deportiva en 3 meses", "Artroplastia unicompartimental de rodilla"], 0, "Túnel de 16 mm mal posicionado exige injerto óseo en 2 tiempos, y una pendiente >12°–14° + segunda falla ameritan osteotomía deflexora y LET."),
                preg("Una mujer activa de 26 años consulta por dolor inguinal profundo y cojera leve; radiografías muestran LCEA de 11°, ángulo de Tönnis de 18°, excelente congruencia en abducción y espacio articular completamente sano (Tönnis 0). ¿Cuál es el tratamiento definitivo de elección?", ["Osteotomía periacetabular bernesa de Ganz (PAO) para reorientar la cobertura acetabular preservando la columna posterior", "Artroscopía de cadera aislada con resección del borde acetabular", "Artroplastia total de cadera de primera intención", "Osteotomía de Salter con pivote en sínfisis"], 0, "En un adulto joven (fisis cerrada) con displasia acetabular severa (LCEA 11°) y cartílago sano, la PAO de Ganz es el estándar de oro mundial."),
                preg("Un hombre de 29 años presenta un defecto osteocondral profundo de 3.2 × 2.5 cm (con pérdida de 8 mm de hueso subcondral) en el cóndilo femoral medial por secuela de osteocondritis disecante fallida, con eje neutro, LCA y menisco sanos. ¿Qué procedimiento resuelve hueso Y cartílago hialino en un solo tiempo?", ["Trasplante de aloinjerto osteocondral fresco (OCA) tallado a presión", "Microfracturas aisladas", "Artroscopía con lavado simple", "Prótesis total de rodilla"], 0, "Un defecto >2–4 cm² con pérdida ósea subcondral profunda supera a microfracturas y MACI aislado; el OCA fresco restaura hueso y cartílago hialino en 1 etapa."),
                preg("Un paciente de 31 años operado hace 6 años de meniscectomía subtotal medial acude por dolor focal medial incapacitante; la proyección de Rosenberg muestra espacio articular de 3.5 mm (sin artrosis avanzada), pero la tele-radiografía revela 9° de varo tibial (MPTA 80°). Antes o junto con un trasplante alogénico de menisco medial (MAT), ¿qué debes hacer obligatoriamente?", ["Corregir el varo tibial mediante osteotomía tibial alta (HTO) valguizante para descargar el compartimento medial y evitar que el menisco trasplantado se desgarre", "Realizar el MAT dejando los 9° de varo intactos", "Fijar el menisco solo con 2 puntos capsulares sin anclar sus raíces", "Resecar también el menisco lateral"], 0, "Todo trasplante meniscal en una rodilla en varo severo fracasa si no se corrige el eje mecánico simultáneamente."),
                preg("¿Por qué la PAO de Ganz es especialmente favorable en mujeres jóvenes en edad fértil con displasia acetabular?", ["Porque preserva íntegra la columna posterior y el anillo pélvico verdadero, permitiendo estabilidad temprana y conservando intacto el canal de parto vaginal", "Porque se realiza por artroscopía sin incisiones", "Porque no requiere fluoroscopía ni tornillos", "Porque sustituye el acetábulo por titanio"], 0, "Al dejar continua la columna posterior, el diámetro del estrecho pélvico y la estabilidad del anillo se mantienen intactos."),
                preg("Un hombre de 48 años con rodilla sana (sin artrosis ni varo) siente un chasquido agudo en la parte posterior medial de la rodilla al levantarse de cuclillas; la RM confirma desgarro completo de la RAÍZ POSTERIOR del menisco medial con extrusión meniscal de 4 mm. ¿Cuál es el tratamiento óptimo?", ["Reparación artroscópica transtibial ('pull-out') de la raíz meniscal a su inserción anatómica", "Meniscectomía medial completa artroscópica", "Inmovilización con yeso 2 semanas y retorno libre", "Artroplastia total de rodilla"], 0, "Reparar anatómicamente la raíz posterior restaura el 'hoop stress' y previene la osteoartrosis acelerada y osteonecrosis subcondral."),
                preg("Según el ensayo aleatorizado STABILITY (Getgood et al.), ¿qué beneficio ofrece añadir una tenodesis extraarticular lateral (LET) a la reconstrucción de LCA en atletas jóvenes de alto riesgo o revisiones?", ["Reduce en más de la mitad la tasa de re-rotura del injerto y el pivot-shift rotacional residual", "Elimina la necesidad de rehabilitación posoperatoria", "Sustituye completamente el injerto intraarticular de LCA", "Cura la artrosis grado IV"], 0, "La LET controla la rotación anterolateral excesiva y protege al injerto intraarticular durante la maduración y el retorno deportivo."),
                preg("¿Qué músculo clave se preserva intacto durante la osteotomía trocantérea en 'flip' de la luxación quirúrgica segura de cadera de Ganz para proteger la irrigación de la cabeza femoral?", ["El músculo obturador externo (protege la rama profunda de la arteria circunfleja femoral medial)", "El músculo sartorio", "El músculo pectíneo", "El músculo tibial posterior"], 0, "El obturador externo blinda la rama profunda de la circunfleja femoral medial a su entrada posterior hacia los vasos retinaculares."),
            ],
            "caso": {
                "titulo": "Revisión de segundo fracaso de LCA con túnel ensanchado y pendiente tibial alta",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un futbolista amateur de 24 años que sufrió una segunda re-rotura de su LCA derecho (previamente operado con isquiotibiales y luego con aloinjerto). En la exploración tiene Lachman 3+ y pivot-shift explosivo 3+. Solicitas tele-radiografía (eje neutro), lateral larga de tibia (pendiente tibial posterior = 15°) y TC 3D (túnel femoral mal ubicado hacia anterior y dilatado a 16 mm, y túnel tibial dilatado a 15 mm). ¿Cuál es la planificación quirúrgica más sólida?",
                        "opciones": [
                            {"t": "Plan en DOS tiempos: Etapa 1 = retiro de implantes, desbridamiento e injerto óseo impactado de ambos túneles + osteotomía tibial deflexora de cierre anterior para bajar la pendiente a ~6°–8°; Etapa 2 (4–6 meses tras confirmar incorporación en TC) = revisión anatómica de LCA con autoinjerto (HTH o cuadricipital) + tenodesis extraarticular lateral (LET)", "ok": True, "ir": "n2", "fb": "Estrategia de subespecialista en medicina deportiva: ataca todas las causas raíz (túneles gigantes de 16 mm, pendiente tibial extrema de 15° e inestabilidad rotacional explosiva)."},
                            {"t": "Realizar una tercera revisión mañana en un solo tiempo usando otro aloinjerto irradiado dentro del túnel de 16 mm sin tocar la pendiente tibial", "ok": False, "ir": "n1", "fb": "Receta exacta para un tercer fracaso: aloinjerto irradiado + túnel de 16 mm mal colocado + pendiente de 15° garantizan re-rotura."},
                            {"t": "Realizar únicamente una tenodesis extraarticular lateral (LET) aislada sin reconstruir el LCA", "ok": False, "ir": "n1", "fb": "La LET es un complemento rotacional, nunca un sustituto de un LCA ausente en un atleta de 24 años."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la Etapa 2 artroscópica, tras comprobar consolidación completa de los túneles injertados y de la osteotomía deflexora en la TC, exploras el compartimento posteromedial con óptica de 70° a través de la escotadura intercondílea y descubres una desinserción longitudinal meniscocapsular de 1.5 cm del cuerno posterior medial ('lesión en rampa'). ¿Qué debes hacer?",
                        "opciones": [
                            {"t": "Reparar la lesión en rampa mediante suturas todo-dentro o a través de un portal posteromedial antes de fijar definitivamente el nuevo LCA", "ok": True, "ir": "fin", "fb": "Detalle de excelencia: reparar una lesión en rampa oculta elimina una causa clave de traslación anterior residual y protege el nuevo injerto de LCA."},
                            {"t": "Ignorarla porque la lesión en rampa nunca afecta la estabilidad de la rodilla", "ok": False, "ir": "n2", "fb": "Falso: biomecánicamente las lesiones en rampa aumentan la laxitud anterior y rotacional poniendo en riesgo el injerto revisado."},
                            {"t": "Resecar por completo el cuerno posterior del menisco medial", "ok": False, "ir": "n2", "fb": "Mutilar el cuerno posterior medial quita un freno secundario vital al LCA y acelera la artrosis medial."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completas la reparación de la rampa, la reconstrucción anatómica con autoinjerto de tendón cuadricipital y la LET de Lemaire. Tras 11 meses de rehabilitación basada en criterios (LSI 94 %), el paciente regresa al deporte con una rodilla completamente estable (pivot-shift negativo).",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Ortopedia pediátrica de alta complejidad
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-sub-pediatria-alta-complejidad",
            "titulo": "Ortopedia pediátrica de alta complejidad",
            "anio": "R4",
            "bloque": 4,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Osteotomías pélvicas (Salter, Pemberton, Dega, Ganz), columna pediátrica inicio temprano y salvamento",
            "minutos": 19,
            "preguntaInicial": "Evalúas a dos pacientes pediátricos: una niña de 3 años con displasia acetabular residual (índice acetabular 32°, cartílago trirradiado abierto, cadera concéntrica) y un niño de 5 años con escoliosis torácica severa progresiva de 68° (escoliosis de inicio temprano): ¿qué osteotomía pélvica eliges para la niña y por qué está CONTRAINDICADA una fusión espinal posterior definitiva extensa en el niño de 5 años?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La ortopedia pediátrica de alta complejidad exige una comprensión tridimensional del crecimiento esquelético y visceral: cada osteotomía pélvica interactúa con el cartílago trirradiado, y cada decisión en la columna de un niño menor de 10 años impacta directamente el desarrollo alveolar pulmonar para toda su vida adulta. En esta clase de cuarto año dominarás la selección exacta entre las osteotomías pélvicas (Salter, Pemberton, Dega, triple, Ganz y salvamento), las estrategias amigables con el crecimiento en escoliosis de inicio temprano (EOS) y las técnicas modernas de salvamento articular en secuelas graves de Perthes y epifisiolistesis.",
                "secciones": [
                    {
                        "h": "1. Osteotomías pélvicas pediátricas: redireccionales, acetabuloplastias y de salvamento",
                        "rotulos": ["Salter (completa, 18 m–6 a)", "Pemberton y Dega (incompletas)", "Salvamento (Chiari / Shelf)"],
                        "puntos": [
                            "La elección de la osteotomía pélvica en displasia del desarrollo de la cadera (DDC) residual o neuromuscular obedece a tres preguntas precisas: 1) ¿La cadera es CONGRUENTE o incongruente?; 2) ¿El cartílago TRIRRADIADO está abierto o cerrado?; y 3) ¿Dónde falta la cobertura (anterior, lateral o posterior)?",
                            "A) OSTEOTOMÍAS REDIRECCIONALES COMPLETAS (giran todo el acetábulo sin cambiar su volumen, requieren cadera concéntrica/congruente): 1) SALTER (18 meses a 6 años): corte completo desde escotadura ciática hasta EIAI pivotando sobre la sínfisis del pubis flexible; mejora cobertura anterior y lateral ~10°–15°, requiere cuña triangular de cresta ilíaca y clavijas (ojo: alarga ~1 cm y aumenta ligeramente presión); 2) TRIPLE OSTEOTOMÍA (Tönnis/Steel, 6–12 años con trirradiado abierto o cerrando): corta ilion, isquion y pubis dando mayor libertad de rotación; y 3) PAO DE GANZ (cartílago trirradiado CERRADO, adolescentes/adultos).",
                            "B) ACETABULOPLASTIAS INCOMPLETAS (remodelan la forma y reducen el volumen de un acetábulo grande/elíptico pivotando sobre el CARTÍLAGO TRIRRADIADO ABIERTO, SIN cortar el anillo completo -> autoinjerto estable sin necesidad de placas): 1) PEMBERTON (corte pericapsular curvo hasta la rama posterior del cartílago trirradiado -> excelente corrección ANTEROLATERAL en DDC clásica de 18 m–8 años); y 2) DEGA / SAN DIEGO (corte incompleto dejando intacta la cortical interna y/o posterior según dónde se coloque la cuña -> es la elección #1 en CADERA NEUROMUSCULAR / PCI porque corrige magníficamente la deficiencia POSTERIOR y LATERAL!).",
                            "C) PROCEDIMIENTOS DE SALVAMENTO (reservados EXCLUSIVAMENTE para caderas INCONGRUENTES o subluxadas irreductibles en niños mayores/adolescentes donde girar el acetábulo no encajaría la cabeza): 1) Osteotomía de CHIARI (desplazamiento medial de la pelvis distal usando el hueso ilíaco proximal y la cápsula interpuesta —que sufre metaplasia fibrocartilaginosa— como techo); y 2) Procedimiento de TECHO o 'SHELF' (Staheli: tiras de autoinjerto cortical/esponjoso sobre la cápsula anterolateral para ampliar el soporte).",
                            "Recordatorio clave en cadera espástica (PCI con índice de migración de Reimers >30–40 %): la reconstrucción moderna combina osteotomía femoral varizante-desrotatoria-acortadora (VDRO) + acetabuloplastia de Dega/San Diego + liberaciones musculares (aductores/psoas), logrando tasas de estabilidad >90 %.",
                        ],
                        "figura": fig_png(
                            "r3-pel-nb3-columnas.png",
                            "Anatomía tridimensional del acetábulo y columnas pélvicas que fundamenta el diseño de las osteotomías redireccionales e incompletas.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Escoliosis de inicio temprano (EOS): desarrollo pulmonar y síndrome de insuficiencia torácica",
                        "rotulos": ["EOS (<10 años)", "Desarrollo alveolar hasta 8 a", "Meta T1–T12 >=18–22 cm"],
                        "puntos": [
                            "La escoliosis de inicio temprano (EOS, Early-Onset Scoliosis) engloba TODAS las deformidades espinales diagnosticadas antes de los 10 años de edad independientemente de su etiología (clasificación C-EOS: Congénita por fallas de formación/segmentación, Neuromuscular, Sindrómica e Idiopática infantil/juvenil).",
                            "Concepto fisiológico que gobierna toda la cirugía de columna pediátrica: la multiplicación de alvéolos pulmonares continúa activamente desde el nacimiento hasta los 8 años de edad, y el volumen torácico se duplica entre los 5 y 10 años y vuelve a duplicarse en la adolescencia. Realizar una fusión espinal torácica extensa temprana en un niño menor de 8–10 años detiene el crecimiento del tórax, provoca SÍNDROME DE INSUFICIENCIA TORÁCICA (TIS, descrito por Campbell), enfermedad pulmonar restrictiva severa, hipertensión pulmonar y muerte prematura por cor pulmonale.",
                            "Regla métrica de Karol: lograr una altura de la columna torácica T1–T12 de al menos 18 cm (idealmente >=22 cm) al alcanzar la madurez esquelética es indispensable para conservar una capacidad vital forzada (CVF) >50 % y evitar insuficiencia respiratoria adulta.",
                            "Por lo tanto, el objetivo en la EOS NO es 'enderezar y fusionar' de inmediato, sino CONTROLAR LA CURVA MIENTRAS SE PERMITE EL CRECIMIENTO TORÁCICO Y PULMONAR hasta los 10–12+ años.",
                            "En la escoliosis idiopática INFANTIL (<3 años), el parámetro pronóstico clásico es la Diferencia del Ángulo Costovertebral de Mehta (RVAD): un RVAD <20° y fase 1 (sin superposición de la cabeza costal) indica >80–90 % de resolución espontánea; un RVAD >20° o fase 2 indica progresión inexorable que requiere tratamiento temprano con YESOS SERIADOS DE ELONGACIÓN-DEROTACIÓN-FLEXIÓN (yesos de Mehta/Cotrel bajo anestesia general cada 2–3 meses), capaces de CURAR por completo muchas curvas infantiles sin jamás operar.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-pediatria-compleja.svg",
                            "Selección de osteotomías pélvicas según congruencia/trirradiado y algoritmo amigable con el crecimiento en EOS.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Técnicas quirúrgicas amigables con el crecimiento en EOS: MCGR, VEPTR y hemivertebrectomía",
                        "rotulos": ["Barras magnéticas (MCGR)", "VEPTR en fusiones costales", "Resección de hemivértebra"],
                        "puntos": [
                            "Cuando una curva de EOS supera ~50°–60° y fracasa el yeso seriado o corsé (o es congénita/neuromuscular progresiva) en un niño <10 años, se indican sistemas quirúrgicos amigables con el crecimiento ('growth-friendly'):",
                            "1) BARRAS DE CRECIMIENTO CONTROLADAS MAGNÉTICAMENTE (MCGR, tipo MAGEC): sustituyeron ampliamente a las antiguas barras de crecimiento tradicionales (que exigían reoperar al niño cada 6 meses bajo anestesia general con altas tasas de infección y autofusión). Se anclan con fundaciones proximales y distales y se alargan en la CONSULTA EXTERNA en 2 minutos mediante un controlador magnético externo cada 3 meses (3–5 mm por sesión), verificando la longitud con ultrasonido para ahorrar radiación. (Vigilar tasa aún significativa de complicaciones mecánicas como falla del actuador, metalosis y 'ley de rendimientos decrecientes').",
                            "2) VEPTR (Vertical Expandable Prosthetic Titanium Rib): prótesis costal expansible diseñada específicamente para el síndrome de insuficiencia torácica con FUSIONES COSTALES CONGÉNITAS (ej. síndrome de Jarcho-Levin o escoliosis congénita con barra unilateral no segmentada + costillas fusionadas), realizando toracostomías de expansión que abren el hemitórax colapsado.",
                            "3) SISTEMAS DE CRECIMIENTO GUIADO (técnica de Shilla: fijación apical fija con tornillos deslizantes proximales y distales) y 4) Atadura vertebral anterior (VBT, Vertebral Body Tethering, para curvas flexibles cercanas al pico de crecimiento).",
                            "Excepción crucial en escoliosis CONGÉNITA por HEMIVÉRTEBRA COMPLETAMENTE SEGMENTADA única en la unión toracolumbar o lumbar: la resección posterior en un tiempo de la hemivértebra + fusión CORTA de solo 2–3 niveles (1 arriba y 1 abajo) a edad temprana (2–5 años) elimina la causa raíz de la deformidad sin comprometer el crecimiento torácico global ni requerir barras expansibles.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-escoliosis.png",
                            "Principios de corrección tridimensional y control progresivo del crecimiento en deformidades espinales pediátricas.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Salvamento articular de cadera pediátrica compleja: Perthes grave y SCFE severa",
                        "rotulos": ["Cabeza en bisagra (Perthes)", "Dunn modificado en SCFE", "Osteotomía de Imhäuser"],
                        "puntos": [
                            "En la enfermedad de Legg-Calvé-Perthes en niños mayores (>8 años, Herring grupo C con colapso >50 % del pilar lateral) o secuelas en adolescentes con deformidad en 'coxa magna / coxa breva' y abducción en bisagra ('hinged abduction'), el enfoque moderno trasciende el simple reposo: en fase activa temprana se busca contención quirúrgica (osteotomía femoral varizante o acetabuloplastia/Salter/triple según subluxación); en secuelas con bisagra lateral y trocánter mayor ascendido (coxa breva con cojera de Trendelenburg y pinzamiento), la luxación quirúrgica segura de Ganz permite realizar alargamiento relativo del cuello femoral (descenso distal del trocánter mayor), remodelación cabeza-cuello (osteocondroplastia) y eventualmente osteotomía valguizante de rescate.",
                            "En la epifisiolistesis femoral proximal (SCFE) GRAVE (ángulo de Southwick >50°–60°), la fijación in situ simple con un tornillo deja una deformidad severa en varo-extensión-retroversión que provoca pinzamiento femoroacetabular inmediato y destrucción rápida del cartílago acetabular.",
                            "Existen dos estrategias quirúrgicas mayores para SCFE grave: 1) Procedimiento de DUNN MODIFICADO mediante luxación quirúrgica segura de Ganz (desarrollo de un colgajo retinacular subperióstico que protege directamente los vasos epifisarios posteriores permitiendo reducir anatómicamente la epífisis en el cuello con excelente restauración anatómica, pero con curva de aprendizaje altísima y riesgo de NAV del 5–25 % según experiencia del centro —especialmente en inestables—); y 2) Osteotomía intertrocantérea flexora-valguizante-desrotatoria de IMHÄUSER (realineación extracapsular mucho más segura respecto a NAV, combinada a menudo con osteoplastia de la joroba metafisaria anterior).",
                            "En las SCFE INESTABLES agudas (el niño no puede apoyar ni con muletas, riesgo basal de NAV 20–40 % por la lesión vascular inicial), la reducción suave posicional (evitando maniobras forzadas bruscas), descompresión capsular del hematoma intraarticular y fijación estable urgente (<24 h) con 1–2 tornillos canulados (o Dunn modificado en centros con alta experiencia) optimizan la perfusión cefálica.",
                            "Recordar la regla de oro pediátrica en SCFE: toda SCFE en niño <10 años, <percentil 10 de talla/peso o con presentación atípica exige descartar endocrinopatía (hipotiroidismo, déficit de hormona de crecimiento, osteodistrofia renal) y valorar fijación profiláctica contralateral.",
                        ],
                        "figura": fig_png(
                            "r3-pel-nb3-columnas.png",
                            "Preservación de la perfusión cefálica y congruencia acetabular en secuelas complejas de cadera pediátrica.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "5. Manejo de infecciones osteoarticulares complejas y pseudoartrosis congénita de tibia",
                        "rotulos": ["PCT y Neurofibromatosis-1", "Protocolo Cross-Union (Paley)", "Osteomielitis SARM / Kingella"],
                        "puntos": [
                            "La pseudoartrosis congénita de tibia (PCT, asociada en >50–80 % a neurofibromatosis tipo 1 —NF1— por hamartoma fibroso perióstico patológico con hiperactividad osteoclástica e inhibición osteoblástica) ha sido históricamente una de las condiciones más frustrantes de la ortopedia infantil, con altas tasas de refractura y amputación.",
                            "El gran avance moderno en PCT es el PROTOCOLO DE UNIÓN CRUZADA ('Cross-Union' de Paley y Choi): 1) Resección radical de TODO el periostio hamartomatoso enfermo; 2) Fijación intramedular telescópica estable de la tibia (clavo Fassier-Duval) + fijación del peroné; 3) Injerto óseo autólogo abundante + BMP-2 + ácido zoledrónico IV adyuvante (bloquea la resorción osteoclástica aberrante de NF1); y 4) Creación intencional de una sinostosis tibiofibular sólida ('cross-union') que multiplica el área transversal resistente, logrando tasas de consolidación primaria sin refractura >90–95 %.",
                            "En fracturas pediátricas con arresto fisario parcial postraumático (barra ósea fisaria que produce deformidad angular progresiva o acortamiento, típico en fémur distal o tibia proximal Salter-Harris III–IV): si la barra ocupa <50 % del área fisaria (mapeada con TC/RM) y quedan >=2 años de crecimiento, la resección de la barra ósea con interposición de grasa autóloga o cemento (procedimiento de Langenskiöld) puede restaurar el crecimiento longitudinal; si supera el 50 %, se realiza epifisiodesis completa + corrección/alargamiento.",
                            "En el manejo de la osteomielitis aguda/subaguda pediátrica grave por SARM productor de leucocidina de Panton-Valentine (PVL), vigilar siempre trombosis venosa profunda séptica adyacente y embolias sépticas pulmonares.",
                            "La estrecha relación con genética, pediatría, neumología infantil y rehabilitación transforma el pronóstico de los síndromes ortopédicos pediátricos raros.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-pediatria-compleja.svg",
                            "Avances reconstructivos pediátricos: protocolo cross-union en PCT, resección de barras fisarias y salvamento de cadera.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Transición del paciente pediátrico complejo hacia el ortopedista de adultos",
                        "rotulos": ["Transición estructurada", "Vigilancia pulmonar y cadera", "Cuidado centrado en familia"],
                        "puntos": [
                            "Gracias a las cirugías modernas de preservación y alargamiento, los niños operados por DDC compleja, Perthes, EOS, PCI o hemimelias llegan hoy a la vida adulta con anatomías profundamente modificadas que exigen una TRANSICIÓN ESTRUCTURADA hacia ortopedistas de adultos familiarizados con cirugía compleja.",
                            "Entregar al paciente y su familia al cumplir 18 años un 'pasaporte quirúrgico' completo (diagnósticos genéticos, fechas de cirugías, modelos/marcas de implantes residuales, radiografías basales al terminar el crecimiento y función pulmonar en EOS) evita complicaciones en futuras cirugías de adulto (ej. una ATC tras una osteotomía de Chiari o VDRO previa).",
                            "En pacientes tratados con barras de crecimiento (EOS), el 'graduado' a los 12–14 años puede someterse a una fusión posterior definitiva controlada O, en casos bien equilibrados con autofusión estable sin dolor ni progresión, a observación sin reoperación mayor ('no final fusion' en casos seleccionados).",
                            "La toma de decisiones en ortopedia pediátrica compleja integra siempre tanto el consentimiento de los padres como el asentimiento progresivo del niño/adolescente conforme madura.",
                            "El éxito verdadero en ortopedia pediátrica se mide a los 25 y 40 años: un adulto sin dolor crónico, con buena función pulmonar y plena participación social.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-escoliosis.png",
                            "Seguimiento longitudinal desde la infancia hasta la madurez esquelética preservando función respiratoria y articular.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario pediátrico", "Edad / estado fisario", "Procedimiento de elección", "Clave anatómica / fisiológica"],
                    "filas": [
                        ["DDC residual congruente", "18 m–6/8 a (trirradiado abierto)", "Salter (completa) o Pemberton (incompleta)", "Remodelan/cubren anterolateral"],
                        ["Cadera espástica PCI", "Trirradiado abierto, def. post.", "Dega / San Diego + VDRO + liberaciones", "Dega cubre deficiencia posterior/lateral"],
                        ["Escoliosis inicio temp.", "<8–10 años (>50°–60° progres.)", "Yesos Mehta (<3 a) -> MCGR / VEPTR", "NO fusionar extenso -> meta T1–T12 >=18–22 cm"],
                        ["PCT (NF-1)", "Niño con no unión tibial cong.", "Protocolo Cross-Union + Fassier-Duval + ZA", "Resecar todo periostio hamartomatoso"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una fusión espinal torácica extensa definitiva en un niño menor de 8–10 años con EOS: detiene el crecimiento torácico y desencadena síndrome de insuficiencia torácica potencialmente mortal.",
                    "Ejecutar una osteotomía pélvica redireccional (Salter, Pemberton o PAO) en una cadera INCONGRUENTE o subluxada irreductible: provoca dolor y destrucción articular (requiere procedimiento de salvamento Chiari/Shelf).",
                    "Realizar una osteotomía incompleta de Pemberton o Dega en un adolescente con el cartílago trirradiado YA CERRADO: no puede pivotar sin fracturar la pelvis (elegir PAO de Ganz).",
                    "Tratar una pseudoartrosis congénita de tibia (NF-1) con un simple curetaje y placa sin resecar el periostio hamartomatoso patológico: fracaso y refractura casi garantizados.",
                ],
                "perlas": [
                    "Osteotomías pélvicas con trirradiado abierto: Salter (completa, pivote sínfisis), Pemberton (incompleta anterolateral para DDC) y Dega/San Diego (incompleta posterolateral, elección #1 en cadera espástica PCI).",
                    "En escoliosis de inicio temprano (EOS <10 años), el objetivo primario es el crecimiento pulmonar: alcanzar una altura torácica T1–T12 >=18–22 cm a la madurez.",
                    "En escoliosis infantil <3 años progresiva (RVAD de Mehta >20°), los yesos seriados de Mehta pueden curar completamente la deformidad sin cirugía.",
                    "En escoliosis congénita por hemivértebra única completamente segmentada, la hemivertebrectomía posterior + fusión corta (2–3 niveles) a los 2–5 años resuelve el problema definitivamente.",
                    "El protocolo Cross-Union (resección de periostio enfermo + clavo telescópico + injerto/BMP-2 + ácido zoledrónico + sinostosis tibiofibular) logra >90 % de unión sin refractura en PCT.",
                ],
            },
            "guion": {
                "entrada": "La ortopedia pediátrica de alta complejidad es un diálogo directo con la biología del crecimiento: si trabajas a favor de las fisis y del desarrollo pulmonar logras milagros; si trabajas en contra de ellos dejas secuelas para toda la vida. Hoy vas a dominar el mapa exacto de las osteotomías pélvicas infantiles, las técnicas amigables con el crecimiento en escoliosis de inicio temprano y el salvamento moderno en Perthes, SCFE y pseudoartrosis congénita de tibia.",
                "puentes": [
                    "Empecemos ordenando todas las osteotomías pélvicas —Salter, Pemberton, Dega, triple, Ganz y salvamento— según tres preguntas clave: congruencia, cartílago trirradiado y dirección del defecto.",
                    "Pasemos a la escoliosis de inicio temprano antes de los diez años y a la relación vital entre la altura torácica T1 a T12 y la supervivencia pulmonar.",
                    "Revisemos las herramientas quirúrgicas amigables con el crecimiento: yesos de Mehta, barras magnéticas, VEPTR y cuándo una hemivertebrectomía corta cura de raíz.",
                    "Entremos al salvamento de la cadera pediátrica grave en Perthes con cabeza en bisagra y en epifisiolistesis severa mediante Dunn modificado e Imhäuser.",
                    "Veamos el avance radical que representa el protocolo Cross-Union en la pseudoartrosis congénita de tibia y el manejo de barras óseas fisarias.",
                    "Cerramos destacando la importancia de una transición ordenada hacia el ortopedista de adultos al cumplir la mayoría de edad.",
                ],
                "cierre": "Llévate estas cuatro reglas de oro pediátricas: Dega para cadera espástica posterior, Pemberton/Salter para DDC con trirradiado abierto, jamás fusiones extensamente la columna torácica antes de los 8 a 10 años, y protege siempre los vasos retinaculares en la cadera del adolescente. Resuelve el caso clínico.",
            },
            "guias": [
                {"t": "Karol LA et al. — Pulmonary Function Following Early Thoracic Fusion in Non-Neuromuscular Scoliosis (JBJS Am 2008)", "u": "https://pubmed.ncbi.nlm.nih.gov/18519321/"},
                {"t": "Paley D — Congenital Pseudarthrosis of the Tibia: Biological and Biomechanical Considerations (Cross-Union, J Child Orthop 2019)", "u": "https://pubmed.ncbi.nlm.nih.gov/30996736/"},
                {"t": "Ziebarth K, Ganz R et al. — Capital Realignment for Moderate and Severe SCFE Using a Modified Dunn Procedure (CORR 2009)", "u": "https://pubmed.ncbi.nlm.nih.gov/19142692/"},
                {"t": "AAOS / OrthoInfo — Early-Onset Scoliosis & Developmental Dysplasia of the Hip", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/early-onset-scoliosis/"},
            ],
            "tarjetas": [
                card("¿Qué dos osteotomías pélvicas incompletas pivotan sobre el cartílago trirradiado abierto y en qué se diferencian?", "Pemberton (cubre principalmente anterolateral, ideal en DDC clásica) y Dega/San Diego (ajusta cobertura posterolateral, elección #1 en cadera espástica PCI)."),
                card("¿Sobre qué estructura pivota la osteotomía pélvica completa de Salter y en qué rango de edad se indica?", "Pivota sobre la sínfisis del pubis flexible; indicada en DDC residual congruente de 18 meses a 6 años (corrige 10°–15° de cobertura anterolateral)."),
                card("¿Cuándo están indicados los procedimientos pélvicos de SALVAMENTO (Chiari o Shelf) en lugar de osteotomías redireccionales?", "Exclusivamente en caderas INCONGRUENTES o subluxadas irreductibles (niños mayores/adolescentes) donde girar el acetábulo no lograría encaje concéntrico."),
                card("¿Por qué está contraindicada una fusión espinal torácica extensa en un niño menor de 8–10 años con EOS?", "Porque detiene el crecimiento torácico durante la fase crítica de multiplicación alveolar pulmonar, provocando síndrome de insuficiencia torácica y cor pulmonale."),
                card("¿Cuál es la altura torácica mínima T1–T12 a la madurez (regla de Karol) para evitar insuficiencia respiratoria restrictiva severa?", "Al menos 18 cm (idealmente >=22 cm) de longitud T1–T12."),
                card("¿Qué parámetro radiográfico (Mehta) predice progresión en la escoliosis idiopática infantil (<3 años) y cuál es su tratamiento inicial?", "Diferencia del ángulo costovertebral (RVAD) >20° o fase 2 predice progresión -> tratamiento con yesos seriados de Mehta (capaces de curar la curva sin cirugía)."),
                card("¿Qué ventaja principal ofrecen las barras de crecimiento controladas magnéticamente (MCGR) frente a las barras tradicionales en EOS?", "Permiten alargamientos ambulatorios en consulta cada 3 meses con un imán externo sin repetir cirugías bajo anestesia cada 6 meses."),
                card("¿Cuál es la indicación clásica de la prótesis costal expansible VEPTR en columna pediátrica?", "Síndrome de insuficiencia torácica asociado a escoliosis congénita con fusiones costales congénitas (ej. síndrome de Jarcho-Levin) mediante toracostomía de expansión."),
                card("¿En qué anomalía vertebral congénita está indicada una resección posterior + fusión CORTA temprana (2–5 años)?", "En una hemivértebra única completamente segmentada (especialmente toracolumbar o lumbar), curando la causa sin afectar el crecimiento torácico global."),
                card("¿Qué dos estrategias corrigen una deformidad grave de epifisiolistesis femoral proximal (SCFE, Southwick >50°–60°)?", "Procedimiento de Dunn modificado por luxación segura de Ganz (reducción anatómica intraarticular en centros expertos) u osteotomía intertrocantérea de Imhäuser (extracapsular con menor riesgo de NAV)."),
                card("¿Qué enfermedad genética se asocia en >50–80 % con la pseudoartrosis congénita de tibia (PCT) y qué logra el protocolo Cross-Union?", "Neurofibromatosis tipo 1 (NF-1); el protocolo Cross-Union (resección periostio enfermo + clavo telescópico + injerto/BMP-2 + zoledrónico + sinostosis tibiofibular) logra >90–95 % de unión sin refractura."),
                card("¿Qué porcentaje máximo de barra ósea fisaria postraumática permite intentar resección de barra (Langenskiöld) en un niño con >=2 años de crecimiento?", "Menos del 50 % del área transversal de la fisis mapeada en TC/RM (>50 % indica epifisiodesis completa + alargamiento/corrección)."),
            ],
            "preguntas": [
                preg("Un niño de 5 años con escoliosis infantil progresiva de 68° (T4-T12) fracasa al manejo con yesos seriados y corsé. Un colega propone realizar una fusión instrumentada posterior definitiva T3-L2 para enderezarlo de una vez. ¿Por qué esta propuesta está CONTRAINDICADA?", ["Porque la fusión torácica extensa antes de los 8–10 años detiene el crecimiento torácico y alveolar pulmonar causando síndrome de insuficiencia torácica (meta T1–T12 >=18–22 cm); requiere sistema amigable con el crecimiento (ej. MCGR)", "Porque los tornillos pediculares no existen para niños de 5 años", "Porque la curva de 68° se corregirá espontáneamente sola a los 7 años", "Porque las barras magnéticas solo sirven en adultos mayores"], 0, "Preservar el crecimiento torácico y pulmonar es la prioridad vital en la EOS (<10 años)."),
                preg("Un niño de 6 años con parálisis cerebral infantil espástica (GMFCS IV) presenta subluxación progresiva posterior-lateral de cadera derecha (índice de migración de Reimers 48 %, cartílago trirradiado abierto). Además de la osteotomía femoral varizante-acortadora (VDRO) y liberación de aductores, ¿qué osteotomía pélvica es la elección de oro para corregir su defecto acetabular posterior y lateral?", ["Acetabuloplastia incompleta de Dega (o San Diego)", "Osteotomía de Salter (que descubre hacia posterior)", "PAO de Ganz (requiere trirradiado cerrado)", "Procedimiento de Chiari en cadera reducible"], 0, "La osteotomía de Dega/San Diego corrige selectivamente la deficiencia acetabular posterolateral típica de la parálisis cerebral."),
                preg("Una niña de 3 años con DDC residual presenta cadera concéntrica y congruente pero acetábulo plano (índice acetabular 33°, deficiencia anterolateral, cartílago trirradiado abierto). ¿Cuáles dos osteotomías pélvicas son las opciones clásicas de elección?", ["Osteotomía de Salter o acetabuloplastia de Pemberton", "Osteotomía de Chiari o Shelf de salvamento", "PAO de Ganz", "Artroplastia total de cadera"], 0, "Con cartílago trirradiado abierto y cadera concéntrica de 3 años, tanto Salter como Pemberton brindan excelente cobertura anterolateral."),
                preg("Un lactante de 14 meses presenta escoliosis idiopática infantil progresiva de 38° con RVAD de Mehta de 26° (fase 2) y RM de neuroeje normal. ¿Cuál es el tratamiento de primera línea capaz de lograr curación completa sin cirugía?", ["Yesos seriados de elongación-derotación-flexión de Mehta recambiados cada 2–3 meses bajo anestesia", "Observación sin tratamiento hasta los 10 años", "Barras magnéticas inmediatas al año de edad", "Fusión posterior T2-L4"], 0, "En escoliosis infantil progresiva <2–3 años, los yesos seriados de Mehta aprovechan el crecimiento ultrarrápido logrando curación o retraso sustancial de la cirugía."),
                preg("Un niño de 4 años con neurofibromatosis tipo 1 presenta fractura y pseudoartrosis congénita refractaria del tercio distal de la tibia tras dos placas fallidas. ¿Qué protocolo quirúrgico contemporáneo ofrece >90 % de consolidación definitiva sin refractura?", ["Protocolo de unión cruzada ('Cross-Union': resección radical del periostio hamartomatoso + clavo telescópico + injerto autólogo/BMP-2 + ácido zoledrónico IV + sinostosis tibiofibular)", "Colocar una tercera placa lateral sin tocar el periostio fibroso", "Inmovilización con yeso bota durante 1 año", "Epifisiodesis femoral distal contralateral"], 0, "El protocolo Cross-Union ataca simultáneamente la biología aberrante de NF-1 y multiplica la resistencia mecánica creando una sinostosis tibiofibular."),
                preg("Una niña de 3 años presenta escoliosis congénita progresiva de 42° causada únicamente por una hemivértebra completamente segmentada en L1 (resto de la columna y costillas completamente normales). ¿Cuál es el tratamiento definitivo más efectivo?", ["Resección posterior de la hemivértebra L1 + fusión instrumentada corta (T12-L2) en un solo tiempo", "Barras de crecimiento magnéticas T2-L4", "VEPTR costal", "Observación hasta que llegue a 90°"], 0, "Una hemivértebra única segmentada se cura definitivamente con resección posterior y fusión ultracorta sin afectar el desarrollo pulmonar."),
                preg("Un niño de 9 años sufrió hace 1 año una fractura fisaria Salter-Harris IV de fémur distal y ahora desarrolla valgo progresivo; la TC/RM mapea una barra ósea fisaria lateral que ocupa el 25 % del área fisaria y le quedan 5 años de crecimiento. ¿Cuál es la intervención preservadora de crecimiento indicada?", ["Resección de la barra ósea fisaria con interposición de grasa autóloga/cemento (procedimiento de Langenskiöld) +/- hemiepifisiodesis guiada si requiere corregir valgo", "Epifisiodesis completa inmediata de todo el fémur distal", "Prótesis total de rodilla", "Amputación transfemoral"], 0, "Cuando la barra fisaria es <50 % y quedan >=2 años de crecimiento, resecar la barra e interponer material inerte puede rescatar el crecimiento longitudinal."),
                preg("En una adolescente de 14 años con secuela severa de epifisiolistesis (SCFE crónica estable con ángulo de Southwick de 65°, cuello en varo-retroversión y pinzamiento anterior grave), ¿qué ventaja tiene la osteotomía intertrocantérea de Imhäuser frente al procedimiento intraarticular de Dunn modificado si el equipo no tiene experiencia muy alta en colgajo retinacular?", ["Ofrece realineación funcional segura extracapsular con un riesgo drásticamente menor de necrosis avascular de la cabeza femoral", "Elimina cualquier cicatriz en el muslo", "Requiere luxar la cabeza femoral fuera del acetábulo", "Corrige simultáneamente una escoliosis torácica"], 0, "Mientras el Dunn modificado exige altísima experiencia por su riesgo de NAV (5–25 %), la osteotomía de Imhäuser es extracapsular y mucho más segura vascularmente."),
            ],
            "caso": {
                "titulo": "Escoliosis de inicio temprano (EOS) progresiva de 64° en un niño de 5 años",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un niño de 5 años con escoliosis idiopática de inicio temprano (RM de neuroeje normal) cuya curva torácica derecha progresó de 42° a 64° pese a 18 meses de yesos seriados de Mehta y corsé TLSO bien llevado. Su altura T1–T12 actual es de apenas 14.5 cm. Sus padres preguntan si ya es mejor 'fusionarle toda la espalda de una vez para que quede recto'. ¿Qué les explicas y qué cirugía recomiendas?",
                        "opciones": [
                            {"t": "Explicar que fusionar extensamente la columna torácica a los 5 años (T1–T12 de 14.5 cm) detendría el desarrollo pulmonar provocando síndrome de insuficiencia torácica; indicar un sistema amigable con el crecimiento como barras de crecimiento controladas magnéticamente (MCGR)", "ok": True, "ir": "n2", "fb": "Decisión de especialista en columna pediátrica: prioriza la vida y función pulmonar (meta T1–T12 >=18–22 cm) mientras controla eficazmente la deformidad."},
                            {"t": "Realizar una fusión instrumentada definitiva T2-L3 hoy mismo para evitar futuras consultas", "ok": False, "ir": "n1", "fb": "Error catastrófico en un niño de 5 años: una fusión torácica definitiva con T1–T12 de 14.5 cm condena al niño a enfermedad pulmonar restrictiva grave."},
                            {"t": "Suspender todo tratamiento y observar hasta los 14 años porque aún es pequeño", "ok": False, "ir": "n1", "fb": "Sin control quirúrgico amigable con el crecimiento, una curva de 64° a los 5 años superará los 100°–120° provocando igualmente colapso torácico mortal."},
                        ],
                    },
                    "n2": {
                        "texto": "Se implantan exitosamente barras de crecimiento magnéticas (MCGR) reduciendo la curva a 30° y permitiendo el crecimiento espinal. ¿Cómo se realiza el seguimiento y alargamiento periódico durante los siguientes años para minimizar la radiación acumulada y detectar complicaciones?",
                        "opciones": [
                            {"t": "Alargamientos ambulatorios no invasivos en consulta cada 3 meses (3–5 mm según crecimiento) verificando el desplazamiento con ultrasonido (reservando radiografías cada 6–12 meses) y vigilando altura T1–T12, balance y falla mecánica del actuador", "ok": True, "ir": "fin", "fb": "Seguimiento moderno ejemplar: aprovecha la ventaja no invasiva de las MCGR, reduce drásticamente la radiación ionizante pediátrica y vigila el desarrollo pulmonar."},
                            {"t": "Llevar al niño a quirófano bajo anestesia general cada 3 meses para girar las barras magnéticas", "ok": False, "ir": "n2", "fb": "Falso: precisamente la gran ventaja de las barras magnéticas es que se alargan en consulta en minutos sin anestesia ni cirugía."},
                            {"t": "Tomar una TC de columna completa cada 2 meses durante 8 años", "ok": False, "ir": "n2", "fb": "Exposición inaceptable e injustificada a radiación ionizante en un niño pequeño."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "A lo largo de 6 años de alargamientos ambulatorios controlados, el niño alcanza una altura torácica T1–T12 de 21.5 cm con función pulmonar normal (CVF 86 %) y realiza una transición segura a su fusión definitiva a los 12 años con tronco equilibrado.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Ortobiología y medicina regenerativa basada en evidencia
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-sub-ortobiologia-evidencia",
            "titulo": "Ortobiología y medicina regenerativa basada en evidencia",
            "anio": "R4",
            "bloque": 4,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "PRP, concentrado de médula ósea (BMAC), ingeniería tisular de cartílago y evaluación crítica",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 56 años con gonartrosis moderada (Kellgren-Lawrence grado II) te pregunta si conviene inyectarse plasma rico en plaquetas (PRP) o 'células madre de grasa' que vio anunciadas para regenerar el cartílago de su rodilla: ¿qué formulación exacta de PRP tiene respaldo de Nivel I para alivio sintomático en artrosis leve-moderada, cuál es el mecanismo real del BMAC y qué debes aclarar con rigor ético sobre la supuesta regeneración de cartílago?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La ortobiología y la medicina regenerativa constituyen el campo de mayor crecimiento mediático y comercial de la ortopedia actual, pero también el terreno donde más frecuentemente el marketing supera a la ciencia. El residente de cuarto año debe ser capaz de separar con absoluta claridad lo que cuenta con ensayos clínicos aleatorizados sólidos (Nivel I) de las promesas infundadas, dominar las diferencias entre PRP pobre y rico en leucocitos, entender la biología paracrina real del concentrado de médula ósea (BMAC) y los injertos de ingeniería tisular, y respetar el marco bioético y regulatorio sanitario.",
                "secciones": [
                    {
                        "h": "1. Plasma Rico en Plaquetas (PRP): biología, formulaciones (LP-PRP vs LR-PRP) y nomenclatura",
                        "rotulos": ["Factores de crecimiento", "LP-PRP vs LR-PRP", "Variabilidad entre kits"],
                        "puntos": [
                            "El plasma rico en plaquetas (PRP) es una fracción autóloga de plasma obtenida por centrifugación de sangre periférica que concentra plaquetas (habitualmente 2 a 5 veces la concentración basal) cuyos gránulos alfa liberan mediadores bioactivos clave: PDGF (factor derivado de plaquetas), TGF-beta, VEGF, IGF-1 y EGF, modulando la inflamación local y la respuesta celular.",
                            "Error frecuente al leer literatura sobre PRP: tratar a 'todos los PRP como si fueran el mismo medicamento'. Existen enormes diferencias según la concentración de plaquetas, la activación (cloruro de calcio/trombina vs endógena) y, sobre todo, el contenido de LEUCOCITOS (clasificaciones PAW y Dohan Ehrenfest): 1) PRP POBRE EN LEUCOCITOS (LP-PRP): menor expresión de citocinas catabólicas proinflamatorias (IL-1beta, TNF-alfa, MMP-9) -> perfil ideal para aplicaciones INTRAARTICULARES (osteoartrosis de rodilla); y 2) PRP RICO EN LEUCOCITOS (LR-PRP): desencadena una respuesta inflamatoria aguda más intensa útil para reactivar la cicatrización en TENDINOPATÍAS crónicas degenerativas (ej. epicondilitis lateral).",
                            "Precaución farmacológica práctica: suspender AINE sistémicos desde ~5–7 días antes hasta 1–2 semanas después de una aplicación de PRP (pues los AINE inhiben la ciclooxigenasa y bloquean la agregación y desgranulación plaquetaria necesaria para liberar los factores de crecimiento).",
                            "Limitación metodológica reconocida: más de 30 sistemas comerciales distintos producen concentraciones dispares sin estandarización obligatoria; exigir el reporte de composición celular (criterios MIBO: Minimum Information for Studies Evaluating Biologics in Orthopaedics) es indispensable para leer críticamente cualquier estudio.",
                            "El PRP posee un perfil de seguridad excelente (autólogo, sin riesgo de rechazo ni toxicidad condral como los corticosteroides repetidos), siendo su efecto adverso más común dolor o derrame inflamatorio transitorio de 24–72 horas tras la inyección.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-ortobiologia-evidencia.svg",
                            "Mapa de evidencia clínica actual de PRP, BMAC, SVF e ingeniería tisular (MACI) en cirugía ortopédica.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Evidencia clínica real del PRP: dónde funciona y dónde ha fracasado en ensayos clave",
                        "rotulos": ["Artrosis rodilla KL I–III", "Epicondilitis lateral", "Fracaso en Aquiles (PATH-2)"],
                        "puntos": [
                            "INDICACIONES CON MEJOR EVIDENCIA (Nivel I / metaanálisis de ECA): 1) OSTEOARTROSIS DE RODILLA LEVE A MODERADA (Kellgren-Lawrence I–III): múltiples ECA y metaanálisis muestran que el PRP (especialmente LP-PRP en 1–3 dosis) logra mayor mejoría en dolor (WOMAC/EVA) y función a los 6 y 12 meses que el ácido hialurónico y los corticosteroides (aunque el gran ensayo RESTORE publicado en JAMA 2021 no encontró diferencia significativa frente a solución salina en dolor a 12 meses ni en volumen de cartílago por RM, recordando que existe un potente efecto placebo intraarticular y que NINGÚN PRP regenera cartílago en artrosis!); y 2) EPICONDILITIS LATERAL CRÓNICA ('codo de tenista'): LR-PRP supera a los corticosteroides a los 6 y 12 meses (los esteroides alivian a 4 semanas pero empeoran la recidiva al año).",
                            "INDICACIONES CON EVIDENCIA MODERADA O EN ESTUDIO: fascitis plantar refractaria, tendinopatía rotuliana crónica y como adyuvante en reparaciones artroscópicas del manguito rotador (algunos metaanálisis sugieren reducción modesta en la tasa de re-rotura estructural en desgarros medianos, pero sin superar el MCID en escalas funcionales clínicas).",
                            "ESCENARIOS DONDE ENSAYOS DE ALTA CALIDAD HAN DEMOSTRADO AUSENCIA DE BENEFICIO: 1) Roturas agudas del tendón de Aquiles (el gran ensayo multicéntrico aleatorizado PATH-2 en BMJ 2019 confirmó que el PRP NO mejora fuerza, función ni tiempo de recuperación frente a placebo); 2) Consolidación de fracturas agudas de huesos largos; 3) Reconstrucción de LCA (no acelera la ligamentización ni el retorno deportivo); y 4) Osteoartrosis de cadera (donde los ECA no han demostrado superioridad clara sobre ácido hialurónico o placebo) y artrosis terminal grado IV hueso-sobre-hueso.",
                            "Por lo tanto, el cirujano ético ofrece PRP selectivamente como herramienta SINTOMÁTICA y antiinflamatoria en gonartrosis KL I–III o epicondilitis refractaria, jamás como cura mágica de fracturas, roturas agudas de Aquiles ni gonartrosis grado IV.",
                            "Comparado con las infiltraciones repetidas de corticosteroides (que aceleran la pérdida de volumen de cartílago a 2 años según el ensayo de McAlindon en JAMA), el PRP tiene la ventaja biológica de NO ser condrotóxico.",
                        ],
                        "figura": fig_png(
                            "bases-nb3-cartilago-capas.png",
                            "Estructura laminar del cartílago articular y límites biológicos reales de los inyectables ortobiológicos frente a la ingeniería tisular.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "3. Concentrado de médula ósea (BMAC) y tejido adiposo (MFAT/SVF): el mito de las 'células madre'",
                        "rotulos": ["<0.01 % MSC reales", "Efecto paracrino real", "Ensayo MILES (Nature Med)"],
                        "puntos": [
                            "El Concentrado de Aspirado de Médula Ósea (BMAC, obtenido de la cresta ilíaca anterior/posterior aspirando pequeños volúmenes de 1–2 mL por sitio para evitar dilución con sangre periférica y centrifugado en quirófano) y el tejido adiposo microfragmentado (MFAT) o fracción vascular estromal (SVF) suelen publicitarse comercialmente de forma engañosa como 'terapia con células madre'.",
                            "Realidad biológica rigurosa (AAOS / Caplan): en el BMAC menos del 0.001 % al 0.01 % de las células nucleadas son verdaderas células madre mesenquimales (MSC); su mecanismo de acción demostrado in vivo NO es diferenciarse en nuevo cartílago hialino articular, sino ejercer un potente efecto PARACRINO e inmunomodulador (células de señalización medicinal que secretan IL-1Ra —antagonista del receptor de IL-1—, factores tróficos y citocinas antiinflamatorias que calman la sinovitis).",
                            "Evidencia clínica clave reciente: el gran ensayo multicéntrico aleatorizado fase III MILES (Mautner et al., Nature Medicine 2023) comparó BMAC, fracción estromal adiposa (SVF), células de cordón umbilical y corticosteroide en gonartrosis sintomática y demostró que al año NINGUNA de las terapias celulares superó al corticosteroide en dolor ni en cambio estructural del cartílago por RM.",
                            "Dónde SÍ muestra utilidad prometedora y razonable el BMAC en ortopedia: 1) Osteonecrosis de la cabeza femoral en estadio pre-colapso temprano (Ficat I–II) combinado con descompresión del núcleo (varios ensayos muestran reducción del colapso cefálico frente a descompresión sola); 2) Aumento biológico en pseudoartrosis atróficas y quistes óseos; y 3) Combinado con membranas/andamiajes de colágeno en defectos condrales focales de rodilla o astrágalo (técnica de 1 etapa).",
                            "Prohibición terminológica y ética de la AAOS: dejar de llamar 'terapia con células madre' a concentrados mínimamente manipulados (BMAC/MFAT) y describirlos con precisión científica como 'terapias celulares autólogas' o 'concentrado de médula ósea'.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-ortobiologia-evidencia.svg",
                            "Comparación crítica de mecanismos reales y resultados de ensayos clínicos aleatorizados (RESTORE, PATH-2, MILES).",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "4. Factores osteoinductores (BMP-2), injertos óseos y verdadera ingeniería tisular de cartílago",
                        "rotulos": ["rhBMP-2: indicaciones y riesgos", "Ingeniería tisular (MACI)", "3 pilares: células, andamiaje, señales"],
                        "puntos": [
                            "La ingeniería tisular verdadera combina tres pilares definidos: células vivas caracterizadas, un andamiaje tridimensional biomimético ('scaffold') y señales bioquímicas/mecánicas controladas. En ortopedia clínica, el ejemplo más consolidado con ensayos Nivel I (ensayo SUMMIT) es el MACI (condrocitos autólogos expandidos sembrados en membrana porcina de colágeno tipo I/III) para defectos condrales focales >2 cm² en jóvenes.",
                            "En el ámbito óseo, la proteína morfogenética ósea recombinante humana tipo 2 (rhBMP-2) es el agente osteoinductor más potente disponible comercialmente, con indicaciones aprobadas específicas en fracturas abiertas agudas de tibia fijadas con clavo (reducción de infecciones y reoperaciones) y fusión lumbar anterior (ALIF) en caja.",
                            "Complicaciones severas de la rhBMP-2 que todo R4 debe conocer para usarla con estricto rigor: 1) Edema inflamatorio masivo potencialmente letal de la vía aérea si se usa en columna CERVICAL anterior (alerta formal de caja negra de la FDA -> contraindicada en ACDF cervical); 2) Osteólisis transitoria de platillos vertebrales, radiculitis inflamatoria severa y formación de hueso heterotópico dentro del canal epidural en TLIF/PLIF; y 3) Eyaculación retrógrada en ALIF (por inflamación del plexo hipogástrico superior). Usar siempre la dosis mínima eficaz contenida dentro de la caja.",
                            "Los sustitutos óseos osteoconductores sintéticos (fosfato tricálcico beta, hidroxiapatita, sulfato cálcico, vidrio bioactivo) carecen de células y de osteoinducción propia; sirven como expansores de volumen en defectos contenidos o rellenos metafisarios, nunca como sustituto único de autoinjerto en una pseudoartrosis atrófica avascular.",
                            "La matriz ósea desmineralizada (DBM) aporta osteoconducción y grado variable de osteoinducción dependiendo de su procesamiento y donante, funcionando como excelente adyuvante pero inferior al autoinjerto esponjoso vivo.",
                        ],
                        "figura": fig_png(
                            "bases-nb3-cartilago-capas.png",
                            "Principios de ingeniería tisular osteocondral y regeneración guiada frente a procesos degenerativos avanzados.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "5. Marco regulatorio (COFEPRIS / FDA) y ética frente a clínicas de 'células madre'",
                        "rotulos": ["Manipulación mínima", "Uso homólogo", "Normativa COFEPRIS / FDA"],
                        "puntos": [
                            "La regulación internacional (FDA 21 CFR 1271 en EE. UU., EMA en Europa y COFEPRIS / Ley General de Salud en México para disposición de células, tejidos y productos de terapia avanzada) establece dos fronteras legales estrictas para distinguir un procedimiento médico permitido en quirófano de un medicamento biológico que exige ensayo clínico y registro sanitario formal:",
                            "1) MANIPULACIÓN MÍNIMA: la centrifugación simple de sangre (PRP) o médula ósea (BMAC) sin digestión enzimática ni cultivo celular se considera manipulación mínima; en cambio, digerir grasa con enzimas (colagenasa para aislar SVF) o cultivar/expandir células en laboratorio (MSC expandidas, MACI) constituye 'más que manipulación mínima' y requiere licencia sanitaria y registro de terapia avanzada.",
                            "2) USO HOMÓLOGO: el tejido debe cumplir la misma función básica en el receptor que en el donante (por ejemplo, inyectar productos de membrana amniótica o gelatina de Wharton de cordón umbilical en una rodilla artrósica esperando 'regeneración celular' sin registro aprobado suele caer fuera de uso homólogo y ha generado múltiples alertas sanitarias por infecciones graves y falta de células vivas viables).",
                            "En México, la promoción publicitaria de clínicas privadas que cobran miles de dólares ofreciendo 'células madre alogénicas curativas' para artrosis grado IV, hernias discales o lesiones medulares sin protocolos aprobados por COFEPRIS ni evidencia clínica controlada constituye un grave problema bioético que el especialista debe denunciar educando honestamente a sus pacientes.",
                            "Regla ética del R4 al ofrecer cualquier ortobiológico (como PRP): explicar claramente su costo fuera de bolsillo, el nivel real de evidencia (alivio sintomático temporal, sin regeneración estructural de cartílago), las alternativas estándar gratuitas o cubiertas y registrar los desenlaces clínicos.",
                        ],
                        "figura": fig_svg(
                            "r4-sub-ortobiologia-evidencia.svg",
                            "Fronteras regulatorias (manipulación mínima y uso homólogo) y ética profesional en medicina regenerativa ortopédica.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Futuro basado en evidencia: exosomas, terapias génicas y lectura crítica permanente",
                        "rotulos": ["Exosomas en investigación", "Criterios MIBO", "Integridad científica"],
                        "puntos": [
                            "Las líneas de investigación más prometedoras para la próxima década incluyen vesículas extracelulares/exosomas derivados de MSC (que encapsulan las señales paracrinas antiinflamatorias sin riesgos de células vivas), inhibidores intraarticulares selectivos de la vía Wnt y senolíticos, y bioimpresión 3D de andamiajes osteocondrales; sin embargo, a día de hoy los exosomas permanecen en fase de investigación clínica y carecen de aprobación regulatoria general para comercialización directa en consulta.",
                            "Al leer cualquier artículo nuevo sobre un producto ortobiológico, aplica cuatro filtros rápidos de R4: 1) ¿Existe grupo control con placebo (solución salina) cegado?; 2) ¿Reporta la composición celular exacta siguiendo criterios MIBO?; 3) ¿La diferencia supera el MCID a >=12 meses?; y 4) ¿Los autores declaran conflictos de interés con el fabricante del kit?",
                            "Recuerda que el efecto placebo de una inyección intraarticular (especialmente si el paciente pagó una suma importante y recibió atención entusiasta) es masivo (~30–40 % de mejora subjetiva en dolor), razón por la cual las series sin grupo control no prueban eficacia.",
                            "Combinar intervenciones mecánicas probadas (bajar 5–10 % de peso corporal, fortalecimiento del cuádriceps, corrección de ejes) con ortobiología honesta y selectiva supera con creces a cualquier inyección aislada.",
                            "La mejor defensa del paciente frente al charlatanismo en medicina regenerativa es un cirujano ortopedista actualizado, crítico y transparente.",
                        ],
                        "figura": fig_png(
                            "bases-nb3-cartilago-capas.png",
                            "Evaluación crítica de la innovación biológica en ortopedia: del laboratorio a la evidencia clínica real.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Ortobiológico", "Mecanismo real", "Mejor evidencia actual", "Dónde NO está respaldado"],
                    "filas": [
                        ["LP-PRP (pobre leucos)", "Modulación antiinflamatoria", "Gonartrosis KL I–III (alivio sintomático)", "Artrosis KL IV / regenerar cartílago"],
                        ["LR-PRP (rico leucos)", "Estímulo cicatrización tendinosa", "Epicondilitis lateral crónica (>esteroide)", "Rotura aguda de Aquiles (PATH-2)"],
                        ["BMAC (médula ósea)", "Señalización paracrina (<0.01 % MSC)", "NAV cadera Ficat I–II + descompresión", "Superioridad sobre esteroide en OA (MILES)"],
                        ["MACI / rhBMP-2", "Condrocitos en matriz / osteoinduc.", "Defecto focal >2 cm² / tibia abierta y ALIF", "Artrosis difusa / ACDF cervical (BMP-2)"],
                    ],
                },
                "banderas_rojas": [
                    "Utilizar rhBMP-2 en cirugía de columna CERVICAL anterior (ACDF): riesgo documentado (alerta FDA) de edema inflamatorio masivo retrofaríngeo y obstrucción letal de la vía aérea.",
                    "Prometer a un paciente con gonartrosis grado IV hueso-sobre-hueso que una inyección de PRP o 'células madre' le regenerará el cartílago evitando la prótesis: falsa promesa sin sustento científico.",
                    "Administrar inyecciones de productos de cordón umbilical, membrana amniótica o exosomas comercializados fuera de ensayos clínicos regulados sin registro sanitario COFEPRIS/FDA.",
                    "Infiltrar corticosteroides intraarticulares repetidamente cada pocos meses en una rodilla con artrosis leve: acelera la pérdida de volumen de cartílago (ensayo McAlindon, JAMA).",
                ],
                "perlas": [
                    "En artrosis de rodilla KL I–III prefiere PRP POBRE en leucocitos (LP-PRP, menos inflamación sinovial); en epicondilitis crónica se usa PRP RICO en leucocitos (LR-PRP).",
                    "Suspende AINE sistémicos ~5–7 días antes y 1–2 semanas después del PRP para no inhibir la agregación y liberación plaquetaria de factores de crecimiento.",
                    "Tres ensayos clave que todo R4 debe citar: RESTORE (JAMA 2021, PRP en OA sin cambio estructural), PATH-2 (BMJ 2019, PRP inútil en rotura aguda de Aquiles) y MILES (Nature Med 2023, BMAC/SVF no superiores a esteroide en OA).",
                    "En el BMAC menos del 0.01 % son verdaderas células madre mesenquimales: su efecto real es paracrino/antiinflamatorio, con mejor respaldo en NAV de cadera Ficat I–II junto a descompresión.",
                    "La ingeniería tisular verdadera con cartílago hialino demostrado en defectos focales jóvenes es el MACI (ensayo SUMMIT), nunca inyecciones intraarticulares no reguladas.",
                ],
            },
            "guion": {
                "entrada": "Todos los días llegan a consulta pacientes con el teléfono en la mano preguntando por inyecciones de plasma rico en plaquetas o supuestas células madre para regenerar su rodilla sin cirugía. Como residente de cuarto año, tu prestigio profesional depende de responder con ciencia dura y cero charlatanería. Hoy vamos a revisar la evidencia real de Nivel I detrás del PRP, el BMAC, la BMP-2 y el MACI.",
                "puentes": [
                    "Empecemos por el plasma rico en plaquetas: por qué un PRP pobre en leucocitos no actúa igual que uno rico en leucocitos y por qué debes suspender AINE alrededor de su aplicación.",
                    "Revisemos exactamente qué dicen los ensayos aleatorizados más grandes sobre dónde sí ayuda el PRP y dónde ha fracasado rotundamente, como en el tendón de Aquiles.",
                    "Desmontemos ahora el mito comercial de las 'células madre' analizando la biología paracrina real del BMAC y los resultados del ensayo MILES.",
                    "Pasemos a los agentes biológicos verdaderamente potentes —el MACI y la rhBMP-2— incluyendo la alerta vital de vía aérea en columna cervical.",
                    "Analicemos el marco regulatorio de COFEPRIS y la FDA sobre manipulación mínima y uso homólogo para proteger a tus pacientes de clínicas no reguladas.",
                    "Cerramos con el futuro de la ortobiología y las cuatro preguntas críticas que debes hacerle a cualquier estudio nuevo antes de adoptarlo.",
                ],
                "cierre": "Llévate esta brújula de honestidad científica: el LP-PRP y el BMAC son moduladores sintomáticos útiles en nichos bien definidos, ningún inyectable regenera hoy cartílago en artrosis grado cuatro, respeta los resultados de PATH-2 y MILES, y nunca uses BMP-2 en cuello anterior. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "Bennell KL et al. — Effect of Intra-Articular Platelet-Rich Plasma vs Placebo Injection in Knee Osteoarthritis (RESTORE Trial, JAMA 2021)", "u": "https://pubmed.ncbi.nlm.nih.gov/34812863/"},
                {"t": "Keene DJ et al. — Platelet Rich Plasma Injection for Acute Achilles Tendon Rupture (PATH-2 Trial, BMJ 2019)", "u": "https://pubmed.ncbi.nlm.nih.gov/31748208/"},
                {"t": "Mautner K et al. — A Comparison of Cellular Therapies and Corticosteroids for Knee Osteoarthritis (MILES Trial, Nature Medicine 2023)", "u": "https://pubmed.ncbi.nlm.nih.gov/37919438/"},
                {"t": "AAOS Consensus Statement — Optimizing Clinical Use of Biologics in Orthopaedic Surgery (JAAOS 2019)", "u": "https://pubmed.ncbi.nlm.nih.gov/30418276/"},
            ],
            "tarjetas": [
                card("¿Qué diferencia biológica y clínica existe entre LP-PRP (pobre en leucocitos) y LR-PRP (rico en leucocitos)?", "LP-PRP libera menos citocinas catabólicas (preferido intraarticular en artrosis de rodilla); LR-PRP provoca mayor estímulo inflamatorio agudo (usado en tendinopatía crónica como epicondilitis)."),
                card("¿Qué medicamentos deben suspenderse alrededor de una aplicación de PRP y por qué?", "Los AINE sistémicos (~5–7 días antes y 1–2 semanas después), porque inhiben la COX-1/agregación plaquetaria bloqueando la liberación de factores de crecimiento."),
                card("¿Qué demostró el ensayo aleatorizado PATH-2 (BMJ 2019) sobre el uso de PRP en rotura aguda del tendón de Aquiles?", "Que el PRP NO ofrece ningún beneficio en función, fuerza ni velocidad de recuperación frente a placebo en roturas agudas del Aquiles."),
                card("¿Qué demostró el ensayo aleatorizado RESTORE (JAMA 2021) sobre el LP-PRP en gonartrosis leve-moderada?", "Que no hubo diferencia estadísticamente significativa frente a solución salina en dolor a 12 meses ni en pérdida de volumen de cartílago por RM (ningún PRP regenera cartílago)."),
                card("¿Qué porcentaje real de células nucleadas en el concentrado de médula ósea (BMAC) son verdaderas células madre mesenquimales (MSC)?", "Menos del 0.001 % al 0.01 %; su mecanismo real es señalización PARACRINA antiinflamatoria e inmunomoduladora (ej. secreción de IL-1Ra)."),
                card("¿Qué concluyó el ensayo fase III MILES (Nature Medicine 2023) comparando BMAC, SVF adiposa, cordón umbilical y esteroide en gonartrosis?", "Al año de seguimiento, ninguna de las tres terapias celulares superó al corticosteroide en dolor ni mostró regeneración estructural del cartílago en RM."),
                card("¿En qué patología de cadera temprana tiene el BMAC la evidencia clínica más favorable como complemento quirúrgico?", "En la osteonecrosis avascular de la cabeza femoral estadio pre-colapso (Ficat I–II) combinado con descompresión del núcleo."),
                card("¿Cuál es la contraindicación mayor con alerta de caja negra de la FDA para el uso de rhBMP-2 en columna?", "Columna CERVICAL anterior (ACDF), por riesgo de edema inflamatorio retrofaríngeo masivo y obstrucción potencialmente fatal de la vía aérea."),
                card("¿Qué criterios regulatorios definen que un producto celular NO requiere registro como medicamento biológico avanzado (FDA/COFEPRIS)?", "Manipulación MÍNIMA (centrifugación simple sin digestión enzimática ni cultivo) y uso HOMÓLOGO; expandir células o usar colagenasa sí exige licencia de terapia avanzada."),
                card("¿Qué indicación tendinosa cuenta con la evidencia más sólida de superioridad del PRP sobre corticosteroides a los 6–12 meses?", "Epicondilitis lateral crónica refractaria ('codo de tenista', usando LR-PRP)."),
                card("¿Qué estándar de reporte científico exige especificar concentración de plaquetas, leucocitos y activación en estudios de ortobiología?", "Los criterios MIBO (Minimum Information for Studies Evaluating Biologics in Orthopaedics)."),
                card("¿Qué demostró el ensayo de McAlindon (JAMA) respecto a infiltraciones repetidas trimestrales de triamcinolona en gonartrosis?", "Aceleración significativa de la pérdida de espesor del cartílago a 2 años sin beneficio doloroso duradero frente a solución salina."),
            ],
            "preguntas": [
                preg("Un hombre de 55 años con gonartrosis leve-moderada (Kellgren-Lawrence grado II) te pregunta si una inyección de 'células madre de grasa o cordón umbilical' regenerará el cartílago perdido de su rodilla. ¿Cuál es la respuesta científicamente honesta basada en evidencia (ensayos MILES y RESTORE)?", ["Explicar claramente que hoy ningún inyectable biológico regenera cartílago en osteoartrosis (el efecto real de LP-PRP o BMAC es antiinflamatorio/sintomático temporal) y que la base del tratamiento sigue siendo control de peso, fortalecimiento y manejo conservador", "Garantizarle que tres inyecciones de cordón umbilical regenerarán 4 mm de cartílago hialino", "Inyectarle triamcinolona cada 2 meses durante 2 años para proteger el cartílago", "Programar inmediatamente una prótesis total de rodilla en bisagra"], 0, "Los ensayos RESTORE y MILES demostraron ausencia de regeneración estructural de cartílago; la honestidad científica protege al paciente de gastos y falsas promesas."),
                preg("Un paciente con epicondilitis lateral crónica refractaria de 9 meses tras fisioterapia excéntrica solicita una opción inyectable con mejor resultado sostenido a 6–12 meses que los corticosteroides. ¿Qué formulación ortobiológica tiene mejor respaldo de Nivel I?", ["PRP rico en leucocitos (LR-PRP) guiado por ultrasonido, suspendiendo AINE alrededor del procedimiento", "Inyección intratendinosa repetida de triamcinolona", "Inyección de rhBMP-2 en el epicóndilo", "Exosomas no regulados sin registro sanitario"], 0, "Múltiples ECA demuestran superioridad del LR-PRP sobre corticosteroides a 6–12 meses en epicondilitis lateral crónica."),
                preg("Un corredor de 34 años sufre una rotura aguda completa del tendón de Aquiles manejada conservadoramente con protocolo funcional y pregunta si aplicarse PRP acelerará su curación. Según el ensayo aleatorizado PATH-2 (BMJ 2019), ¿qué le respondes?", ["El PRP NO demostró ningún beneficio en fuerza, función ni tiempo de recuperación frente a placebo en roturas agudas del tendón de Aquiles, por lo que no se recomienda", "El PRP reduce el tiempo de curación a la mitad con evidencia Nivel I", "Es obligatorio inyectar PRP cada semana durante 6 semanas", "El PRP sustituye completamente la rehabilitación funcional"], 0, "El estudio PATH-2 (BMJ) demostró contundentemente que el PRP no mejora los resultados en roturas agudas de Aquiles."),
                preg("¿Por qué el uso de rhBMP-2 está contraindicado (alerta de caja negra FDA) en la discectomía cervical anterior con fusión (ACDF)?", ["Porque desencadena un edema inflamatorio retrofaríngeo masivo con riesgo de disfagia grave y obstrucción letal de la vía aérea", "Porque impide por completo la formación de hueso", "Porque disuelve los tornillos de titanio", "Porque solo funciona en la muñeca"], 0, "La respuesta inflamatoria intensa inducida por rhBMP-2 en el cuello anterior produce edema prevertebral amenazante de la vía aérea."),
                preg("Un paciente de 36 años con osteonecrosis avascular de cabeza femoral bilateral en estadio temprano pre-colapso (Ficat I–II) es programado para descompresión del núcleo. ¿Qué complemento ortobiológico cuenta con evidencia clínica favorable para reducir el riesgo de colapso cefálico?", ["Concentrado de aspirado de médula ósea autólogo (BMAC) instilado dentro del túnel de descompresión", "Inyección de corticosteroide de depósito dentro de la cabeza femoral", "Ácido hialurónico intraarticular aislado", "No descomprimir y esperar a que colapse la cabeza"], 0, "Diversos ensayos muestran menores tasas de colapso y conversión a ATC al combinar descompresión del núcleo con BMAC en estadios pre-colapso Ficat I–II."),
                preg("¿Por qué se indica suspender los AINE sistémicos durante ~5–7 días antes y 1–2 semanas después de una infiltración de PRP?", ["Porque los AINE inhiben la ciclooxigenasa plaquetaria y bloquean la agregación y desgranulación necesaria para liberar los factores de crecimiento", "Porque los AINE reaccionan químicamente formando un coágulo sólido en la jeringa", "Porque provocan anafilaxia inmediata al combinarse con plasma autólogo", "No existe ninguna razón fisiológica; deben darse dosis máximas de ketorolaco ese día"], 0, "La inhibición de la función plaquetaria por AINE puede disminuir la liberación de PDGF, TGF-beta y VEGF de los gránulos alfa."),
                preg("Desde el punto de vista regulatorio (FDA / COFEPRIS), ¿por qué digerir tejido adiposo con la enzima colagenasa para aislar SVF o cultivar células en laboratorio cae fuera de la exención de 'manipulación mínima'?", ["Porque altera las características biológicas originales del tejido ('más que manipulación mínima'), clasificándose como medicamento de terapia avanzada que exige registro sanitario y ensayos clínicos", "Porque la centrifugación simple de sangre también está prohibida", "Porque la grasa es un órgano avascular", "Solo aplica si el paciente es menor de 18 años"], 0, "La digestión enzimática y la expansión celular en cultivo superan la manipulación mínima y requieren autorización sanitaria formal de terapia avanzada."),
                preg("Al evaluar la calidad metodológica de una serie publicada que reporta '90 % de éxito con células madre en artrosis de rodilla' sin grupo control ni composición celular reportada, ¿qué dos sesgos mayores invalidan sus conclusiones?", ["Ausencia de grupo control cegado frente al potente efecto placebo intraarticular (~30–40 %) y falta de estandarización celular (criterios MIBO)", "Exceso de rigor estadístico por usar doble ciego", "Que el estudio incluyó demasiados pacientes", "Que utilizó resonancia magnética cuantitativa"], 0, "Sin brazo placebo cegado ni caracterización MIBO, las series de casos en inyectables intraarticulares reflejan principalmente efecto placebo y sesgo de selección."),
            ],
            "caso": {
                "titulo": "Asesoría ética basada en evidencia sobre PRP y terapias celulares en gonartrosis",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude a consulta un empresario de 57 años con gonartrosis medial moderada (Kellgren-Lawrence grado II, IMC 31, eje neutro, sin bloqueos mecánicos) que aún no ha iniciado ejercicio estructurado ni control de peso. Trae un folleto de una clínica privada que le ofrece 'células madre alogénicas de cordón umbilical + exosomas' por 6,000 dólares prometiendo 'regenerar el 100 % del cartílago en 3 meses'. Te pide tu opinión honesta como especialista. ¿Cómo lo orientas?",
                        "opciones": [
                            {"t": "Explicar con claridad y evidencia (ensayos MILES y RESTORE) que ningún inyectable comercial regenera cartílago ni tiene aprobación para esa promesa, proponer primero pilares probados (bajar 5–10 % de peso y fortalecimiento del cuádriceps) y, si persisten síntomas, ofrecer LP-PRP como opción sintomática segura explicando sus límites reales", "ok": True, "ir": "n2", "fb": "Consejería ejemplar: protege al paciente de fraude comercial, prioriza intervenciones de Nivel I modificadoras del curso y ubica al LP-PRP en su papel sintomático real."},
                            {"t": "Recomendarle pagar las células de cordón umbilical y exosomas porque 'no pierden nada con probar'", "ok": False, "ir": "n1", "fb": "Falta ética y científica: avalar terapias no reguladas sin eficacia probada expone al paciente a daño financiero y riesgos infecciosos/inmunológicos reales."},
                            {"t": "Decirle que la única solución para una gonartrosis grado II es operarlo mañana de prótesis total de rodilla", "ok": False, "ir": "n1", "fb": "Sobretratamiento grave: una gonartrosis grado II sin haber probado manejo conservador estructurado jamás tiene indicación de ATR."},
                        ],
                    },
                    "n2": {
                        "texto": "Cuatro meses después, el paciente bajó 7 kg y fortaleció su cuádriceps con notable mejoría, pero persiste dolor medial intermitente al subir escaleras. Decide probar una serie de LP-PRP intraarticular comprendiendo que es exclusivamente para control sintomático. ¿Qué indicación técnica y farmacológica exacta optimiza el procedimiento?",
                        "opciones": [
                            {"t": "Elegir una formulación POBRE en leucocitos (LP-PRP) para minimizar inflamación sinovial, indicar suspender AINE 5–7 días antes y 1–2 semanas después, y aplicar bajo técnica estéril guiada por ultrasonido", "ok": True, "ir": "fin", "fb": "Ejecución clínica de alta precisión: optimiza la biología plaquetaria, reduce el dolor posinyección y garantiza colocación intraarticular exacta."},
                            {"t": "Usar PRP altamente rico en leucocitos mezclado con 40 mg de triamcinolona y recetar naproxeno cada 8 h desde el día previo", "ok": False, "ir": "n2", "fb": "Triple error biológico: LR-PRP causa más sinovitis intraarticular, el esteroide inhibe la señalización/daña condrocitos y el naproxeno bloquea la activación plaquetaria."},
                            {"t": "Asegurarle que la resonancia dentro de 6 meses mostrará cartílago completamente nuevo", "ok": False, "ir": "n2", "fb": "Falso según RESTORE y la literatura actual: el objetivo honesto del LP-PRP es aliviar el dolor y mejorar la función, no regenerar cartílago."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras la aplicación guiada de LP-PRP sin AINE concomitantes, el paciente mantiene excelente control del dolor y de su actividad física durante más de 12 meses junto con su programa de ejercicio, agradeciendo tu transparencia científica.",
                    },
                },
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r4_block(4, lessons)
    print("OK: tyo-r4-b4.json guardado (5 temas + pósteres SVG + lote en tyo.json).")


if __name__ == "__main__":
    main()
