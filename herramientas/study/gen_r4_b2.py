"""Generador de TyO R4 Bloque 2: Reconstrucción Compleja de Extremidades y Alargamiento Óseo.
Produce apps/study/galeria/tyo-r4-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r4_helpers import card, fig_png, fig_svg, preg, save_r4_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r4-rec-paley-cora",
        "Planeación avanzada de deformidades multiplanares: método de Paley y CORA",
        "Test de mala alineación (MAD) · mLDFA 87° · mMPTA 87° · Reglas de osteotomía del CORA",
        [
            ("Test de Paley", "Trazar eje mecánico (centro cabeza femoral -> centro tobillo): normal pasa 8 mm MEDIAL al centro rodilla", "Desviación >15 mm medial (varo) o >10 mm lateral (valgo) exige medir mLDFA (85°–90°), mMPTA (85°–90°), JLCA (0°–2°) y mLDTA (86°–92°)."),
            ("CORA y Regla 1", "CORA = intersección del eje proximal y distal · Osteotomía EN el CORA con bisagra en su línea bisectriz (ACA)", "Regla 1: logra corrección angular pura SIN traslación secundaria; bisagra convexa = cuña apertura; bisagra cóncava = cuña cierre."),
            ("Regla 2 y 3", "Regla 2: si el ACA/bisagra está en el CORA pero la osteotomía es LEJOS del CORA -> corrige ángulo + TRASLACIÓN obligatoria", "Regla 3: si osteotomía Y bisagra están lejos del CORA -> el eje queda paralelo pero desplazado (deformidad en bayoneta/traslación)."),
            ("Aguda vs Gradual", "Corrección aguda: segura en deformidades moderadas sin riesgo neurovascular (ej. HTO <12°-15°)", "Corrección gradual (Ilizarov/hexápodo): obligatoria en valgo/varo severo (>20°-30°), acortamiento >2–3 cm o riesgo del nervio peroneo."),
        ],
        nota="Una corrección aguda en valgo o alargamiento brusco de tibia >2 cm puede estirar y paralizar el nervio peroneo común; planea corrección gradual o descompresión.",
    )
    write_clinical_svg(
        "r4-rec-ilizarov-hexapodo",
        "Fijación externa circular (Ilizarov y hexápodos): distracción y transporte óseo",
        "Ley de tensión-estrés · Latencia 5-7 d · Ritmo 1 mm/día (4×0.25) · Transporte óseo",
        [
            ("Ley Ilizarov", "Tensión-estrés: distracción lenta, rítmica y estable estimula osteogénesis intramembranosa y neovascularización", "Corticotomía metafisaria de baja energía (osteotomo/Gigli, NUNCA sierra oscilante térmica) preservando periostio y vasos endostales."),
            ("Fases Distracción", "1) Latencia: 5–7 días (callo inicial) · 2) Distracción: 1 mm/día en 4 pasos de 0.25 mm · 3) Consolidación (~2× tiempo distracción)", "Índice de fijación externa típico: ~1.5 a 2 meses por cada centímetro alargado/transportado."),
            ("Hexápodos (TSF)", "6 puntales telescópicos controlados por software: corrige simultáneamente 6 grados de libertad (ángulo, rotación, longitud)", "Ideal en deformidades oblicuas complejas y pseudoartrosis rígidas sin necesidad de desarmar bisagras mecánicas."),
            ("Complicaciones", "Infección del trayecto de clavos (#1, Checketts) · Contractura articular (equino/rodilla) · No unión en sitio de acoplamiento ('docking')", "En transporte óseo suele requerirse refrescamiento + autoinjerto en el 'docking site' al contactar el fragmento transportado."),
        ],
        nota="NUNCA alargues con sierra oscilante a alta velocidad: la necrosis térmica mata el potencial osteogénico del regenerado óseo.",
    )
    write_clinical_svg(
        "r4-rec-masquelet-salvamento",
        "Defectos óseos masivos y pseudoartrosis infectadas: Masquelet, peroné libre y salvamento",
        "Membrana inducida (6–8 sem) · Injerto RIA · Peroné vascularizado · Salvamento vs amputación",
        [
            ("Masquelet Etapa 1", "Desbridamiento radical tipo oncológico ('paprika sign') + fijación estable + espaciador cilíndrico de cemento PMMA", "El PMMA induce en 4–8 semanas una pseudomembrana sinovial rica en VEGF, TGF-beta, BMP-2 y capilares que impide la reabsorción del injerto."),
            ("Masquelet Etapa 2", "A las 6–8 semanas (sin infección): abrir membrana longitudinalmente, extraer PMMA sin dañar la cápsula y llenar con autoinjerto esponjoso", "Autoinjerto de fémur vía RIA (Reamer-Irrigator-Aspirator) o cresta ilíaca (máx. 25–30 % sustituto óseo); cerrar membrana herméticamente."),
            ("Peroné Vascular.", "Autoinjerto libre de peroné vascularizado (arteria peronea): ideal en defectos >6–8 cm, lechos irradiados o fallas de Masquelet", "Aporta hueso cortical vivo inmediato capaz de hipertrofiarse bajo carga; en tibia/fémur puede combinarse con aloinjerto (Capanna)."),
            ("Salvamento vs Amp.", "Estudio LEAP: los puntajes aislados (MESS) tienen baja especificidad; decidir según viabilidad vascular, cobertura, función y paciente", "A 2–7 años (LEAP), salvamento y amputación tuvieron resultados funcionales similares, pero el salvamento exigió muchas más reoperaciones."),
        ],
        nota="La regla de oro en osteomielitis crónica / pseudoartrosis infectada: desbridar primero sin miedo al defecto; hoy existen técnicas seguras para reconstruir 15 cm de hueso.",
    )
    write_clinical_svg(
        "r4-rec-congenitas-neuromuscular",
        "Deficiencias longitudinales congénitas y reconstrucción funcional del adulto",
        "Hemimelia fibular (Paley/Achterman-Kalamchi) · Hemimelia tibial · Secuelas neuromusculares",
        [
            ("Hemimelia Fibular", "Deficiencia longitudinal congénita más frecuente de hueso largo · Asocia pie equinovalo, coalición tarsal, ausencia radios lat. y LCA", "Clasificación de Paley (Tipos 1–4) orienta reconstrucción SUPERankle + alargamiento (si pie reconstruible) vs amputación de Syme (si pie severamente inviable)."),
            ("Hemimelia Tibial", "Muy rara, frecuentemente asociada a deficiencia del aparato extensor (cuádriceps) y rodilla inestable (Jones / Paley)", "Tipo sin tibia ni cuádriceps: desarticulación de rodilla suele ofrecer mucha mejor función que intentos fallidos de centralización de peroné."),
            ("Alargamiento Niño", "Evaluar discrepancia proyectada a la madurez (método multiplicador de Paley): <2 cm alza · 2–5 cm epifisiodesis · >5 cm alargamiento", "Evitar alargar >15–20 % de la longitud original en un solo tiempo para proteger articulaciones (subluxación cadera/rodilla) y nervios."),
            ("Adulto Neuromusc.", "Secuelas de polio, Charcot-Marie-Tooth o PCI: pie cavo varo rígido -> liberación plantar + Dwyer + dorsiflexión 1.er MTT + transf. TP", "Equino-varo espástico o flácido inveterado -> triple artrodesis correctora (Lambrinudi en equino fijo) para lograr pie plantígrado calzable."),
        ],
        nota="En deficiencias congénitas severas del pie, una amputación de Syme temprana permite correr y jugar en una sola cirugía frente a múltiples alargamientos dolorosos.",
    )
    write_clinical_svg(
        "r4-rec-charcot-avanzado",
        "Reconstrucción integral del pie de Charcot avanzado: vigas, fijador circular y salvamento",
        "Superconstructo interno · Fijador circular híbrido/hexápodo · Prevención de amputación mayor",
        [
            ("Evaluación Integral", "Descartar isquemia crítica (IDB/TcPO2/angio), erradicar osteomielitis activa (desbridamiento + ATB) y optimizar HbA1c y nutrición", "Clasificación anatómica de Brodsky: Tipo 1 mediopié (60 %, Lisfranc/Chopart) · Tipo 2 retropié (ST/TN) · Tipo 3A tobillo · Tipo 3B calcáneo."),
            ("Vigas y Placas", "En pie SIN infección activa: vigas intramedulares largas canuladas (6.5–8 mm) a través de columna medial (1.er MTT->astrágalo) y lateral", "Combinadas con placas bloqueadas plantares/mediales y alargamiento de Aquiles (Hoke) logrando un 'superconstructo' rígido de pie plantígrado."),
            ("Fijador Circular", "Estándar de elección cuando hay ÚLCERA ACTIVA, OSTEOMIELITIS previa reciente, mala piel o deformidad rígida severa", "Permite corregir gradualmente con hexápodo sin acortamiento excesivo ni material interno dentro del foco infectado, y descarga inmediata."),
            ("Retropié / Tobillo", "Charcot de tobillo (Brodsky 3A) tiene altísima inestabilidad: requiere artrodesis tibiotalocalcánea (TTC) con clavo retrógrado largo o circular", "Tras consolidar: calzado diabético a medida, bota CROW de transición y vigilancia de por vida (riesgo contralateral 20–30 %)."),
        ],
        nota="La cirugía de Charcot no busca estética radiográfica: su única métrica de éxito es un pie plantígrado, estable y libre de úlceras que evite la amputación.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Planeación avanzada de deformidades multiplanares
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rec-paley-deformidades",
            "titulo": "Planeación avanzada de deformidades multiplanares",
            "anio": "R4",
            "bloque": 2,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Método de Paley, CORA, reglas de osteotomía, corrección aguda vs gradual y plano rotacional",
            "minutos": 19,
            "preguntaInicial": "Evalúas una tele-radiografía en bipedestación de un hombre de 34 años con consolidación viciosa diafisaria de fémur en 18° de varo y 25° de rotación interna, más 2.5 cm de acortamiento. Al trazar el método de Paley, el eje mecánico pasa 38 mm medial al centro de la rodilla: ¿cómo localizas exactamente el CORA, qué pasa si realizas la osteotomía lejos del CORA sin trasladar y cuándo prefieres corrección gradual sobre aguda?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Corregir una deformidad ósea compleja 'al ojo' casi siempre intercambia un problema por otro: deja una línea articular oblicua, crea una deformidad en bayoneta o sobrecarga la rodilla y el tobillo vecinos. El método sistemático de Dror Paley aporta un lenguaje geométrico universal y exacto que permite descomponer cualquier deformidad tridimensional en sus componentes coronal, sagital, axial (rotacional) y longitudinal (longitud), determinar el Centro de Rotación de la Angulación (CORA) y predecir con precisión matemática el resultado exacto de la osteotomía antes de hacer la primera incisión.",
                "secciones": [
                    {
                        "h": "1. El test de mala alineación de Paley y ángulos de orientación articular normales",
                        "rotulos": ["Tele-radiografía con rótula al frente", "MAD (normal 8 mm medial)", "mLDFA 87° y mMPTA 87°"],
                        "puntos": [
                            "La planeación de toda deformidad de extremidades inferiores exige una TELE-RADIOGRAFÍA panorámica de ambos miembros inferiores en bipedestación con carga, con las RÓTULAS estrictamente centradas hacia el frente (nunca guiarse por la posición de los pies, pues una torsión tibial externa rotaría el fémur y falsearía el plano coronal) y compensando con alzas conocidas cualquier discrepancia de longitud para nivelar la pelvis.",
                            "Paso 1 — Test de Mala Alineación (Malalignment Test): se traza el eje mecánico global desde el centro de la cabeza femoral hasta el centro de la mortaja del tobillo y se mide la Desviación del Eje Mecánico (MAD) respecto al centro de la rodilla. En una extremidad normal el eje pasa ~8 mm (rango 3–17 mm) MEDIAL al centro de la rodilla; si pasa más medial indica VARO y si pasa lateral indica VALGO.",
                            "Paso 2 — Identificación del origen exacto de la deformidad mediante los ángulos mecánicos de orientación articular (nomenclatura de Paley: 'm' = mecánico, 'a' = anatómico, L/M = lateral/medial, P/D = proximal/distal, F/T = fémur/tibia): 1) Ángulo femoral distal lateral mecánico (mLDFA: normal 87°, rango 85°–90°; >90° = varo femoral, <85° = valgo femoral); 2) Ángulo tibial proximal medial mecánico (mMPTA: normal 87°, rango 85°–90°; <85° = varo tibial, >90° = valgo tibial); 3) Ángulo de convergencia interarticular (JLCA: normal 0°–2°; valores mayores revelan laxitud ligamentaria o pérdida de cartílago intraarticular); y 4) Ángulo tibial distal lateral mecánico (mLDTA: normal 89°, rango 86°–92°).",
                            "En el plano SAGITAL (radiografía lateral completa), los valores normales clave son el ángulo femoral distal posterior anatómico (aPDFA: normal 83°, rango 79°–87°), el ángulo tibial proximal posterior anatómico (aPPTA: normal 81°, rango 77°–84°, equivalente a ~9° de pendiente tibial posterior) y el ángulo tibial distal anterior anatómico (aADTA: normal 80°, rango 78°–82°).",
                            "Separar el origen femoral, tibial e intraarticular (JLCA) evita el error clásico de 'corregir un varo femoral haciendo una osteotomía en una tibia sana', lo cual generaría una línea articular oblicua intolerable (>5°–10° de oblicuidad produce cizallamiento condral acelerado).",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hto-cadera.png",
                            "Planeación geométrica del método de Paley: eje mecánico, localización del CORA y corrección angular por osteotomía.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. El CORA y las tres reglas universales de osteotomía de Paley",
                        "rotulos": ["Localización del CORA", "Regla 1: en el CORA", "Reglas 2 y 3: fuera del CORA"],
                        "puntos": [
                            "El Centro de Rotación de la Angulación (CORA) es el punto geométrico exacto donde se intersecan el eje proximal y el eje distal del hueso deformado; la magnitud del ángulo formado en esa intersección define la magnitud exacta de la deformidad, y la línea bisectriz transversa que atraviesa el CORA determina dónde debe ubicarse el Eje de Corrección de la Angulación (ACA o bisagra).",
                            "REGLA 1 DE OSTEOTOMÍA: cuando la osteotomía pasa EXACTAMENTE por el CORA y la bisagra (ACA) se ubica sobre la línea bisectriz del CORA, la corrección realinea completamente el eje proximal y distal SIN crear ninguna traslación secundaria. Si la bisagra se coloca en la cortical CONVEXA se realiza una cuña de cierre (acorta ligeramente); si se coloca en la cortical CÓNCAVA se realiza una cuña de apertura (alarga ligeramente); si se coloca en el centro del hueso es una cuña neutra (cierre-apertura o domo).",
                            "REGLA 2 DE OSTEOTOMÍA: cuando por razones anatómicas (por ejemplo, el CORA cae dentro de la articulación o en un sitio con cicatriz/infección previa) la osteotomía debe hacerse a un nivel DISTINTO del CORA, pero el eje de corrección (ACA) se mantiene sobre el CORA, los fragmentos óseos deben sufrir simultáneamente ANGULACIÓN Y TRASLACIÓN en el sitio de la osteotomía para que los ejes proximal y distal queden perfectamente colineales (muy fácil de ejecutar con fijadores circulares/hexápodos o placas pre-dobladas).",
                            "REGLA 3 DE OSTEOTOMÍA: cuando tanto la osteotomía como la bisagra (ACA) se colocan a un nivel DISTINTO del CORA, la angulación se corrige pero los ejes proximal y distal quedan paralelos y DESPLAZADOS entre sí (deformidad secundaria de traslación o en bayoneta), alterando el eje mecánico final.",
                            "En deformidades bifocales o con gran curva diafisaria ('curva en sable' de raquitismo o enfermedad de Paget), el método de Paley identifica múltiples CORA que exigen osteotomías a doble nivel para evitar traslaciones extremas y restaurar un canal medular recto.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-paley-cora.svg",
                            "Síntesis de los ángulos normales de Paley, las tres reglas de osteotomía respecto al CORA y criterios de corrección aguda vs gradual.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Deformidades en plano oblicuo y evaluación de torsión en el plano axial (rotacional)",
                        "rotulos": ["Plano oblicuo verdadero", "TC rotacional bilateral", "Osteotomía desrotatoria"],
                        "puntos": [
                            "Una deformidad que aparece simultáneamente en la radiografía AP (ej. 15° de varo) y en la lateral (ej. 15° de antecurvatum) NO son dos deformidades separadas: geométricamente es UNA SOLA deformidad en un PLANO OBLICUO cuya magnitud real se calcula por Pitágoras (√[15² + 15²] ≈ 21.2°) y cuyo plano verdadero está orientado a 45° entre el plano coronal y el sagital.",
                            "Comprender el plano oblicuo permite realizar una sola osteotomía en cuña o un solo eje de bisagra orientado exactamente en el plano verdadero de la deformidad (método gráfico de Paley), logrando corrección simultánea de ambos planos con máxima superficie de contacto óseo.",
                            "El plano AXIAL (rotacional o torsional) es invisible en radiografías simples y solo se cuantifica con precisión clínica (perfil rotacional de Staheli: rotación interna/externa de cadera en prono y ángulo muslo-pie) y mediante TOMOGRAFÍA COMPUTARIZADA ROTACIONAL BILATERAL (cortes en cuello femoral, cóndilos femorales posteriores, meseta tibial posterior y eje bimaleolar).",
                            "Valores normales de torsión en el adulto: anteversión femoral normal ~10°–15° (si supera >30°–35° o existe retroversión sintomática puede requerir osteotomía desrotatoria femoral); torsión tibial externa normal ~20°–30° (torsión interna marcada o externa >40°–45° produce marcha con pies hacia adentro/afuera, dolor patelofemoral por 'síndrome de mala alineación miserable' —anteversión femoral + torsión tibial externa—).",
                            "Al ejecutar una osteotomía desrotatoria aguda (con clavo intramedular o placa), coloca SIEMPRE dos clavijas paralelas de referencia (una proximal y otra distal al corte) en el mismo plano antes de completar la osteotomía y utiliza un goniómetro estéril para medir el ángulo exacto de rotación corregida antes de bloquear definitivamente.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hto-cadera.png",
                            "Alineación tridimensional en los planos coronal, sagital y rotacional para restaurar ejes mecánicos normales.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Corrección aguda vs corrección gradual: límites neurovasculares y selección de implante",
                        "rotulos": ["Límites de corrección aguda", "Protección nervio peroneo", "Clavo magnético vs placa vs hexápodo"],
                        "puntos": [
                            "La elección entre corrección AGUDA (en una sola cirugía con fijación interna: placa bloqueada o clavo intramedular) frente a corrección GRADUAL (con fijador externo circular/hexápodo o clavo intramedular telescópico motorizado) depende de cinco factores: magnitud angular, presencia de acortamiento, estado de la piel/tejidos blandos, antecedente de infección y proximidad de nervios periféricos en el lado cóncavo.",
                            "La corrección AGUDA es ideal cuando la deformidad es uniplanar o moderada (<15°–20°), sin acortamiento significativo (>1.5–2 cm), piel sana y sin infección previa; ofrece comodidad inmediata para el paciente y evita el fijador externo. Se ejecuta con la técnica de 'tornillos de bloqueo polar o Poller' al usar clavos intramedulares para guiar el trayecto y evitar recaída angular en metáfisis anchas.",
                            "La corrección GRADUAL es obligatoria en: 1) Deformidades angulares severas (>20°–30°); 2) Necesidad simultánea de alargamiento óseo (>2–2.5 cm); 3) Corrección de deformidad en VALGO severo de tibia/rodilla o equino severo donde una apertura aguda estiraría el NERVIO PERONEO COMÚN (o el nervio tibial posterior en el túnel tarsiano) causando parálisis permanente; 4) Cicatrices adheridas o riesgo de síndrome compartimental; y 5) Antecedente de osteomielitis activa/reciente.",
                            "¡Regla neurovascular crítica!: ante cualquier corrección en varo-valgo importante alrededor de la cabeza del peroné (especialmente corregir valgo o rotación externa tibial >15°), realiza descompresión profiláctica del nervio peroneo común en el cuello del peroné (y del túnel tarsiano en correcciones graves de equino/retropié) o elige corrección gradual.",
                            "En acortamientos puros o deformidades combinadas en fémur y tibia sin infección, los CLAVOS INTRAMEDULARES TELESCÓPICOS MAGNÉTICOS (tipo PRECICE) han revolucionado la reconstrucción moderna: permiten corrección aguda angular + alargamiento gradual completamente interno sin clavos transcutáneos ni infecciones de pines (evitando la molestia del fijador externo), siempre que el canal permita alojar el clavo y no haya infección activa.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-paley-cora.svg",
                            "Criterios decisorios entre fijación interna aguda, clavo telescópico magnético y fijación circular gradual.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Planeación de osteotomías combinadas (doble nivel) alrededor de la rodilla",
                        "rotulos": ["Oblicuidad interlínea >5°", "DFO + HTO simultáneas", "Cálculo de cuña (regla 1 mm/°)"],
                        "puntos": [
                            "En deformidades severas en varo o valgo alrededor de la rodilla donde la planeación muestra que corregir todo el ángulo en un solo hueso dejaría un mMPTA >93°–95° o un mLDFA <82° (creando una inclinación excesiva de la interlínea articular >5°), la estrategia moderna es la OSTEOTOMÍA DE DOBLE NIVEL (DFO femoral + HTO tibial en el mismo acto quirúrgico).",
                            "En deformidades en VALGO de rodilla, el origen anatómico es predominantemente FEMORAL (mLDFA <85°); por ello la cirugía clásica es la osteotomía femoral distal varizante (DFO: cierre medial —más estable, permite carga precoz— o apertura lateral) en lugar de una HTO medial de cierre que inclinaría la interlínea.",
                            "El método trigonométrico de Miniaci permite calcular exactamente el tamaño en milímetros de la base de la cuña de apertura o cierre en la radiografía calibrada (regla práctica aproximada en tibia de ~60 mm de ancho: 1 mm de apertura equivale aproximadamente a 1° de corrección, pero siempre debe verificarse mediante la fórmula geométrica exacta sobre la imagen calibrada).",
                            "Durante la cirugía de osteotomía correctora, el control intraoperatorio del eje mecánico global se verifica extendiendo un cable metálico radiopaco ('cable de cauterio' o barra de alineación) bajo fluoroscopía desde el centro de la cabeza femoral hasta el centro del tobillo y confirmando exactamente en qué porcentaje de la rodilla cruza la meseta tibial antes de insertar los tornillos definitivos.",
                            "No olvides verificar en cada osteotomía el plano sagital (pendiente tibial posterior en HTO y flexión/extensión en DFO) para no crear hiperextensión (recurvatum) ni limitación de extensión.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hto-cadera.png",
                            "Verificación intraoperatoria del eje mecánico global y preservación de una línea articular horizontal tras osteotomía.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Integración de tecnología digital en planeación y prevención de complicaciones",
                        "rotulos": ["Planeación 3D y PSI", "Síndrome compartimental", "Pseudoartrosis de osteotomía"],
                        "puntos": [
                            "El software digital de planeación de deformidades (TraumaCad, BoneNinja) y los modelos 3D impresos a partir de TC bilateral comparativa (usando la extremidad sana en espejo como plantilla anatómica exacta) permiten diseñar guías de corte personalizadas (PSI) que reducen drásticamente el tiempo quirúrgico y la radiación en consolidaciones viciosas multiplanares complejas.",
                            "Las complicaciones mayores de la cirugía correctora de deformidades son: 1) Lesión nerviosa por estiramiento (nervio peroneo común en tibia proximal/valgo); 2) Síndrome compartimental agudo (especialmente tras osteotomías tibiales proximales -> vigilancia clínica estrecha sin bloqueos motores profundos que enmascaren el dolor); 3) Fractura de bisagra cortical con pérdida de corrección; y 4) Retardo de consolidación o pseudoartrosis (riesgo multiplicado por 3–4 en fumadores activos y aperturas >10–12 mm sin injerto).",
                            "En toda osteotomía tibial alta o de diáfisis con corrección aguda significativa, el alargamiento o la osteotomía oblicua del peroné a un nivel seguro (tercio medio-distal, lejos del cuello del peroné para proteger el nervio peroneo) evita que un peroné intacto bloquee la corrección o impida la compresión.",
                            "La suspensión estricta del tabaco al menos 4–6 semanas antes de la cirugía, la optimización de vitamina D y calcio y la fijación de estabilidad adecuada con respeto biológico del periostio son determinantes para la consolidación rápida.",
                            "Documentar en tele-radiografía final en carga tanto la corrección del MAD como los ángulos mLDFA, mMPTA y la longitud real confirma el logro técnico y sirve de base para auditoría de resultados.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-paley-cora.svg",
                            "Checklist de seguridad en planeación y ejecución de osteotomías multiplanares.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Parámetro de Paley", "Valor normal (rango)", "Qué evalúa", "Implicación quirúrgica"],
                    "filas": [
                        ["MAD (Eje mecánico)", "8 mm medial (3–17 mm)", "Alineación global varo/valgo", ">15 mm medial = varo · >10 mm lat. = valgo"],
                        ["mLDFA", "87° (85°–90°)", "Orientación femoral distal", "<85° = valgo femoral (DFO) · >90° = varo fem."],
                        ["mMPTA", "87° (85°–90°)", "Orientación tibial proximal", "<85° = varo tibial (HTO) · >90° = valgo tib."],
                        ["JLCA", "0°–2°", "Congruencia / laxitud rodilla", ">2°–3° indica desgaste condral o laxitud ligam."],
                    ],
                },
                "banderas_rojas": [
                    "Tomar tele-radiografías guiándose por los pies en lugar de centrar las rótulas estrictamente al frente: introduce errores rotacionales graves que falsean mLDFA y mMPTA.",
                    "Corregir de forma aguda un valgo severo (>15°–20°) o una rotación externa tibial importante sin descomprimir el nervio peroneo común: riesgo alto de pie caído iatrogénico.",
                    "Realizar una osteotomía y colocar la bisagra lejos del CORA sin trasladar los fragmentos (Regla 3 de Paley): genera una deformidad secundaria en bayoneta.",
                    "Corregir un varo o valgo severo en un solo hueso produciendo una inclinación de la línea articular >5°–10°: acelera la degeneración por cizallamiento condral.",
                ],
                "perlas": [
                    "Regla 1 de Paley: osteotomía EN el CORA con bisagra en su bisectriz = corrección angular pura sin traslación secundaria.",
                    "Regla 2 de Paley: osteotomía LEJOS del CORA manteniendo el eje de corrección (ACA) en el CORA = angulación + TRASLACIÓN obligatoria para mantener ejes colineales.",
                    "Una deformidad visible tanto en AP como en lateral es una sola deformidad en un plano oblicuo cuya magnitud es √(AP² + Lat²).",
                    "Las deformidades torsionales/rotacionales no se miden en radiografías simples: solicita TC rotacional bilateral y usa dos clavijas paralelas en quirófano.",
                    "En acortamientos sin infección ni deformidad extrema, los clavos telescópicos magnéticos internos evitan la morbilidad y las infecciones de los fijadores externos.",
                ],
            },
            "guion": {
                "entrada": "La reconstrucción de deformidades multiplanares es la geometría más elegante de nuestra especialidad. Cuando dominas el método de Paley, dejas de adivinar cuánto cortar o dónde poner la bisagra y empiezas a predecir al milímetro cómo quedará el eje mecánico de tu paciente. Hoy vas a dominar el test de mala alineación, las tres reglas del CORA, las deformidades en plano oblicuo y cuándo elegir corrección aguda frente a gradual.",
                "puentes": [
                    "Comenzamos por el lenguaje básico universal: cómo tomar una tele-radiografía válida y leer el MAD, mLDFA, mMPTA y JLCA.",
                    "Entremos al corazón del método: el CORA y las tres reglas de osteotomía de Paley que predicen exactamente cuándo habrá traslación secundaria.",
                    "Pasemos ahora a las deformidades tridimensionales: cómo calcular el plano oblicuo real y cómo medir y corregir alteraciones rotacionales con TC bilateral.",
                    "Veamos los límites biológicos entre corrección aguda y gradual, la protección del nervio peroneo y el papel actual de los clavos telescópicos magnéticos.",
                    "Revisemos cuándo una rodilla exige osteotomía de doble nivel para no inclinar la interlínea articular y cómo verificar el eje en quirófano con el cable.",
                    "Cerramos integrando la planeación 3D digital y las medidas que previenen el síndrome compartimental y la pseudoartrosis.",
                ],
                "cierre": "Llévate siempre estas reglas de oro: rótulas estrictamente al frente en toda tele-radiografía, mLDFA y mMPTA normales en 87 grados, osteotomía fuera del CORA exige traslación y protege siempre el nervio peroneo en correcciones de valgo. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "Paley D — Principles of Deformity Correction (Normal Alignment & CORA Rules, JBJS / CORR)", "u": "https://pubmed.ncbi.nlm.nih.gov/8194225/"},
                {"t": "ESSKA Consensus — Double-Level Osteotomy and Deformity Planning Around the Knee (KSSTA 2022)", "u": "https://pubmed.ncbi.nlm.nih.gov/35147727/"},
                {"t": "Rozbruch SR et al. — Motorized Intramedullary Lengthening Nails (JAAOS)", "u": "https://pubmed.ncbi.nlm.nih.gov/25264666/"},
                {"t": "AO Surgery Reference — Malunion and Deformity Correction Principles", "u": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/tibial-shaft"},
            ],
            "tarjetas": [
                card("¿Cómo deben posicionarse las extremidades inferiores para obtener una tele-radiografía válida según Paley?", "En bipedestación con carga, con las RÓTULAS estrictamente centradas al frente (sin guiarse por los pies) y nivelando la pelvis con alzas conocidas."),
                card("¿Dónde pasa normalmente el eje mecánico global en el test de mala alineación (MAD) de Paley?", "Aproximadamente 8 mm (rango 3–17 mm) MEDIAL al centro de la rodilla."),
                card("¿Cuáles son los valores normales de mLDFA, mMPTA, JLCA y mLDTA en el plano coronal?", "mLDFA: 87° (85°–90°); mMPTA: 87° (85°–90°); JLCA: 0°–2°; mLDTA: 89° (86°–92°)."),
                card("¿Qué es el CORA en el método de Paley?", "El Centro de Rotación de la Angulación: punto de intersección entre el eje proximal y el eje distal de un hueso deformado."),
                card("¿Qué ocurre según la Regla 1 vs Regla 2 de Paley cuando la osteotomía se hace EN el CORA vs LEJOS del CORA?", "Regla 1 (en el CORA): corrección angular pura sin traslación; Regla 2 (osteotomía lejos del CORA con ACA en el CORA): requiere angulación + TRASLACIÓN para mantener ejes colineales."),
                card("¿Qué defecto produce la Regla 3 de Paley (osteotomía Y bisagra colocadas lejos del CORA)?", "Corrige la angulación pero deja los ejes proximal y distal paralelos y desplazados (deformidad en bayoneta / traslación secundaria)."),
                card("¿Cómo se calcula la magnitud real de una deformidad que mide 12° en AP y 16° en lateral (plano oblicuo)?", "Por teorema de Pitágoras: √(12² + 16²) = √400 = 20° en un único plano oblicuo verdadero."),
                card("¿Qué estudio de imagen cuantifica con exactitud una deformidad rotacional (torsión femoral o tibial)?", "Tomografía computarizada rotacional bilateral (midiendo anteversión femoral y torsión tibial respecto al eje bimaleolar)."),
                card("¿Qué herramienta técnica en quirófano garantiza medir con exactitud los grados de una osteotomía desrotatoria?", "Colocar dos clavijas paralelas de referencia (una proximal y otra distal al corte) antes de completar la osteotomía y medir el ángulo con goniómetro estéril."),
                card("¿Qué nervio corre mayor riesgo al corregir agudamente una deformidad severa en VALGO o rotación externa de la tibia proximal?", "El nervio peroneo común en el cuello del peroné (exige corrección gradual o descompresión profiláctica)."),
                card("¿Cuándo está indicada una osteotomía de DOBLE NIVEL (DFO + HTO) alrededor de la rodilla?", "Cuando corregir toda la deformidad en un solo hueso crearía una inclinación patológica de la interlínea articular (>5°, ej. mMPTA >93°–95°)."),
                card("¿Cuál es la ventaja principal de un clavo intramedular telescópico magnético frente a un fijador externo en alargamientos femorales?", "Permite alargamiento gradual completamente interno sin infecciones del trayecto de pines ni fibrosis muscular por transfixión, en canales sin infección previa."),
            ],
            "preguntas": [
                preg("En una tele-radiografía de miembro inferior con rótulas al frente, el eje mecánico pasa 36 mm medial al centro de la rodilla (varo severo); mides mLDFA = 96°, mMPTA = 87° y JLCA = 1°. ¿Dónde reside el origen anatómico del varo y qué osteotomía corresponde?", ["En el fémur distal (mLDFA elevado >90° con tibia normal); corresponde una osteotomía femoral distal (DFO) valguizante", "En la tibia proximal; realizar HTO valguizante", "En la articulación del tobillo; artrodesis", "Es una alineación completamente normal"], 0, "mLDFA normal es 87° (85°–90°); 96° confirma 9° de varo femoral mientras la tibia (mMPTA 87°) es normal."),
                preg("Al planear la corrección de una deformidad diafisaria tibial donde el CORA coincide con una cicatriz adherida no apta para incisión, decides hacer la osteotomía 4 cm proximal al CORA. Según la Regla 2 de Paley, ¿qué debes combinar en el sitio de la osteotomía para que los ejes queden perfectamente colineales?", ["Angulación Y traslación simultáneas (manteniendo el eje de corrección ACA en el CORA)", "Únicamente angulación simple sobre la cortical convexa sin trasladar", "Solo acortamiento axial sin corregir ángulo", "Rotación interna de 45°"], 0, "Al cortar lejos del CORA, alinear los ejes sin efecto bayoneta exige necesariamente traslación más angulación (Regla 2)."),
                preg("Un paciente tiene una consolidación viciosa tibial de 15° de varo en la radiografía AP y 20° de procurvatum en la lateral. ¿Cuál es la magnitud real de la deformidad en su plano oblicuo verdadero?", ["25° (√[15² + 20²])", "35° (15 + 20)", "5° (20 − 15)", "17.5° (promedio)"], 0, "Una deformidad biplanar equivale geométricamente a una sola angulación en el plano oblicuo de magnitud √(15² + 20²) = √625 = 25°."),
                preg("Un joven de 23 años acude con deformidad en VALGO severo de tibia proximal de 24° y acortamiento de 3.5 cm tras epifisiodesis postraumática infantil. ¿Qué estrategia minimiza el riesgo de parálisis del nervio peroneo común?", ["Corrección gradual con fijador externo circular/hexápodo (valorando descompresión profiláctica del nervio peroneo en el cuello del peroné)", "Corrección aguda en un solo tiempo abriendo 24° y alargando 3.5 cm con placa", "Resección del nervio peroneo para evitar dolor", "Artroplastia total de rodilla primaria"], 0, "Corregir agudamente 24° de valgo y 3.5 cm de longitud somete al nervio peroneo a un estiramiento agudo altísimo; la corrección gradual es el estándar seguro."),
                preg("Durante el examen físico y TC rotacional de una adolescente con dolor anterior severo de rodilla ('síndrome de mala alineación miserable'), ¿qué combinación torsional característica encuentras?", ["Anteversión femoral aumentada (torsión femoral interna) COMBINADA con torsión tibial externa aumentada", "Retroversión femoral con pie plano flexible", "Varo aislado de tobillo sin alteración torsional", "Sinostosis radiocubital"], 0, "El síndrome de mala alineación miserable combina anteversión femoral excesiva ('rótulas bizcas') con torsión tibial externa compensatoria."),
                preg("¿Cómo se verifica de forma confiable en quirófano el eje mecánico global antes de fijar definitivamente una osteotomía correctora alrededor de la rodilla?", ["Extendiendo un cable radiopaco tenso bajo fluoroscopía desde el centro de la cabeza femoral hasta el centro del tobillo y verificando dónde cruza la meseta tibial", "Midiendo únicamente a simple vista sobre los campos estériles", "Comparando la longitud de las agujetas de los zapatos", "Tomando solo una radiografía de tobillo"], 0, "El método del cable radiopaco del centro de la cadera al centro del tobillo permite comprobar exactamente el MAD intraoperatoriamente."),
                preg("¿Qué sucede si al tomar una tele-radiografía de miembros inferiores el técnico coloca los pies rectos hacia adelante en un paciente con 40° de torsión tibial externa?", ["Las rodillas y el fémur quedan rotados hacia adentro (rótulas mirando hacia medial), falseando gravemente el mLDFA y el mMPTA reales", "Mejora la precisión del ángulo JLCA", "No tiene ningún efecto sobre el plano coronal", "Mide directamente la anteversión femoral"], 0, "La tele-radiografía válida exige siempre rótulas centradas al frente, independientemente de hacia dónde apunten los pies."),
                preg("En una consolidación viciosa de diáfisis femoral con 18° de varo y 3 cm de acortamiento en un adulto sano sin antecedente de infección, ¿qué implante moderno permite corregir el ángulo y alargar gradualmente sin pines transcutáneos?", ["Clavo intramedular telescópico accionado magnéticamente (tipo PRECICE) con corrección aguda del varo + alargamiento gradual interno", "Placa de reconstrucción pélvica de 3.5 mm", "Clavo elástico pediátrico de titanio", "Yeso pelvipédico por 6 meses"], 0, "En canales femorales sin infección, los clavos telescópicos magnéticos ofrecen alargamiento preciso con mínima morbilidad y sin infecciones de pines."),
            ],
            "caso": {
                "titulo": "Consolidación viciosa femoral multiplanar en varo, rotación interna y acortamiento",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 34 años con consolidación viciosa diafisaria de fémur derecho tras fractura manejada hace 5 años. Refiere cojera y dolor medial de rodilla. En tele-radiografía con rótulas al frente el MAD es de 42 mm medial (varo severo), mLDFA = 104° (tibia normal, mMPTA = 87°), con CORA en el tercio medio-distal de la diáfisis (17° de varo), acortamiento de 3.2 cm y en la TC rotacional bilateral mides 25° de rotación interna mal consolidada. No tiene antecedente de infección. ¿Cómo planeas la corrección?",
                        "opciones": [
                            {"t": "Realizar la osteotomía en el CORA femoral (Regla 1 de Paley), corregir agudamente el varo (17°) y la rotación interna (25° usando dos clavijas paralelas + goniómetro) e implantar un clavo intramedular telescópico magnético (o fijador externo) para alargar gradualmente los 3.2 cm", "ok": True, "ir": "n2", "fb": "Planeación tridimensional de excelencia: ataca el origen exacto en el fémur (sin inclinar la tibia sana), usa Regla 1 en el CORA y alarga gradualmente los 3.2 cm."},
                            {"t": "Realizar una osteotomía tibial alta valguizante de 17° para compensar el varo femoral y no tocar el fémur", "ok": False, "ir": "n1", "fb": "Error geométrico grave: dejaría la tibia con un mMPTA >104° y una línea articular severamente oblicua, sin corregir ni la rotación ni los 3.2 cm de acortamiento."},
                            {"t": "Alargar agudamente los 3.2 cm en el quirófano y fijar con placa lateral", "ok": False, "ir": "n1", "fb": "Inseguro: un alargamiento femoral agudo >2–2.5 cm somete al nervio ciático y los vasos femorales a estiramiento severo y deja un defecto cortical con altísimo riesgo de pseudoartrosis."},
                        ],
                    },
                    "n2": {
                        "texto": "Al realizar el control radiográfico al mes durante la fase de alargamiento gradual con el clavo telescópico magnético a 1 mm/día, la regeneración ósea avanza limpiamente y el paciente refiere tirantez progresiva en la flexión de rodilla (baja de 125° a 85°). ¿Cuál es la conducta correcta?",
                        "opciones": [
                            {"t": "Intensificar la fisioterapia diaria enfocada en extensión de rodilla/estiramiento del cuádriceps e isquiotibiales y reducir temporalmente el ritmo de distracción (ej. 0.5–0.75 mm/día) o pausar unos días si la pérdida de arco progresa", "ok": True, "ir": "fin", "fb": "Manejo experto de complicaciones de alargamiento: las contracturas musculares responden al ajuste temprano del ritmo y fisioterapia intensiva, evitando subluxación o rigidez permanente."},
                            {"t": "Acelerar la distracción a 2.5 mm/día para terminar más rápido y luego rehabilitar", "ok": False, "ir": "n2", "fb": "Doble error: acelerar a 2.5 mm/día rompe el regenerado óseo (hipotrófico) y agrava peligrosamente la contractura articular y neuropraxia."},
                            {"t": "Retirar el clavo inmediatamente antes de que consolide el regenerado", "ok": False, "ir": "n2", "fb": "Retirar el soporte interno antes de la consolidación cortical colapsa todo el alargamiento ganado."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con ajuste del ritmo a 0.75 mm/día y fisioterapia diaria se alcanzan los 3.2 cm exactos manteniendo 0°–125° de arco de rodilla. A los 5 meses la corticalización en 3 de 4 corticales permite carga total libre con MAD normalizado y desaparición del dolor medial.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Fijación externa circular (Ilizarov y hexápodos)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rec-ilizarov-hexapodos",
            "titulo": "Fijación externa circular (Ilizarov y hexápodos)",
            "anio": "R4",
            "bloque": 2,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Principios biomecánicos, corticotomía, ritmo de distracción, transporte óseo y complicaciones",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 36 años queda tras desbridamiento radical de una fractura expuesta de tibia infectada con un defecto óseo segmentario diafisario de 8 cm y buena cobertura blanda. Decides realizar un transporte óseo bifocal con fijador circular: ¿cómo debes ejecutar la corticotomía metafisaria para preservar la osteogénesis, cuál es la latencia y ritmo estándar de distracción y qué suele necesitar el sitio de acoplamiento ('docking site') al terminar el transporte?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Los principios biológicos y mecánicos descubiertos por Gavriil Ilizarov transformaron para siempre el salvamento de extremidades: demostraron que el hueso vivo sometido a tracción lenta, rítmica y mecánicamente estable genera hueso nuevo autólogo de calidad nativa sin necesidad de injertos masivos ('osteogénesis por distracción'). Al combinar estos principios biológicos con la precisión computarizada de los fijadores hexápodos modernos (plataforma Stewart-Gough), el cirujano reconstructivo R4 puede alargar extremidades, transportar segmentos óseos a través de defectos de más de 10 cm y corregir deformidades hexadimensionales incluso en terreno infectado.",
                "secciones": [
                    {
                        "h": "1. Ley de tensión-estrés de Ilizarov y biomecánica del fijador circular",
                        "rotulos": ["Ley tensión-estrés", "Agujas transfixiantes tensadas", "Micromovimiento axial"],
                        "puntos": [
                            "La Ley de Tensión-Estrés de Ilizarov establece que la tracción gradual, controlada y rítmica aplicada sobre tejido vivo vascularizado estimula metabólicamente la neohistogénesis: no solo se forma hueso nuevo por osificación intramembranosa (a lo largo de columnas paralelas al vector de tracción), sino que también crecen vasos sanguíneos, nervios, músculos y piel.",
                            "Biomecánica del fijador circular: a diferencia de los fijadores monolaterales rígidos que cargan en voladizo (generando cizallamiento indeseable en el foco), los anillos circulares conectados mediante agujas transfixiantes finas de 1.8 mm tensadas a 110–130 kg (y tornillos de Schanz recubiertos de hidroxiapatita en montajes híbridos) proporcionan excelente resistencia a la flexión y torsión mientras permiten una carga axial elástica beneficiosa ('micromovimiento axial') que estimula el callo y permite apoyo temprano.",
                            "Reglas geométricas de montaje estable en anillos: 1) Ángulo ideal de cruce entre dos agujas en un mismo anillo = 60°–90° (cruces <30°–45° pierden estabilidad en el plano perpendicular; si la anatomía neurovascular limita el ángulo se añade una oliva opuesta o un tornillo de Schanz fuera del plano); 2) Dos niveles de fijación por cada segmento óseo ('near-far'); 3) Dejar al menos 2 cm (dos traveses de dedo) de holgura entre la piel y el anillo, especialmente en la cara posterior de la pantorrilla donde el edema aumenta en decúbito; y 4) Usar anillos de diámetro ajustado (a menor diámetro, mayor rigidez).",
                            "Pasaje seguro de agujas transfixiantes: conocer los corredores anatómicos seguros en cada nivel de la pierna (evitar nervio peroneo común en el cuello del peroné, vasos tibiales anteriores en la membrana interósea, paquete tibial posterior y tendones), avanzar a través de partes blandas con el motor APAGADO (o a pulso manual) y perforar el hueso a baja velocidad enfriando con solución salina (evitando necrosis térmica en anillo que afloja el pin y causa osteomielitis del trayecto).",
                            "Las agujas con oliva ('olive wires') cumplen dos funciones clave: actúan como tope mecánico para impedir el deslizamiento del hueso sobre la aguja y permiten aplicar compresión interfragmentaria o tracción selectiva sobre un fragmento transportado.",
                        ],
                        "figura": fig_png(
                            "proc-nb3-fijador-tibia.png",
                            "Fijador externo circular realizando transporte óseo segmentario tibial con regenerado óseo en distracción.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Técnica biológica de la corticotomía y protocolo de latencia, distracción y consolidación",
                        "rotulos": ["Corticotomía baja energía", "Latencia 5–7 días", "Ritmo 1 mm/día (4×0.25)"],
                        "puntos": [
                            "La osteotomía para osteogénesis por distracción debe ser de BAJA ENERGÍA y preferentemente en región METAFISARIA (mayor flujo sanguíneo, mayor diámetro óseo y excelente capacidad osteogénica frente a la diáfisis cortical): se ejecuta mediante múltiples perforaciones corticales con broca fina enfriada completadas con osteotomo estrecho (técnica percutánea de De Bastiani) o con sierra de alambre de Gigli subperióstica. ¡Regla absoluta!: NUNCA usar una sierra oscilante eléctrica de alta velocidad porque quema los osteoblastos y arruina el regenerado.",
                            "Es indispensable comprobar mediante fluoroscopía intraoperatoria (prueba de rotación suave de los anillos de ~5°) que la osteotomía es 100 % completa antes de salir de quirófano, pues un puente cortical residual impedirá la distracción y doblará los pines.",
                            "El ciclo biológico de Ilizarov consta de tres fases rigurosas: 1) FASE DE LATENCIA (5 a 7 días en niños/metáfisis; 7 a 10 días en adultos o diáfisis/hueso irradiado): permite que se organice el hematoma y se forme el callo blando vascularizado inicial; 2) FASE DE DISTRACCIÓN: ritmo estándar de 1.0 mm por día dividido en 4 incrementos de 0.25 mm cada 6 horas (mayor fraccionamiento produce mejor calidad ósea y menos dolor/daño nervioso); y 3) FASE DE CONSOLIDACIÓN: dura habitualmente el DOBLE del tiempo de distracción (relación consolidación/distracción ~2:1; índice de fijación externa global ~1.5 a 2 meses por centímetro alargado).",
                            "El ritmo de distracción se ajusta dinámicamente según las radiografías cada 2 semanas: si el regenerado se ve pálido, en reloj de arena o quístico ('regenerado hipotrófico'), se REDUCE el ritmo a 0.5–0.75 mm/día o se hace compresión-distracción en acordeón; si comienza a consolidar prematuramente (típico en niños pequeños), se ACELERA brevemente a 1.25–1.5 mm/día.",
                            "Criterio radiográfico seguro para retirar el fijador externo: corticalización continua visible en al menos 3 de las 4 corticales en radiografías AP y lateral, acompañada idealmente de una prueba de dinamización (aflojar las barras durante 2–4 semanas permitiendo carga plena sin dolor ni colapso antes del retiro definitivo).",
                        ],
                        "figura": fig_svg(
                            "r4-rec-ilizarov-hexapodo.svg",
                            "Fases de la osteogénesis por distracción (latencia, distracción 4×0.25 mm y consolidación), hexápodos y manejo de complicaciones.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Transporte óseo en defectos masivos: monofocal, bifocal, trifocal y 'docking site'",
                        "rotulos": ["Transporte bifocal vs trifocal", "Acoplamiento ('docking site')", "Transporte sobre clavo/placa"],
                        "puntos": [
                            "El transporte óseo por distracción permite reconstruir defectos segmentarios masivos (>4–5 cm hasta >15 cm) secundarios a osteomielitis crónica, pseudoartrosis infectada o trauma abierto sin necesidad de grandes autoinjertos ni aloinjertos masivos.",
                            "Modalidades según el tamaño del defecto: 1) Acortamiento agudo + realargamiento proximal (excelente para defectos de 3–5 cm con defecto de piel simultáneo porque cierra la herida sin colgajo libre, cuidando siempre la perfusión distal arterial con Doppler para no acodar vasos); 2) Transporte BIFOCAL (una corticotomía metafisaria que desliza un segmento óseo a 1 mm/día hasta cerrar el defecto); y 3) Transporte TRIFOCAL (dos corticotomías simultáneas —proximal y distal— o en tándem que convergen a 2 mm/día combinados, reduciendo casi a la mitad el tiempo total en fijador para defectos gigantes >8–10 cm).",
                            "El punto más crítico del transporte óseo es el SITIO DE ACOPLAMIENTO ('docking site'): tras meses viajando por los tejidos blandos, el extremo anterior del segmento transportado se recubre de tejido fibroso y hueso esclerótico avascular y con frecuencia sufre ligera desviación angular o invaginación cutánea.",
                            "Por ello, en la gran mayoría de los transportes óseos se realiza un procedimiento programado de 'docking site': incisión pequeña al contactar los fragmentos, escisión del tejido fibroso interpuesto, recanalización/refrescamiento hasta hueso sangrante, aporte de autoinjerto esponjoso de cresta ilíaca y compresión axial firme en el fijador (evitando meses innecesarios de pseudoartrosis del docking).",
                            "Para acortar dramáticamente el tiempo que el paciente lleva el fijador externo ('External Fixation Index'), existen técnicas integradas modernas: transporte sobre clavo (LON/TON), conversión secundaria a clavo/placa bloqueada al terminar el transporte (solo si no hubo infección activa reciente y los trayectos de pines están limpios) o clavos de transporte totalmente internos motorizados.",
                        ],
                        "figura": fig_png(
                            "proc-nb3-fijador-tibia.png",
                            "Cierre progresivo de un defecto tibial segmentario mediante transporte óseo hasta el sitio de acoplamiento ('docking site').",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Fijadores hexápodos asistidos por software (Taylor Spatial Frame y equivalentes)",
                        "rotulos": ["Plataforma Stewart-Gough", "6 grados de libertad", "Parámetros de montaje"],
                        "puntos": [
                            "El fijador circular hexápodo (como el Taylor Spatial Frame —TSF— o TrueLok Hex) sustituye las barras roscadas y bisagras mecánicas del Ilizarov clásico por DOS anillos unidos mediante SEIS puntales telescópicos numerados (geometría de plataforma Stewart-Gough), capaces de corregir simultáneamente los 6 grados de libertad (angulación coronal, sagital, rotación axial y traslación en los tres ejes más longitud) sin desarmar ni modificar el armazón.",
                            "El cirujano introduce en el software tres grupos de parámetros medidos en radiografías calibradas ortogonales: 1) Parámetros de DEFORMIDAD (angulación y traslación en AP, lateral y rotación axial); 2) Parámetros de MONTAJE del anillo de referencia respecto al origen/CORA (desplazamiento anterior-posterior, medial-lateral, axial y rotación del anillo); y 3) Parámetros del ARMAZÓN (diámetro de anillos y longitud de los 6 puntales), más la estructura de riesgo más vulnerable (ej. nervio peroneo o arteria tibial posterior para que el programa limite la velocidad real de estiramiento sobre esa estructura a <=1 mm/día).",
                            "El software genera una prescripción diaria sumamente clara para el paciente (giros codificados por color y número en los 6 puntales cada día) y permite realizar correcciones residuales finas al final de la distracción simplemente tomando nuevas radiografías y generando una nueva receta sin volver a quirófano.",
                            "Limitación práctica que debes vigilar en hexápodos: los errores en la ortogonalidad de las radiografías de planeación (mal centrado del anillo maestro) o invertir el signo medial/lateral al cargar datos provocan desviaciones inesperadas; revisar clínicamente al paciente cada 1–2 semanas y repetir radiografías a mitad de corrección detecta y corrige cualquier error de inmediato.",
                            "La combinación de hexápodo en la zona de deformidad + anillo adicional de Ilizarov clásico permite ejecutar al mismo tiempo transporte óseo lineal y corrección multiplanar compleja en pie y pierna.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-ilizarov-hexapodo.svg",
                            "Integración de parámetros de deformidad, montaje y estructura de riesgo en la prescripción diaria de fijadores hexápodos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Clasificación y manejo de complicaciones (Paley: problemas, obstáculos y complicaciones)",
                        "rotulos": ["Problemas vs Obstáculos", "Infección de pines (Checketts)", "Contractura y equino"],
                        "puntos": [
                            "Paley clasificó sistemáticamente las dificultades del alargamiento óseo en tres niveles para auditar honestamente resultados: 1) PROBLEMAS (se resuelven sin cirugía antes de terminar el tratamiento, ej. infección superficial de pin grado 1–2 o rigidez leve); 2) OBSTÁCULOS (requieren un procedimiento quirúrgico adicional pero se resuelven sin secuela al final, ej. cambio de pin aflojado, injerto del docking site o liberación tendinosa); y 3) COMPLICACIONES VERDADERAS (secuelas que persisten al finalizar el tratamiento, ej. rigidez articular permanente, lesión nerviosa definitiva o fractura del regenerado).",
                            "La INFECCIÓN DEL TRAYECTO DE CLAVOS/PINES es el evento más frecuente (>50 % de pacientes presentan al menos un episodio menor), graduado según Checketts-Otterburn (grados 1–3 menores: eritema, secreción seropurulenta -> higiene diaria con solución salina/clorhexidina, liberación de piel tensa y antibiótico oral corto dirigido contra S. aureus; grados 4–6 mayores: aflojamiento del pin, osteólisis en anillo o secuestro -> retiro inmediato del pin afectado, desbridamiento y reubicación si es necesario).",
                            "La CONTRACTURA ARTICULAR (flexión de rodilla en alargamiento femoral; equino de tobillo en alargamiento tibial) ocurre porque los músculos biarticulares (cuádriceps, isquiotibiales y gastrocnemio) se resisten al estiramiento: exige fisioterapia diaria obligatoria, férula antiequino acoplada al anillo distal (o extensión temporal de un anillo al pie en alargamientos tibiales >4–5 cm) y reducir/pausar la distracción si la articulación pierde movilidad o muestra signos incipientes de subluxación en radiografía.",
                            "Otras complicaciones críticas: consolidación prematura (exige repetir corticotomía si se fusiona completamente), regenerado hipotrófico/retrasado (pausar, comprimir en acordeón, optimizar vitamina D y suspender estrictamente el TABACO), lesión nerviosa por tracción (disminuir/detener distracción de inmediato y descomprimir el nervio si no mejora) y fractura o angulación tardía del regenerado tras retirar prematuramente el fijador.",
                            "El apoyo psicológico y la educación previa del paciente y su familia sobre el tiempo real con el fijador externo (a menudo 6 a 12 meses), el cuidado meticuloso de los pines y el control multimodal del dolor son determinantes para evitar el agotamiento emocional.",
                        ],
                        "figura": fig_png(
                            "proc-nb3-fijador-tibia.png",
                            "Vigilancia clínica del regenerado óseo, interfases de pines y protección articular durante el alargamiento.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Criterios de dinamización, retiro seguro y prevención de refractura del regenerado",
                        "rotulos": ["Regla 3 de 4 corticales", "Dinamización progresiva", "Protección posretiro"],
                        "puntos": [
                            "Retirar un fijador circular antes de tiempo es la causa directa de fractura o plastia angular catastrófica del regenerado recién formado; nunca te guíes únicamente por el calendario, sino por la biología radiográfica.",
                            "Criterio estándar de consolidación del regenerado: presencia de hueso cortical continuo y denso en al menos TRES de las cuatro corticales observadas en proyecciones AP y lateral (o confirmación por TC de cortes finos cuando los anillos superpuestos dificultan la lectura).",
                            "Antes del retiro definitivo se realiza una fase de DINAMIZACIÓN controlada durante 2 a 4 semanas (aflojando las barras/puntales de conexión para transferir carga axial fisiológica completa al hueso nuevo): si el paciente camina con carga total sin dolor y sin colapso ni desviación en la radiografía de control, el regenerado soporta el retiro seguro.",
                            "Tras retirar el fijador (frecuentemente bajo sedación o anestesia breve), proteger la extremidad con una bota o yeso funcional / ortesis durante 3 a 4 semanas con carga progresiva previene fracturas por estrés a través de los orificios de los pines de Schanz.",
                            "Recordatorio sobre el tabaco y los AINE prolongados: el tabaquismo duplica el tiempo de maduración del regenerado y eleva severamente las pseudoartrosis del docking site; suspender nicotina es requisito fundamental para cualquier programa de alargamiento o transporte óseo.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-ilizarov-hexapodo.svg",
                            "Criterios radiográficos de maduración del regenerado, dinamización y protección posretiro.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Fase / parámetro Ilizarov", "Valor estándar", "Objetivo biológico", "Ajuste ante anomalía"],
                    "filas": [
                        ["Corticotomía", "Baja energía (broca + osteotomo/Gigli)", "Preservar periostio y vasos endostales", "Jamás sierra oscilante (necrosis térmica)"],
                        ["Latencia", "5–7 días (7–10 d en adulto/diáfisis)", "Organizar hematoma y callo inicial", "Alargar si hueso irradiado o baja biología"],
                        ["Distracción", "1.0 mm/día en 4 pasos de 0.25 mm", "Osificación intramembranosa continua", "Bajar a 0.5–0.75 mm si regenerado débil/dolor"],
                        ["Consolidación / Retiro", "~2× tiempo distracción; 3/4 corticales", "Corticalización estable + dinamización", "Injerto en docking site si retardo de unión"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar la osteotomía de alargamiento con sierra oscilante eléctrica de alta velocidad: la necrosis térmica cortical destruye la capacidad de formar regenerado óseo.",
                    "Continuar distrayendo a 1 mm/día pese a aparición de parestesias en el dorso del pie o pérdida rápida de flexión/extensión articular: riesgo de parálisis nerviosa definitiva o subluxación articular.",
                    "Retirar el fijador circular sin observar corticalización en al menos 3 de 4 corticales y sin prueba previa de dinamización: alto riesgo de colapso y fractura del regenerado.",
                    "Ignorar un pin aflojado con osteólisis radiográfica en anillo (Checketts grado >=4) tratándolo solo con antibióticos orales: progresa a osteomielitis del trayecto; debe retirarse y desbridarse.",
                ],
                "perlas": [
                    "Protocolo clásico de Ilizarov: corticotomía metafisaria de baja energía -> latencia 5–7 días -> distracción 1 mm/día (0.25 mm c/6 h) -> consolidación ~2× tiempo de distracción.",
                    "Un fijador circular es biomecánicamente superior a un monolateral porque permite micromovimiento axial elástico con carga temprana eliminando el cizallamiento.",
                    "En transporte óseo, planea casi siempre un procedimiento pequeño de refrescamiento + autoinjerto en el 'docking site' al llegar el fragmento para garantizar consolidación.",
                    "Los hexápodos (6 puntales en plataforma Stewart-Gough) corrigen los 6 grados de libertad simultáneamente mediante prescripción diaria por software sin desarmar el marco.",
                    "En alargamientos tibiales >4–5 cm protege el tobillo contra equino mediante fisioterapia intensiva y extensión de férula/anillo temporal al pie.",
                ],
            },
            "guion": {
                "entrada": "Pocas ideas en la historia de la cirugía ortopédica han salvado tantas piernas como la ley de tensión-estrés de Ilizarov: el hueso vivo, cuando se distrae con paciencia y estabilidad, crece por sí mismo y cierra defectos que parecían destinados a amputación. Hoy vas a dominar la biomecánica de los anillos, la corticotomía biológica, el transporte óseo, los hexápodos modernos y cómo manejar cada complicación.",
                "puentes": [
                    "Arrancamos por la ley de tensión-estrés y las reglas mecánicas que hacen rígido pero elástico a un fijador circular.",
                    "Entremos al protocolo paso a paso de la osteogénesis por distracción: corticotomía sin necrosis térmica, latencia, ritmo de un milímetro al día y consolidación.",
                    "Ahora apliquémoslo a los grandes defectos segmentarios mediante el transporte óseo bifocal y trifocal y el manejo decisivo del sitio de acoplamiento o docking site.",
                    "Pasemos a la evolución digital de Ilizarov: los fijadores hexápodos asistidos por software capaces de corregir seis grados de libertad a la vez.",
                    "Revisemos cómo clasifica Paley los problemas, obstáculos y complicaciones, desde las infecciones de pines hasta el temido equino de tobillo.",
                    "Cerramos con las reglas de oro de la dinamización y el criterio de las tres de cuatro corticales antes de retirar el fijador.",
                ],
                "cierre": "Recuerda los números que gobiernan el método de Ilizarov: osteotomía de baja energía sin sierra eléctrica, latencia de 5 a 7 días, un milímetro diario dividido en cuatro tomas de 0.25 mm, injerto oportuno en el docking site y retiro solo tras 3 de 4 corticales y dinamización. Resuelve el caso clínico ahora.",
            },
            "guias": [
                {"t": "Ilizarov GA — The Tension-Stress Effect on the Genesis and Growth of Tissues (CORR 1989)", "u": "https://pubmed.ncbi.nlm.nih.gov/2910611/"},
                {"t": "Paley D — Problems, Obstacles, and Complications of Limb Lengthening by the Ilizarov Technique (CORR 1990)", "u": "https://pubmed.ncbi.nlm.nih.gov/2403498/"},
                {"t": "Rozbruch SR et al. — Repair of Tibial Nonunions and Bone Defects with the Taylor Spatial Frame (J Orthop Trauma 2008)", "u": "https://pubmed.ncbi.nlm.nih.gov/18349775/"},
                {"t": "AO Surgery Reference — External Fixation and Bone Transport Principles", "u": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/tibial-shaft"},
            ],
            "tarjetas": [
                card("¿Qué establece la Ley de Tensión-Estrés de Ilizarov?", "La tracción lenta, rítmica y mecánicamente estable sobre tejido vivo vascularizado estimula la osteogénesis intramembranosa y el crecimiento simultáneo de vasos, nervios, músculo y piel."),
                card("¿Cuál es la técnica correcta para ejecutar la corticotomía de alargamiento y qué instrumento está PROHIBIDO?", "Osteotomía metafisaria percutánea de baja energía con perforaciones enfriadas + osteotomo o sierra de Gigli; está PROHIBIDA la sierra oscilante eléctrica por necrosis térmica."),
                card("¿Cuáles son los valores estándar de latencia, ritmo y frecuencia de distracción en el método de Ilizarov?", "Latencia: 5–7 días (7–10 d en adulto); Ritmo: 1.0 mm/día dividido en 4 pasos de 0.25 mm cada 6 horas."),
                card("¿Qué ángulo de cruce ideal deben formar dos agujas transfixiantes en un mismo anillo circular?", "Entre 60° y 90° (cruces <30°–45° pierden estabilidad perpendicular, requiriendo olivas opuestas o pines de Schanz)."),
                card("¿Qué diferencia a un transporte óseo bifocal de un transporte trifocal?", "Bifocal: una corticotomía que avanza 1 mm/día; Trifocal: dos corticotomías simultáneas que avanzan combinadas a ~2 mm/día, acortando a casi la mitad el tiempo en defectos gigantes (>8–10 cm)."),
                card("¿Qué es el 'docking site' (sitio de acoplamiento) en el transporte óseo y qué suele requerir?", "El punto donde contacta el segmento transportado con el hueso receptor; suele requerir refrescamiento del tejido fibroso interpuesto, recanalización y autoinjerto esponjoso para asegurar unión."),
                card("¿Qué ventaja geométrica ofrecen los fijadores hexápodos (TSF) sobre el montaje clásico de Ilizarov?", "Sus 6 puntales telescópicos (plataforma Stewart-Gough) corrigen simultáneamente los 6 grados de libertad mediante prescripción diaria por software sin desarmar bisagras."),
                card("¿Cómo clasifica Paley los eventos adversos durante el alargamiento óseo?", "Problemas (resueltos sin cirugía), Obstáculos (requieren cirugía adicional pero sin secuela final) y Complicaciones verdaderas (secuela que persiste al finalizar)."),
                card("¿Qué conducta corresponde ante una infección de pin menor (Checketts 1–3) vs mayor con aflojamiento/osteólisis (Checketts >=4)?", "Menor (1–3): curación local + antibiótico oral corto contra S. aureus; Mayor (>=4): retiro inmediato del pin aflojado, desbridamiento y recolocación."),
                card("¿Cuál es la conducta ante un regenerado óseo hipotrófico ('en reloj de arena') observado en radiografías durante la distracción?", "Reducir el ritmo a 0.5–0.75 mm/día, pausar brevemente o aplicar ciclos de compresión-distracción en acordeón (y verificar suspensión absoluta de tabaco)."),
                card("¿Cuál es el criterio radiográfico mínimo seguro para dinamizar y retirar un fijador circular tras alargamiento?", "Corticalización continua en al menos 3 de las 4 corticales en proyecciones AP y lateral, seguida de prueba de dinamización de 2–4 semanas con carga sin dolor."),
                card("¿Cuál es la relación habitual entre el tiempo de consolidación y el tiempo de distracción en un adulto?", "Aproximadamente 2:1 (la consolidación tarda el doble que la distracción; ~1.5 a 2 meses totales de fijador por cada centímetro ganado)."),
            ],
            "preguntas": [
                preg("Un paciente de 35 años queda con un defecto tibial diafisario de 8 cm tras desbridamiento de osteomielitis y se programa para transporte óseo bifocal con fijador circular. ¿Cómo debe ejecutarse la osteotomía metafisaria proximal para maximizar la osteogénesis?", ["Osteotomía percutánea de baja energía mediante perforaciones múltiples con broca enfriada completada con osteotomo (o sierra de Gigli) preservando el periostio", "Corte transversal rápido con sierra oscilante eléctrica a máxima revolución sin irrigación", "Resección de 2 cm adicionales de periostio alrededor del corte", "Fractura cerrada a golpes sin control radiográfico"], 0, "La corticotomía de baja energía evita la necrosis térmica y preserva el aporte vascular perióstico necesario para el regenerado."),
                preg("Tras una corticotomía metafisaria tibial en un adulto de 38 años, ¿cuál es el esquema estándar de latencia y distracción inicial?", ["Latencia de 7 días seguida de distracción de 1 mm/día dividida en 4 incrementos de 0.25 mm cada 6 horas", "Iniciar distracción el mismo día a 4 mm/día en un solo giro", "Esperar 6 semanas de latencia antes de empezar a distraer", "Distraer 0.1 mm una vez por semana"], 0, "Una latencia de 5–10 días organiza el callo inicial y 1 mm/día en 4 pasos de 0.25 mm optimiza la osificación intramembranosa."),
                preg("Al mes 3 de un transporte óseo tibial de 8 cm, el extremo del segmento transportado hace contacto con la tibia distal en el 'docking site', pero el borde se ve redondeado y esclerosado. ¿Cuál es la intervención programada habitual para garantizar consolidación rápida?", ["Abordaje pequeño en el docking site para resecar tejido fibroso interpuesto, abrir el canal medular hasta hueso sangrante, colocar autoinjerto esponjoso y comprimir", "Retirar el fijador externo ese mismo día", "Continuar distrayendo otros 5 cm", "Inyectar antibiótico intraarticular sin refrescar el hueso"], 0, "Refrescar el tejido fibroso y aportar autoinjerto en el docking site evita pseudoartrosis prolongada y acorta meses el tiempo de fijador."),
                preg("Durante un alargamiento tibial de 6 cm con fijador circular, el paciente desarrolla limitación progresiva de la dorsiflexión del tobillo (equino de 15°) a los 45 días. ¿Qué medida oportuna previene una contractura fija severa?", ["Fisioterapia diaria intensiva de estiramiento, acoplar una férula antiequino o anillo temporal al pie y reducir/pausar temporalmente la distracción", "Aumentar la distracción a 2 mm/día para vencer el músculo", "Permitir que el tobillo quede en equino hasta el año siguiente", "Seccionar inmediatamente el nervio tibial posterior"], 0, "El gastrocnemio-sóleo resiste la distracción tibial; el control temprano con estiramiento, soporte plantar y pausa de distracción evita el equino fijo."),
                preg("En un paciente con fijador circular, un tornillo de Schanz tibial presenta secreción purulenta persistente, dolor al apoyar y un halo radiolúcido de 3 mm alrededor del tornillo en la radiografía (Checketts grado 4). ¿Cuál es la conducta correcta?", ["Retirar el tornillo aflojado, desbridar/curetaje del trayecto óseo, antibiótico dirigido y colocar un nuevo pin en hueso sano si el anillo requiere estabilidad", "Mantener el tornillo aflojado y aplicar solo crema antiséptica", "Retirar todo el fijador externo inmediatamente aunque el regenerado esté blando", "Apretar aún más el tornillo aflojado con llave"], 0, "Un pin mecánicamente aflojado con osteólisis ya no estabiliza y perpetúa la osteomielitis del trayecto; debe retirarse y desbridarse."),
                preg("¿Qué ventaja práctica ofrece un fijador hexápodo computarizado (ej. Taylor Spatial Frame) frente a un montaje clásico de Ilizarov en una deformidad tibial con varo, procurvatum, rotación interna y acortamiento simultáneos?", ["Corrige simultáneamente los 6 grados de libertad mediante giros diarios en 6 puntales calculados por software sin tener que desarmar bisagras mecánicas", "No requiere radiografías de control durante la corrección", "Elimina por completo las infecciones de pines", "No necesita realizar corticotomía"], 0, "Los 6 puntales telescópicos permiten correcciones hexadimensionales simultáneas y ajustes residuales precisos sin regresar a quirófano."),
                preg("¿Qué hallazgo radiográfico y clínico confirma que ya es seguro retirar un fijador circular al final de la fase de consolidación?", ["Corticalización sólida en al menos 3 de las 4 corticales en AP y lateral + prueba de dinamización sin dolor ni colapso angular al cargar", "Haber cumplido exactamente 90 días sin necesidad de radiografías", "Desaparición completa del dolor en los pines", "Presencia de regenerado en reloj de arena con 1 cortical visible"], 0, "La regla de 3 de 4 corticales más dinamización previene las fracturas y plastias angulares del regenerado tras el retiro."),
                preg("Según la clasificación de dificultades de alargamiento de Paley, ¿cómo se categoriza la necesidad de realizar una cirugía programada de autoinjerto en el 'docking site' que logra consolidación completa sin secuelas finales?", ["Obstáculo", "Problema", "Complicación verdadera", "Evento centinela"], 0, "Problema = resuelto sin cirugía; Obstáculo = resuelto con cirugía adicional sin secuela final; Complicación verdadera = secuela que persiste al finalizar."),
            ],
            "caso": {
                "titulo": "Transporte óseo bifocal de tibia con regenerado hipotrófico y acoplamiento",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Tratas a un hombre de 36 años que tras desbridamiento radical de una fractura abierta de tibia infectada quedó con un defecto diafisario limpio de 7.5 cm y cobertura blanda sana. Colocas un fijador circular de Ilizarov y realizas una corticotomía metafisaria proximal de baja energía. Al día 30 de distracción (a 1 mm/día), el paciente confiesa que volvió a fumar 10 cigarros al día y en la radiografía el regenerado óseo se ve muy delgado y pálido en forma de 'reloj de arena'. ¿Cuál es tu intervención inmediata?",
                        "opciones": [
                            {"t": "Exigir suspensión estricta del tabaco, optimizar vitamina D/nutrición, pausar la distracción 5–7 días (o aplicar ciclo en acordeón de compresión-distracción) y reanudar a ritmo más lento de 0.5–0.75 mm/día", "ok": True, "ir": "n2", "fb": "Manejo experto del regenerado hipotrófico: el tabaco y un ritmo excesivo para la biología local adelgazan el callo; suspender nicotina + acordeón/ritmo lento rescatan la osteogénesis."},
                            {"t": "Acelerar la distracción a 2 mm/día para llegar antes al docking site", "ok": False, "ir": "n1", "fb": "Error grave: acelerar un regenerado hipotrófico rompe los puentes vasculares y genera un defecto fibroso sin hueso (no unión del regenerado)."},
                            {"t": "Retirar el fijador circular hoy mismo y poner un yeso bota", "ok": False, "ir": "n1", "fb": "Catastrófico: colapsaría el defecto de 7.5 cm con pérdida severa de longitud y alineación."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras abandonar el tabaco y ajustar el ritmo, el regenerado madura robustamente y al cuarto mes el segmento transportado llega al contacto con la tibia distal ('docking site'). Para evitar meses innecesarios de retraso de unión en ese extremo distal, ¿qué paso quirúrgico planificas?",
                        "opciones": [
                            {"t": "Realizar procedimiento de docking site: abrir un pequeño abordaje, resecar el capuchón fibroso interpuesto, refrescar/perforar ambos extremos hasta hueso sangrante, colocar autoinjerto esponjoso de cresta ilíaca y comprimir en el fijador", "ok": True, "ir": "fin", "fb": "Estándar de oro en transporte óseo: el refrescamiento + autoinjerto + compresión logra tasas de consolidación del docking site >95 %."},
                            {"t": "Retirar el fijador de inmediato porque los huesos ya se tocaron en la radiografía", "ok": False, "ir": "n2", "fb": "El simple contacto radiográfico aún no es consolidación ni en el docking site ni en el regenerado proximal."},
                            {"t": "Seguir girando los tornillos en distracción 3 cm más allá del contacto", "ok": False, "ir": "n2", "fb": "Provocaría desviación angular severa o rotura de las agujas transfixiantes."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras el autoinjerto en el docking site y 4 meses de consolidación, la radiografía y TC confirman corticalización en 4 de 4 corticales del regenerado y puente sólido distal. Dinamizas 3 semanas sin dolor y retiras el fijador salvando la extremidad con longitud simétrica.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Manejo de secuelas graves de trauma y pseudoartrosis infectadas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rec-masquelet-pseudoartrosis",
            "titulo": "Manejo de secuelas graves de trauma y pseudoartrosis infectadas",
            "anio": "R4",
            "bloque": 2,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Técnica de Masquelet avanzada, peroné vascularizado libre y criterios de salvamento vs amputación",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 41 años con pseudoartrosis infectada de tibia (Cierny-Mader IVA) tras dos enclavados fallidos queda después del desbridamiento radical con un defecto óseo segmentario de 9 cm. Decides reconstruirlo mediante la técnica de membrana inducida de Masquelet en dos etapas: ¿qué propiedades biológicas tiene la membrana inducida por el PMMA, cuál es la ventana óptima entre la etapa 1 y la etapa 2 y cómo obtienes suficiente autoinjerto esponjoso sin morbilidad excesiva?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Las secuelas graves de trauma de alta energía —osteomielitis crónica difusa, pseudoartrosis infectadas con defectos segmentarios críticos (>5–6 cm) y extremidades gravemente mutiladas— exigen el dominio integral de la reconstrucción ortoplástica moderna. El residente de cuarto año debe dominar la técnica biológica de membrana inducida de Masquelet, las indicaciones precisas del autoinjerto libre de peroné vascularizado y la evidencia del estudio LEAP para tomar junto con el paciente la decisión trascendental entre salvamento complejo y amputación funcional temprana.",
                "secciones": [
                    {
                        "h": "1. Estrategia integral en pseudoartrosis infectada: desbridamiento radical y Cierny-Mader",
                        "rotulos": ["Concepto oncológico", "Signo de la páprika", "Concepto del diamante"],
                        "puntos": [
                            "La causa número uno de fracaso repetido en pseudoartrosis infectadas y osteomielitis crónica (clasificación anatómica Cierny-Mader I medular, II superficial, III localizada, IV difusa/inestable; huésped A sano, B comprometido local/sistémico, C cuyo tratamiento es peor que la enfermedad) es el DESBRIDAMIENTO TÍMIDO ('dejar un poquito de hueso muerto para no hacer el defecto más grande').",
                            "Principio quirúrgico fundamental: abordar la infección ósea con mentalidad ONCOLÓGICA, resecando todo el hueso necrótico avascular (secuestros), tejido de granulación infectado e implantes colonizados hasta observar sangrado cortical puntiforme rojo vivo ('signo de la páprika' o paprika sign) con torniquete desinflado.",
                            "La toma microbiológica rigurosa durante el desbridamiento sigue el protocolo de 5 muestras profundas independientes (con pinzas limpias distintas para cada muestra, evitando hisopados superficiales que solo recogen flora cutánea contaminante) para cultivo aerobio, anaerobio, micobacterias/hongos e histopatología, guiando posteriormente 6 semanas de terapia antimicrobiana dirigida (oral o IV según ensayo OVIVA).",
                            "El 'Concepto del Diamante' de Giannoudis recuerda que para consolidar cualquier defecto óseo complejo se requieren cinco factores simultáneos: células osteogénicas, andamiaje osteoconductor, factores de crecimiento osteoinductores, ambiente mecánico estable y VASCULARIZACIÓN adecuada (cobertura de partes blandas sana).",
                            "En presencia de defecto cutáneo sobre la tibia tras el desbridamiento, la cobertura vascularizada (colgajo de gastrocnemio, sóleo o colgajo libre ALT/gracilis) debe completarse en la misma primera etapa o en pocos días, convirtiendo el entorno en un lecho bien perfundido para la segunda etapa.",
                        ],
                        "figura": fig_png(
                            "infec-nb3-osteomielitis.png",
                            "Técnica de membrana inducida de Masquelet en dos etapas: espaciador de cemento PMMA rodeado por pseudomembrana vascularizada y posterior relleno con autoinjerto esponjoso.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Técnica de Masquelet avanzada (membrana inducida): biología y ejecución en dos etapas",
                        "rotulos": ["Etapa 1: PMMA + fijación", "Ventana 6–8 semanas", "Etapa 2: injerto RIA"],
                        "puntos": [
                            "Descrita por Alain Masquelet, la técnica de la membrana inducida reconstruye defectos segmentarios desde 4 cm hasta >15–20 cm en DOS ETAPAS sin necesidad de microcirugía ósea ni de largos meses en fijador circular.",
                            "ETAPA 1: Tras desbridamiento radical y estabilización mecánica (fijador externo temporal, placa o clavo recubierto de cemento antibiótico), se rellena el defecto óseo con un espaciador cilíndrico de cemento acrílico (PMMA, opcionalmente con antibiótico termoestable si hubo infección —nota: algunos estudios sugieren que dosis moderadas permiten excelente membrana—) que debe SOLAPAR 1–2 cm los extremos corticales del hueso huésped (para que la futura membrana abrace los bordes y evite pseudoartrosis de la unión), irrigando abundantemente con solución fría durante la polimerización exotérmica para no quemar tejidos blandos ni nervios.",
                            "Biología de la membrana inducida: el PMMA induce una reacción a cuerpo extraño que forma una pseudocápsula sinovial altamente vascularizada rica en factores angiogénicos y osteoinductivos (VEGF, TGF-beta 1, BMP-2) y células madre mesenquimales, cuyo pico de actividad biológica y grosor manejable ocurre entre las 4 y 8 SEMANAS (ventana óptima estándar: 6 a 8 semanas, una vez confirmada normalización de PCR/VSG y herida completamente sana).",
                            "ETAPA 2 (6–8 semanas después): se incide cuidadosamente la membrana de forma longitudinal, se fragmenta y extrae el cemento PMMA SIN desgarrar la membrana, se recanalizan los canales medulares proximal y distal hasta obtener sangrado, se cambia a fijación definitiva estable (clavo intramedular o placa bloqueada de puente), se rellena toda la cavidad sin comprimir excesivamente (evitando asfixiar la vascularización) con abundante AUTOINJERTO ESPONJOSO y se cierra herméticamente la membrana sobre el injerto (la membrana evita la reabsorción masiva del injerto esponjoso que ocurría históricamente en defectos >5 cm).",
                            "Fuente moderna ideal de autoinjerto para defectos grandes (>50–80 mL): el sistema RIA (Reamer-Irrigator-Aspirator) del canal medular femoral contralateral o ipsilateral cosecha de 40 a 80 mL de autoinjerto rico en células osteoprogenitoras con menor dolor crónico que la cresta ilíaca (aunque vigilar riesgo de sangrado intraoperatorio importante y fractura femoral iatrogénica por adelgazamiento cortical!). Si hace falta volumen extra, puede expandirse con aloinjerto/sustituto osteoconductor SIN superar el 25–30 % del volumen total.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-masquelet-salvamento.svg",
                            "Protocolo detallado de Masquelet en dos etapas, peroné vascularizado libre y criterios basados en el estudio LEAP.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Colgajos libres óseos: autoinjerto de peroné vascularizado y comparación de técnicas",
                        "rotulos": ["Arteria peronea", "Hipertrofia biológica", "Masquelet vs Ilizarov vs Peroné"],
                        "puntos": [
                            "El autoinjerto libre de PERONÉ VASCULARIZADO (basado en la arteria y venas peroneas, hasta 22–26 cm de hueso cortical recto y resistente, pudiendo incluir una isla cutánea osteocutánea para monitorización vascular y cobertura) es una herramienta incomparable en defectos segmentarios >6–8 cm ubicados en lechos mal vascularizados (hueso irradiado, osteonecrosis severa, fracaso previo de Masquelet o resección oncológica).",
                            "A diferencia de un aloinjerto o injerto convencional (que sana por sustitución progresiva lenta llamada 'creeping substitution' y se debilita con el tiempo), el peroné vascularizado lleva sus osteocitos vivos y consolida por cicatrización primaria de fractura en los extremos (3–5 meses), experimentando además HIPERTROFIA CORTICAL progresiva en respuesta a la carga mecánica (ley de Wolff) hasta alcanzar el grosor de una tibia o fémur en 1–2 años.",
                            "Reglas anatómicas obligatorias al cosechar el peroné donante: dejar SIEMPRE al menos 6–8 cm de peroné DISTAL intacto para preservar la estabilidad de la sindesmosis y mortaja del tobillo (en niños con fisis abierta hacer además sinostosis tibiofibular distal de Langenskiöld para evitar tobillo en valgo) y al menos 6 cm PROXIMALES para proteger el nervio peroneo común y el LCL.",
                            "Comparación práctica entre las tres grandes técnicas de reconstrucción de defectos masivos (>6 cm): 1) Transporte óseo (Ilizarov): no requiere autoinjerto masivo ni microcirugía y corrige longitud/deformidad a la vez, pero implica meses largos con fijador externo; 2) Masquelet: evita fijador externo prolongado y es excelente en defectos metafisarios y diafisarios (tiempo de consolidación relativamente independiente de la longitud), pero exige 2 cirugías y gran volumen de autoinjerto (RIA/cresta); y 3) Peroné vascularizado libre: 1 sola etapa biológica insuperable en lechos irradiados o extremidad superior (húmero/antebrazo), pero requiere equipo microquirúrgico y protección prolongada contra fractura por estrés hasta la hipertrofia.",
                            "En defectos del miembro superior (húmero, radio o cúbito >6 cm), el peroné vascularizado (o peroné proximal epifisario en niños) suele ser superior al transporte óseo y ofrece excelente recuperación funcional.",
                        ],
                        "figura": fig_png(
                            "infec-nb3-osteomielitis.png",
                            "Principios biológicos de regeneración de defectos críticos: vascularización de la membrana y estabilidad mecánica.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Salvamento de extremidad vs amputación primaria: evidencia del estudio LEAP",
                        "rotulos": ["Estudio LEAP (NEJM)", "Baja especificidad del MESS", "Sensibilidad plantar"],
                        "puntos": [
                            "Ante una extremidad inferior gravemente mutilada (Gustilo IIIC con lesión vascular, aplastamiento masivo o defecto óseo-tisular extremo), decidir entre salvamento complejo o amputación primaria es una de las decisiones más difíciles de la traumatología.",
                            "El estudio multicéntrico prospectivo LEAP (Lower Extremity Assessment Project, Bosse et al., NEJM 2002 y seguimiento a 7 años) arrojó cuatro conclusiones que derrumbaron dogmas históricos: 1) Los puntajes predictivos clásicos (MESS >=7, LSI, PSI, NISSSA) mostraron buena especificidad pero MUY BAJA SENSIBILIDAD para predecir amputación, por lo que NINGÚN puntaje aislado debe dictar una amputación automáticamente; 2) La ausencia inicial de sensibilidad plantar en urgencias NO predice necesariamente insensibilidad permanente (más de la mitad de los pacientes salvados recuperaron sensibilidad plantar protectora porque era neuropraxia/isquemia transitoria, NO sección del nervio tibial).",
                            "3) A 2 y 7 años, las puntuaciones funcionales globales (Sickness Impact Profile) y el retorno al trabajo (~50–55 %) fueron PRÁCTICAMENTE IDÉNTICOS entre los pacientes sometidos a salvamento y los sometidos a amputación transtibial; sin embargo, el grupo de salvamento presentó tasas mucho mayores de rehospitalización, osteomielitis crónica, pseudoartrosis y múltiples cirugías secundarias.",
                            "4) El mayor predictor de recuperación funcional a largo plazo en ambos grupos NO fue la técnica quirúrgica sino factores del paciente: nivel socioeconómico/educativo, red de apoyo, ausencia de tabaquismo, autoeficacia psicológica y ausencia de litigio.",
                            "Hoy las únicas indicaciones absolutas de amputación primaria inmediata son: paciente inestable hemodinámicamente en riesgo vital ('life over limb'), isquemia caliente prolongada (>6–8 h) con necrosis muscular masiva e irreversible o aplastamiento completo de la extremidad con destrucción anatómica del nervio tibial + pérdida irreparable de cobertura y hueso.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-masquelet-salvamento.svg",
                            "Hallazgos clave del estudio LEAP y factores decisorios reales entre salvamento de extremidad y amputación.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Manejo de pseudoartrosis atróficas, oligotróficas e hipertróficas refractarias",
                        "rotulos": ["Hipertrófica -> estabilidad", "Atrófica -> biología + estabilidad", "Clavo recubierto ATB"],
                        "puntos": [
                            "Recordatorio operativo clave de R4 en pseudoartrosis no infectadas: la pseudoartrosis HIPERTRÓFICA ('pata de elefante' con abundante callo vascularizado) tiene buena biología pero falla mecánica por micromovimiento excesivo -> se cura mejorando la estabilidad mecánica (clavo fresado más grueso, placa compresiva o compresión con fijador) sin necesidad siquiera de abrir el foco ni injertar; en cambio, la pseudoartrosis ATRÓFICA (extremos afilados avasculares sin callo) requiere corregir tanto la biología (desbridamiento, decorticación de Judet, autoinjerto) como la estabilidad.",
                            "Regla de oro diagnóstica ante TODA pseudoartrosis recalcitrante: descartar infección indolente oculta (VSG, PCR, cultivos profundos intraoperatorios) y causas metabólicas/endocrinas tratables (deficiencia de vitamina D —presente en >60 % de no uniones—, hipotiroidismo, diabetes descontrolada, hipocalcemia y tabaquismo).",
                            "En el manejo en dos etapas de pseudoartrosis infectadas de diáfisis femoral o tibial con defecto moderado, el CLAVO INTRAMEDULAR RECUBIERTO DE CEMENTO CON ANTIBIÓTICO (fabricado artesanalmente en quirófano usando una varilla/clavo delgado dentro de un tubo torácico como molde relleno de PMMA con vancomicina + tobramicina) proporciona simultáneamente estabilidad intramedular cómoda para el paciente y liberación masiva de antibiótico a lo largo de todo el canal endomedular.",
                            "Cuando se emplea la técnica de Masquelet en la etapa 2, el tiempo promedio de consolidación suficiente para carga total libre oscila entre 4 y 8 meses; la falla de la etapa 2 se debe casi siempre a persistencia de infección subclínica (por desbridamiento insuficiente en etapa 1) o fijación mecánicamente inestable.",
                            "La osteotomía o resección parcial del peroné intacto sigue siendo un gesto sencillo pero indispensable en pseudoartrosis tibiales cuando el peroné consolidado actúa como puntal rígido impidiendo la compresión axial en la tibia.",
                        ],
                        "figura": fig_png(
                            "infec-nb3-osteomielitis.png",
                            "Combinación de estabilidad axial rígida y regeneración biológica guiada para curar pseudoartrosis infectadas.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Prevención de complicaciones del sistema RIA y rehabilitación reconstructiva",
                        "rotulos": ["Seguridad del sistema RIA", "Complicaciones donante peroné", "Acompañamiento integral"],
                        "puntos": [
                            "Aunque el sistema RIA (Reamer-Irrigator-Aspirator) es el estándar moderno para cosechar grandes volúmenes de autoinjerto en Masquelet, conlleva dos complicaciones graves que el R4 debe prevenir: 1) Pérdida sanguínea rápida oculta en el frasco de succión (hasta 500–1,000 mL -> medir hemoglobina, usar TXA y no prolongar innecesariamente la aspiración); y 2) Fractura diafisaria o subtrocanterica iatrogénica del fémur donante (se previene eligiendo una cabeza fresadora máximo 1.5–2 mm mayor que el diámetro del istmo medido en TC/Rx calibrada y entrando excéntricamente bien alineado en el trocánter mayor/fosa piriforme).",
                            "En el sitio donante de un peroné vascularizado libre, la complicación más común es la debilidad o contractura en flexión del flexor largo del hallux (FHL) y dolor/inestabilidad del tobillo si se viola el límite distal de 6–8 cm.",
                            "La monitorización posoperatoria de un colgajo osteocutáneo de peroné libre se facilita gracias a la isla cutánea monitora (llenado capilar, color y Doppler horario las primeras 48–72 horas); cuando el colgajo es puramente óseo se utiliza un Doppler implantable sobre la anastomosis venosa.",
                            "En todos los pacientes en programas de salvamento prolongado (Masquelet, transporte óseo o colgajos libres), el tamizaje temprano de depresión, ansiedad, dolor neuropático y consumo de opioides mejora sustancialmente la adherencia y el resultado funcional final.",
                            "El éxito real en la reconstrucción de secuelas graves no se mide solo por la radiografía consolidada, sino por la ausencia de drenaje infeccioso, dolor controlado y reintegración laboral y familiar.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-masquelet-salvamento.svg",
                            "Seguridad en la cosecha de injerto RIA, protección del sitio donante y seguimiento multidisciplinario.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Técnica reconstructiva", "Defecto óptimo", "Ventaja principal", "Limitación / riesgo clave"],
                    "filas": [
                        ["Masquelet (2 etapas)", "4–15+ cm (metaf. o diaf.)", "Sin fijador largo ni microcirugía; 6–8 sem", "Requiere gran autoinjerto (RIA) y 2 cirugías"],
                        ["Transporte óseo Ilizarov", "4–15+ cm (tibia/fémur)", "No requiere autoinjerto masivo; corrige eje", "Meses con fijador externo; pines y docking"],
                        ["Peroné vascularizado", ">6–8 cm, irradiado o MS", "Hueso vivo en 1 etapa; hipertrofia biológica", "Exige microcirugía; riesgo fractura inicial"],
                        ["Amputación primaria", "Isquemia >6–8 h / riesgo vital", "Menor # de cirugías; prótesis rápida", "Decisión irreversible (no decidir solo por MESS)"],
                    ],
                },
                "banderas_rojas": [
                    "Tomar una decisión de amputación primaria únicamente porque el puntaje MESS es >=7 o porque falta sensibilidad plantar en urgencias: el estudio LEAP demostró baja sensibilidad del MESS y >50 % de recuperación de sensibilidad plantar.",
                    "Realizar un desbridamiento tímido dejando hueso cortical avascular (sin 'signo de la páprika') antes de poner el cemento de Masquelet: garantiza recidiva séptica en la etapa 2.",
                    "Utilizar una fresa RIA sobredimensionada (>2 mm sobre el diámetro del istmo femoral) o no vigilar el volumen aspirado: riesgo de fractura femoral iatrogénica y hemorragia oculta.",
                    "Cosechar un peroné vascularizado dejando menos de 6–8 cm de peroné distal remanente: desestabiliza la sindesmosis y produce deformidad en valgo del tobillo.",
                ],
                "perlas": [
                    "En Masquelet, el cemento PMMA debe solapar 1–2 cm los bordes del hueso sano y la etapa 2 se ejecuta a las 6–8 semanas (pico de VEGF, BMP-2 y vascularización de la membrana).",
                    "La membrana inducida de Masquelet evita la reabsorción del injerto esponjoso; el autoinjerto RIA puede expandirse con sustituto/aloinjerto SIN superar 25–30 % del volumen total.",
                    "Hallazgo clave del estudio LEAP: a 2–7 años salvamento y amputación tienen función global similar, pero el salvamento exige muchas más reoperaciones.",
                    "Al cosechar peroné vascularizado deja siempre >=6–8 cm distales (tobillo) y >=6 cm proximales (nervio peroneo común).",
                    "En toda pseudoartrosis recalcitrante descarta primero infección oculta (5 cultivos profundos) y deficiencia de vitamina D o tabaquismo.",
                ],
            },
            "guion": {
                "entrada": "Cuando una fractura expuesta se infecta y deja ocho o diez centímetros de hueso perdido, el residente de cuarto año enfrenta el verdadero arte de la reconstrucción ortoplástica. Hoy vas a dominar el desbridamiento oncológico de la osteomielitis, los secretos biológicos de la técnica de Masquelet en dos etapas, el autoinjerto de peroné vascularizado y las lecciones definitivas del estudio LEAP sobre salvamento frente a amputación.",
                "puentes": [
                    "Empecemos por la base innegociable: desbridamiento radical hasta el signo de la páprika, toma correcta de cinco cultivos profundos y el concepto del diamante.",
                    "Entremos al protocolo paso a paso de la membrana inducida de Masquelet: qué hace el cemento en seis a ocho semanas y cómo cosechar injerto masivo con RIA.",
                    "Comparemos ahora el peroné vascularizado libre frente a Masquelet y al transporte óseo para saber qué herramienta brilla en cada defecto.",
                    "Analicemos la evidencia del histórico estudio LEAP para derrumbar mitos sobre el puntaje MESS y la sensibilidad plantar en extremidades mutiladas.",
                    "Revisemos cómo rescatar pseudoartrosis refractarias usando clavos recubiertos de cemento antibiótico y corrigiendo factores metabólicos ocultos.",
                    "Cerramos con las precauciones técnicas del sistema RIA y el acompañamiento integral del paciente en reconstrucciones prolongadas.",
                ],
                "cierre": "Llévate cuatro principios de oro: desbrida sin miedo hasta hueso sangrante, respeta la ventana de 6 a 8 semanas en Masquelet sin dañar la membrana, deja al menos 6 a 8 centímetros distales al tomar peroné y decide salvamento frente a amputación con el paciente y la biología real, nunca con un puntaje aislado. Resuelve el caso clínico.",
            },
            "guias": [
                {"t": "Masquelet AC, Begue T — The Concept of Induced Membrane for Reconstruction of Long Bone Defects (Orthop Clin North Am 2010)", "u": "https://pubmed.ncbi.nlm.nih.gov/19931050/"},
                {"t": "Bosse MJ et al. — An Analysis of Outcomes of Reconstruction or Amputation After Leg-Threatening Injuries (LEAP Study, NEJM 2002)", "u": "https://pubmed.ncbi.nlm.nih.gov/12477942/"},
                {"t": "Giannoudis PV, Einhorn TA, Marsh D — Fracture Healing: The Diamond Concept (Injury 2007)", "u": "https://pubmed.ncbi.nlm.nih.gov/17826776/"},
                {"t": "Cierny G, Mader JT, Penninck JJ — A Clinical Staging System for Adult Osteomyelitis (CORR 2003)", "u": "https://pubmed.ncbi.nlm.nih.gov/12966271/"},
            ],
            "tarjetas": [
                card("¿Qué es el 'signo de la páprika' (paprika sign) durante el desbridamiento de una osteomielitis crónica?", "Sangrado cortical puntiforme rojo vivo (con torniquete desinflado) que confirma haber alcanzado hueso viable vascularizado tras resecar todo el hueso necrótico."),
                card("¿Cuál es la función biológica de la pseudomembrana inducida por el cemento PMMA en la técnica de Masquelet?", "Crea una cámara altamente vascularizada rica en VEGF, TGF-beta y BMP-2 que nutre e impide la reabsorción del autoinjerto esponjoso masivo."),
                card("¿Cuál es la ventana temporal óptima entre la Etapa 1 y la Etapa 2 de la técnica de Masquelet?", "Entre 6 y 8 semanas (pico de actividad biológica y grosor manipulable de la membrana, confirmando erradicación clínica/PCR de infección)."),
                card("¿Cómo debe moldearse el espaciador de PMMA respecto a los extremos óseos en la Etapa 1 de Masquelet?", "Debe llenar el defecto y SOLAPAR 1–2 cm los extremos corticales del hueso huésped para que la membrana abrace la interfaz y prevenga pseudoartrosis en las uniones."),
                card("¿Qué porcentaje máximo de sustituto/aloinjerto óseo puede añadirse al autoinjerto esponjoso (RIA/cresta) en la Etapa 2 de Masquelet?", "Máximo 25–30 % del volumen total (la base mayoritaria >=70–75 % debe ser autoinjerto esponjoso osteogénico)."),
                card("¿Cuáles son las dos complicaciones graves a vigilar al cosechar autoinjerto femoral con el sistema RIA?", "Hemorragia oculta significativa (500–1,000 mL en el aspirador) y fractura femoral iatrogénica por usar fresa >1.5–2 mm sobre el diámetro del istmo."),
                card("¿Cuántos centímetros de peroné DISTAL deben preservarse intactos al cosechar un autoinjerto de peroné vascularizado?", "Al menos 6 a 8 cm distales para preservar la estabilidad de la sindesmosis y evitar deformidad en valgo del tobillo."),
                card("¿En qué escenarios destaca el peroné vascularizado libre sobre Masquelet y el transporte óseo?", "En defectos >6–8 cm en lechos irradiados o mal vascularizados, fallas previas de Masquelet y defectos grandes de extremidad superior (húmero/antebrazo)."),
                card("¿Qué demostraron los resultados a 2 y 7 años del estudio LEAP comparando salvamento de extremidad vs amputación?", "Resultados funcionales globales y retorno laboral similares (~50–55 %), pero el salvamento presentó tasas mucho mayores de reoperaciones y complicaciones."),
                card("¿Por qué el estudio LEAP desaconseja amputar basándose únicamente en un MESS >=7 o en ausencia inicial de sensibilidad plantar?", "Porque los puntajes aislados tienen baja sensibilidad predictiva y >50 % de los pies insensibles al ingreso recuperaron sensibilidad protectora tras el salvamento."),
                card("¿Qué diferencia terapéutica clave existe entre una pseudoartrosis hipertrófica y una atrófica no infectadas?", "Hipertrófica: buena biología, falta estabilidad mecánica (basta fijación más estable); Atrófica: falla biológica y mecánica (exige decorticación + injerto + estabilidad)."),
                card("¿Cuál es la utilidad del clavo intramedular recubierto de cemento con antibióticos en una pseudoartrosis infectada?", "Proporciona estabilidad intramedular cómoda para el paciente al tiempo que libera altas concentraciones locales de antibiótico en todo el canal endomedular."),
            ],
            "preguntas": [
                preg("Un paciente de 41 años con pseudoartrosis infectada de tibia queda tras desbridamiento oncológico con un defecto limpio de 9 cm y se elige la técnica de Masquelet. ¿Cuál es la secuencia y ventana correcta entre etapas?", ["Etapa 1: fijación + espaciador de PMMA solapando 1–2 cm los bordes óseos; Etapa 2 a las 6–8 semanas (sin infección): abrir membrana, retirar PMMA, recanalizar canales, llenar con autoinjerto esponjoso (RIA/cresta) y cerrar la membrana", "Etapa 1: colocar injerto esponjoso inmediatamente en el defecto infectado; Etapa 2: poner cemento", "Esperar 18 meses antes de hacer la Etapa 2", "Resecar y desechar completamente la membrana inducida en la Etapa 2 antes de poner el injerto"], 0, "La membrana inducida alcanza su pico biológico a las 6–8 semanas y debe preservarse y cerrarse cuidadosamente alrededor del autoinjerto."),
                preg("Según el estudio multicéntrico LEAP (Bosse et al., NEJM), ¿qué afirmación es VERDADERA respecto a la decisión entre salvamento y amputación en lesiones graves de miembro inferior?", ["A 2 y 7 años los resultados funcionales globales son similares entre salvamento y amputación, aunque el salvamento requiere significativamente más reoperaciones y hospitalizaciones", "Un puntaje MESS >=7 predice amputación con 99 % de sensibilidad y obliga a amputar siempre", "La ausencia inicial de sensibilidad plantar en urgencias confirma daño irreversible del nervio tibial en 100 % de los casos", "La amputación impide siempre regresar a trabajar"], 0, "LEAP demostró paridad funcional a mediano-largo plazo con mayor carga quirúrgica en salvamento, y refutó el uso mecánico del MESS o la insensibilidad inicial aislada."),
                preg("Durante el desbridamiento de una osteomielitis crónica tibial Cierny-Mader IVA, ¿qué hallazgo intraoperatorio indica que has alcanzado el límite de resección ósea adecuado?", ["Sangrado cortical puntiforme rojo vivo ('signo de la páprika') tras desinflar el torniquete", "Hueso marfil blanquecino seco que no sangra", "Tejido grisáceo friable sin sangrado", "Ausencia de dolor en el paciente bajo anestesia"], 0, "El signo de la páprika confirma hueso cortical vivo y vascularizado indispensable para erradicar la infección."),
                preg("Al cosechar autoinjerto esponjoso del fémur contralateral con el sistema RIA (Reamer-Irrigator-Aspirator) para la Etapa 2 de un Masquelet tibial de 10 cm, ¿qué dos medidas de seguridad previenen las complicaciones más graves de la técnica?", ["Elegir una cabeza fresadora máximo 1.5–2 mm mayor que el istmo femoral medido y vigilar de cerca la pérdida sanguínea oculta en el frasco de succión", "Usar la fresa más grande disponible (18 mm) para sacar más hueso cortical", "Mantener aspiración continua durante 40 minutos sin medir hemoglobina", "Entrar perpendicularmente por la diáfisis media del fémur"], 0, "Sobredimensionar la fresa adelgaza la cortical y provoca fractura femoral, y la aspiración continua puede extraer hasta 1 L de sangre silenciosamente."),
                preg("Un paciente de 32 años con sarcoma de Ewing diafisario de húmero recibió radioterapia adyuvante y presenta una pseudoartrosis con defecto de 9 cm sobre hueso irradiado. ¿Qué reconstrucción biológica ofrece la mayor probabilidad de consolidación en un lecho irradiado?", ["Autoinjerto libre de peroné vascularizado (con anastomosis microquirúrgica de la arteria peronea)", "Autoinjerto esponjoso simple no vascularizado", "Aloinjerto liofilizado solo", "Clavo elástico de titanio"], 0, "En un lecho irradiado pobremente vascularizado, el peroné vascularizado aporta hueso vivo con su propia circulación logrando consolidación e hipertrofia."),
                preg("Al tomar un injerto libre de peroné vascularizado de la pierna sana de un adulto, ¿qué longitud mínima de peroné DISTAL debe preservarse intacta para no desestabilizar la mortaja del tobillo?", ["Al menos 6 a 8 cm distales", "Solo 1 cm sobre el maléolo lateral", "Se puede resecar todo el maléolo lateral sin secuelas", "Exactamente 2 cm"], 0, "Preservar 6–8 cm distales protege la sindesmosis tibiofibular distal y la estabilidad en valgo del tobillo."),
                preg("Un hombre de 46 años presenta una pseudoartrosis tibial de 10 meses con aspecto radiográfico en 'pata de elefante' (callo hipertrófico abundante, sin signos clínicos ni de laboratorio de infección) sobre un clavo fino no fresado con tornillos de bloqueo rotos. ¿Cuál es el principio terapéutico clave?", ["Mejorar la estabilidad mecánica (recambio a un clavo intramedular fresado de mayor diámetro bien bloqueado) sin necesidad de abrir ampliamente ni injertar el foco hipertrófico", "Resecar todo el callo hipertrófico y hacer una técnica de Masquelet en 2 tiempos", "Amputación transtibial", "Inmovilización con venda elástica"], 0, "Una pseudoartrosis hipertrófica posee excelente biología; su única falla es inestabilidad mecánica y consolida al otorgar fijación rígida."),
                preg("En una pseudoartrosis tibial atrófica recalcitrante sin signos obvios de infección, ¿qué alteración metabólica tratable se encuentra presente en más del 60 % de los pacientes y debe corregirse sistemáticamente?", ["Deficiencia de vitamina D (junto con valoración de calcio, PTH, tiroides y suspensión de tabaco)", "Hiperuricemia leve", "Elevación aislada de bilirrubina indirecta", "Hipercolesterolemia"], 0, "El tamizaje metabólico-endocrino (vitamina D, TSH, HbA1c, albúmina) identifica factores reversibles presentes en la mayoría de las no uniones recalcitrantes."),
            ],
            "caso": {
                "titulo": "Reconstrucción de defecto tibial infectado de 8 cm con técnica de Masquelet",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 42 años con pseudoartrosis infectada crónica de la diáfisis tibial derecha (Cierny-Mader IVA) tras una fractura abierta Gustilo IIIA hace 14 meses. Tiene fístula anterior, cultivos previos positivos para S. aureus y un fragmento cortical avascular de 6 cm rodeado de pus. En la Etapa 1 retiras el clavo, tomas 5 muestras profundas y realizas desbridamiento radical hasta ver 'signo de la páprika' en ambos extremos, quedando un defecto de 8 cm con tejidos blandos cerrables sin tensión. ¿Cómo ejecutas correctamente la Etapa 1 de Masquelet?",
                        "opciones": [
                            {"t": "Estabilizar firmemente la tibia (fijador externo o clavo temporal recubierto de cemento antibiótico) y rellenar el defecto con un espaciador cilíndrico de cemento PMMA con antibiótico termoestable que solape 1–2 cm ambos bordes corticales, irrigando con solución fría al polimerizar", "ok": True, "ir": "n2", "fb": "Ejecución impecable de la Etapa 1: controla espacio muerto, aporta estabilidad y moldea el PMMA abrazando ambos extremos para inducir una membrana continua."},
                            {"t": "Rellenar hoy mismo el defecto de 8 cm con autoinjerto esponjoso de cresta ilíaca y cerrar sobre la infección activa", "ok": False, "ir": "n1", "fb": "Error grave: colocar autoinjerto esponjoso en un lecho infectado y en un defecto >5 cm sin membrana provoca reabsorción e infección recurrente segura."},
                            {"t": "Dejar un fragmento necrótico de 3 cm sin sangrado para reducir el tamaño del defecto a 5 cm", "ok": False, "ir": "n1", "fb": "Causa #1 de fracaso en osteomielitis crónica: dejar hueso necrótico mantiene el secuestro y el biofilm."},
                        ],
                    },
                    "n2": {
                        "texto": "Siete semanas después, tras completar antibiótico dirigido, la herida está impecable y la PCR y VSG se normalizaron. Entras a la Etapa 2 de Masquelet y obtienes 60 mL de autoinjerto esponjoso con sistema RIA del fémur contralateral. ¿Cuál es la secuencia técnica exacta sobre la membrana y el hueso receptor?",
                        "opciones": [
                            {"t": "Incidir la membrana longitudinalmente preservándola intacta, fragmentar y extraer el PMMA con delicadeza, recanalizar ambos extremos medulares hasta sangrar, implantar fijación definitiva estable, rellenar holgadamente con el autoinjerto RIA y cerrar herméticamente la membrana", "ok": True, "ir": "fin", "fb": "Ejecución maestra de la Etapa 2: protege el microambiente biológico rico en VEGF/BMP-2 de la membrana y garantiza contacto con hueso medular sangrante."},
                            {"t": "Extirpar y desechar toda la pseudomembrana porque es tejido fibroso cicatricial", "ok": False, "ir": "n2", "fb": "Destruye el principio entero de Masquelet: sin la membrana vascularizada el injerto de 8 cm se reabsorberá."},
                            {"t": "Mezclar 80 % de chips sintéticos de fosfato cálcico con solo 20 % de autoinjerto", "ok": False, "ir": "n2", "fb": "Error biológico: el expansor no debe superar el 25–30 %; el grueso del defecto exige autoinjerto esponjoso vivo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La membrana queda herméticamente cerrada sobre el autoinjerto RIA con un clavo tibial definitivo estable. A los 6 meses la TC confirma remodelación cortical circunferencial sólida y el paciente camina con carga completa libre de infección.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Cirugía reconstructiva en secuelas neuromusculares y congénitas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rec-congenitas-neuromusculares",
            "titulo": "Cirugía reconstructiva en secuelas neuromusculares y congénitas",
            "anio": "R4",
            "bloque": 2,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Hemimelia fibular y tibial, cálculo de discrepancia (Paley) y reconstrucción funcional del adulto",
            "minutos": 19,
            "preguntaInicial": "Evalúas a un niño de 1 año con hemimelia fibular severa, ausencia completa del peroné, pie equinovalo fijo con solo 2 radios metatarsianos, coalición tarsal y una discrepancia proyectada a la madurez de 14 cm (método multiplicador de Paley): ¿cuáles son los dos caminos reconstructivos principales (reconstrucción SUPERankle + alargamientos repetidos vs amputación de Syme temprana) y qué factor anatómico define el pronóstico funcional?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La cirugía reconstructiva de deficiencias longitudinales congénitas y de secuelas neuromusculares en el adolescente y adulto exige visión a largo plazo: no se trata de una sola cirugía, sino de diseñar un plan de vida completo desde la infancia hasta la madurez esquelética. En esta clase dominarás el diagnóstico y las decisiones trascendentales en hemimelia fibular y tibial, la predicción de discrepancias de longitud con el método multiplicador de Paley y la reconstrucción funcional del pie cavo varo y equino-varo neuropático del adulto.",
                "secciones": [
                    {
                        "h": "1. Hemimelia fibular: espectro anatómico, clasificaciones y salvamento vs amputación de Syme",
                        "rotulos": ["Deficiencia congénita #1", "Paley Tipos 1–4", "SUPERankle vs Syme"],
                        "puntos": [
                            "La hemimelia fibular (deficiencia longitudinal paraxial postaxial) es la deficiencia longitudinal congénita más frecuente de huesos largos (~1 en 40,000 nacimientos), caracterizada por hipoplasia o ausencia parcial/total del peroné que NO afecta solo a la pierna, sino a toda la extremidad: acortamiento femoral/tibial, genu valgo, hipoplasia del cóndilo femoral lateral, ausencia congénita del ligamento cruzado anterior (LCA, presente en >80 %, generalmente bien tolerada si no hay inestabilidad sintomática), incurvación anteromedial de la tibia, coalición tarsal, ausencia de radios laterales del pie y pie equinovalo rígido.",
                            "La clasificación clásica de Achterman-Kalamchi (Tipo IA peroné corto, IB ausencia parcial >30 %, II ausencia completa) ha sido complementada operativamente por la clasificación funcional de PALEY (Tipos 1 a 4), centrada en la anatomía y reconstruibilidad del TOBILLO y el PIE (Tipo 1 tobillo estable; Tipo 2 valgo dinámico; Tipo 3 deformidad fija equinovalga del tobillo/subastragalina con 3A–3C; Tipo 4 pie equinovaro fijo).",
                            "La gran decisión ética y funcional en la primera infancia (hacia los 12–18 meses) enfrenta dos estrategias: 1) RECONSTRUCCIÓN Y ALARGAMIENTO (procedimiento SUPERankle de Paley para realinear la articulación del tobillo y liberar el anlage fibular, seguido de 1 a 3 sesiones seriadas de alargamiento óseo durante la infancia/adolescencia); frente a 2) AMPUTACIÓN TEMPRANA DE SYME (desarticulación de tobillo preservando la almohadilla plantar del talón y la fisis tibial distal, logrando un muñón de apoyo terminal indoloro que permite caminar y correr con una prótesis deportiva desde el primer año de vida con UNA sola cirugía).",
                            "¿Qué factor anatómico pesa más al decidir entre reconstrucción y Syme? Más que el número de dedos aislado, manda la RECONSTRUIBILIDAD DE UN PIE PLANTÍGRADO Y LA DISCREPANCIA PROYECTADA: un pie con >=3 radios reconstruible y discrepancia moderada (<8–10 cm, 1–2 alargamientos) es excelente candidato a reconstrucción SUPERankle; en cambio, un pie severamente deformado con <2–3 radios no funcional y discrepancia masiva (>12–15 cm que exigiría 3–4 alargamientos prolongados) suele lograr mejor calidad de vida deportiva y menor trauma psicológico con una amputación de Syme temprana (o Boyd).",
                            "Durante cualquier alargamiento femoral o tibial en hemimelia fibular con ausencia congénita de LCA, la rodilla corre altísimo riesgo de SUBLUXACIÓN POSTERIOR progresiva: requiere vigilancia radiográfica lateral estricta cada 2 semanas y extensión del fijador con bisagra sobre la rodilla cuando existe inestabilidad.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-congenitas-neuromuscular.svg",
                            "Algoritmo reconstructivo en hemimelia fibular y tibial, límites de alargamiento pediátrico y reconstrucción neuromuscular del adulto.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Hemimelia tibial y deficiencia femoral focal proximal (PFFD)",
                        "rotulos": ["Hemimelia tibial (Jones/Paley)", "Integridad del cuádriceps", "PFFD y rotación de Van Ness"],
                        "puntos": [
                            "La hemimelia tibial (deficiencia longitudinal preaxial, ~1 en 1,000,000, a veces hereditaria autosómica dominante o asociada a síndromes mano-pie hendido) es mucho más rara y funcionalmente más compleja que la fibular porque suele comprometer la articulación de la RODILLA y el aparato extensor (músculo cuádriceps y rótula ausentes o hipoplásicos), produciendo contractura en flexión de rodilla y pie equinovaro severo.",
                            "La clasificación de Jones (IA ausencia total sin núcleo proximal visible, IB núcleo cartilaginoso presente en RM, II tibia proximal presente con articulación de rodilla funcional, III tibia distal presente, IV diastasis tibiofibular distal) y la de Paley guían la conducta según la presencia de tibia proximal y aparato extensor:",
                            "En Jones Tipo II (tibia proximal y cuádriceps presentes), la sinostosis tibiofibular proximal (fusión del peroné a la tibia proximal remanente) conserva una rodilla activa útil seguida de reconstrucción distal o Syme. En cambio, en Jones Tipo IA (ausencia total de tibia y cuádriceps ausente), la operación histórica de centralización del peroné bajo el fémur (procedimiento de Brown) presenta tasas muy altas de recurrencia de contractura en flexión e inestabilidad, por lo que la DESARTICULACIÓN DE RODILLA sigue siendo la opción más funcional y confiable en la mayoría de los centros.",
                            "La deficiencia femoral focal proximal (PFFD / deficiencia femoral congénita, clasificaciones de Aitken y Paley) abarca desde una simple coxa vara con fémur corto (Paley Tipo 1: cadera móvil reconstruible mediante procedimiento SUPERhip + alargamientos seriados) hasta pseudoartrosis del cuello o ausencia completa de cabeza femoral y acetábulo (Aitken C–D).",
                            "En PFFD severa con discrepancia proyectada >15–20 cm y tobillo funcional, la plastia de rotación de Van Ness (o la artrodesis de rodilla + Syme para convertir el miembro en un muñón transfemoral largo) ofrece excelente función protésica evitando 4 o 5 cirugías de alargamiento complejas.",
                        ],
                        "figura": fig_png(
                            "r3-dep-nb3-hto-cadera.png",
                            "Evaluación de ejes mecánicos, discrepancia de longitud y planeación de reconstrucción escalonada.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "3. Predicción de discrepancia de longitud a la madurez y umbrales terapéuticos",
                        "rotulos": ["Multiplicador de Paley", "Umbrales <2 / 2–5 / >5 cm", "Límite 15–20 % por etapa"],
                        "puntos": [
                            "En el esqueleto inmaduro con una deficiencia congénita (donde la proporción de acortamiento permanece constante a lo largo del crecimiento), el MÉTODO MULTIPLICADOR DE PALEY predice con notable exactitud la discrepancia final a la madurez multiplicando la discrepancia actual por un factor M tabulado según edad y sexo (Discrepancia final = Discrepancia actual × M).",
                            "Regla general de manejo según la discrepancia de longitud de miembros inferiores (LLD) proyectada a la madurez: <2 cm -> observación o alza discreta en el calzado; 2 a 5 cm -> EPIFISIODESIS contralateral oportuna (detención controlada del crecimiento del lado largo cerca del final del crecimiento usando placas en 8 o técnica percutánea de Phemister/brocado en fémur distal ~9 mm/año o tibia proximal ~6 mm/año, ideal cuando el paciente tiene estatura normal/alta) O acortamiento agudo al madurar; >5 cm -> ALARGAMIENTO ÓSEO del lado corto (fijador externo o clavo telescópico magnético en adolescentes con fisis cerradas o cerca de madurez).",
                            "Principio de seguridad biológica en alargamiento pediátrico: NO intentar alargar más del 15 % al 20 % de la longitud original del hueso (o >5–6 cm) en una sola etapa quirúrgica, porque superar ese límite dispara la subluxación de cadera/rodilla, la contractura articular severa, la lesión nerviosa y el retardo de consolidación; las discrepancias >10–12 cm se dividen en 2 o 3 alargamientos espaciados cada 3–4 años.",
                            "Antes de iniciar cualquier alargamiento femoral en un niño con deficiencia congénita, es obligatorio confirmar que la CADERA esté bien cubierta y estable (ángulo centro-borde lateral >=20°–25°): alargar un fémur bajo un acetábulo displásico luxará la cadera durante la distracción (exige osteotomía pélvica previa como Dega o San Diego si hay displasia).",
                            "En adolescentes con fisis casi cerradas y discrepancia de 3–6 cm sin deformidad extrema, el clavo telescópico magnético femoral anterógrado (entrando por la punta del trocánter mayor para proteger la arteria circunfleja femoral medial de la fosa piriforme!) ha desplazado ampliamente al fijador externo.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-congenitas-neuromuscular.svg",
                            "Cálculo de discrepancia con el método multiplicador, umbrales de epifisiodesis vs alargamiento y seguridad articular.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "4. Reconstrucción funcional del pie cavo varo neurogénico en el adulto (Charcot-Marie-Tooth)",
                        "rotulos": ["Pie cavo varo CMT", "Prueba bloque de Coleman", "Paquete reconstructivo"],
                        "puntos": [
                            "La causa más frecuente de pie cavo varo bilateral progresivo en el adolescente y adulto joven es la neuropatía hereditaria sensitivo-motora de Charcot-Marie-Tooth (CMT, ~70 % tipo 1A por duplicación del gen PMP22): el desequilibrio muscular clásico ocurre porque el PERONEO LARGO (fuerte, flexiona plantarmente el 1.er metatarsiano) y el TIBIAL POSTERIOR (fuerte, invierte el retropié) superan a sus antagonistas debilitados (TIBIAL ANTERIOR y PERONEO CORTO).",
                            "La caída plantar fija del 1.er metatarsiano obliga al retropié a bascular en VARO para apoyar en el suelo (efecto trípode), provocando inestabilidad lateral crónica, fracturas por estrés del 5.° metatarsiano, callosidades dolorosas en el borde lateral y dedos en garra.",
                            "La PRUEBA DEL BLOQUE DE COLEMAN sigue siendo la maniobra exploratoria reina: se coloca un bloque de 2.5 cm bajo el talón y el borde lateral dejando caer libremente la cabeza del 1.er metatarsiano fuera del borde; si el varo del talón corrige a valgo neutro, el retropié es FLEXIBLE (cirugía preservadora de articulaciones); si permanece en varo fijo, el retropié es RÍGIDO (puede requerir corrección ósea mayor o artrodesis).",
                            "El paquete reconstructivo 'a la carta' del pie cavo varo flexible (preservando la articulación subastragalina el mayor tiempo posible) combina corrección ósea + rebalanceo tendinoso: 1) Liberación de la fascia plantar (Steindler) si es muy retraída; 2) Osteotomía dorsiflexora de la base del 1.er metatarsiano (eleva el primer radio caído); 3) Osteotomía lateralizadora/valguizante del calcáneo (Dwyer o deslizamiento lateral); 4) Transferencia del PERONEO LARGO al PERONEO CORTO (elimina la fuerza plantarizante del 1.er radio y fortalece la eversión); 5) Transferencia del tendón TIBIAL POSTERIOR a través de la membrana interósea hacia el dorso del pie (cuneiforme lateral) si hay pie caído por debilidad del tibial anterior; y 6) Procedimiento de Jones (transferencia del EHL al cuello del 1.er MTT + artrodesis IF del hallux) si el hallux está en garra.",
                            "La triple artrodesis se reserva únicamente para pies cavo varos severamente RÍGIDOS o con artrosis avanzada de retropié en el adulto mayor, dado que en jóvenes con CMT conduce a artrosis temprana del tobillo en el largo plazo.",
                        ],
                        "figura": fig_png(
                            "proc-nb3-fijador-tibia.png",
                            "Corrección tridimensional gradual o combinada de deformidades neuropáticas severas y secuelas congénitas.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "5. Secuelas neuromusculares en el adulto: polio, EVC/TCE y parálisis cerebral (PCI)",
                        "rotulos": ["Equino-varo espástico (SPLATT)", "Secuelas de poliomielitis", "Artrodesis de Lambrinudi"],
                        "puntos": [
                            "En adultos con secuelas de evento vascular cerebral (EVC), traumatismo craneoencefálico (TCE) o parálisis cerebral infantil (PCI), la deformidad más incapacitante del pie es el EQUINO-VARO ESPÁSTICO por hiperactividad del tríceps sural y del tibial anterior o tibial posterior, que impide apoyar el talón y provoca caídas.",
                            "Antes de planificar cualquier cirugía en un paciente espástico post-EVC/TCE, debe esperarse la estabilización neurológica (usualmente 6–12 meses poslesión) y realizar bloqueos diagnósticos nerviosos o de toxina botulínica para diferenciar espasticidad dinámica de contractura estructural fija.",
                            "En el equino-varo espástico flexible con tibial anterior hiperactivo y supinador, el procedimiento clásico de elección es la TRANSFERENCIA DIVIDIDA DEL TIBIAL ANTERIOR (SPLATT: hemisección del tendón llevando su mitad lateral al cuboides/3.ª cuña) combinada con alargamiento del tendón de Aquiles (Hoke o Strayer) y tenotomía de flexores largos si hay dedos en garra ('toe curling').",
                            "En adultos con secuelas tardías de poliomielitis (síndrome pospolio: parálisis flácida asimétrica con sensibilidad normal) que presentan pie caído en equino severo o inestabilidad flácida del retropié sin músculos transferibles, la triple artrodesis modificada de LAMBRINUDI (resección de cuña anterior en la subastragalina bloqueando el astrágalo en equino máximo dentro de la mortaja para impedir que el pie caiga más allá de 90°) logra un pie plantígrado estable sin órtesis pesadas.",
                            "En contracturas inveteradas rígidas y multiplanos del pie/tobillo adulto (secuela de pie equinovaro no tratado, quemaduras o neuropatía severa), la corrección GRADUAL sin resección ósea masiva mediante un fijador circular hexápodo evita el acortamiento extremo del pie y protege los vasos y el nervio tibial posterior contra la isquemia aguda.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-congenitas-neuromuscular.svg",
                            "Procedimientos funcionales en secuelas neuromusculares del adulto: CMT, SPLATT y triple artrodesis de Lambrinudi.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Manejo del dolor, evaluación de la marcha y acompañamiento de expectativas",
                        "rotulos": ["Laboratorio de marcha", "Cirugía multinivel (SEMLS)", "Metas centradas en el paciente"],
                        "puntos": [
                            "En pacientes neuromusculares complejos (PCI ambulatorios o secuelas bilaterales), el principio de cirugía multinivel en un solo evento (SEMLS, Single-Event Multilevel Surgery) guiada idealmente por análisis instrumentado de la marcha corrige simultáneamente cadera, rodilla y tobillo en una sola rehabilitación, evitando el antiguo 'síndrome de la cirugía de cumpleaños' (una operación cada año).",
                            "Un error crítico en pacientes con debilidad severa del cuádriceps (por ejemplo, secuela de poliomielitis o lesión femoral) es alargar agresivamente un equino leve compensatorio (5°–10°): ese equino leve crea un momento extensor que bloquea la rodilla en extensión durante el apoyo ('efecto de acoplamiento flexión plantar-extensión de rodilla'); si alargas demasiado el Aquiles, la rodilla colapsa y el paciente pierde la capacidad de caminar.",
                            "La evaluación preoperatoria de todo paciente neuromuscular adulto incluye valorar equilibrio en bipedestación, uso de extremidades superiores para ayudas técnicas, espasticidad global, cuidado de la piel y metas realistas del cuidador (caminar en casa vs trasladarse sin dolor vs calzar zapatos cerrados).",
                            "Tras transferencias tendinosas en el pie (tibial posterior, peroneo largo o SPLATT), la inmovilización estricta en neutro durante 6 semanas seguida de fisioterapia con órtesis AFO temporal 3–6 meses protege la cicatrización del anclaje óseo.",
                            "El trabajo coordinado con medicina de rehabilitación, neurología, genética médica (en CMT y deficiencias congénitas) y órtesis/prótesis garantiza resultados duraderos.",
                        ],
                        "figura": fig_png(
                            "proc-nb3-fijador-tibia.png",
                            "Integración biomecánica entre corrección ósea, balance tendinoso y rehabilitación de la marcha funcional.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Patología", "Hallazgo / prueba clave", "Criterio decisorio", "Cirugía de elección"],
                    "filas": [
                        ["Hemimelia fibular", "Pie equinovalo, ausencia radios, sin LCA", "Pie >=3 radios vs severo >12–15 cm", "SUPERankle + alarg. vs Amputación de Syme"],
                        ["Hemimelia tibial IA", "Ausencia tibia + sin cuádriceps", "Rodilla no funcional sin extensor", "Desarticulación de rodilla (prótesis funcional)"],
                        ["Pie cavo varo (CMT)", "Bloque de Coleman (flexible vs rígido)", "Peroneo largo y TP fuertes dominan", "Dwyer + DF 1.er MTT + PL->PC (+/- TP dorsal)"],
                        ["Equino-varo espástico", "EVC/TCE/PCI, tibial anterior supinador", "Flexible tras estabilizar >6–12 m", "SPLATT (hemisección TA) + Hoke/Strayer"],
                    ],
                },
                "banderas_rojas": [
                    "Alargar un fémur en un niño con deficiencia congénita sin comprobar primero estabilidad y cobertura acetabular (LCEA >=20°–25°): produce luxación progresiva de la cadera durante la distracción.",
                    "Alargar agresivamente un equino leve (5°–10°) en un paciente con secuela de polio y cuádriceps paralizado: elimina el mecanismo de bloqueo extensor y hace colapsar la rodilla al caminar.",
                    "Ejecutar una triple artrodesis de entrada en un adolescente con CMT y pie cavo varo flexible (Coleman positivo): acelera la artrosis del tobillo en edad joven.",
                    "Corregir de forma aguda un pie equinovaro rígido inveterado del adulto con resección masiva: riesgo de isquemia digital aguda y neuropraxia del nervio tibial posterior.",
                ],
                "perlas": [
                    "La hemimelia fibular es la deficiencia longitudinal congénita más frecuente; >80 % carecen de LCA y el factor decisorio entre SUPERankle y Syme es la reconstruibilidad de un pie plantígrado y la discrepancia proyectada.",
                    "Método multiplicador de Paley: Discrepancia proyectada a la madurez = Discrepancia actual × factor M; <2 cm alza, 2–5 cm epifisiodesis, >5 cm alargamiento (máx. 15–20 % por etapa).",
                    "En CMT, el desequilibrio clásico es peroneo largo fuerte (baja el 1.er MTT) + tibial posterior fuerte (invierte el talón) contra tibial anterior y peroneo corto débiles.",
                    "En hemimelia tibial Jones IA sin tibia ni cuádriceps, la desarticulación de rodilla suele superar ampliamente en función a los intentos de centralización del peroné.",
                    "En equino-varo espástico flexible post-EVC/PCI, la transferencia dividida del tibial anterior (SPLATT) + alargamiento de Aquiles equilibra la dorsiflexión neutra.",
                ],
            },
            "guion": {
                "entrada": "La reconstrucción de deficiencias congénitas y secuelas neuromusculares en el adulto exige pensar a diez y veinte años plazo. Aquí el cirujano no opera solo una radiografía, sino un proyecto completo de marcha, crecimiento y autonomía. Hoy vas a dominar las decisiones clave en hemimelia fibular y tibial, el método multiplicador de Paley y la reconstrucción funcional del pie cavo varo de Charcot-Marie-Tooth y el pie espástico.",
                "puentes": [
                    "Arrancamos por la deficiencia longitudinal más común: la hemimelia fibular y cómo decidir con honestidad y ciencia entre reconstrucción SUPERankle y amputación temprana de Syme.",
                    "Pasemos ahora a la rara pero desafiante hemimelia tibial y la deficiencia femoral congénita, donde el músculo cuádriceps dicta la estrategia.",
                    "Revisemos cómo predecir la discrepancia final con el método multiplicador de Paley y los límites biológicos del alargamiento óseo pediátrico.",
                    "Entremos al pie cavo varo neurogénico del adulto por Charcot-Marie-Tooth: cómo desequilibran los tendones el trípode plantar y el paquete reconstructivo guiado por Coleman.",
                    "Veamos también cómo resolver el equino-varo espástico tras EVC o parálisis cerebral con SPLATT y las secuelas flácidas de poliomielitis.",
                    "Cerramos con un aviso biomecánico de oro sobre el equino compensatorio en rodillas sin cuádriceps y el trabajo multidisciplinario.",
                ],
                "cierre": "Llévate estas cuatro claves: en hemimelia fibular evalúa el pie y la discrepancia total antes de prometer alargamientos; en el niño jamás alargues un fémur bajo una cadera displásica ni más del 20 % por etapa; en CMT corrige primero el primer radio y el calcáneo preservando la subastragalina; y nunca alargues de más el Aquiles en una rodilla sin cuádriceps. Resuelve el caso clínico.",
            },
            "guias": [
                {"t": "Paley D — Surgical Reconstruction for Fibular Hemimelia (J Child Orthop 2016)", "u": "https://pubmed.ncbi.nlm.nih.gov/27837412/"},
                {"t": "Paley D et al. — Multiplier Method for Predicting Limb-Length Discrepancy (JBJS Am 2000)", "u": "https://pubmed.ncbi.nlm.nih.gov/11057472/"},
                {"t": "Pfeffer GB et al. — Consensus Statement on the Surgical Treatment of Charcot-Marie-Tooth Disease (Foot Ankle Int 2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/32478578/"},
                {"t": "AAOS / OrthoInfo — Limb Length Discrepancy & Charcot-Marie-Tooth Foot Deformity", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/limb-length-discrepancy/"},
            ],
            "tarjetas": [
                card("¿Cuál es la deficiencia longitudinal congénita de hueso largo más frecuente y qué hallazgo de rodilla asocia en >80 %?", "Hemimelia fibular; asocia ausencia congénita del ligamento cruzado anterior (LCA), genu valgo y pie equinovalo con ausencia de radios laterales."),
                card("¿Qué dos estrategias principales se comparan en la infancia temprana para una hemimelia fibular severa?", "Reconstrucción del tobillo (SUPERankle) + alargamientos seriados vs amputación temprana de Syme (desarticulación de tobillo con apoyo terminal en 1 cirugía)."),
                card("¿Qué factor anatómico determina si una hemimelia tibial se trata con reconstrucción de rodilla vs desarticulación de rodilla?", "La presencia o ausencia de tibia proximal y de un aparato extensor (cuádriceps) funcional: en Jones IA sin tibia ni cuádriceps se prefiere desarticulación de rodilla."),
                card("¿Qué umbrales de discrepancia proyectada a la madurez guían alza, epifisiodesis y alargamiento óseo?", "<2 cm: alza/observación; 2–5 cm: epifisiodesis contralateral oportuna; >5 cm: alargamiento óseo (máximo 15–20 % de longitud por etapa)."),
                card("¿Qué requisito de la cadera es obligatorio comprobar antes de alargar un fémur en una deficiencia congénita pediátrica?", "Estabilidad y cobertura acetabular adecuada (LCEA >=20°–25°); si hay displasia acetabular debe corregirse antes para no luxar la cadera al distraer."),
                card("¿Por qué el punto de entrada de un clavo telescópico femoral en un adolescente con fisis abiertas debe ser el trocánter mayor y NO la fosa piriforme?", "Para proteger la rama ascendente de la arteria circunfleja femoral medial y evitar necrosis avascular catastrófica de la cabeza femoral."),
                card("¿Qué desequilibrio muscular clásico produce el pie cavo varo en la enfermedad de Charcot-Marie-Tooth (CMT)?", "Dominio del peroneo largo (flexiona plantarmente el 1.er MTT) y tibial posterior (invierte el talón) sobre los debilitados tibial anterior y peroneo corto."),
                card("¿Cuál es el paquete quirúrgico preservador de articulaciones para un pie cavo varo flexible (Coleman positivo) por CMT?", "Liberación fascia plantar + osteotomía dorsiflexora del 1.er MTT + osteotomía lateralizadora de calcáneo (Dwyer) + transferencia peroneo largo -> peroneo corto (+/- tibial posterior dorsal)."),
                card("¿En qué consiste el procedimiento de Jones para el hallux en garra neurogénico?", "Transferencia del extensor largo del hallux (EHL) al cuello del 1.er metatarsiano (para elevar el 1.er radio) combinada con artrodesis de la interfalángica del hallux."),
                card("¿Qué cirugía corrige el equino-varo espástico flexible post-EVC/PCI causado por un tibial anterior supinador hiperactivo?", "Transferencia dividida del tendón tibial anterior (SPLATT, llevando su mitad lateral al cuboides/3.ª cuña) + alargamiento de Aquiles/gastrocnemio."),
                card("¿Qué logra la triple artrodesis modificada de Lambrinudi en secuelas de poliomielitis con pie caído flácido severo?", "Bloquea mecánicamente el astrágalo en equino máximo dentro de la mortaja mediante resección en cuña anterior subastragalina para impedir que el pie caiga más allá de 90°."),
                card("¿Por qué NO debe alargarse en exceso un equino leve (5°–10°) en un paciente con parálisis del cuádriceps por secuela de polio?", "Porque ese equino leve genera un momento extensor protector que estabiliza la rodilla en el apoyo; eliminarlo hace que la rodilla colapse al caminar."),
            ],
            "preguntas": [
                preg("Un paciente de 19 años con enfermedad de Charcot-Marie-Tooth consulta por esguinces repetidos, dolor en el borde lateral del pie y fractura por estrés del 5.° metatarsiano. Presenta arco plantar muy alto, 1.er metatarsiano muy plantarizado y varo del talón que CORRIGE completamente a neutro sobre el bloque de Coleman (sin artrosis). ¿Cuál es el plan reconstructivo de elección?", ["Cirugía preservadora de articulaciones: osteotomía dorsiflexora del 1.er MTT + osteotomía valguizante/lateralizadora de calcáneo (Dwyer) + transferencia de peroneo largo a peroneo corto (+ liberación plantar y TP dorsal si pie caído)", "Triple artrodesis inmediata de todo el retropié", "Alargamiento aislado del tendón de Aquiles sin tocar el 1.er metatarsiano ni el calcáneo", "Amputación de Syme"], 0, "Con retropié flexible (Coleman positivo) y sin artrosis en un joven con CMT, la realineación ósea + rebalanceo tendinoso preserva la articulación subastragalina."),
                preg("Un niño de 14 meses presenta hemimelia fibular severa con ausencia total de peroné, pie equinovalo fijo con solo 2 radios metatarsianos no funcional y una discrepancia proyectada a la madurez de 15 cm según el método multiplicador de Paley. ¿Qué opción suele ofrecer la mejor función deportiva con la menor carga quirúrgica?", ["Amputación temprana de Syme (desarticulación de tobillo preservando la almohadilla plantar del talón) y adaptación protésica precoz", "Intentar alargar 15 cm en un solo tiempo a los 2 años de edad", "Resección de la articulación de la rodilla", "Observación sin ningún tratamiento hasta los 18 años"], 0, "Ante pie gravemente inviable (<2–3 radios) y discrepancia masiva (>12–15 cm), la amputación de Syme temprana permite una vida deportiva plena en una sola cirugía."),
                preg("Al planear un alargamiento femoral de 5 cm en un niño de 7 años con deficiencia femoral congénita, observas en la radiografía AP de pelvis una displasia acetabular moderada (LCEA de 12°, índice acetabular 30°). ¿Qué medida es obligatoria ANTES de iniciar el alargamiento femoral?", ["Corregir primero la displasia acetabular (osteotomía pélvica tipo Dega/San Diego) para garantizar una cadera estable y cubierta durante la distracción", "Alargar el fémur primero porque la tracción mete la cabeza femoral en el acetábulo", "Realizar epifisiodesis del tobillo contralateral", "Colocar una prótesis total de cadera de adulto"], 0, "Alargar un fémur bajo un acetábulo displásico ejerce fuerzas masivas que luxan la cadera; la estabilidad articular siempre precede al alargamiento."),
                preg("Un adulto de 52 años con secuela de poliomielitis infantil tiene parálisis completa del cuádriceps (0/5) y camina de manera independiente con ligera flexión plantar (equino compensatorio de 8°) que traba su rodilla en extensión al apoyar. Acude preguntando si alargar el tendón de Aquiles mejorará su marcha. ¿Cuál es tu consejo biomecánico?", ["NO alargar el tendón de Aquiles: ese equino leve de 8° es su mecanismo compensatorio clave para bloquear la rodilla en extensión; alargarlo provocaría colapso de la rodilla y pérdida de la marcha independiente", "Realizar alargamiento amplio en Z del Aquiles para darle 20° de dorsiflexión", "Seccionar los isquiotibiales y el Aquiles simultáneamente", "Indicar una osteotomía de Chevron"], 0, "El acoplamiento flexión plantar-extensión de rodilla permite caminar a pacientes sin cuádriceps; eliminar ese equino leve resulta catastrófico."),
                preg("Un hombre de 49 años con hemiparesia espástica estable 18 meses después de un EVC presenta marcha en equino-varo dinámico flexible porque su tendón tibial anterior tracciona el pie en supinación al caminar. ¿Qué procedimiento tendinoso reequilibra eficazmente la dorsiflexión?", ["Transferencia dividida del tendón tibial anterior (SPLATT, llevando la mitad lateral al cuboides/3.ª cuña) + alargamiento de Aquiles/gastrocnemio", "Resección completa del tendón tibial anterior sin transferencia", "Osteotomía de Evans", "Artrodesis de la 1.ª MTF"], 0, "El procedimiento SPLATT convierte un tibial anterior supinador en un dorsiflexor equilibrado en neutro."),
                preg("En una deficiencia longitudinal congénita pediátrica, ¿cuál es el porcentaje máximo aproximado de la longitud original del hueso que se recomienda alargar en una sola etapa para minimizar contracturas, daño nervioso y subluxación articular?", ["15 % a 20 % de la longitud inicial del hueso (típicamente máx. 5–6 cm por etapa)", "50 % en una sola etapa", "Hasta 15 cm continuos en niños de 5 años", "No existe ningún límite biológico"], 0, "Superar el 15–20 % de alargamiento por etapa incrementa exponencialmente la morbilidad neurovascular y articular."),
                preg("Un recién nacido presenta hemimelia tibial tipo IA de Jones (ausencia completa de la tibia y ausencia de aparato extensor/cuádriceps en RM, rodilla en flexión fija de 90°). ¿Cuál es el tratamiento funcional de elección más ampliamente respaldado?", ["Desarticulación de rodilla (conservando la fisis femoral distal para un muñón largo de apoyo terminal) y protetización precoz", "Centralización simple del peroné sin cuádriceps esperando extensión activa", "Alargamiento del peroné a los 6 meses", "Férula de Pavlik"], 0, "Sin tibia proximal ni cuádriceps funcional, la desarticulación de rodilla ofrece una rehabilitación rápida y excelente función protésica evitando múltiples cirugías fallidas."),
                preg("En el pie cavo varo por Charcot-Marie-Tooth, ¿qué dos músculos permanecen relativamente FUERTES y causan la deformidad al dominar sobre tibial anterior y peroneo corto debilitados?", ["Peroneo largo (planta-flexiona el 1.er metatarsiano) y tibial posterior (invierte el retropié)", "Extensor corto de los dedos y poplíteo", "Peroneo corto y tibial anterior", "Sóleo exclusivamente"], 0, "El patrón clásico de CMT debilita primero tibial anterior y peroneo corto, dejando sin oposición al peroneo largo y al tibial posterior."),
            ],
            "caso": {
                "titulo": "Pie cavo varo flexible por Charcot-Marie-Tooth en un adulto joven",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un estudiante de 22 años con enfermedad de Charcot-Marie-Tooth tipo 1A que sufre caídas semanales por torceduras laterales del tobillo derecho, hiperqueratosis dolorosa bajo la base del 5.° metatarsiano y hallux en garra. En bipedestación presenta arco cavo severo y talón en varo de 12°, pero al colocar el borde lateral sobre el bloque de Coleman el talón corrige completamente a valgo neutro. Fuerza: peroneo largo 5/5, tibial posterior 5/5, peroneo corto 2/5, tibial anterior 4/5. Radiografías sin artrosis. ¿Cuál es el plan quirúrgico óptimo?",
                        "opciones": [
                            {"t": "Reconstrucción preservadora de articulaciones: liberación plantar + osteotomía dorsiflexora de la base del 1.er MTT + osteotomía lateralizadora de calcáneo (Dwyer) + transferencia del peroneo largo al peroneo corto + procedimiento de Jones en el hallux", "ok": True, "ir": "n2", "fb": "Plan reconstructivo de manual: al ser flexible (Coleman +) y sin artrosis, corrige las causas óseas y reequilibra las fuerzas musculares preservando la articulación subastragalina."},
                            {"t": "Triple artrodesis inmediata de subastragalina, talonavicular y calcaneocuboidea", "ok": False, "ir": "n1", "fb": "Sobretratamiento en un paciente de 22 años con retropié flexible y sin artrosis: la triple artrodesis temprana predispone a artrosis precoz del tobillo."},
                            {"t": "Reparación lateral de Broström aislada del tobillo sin corregir el pie cavo varo", "ok": False, "ir": "n1", "fb": "Error garantizado: sin corregir la caída del 1.er radio, el varo calcáneo y la debilidad peronea, el Broström se elongará y fallará en pocos meses."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la cirugía transfieres el tendón peroneo largo hacia el peroneo corto y completas las osteotomías del 1.er metatarsiano y del calcáneo. ¿Por qué esta transferencia tendinosa tiene un doble beneficio biomecánico en CMT?",
                        "opciones": [
                            {"t": "Elimina la fuerza deformante del peroneo largo que empujaba hacia plantar al 1.er metatarsiano Y al mismo tiempo transfiere esa potencia de 5/5 al peroneo corto para restaurar la eversión activa protectora del pie", "ok": True, "ir": "fin", "fb": "Exacto: en cirugía neuromuscular siempre buscamos quitar la fuerza deformante y redirigirla hacia la función deficiente."},
                            {"t": "Porque el peroneo largo es un flexor de la rodilla que bloquea la marcha", "ok": False, "ir": "n2", "fb": "El peroneo largo se origina en la pierna y actúa exclusivamente sobre el 1.er metatarsiano y la eversión del pie."},
                            {"t": "Porque impide que el paciente pueda realizar flexión plantar del tobillo", "ok": False, "ir": "n2", "fb": "La flexión plantar del tobillo depende principalmente del tríceps sural (gastrocnemio-sóleo), no del peroneo largo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tras 6 semanas de descarga en bota y rehabilitación de marcha, las osteotomías consolidan limpiamente en posición plantígrada. El paciente desaparece por completo de las torceduras laterales, cicatriza su callosidad lateral y camina con calzado deportivo estándar.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Manejo ortopédico integral del pie de Charcot avanzado
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-rec-charcot-avanzado",
            "titulo": "Manejo ortopédico integral del pie de Charcot avanzado",
            "anio": "R4",
            "bloque": 2,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Reconstrucción con vigas intramedulares, fijación externa circular y prevención de amputación mayor",
            "minutos": 19,
            "preguntaInicial": "Un paciente diabético de 61 años con pie de Charcot avanzado en el mediopié (Brodsky tipo 1) presenta colapso severo en 'pie en mecedora' y una úlcera plantar crónica de 3 cm sobre el cuboides con osteomielitis confirmada en RM y buena perfusión arterial (IDB 0.86): ¿por qué está contraindicada la colocación inmediata de vigas y placas internas sobre la úlcera infectada y qué estrategia reconstructiva híbrida o en etapas logra salvar la extremidad?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Mientras en el tercer año sentamos las bases del diagnóstico precoz y el yeso de contacto total en el Charcot agudo, al residente de cuarto año le corresponde liderar la reconstrucción quirúrgica avanzada del pie de Charcot colapsado, inestable o complicado con úlcera y osteomielitis. En estos pies —donde la calidad ósea es pobre, la cicatrización lenta y el riesgo de amputación mayor ronda el 15–30 %— el éxito depende de la integración disciplinada de cirugía vascular, infectología, fijación interna en superconstructo (vigas intramedulares y placas plantares) y fijación externa circular estática o hexápoda.",
                "secciones": [
                    {
                        "h": "1. Evaluación preoperatoria avanzada y clasificación anatómica de Brodsky-Trepman",
                        "rotulos": ["Clasificación Brodsky 1–5", "Revascularización primero", "Control metabólico y renal"],
                        "puntos": [
                            "La planificación quirúrgica del pie de Charcot avanzado utiliza la clasificación anatómica de Brodsky (modificada por Trepman): Tipo 1 = mediopié (articulaciones tarsometatarsianas de Lisfranc y naviculocuneiformes, ~60 %, clásica deformidad en mecedora); Tipo 2 = retropié (subastragalina, talonavicular y calcaneocuboidea, ~30 %, muy inestable y larga en consolidar); Tipo 3A = tobillo tibiotalar (altísima inestabilidad en varo/valgo con riesgo rápido de ulceración maleolar); Tipo 3B = fractura patológica por avulsión de la tuberosidad posterior del calcáneo; Tipo 4 = afectación combinada múltiple; y Tipo 5 = antepié aislado.",
                            "La evaluación preoperatoria de R4 exige optimizar cuatro ejes ANTES de cualquier reconstrucción definitiva: 1) PERFUSIÓN ARTERIAL (palpar pulsos + Doppler de ondas trifásicas + índice dedo-brazo IDB >=0.7 o TcPO2 >=30–40 mmHg; si hay enfermedad arterial periférica significativa, la revascularización endovascular o bypass por cirugía vascular SIEMPRE precede a la cirugía ósea); 2) INFECCIÓN (descartar absceso plantar u osteomielitis activa con clínica, PCR/VSG, sonda al hueso y RM); 3) CONTROL METABÓLICO (HbA1c objetivo ideal <7.5–8 %, albúmina >=3.0 g/dL, vitamina D y función renal); y 4) ALINEACIÓN EN CARGA (radiografías AP, lateral y eje de calcáneo en bipedestación midiendo ángulo de Meary astrágalo-1.er MTT y ángulo de inclinación calcánea).",
                            "En el Charcot de mediopié colapsado, la medición clave en la radiografía lateral en carga es el ÁNGULO DE MEARY (normal 0° ± 4°, línea colineal del eje del astrágalo y del 1.er metatarsiano): valores negativos severos (ángulo roto hacia plantar >20°–30°) y un ángulo de inclinación calcánea invertido (<0°) confirman colapso en mecedora con alta probabilidad de ulceración refractaria.",
                            "Aunque históricamente se exigía esperar siempre al estadio III consolidado de Eichenholtz antes de operar, las tendencias contemporáneas respaldan la intervención TEMPRANA (en estadio I–II) cuando existe inestabilidad severa de tobillo (Brodsky 3A), subluxación progresiva irreductible en yeso de contacto total o piel en riesgo inminente de necrosis/ulceración sobre un maléolo o hueso prominente.",
                            "Todo paciente candidato a reconstrucción mayor de Charcot debe comprender el compromiso posoperatorio real: 8 a 12 semanas de descarga estricta, tiempos de consolidación que duplican los del paciente no diabético y necesidad de calzado ortopédico de por vida.",
                        ],
                        "figura": fig_png(
                            "inf-nb3-lisfranc.png",
                            "Reconstrucción del pie de Charcot de mediopié colapsado mediante vigas intramedulares largas en columna medial y lateral más placa plantar.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Reconstrucción interna en 'superconstructo': vigas intramedulares y placas plantares",
                        "rotulos": ["Vigas intramedulares (beaming)", "Placas plantares tensión", "Cuña correctora + Aquiles"],
                        "puntos": [
                            "En pies de Charcot avanzados SIN úlcera infectada activa (o tras erradicarla completamente en un primer tiempo), la reconstrucción interna basada en los cuatro principios del 'superconstructo' de Sammarco (extender la artrodesis a hueso sano, resecar cuña ósea para reducir sin tensión cutánea, emplear implantes máximos tolerados y posicionarlos en la zona de carga óptima) ofrece tasas de salvamento >85–90 %.",
                            "La técnica de VIGAS INTRAMEDULARES ('intramedullary beaming') consiste en introducir tornillos sólidos o canulados largos de gran diámetro (6.5 a 8.0 mm, sin cabeza o de compresión específica para Charcot) de forma retrógrada o anterógrada a lo largo de TODO el eje de las columnas del pie: 1) Viga de la COLUMNA MEDIAL (desde la cabeza del 1.er metatarsiano -> 1.ª cuña -> navicular -> cuerpo del astrágalo); 2) Viga de la 2.ª/3.ª columna; y 3) Viga de la COLUMNA LATERAL (4.° o 5.° metatarsiano -> cuboides -> calcáneo).",
                            "Ventajas biomecánicas de las vigas intramedulares: comparten carga axialmente a lo largo del eje óseo (menor estrés que placas dorsales), se colocan mediante incisiones pequeñas con mínimo despegamiento cutáneo y no sobresalen bajo la piel frágil del dorso del pie.",
                            "Complementar las vigas intramedulares con una PLACA BLOQUEADA PLANTAR O MEDIAL DE ALTO PERFIL (trabajando como verdadera banda de tensión en el lado convexo-plantar del arco, a diferencia de las placas dorsales que fallan por fatiga en compresión-tensión) multiplica la rigidez del superconstructo y reduce la rotura de implantes ('hardware failure', presente en ~15–25 % cuando se usan vigas delgadas aisladas).",
                            "Dos gestos quirúrgicos innegociables en toda reconstrucción de mediopié: 1) Alargamiento percutáneo del tendón de Aquiles (Hoke) o recesión del gastrocnemio para eliminar la fuerza deformante en equino; y 2) Resección en cuña biplanar (base medial y plantar) del ápex de la deformidad que acorta ligeramente la columna permitiendo cerrar la piel sin tensión y sin estirar los vasos plantares.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-charcot-avanzado.svg",
                            "Algoritmo reconstructivo integral en pie de Charcot avanzado: vigas/placas internas vs fijación externa circular y clavo TTC.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Fijación externa circular estática y hexápoda en Charcot infectado o ulcerado",
                        "rotulos": ["Indicación en úlcera/infección", "Sin metal dentro del foco", "Técnica en 2 tiempos / híbrida"],
                        "puntos": [
                            "Regla de seguridad absoluta: colocar grandes placas internas o vigas intramedulares a través de una úlcera plantar activa con osteomielitis conlleva tasas prohibitivas de infección profunda, aflojamiento séptico y amputación mayor.",
                            "En esos escenarios complejos (úlcera plantar infectada, osteomielitis activa, cobertura cutánea muy precaria, deformidad rígida extrema donde una corrección aguda acortaría excesivamente o comprometería el flujo arterial), el FIJADOR EXTERNO CIRCULAR (Ilizarov estático compresivo o hexápodo tipo Taylor Spatial Frame) es la herramienta salvadora de elección.",
                            "Ventajas únicas del fijador circular en el pie de Charcot ulcerado: 1) Permite realizar desbridamiento óseo radical de la osteomielitis, colocación de perlas de sulfato cálcico/PMMA con antibióticos y compresión estable de las artrodesis SIN dejar placas metálicas dentro del área infectada; 2) Permite acceso directo diario a la herida plantar (incluso aplicando terapia VAC entre los anillos) mientras el pie se mantiene rígidamente inmovilizado; y 3) En montajes hexápodos, permite corregir gradualmente pies en mecedora o equino-varos graves sin resecciones óseas masivas ni isquemia cutánea.",
                            "Muchos centros de referencia aplican hoy estrategias HÍBRIDAS o en DOS TIEMPOS: Tiempo 1 = desbridamiento de osteomielitis + biopsias óseas para 6 semanas de antibiótico dirigido + estabilización/corrección con fijador circular (o espaciador antibiótico) hasta cicatrización completa de la úlcera; Tiempo 2 = consolidación definitiva con el propio fijador o conversión a superconstructo interno (vigas/clavo TTC) una vez erradicada la infección.",
                            "Precaución vital con agujas y pines en diabéticos neuropáticos: debido a la insensibilidad dolorosa el paciente NO siente el dolor típico de una infección de pin; exige inspección visual estricta cada semana, pines recubiertos de hidroxiapatita para evitar aflojamiento en hueso osteopénico y educación meticulosa de la familia.",
                        ],
                        "figura": fig_png(
                            "proc-nb3-fijador-tibia.png",
                            "Estabilización externa circular que protege la reconstrucción y permite el manejo de heridas sin implantes internos en terreno infectado.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Charcot del retropié y tobillo (Brodsky 2 y 3A): artrodesis TTC y salvamento de astrágalo",
                        "rotulos": ["Inestabilidad extrema 3A", "Clavo retrógrado TTC", "Defecto masivo de astrágalo"],
                        "puntos": [
                            "El pie de Charcot del tobillo (Brodsky tipo 3A) es el subtipo con MAYOR tasa de ulceración maleolar y amputación mayor si se trata solo con yeso o férula, debido a los enormes momentos en varo/valgo que destruyen rápidamente el astrágalo y perforan la piel sobre el maléolo lateral o medial.",
                            "El tratamiento quirúrgico de elección en Brodsky 3A (y Brodsky 2 combinado con tobillo inestable) sin infección activa es la ARTRODESIS TIBIOTALOCALCÁNEA (TTC) utilizando un CLAVO INTRAMEDULAR RETRÓGRADO LARGO compresivo (que abarque hasta la diáfisis tibial media/proximal para distribuir cargas y evitar fractura por estrés en la punta del clavo, bloqueado proximal y distalmente en calcáneo y astrágalo), complementado frecuentemente con fijación anterior/lateral adicional y preparación meticulosa de ambas articulaciones (tibiotalar y subastragalina).",
                            "Cuando la destrucción neuropática ha colapsado o necrosado por completo el cuerpo del astrágalo (pérdida ósea masiva con acortamiento >2–3 cm), las dos opciones reconstructivas mayores son: 1) Artrodesis tibiocalcánea directa (resignando 2–3 cm de acortamiento compensado con plantilla, con tasas de consolidación mucho mayores en terreno de infección previa); o 2) Artrodesis TTC con interposición de aloinjerto estructural de cabeza femoral o ESFERA/CONO DE METAL TRABECULAR IMPRESO EN 3D atravesado por el clavo retrógrado (restaura longitud y altura, reservado estrictamente a pacientes sin infección activa).",
                            "El Charcot tipo 3B (fractura por avulsión de la tuberosidad posterior del calcáneo por tracción del tendón de Aquiles en hueso diabético osteopénico) amenaza directamente la piel posterior del talón por presión del fragmento desplazado: requiere reducción temprana y fijación potente con tornillos largos cruzados + placa posterior o banda de tensión + alargamiento del gastrocnemio/Aquiles para descargar el fragmento.",
                            "Incluso cuando en una radiografía de seguimiento de una artrodesis compleja de Charcot se forma una 'pseudoartrosis fibrosa estable' (unión fibrosa rígida sin migración del implante ni dolor ni úlceras), si el pie es plantígrado y estable el resultado clínico se considera un ÉXITO funcional y NO exige reoperación.",
                        ],
                        "figura": fig_png(
                            "inf-nb3-lisfranc.png",
                            "Alineación plantígrada estable de las columnas del pie y el retropié para distribuir presiones y prevenir ulceraciones.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "5. Manejo de complicaciones posoperatorias y cuándo optar por amputación transtibial",
                        "rotulos": ["Rotura de vigas/placas", "Reulceración y reactivación", "Criterios de amputación ética"],
                        "puntos": [
                            "La cirugía reconstructiva del pie de Charcot avanzado tiene tasas de complicaciones globales del 25–40 % (dehiscencia de herida, infección de pines, rotura o migración de tornillos/vigas y pseudoartrosis); anticiparlas y manejarlas con rapidez distingue a un centro de salvamento exitoso.",
                            "Si un paciente desarrolla rotura asintomática de un tornillo en un pie plantígrado ya consolidado o fibrosamente estable, basta observación; en cambio, la pérdida de corrección con reaparición de prominencia plantar o rotura con inestabilidad franca requiere revisión temprana antes de que reaparezca una úlcera infectada.",
                            "Un fenómeno poco reconocido pero real es la REACTIVACIÓN inflamatoria de Charcot en una articulación adyacente (ej. el tobillo tras fusionar el mediopié) o en el PIE CONTRALATERAL (ocurre en 20–30 % de los pacientes durante el periodo de descarga en una sola pierna!): protege siempre el pie contralateral con calzado terapéutico adecuado durante la rehabilitación.",
                            "Criterios honestos para recomendar AMPUTACIÓN TRANSTIBIAL primaria o de salvamento en lugar de reconstrucción heroica: 1) Isquemia arterial crítica NO revascularizable; 2) Infección necrosante o sepsis severa que amenaza la vida; 3) Destrucción masiva de hueso y almohadilla plantar irreconstructible en un paciente no adherente incapaz de cumplir descarga; y 4) Deseo informado del paciente (especialmente pacientes con múltiples cirugías fallidas que prefieren una sola amputación transtibial con prótesis rápida para volver a trabajar y caminar sin hospitalizaciones interminables).",
                            "Recordar que una amputación transtibial electiva bien ejecutada y protetizada en un paciente diabético controlado ofrece a menudo mejor calidad de vida que un pie salvado doloroso, inestable y crónicamente ulcerado.",
                        ],
                        "figura": fig_svg(
                            "r4-rec-charcot-avanzado.svg",
                            "Prevención de complicaciones mecánicas, protección del pie contralateral y criterios éticos de amputación transtibial.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Protocolo posoperatorio, bota CROW y unidad multidisciplinaria de salvamento",
                        "rotulos": ["Descarga 8–12 semanas", "Transición a bota CROW", "Unidad de pie diabético"],
                        "puntos": [
                            "La paciencia en la fase posoperatoria es sagrada en Charcot: los tiempos biológicos de consolidación ósea en pacientes con diabetes y neuropatía se multiplican por 1.5 a 2 veces respecto a pacientes sanos; mantener descarga estricta durante 8 a 12 semanas (verificando puentes óseos en radiografías y TC si hay duda) evita el fracaso temprano de los implantes.",
                            "Al confirmar estabilidad radiográfica se realiza una transición gradual protegida: primero carga progresiva en bota rígida CROW (Charcot Restraint Orthotic Walker, una bota bivalva moldeada a medida de contacto total) durante 2 a 4 meses, vigilando la temperatura cutánea diaria con termómetro infrarrojo (<2 °C de diferencia), antes de pasar definitivamente a calzado diabético extra-profundo con suela en balancín y plantillas trilaminares a medida.",
                            "La evidencia internacional demuestra que la creación de Unidades Multidisciplinarias de Salvamento de Pie Diabético ('Toe and Flow': cirugía ortopédica de pie/tobillo + cirugía vascular + endocrinología + infectología + podología/órtesis + nutrición) reduce las tasas de amputación mayor entre 50 % y 80 %.",
                            "El seguimiento podológico y ortopédico de por vida cada 2–3 meses (corte profesional de uñas, desbridamiento de hiperqueratosis, renovación anual de plantillas y revisión de calzado) es la medida más costo-efectiva para evitar la reulceración.",
                            "Educar al paciente y su familia en revisar ambos pies cada noche con espejo y consultar el MISMO DÍA ante calor, enrojecimiento o ampollas consolida todo el esfuerzo reconstructivo.",
                        ],
                        "figura": fig_png(
                            "inf-nb3-lisfranc.png",
                            "Cuidado integral a largo plazo: consolidación de columnas, transición con ortesis CROW y preservación bilateral.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario Charcot avanzado", "Estado tisular / infección", "Reconstrucción de elección", "Gesto obligado"],
                    "filas": [
                        ["Brodsky 1 (Mediopié) limpio", "Sin úlcera ni infección activa", "Vigas intramedulares + placa plantar", "Alargamiento de Aquiles + cuña correctora"],
                        ["Brodsky 1 ulcerado / infect.", "Úlcera plantar / osteomielitis", "Desbridar + fijador circular (o 2 tiempos)", "Sin placas internas en foco infectado"],
                        ["Brodsky 3A (Tobillo) limpio", "Inestabilidad severa varo/valgo", "Artrodesis TTC con clavo retrógrado largo", "Evaluar pérdida de astrágalo (cono/TC)"],
                        ["Isquemia irreconstruible / sepsis", "Inviable / fallo múltiple", "Amputación transtibial funcional", "Proteger pie contralateral (20–30 % riesgo)"],
                    ],
                },
                "banderas_rojas": [
                    "Implantar placas o vigas intramedulares internas directamente a través de una úlcera plantar infectada con osteomielitis activa: altísimo riesgo de infección profunda y amputación mayor.",
                    "Reconstruir quirúrgicamente un pie de Charcot sin haber confirmado previamente buena perfusión arterial (IDB/TcPO2/Doppler): necrosis cutánea masiva y fracaso de la herida.",
                    "Iniciar carga completa a las 4 semanas tras una artrodesis de Charcot como si fuera un paciente sano: provoca rotura precoz de vigas/placas y colapso del arco.",
                    "Olvidar proteger el pie contralateral durante las 12 semanas de descarga monopodal: 20–30 % de los pacientes desarrollan Charcot agudo en el otro pie.",
                ],
                "perlas": [
                    "Clasificación de Brodsky: Tipo 1 mediopié (~60 %), Tipo 2 retropié, Tipo 3A tobillo (máxima inestabilidad y riesgo de amputación), Tipo 3B avulsión de calcáneo.",
                    "Superconstructo moderno de mediopié limpio = vigas intramedulares largas (6.5–8 mm) en columna medial y lateral + placa bloqueada plantar + alargamiento de Aquiles.",
                    "En pie de Charcot con úlcera infectada u osteomielitis activa, el fijador externo circular (Ilizarov o hexápodo) estabiliza y corrige sin dejar metal en el foco infectado.",
                    "Una unión fibrosa rígida sin migración del implante, indolora, sin úlceras y en posición plantígrada se considera un éxito clínico funcional en pie de Charcot.",
                    "El modelo multidisciplinario 'Toe and Flow' (ortopedia + cirugía vascular + infectología + endocrinología) reduce las amputaciones mayores entre 50 % y 80 %.",
                ],
            },
            "guion": {
                "entrada": "Salvar un pie de Charcot avanzado con colapso en mecedora, úlcera crónica o inestabilidad grave del tobillo es una de las batallas más gratificantes de la cirugía reconstructiva moderna. Hoy vas a dominar cómo evaluar la perfusión y la infección antes de operar, cuándo elegir vigas intramedulares y placas plantares frente a un fijador externo circular y cómo lograr un pie plantígrado duradero que evite la amputación.",
                "puentes": [
                    "Empecemos ordenando los patrones anatómicos con la clasificación de Brodsky y los cuatro ejes obligatorios de evaluación preoperatoria.",
                    "Entremos al superconstructo interno en pies limpios: cómo las vigas intramedulares en ambas columnas y las placas plantares resisten cargas neuropáticas extremas.",
                    "Ahora resolvamos el escenario más difícil: el pie de Charcot ulcerado o con osteomielitis activa, donde el fijador externo circular y los protocolos en dos tiempos brillan.",
                    "Subamos al retropié y el tobillo (Brodsky 3A y 3B): el papel del clavo retrógrado tibiotalocalcáneo y cómo reconstruir la pérdida masiva del astrágalo.",
                    "Analicemos las complicaciones mecánicas, el riesgo del pie contralateral y los criterios éticos para indicar una amputación transtibial cuando el salvamento no conviene al paciente.",
                    "Cerramos con la paciencia obligatoria en la descarga, la transición con bota CROW y el impacto real de las unidades multidisciplinarias de salvamento.",
                ],
                "cierre": "Llévate esta hoja de ruta: primero perfusión y control de infección, nunca metal interno dentro de una úlcera infectada, combina vigas con placas plantares y alargamiento de Aquiles en pies limpios, usa fijador circular en terreno séptico y protege siempre el pie contralateral. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "IWGDF Guidelines on Diagnosis and Treatment of Active Charcot Neuro-Osteoarthropathy (2023)", "u": "https://pubmed.ncbi.nlm.nih.gov/37221920/"},
                {"t": "Sammarco VJ — Superconstructs in the Treatment of Charcot Foot Deformity (Foot Ankle Clin 2009)", "u": "https://pubmed.ncbi.nlm.nih.gov/19712882/"},
                {"t": "Wukich DK et al. — Outcomes of Charcot Foot Reconstruction with Internal vs External Fixation (Foot Ankle Int / JBJS)", "u": "https://pubmed.ncbi.nlm.nih.gov/25225461/"},
                {"t": "AAOS / OrthoInfo — Diabetic (Charcot) Foot Reconstruction", "u": "https://orthoinfo.aaos.org/en/diseases--conditions/diabetic-charcot-foot/"},
            ],
            "tarjetas": [
                card("¿Qué región anatómica corresponde a los tipos 1, 2, 3A y 3B de la clasificación de Brodsky del pie de Charcot?", "Tipo 1: mediopié (~60 %); Tipo 2: retropié (ST/TN/CC); Tipo 3A: tobillo tibiotalar; Tipo 3B: fractura por avulsión del calcáneo posterior."),
                card("¿Qué subtipo anatómico de Brodsky conlleva el mayor riesgo de inestabilidad grave, ulceración maleolar y amputación sin cirugía?", "Brodsky Tipo 3A (articulación tibiotalar del tobillo), que suele requerir artrodesis TTC temprana."),
                card("¿Qué ángulo en la radiografía lateral en carga cuantifica el colapso del arco en el Charcot de mediopié?", "El ángulo de Meary (eje astrágalo–1.er metatarsiano, normal 0° ± 4°; valores plantares severos confirman pie en mecedora)."),
                card("¿Cuál es la técnica de 'vigas intramedulares' (beaming) en la reconstrucción de Charcot de mediopié limpio?", "Inserción de tornillos largos de gran calibre (6.5–8 mm) a través de toda la columna medial (1.er MTT -> astrágalo) y lateral (4.°/5.° MTT -> calcáneo), frecuentemente reforzados con placa plantar."),
                card("¿Por qué una placa bloqueada PLANTAR o medial es biomecánicamente superior a una placa dorsal aislada en el mediopié de Charcot?", "Porque actúa como banda de tensión en el lado plantar-convexo del arco colapsado, resistiendo mucho mejor la fatiga y rotura del implante."),
                card("¿Cuándo está indicado un fijador externo circular (Ilizarov o hexápodo) en lugar de fijación interna primaria en el pie de Charcot?", "Cuando existe úlcera plantar activa, osteomielitis reciente/activa, cobertura cutánea precaria o deformidad rígida severa que requiere corrección gradual."),
                card("¿Cuál es el implante estándar de elección para la artrodesis tibiotalocalcánea (TTC) en un Charcot de tobillo (Brodsky 3A) sin infección?", "Clavo intramedular retrógrado largo compresivo que alcance la diáfisis tibial (evitando concentradores de estrés en la tibia distal)."),
                card("¿Qué riesgo particular tiene el pie CONTRALATERAL durante el periodo de descarga de 12 semanas tras reconstruir un pie de Charcot?", "Entre 20 % y 30 % de los pacientes desarrollan Charcot agudo en el pie contralateral por sobrecarga monopodal; exige calzado protector obligatorio."),
                card("¿Por qué el resultado de una 'unión fibrosa rígida estable' en posición plantígrada se considera un éxito clínico en Charcot?", "Porque si el pie es estable, indoloro, calzable y libre de úlceras o migración de implantes, cumple el objetivo supremo de evitar amputación sin requerir reoperación."),
                card("¿Qué es una bota CROW y en qué fase posoperatoria del pie de Charcot se utiliza?", "Charcot Restraint Orthotic Walker: bota bivalva rígida moldeada a medida de contacto total utilizada durante 2–4 meses como transición hacia el calzado diabético definitivo."),
                card("¿Qué porcentaje aproximado de reducción de amputaciones mayores logra el modelo multidisciplinario 'Toe and Flow'?", "Reducción del 50 % al 80 % de amputaciones mayores al integrar ortopedia, cirugía vascular, infectología y endocrinología."),
                card("¿Cuál es el plazo habitual de descarga estricta tras una reconstrucción ósea mayor en un paciente con Charcot diabético?", "De 8 a 12 semanas (1.5 a 2 veces más prolongado que en pacientes no diabéticos) antes de iniciar carga progresiva en bota CROW."),
            ],
            "preguntas": [
                preg("Un paciente diabético de 61 años con pie de Charcot de mediopié (Brodsky 1) presenta deformidad rígida en mecedora y una úlcera plantar de 3 cm sobre el cuboides con osteomielitis activa confirmada en RM y buena perfusión arterial (IDB 0.86). ¿Cuál es la estrategia reconstructiva más segura?", ["Desbridamiento radical del hueso infectado + antibiótico dirigido + estabilización/corrección con fijador externo circular (Ilizarov/hexápodo) evitando colocar placas/vigas internas dentro del foco séptico (o protocolo en 2 tiempos)", "Colocar vigas intramedulares y placa plantar directamente a través de la úlcera purulenta hoy mismo", "Indicar únicamente plantillas blandas sin descargar ni desbridar", "Amputación transfemoral inmediata sin intentar salvamento"], 0, "En terreno ulcerado con osteomielitis activa, la fijación externa circular (o estrategia en dos tiempos) permite desbridar, corregir y cicatrizar sin contaminar grandes implantes internos."),
                preg("En un pie de Charcot de mediopié consolidado en mecedora SIN infección ni úlcera activa (buena perfusión), ¿qué combinación interna sigue fielmente el concepto de 'superconstructo'?", ["Alargamiento percutáneo de Aquiles + resección en cuña biplanar + vigas intramedulares largas (6.5–8 mm) en columnas medial y lateral + placa bloqueada plantar/medial", "Dos agujas de Kirschner lisas de 1.6 mm sin alargar el Aquiles", "Placa dorsal de minifragmentos de 2.4 mm limitada solo a la 1.ª TMT", "Exostectomía simple dejando inestabilidad grosera de todo el mediopié"], 0, "Combinar vigas largas que abarcan hueso sano + placa plantar en banda de tensión + alargamiento de Aquiles maximiza la supervivencia mecánica."),
                preg("Un paciente diabético con Charcot de tobillo (Brodsky 3A) presenta inestabilidad severa en varo de 28° con piel lateral muy tensa sobre el maléolo lateral (sin úlcera aún y buena perfusión). ¿Por qué el yeso de contacto total solo suele fracasar en este subtipo y cuál es el tratamiento de elección?", ["Porque el tobillo soporta enormes brazos de palanca en varo/valgo que ulceran rápidamente el maléolo; el tratamiento de elección es artrodesis tibiotalocalcánea (TTC) con clavo retrógrado largo", "Porque Brodsky 3A afecta solo a los dedos menores", "Porque el yeso está contraindicado en diabetes", "Debe tratarse con prótesis total de tobillo no cementada"], 0, "Brodsky 3A es el subtipo más inestable (y la prótesis de tobillo está absolutamente contraindicada en Charcot); la artrodesis TTC con clavo largo salva el pie."),
                preg("Antes de programar cualquier reconstrucción ósea en un paciente con pie de Charcot avanzado cuyo índice tobillo-brazo (ITB) fue 1.45, ¿qué evaluación vascular obligatoria debes completar?", ["Medir índice dedo-brazo (IDB), curvas Doppler arteriales o TcPO2 (y angiografía/revascularización previa por cirugía vascular si existe isquemia oculta)", "Asumir perfusión excelente porque 1.45 es superior a 1.0", "Solo pedir una radiografía simple de tórax", "Suspender toda cirugía por calcificación arterial sin estudiar más"], 0, "Un ITB >1.3 en diabéticos refleja calcificación medial de Mönckeberg y puede enmascarar isquemia crítica; el IDB/TcPO2 revela la perfusión real."),
                preg("En una fractura patológica por avulsión de la tuberosidad posterior del calcáneo en un diabético neuropático (Brodsky 3B) con fragmento desplazado 2 cm hacia superior presionando la piel posterior del talón, ¿cuál es la prioridad quirúrgica?", ["Reducción temprana y fijación potente del fragmento + alargamiento del gastrocnemio/Aquiles para descomprimir la piel posterior y evitar necrosis rápida del talón", "Observar 4 semanas con bota para ver si baja solo", "Resecar todo el calcáneo", "Aplicar calor local sobre el talón"], 0, "La presión del fragmento posterior avulsionado necrosa la piel del talón en horas/días si no se descomprime y fija descargando el tríceps sural."),
                preg("A los 10 meses de una reconstrucción compleja de Charcot de mediopié, el paciente camina sin dolor ni úlceras con su calzado diabético y el pie está completamente plantígrado y estable al examen físico, aunque en la TC persiste una línea parcial de 'unión fibrosa' en la columna lateral sin migración ni rotura de implantes. ¿Cuál es la conducta apropiada?", ["Considerarlo un éxito clínico funcional y continuar seguimiento conservador con calzado terapéutico sin reoperar innecesariamente", "Reoperar de urgencia para retirar todo y amputar", "Colocar un fijador circular por 12 meses más", "Suspender el calzado diabético"], 0, "En neuroartropatía de Charcot, un pie plantígrado, estable, indoloro y libre de úlceras con unión fibrosa rígida cumple plenamente el objetivo clínico."),
                preg("Durante las 10 semanas de descarga estricta tras operar un pie de Charcot derecho, ¿qué cuidado específico es indispensable respecto al pie IZQUIERDO?", ["Proteger el pie izquierdo con calzado diabético adecuado e inspección térmica diaria, pues 20–30 % desarrollan Charcot agudo contralateral por sobrecarga monopodal", "Dejar que camine descalzo con el pie izquierdo en casa", "No revisar el pie izquierdo hasta que consolide el derecho", "Inmovilizar ambos pies con yeso bilateral de rutina"], 0, "El pie contralateral soporta el 100 % de la carga durante la rehabilitación y presenta alto riesgo de desencadenar un Charcot agudo si no se protege."),
                preg("¿Qué dispositivo ortésico se utiliza típicamente durante 2 a 4 meses como puente seguro entre la fase de descarga posoperatoria y el calzado diabético definitivo en un pie de Charcot reconstruido?", ["Bota rígida bivalva moldeada a medida de contacto total (bota CROW)", "Sandalia plana abierta", "Tobillera elástica de neopreno", "Zapato de tacón alto"], 0, "La bota CROW redistribuye uniformemente las presiones plantares y protege la fusión recién consolidada durante el retorno progresivo a la marcha."),
            ],
            "caso": {
                "titulo": "Pie de Charcot avanzado ulcerado con osteomielitis de cuboides",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a un paciente diabético de 61 años (HbA1c 7.6 %, neuropatía severa, IDB 0.88 con ondas trifásicas) con pie de Charcot avanzado de mediopié (Brodsky 1) colapsado en mecedora (ángulo de Meary -28°). Presenta una úlcera plantar de 3×2.5 cm justo debajo del cuboides luxado hacia plantar, con prueba de sonda al hueso positiva y RM que confirma osteomielitis focal del cuboides y base del 4.°–5.° metatarsianos. ¿Cuál es la estrategia reconstructiva correcta?",
                        "opciones": [
                            {"t": "Desbridamiento radical del hueso infectado (toma de biopsias óseas profundas para 6 semanas de antibiótico dirigido), alargamiento de Aquiles y corrección/estabilización con fijador externo circular (sin dejar placas internas dentro de la úlcera infectada)", "ok": True, "ir": "n2", "fb": "Estrategia ortoplástica impecable: erradica la osteomielitis, corrige el colapso en mecedora y permite vigilar y curar la herida plantar sin riesgo de biofilm sobre placas internas."},
                            {"t": "Colocar inmediatamente vigas intramedulares y una placa plantar bloqueada a través de la úlcera infectada", "ok": False, "ir": "n1", "fb": "Error de altísimo riesgo: implantar material interno masivo en un foco de osteomielitis abierta conduce casi siempre a infección profunda y amputación transtibial."},
                            {"t": "Indicar amputación transtibial directa sin ofrecer salvamento pese a tener perfusión excelente (IDB 0.88) y hueso reconstruible", "ok": False, "ir": "n1", "fb": "Injustificado de entrada: con buena perfusión arterial y osteomielitis focal desbridable, la reconstrucción circular logra tasas de salvamento >80–85 %."},
                        ],
                    },
                    "n2": {
                        "texto": "Tres meses después del desbridamiento y corrección con el fijador externo circular, la úlcera plantar cerró completamente, la PCR es normal y la TC muestra fusión sólida del mediopié en posición plantígrada. Retiras el fijador en quirófano. ¿Cuál es el protocolo correcto de transición a la marcha para evitar reulceración o reactivación contralateral?",
                        "opciones": [
                            {"t": "Pasar a carga progresiva protegida con bota CROW moldeada a medida durante 2–3 meses (protegiendo también el pie contralateral y vigilando temperatura cutánea diaria) antes de transicionar a calzado diabético extra-profundo en balancín de por vida", "ok": True, "ir": "fin", "fb": "Manejo integral perfecto: protege la consolidación madura, evita picos de presión plantar y previene el Charcot contralateral."},
                            {"t": "Autorizar caminata libre con tenis comunes desde la mañana siguiente sin ortesis", "ok": False, "ir": "n2", "fb": "Alto riesgo de fractura por estrés en los orificios de pines o reactivación inflamatoria del arco recién fusionado."},
                            {"t": "Dar de alta definitiva sin seguimiento podológico porque la herida ya cerró", "ok": False, "ir": "n2", "fb": "La tasa de reulceración diabética supera el 40 % al año si se abandona el calzado terapéutico y el seguimiento multidisciplinario."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con la transición en bota CROW y seguimiento trimestral en la unidad de pie diabético, el paciente conserva ambos pies plantígrados, camina diariamente con su calzado terapéutico y permanece libre de úlceras y amputación a los 2 años.",
                    },
                },
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r4_block(2, lessons)
    print("OK: tyo-r4-b2.json guardado (5 temas + pósteres SVG + lote en tyo.json).")


if __name__ == "__main__":
    main()
