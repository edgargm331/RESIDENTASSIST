"""Generador de TyO R4 Bloque 3: Cirugía Avanzada de Columna, Pelvis y Oncología.
Produce apps/study/galeria/tyo-r4-b3.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r4_helpers import card, fig_png, fig_svg, preg, save_r4_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r4-adv-columna-osteotomias",
        "Deformidades complejas del adulto: osteotomías Schwab, anclaje pélvico y prevención PJK",
        "Ponte (5°–10°/niv) · PSO (25°–35°) · VCR (40°–60°) · Tornillos S2AI · Prevención PJK/PJF",
        [
            ("Osteotomías Schwab", "Grado 2 (Ponte/SPO): reseca elementos post., disco móvil, 5°–10°/niv · Grado 3 (PSO): cuña 3 columnas, 25°–35°", "Grado 5–6 (VCR): resección vertebral completa para cifosis angular aguda o hemivértebra rígida (máximo riesgo neurológico y sangrado)."),
            ("Fijación Pélvica", "Fusiones largas >=5 niveles a S1 requieren soporte anterior L5-S1 (ALIF/TLIF) + tornillos pélvicos S2AI o ilíacos", "S2AI entra 1 mm inf/lat al foramen S1 dorsal, cruza articulación SI hacia escotadura ciática: en línea con barra y menos prominente."),
            ("Prevención PJK/PJF", "Metas sagitales ajustadas por EDAD (evitar sobrecorregir ancianos), preservar ligamentos supra/interespinoso en UIV", "Optimizar densidad ósea preop (teriparatida/romosozumab si DEXA <-2.5 o TC <110 UH) y usar transición flexible proximal (ganchos/bandas)."),
            ("Seguridad MEP/Sangre", "TXA bolo + infusión, cell saver, barras satelitales (3–4 barras en PSO) y checklist ante caída MEP >50 %", "Ante caída MEP: detener cirugía, subir PAM >85–90 mmHg, revisar Hb/temperatura y aflojar la corrección si persiste."),
        ],
        nota="La osteotomía de sustracción pedicular (PSO) requiere soporte de 3 o 4 barras (barras satelitales) para reducir la rotura de barras por fatiga de ~25 % a <5 %.",
    )
    write_clinical_svg(
        "r4-adv-revision-columna",
        "Cirugía de revisión de columna y complicaciones mayores posoperatorias",
        "Pseudoartrosis · Falla de implantes · Lesión dural · Infección profunda · Déficit neurológico",
        [
            ("Pseudoartrosis", "Dolor axial recurrente >6–12 m + rotura de barras/halos en tornillos -> confirmar con TC de cortes finos", "Revisión exige descartar infección oculta (C. acnes / S. epidermidis), aportar soporte intersomático 360°, injerto autólogo/BMP-2 selectivo y mayor rigidez."),
            ("Falla Implantes", "Aflojamiento distal S1 -> añadir S2AI + ALIF/TLIF · Tornillo pedicular mal colocado con déficit -> revisión inmediata", "En hueso osteoporótico: tornillos de mayor diámetro/longitud, trayectoria cortical o tornillos fenestrados aumentados con PMMA."),
            ("Lesión Dural / LCR", "Reparación primaria hermética 6-0/7-0 + parche/sellante + Valsalva + cierre fascial estanco sin drenaje a succión", "Pseudomeningocele sintomático o fístula cutánea de LCR (riesgo meningitis): reexploración y cierre definitivo o derivación lumbar temporal."),
            ("Déficit / Infección", "Déficit motor agudo posop: RM urgente (descartar hematoma epidural) o TC (tornillo medial) y reexploración inmediata", "Infección profunda temprana (<3 m): desbridamiento radical, 5 cultivos, RETENER instrumentación estable + lavado + antibiótico dirigido + vancomicina tópica."),
        ],
        nota="En una infección profunda temprana de columna instrumentada, NO retires los tornillos estables: perderías la estabilidad provocando colapso neurológico y pseudoartrosis.",
    )
    write_clinical_svg(
        "r4-adv-secuelas-pelvis",
        "Secuelas de trauma pélvico y acetabular: osteotomías y ATC compleja post-acetábulo",
        "Mala unión / no unión pélvica · Artrosis postraumática · Hardware retenido · Osificación heterotópica",
        [
            ("Secuelas Anillo", "Mala unión pélvica (discrepancia >1.5–2 cm, dolor al sentarse por isquion prominente, lumbalgia SI o dispareunia)", "Cirugía en 3 tiempos (anterior-posterior-anterior) de altísima morbilidad reservada a incapacidad severa; en dolor SI puro valorar artrodesis SI."),
            ("ATC Post-Acetábulo", "Desafíos: fibrosis masiva, placas/tornillos retenidos, defecto columna/pared posterior, OH (Brooker III–IV) y riesgo ciático", "Descartar SIEMPRE infección oculta (VSG/PCR/aspirado) antes de implantar la prótesis definitiva."),
            ("Manejo Hardware", "Regla de oro: NO retirar placas antiguas bien fijas si NO interfieren con el fresado acetabular ni están infectadas", "Retirar solo los tornillos intraarticulares/prominentes que bloquean el fresado (o fresar a través de titanio) ahorrando tiempo y sangrado."),
            ("Reconstrucción Copa", "Usar copas altamente porosas trabeculares + autoinjerto de la cabeza femoral resecada (en defectos de pared/techo) + tornillos", "Si existe falta de unión transversa o de columna posterior: fijar primero con placa posterior o usar construcción cup-cage + doble movilidad."),
        ],
        nota="Al convertir una fractura acetabular previa a ATC, el autoinjerto estructural de la propia cabeza femoral resecada es el injerto perfecto para reconstruir la pared posterior.",
    )
    write_clinical_svg(
        "r4-adv-pelvis-oncologica",
        "Cirugía oncológica compleja, pelvis oncológica (Enneking-Dunham) e impresión 3D",
        "Resecciones pélvicas I–IV · Prótesis impresas en 3D · Sarcomas recurrentes locales",
        [
            ("Enneking-Dunham", "Tipo I: ala ilíaca · Tipo II: periacetabular (mayor reto) · Tipo III: ramas isquiopúbicas · Tipo IV: sacro (H: fémur prox.)", "Tipo I y III aisladas suelen conservar excelente marcha sin megaprótesis; Tipo II (acetábulo) define la reconstrucción de cadera."),
            ("Prótesis 3D Custom", "Impresión 3D en titanio poroso trabecular a partir de TC de cortes finos + guías de corte personalizadas (PSI)", "Logra ajuste exacto al ilion/sacro remanente con orificios pre-orientados para tornillos sacros/ilíacos y copa de doble movilidad."),
            ("Alternativas Tipo II", "Prótesis en 'cono de helado' (ice-cream cone), artrodesis iliofemoral o transposición/cadera colgante ('hip transposition')", "En pelvis oncológica la tasa de infección profunda alcanza 20–35 %: exige cierres musculares amplios, control de sangrado y equipo experto."),
            ("Sarcoma Recurrente", "La recurrencia local de un sarcoma óseo o blando exige re-estadificación completa (TC tórax + RM) y comité multidisciplinario", "Si no hay metástasis irresecables: re-escisión con margen amplio (frecuentemente con colgajo libre o amputación/hemipelvectomía externa)."),
        ],
        nota="En resecciones pélvicas oncológicas, las guías de corte 3D (PSI) o navegación intraoperatoria reducen drásticamente los márgenes positivos intralesionales.",
    )
    write_clinical_svg(
        "r4-adv-paliativos-ortopedicos",
        "Cuidados paliativos ortopédicos: estabilización rápida, dolor y calidad de vida",
        "Metástasis óseas y espinales · Expectativa de vida (PATHFx/SORG) · Carga inmediata · Ética",
        [
            ("Objetivo Paliativo", "Alivio inmediato del dolor mecánico, preservación de la marcha/transferencias y facilidad de enfermería SIN cirugías fútiles", "Toda fijación paliativa debe permitir CARGA INMEDIATA y durar más que la expectativa de vida estimada del paciente."),
            ("Estimación Pronóstica", "Herramientas validadas (PATHFx, SORG, Katagiri): >4–6 semanas para fijación simple en MI; >3–6 meses para prótesis/columna compleja", "En expectativa de días a pocas semanas: evitar quirófano -> órtesis cómoda, RT paliativa dosis única (8 Gy) y opioides/cuidados paliativos."),
            ("Columna Paliativa", "MIS (tornillos pediculares percutáneos) + cifoplastia/descompresión tubular mínima + SBRT reducen estancia y sangrado", "Permiten reiniciar quimioterapia o inmunoterapia sistémica en 1–2 semanas en lugar de esperar cicatrización de heridas abiertas extensas."),
            ("Hueso Largo / Pelvis", "Harrington modificado percutáneo (tornillos trípode + cemento en acetábulo) · Clavos largos cementados · Hemiartroplastia", "Comunicación compasiva con paciente y familia sobre metas reales: dignidad, control del dolor y tiempo valioso en casa."),
        ],
        nota="En oncología paliativa ortopédica, la cirugía mínimamente invasiva que permite volver a casa sin dolor en 48 horas vale infinitamente más que una reconstrucción heroica de 8 horas.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Deformidades complejas de columna en el adulto
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-adv-columna-deformidades-adulto",
            "titulo": "Deformidades complejas de columna en el adulto",
            "anio": "R4",
            "bloque": 3,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Osteotomías Schwab (Ponte, PSO, VCR), fijación espinopélvica S2AI y prevención de PJK/PJF",
            "minutos": 19,
            "preguntaInicial": "Evalúas a un paciente de 66 años con espalda plana fija posfusión L2-S1 (PI 62°, LL 14°, SVA +13 cm, PT 36°): ¿por qué una osteotomía de Ponte (Schwab grado 2) es insuficiente en un segmento ya fusionado, qué osteotomía logra 30° de corrección en un solo nivel y qué configuración de barras y anclaje distal minimiza la rotura de barras y la cifosis de unión proximal?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La cirugía de deformidad espinal compleja del adulto (ASD) representa la cúspide técnica de la cirugía de columna vertebral, combinando reconstrucciones de tres columnas, anclajes espinopélvicos y manejo perioperatorio de alto riesgo. Al nivel R4 debes ir más allá de conocer las fórmulas del balance sagital (PI = PT + SS): debes dominar la selección y ejecución de las osteotomías de Schwab (grados 1 a 6), las técnicas de fusión lumbopélvica con tornillos S2AI y barras satelitales, la optimización metabólica ósea preoperatoria y las estrategias basadas en evidencia para prevenir la falla de la unión proximal (PJK/PJF).",
                "secciones": [
                    {
                        "h": "1. Metas de alineación ajustadas por edad y algoritmo de osteotomías de Schwab",
                        "rotulos": ["Alineación ajustada a edad", "Schwab Grados 1–6", "Ponte vs PSO vs VCR"],
                        "puntos": [
                            "Un avance transformador en la cirugía moderna de deformidad del adulto (Lafage et al., ISSG) es el reemplazo de metas sagitales rígidas únicas por METAS AJUSTADAS A LA EDAD: mientras un paciente de 45 años requiere PI − LL <5° y SVA <2–3 cm, un adulto mayor de 75 años funciona mejor y sufre drásticamente menos cifosis de unión proximal (PJK) con metas más fisiológicas para su edad (PI − LL ~10°–15°, PT ~25° y SVA ~4–6 cm), evitando la sobrecorrección excesiva.",
                            "La clasificación de osteotomías espinales de Schwab (grados 1 a 6) ordena progresivamente el poder de corrección y la morbilidad quirúrgica: Grado 1 (facetectomía parcial inferior, ~3°–5°/nivel); Grado 2 (osteotomía de Ponte o Smith-Petersen: resección completa de facetas bilaterales, ligamento amarillo y apófisis espinosa -> aporta ~5°–10° de lordosis por nivel, PERO requiere un disco anterior móvil capaz de abrirse al cerrar atrás); Grado 3 (osteotomía de sustracción pedicular o PSO: cuña posterior de cierre de tres columnas a través de los pedículos y cuerpo vertebral hasta la cortical anterior intacta como bisagra -> aporta ~25°–35° de lordosis en un solo nivel, ideal en segmentos rígidos ya fusionados).",
                            "Grado 4 (PSO extendida resecando también el disco y platillo craneal, ~35°–40°); Grado 5 (resección de columna vertebral o VCR: resección completa de un cuerpo vertebral + ambos discos adyacentes + elementos posteriores, corrigiendo 40°–60° en deformidades angulares severas biplanares o hemivértebras rígidas); y Grado 6 (VCR multinivel).",
                            "Las osteotomías de tres columnas (PSO y VCR) conllevan tasas de complicaciones mayores del 30–50 % (sangrado masivo, déficit neurológico 5–10 % y pseudoartrosis/rotura de barras); por ello, cuando los discos anteriores conservan movilidad, las técnicas circunferenciales menos mórbidas —como liberación del ligamento longitudinal anterior (ACR) vía lateral (LLIF) o ALIF hiperlordótico en L4-S1 combinados con osteotomías de Ponte posteriores— alcanzan grandes correcciones sagitales con menor pérdida sanguínea.",
                            "Al realizar una PSO lumbar (habitualmente en L3 o L4, debajo del cono medular para máxima seguridad neurológica y brazo de palanca óptimo sobre el SVA), es obligatorio crear una gran laminectomía central y foraminotomía común que aloje juntas la raíz superior e inferior sin pinzarlas al cerrar la cuña.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pso.png",
                            "Osteotomía de sustracción pedicular lumbar (PSO, Schwab grado 3) con cierre en cuña posterior y anclaje espinopélvico largo.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Técnica de fijación espinopélvica (S2AI), soporte anterior y construcciones multibarra",
                        "rotulos": ["Tornillos S2AI", "Soporte intersomático L4-S1", "Barras satelitales (3–4 barras)"],
                        "puntos": [
                            "Toda fusión larga de deformidad que abarca >=5 niveles y termina en S1 somete a los tornillos sacros a enormes fuerzas de arrancamiento y flexión en voladizo (tasa histórica de pseudoartrosis en L5-S1 del 20–40 % sin anclaje pélvico).",
                            "El estándar de oro actual de fijación pélvica son los tornillos S2 ALAR-ILÍACOS (S2AI): su punto de entrada se localiza 1 mm inferior y 1 mm lateral al borde inferior del foramen dorsal de S1 (equidistante entre los forámenes S1 y S2), dirigiéndose ~40° lateral y ~20°–30° caudal cruzando la articulación sacroilíaca hacia el hueso denso justo por encima de la escotadura ciática mayor (vista fluoroscópica 'teardrop' o lágrima ilíaca).",
                            "Ventajas decisivas de S2AI frente a los tornillos ilíacos clásicos (de la EIPS): cruzan tres corticales logrando mayor resistencia al arrancamiento, quedan perfectamente alineados en línea recta con los tornillos de S1 y L5 (sin necesidad de conectores laterales desplazados), requieren menor disección muscular y tienen mínima prominencia subcutánea dolorosa.",
                            "Complementar los tornillos S2AI con soporte intersomático anterior (ALIF o TLIF lordóticos en L5-S1 y L4-L5, niveles que concentran ~65 % de la lordosis lumbar fisiológica) sella la fusión lumbosacra con tasas de éxito >95 %.",
                            "En cualquier nivel donde se haya ejecutado una PSO o VCR (donde las barras soportan ciclos extremos de fatiga hasta que consolida el cuerpo vertebral), colocar BARRAS ACCESORIAS O SATELITALES (configuración de 3 o 4 barras puenteando la osteotomía, con barras de cobalto-cromo de 5.5–6.0 mm o barras pre-contorneadas a medida específicas para el paciente) reduce drásticamente la tasa de rotura de barras de ~20–25 % a <5 %.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-columna-osteotomias.svg",
                            "Clasificación de osteotomías de Schwab, técnica de tornillos S2AI y protocolo integral de prevención de PJK/PJF.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Prevención avanzada de la cifosis y falla de la unión proximal (PJK y PJF)",
                        "rotulos": ["Espectro PJK vs PJF", "Optimización ósea anabólica", "Bandas de transición proximal"],
                        "puntos": [
                            "La cifosis de la unión proximal (PJK: ángulo sagital entre platillo inferior de la UIV y platillo superior de UIV+2 >=10° y >=10° mayor que el preoperatorio) aparece en 20–40 % de las fusiones largas del adulto; cuando cursa con fractura por compresión vertebral, subluxación, arrancamiento de tornillos o compresión medular/déficit neurológico se convierte en FALLA DE LA UNIÓN PROXIMAL (PJF), la causa #1 de reoperación temprana no planeada.",
                            "Factores de riesgo modificables más potentes para PJF: 1) Osteoporosis no tratada (unidades Hounsfield en TC de L1 <110–120 UH o DEXA T-score <=-2.5); 2) Sobrecorrección agresiva del balance sagital en pacientes ancianos; 3) Fusión terminada en una zona de transición cifótica (ápex dorsal o T12-L1); y 4) Destrucción iatrogénica de la banda de tensión posterior (ligamentos supraespinoso/interespinoso y cápsulas facetarias) sobre la UIV.",
                            "Estrategia preventiva multimodal en R4 (reducción demostrada de PJF): 1) Prehabilitación ósea con agentes ANABÓLICOS (teriparatida, abaloparatida o romosozumab iniciados 3–6 meses ANTES de la cirugía y continuados 12–18 meses, mejorando significativamente la fuerza de agarre de los tornillos y la fusión); 2) Planificar metas de PI-LL ajustadas a la edad (sin sobrecorregir); 3) Preservar intactos el ligamento supraespinoso/interespinoso y las facetas entre UIV y UIV+1; y 4) Suavizar la transición de rigidez proximal ('soft landing') mediante ganchos de apófisis transversa en UIV, bandas sublaminares/espinosas de polietileno ('tethers') hacia UIV+1/UIV+2 y/o vertebroplastia profiláctica en UIV y UIV+1 en hueso severamente osteoporótico.",
                            "Selección estratégica de la vértebra instrumentada superior (UIV): elegir columna torácica baja (T9–T10, donde las costillas verdaderas/falsas dan estabilidad) cuando la cifosis torácica es normal y no hay deformidad torácica alta; escalar a columna torácica alta (T2–T4) cuando existe hipercifosis torácica >45°–50°, curva torácica estructural u osteoporosis severa con alto riesgo de colapso en T10.",
                            "A diferencia de la PJK leve asintomática (que suele estabilizarse y solo se observa), toda PJF con déficit neurológico, dolor mecánico intratable o inestabilidad progresiva exige revisión con extensión proximal a columna torácica alta y descompresión medular.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pso.png",
                            "Alineación sagital equilibrada ajustada por edad con fijación distal pélvica y protección de la unión proximal.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Control hemostático masivo y protocolo intraoperatorio ante pérdida de MEP",
                        "rotulos": ["TXA en dosis altas + cell saver", "Fibrinógeno y tromboelastografía", "Checklist caída de MEP"],
                        "puntos": [
                            "Las osteotomías de tres columnas (PSO/VCR) pueden generar pérdidas sanguíneas de 1.5 a 3+ litros; el manejo hemostático moderno incluye posicionamiento cuidadoso en mesa de Jackson (abdomen completamente colgando libre para descomprimir la vena cava inferior y el plexo venoso epidural de Batson), ácido tranexámico IV en bolo de carga (10–30 mg/kg o 1–2 g) seguido de infusión continua (1–10 mg/kg/h según protocolo institucional), recuperador celular ('cell saver'), sellantes hemostáticos de matriz de trombina/gelatina y reposición guiada por tromboelastografía (TEG/ROTEM) priorizando fibrinógeno >200 mg/dL.",
                            "La neuromonitorización intraoperatoria multimodal (potenciales evocados motores transcraneales MEP, somatosensoriales SSEP y EMG estimulada de tornillos) es obligatoria en toda cirugía mayor de deformidad del adulto.",
                            "Protocolo estandarizado de consenso (Vitale et al.) ante una alerta intraoperatoria de caída de MEP (>50–80 % de amplitud) o SSEP: 1) PAUSA INMEDIATA de la cirugía y aviso verbal a todo el equipo; 2) Verificar factores técnicos/anestésicos (electrodos desplazados, profundidad de anestesia inhalatoria o relajante neuromuscular residual -> usar TIVA con propofol/remifentanilo); 3) Optimizar perfusión medular: elevar PAM a >=85–95 mmHg, transfundir si Hb <9–10 g/dL, corregir hipotermia y acidosis; 4) REVERTIR la última maniobra quirúrgica (soltar la compresión de la osteotomía, verificar que no exista subluxación vertebral o hueso comprimiendo el saco en el cierre de la PSO y revisar los tornillos recién colocados con fluoroscopía/O-arm); y 5) Considerar prueba de despertar ('wake-up test') si persiste duda técnica.",
                            "Una subluxación traslacional inadvertida al cerrar una PSO o VCR es causa clásica de caída súbita de MEP: colocar una barra temporal contralateral durante la osteotomía evita cualquier desplazamiento brusco de los segmentos vertebrales.",
                            "Mantener vigilancia neurológica estrecha en UCI las primeras 24 horas con meta de PAM >=80–85 mmHg protege la médula frente a isquemia diferida.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-columna-osteotomias.svg",
                            "Checklist intraoperatorio de seguridad hemostática y respuesta ante alerta de neuromonitorización (MEP).",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Manejo de deformidades rígidas combinadas (coronal + sagital) y cirugía en dos tiempos",
                        "rotulos": ["Desbalance coronal (Obeid)", "Cirugía por etapas", "Acceso anterior/lateral + posterior"],
                        "puntos": [
                            "El desbalance CORONAL residual (plomada de C7 desviada >3–4 cm lateral a la línea sacra vertical central CSVL) causa cojera severa y dolor mecánico; el algoritmo de Obeid-CM distingue Tipo 1 (tronco inclinado hacia la concavidad de la curva principal -> corrige al corregir la curva mayor) de Tipo 2 (tronco inclinado hacia la convexidad de la curva principal -> requiere corregir primariamente la curva lumbosacra fraccional L4-S1 con cajas ALIF/TLIF en cuña coronal o PSO asimétrica, pues corregir solo la curva principal empeoraría el desbalance).",
                            "En pacientes mayores o con deformidades muy severas donde el tiempo quirúrgico estimado supera 6–8 horas o la pérdida sanguínea prevista es muy alta, planificar la reconstrucción en DOS ETAPAS separadas por 2 a 5 días (Etapa 1: fusión intersomática anterior/lateral multinivel ALIF/LLIF para lograr lordosis y soporte anterior con mínimo sangrado; Etapa 2: fijación posterior + osteotomías de Ponte + S2AI) reduce complicaciones médicas mayores, delirio y sangrado.",
                            "El acceso lateral transpsoas (LLIF/XLIF) en L1-L4 conlleva riesgo específico de neuropraxia del plexo lumbar (nervio femoral en L4-L5) y debilidad transitoria del psoas; el uso obligatorio de EMG direccional continua y limitar el tiempo de apertura del separador (<20–30 min por nivel) minimizan secuelas.",
                            "La evaluación preoperatoria de la fragilidad (índice ASD-FI, sarcopenia del psoas, estado nutricional y función cardiopulmonar) es más predictiva de complicaciones mayores que la edad cronológica aislada.",
                            "Confirmar SIEMPRE en la historia si el paciente tiene una artroplastia total de cadera previa o coxartrosis severa: las deformidades espinales rígidas alteran profundamente la versión acetabular (síndrome cadera-columna), y una cirugía de columna puede cambiar la estabilidad de una ATC previa.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pso.png",
                            "Integración del soporte intersomático anterior, osteotomía posterior y fijación pélvica en deformidades multiplanares.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Resultados a largo plazo y toma de decisiones compartida en deformidad del adulto",
                        "rotulos": ["Beneficio ODI / SRS-22", "Balance riesgo-beneficio", "Seguimiento estructurado"],
                        "puntos": [
                            "Pese a su alta complejidad técnica y tasa de complicaciones (~25–40 %), múltiples estudios prospectivos multicéntricos (ISSG, ESSG) demuestran que en pacientes con discapacidad severa refractaria al manejo conservador, la cirugía bien indicada y bien alineada logra mejorías dramáticas y sostenidas en Oswestry Disability Index (ODI), SRS-22 y dolor radicular muy superiores al manejo no quirúrgico.",
                            "Antes de operar, la conversación franca con el paciente y la familia debe aclarar explícitamente: duración de la recuperación (6 a 12 meses), rigidez esperada de la espalda fusionada (dificultad para atarse agujetas o higiene perineal si se fusiona hasta la pelvis -> ayudas técnicas) y tasa realista de reoperaciones (~15–25 % a 5 años).",
                            "La profilaxis tromboembólica mecánica inmediata más HBPM precoz (habitualmente a las 24–48 horas tras confirmar hemostasia sin hematoma epidural), movilización supervisada desde el día 1 y seguimiento radiográfico con tele-radiografías panorámicas (EOS o columna completa) a 6 semanas, 3, 6 y 12 meses completan el estándar de calidad.",
                            "La medición seriada de los parámetros PI-LL, PT, SVA y ángulo de unión proximal en cada visita detecta precozmente PJK progresiva o aflojamiento distal antes de que ocurra una falla catastrófica.",
                            "El éxito verdadero en deformidad espinal del adulto nace de la combinación de optimización ósea previa, alineación fisiológica ajustada a la edad, fijación espinopélvica robusta y selección ética del paciente.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-columna-osteotomias.svg",
                            "Resumen de metas clínicas, prevención de complicaciones y seguimiento a largo plazo en deformidad espinal del adulto.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Osteotomía (Schwab)", "Resección anatómica", "Corrección esperada", "Indicación clave"],
                    "filas": [
                        ["Grado 2 (Ponte / SPO)", "Facetas bilaterales + lig. amarillo", "5°–10° por nivel", "Deformidad flexible con disco anterior móvil"],
                        ["Grado 3 (PSO)", "Cuña 3 columnas (pedículos + cuerpo)", "25°–35° en 1 nivel", "Cifosis rígida fija / espalda plana fusionada"],
                        ["Grado 5 (VCR)", "Cuerpo completo + 2 discos + post.", "40°–60° multiplanar", "Cifoescoliosis angular aguda rígida / tumor"],
                        ["Fijación S2AI + 4 barras", "S2 alar-ilíaco + barras satelitales", "Estabilidad lumbopélvica", "Fusiones >=5 niveles a S1 y toda PSO/VCR"],
                    ],
                },
                "banderas_rojas": [
                    "Sobrecorregir agresivamente el balance sagital (PI-LL muy negativo) en un adulto mayor de 75 años con osteoporosis no tratada: dispara la falla de la unión proximal (PJF) con riesgo de compresión medular.",
                    "Ejecutar una PSO o VCR sin colocar una barra temporal contralateral y sin barras satelitales (3–4 barras) al cerrar: riesgo de subluxación medular aguda y ~25 % de rotura de barras por fatiga.",
                    "Continuar cerrando una osteotomía tras una caída >50 % de los potenciales evocados motores (MEP): riesgo de paraplejía irreversible si no se detiene, sube PAM >85–90 mmHg y libera la corrección.",
                    "Realizar una fusión larga desde columna torácica hasta S1 sin soporte intersomático L5-S1 ni fijación pélvica (S2AI/ilíacos): tasa prohibitiva de aflojamiento sacro y pseudoartrosis.",
                ],
                "perlas": [
                    "Las metas de alineación sagital se ajustan a la EDAD: evita sobrecorregir ancianos para prevenir PJK/PJF.",
                    "Prehabilitación ósea con agentes anabólicos (teriparatida/romosozumab) 3–6 meses antes de una cirugía mayor de deformidad en osteoporosis reduce aflojamiento de tornillos y PJF.",
                    "Los tornillos S2AI (1 mm inferior/lateral al foramen S1 dorsal hacia el ilion sobre la escotadura ciática) quedan en línea con la barra lumbar y eliminan la prominencia dolorosa de los tornillos ilíacos.",
                    "Colocar 3 o 4 barras (barras satelitales) a través de una PSO reduce la rotura de barras por fatiga de ~25 % a <5 %.",
                    "Ante una caída súbita de MEP durante una osteotomía: detén la cirugía, verifica anestesia TIVA, sube PAM >=85–95 mmHg, corrige Hb y revierte/revisa inmediatamente el cierre de la osteotomía.",
                ],
            },
            "guion": {
                "entrada": "La cirugía de deformidad espinal compleja del adulto es una prueba de fuego para cualquier cirujano de columna: combina osteotomías de tres columnas, anclajes hasta la pelvis y manejo fino de la biología ósea. Hoy vas a dominar cómo elegir entre Ponte, PSO y VCR, cómo colocar tornillos S2AI y barras satelitales, cómo evitar la cifosis de la unión proximal y cómo reaccionar en segundos si caen los potenciales evocados motores.",
                "puentes": [
                    "Comenzamos actualizando un concepto crucial: las metas sagitales ajustadas por edad y la escalera completa de osteotomías de Schwab del grado 1 al 6.",
                    "Entremos al anclaje distal de toda fusión larga: la anatomía exacta de los tornillos S2 alar-ilíacos, el soporte anterior L4-S1 y por qué usamos tres o cuatro barras en una PSO.",
                    "Pasemos al principal enemigo posoperatorio de estas cirugías: cómo prevenir la PJK y la PJF con prehabilitación ósea anabólica y transiciones proximales suaves.",
                    "Revisemos la seguridad vital en quirófano: control hemostático masivo con TXA y el protocolo de emergencia ante caída de MEP.",
                    "Analicemos también el desbalance coronal, la cirugía escalonada en dos tiempos y la interacción con prótesis previas de cadera.",
                    "Cerramos poniendo en perspectiva los resultados funcionales reales y la toma de decisiones compartida con el paciente adulto mayor.",
                ],
                "cierre": "Guarda estas cuatro reglas maestras en deformidad del adulto: ajusta el balance sagital a la edad, prepara el hueso osteoporótico antes de operar, protege L5-S1 con S2AI y caja anterior, y blinda toda PSO con barras satelitales y respeto absoluto a los MEP. Ponlo a prueba en el caso clínico.",
            },
            "guias": [
                {"t": "Schwab F et al. — The Comprehensive Anatomical Spinal Osteotomy Classification (Neurosurgery 2014)", "u": "https://pubmed.ncbi.nlm.nih.gov/24356197/"},
                {"t": "Lafage R et al. — Defining Spino-Pelvic Alignment Thresholds: Should Operative Goals in Adult Spinal Deformity Account for Age? (Spine 2016)", "u": "https://pubmed.ncbi.nlm.nih.gov/26689395/"},
                {"t": "Vitale MG et al. — Best Practices in Intraoperative Neuromonitoring in Spine Deformity Surgery (Spine Deform 2014)", "u": "https://pubmed.ncbi.nlm.nih.gov/27927330/"},
                {"t": "Obeid I et al. — Classification of Coronal Imbalance in Adult Scoliosis and Spine Deformity (Eur Spine J 2019)", "u": "https://pubmed.ncbi.nlm.nih.gov/30460601/"},
            ],
            "tarjetas": [
                card("¿Por qué las metas de balance sagital (PI-LL y SVA) deben ajustarse a la EDAD en adultos mayores?", "Porque los ancianos toleran y requieren una alineación ligeramente menos rígida; sobrecorregirlos a metas de adulto joven dispara la falla de la unión proximal (PJF)."),
                card("¿Qué requisito anatómico exige una osteotomía de Ponte (Schwab 2) que NO exige una PSO (Schwab 3)?", "Un disco intervertebral anterior MÓVIL capaz de abrirse anteriormente al cerrar los elementos posteriores (la PSO sirve en segmentos rígidos ya fusionados)."),
                card("¿Cuánta corrección lordótica aporta típicamente 1 nivel de Ponte, 1 nivel de PSO y 1 nivel de VCR?", "Ponte (Grado 2): ~5°–10°/nivel; PSO (Grado 3): ~25°–35°; VCR (Grado 5): ~40°–60°."),
                card("¿Cuál es el punto de entrada y trayecto anatómico de un tornillo pélvico S2 alar-ilíaco (S2AI)?", "1 mm inferior y 1 mm lateral al foramen dorsal de S1, dirigido ~40° lateral y 20°–30° caudal cruzando la articulación SI hacia el ilion sobre la escotadura ciática."),
                card("¿Por qué se colocan 3 o 4 barras (barras satelitales) a través de una osteotomía de sustracción pedicular (PSO)?", "Para repartir las cargas cíclicas de fatiga y reducir la tasa de rotura de barras de ~20–25 % a <5 % mientras consolida el cuerpo vertebral."),
                card("¿Qué tratamiento médico preoperatorio reduce el aflojamiento de tornillos y la PJF en pacientes osteoporóticos candidatos a deformidad?", "Prehabilitación ósea con agentes anabólicos (teriparatida, abaloparatida o romosozumab) iniciados 3–6 meses antes de operar."),
                card("¿Qué medidas técnicas intraoperatorias ayudan a prevenir PJK/PJF en la vértebra instrumentada superior (UIV)?", "Preservar ligamentos supraespinoso/interespinoso y facetas por encima de la UIV, evitar sobrecorrección, usar ganchos/bandas de transición ('tethers') y cemento profiláctico selectivo."),
                card("¿Cuál es la conducta inmediata ante una caída >50 % de potenciales evocados motores (MEP) al cerrar una PSO?", "Detener la cirugía, comprobar anestesia TIVA/electrodos, subir PAM >=85–95 mmHg, optimizar Hb y revertir/revisar de inmediato la maniobra de cierre de la osteotomía."),
                card("¿Por qué se coloca siempre una barra temporal contralateral antes de completar la resección ósea de una PSO o VCR?", "Para estabilizar la columna vertebral y prevenir una subluxación traslacional súbita que lesionaría la médula espinal o cauda equina."),
                card("¿Qué distingue el desbalance coronal tipo 2 de Obeid-CM y cómo se corrige?", "El tronco se inclina hacia la CONVEXIDAD de la curva principal; requiere corregir primariamente la curva lumbosacra fraccional (L4-S1) para no empeorar la inclinación."),
                card("¿Qué ventaja ofrece la cirugía por etapas (Etapa 1 anterior/lateral ALIF-LLIF; Etapa 2 posterior) en deformidades severas del adulto?", "Restaura gran lordosis anterior con menor sangrado y acorta cada acto anestésico, reduciendo complicaciones mayores frente a una PSO única prolongada."),
                card("¿Por qué el abdomen debe quedar completamente libre y colgando en la mesa de Jackson durante cirugía mayor de columna?", "Para descomprimir la vena cava inferior y evitar ingurgitación del plexo venoso epidural de Batson, disminuyendo drásticamente el sangrado intraoperatorio."),
            ],
            "preguntas": [
                preg("Un hombre de 66 años presenta espalda plana rígida por fusión previa sólida L2-S1 (PI 62°, LL 14°, PI-LL 48°, SVA +13 cm). ¿Qué osteotomía permite lograr ~30° de corrección lordótica a través de un segmento completamente fusionado en L3 o L4?", ["Osteotomía de sustracción pedicular (PSO, Schwab grado 3)", "Osteotomía de Ponte (Schwab grado 2) aislada en el segmento fusionado", "Microdiscectomía simple", "Cifoplastia con balón"], 0, "En un segmento completamente fusionado sin movilidad discal anterior, la Ponte no abre adelante; la PSO (cuña posterior de tres columnas) logra 25°–35°."),
                preg("Para proteger una PSO lumbar contra rotura temprana de implantes y pseudoartrosis en L5-S1 en una fusión T10-pelvis, ¿qué combinación mecánica es el estándar actual?", ["Anclaje pélvico con tornillos S2AI + soporte intersomático L5-S1 (ALIF/TLIF) + configuración multibarra (3 o 4 barras satelitales puenteando la PSO)", "Dos barras delgadas de titanio de 4.5 mm terminando exclusivamente en S1 sin caja anterior", "Tornillos únicamente en L3 y L4", "Cierre sin injerto óseo"], 0, "S2AI + caja L5-S1 protegen la unión lumbosacra y las barras satelitales bajan drásticamente la fatiga y rotura sobre la PSO."),
                preg("Justo al cerrar la cuña posterior de una PSO en L3, el neurofisiólogo reporta una caída del 80 % en los potenciales evocados motores (MEP) de ambas piernas. ¿Cuál es la secuencia de respuesta inmediata correcta?", ["Detener las maniobras, avisar al equipo, verificar TIVA/electrodos, subir PAM >=85–95 mmHg, revisar Hb y reabrir/revisar el cierre de la PSO descartando subluxación o pinzamiento dural", "Finalizar rápidamente el cierre de la herida sin modificar la corrección para ver cómo despierta", "Bajar la PAM a 55 mmHg para reducir sangrado", "Administrar bloqueador neuromuscular para evitar artefactos"], 0, "La caída de MEP al cerrar una osteotomía es una emergencia neurológica reversible si se eleva PAM y se libera/revisa inmediatamente el cierre."),
                preg("Una mujer de 76 años con osteoporosis severa (TC L1 = 85 UH, DEXA -3.1) necesita fusión T10-pelvis por deformidad sagital severa. ¿Qué paquete preventivo reduce al máximo el riesgo de falla de la unión proximal (PJF)?", ["Prehabilitación ósea anabólica (teriparatida/romosozumab 3–6 m), metas de PI-LL ajustadas a la edad (sin sobrecorregir), preservar ligamentos supraespinosos sobre T10 y transición proximal con bandas/ganchos", "Sobrecorregir a PI-LL de -15° para dejarla como de 25 años y resecar los ligamentos T9-T10", "Operar mañana sin tratar la osteoporosis usando tornillos rígidos solos en T10", "Terminar la fusión en el ápex de su cifosis dorsal"], 0, "La osteoporosis no tratada y la sobrecorrección sagital en ancianos son los dos mayores predictores de PJF catastrófica."),
                preg("¿Qué ventaja anatómica clave ofrecen los tornillos S2AI sobre los tornillos ilíacos convencionales insertados desde la EIPS?", ["Quedan alineados en línea con los tornillos S1 (sin conectores desplazados), cruzan 3 corticales y tienen mucho menor prominencia subcutánea dolorosa", "No cruzan la articulación sacroilíaca", "Se colocan por vía abdominal anterior", "Eliminan la necesidad de neuromonitorización"], 0, "La trayectoria S2AI desde el sacro dorsal hacia el ilion evita la disección lateral extensa y el dolor por cabezas prominentes bajo la piel."),
                preg("¿Por qué el posicionamiento correcto en mesa de Jackson con el abdomen colgando libre es tan crítico antes de incidir en una cirugía de deformidad espinal?", ["Porque evita la compresión de la vena cava inferior, reduciendo la presión venosa en el plexo epidural de Batson y disminuyendo marcadamente el sangrado intraoperatorio", "Porque aumenta la presión arterial media automáticamente", "Porque evita la necesidad de ácido tranexámico", "Porque facilita la colocación de ALIF"], 0, "Comprimir el abdomen deriva el retorno venoso al plexo epidural avalvular de Batson provocando sangrado venoso profuso continuo."),
                preg("En una fusión larga por deformidad con desbalance coronal tipo 2 de Obeid (tronco inclinado hacia la CONVEXIDAD de la curva toracolumbar), ¿qué error técnico empeoraría el desbalance coronal posoperatorio?", ["Corregir agresivamente la curva toracolumbar principal sin corregir previamente la curva fraccional lumbosacra L4-S1", "Corregir primero la curva fraccional L4-S1 horizontalizando L4", "Solicitar tele-radiografía completa en bipedestación", "Utilizar cajas intersomáticas en L4-S1"], 0, "Si L4-S1 permanece inclinada hacia la convexidad y se endereza la curva superior, el tronco se desplaza aún más lejos de la línea media sacra."),
                preg("¿En qué situación está indicada una resección de columna vertebral (VCR, Schwab grado 5) pese a su elevada morbilidad?", ["Deformidad angular aguda rígida severa biplanar (ej. cifoescoliosis congénita por hemivértebra o secuela traumática/Pott rígida) imposible de corregir con Ponte o PSO", "Hernia discal lumbar L5-S1 aguda", "Estenosis de canal estable de 1 nivel", "Espondilolistesis grado I móvil"], 0, "La VCR se reserva exclusivamente para deformidades angulares rígidas extremas donde ninguna osteotomía menor logra realinear el tronco."),
            ],
            "caso": {
                "titulo": "Osteotomía de sustracción pedicular (PSO) por espalda plana fija y alerta MEP",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Operas a un hombre de 64 años con espalda plana fija tras fusión sólida L2-S1 hace 10 años (PI 60°, LL 15°, SVA +12 cm, densidad ósea normalizada con teriparatida previa). Decides realizar una extensión a T10 con anclaje distal S2AI y una PSO en L3 para ganar ~30° de lordosis. Antes de completar la osteotomía del cuerpo vertebral de L3, ¿qué dos gestos técnicos son obligatorios para evitar una lesión medular o radicular al cerrar la cuña?",
                        "opciones": [
                            {"t": "Colocar una barra temporal contralateral antes de completar la resección ósea (evitando subluxación traslacional) y realizar una foraminotomía central amplia que aloje holgadamente juntas las raíces L3 y L4 al cerrarse el pedículo", "ok": True, "ir": "n2", "fb": "Técnica magistral de PSO: la barra temporal impide el deslizamiento súbito y el foramen común amplio protege las raíces L3 y L4 contra atrapamiento."},
                            {"t": "Resecar todo el cuerpo de L3 sin barra temporal alguna y dejar los forámenes estrechos para dar más hueso de fusión", "ok": False, "ir": "n1", "fb": "Doble riesgo neurológico grave: subluxación brusca del segmento al cortar la cortical anterior y compresión severa de L3/L4 al cerrar la cuña."},
                            {"t": "Usar únicamente 2 barras delgadas de 4.5 mm sin soporte pélvico S2AI", "ok": False, "ir": "n1", "fb": "Error mecánico: la PSO sin barras satelitales ni fijación pélvica presenta tasas altísimas de rotura de barras y aflojamiento de S1."},
                        ],
                    },
                    "n2": {
                        "texto": "Al completar el cierre de la cuña de L3 y fijar las barras definitivas, el equipo de neuromonitorización anuncia una caída del 75 % en los potenciales evocados motores (MEP) de la pierna izquierda (PAM actual 62 mmHg, Hb 8.1 g/dL). ¿Cuál es tu reacción inmediata paso a paso?",
                        "opciones": [
                            {"t": "Pausar la cirugía, pedir a anestesiología elevar PAM inmediatamente a >=85–95 mmHg y transfundir 1 paquete globular, verificar anestesia TIVA/electrodos y reabrir parcialmente el cierre de la PSO explorando el canal central y el foramen izquierdo para descartar compresión o subluxación", "ok": True, "ir": "fin", "fb": "Protocolo de rescate impecable: la combinación de corregir hipotensión/anemia y descomprimir inmediatamente una esquirla o pinzamiento radicular salva la función motora."},
                            {"t": "Ignorar la alerta porque la fluoroscopía de los tornillos se ve bonita y cerrar la piel", "ok": False, "ir": "n2", "fb": "Inaceptable: ignorar una caída sostenida de MEP >50 % tras cerrar una PSO conlleva altísimo riesgo de déficit motor permanente al despertar."},
                            {"t": "Administrar relajante muscular despolarizante para quitar el ruido de la pantalla", "ok": False, "ir": "n2", "fb": "Los bloqueadores neuromusculares abolen completamente los MEP impidiendo monitorizar la médula y las raíces."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Al subir la PAM a 90 mmHg y explorar el foramen izquierdo, retiras un pequeño fragmento laminar desplazado contra la raíz L3; los MEP regresan al 100 % de su amplitud basal en 8 minutos. Completas el montaje con 4 barras (barras satelitales) y el paciente despierta con fuerza 5/5 y SVA corregido a +3 cm.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Cirugía de revisión de columna y complicaciones mayores
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-adv-revision-columna",
            "titulo": "Cirugía de revisión de columna y complicaciones mayores",
            "anio": "R4",
            "bloque": 3,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Pseudoartrosis vertebral, falla de instrumentación, lesión dural, infección profunda y déficit posoperatorio",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 59 años operado hace 16 meses de descompresión y fusión posterolateral L4-S1 consulta por retorno progresivo de lumbalgia mecánica severa; la TC de cortes finos muestra ausencia de puente óseo en L5-S1, halo radiolúcido alrededor de ambos tornillos sacros y rotura de la barra derecha: ¿qué dos causas subyacentes debes descartar obligatoriamente antes de revisar y qué estrategia quirúrgica garantiza la fusión definitiva?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La cirugía de revisión de columna vertebral se realiza siempre sobre anatomía borrada por cicatriz epidural densa, planos vasculares adheridos y capital óseo agotado, duplicando o triplicando el riesgo de lesión dural, infección y déficit neurológico frente a la cirugía primaria. Para el residente de cuarto año, gestionar con serenidad y método científico la pseudoartrosis vertebral, el aflojamiento de implantes, las fístulas de líquido cefalorraquídeo, la infección profunda de instrumentación y el deterioro neurológico agudo posoperatorio es la prueba definitiva de madurez quirúrgica.",
                "secciones": [
                    {
                        "h": "1. Pseudoartrosis vertebral y falla de instrumentación: diagnóstico y rescate 360°",
                        "rotulos": ["TC de cortes finos", "Descartar infección indolente", "Revisión circunferencial 360°"],
                        "puntos": [
                            "La pseudoartrosis vertebral (falla en lograr puente óseo sólido tras >=12 meses desde la artrodesis) se manifiesta clásicamente tras un periodo inicial de alivio ('luna de miel' de 6–18 meses) seguido de dolor axial mecánico progresivo, y suele acompañarse de signos indirectos de micromovimiento: halos radiolúcidos ('windshield wipering') alrededor de los tornillos, migración de cajas intersomáticas o rotura por fatiga de barras/tornillos.",
                            "La TOMOGRAFÍA COMPUTARIZADA de cortes finos con reconstrucciones sagitales y coronales es el estudio diagnóstico de elección (superior a radiografías simples o dinámicas), demostrando ausencia de trabéculas continuas a través del espacio discal o masas posterolaterales; en caso de duda puede complementarse con SPECT-TC que muestra hipercaptación focal en el foco móvil.",
                            "Regla de oro diagnóstica antes de revisar toda pseudoartrosis o aflojamiento de tornillos: DESCARTAR INFECCIÓN INDOLENTE OCULTA (VSG, PCR y toma sistemática de 5 cultivos profundos anaerobios prolongados en quirófano, pues Cutibacterium acnes y Staphylococcus epidermidis explican hasta 15–25 % de aflojamientos aparentemente 'asépticos') y corregir factores biológicos modificables (¡SUSPENSIÓN ABSOLUTA DE TABACO, vitamina D, osteoporosis y HbA1c!).",
                            "Principio mecánico y biológico del rescate de pseudoartrosis: repetir la misma cirugía posterior que ya fracasó falla de nuevo en ~40 %; la revisión exitosa exige cambiar el entorno mecánico-biológico añadiendo SOPORTE INTERSOMÁTICO 360° (ej. ALIF anterior en L5-S1 en una pseudoartrosis posterior previa, que aborda por terreno virgen sin cicatriz epidural y aporta enorme superficie de fusión bajo compresión) más revisión posterior con tornillos de mayor diámetro/longitud, fijación pélvica si es L5-S1, decorticación fresca y biológicos potentes (autoinjerto de cresta ilíaca o uso juicioso e informado de BMP-2 en revisiones lumbares refractarias).",
                            "En columna cervical, la pseudoartrosis tras ACDF multinivel se rescata con altísimas tasas de éxito (>95 %) mediante instrumentación y fusión POSTERIOR con tornillos de masa lateral (evitando reentrar por cicatriz anterior con riesgo laríngeo/esofágico, salvo compresión anterior residual severa).",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-revision-col.png",
                            "Revisión de instrumentación lumbar con soporte intersomático anterior, barras de refuerzo y descompresión segura del saco tecal.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Disección segura en cicatriz epidural, lesión dural y manejo de fístulas de LCR",
                        "rotulos": ["Identificar hueso sano primero", "Cierre hermético + Valsalva", "Pseudomeningocele y fístula"],
                        "puntos": [
                            "La incidencia de durotomía incidental (desgarro dural) pasa de ~2–5 % en cirugía lumbar primaria a 12–20 % en revisiones debido a la adherencia íntima entre la duramadre y la cicatriz fibrosa pos-laminectomía.",
                            "Regla técnica de oro para disecar en revisiones sin abrir el saco tecal: NUNCA entres directamente en medio de la cicatriz epidural; identifica primero la anatomía ósea VIRGEN proximal o distal (lámina intacta o borde lateral del pedículo) para encontrar el plano limpio entre duramadre y tejido fibroso y avanzar con cucharilla roma/disector de Penfield desde lo sano hacia la cicatriz.",
                            "Ante una durotomía incidental intraoperatoria: 1) Colocar gasa cotonoides húmeda protegiendo las raicillas (jamás aplicar succión directa sobre la cola de caballo!); 2) Cierre primario hermético con sutura no absorbible fina (Prolene 6-0 o Gore-Tex 6-0/7-0, cuya aguja es del mismo calibre que el hilo evitando fugas por el orificio) si el desgarro es accesible; 3) Refuerzo con parche de colágeno/músculo y sellante hidrogel o fibrina; 4) Comprobación obligatoria mediante maniobra de VALSALVA a 35–40 cmH2O; 5) Cierre hermético en capas de la fascia profunda (evitar drenaje a succión negativa -> si se deja drenaje por sangrado, dejarlo solo por gravedad o retirarlo pronto); y 6) Reposo en decúbito plano 24–48 horas.",
                            "Si en el posoperatorio aparece salida de líquido claro por la herida (fístula cutánea de LCR -> altísimo riesgo de MENINGITIS bacteriana) o cefalea ortostática incapacitante con abombamiento fluctuante tenso (pseudomeningocele sintomático): NO basta reforzar la piel con grapas ni poner vendaje compresivo; requiere reexploración quirúrgica pronta para reparar la fuga (o colocación temporal de drenaje subaracnoideo lumbar controlado durante 3–5 días en casos seleccionados).",
                            "En una durotomía ventral o axilar inalcanzable con aguja, el taponamiento dirigido con parche de grasa/músculo autólogo + matriz de colágeno + sellante + cierre fascial hermético suele sellar eficazmente la fuga.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-revision-columna.svg",
                            "Algoritmos de manejo en cirugía de revisión espinal: pseudoartrosis, fístula de LCR, infección instrumentada y déficit agudo.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Infección profunda de columna instrumentada: cuándo retener implantes y cómo erradicarla",
                        "rotulos": ["Retener implantes estables", "Desbridamiento y 5 cultivos", "Vancomicina tópica y colgajo"],
                        "puntos": [
                            "La infección profunda del sitio quirúrgico (ISQ) tras cirugía instrumentada de columna ocurre en ~2–5 % en casos degenerativos y hasta 8–12 % en revisiones, deformidades largas u oncología (S. aureus y S. epidermidis en ~60–70 %, bacilos gramnegativos en cirugías lumbosacras y pacientes incontinentes).",
                            "Principio terapéutico fundamental que diferencia a la columna de la prótesis de cadera/rodilla: en una INFECCIÓN PROFUNDA TEMPRANA (<3 meses posop, antes de lograr fusión ósea) con tornillos BIEN FIJOS, el estándar de oro es desbridamiento quirúrgico radical, retiro de tejido necrótico e injerto óseo suelto no incorporado, lavado pulsátil masivo (>=6–9 L), 5 cultivos profundos y RETENCIÓN DE LA INSTRUMENTACIÓN (complementada con 6 semanas de antibiótico dirigido + supresión oral hasta lograr fusión), porque retirar los tornillos antes de fusionar provoca colapso espinal catastrófico y daño medular.",
                            "Por el contrario, en una INFECCIÓN TARDÍA (>6–12 meses) donde la TC confirma que la artrodesis ya está SÓLIDAMENTE FUSIONADA (o si los implantes están francamente aflojados), se realiza desbridamiento completo y RETIRO TOTAL DE LOS IMPLANTES para erradicar definitivamente el biofilm.",
                            "Medidas técnicas adyuvantes útiles en revisiones sépticas de columna: polvo de vancomicina tópica intraheritada (1–2 g espolvoreado en plano subfascial —con evidencia favorable en instrumentaciones posteriores de alto riesgo, aunque vigilando gramnegativos—), terapia de presión negativa (VAC) temporal en heridas muy contaminadas que requieren segundo vistazo a las 48–72 h, y cierre por capas con colgajos musculares paravertebrales o de trapecio/dorsal ancho asistidos por cirugía plástica en defectos de piel irradiada o múltiples cicatrices.",
                            "La normalización progresiva de la PCR (que normalmente alcanza su pico al día 3 posoperatorio y desciende hacia lo normal a los 10–14 días; un segundo pico ascendente de PCR a partir del día 5–7 es el marcador más sensible de ISQ temprana!) guía la respuesta terapéutica.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-revision-col.png",
                            "Criterios de estabilidad de tornillos, revisión de instrumentación y preservación del canal espinal en cirugías complejas.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Evaluación y rescate de urgencia ante déficit neurológico posoperatorio agudo",
                        "rotulos": ["Examen motor al despertar", "Hematoma vs tornillo medial", "Reexploración <6–12 h"],
                        "puntos": [
                            "Un déficit motor nuevo o progresivo al despertar de una cirugía de columna (o en las primeras 72 horas) constituye una EMERGENCIA QUIRÚRGICA absoluta donde cada hora cuenta para salvar la marcha o el control esfinteriano.",
                            "Secuencia inmediata del R4 ante déficit neurológico posoperatorio nuevo: 1) Exploración neurológica completa y precisa (nivel motor MRC, sensibilidad, reflejos, tono anal y volumen vesical por ultrasonido); 2) Elevar inmediatamente la PAM >=85 mmHg, corregir anemia/hipoxia y administrar esteroide IV si hay sospecha de edema medular agudo; y 3) Estudio de imagen de URGENCIA según sospecha dominante: TC de cortes finos si hubo colocación de tornillos pediculares/cajas (para detectar brecha medial >2–4 mm o caja retropulsada en minutos) y/o RM urgente (para detectar hematoma epidural compresivo o edema medular).",
                            "En el hematoma epidural posoperatorio sintomático (dolor lumbar explosivo desproporcionado + paresia progresiva/cauda equina), la evacuación quirúrgica urgente idealmente dentro de las primeras 6 a 12 horas logra recuperación neurológica completa o casi completa en >80 % de los pacientes; pasadas 24–48 horas las secuelas suelen ser permanentes.",
                            "Si la TC urgente muestra un tornillo pedicular con violación medial/inferior que comprime una raíz o el cono medular explicando el déficit exacto (por ejemplo, radiculopatía L5 severa nueva por tornillo L5 medial/inferior), se debe regresar de inmediato a quirófano para retirar y reposicionar el tornillo.",
                            "Excepción de vigilancia expectante: en la parálisis diferida de C5 tras descompresión cervical (días 2–7, sin compresión residual ni tornillo mal puesto en TC/RM), la reexploración NO mejora el resultado y el manejo es rehabilitación + pronóstico favorable (>80 % recuperación).",
                        ],
                        "figura": fig_svg(
                            "r4-adv-revision-columna.svg",
                            "Ruta crítica ante déficit neurológico posoperatorio agudo: soporte de PAM, TC/RM de urgencia y ventana de evacuación.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Enfermedad del segmento adyacente (ASD) y fallo en hueso osteoporótico",
                        "rotulos": ["Degeneración vs enfermedad", "Aumento con PMMA", "Trayectoria cortical (CBT)"],
                        "puntos": [
                            "Es fundamental distinguir la degeneración radiográfica del segmento adyacente (presente en >50 % a 10 años, frecuentemente asintomática) de la ENFERMEDAD sintomática del segmento adyacente (ASD, incidencia ~2–3 % anual tras fusión lumbar, ~25–30 % a 10 años), causada por la sobrecarga biomecánica sobre los discos vecinos y acelerada por dos factores modificables por el cirujano: fusión en hipolordosis ('flatback') y lesión iatrogénica de la cápsula facetaria del nivel superior al colocar los tornillos.",
                            "En la cirugía de revisión por enfermedad del segmento adyacente, los conectores de extensión ('domino connectors') o el cambio de barras permiten extender la fusión al nivel superior sin tener que retirar tornillos distales bien fijos (ahorrando horas y sangrado), pero SIEMPRE debe revisarse el balance sagital global para no desencadenar un efecto dominó infinito nivel tras nivel.",
                            "Cuando se revisan tornillos pediculares aflojados en hueso osteoporótico severo, las opciones de rescate técnico de alta eficacia incluyen: 1) Tornillos de rescate de mayor diámetro (+1–2 mm) y mayor longitud con anclaje bicortical anterior (en S1); 2) TORNILLOS FENESTRADOS AUMENTADOS CON CEMENTO PMMA (inyectando 1.5–2 mL de cemento viscoso bajo fluoroscopía lateral continua, vigilando fugas al canal o plexo venoso -> aumenta la resistencia al arrancamiento >150–200 %); 3) Tornillos de trayectoria ósea cortical (CBT: trayectoria mediolateral e inferior-superior que agarra hueso cortical denso de la pars y platillo superior); y 4) Extensión de la fijación a más niveles.",
                            "En cirugía anterior de columna de revisión (re-ALIF retroperitoneal), las adherencias densas entre la vena ilíaca común izquierda y el promontorio conllevan altísimo riesgo de desgarro venoso masivo: debe evitarse reentrar por el mismo plano anterior prefiriendo acceso lateral (LLIF/OLIF) o posterior (TLIF), o contando siempre con cirujano vascular en sala.",
                            "Otras complicaciones catastróficas raras pero que el R4 debe reconocer al instante: lesión de la arteria ilíaca o aorta durante discectomía lumbar profunda (hipotensión súbita inexplicable en quirófano sin sangrado visible atrás -> cerrar rápido, voltear a supino y laparotomía/endovascular de emergencia) y ceguera posoperatoria (neuropatía óptica isquémica en cirugías largas en prono con hipotensión/anemia -> usar cabezal neutro sin presión ocular, elevar ligeramente la cabeza y limitar sangrado).",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-revision-col.png",
                            "Estrategias de rescate de tornillos en hueso osteoporótico y ampliación segura de instrumentaciones previas.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Manejo del síndrome de espalda fallida (FBSS) y enfoque multidisciplinario",
                        "rotulos": ["Revisión solo con causa clara", "Clínica del dolor / SCS", "Expectativas realistas"],
                        "puntos": [
                            "El 'síndrome de cirugía de espalda fallida' (FBSS o síndrome de dolor espinal persistente tipo 2) engloba a pacientes con dolor crónico tras cirugía lumbar; al igual que en artroplastias, la tasa de éxito cae en picada con cada nueva cirugía si no existe un blanco estructural claro (pseudoartrosis, compresión radicular residual o inestabilidad/desbalance).",
                            "Antes de ofrecer una reintervención por dolor crónico, se requiere descartar causa mecánica reversible con TC + RM con gadolinio (el gadolinio diferencia la CICATRIZ EPIDURAL posquirúrgica, que REALZA homogéneamente con contraste, de una HERNIA DISCAL RECURRENTE, que NO realza en su centro y solo muestra un halo fino periférico).",
                            "Cuando no existe compresión mecánica, pseudoartrosis ni desbalance corregible y predomina dolor neuropático radicular crónico por fibrosis epidural, la reexploración quirúrgica fracasa y puede empeorar el dolor; la terapia indicada es manejo multimodal en clínica del dolor y, en casos seleccionados refractarios, estimulación medular espinal (SCS).",
                            "La prevención del fracaso desde la cirugía primaria —selección estricta del paciente, optimización psicológica/tabaquismo, descompresión completa sin inestabilidad iatrogénica y respeto del balance sagital— es siempre superior a la mejor revisión.",
                            "En toda cirugía de revisión espinal, documentar el estado neurológico basal preoperatorio detallado y discutir honestamente el riesgo incrementado de lesión dural e infección protege al paciente y al equipo.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-revision-columna.svg",
                            "Diferenciación en RM con gadolinio (cicatriz vs reherniación) y algoritmo racional frente al dolor espinal persistente.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Complicación / revisión", "Estudio diagnóstico clave", "Conducta quirúrgica estándar", "Perla técnica crítica"],
                    "filas": [
                        ["Pseudoartrosis L5-S1", "TC cortes finos + PCR/VSG", "Soporte 360° (ALIF/TLIF) + revisión + S2AI", "Tomar 5 cultivos anaerobios prolongados"],
                        ["Fístula cutánea LCR", "Clínica (salida claro) + beta-2 transf.", "Reexploración + cierre hermético + Valsalva", "Sin drenaje aspirativo; reposo plano 48 h"],
                        ["ISQ profunda <3 meses", "2.° pico de PCR (día 5–7) + clínica", "Desbridar + lavado + RETENER tornillos fijos", "Retirar tornillos solo si fusión sólida/flojos"],
                        ["Déficit motor agudo", "TC urgente (tornillo) / RM (hematoma)", "Subir PAM >=85 + reexploración <6–12 h", "Diferenciar de parálisis diferida de C5"],
                    ],
                },
                "banderas_rojas": [
                    "Retirar tornillos pediculares bien fijos en una infección profunda temprana (<3 meses) antes de que consolide la artrodesis: provoca colapso espinal severo y daño neurológico.",
                    "Tratar una fístula cutánea activa de líquido cefalorraquídeo únicamente reforzando con puntos de piel o vendaje apretado: altísimo riesgo de meningitis bacteriana potencialmente mortal.",
                    "Retrasar >12–24 horas la evaluación con RM/TC y evacuación quirúrgica ante dolor lumbar explosivo con paresia nueva posoperatoria: un hematoma epidural no evacuado causa paraplejía permanente.",
                    "Hipotensión súbita inexplicable durante una discectomía lumbar profunda sin sangrado visible en el campo posterior: sospecha perforación de aorta/vasos ilíacos anteriores -> emergencia vascular inmediata.",
                ],
                "perlas": [
                    "En RM lumbar con gadolinio: la CICATRIZ EPIDURAL realza de forma homogénea con contraste; la HERNIA DISCAL RECURRENTE no realza en su centro (solo fino anillo periférico).",
                    "Un segundo pico ascendente de la proteína C reactiva (PCR) a partir de los días 5–7 posoperatorios es el marcador serológico más sensible de infección espinal temprana.",
                    "En cirugía de revisión lumbar, diseca siempre desde el hueso virgen proximal o distal hacia la cicatriz epidural (nunca entres directamente en medio de la fibrosis).",
                    "La pseudoartrosis cervical tras ACDF multinivel se rescata con >95 % de éxito mediante fusión POSTERIOR con tornillos de masa lateral.",
                    "En pacientes osteoporóticos con tornillos pediculares aflojados, los tornillos fenestrados aumentados con 1.5–2 mL de PMMA bajo fluoroscopía lateral multiplican su resistencia al arrancamiento.",
                ],
            },
            "guion": {
                "entrada": "Cualquier cirujano puede disfrutar una cirugía primaria de anatomía virgen, pero el cirujano de columna de cuarto año se forja resolviendo lo que salió mal: pseudoartrosis con barras rotas, cicatrices pegadas a la duramadre, infecciones con implantes y déficits neurológicos agudos. Hoy vas a blindar tu criterio con protocolos claros para rescatar con seguridad las complicaciones mayores de la columna.",
                "puentes": [
                    "Arrancamos por la causa más común de revisión tardía: la pseudoartrosis vertebral, por qué debes descartar infección indolente y el poder del rescate circunferencial de 360 grados.",
                    "Entremos a la disección en terreno cicatricial y a la técnica impecable para cerrar durotomías incidentales y evitar fístulas de líquido cefalorraquídeo.",
                    "Pasemos a una regla decisiva que diferencia a la columna de las prótesis articulares: por qué en una infección profunda temprana retenemos los tornillos estables.",
                    "Revisemos la actuación minuto a minuto ante la emergencia que más acelera el pulso en guardia: un déficit neurológico agudo posoperatorio.",
                    "Analicemos la enfermedad del segmento adyacente, el rescate de tornillos en hueso osteoporótico con cemento y dos emergencias raras pero letales —lesión vascular anterior y ceguera en prono.",
                    "Cerramos distinguiendo en resonancia con gadolinio cicatriz epidural de reherniación para no operar innecesariamente un síndrome de espalda fallida.",
                ],
                "cierre": "Llévate estas cuatro llaves de supervivencia en revisión espinal: diseca siempre de lo sano hacia la cicatriz, retén los tornillos estables en infecciones tempranas, distingue cicatriz de reherniación con gadolinio y actúa en menos de 6 a 12 horas ante un hematoma epidural. Ponlo en práctica en el caso clínico.",
            },
            "guias": [
                {"t": "Chahoud J et al. — Management of Spinal Implant-Associated Infections (J Spine Surg / IDSA Principles)", "u": "https://pubmed.ncbi.nlm.nih.gov/25225636/"},
                {"t": "AOSpine / Global Spine Journal — Management of Incidental Durotomy and CSF Leaks in Spine Surgery", "u": "https://pubmed.ncbi.nlm.nih.gov/31218193/"},
                {"t": "AO Surgery Reference — Revision Spine Surgery and Complication Management", "u": "https://surgeryreference.aofoundation.org/spine/deformities"},
                {"t": "APSF / ASA Practice Advisory for Perioperative Visual Loss Associated with Spine Surgery (Anesthesiology 2019)", "u": "https://pubmed.ncbi.nlm.nih.gov/30531555/"},
            ],
            "tarjetas": [
                card("¿Cuál es el estudio de imagen de elección para confirmar una pseudoartrosis vertebral lumbar?", "Tomografía computarizada (TC) de cortes finos con reconstrucciones sagitales y coronales (superior a radiografías simples o dinámicas)."),
                card("¿Por qué deben tomarse siempre 5 cultivos anaerobios prolongados al revisar una pseudoartrosis aparentemente aséptica?", "Porque hasta 15–25 % esconden infecciones indolentes de bajo grado por Cutibacterium acnes o Staphylococcus epidermidis."),
                card("¿Cuál es la vía de rescate más exitosa (>95 %) para una pseudoartrosis sintomática tras ACDF cervical multinivel?", "Fusión e instrumentación POSTERIOR con tornillos de masa lateral (evita reentrar por la cicatriz anterior con riesgo laríngeo/esofágico)."),
                card("¿Cómo se previene una durotomía incidental al disecar en una cirugía lumbar de revisión con fibrosis densa?", "Identificando primero hueso anatómico virgen proximal o distal para localizar el plano epidural limpio y avanzar de lo sano hacia la cicatriz."),
                card("¿Cómo se distingue en una RM lumbar con gadolinio una cicatriz epidural de una hernia discal recurrente?", "La cicatriz epidural fibrosa REALZA homogéneamente con gadolinio; la hernia discal recurrente NO realza en su centro (solo fino halo periférico)."),
                card("¿Cuál es la conducta correcta ante una fístula cutánea activa de líquido cefalorraquídeo posoperatoria?", "Reexploración quirúrgica pronta y cierre hermético de duramadre y fascia (o drenaje lumbar controlado) para evitar meningitis bacteriana; nunca solo reforzar piel."),
                card("¿Cuándo se RETIENEN vs cuándo se RETIRAN los tornillos pediculares en una infección profunda de columna instrumentada?", "Infección temprana (<3 m) antes de fusionar con tornillos fijos -> RETENER instrumentación + desbridamiento + ATB; Infección tardía con fusión sólida o tornillos flojos -> RETIRAR todo."),
                card("¿Qué patrón evolutivo de la proteína C reactiva (PCR) posoperatoria alerta precozmente de una infección espinal profunda?", "Un segundo pico ascendente de PCR a partir de los días 5–7 tras el descenso esperado después del pico fisiológico del día 3."),
                card("¿Qué ventana temporal maximiza la recuperación neurológica al evacuar un hematoma epidural posoperatorio sintomático?", "Idealmente dentro de las primeras 6 a 12 horas desde el inicio del deterioro neurológico."),
                card("¿Qué dos signos obligan a sospechar perforación de grandes vasos anteriores (aorta/ilíacos) durante una discectomía lumbar profunda?", "Hipotensión súbita e inexplicable con taquicardia intraoperatoria SIN sangrado masivo visible en la herida posterior -> cerrar rápido, supino y cirugía vascular urgente."),
                card("¿Qué medidas previenen la neuropatía óptica isquémica (ceguera posoperatoria) en cirugías espinales largas en decúbito prono?", "Soporte facial neutro sin presión ocular, ligera elevación cefálica (Trendelenburg inverso), control de sangrado/anemia, evitar hipotensión y balance cuidadoso de cristaloides/coloides."),
                card("¿Cómo aumenta la fijación de un tornillo pedicular revisado en hueso severamente osteoporótico?", "Tornillo de rescate más ancho/largo, trayectoria ósea cortical (CBT) o tornillos fenestrados aumentados con 1.5–2 mL de cemento PMMA bajo fluoroscopía lateral."),
            ],
            "preguntas": [
                preg("Un paciente operado hace 3 semanas de descompresión y fusión instrumentada L3-L5 consulta por fiebre de 38.4 °C, eritema y secreción purulenta abundante por la herida con PCR en ascenso (160 mg/L). Los tornillos están completamente bien fijos y la fusión obviamente aún no consolida. ¿Cuál es el manejo quirúrgico correcto?", ["Desbridamiento quirúrgico radical, 5 cultivos profundos, lavado abundante (>=6–9 L), RETENER los tornillos pediculares bien fijos y terapia antibiótica dirigida 6 semanas (+ supresión oral hasta consolidar)", "Retirar de inmediato todos los tornillos y barras dejando los segmentos inestables", "Tratar exclusivamente con cefalexina oral en casa sin abrir la herida", "Realizar una osteotomía de sustracción pedicular"], 0, "En infecciones tempranas (<3 meses) con instrumentación estable, retener el material mientras se desbrida radicalmente previene colapso neurológico y logra curación."),
                preg("Un hombre de 58 años operado hace 18 meses de fusión posterolateral L4-S1 presenta retorno de lumbalgia mecánica severa; la TC muestra ausencia de fusión en L5-S1 y rotura de la barra izquierda. ¿Cuál es la estrategia de revisión con mayor probabilidad de éxito definitivo?", ["Descartar infección oculta (VSG/PCR + 5 cultivos), optimizar tabaco/vitamina D y añadir soporte intersomático anterior 360° (ALIF/TLIF L5-S1) + revisión posterior con mayor rigidez y anclaje pélvico S2AI", "Cambiar únicamente la barra rota sin tocar los discos ni aportar injerto", "Dejar los tornillos rotos y recetar opioides de por vida", "Hacer solo infiltración facetaria en L5-S1"], 0, "Añadir fusión intersomática 360° (especialmente ALIF en L5-S1) más anclaje robusto resuelve tanto la biología como la falla mecánica de la pseudoartrosis."),
                preg("Un paciente operado de microdiscectomía L5-S1 hace 1 año vuelve con ciática recurrente intensa en S1. En la RM lumbar CON GADOLINIO observas una masa en el receso lateral izquierdo que NO capta contraste en su interior y muestra solo un fino realce periférico. ¿Qué indica este hallazgo?", ["Hernia discal recurrente (candidata a nueva descompresión si falla manejo conservador)", "Cicatriz epidural fibrosa pura (que realza homogéneamente)", "Hematoma subdural agudo", "Absceso tuberculoso del psoas"], 0, "El tejido discal herniado es avascular y no capta gadolinio en su centro, a diferencia de la cicatriz epidural vascularizada que realza intensamente."),
                preg("A las 16 horas de una descompresión y fijación L2-L5, un paciente desarrolla dolor lumbar insoportable refractario a morfina, pérdida progresiva de fuerza en ambas piernas (2/5) y globo vesical. ¿Cuál es la acción inmediata más importante?", ["Elevar PAM >=85 mmHg, solicitar RM urgente (o pasar directo a quirófano si es inequívoco) para evacuar de urgencia un hematoma epidural compresivo idealmente en <6–12 horas", "Esperar 24 horas para ver si baja el edema quirúrgico con esteroides orales", "Colocar una sonda Foley y revalorar en la consulta de la próxima semana", "Retirar los puntos de piel en piso sin pasar a quirófano"], 0, "El hematoma epidural sintomático es una emergencia absoluta cuya ventana de recuperación neurológica óptima es <6–12 horas."),
                preg("Al octavo día tras una cirugía de revisión lumbar complicada con durotomía reparada, el paciente acude con cefalea ortostática intensa y goteo continuo de líquido cristalino a través del centro de la herida quirúrgica. ¿Cuál es la conducta obligatoria?", ["Reexploración quirúrgica pronta para reparar herméticamente la fístula de LCR y cerrar la fascia en capas (previniendo meningitis bacteriana)", "Colocar dos grapas superficiales en urgencias y mandarlo a casa", "Dejar drenaje de succión negativa máxima por la herida", "Aplicar solo crema antibiótica tópica"], 0, "Una fístula cutánea activa de LCR comunica directamente el espacio subaracnoideo con el exterior y exige reparación definitiva oportuna."),
                preg("Durante una discectomía lumbar profunda L4-L5 en decúbito prono, el anestesiólogo avisa bruscamente que la presión arterial cayó de 115/70 a 55/30 mmHg con taquicardia de 140 lpm pese a que no ves sangrado significativo saliendo por la herida dorsal. ¿Qué complicación letal debes sospechar de inmediato?", ["Perforación retroperitoneal de la aorta o arteria/vena ilíaca común anterior al disco -> cerrar temporalmente rápido, voltear a supino y activar cirugía vascular de urgencia", "Hipotermia leve por aire acondicionado", "Parálisis posoperatoria de la raíz C5", "Infección del sitio quirúrgico por S. epidermidis"], 0, "La perforación del ligamento longitudinal anterior con pinza de disco sangra masivamente hacia el retroperitoneo sin llenar la herida dorsal; exige rescate vascular inmediato."),
                preg("¿Qué hallazgo en la evaluación preoperatoria de una pseudoartrosis cervical dolorosa tras ACDF C5-C7 hace que la fusión POSTERIOR con tornillos de masa lateral sea el rescate preferido?", ["Evita reentrar por el cuello anterior cicatricial (alto riesgo de lesión esofágica y parálisis del laríngeo recurrente) y logra tasas de fusión >95 %", "Es la única técnica que no requiere anestesia general", "Permite conservar 100 % de movilidad en C5-C7", "Elimina por completo el riesgo de infección"], 0, "La estabilización posterior comprime mecánicamente el foco de pseudoartrosis anterior evitando la morbilidad de una re-ACDF."),
                preg("¿Qué medida anestésica y posicional reduce el riesgo de neuropatía óptica isquémica (ceguera posoperatoria) en una revisión lumbar larga en decúbito prono?", ["Posición neutra de cabeza sin presión sobre globos oculares, ligera elevación cefálica, control estricto de sangrado/anemia y evitar hipotensión y sobrecarga masiva de cristaloides", "Mantener la cabeza por debajo del nivel del corazón en Trendelenburg profundo", "Permitir hemoglobina de 5.5 g/dL sin transfundir", "Apoyar directamente las órbitas sobre un rodillo rígido"], 0, "La congestión venosa orbitaria en prono + hipotensión + anemia + infusión masiva de cristaloides desencadenan neuropatía óptica isquémica posterior."),
            ],
            "caso": {
                "titulo": "Infección profunda temprana tras revisión lumbar instrumentada",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 61 años operado hace 19 días de revisión y extensión de fusión L3-S1 por enfermedad del segmento adyacente. Regresa por fiebre de 38.2 °C, dehiscencia parcial de 3 cm con salida de material purulento espeso y PCR que subió de 28 mg/L (día 7) a 185 mg/L hoy. Está neurológicamente intacto y la TC muestra todos los tornillos perfectamente fijos. ¿Cuál es la conducta quirúrgica correcta?",
                        "opciones": [
                            {"t": "Desbridamiento quirúrgico urgente en quirófano, 5 cultivos profundos independientes, lavado abundante (>=6–9 L), RETENER la instrumentación estable (retirando solo injerto suelto), cierre por planos (o VAC si muy contaminado) y 6 semanas de antibiótico dirigido", "ok": True, "ir": "n2", "fb": "Estándar de oro en ISQ temprana de columna instrumentada: erradica el tejido necrótico preservando la estabilidad mecánica hasta lograr la fusión."},
                            {"t": "Retirar todos los tornillos y barras L3-S1 hoy mismo para eliminar el metal", "ok": False, "ir": "n1", "fb": "Error grave a los 19 días: sin fusión ósea aún, retirar toda la instrumentación tras una revisión extensa desestabiliza la columna causando dolor severo, colapso y riesgo neurológico."},
                            {"t": "Tomar un hisopado superficial en urgencias y mandar a casa con amoxicilina-clavulanato 10 días", "ok": False, "ir": "n1", "fb": "Inaceptable: una infección profunda purulenta sobre instrumentación espinal no se cura con antibiótico oral sin desbridamiento quirúrgico."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante el desbridamiento profundo en quirófano identificas una colección purulenta subfascial alrededor de las barras y tomas 5 muestras de tejido profundo (antes de iniciar el antibiótico empírico IV, dado que el paciente no está en choque séptico). ¿Qué manejo microbiológico y de cierre optimiza la erradicación sin complicaciones?",
                        "opciones": [
                            {"t": "Irrigar con abundante solución salina, desbridar todo músculo desvitalizado, aplicar vancomicina tópica subfascial tras los cultivos, cerrar herméticamente sobre drenaje (o segundo vistazo en 48–72 h si persiste tejido necrótico) y ajustar el antibiótico IV/oral con infectología al tener cultivos", "ok": True, "ir": "fin", "fb": "Ejecución impecable: combina control mecánico de la fuente, diagnóstico microbiológico exacto y cierre seguro."},
                            {"t": "Empacar la herida abierta con gasas secas y dejarla cicatrizar por segunda intención durante 4 meses sobre las barras expuestas", "ok": False, "ir": "n2", "fb": "Dejar las barras abiertas al exterior garantiza sobreinfección polimicrobiana nosocomial e imposibilita la erradicación."},
                            {"t": "Usar únicamente agua oxigenada pura dentro del canal epidural abierto", "ok": False, "ir": "n2", "fb": "El peróxido de hidrógeno cerca de una duramadre expuesta o venas epidurales conlleva riesgo de embolia gaseosa y neurotoxicidad."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Los cultivos aíslan S. aureus sensible a meticilina. Tras desbridamiento radical, retención de implantes y 6 semanas de terapia dirigida (más ciclo oral con rifampicina/levofloxacino supervisado por infectología), la PCR se normaliza, la herida cicatriza limpiamente y la TC al año confirma artrodesis L3-S1 sólida.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Secuelas de trauma pélvico y acetabular
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-adv-secuelas-pelvis-acetabulo",
            "titulo": "Secuelas de trauma pélvico y acetabular",
            "anio": "R4",
            "bloque": 3,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Reconstrucción tardía, osteotomías pélvicas y artroplastia total de cadera compleja post-acetábulo",
            "minutos": 19,
            "preguntaInicial": "Un hombre de 52 años operado hace 4 años de una fractura de columna y pared posterior de acetábulo por abordaje de Kocher-Langenbeck acude con artrosis postraumática severa, dos placas posteriores bien fijas, defecto óseo segmentario de la pared posterior y osificación heterotópica Brooker grado III: ¿debes retirar obligatoriamente todas las placas previas, qué descartas primero antes de implantar la ATC y cómo reconstruyes el defecto de pared posterior?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Incluso cuando una fractura de pelvis o acetábulo recibe una reducción inicial cuidadosa, entre 15 % y 30 % de los acetábulos evolucionan a artrosis postraumática o necrosis avascular de la cabeza femoral, y las lesiones graves del anillo pélvico mal reducidas dejan secuelas incapacitantes (discrepancia de longitud, dolor sacroilíaco, oblicuidad pélvica al sentarse y dispareunia). El residente de cuarto año debe dominar la toma de decisiones ante malas uniones y no uniones pélvicas, así como la planificación y ejecución de la artroplastia total de cadera compleja post-acetábulo.",
                "secciones": [
                    {
                        "h": "1. Malas uniones y no uniones del anillo pélvico: indicaciones y cirugía en tres tiempos",
                        "rotulos": ["Síntomas de mala unión", "Cirugía en 3 tiempos", "Artrodesis sacroilíaca"],
                        "puntos": [
                            "Las malas uniones (consolidaciones viciosas) y no uniones del anillo pélvico se presentan tras manejo conservador insuficiente o falla de fijación de lesiones inestables (Tile B/C) y generan cuadros severos: dolor lumbar/sacroilíaco mecánico persistente (principal síntoma de no unión), acortamiento verdadero de la extremidad (>1.5–2 cm por ascenso de la hemipelvis), dolor isquiático al sentarse por rotación o prominencia de la tuberosidad, deformidad rotacional de la marcha y síntomas uroginecológicos (dispareunia severa o compresión vesical por ramas púbicas desplazadas hacia adentro).",
                            "La evaluación preoperatoria exige radiografías pélvicas completas (AP, inlet, outlet y tele-radiografía de extremidades inferiores para distinguir acortamiento real de oblicuidad pélvica funcional), TC 3D con reconstrucción volumétrica y evaluación neurológica y urológica (urología si hubo trauma uretral).",
                            "Regla de prudencia quirúrgica en malas uniones pélvicas: las osteotomías correctoras tardías del anillo pélvico son una de las cirugías de mayor morbilidad de toda la ortopedia (sangrado masivo >2–4 L, lesión del plexo lumbosacro 10–20 %, infección y pseudoartrosis). Clásicamente requieren una SECUENCIA EN TRES TIEMPOS (en el mismo día o escalonada): 1) Anterior (liberar/osteotomizar ramas o sínfisis) -> 2) Posterior (osteotomizar el sacro/articulación SI y reducir con fijación definitiva) -> 3) Anterior (fijación definitiva de la sínfisis/ramas). Por ello se reservan exclusivamente para pacientes jóvenes muy sintomáticos con discapacidad severa y deformidad >2–2.5 cm.",
                            "En cambio, cuando el problema dominante es dolor mecánico focal por artrosis o no unión sacroilíaca SIN gran deformidad traslacional, la artrodesis sacroilíaca (abierta o mínimamente invasiva con injerto y tornillos triangulares/iliosacros) logra gran alivio con mínima morbilidad.",
                            "En mujeres con dispareunia severa aislada por una rama púbica o fragmento óseo protruyendo hacia la vagina sin inestabilidad posterior, la ostectomía focal simple de la espícula ósea resuelve el síntoma sin reconstrucción mayor.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-secuelas-pelvis.svg",
                            "Algoritmo en secuelas de pelvis y acetábulo: malas uniones pélvicas, manejo de material previo y ATC compleja post-acetábulo.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Preparación preoperatoria de la ATC post-acetábulo: infección oculta, OH y nervio ciático",
                        "rotulos": ["Descartar infección primero", "Osificación Brooker III–IV", "Lesión ciática (hasta 5–8 %)"],
                        "puntos": [
                            "La artroplastia total de cadera secundaria tras fractura acetabular previa (ORIF previa o manejo conservador) es técnicamente mucho más demandante que una ATC primaria y conlleva tasas superiores de infección (3–7 %), lesión del nervio ciático (3–8 %), luxación y aflojamiento acetabular.",
                            "Paso diagnóstico #1 obligatorio en todo paciente con osteosíntesis acetabular previa candidato a ATC: DESCARTAR INFECCIÓN OCULTA (VSG, PCR séricas y artrocentesis guiada por ultrasonido/fluoroscopía antes de operar, más 5 cultivos profundos intraoperatorios). Si se confirma infección activa alrededor de las placas previas, se realiza un protocolo en DOS TIEMPOS (retiro de placas + resección de cabeza femoral + espaciador antibiótico -> ATC definitiva tras 6–8 semanas de antibióticos).",
                            "Estudio de imagen obligatorio: TC de pelvis con reducción de artefacto metálico (MAR-CT) para evaluar consolidación real de las columnas anterior y posterior (¿existe pseudoartrosis transversa oculta?), cuantificar el defecto óseo de techo/pared posterior, planear el retiro selectivo de tornillos y mapear masas de osificación heterotópica (OH, clasificación de Brooker I–IV).",
                            "Cuando existe osificación heterotópica severa (Brooker III–IV) que rodea el cuello o encierra el nervio ciático en la cara posterior, planificar resección cuidadosa identificando primero el nervio ciático proximal y distalmente en tejido sano, seguida de profilaxis anti-OH posoperatoria (radioterapia de dosis única 700 cGy dentro de las 72 h o indometacina 3–6 semanas).",
                            "La incidencia de lesión iatrogénica del nervio ciático es mucho mayor tras Kocher-Langenbeck previo porque el nervio queda englobado en fibrosis densa pegada a la placa posterior: mantener la rodilla flexionada, evitar disección posterior innecesaria si se puede entrar por vía anterior/anterolateral en casos seleccionados, o liberar meticulosamente el nervio sin traccionarlo.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis-atc.png",
                            "Artroplastia total de cadera compleja post-acetábulo: conservación selectiva de placa posterior bien fija, reconstrucción del techo y copa multiorificio porosa.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "3. Manejo del material de osteosíntesis previo y reconstrucción del lecho acetabular",
                        "rotulos": ["No retirar placas innecesarias", "Autoinjerto de cabeza femoral", "Copas trabeculares / cup-cage"],
                        "puntos": [
                            "Regla de oro sobre el material previo en ATC post-acetábulo (sin infección): NO RETIRES placas ni tornillos previos si están bien integrados y NO interfieren con el fresado ni con la colocación de la copa acetabular. Intentar desenterrar una placa ilioinguinal o posterior cubierta por hueso sano multiplica innecesariamente el sangrado, el tiempo quirúrgico y el riesgo de lesionar el nervio ciático o los vasos ilíacos.",
                            "Si uno o dos tornillos sobresalen en el fondo del acetábulo impidiendo fresar, se retiran selectivamente (teniendo siempre en quirófano destornilladores universales, extractores de tornillos rotos y fresas de carburo de tungsteno para cortar/fresar la punta del tornillo si no sale).",
                            "Para reconstruir defectos segmentarios de la pared posterior o del techo superolateral, el recurso biológico perfecto ya está en tus manos: el AUTOINJERTO ESTRUCTURAL DE LA PROPIA CABEZA FEMORAL RESECADA, tallado y fijado al ilion/pared posterior con 2 tornillos de compresión antes de fresar e implantar una copa altamente porosa de metal trabecular multiorificio con múltiples tornillos en el cuadrante posterosuperior.",
                            "En defectos grandes no contenidos o ante una PSEUDOARTROSIS TRANSVERSA / DE COLUMNA POSTERIOR (equivalente funcional a una discontinuidad pélvica), una copa hemisférica porosa sola fracasará por micromovimiento: debe estabilizarse primero la columna posterior con una placa de reconstrucción posterior + injerto óseo (o emplear una construcción 'cup-cage' / copa trabecular + aumento metálico).",
                            "Recordatorio sobre el centro de rotación: en fracturas acetabulares tratadas conservadoramente con protrusión medial severa, el centro de rotación suele haberse desplazado hacia medial y superior; reconstruir el fondo medial con injerto esponjoso impactado de la cabeza femoral (técnica de medial impaction grafting) y lateralizar la copa al nivel anatómico restaura el offset y la potencia abductora.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis-atc.png",
                            "Fijación estable de copa de revisión con tornillos sobre lecho acetabular reconstruido tras trauma previo.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Artroplastia aguda vs diferida en fracturas acetabulares geriátricas ('Fix and Replace')",
                        "rotulos": ["Signo de la gaviota", "Fijar columnas + copa porosa", "Carga inmediata geriátrica"],
                        "puntos": [
                            "Las fracturas acetabulares en adultos mayores (>65–70 años) representan hoy el grupo demográfico de crecimiento más rápido y suelen corresponder a fracturas de columna anterior + hemitransversa posterior o ambas columnas con impactación del techo superomedial ('signo de la gaviota' o gull sign) y protrusión medial de la cabeza femoral.",
                            "Cuando se tratan con ORIF aislada en ancianos con 'gull sign', conminución severa de la cúpula o daño condral/fractura de la cabeza femoral, la tasa de conversión a ATC en menos de 2 años supera el 30–50 %; por ello la estrategia combinada 'FIX AND REPLACE' (ORIF aguda para estabilizar las columnas + ATC primaria en el mismo tiempo quirúrgico) ha ganado amplio respaldo.",
                            "Claves técnicas del 'Fix and Replace': 1) Estabilizar primero la columna posterior y/o anterior con placas de reconstrucción (o tornillos percutáneos de columna) para crear un marco mecánico sólido que soporte la copa; 2) Implantar una copa de revisión altamente porosa multiorificio (o caja/anillo reforzado) fijada con múltiples tornillos al ilion e isquion; 3) Usar cabeza grande o inserto de DOBLE MOVILIDAD para neutralizar la inestabilidad aguda; y 4) Vástago femoral cementado en fémur Dorr C osteoporótico.",
                            "La gran ventaja geriátrica del 'Fix and Replace' es permitir CARGA PROGRESIVA TEMPRANA (similar a una fractura de cadera), reduciendo drásticamente las complicaciones del encamamiento prolongado y evitando una segunda cirugía mayor.",
                            "Por el contrario, en pacientes ancianos con fractura acetabular desplazada pero sin conminución grave ni gull sign donde se logra buena congruencia secundaria, un manejo inicial conservador o ORIF seguido de ATC diferida a los 3–6 meses (una vez consolidada la fractura) sigue siendo una alternativa válida cuando el centro no cuenta con ambos equipos simultáneamente.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-secuelas-pelvis.svg",
                            "Comparación de indicaciones entre ORIF aislada, 'Fix and Replace' agudo y ATC diferida en trauma acetabular.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Manejo de secuelas urológicas, dolor neuropático y complicaciones de la ATC secundaria",
                        "rotulos": ["Estenosis uretral / disfunción", "Doble movilidad protectora", "Seguimiento a largo plazo"],
                        "puntos": [
                            "En pacientes con fractura de anillo pélvico previa que sufrieron ruptura de uretra posterior o lesión vesical, el seguimiento conjunto con urología maneja secuelas crónicas frecuentes: estenosis uretral (requiere uretroplastia anastomótica diferida), incontinencia y disfunción eréctil (presente en 25–40 % de varones tras lesiones APC III/VS por daño neurovascular de los nervios cavernosos; responde parcialmente a inhibidores de PDE-5 o manejo especializado).",
                            "En la ATC secundaria post-acetábulo, la tasa de LUXACIÓN posoperatoria es 2 a 3 veces mayor que en la ATC primaria debido a fibrosis capsular, cicatrización de rotadores externos y defectos de pared posterior; el uso liberal de insertos de DOBLE MOVILIDAD y la verificación rigurosa de la anteversión combinada reducen drásticamente esta complicación.",
                            "La supervivencia a 10 años de las ATC modernas post-acetábulo realizadas con copas altamente porosas y reconstrucción adecuada de defectos ha mejorado notablemente (alcanzando ~85–90 %, casi acercándose a la primaria aunque aún ligeramente inferior por la juventud relativa y actividad de estos pacientes).",
                            "En pacientes jóvenes (<50 años) con artrosis postraumática acetabular y buena alineación de columnas, utilizar superficies de fricción de ultra-bajo desgaste (cerámica sobre polietileno altamente entrecruzado) maximiza la longevidad evitando osteólisis temprana.",
                            "En la vigilancia posoperatoria inmediata tras ATC post-acetábulo, documentar minuciosamente la dorsiflexión del tobillo y del hallux al despertar (rama peronea del ciático) permite detectar y descomprimir de inmediato un hematoma tenso o un alargamiento excesivo.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis-atc.png",
                            "Protección de la estabilidad protésica y longevidad articular mediante reconstrucción porosa y doble movilidad.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Abordaje multidisciplinario y rehabilitación en secuelas complejas de pelvis",
                        "rotulos": ["Equipos trauma + artroplastia", "Prevención de TVP/OH", "Rehabilitación funcional"],
                        "puntos": [
                            "Los casos de 'Fix and Replace' y de ATC post-acetábulo con pseudoartrosis de columnas se benefician enormemente del trabajo en pareja entre el cirujano de trauma pélvico-acetabular y el cirujano de reconstrucción articular.",
                            "En toda cirugía compleja secundaria de pelvis o acetábulo, prevé desde el preoperatorio ácido tranexámico, cell saver, profilaxis tromboembólica extendida (28–35 días) y, ante resección de osificación heterotópica Brooker III–IV, coordina previamente con radiooncología para la sesión única de 700 cGy en las primeras 72 horas posoperatorias.",
                            "La rehabilitación en reconstrucciones con autoinjerto estructural grande de cabeza femoral o estabilización de pseudoartrosis de columna suele mantener carga parcial protegida 6 semanas antes de progresar a carga total libre.",
                            "En pacientes con secuelas neurológicas crónicas del plexo lumbosacro (pie caído permanente >18 meses), valorar una transferencia del tendón tibial posterior al dorso del pie (o AFO de fibra de carbono) mejora radicalmente la marcha tras resolver el dolor de cadera.",
                            "Integrar salud mental y rehabilitación laboral desde el inicio acelera la reincorporación productiva de adultos jóvenes que sufrieron traumas pélvicos de alta energía.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-secuelas-pelvis.svg",
                            "Protocolo integral perioperatorio y de rehabilitación en reconstrucciones tardías pélvicas y acetabulares.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Secuela pélvica / acetabular", "Estudio clave", "Conducta quirúrgica", "Alerta / regla de oro"],
                    "filas": [
                        ["Mala unión pélvica grave", "TC 3D + tele-Rx", "Osteotomía 3 tiempos (solo casos severos)", "Altísima morbilidad (sangrado y plexo)"],
                        ["Artrosis post-ORIF acetábulo", "VSG/PCR/aspirado + TC MAR", "ATC con copa porosa + autoinj. cabeza fem.", "NO retirar placas bien fijas que no estorben"],
                        ["Pseudoartrosis columna + artrosis", "TC 3D", "Placa posterior + copa porosa / cup-cage", "Copa hemisférica sola fracasa por movimiento"],
                        ["Fractura acetabular anciano (gull)", "TC 3D", "'Fix and Replace' (ORIF + ATC + doble mov.)", "Permite carga temprana y evita 2.ª cirugía"],
                    ],
                },
                "banderas_rojas": [
                    "Implantar una ATC secundaria tras ORIF de acetábulo sin descartar primero infección oculta mediante VSG, PCR y artrocentesis: riesgo catastrófico de infección periprotésica inmediata.",
                    "Retirar innecesariamente placas ilioinguinales o posteriores bien integradas que no interfieren con el fresado de la copa: dispara el sangrado, el tiempo quirúrgico y la lesión del nervio ciático o vasos ilíacos.",
                    "Colocar una copa hemisférica estándar sola sobre una pseudoartrosis móvil de columna posterior o transversa: el micromovimiento impide la osteointegración y causa aflojamiento precoz.",
                    "Resecar osificación heterotópica Brooker III–IV alrededor de la cadera sin indicar profilaxis posoperatoria (radioterapia 700 cGy o indometacina): tasa altísima de recidiva de la anquilosis.",
                ],
                "perlas": [
                    "Regla de oro del hardware previo en ATC post-acetábulo sin infección: deja las placas bien fijas en su sitio y retira solo los tornillos que interfieren con el fresado.",
                    "La propia cabeza femoral resecada es el autoinjerto estructural perfecto para reconstruir defectos de la pared posterior o del techo acetabular.",
                    "En ATC post-acetábulo, el uso de copas altamente porosas multiorificio e insertos de doble movilidad reduce drásticamente el aflojamiento y la luxación.",
                    "El protocolo 'Fix and Replace' (estabilizar columnas + ATC primaria en el mismo tiempo) es una herramienta clave en fracturas acetabulares geriátricas con signo de la gaviota ('gull sign').",
                    "Las osteotomías correctoras de malas uniones del anillo pélvico (secuencia anterior-posterior-anterior en 3 tiempos) se reservan solo a deformidades graves muy incapacitantes por su altísima morbilidad.",
                ],
            },
            "guion": {
                "entrada": "Las fracturas graves de pelvis y acetábulo no terminan cuando el paciente sale de terapia intensiva: meses o años después llegan a consulta las secuelas —malas uniones dolorosas, osificación heterotópica y artrosis postraumática con placas retenidas—. Hoy vas a dominar cómo evaluar estas reconstrucciones tardías, cuándo dejar o quitar el material previo y cómo ejecutar una artroplastia de cadera post-acetábulo segura.",
                "puentes": [
                    "Empecemos por las malas uniones y no uniones del anillo pélvico: por qué la cirugía correctora en tres tiempos se reserva a casos muy seleccionados y cuándo basta una artrodesis sacroilíaca.",
                    "Pasemos ahora a la artroplastia total de cadera post-acetábulo y sus tres controles preoperatorios obligatorios: descartar infección, mapear la osificación heterotópica y proteger el nervio ciático.",
                    "Revisemos la regla de oro del material previo y cómo usar la propia cabeza femoral resecada y las copas trabeculares para reconstruir paredes y columnas.",
                    "Analicemos la estrategia 'Fix and Replace' en fracturas acetabulares geriátricas con signo de la gaviota para lograr carga inmediata.",
                    "Veamos el manejo integral de las secuelas urológicas, el valor de la doble movilidad y los resultados actuales de supervivencia de estas prótesis.",
                    "Cerramos con el trabajo en equipo entre trauma pélvico y artroplastia y las pautas de profilaxis y rehabilitación.",
                ],
                "cierre": "Llévate estas cuatro reglas prácticas: descarta siempre infección oculta antes de convertir un acetábulo a prótesis, nunca retires placas viejas que no te estorben al fresar, aprovecha la cabeza femoral como autoinjerto y usa doble movilidad ante riesgo elevado de luxación. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "Bellabarba C et al. — Cementless Acetabular Reconstruction After Acetabular Fracture (JBJS Am 2001)", "u": "https://pubmed.ncbi.nlm.nih.gov/11407795/"},
                {"t": "Mears DC, Velyvis JH — Acute Total Hip Arthroplasty for Selected Displaced Acetabular Fractures (JBJS Am 2002)", "u": "https://pubmed.ncbi.nlm.nih.gov/11792772/"},
                {"t": "Matta JM, Dickson KF, Markovich GD — Surgical Treatment of Pelvic Nonunions and Malunions (CORR 1996)", "u": "https://pubmed.ncbi.nlm.nih.gov/8769454/"},
                {"t": "AO Surgery Reference — Acetabular Fractures: Acute THA & Posttraumatic Salvage", "u": "https://surgeryreference.aofoundation.org/orthopedic-trauma/adult-trauma/acetabulum"},
            ],
            "tarjetas": [
                card("¿Cuál es la secuencia quirúrgica clásica para corregir una mala unión compleja del anillo pélvico con desplazamiento vertical y rotacional severo?", "Secuencia en 3 tiempos (anterior -> posterior -> anterior): liberar adelante, osteotomizar y fijar atrás, y fijar definitivamente adelante."),
                card("¿Qué estudio diagnóstico es obligatorio antes de convertir una fractura acetabular previamente operada (ORIF) a una ATC?", "VSG, PCR séricas y artrocentesis guiada (descartar infección oculta alrededor del material previo) + TC con reducción de artefacto metálico (MAR-CT)."),
                card("¿Cuál es la regla de oro respecto a las placas previas de acetábulo al realizar una ATC secundaria sin infección?", "NO retirar placas bien fijas que no interfieran con el fresado ni con la posición de la copa; retirar solo tornillos prominentes en el lecho acetabular."),
                card("¿Cuál es el autoinjerto estructural ideal y disponible en quirófano para reconstruir un defecto de pared posterior o techo durante una ATC post-acetábulo?", "La propia cabeza femoral resecada durante la cirugía, tallada y atornillada al ilion/pared posterior."),
                card("¿Qué ocurre si se coloca una copa hemisférica porosa estándar sobre una pseudoartrosis móvil de la columna posterior sin estabilizarla?", "El micromovimiento de la discontinuidad impide la osteointegración y provoca aflojamiento temprano; requiere placa posterior + injerto o construcción cup-cage."),
                card("¿Qué profilaxis posoperatoria es obligatoria tras resecar osificación heterotópica Brooker III–IV durante una ATC post-acetábulo?", "Radioterapia de dosis única de 700 cGy dentro de las primeras 72 horas posoperatorias o indometacina 25 mg c/8 h por 3–6 semanas."),
                card("¿En qué consiste el concepto 'Fix and Replace' en fracturas acetabulares del adulto mayor?", "Fijación interna aguda de las columnas para crear un lecho estable + implantación inmediata de una ATC (copa porosa multiorificio + doble movilidad) en el mismo acto quirúrgico."),
                card("¿Qué signo radiográfico en ancianos con fractura acetabular predice fracaso de la ORIF aislada y orienta hacia 'Fix and Replace'?", "El 'signo de la gaviota' (gull sign: impactación marginal severa del techo superomedial), junto con conminución de la cúpula o daño de la cabeza femoral."),
                card("¿Por qué el riesgo de lesión del nervio ciático es elevado (3–8 %) en la ATC posterior tras un Kocher-Langenbeck previo?", "Porque el nervio ciático queda englobado en fibrosis densa adherida a la placa posterior y a la osificación heterotópica."),
                card("¿Qué componente acetabular reduce eficazmente el alto riesgo de luxación tras ATC post-acetábulo?", "Un inserto de DOBLE MOVILIDAD (junto con restauración exacta del centro de rotación y la anteversión combinada)."),
                card("¿Cuál es la conducta en una mujer con dispareunia severa causada por una espícula ósea de rama púbica desplazada sin inestabilidad posterior?", "Ostectomía focal simple de la prominencia ósea sin necesidad de osteotomías mayores del anillo pélvico."),
                card("¿Qué debe hacerse si el aspirado preoperatorio de una cadera con artrosis post-ORIF acetabular resulta positivo para infección bacteriana?", "Protocolo en dos tiempos: retiro de material infectado + resección cefálica + espaciador antibiótico + 6 semanas de antibióticos -> ATC definitiva tras erradicar infección."),
            ],
            "preguntas": [
                preg("Un hombre de 52 años operado hace 4 años por fractura de pared y columna posterior de acetábulo (2 placas posteriores) desarrolla artrosis postraumática severa. VSG, PCR y artrocentesis son negativos; la TC muestra consolidación sólida de ambas columnas, un defecto segmentario de la pared posterior y 1 tornillo único rozando el fondo acetabular. ¿Cuál es el plan quirúrgico más eficiente y seguro?", ["Dejar intactas las placas posteriores bien cubiertas de hueso, retirar únicamente el tornillo prominente, reconstruir la pared posterior con autoinjerto de la cabeza femoral resecada e implantar copa trabecular multiorificio + doble movilidad", "Desenterrar y retirar ambas placas posteriores completas primero aunque estén cubiertas de hueso sano", "Hacer un recambio en dos tiempos con espaciador aunque la infección esté descartada", "Indicar artrodesis de cadera en un hombre de 52 años"], 0, "Dejar las placas bien fijas que no estorban reduce sangrado y protege al nervio ciático; la cabeza femoral resecada reconstruye perfectamente la pared posterior."),
                preg("Antes de programar una ATC en un paciente que tuvo ORIF acetabular hace 2 años, ¿qué paso diagnóstico preoperatorio es innegociable?", ["Descartar infección oculta mediante VSG, PCR y artrocentesis guiada (y tomar cultivos profundos en quirófano)", "Administrar antibiótico oral empírico 2 semanas antes", "Solicitar únicamente una radiografía AP simple", "Omitir estudios de laboratorio si no hay fiebre"], 0, "Una infección subclínica sobre las placas previas provoca infección periprotésica inmediata si no se diagnostica antes de implantar la prótesis."),
                preg("Una paciente de 74 años sufre fractura acetabular de columna anterior + hemitransversa posterior con severa impactación superomedial del techo ('signo de la gaviota'), protrusión medial y lesión condral de la cabeza femoral. ¿Qué estrategia quirúrgica le permite carga temprana evitando una segunda operación por artrosis rápida?", ["'Fix and Replace' agudo: estabilización de columnas con placa/tornillos + ATC con copa altamente porosa multiorificio, doble movilidad y vástago cementado", "Tracción esquelética en cama durante 12 semanas", "ORIF exclusiva prometiendo que no desarrollará artrosis", "Resección de Girdlestone primaria"], 0, "En ancianos con gull sign y daño de cabeza femoral, el Fix and Replace agudo evita el altísimo fracaso temprano de la ORIF aislada y permite deambulación precoz."),
                preg("Durante una ATC post-acetábulo necesitas resecar un puente extenso de osificación heterotópica Brooker grado IV posterior que bloquea la flexión de cadera. ¿Qué medida posoperatoria reduce drásticamente la recurrencia de la osificación?", ["Radioterapia profiláctica de dosis única (700 cGy) dentro de las primeras 72 horas o indometacina 3–6 semanas", "Inmovilización con yeso pelvipédico por 8 semanas", "Administrar suplementos altos de calcio y vitamina D", "Fisioterapia forzada sin ninguna profilaxis anti-OH"], 0, "La radioterapia en dosis única (700 cGy <72 h) o AINE como indometacina bloquean la diferenciación osteoblástica de las células mesenquimales tras resecar OH."),
                preg("En la TC preoperatoria de una ATC post-acetábulo descubres una pseudoartrosis móvil completa de la columna posterior (discontinuidad entre el ilion y el isquion). ¿Cómo debes manejarla en quirófano?", ["Estabilizar primero la columna posterior con placa de reconstrucción posterior + injerto óseo (o construcción cup-cage) para lograr un lecho rígido que permita osteointegrar la copa", "Impactar una copa hemisférica estándar sola esperando que pegue la fractura", "Usar únicamente cemento acrílico dentro del foco móvil", "Dejar la columna posterior inestable sin tornillos"], 0, "Sin estabilidad mecánica de las columnas, la copa se moviliza y fracasa rápidamente."),
                preg("Un paciente de 34 años con fractura pélvica vertical (Tile C) tratada conservadoramente hace 2 años acude con dolor sacroilíaco incapacitante, acortamiento real de 3.5 cm y rotación externa fija severa de la hemipelvis que le impide sentarse y trabajar. Si se decide reconstrucción correctora, ¿en qué consiste la estrategia clásica de Matta?", ["Reconstrucción mediante osteotomías en 3 tiempos (anterior -> posterior -> anterior) en centro de referencia, informando claramente la alta morbilidad vascular y neurológica", "Una osteotomía simple de fémur distal", "Un cinturón pélvico elástico ambulatorio", "Solo fisioterapia lumbar por 5 años"], 0, "Las malas uniones pélvicas tridimensionales graves solo ceden liberando el anillo anterior y posterior en secuencia controlada de 3 tiempos."),
                preg("Al convertir a ATC una fractura acetabular tratada conservadoramente hace 10 años que consolidó con protrusión medial profunda de la cabeza femoral, ¿cómo se restaura el centro de rotación anatómico?", ["Mediante injerto esponjoso impactado de la cabeza femoral en el fondo medial ('impaction grafting') + copa hemisférica porosa apoyada en el reborde intacto", "Fresando todavía más profundamente hacia el interior de la pelvis", "Colocando una copa diminuta muy arriba en el ilion (high hip center extremo)", "Dejando la cabeza femoral antigua in situ"], 0, "El injerto impactado de la propia cabeza femoral reconstruye la pared medial y lateraliza el centro de rotación a su posición biomecánica."),
                preg("¿Qué estructura nerviosa debe explorarse inmediatamente al despertar al paciente de una ATC post-acetábulo por vía posterior y cuál de sus divisiones es la más vulnerable?", ["El nervio ciático, siendo su división PERONEA COMÚN (dorsiflexión del tobillo y del hallux) la más vulnerable a la tracción e isquemia", "El nervio obturador (extensión del codo)", "El nervio cubital", "El nervio frénico"], 0, "La división peronea del ciático está fija proximalmente en la escotadura y distalmente en el cuello del peroné, sufriendo primero ante cualquier tracción o hematoma."),
            ],
            "caso": {
                "titulo": "ATC compleja post-acetábulo con placas previas y defecto de pared posterior",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un arquitecto de 51 años operado hace 4 años por fractura de columna y pared posterior de acetábulo derecho (vía Kocher-Langenbeck, 2 placas posteriores) consulta por dolor inguinal severo y rigidez progresiva. Radiografía y TC MAR muestran artrosis postraumática terminal, columnas sólidamente consolidadas, defecto segmentario de 2 cm en el borde posterosuperior del acetábulo y osificación heterotópica Brooker grado III posterior. VSG 12 mm/h, PCR 3 mg/L y artrocentesis negativa. ¿Cómo planeas el abordaje y el manejo de las placas previas?",
                        "opciones": [
                            {"t": "Identificar y proteger cuidadosamente el nervio ciático en la fibrosis posterior, resecar la OH Brooker III, DEJAR las placas bien fijas retirando solo los tornillos que estorben el fresado, reconstruir la pared posterior con autoinjerto de la cabeza femoral resecada e implantar copa porosa multiorificio + doble movilidad", "ok": True, "ir": "n2", "fb": "Plan quirúrgico de especialista: ahorra morbilidad evitando quitar placas cubiertas de hueso, aprovecha la cabeza femoral como autoinjerto estructural y blinda la estabilidad con doble movilidad."},
                            {"t": "Dedicar las primeras 3 horas a tallar el hueso sano alrededor de ambas placas posteriores para extraer hasta el último milímetro de metal previo", "ok": False, "ir": "n1", "fb": "Error clásico: desenterrar placas integradas sin infección multiplica el sangrado, debilita la columna posterior y pone en gran peligro al nervio ciático."},
                            {"t": "Implantar una copa primaria sin tornillos dejando sin cubrir el defecto posterosuperior de 2 cm", "ok": False, "ir": "n1", "fb": "Alto riesgo de falta de osteointegración, aflojamiento precoz y luxación posterior recurrente."},
                        ],
                    },
                    "n2": {
                        "texto": "La reconstrucción con autoinjerto de cabeza femoral, copa trabecular multiorificio y doble movilidad concluye con excelente estabilidad y nervio ciático intacto. ¿Qué medida posoperatoria específica en las primeras 72 horas evita que vuelva a crecer la osificación heterotópica Brooker III recién resecada?",
                        "opciones": [
                            {"t": "Administrar profilaxis anti-OH: radioterapia de dosis única de 700 cGy dentro de las primeras 72 horas posoperatorias (o indometacina 25 mg c/8 h por 3–6 semanas con gastroprotección)", "ok": True, "ir": "fin", "fb": "Indicación exacta: tras resecar una OH Brooker III–IV, la profilaxis en las primeras 72 h reduce drásticamente la recurrencia de anquilosis."},
                            {"t": "No indicar profilaxis porque la OH nunca vuelve a crecer una vez resecada", "ok": False, "ir": "n2", "fb": "Falso: sin profilaxis, la recurrencia de OH tras resección en pacientes de alto riesgo supera el 50–70 %."},
                            {"t": "Inmovilizar la cadera en reposo absoluto en cama por 4 semanas", "ok": False, "ir": "n2", "fb": "La inmovilización prolongada aumenta rigidez y TVP sin prevenir la formación de osificación heterotópica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "El paciente recibe 700 cGy en dosis única a las 36 horas y cumple 6 semanas de carga parcial protegiendo el autoinjerto estructural. Al año camina sin dolor ni cojera, sin recurrencia de OH y con osteointegración completa de la copa.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Cirugía oncológica compleja y pelvis oncológica
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-adv-pelvis-oncologica-3d",
            "titulo": "Cirugía oncológica compleja y pelvis oncológica",
            "anio": "R4",
            "bloque": 3,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Resecciones pélvicas (Enneking-Dunham), prótesis impresas en 3D y sarcomas recurrentes",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 44 años presenta un condrosarcoma grado II de 10 cm localizado en la región periacetabular (zona II de Enneking-Dunham) sin metástasis pulmonares ni invasión de los vasos ilíacos externos: ¿qué ventajas aportan la planeación virtual con guías de corte personalizadas (PSI) y una hemiprótesis pélvica impresa en 3D de titanio poroso, y cuál sigue siendo la complicación posoperatoria más frecuente en cirugía pélvica oncológica?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La cirugía oncológica de la pelvis y del sacro, junto con el manejo de los sarcomas localmente recurrentes, representa el escenario quirúrgico más exigente de la oncología ortopédica. La anatomía tridimensional intrincada, la ausencia de barreras compartimentales rígidas, la cercanía inmediata de vasos ilíacos, plexo lumbosacro y vísceras pélvicas y el gran volumen tumoral al diagnóstico explican por qué las resecciones pélvicas presentan tradicionalmente mayores tasas de márgenes positivos e infección que las extremidades. Hoy, la navegación intraoperatoria, las guías de corte 3D y los implantes trabeculares impresos a medida han revolucionado el salvamento pélvico.",
                "secciones": [
                    {
                        "h": "1. Clasificación de Enneking-Dunham y selección estratégica de reconstrucción pélvica",
                        "rotulos": ["Zonas pélvicas I–IV", "I y III: no siempre reconstruir", "Zona II: el reto acetabular"],
                        "puntos": [
                            "La clasificación de Enneking y Dunham divide las hemipelvectomías internas (resecciones pélvicas conservadoras de la extremidad) en cuatro zonas anatómicas según la estructura resecada: Tipo I = ala ilíaca (entre articulación SI y techo acetabular); Tipo II = región periacetabular; Tipo III = anillo anterior (ramas isquiopúbicas); y Tipo IV = resección del ala sacra/sacro. Se añade el sufijo 'H' cuando se reseca simultáneamente la cabeza/fémur proximal (resección extraarticular de cadera) y son frecuentes las resecciones combinadas (ej. Tipo I+II o Tipo II+III).",
                            "Principio fundamental de reconstrucción pélvica: NO toda resección pélvica necesita un implante metálico masivo. En las resecciones Tipo III (ramas púbicas) casi NUNCA se requiere reconstrucción ósea (reparar solo el piso/pared inguinal con malla para prevenir hernias); en las resecciones Tipo I (ala ilíaca) muchos pacientes logran función excelente dejando un defecto sin prótesis o realizando reconstrucción biológica simple (peroné vascularizado o barras espinopélvicas) si se interrumpió la continuidad del anillo posterior.",
                            "Las resecciones Tipo II (PERIACETABULARES) constituyen el verdadero desafío reconstructivo al eliminar la articulación coxofemoral. Existen cuatro filosofías reconstructivas modernas: 1) Endoprótesis hemipélvica personalizada IMPRESA EN 3D de titanio poroso; 2) Prótesis modular con vástago cónico en 'cono de helado' (ice-cream cone / prótesis de pedestal anclada en el ilion remanente hacia la articulación SI); 3) Compuesto aloinjerto-prótesis (APC pélvico, menos usado hoy por alta tasa de fractura e infección); y 4) Reconstrucción SIN prótesis masiva —transposición de cadera ('hip transposition': suspender la cabeza femoral al ilion/sacro con malla sintética) o artrodesis iliofemoral—, que aunque deja acortamiento de 4–6 cm ofrece tasas mucho menores de infección profunda en niños o lechos irradiados.",
                            "La hemipelvectomía EXTERNA (amputación interilioabdominal) se reserva actualmente para invasión circunferencial irresecable de los vasos ilíacos externos Y el nervio ciático/plexo lumbosacro simultáneamente, contaminación tumoral masiva o sepsis pélvica mortal.",
                            "En tumores sacros primarios (cordoma sacro #1, condrosarcoma, TCG irresecable): preservar al menos una raíz S2 bilateral (y idealmente S3 unilateral) conserva el control esfinteriano vesical y anal en la mayoría de los pacientes; las sacrectomías altas por encima de S1 requieren reconstrucción espinopélvica (fijación L3/L4 a ilíacos con doble barra + peroné vascularizado).",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis3d.png",
                            "Endoprótesis hemipélvica periacetabular personalizada impresa en 3D en titanio poroso trabecular tras resección Enneking-Dunham tipo II.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "2. Planeación virtual, guías de corte 3D (PSI) e implantes pélvicos impresos en 3D",
                        "rotulos": ["Fusión TC + RM", "Guías de corte PSI", "Titanio trabecular 3D"],
                        "puntos": [
                            "El mayor reto oncológico en la pelvis siempre fue ejecutar osteotomías tridimensionales precisas a 1–2 cm del tumor sin invadirlo ni cortar la articulación sacroilíaca o el nervio ciático: históricamente las resecciones a manos libres tenían tasas de márgenes positivos intralesionales del 20–30 %.",
                            "La revolución tecnológica combina la FUSIÓN DIGITAL DE TC + RM (la TC aporta anatomía ósea cortical exacta y la RM marca la extensión tumoral intramedular y de partes blandas) para diseñar en 3D los planos exactos de osteotomía y fabricar GUÍAS DE CORTE ESPECÍFICAS PARA EL PACIENTE (PSI) impresas en 3D que encajan como llave en cerradura sobre crestas óseas anatómicas (o guiadas mediante navegación óptica intraoperatoria con O-arm), bajando los márgenes positivos a <5–10 %.",
                            "Sobre el defecto virtual exacto se fabrica mediante manufactura aditiva (fusión selectiva por láser o haz de electrones en polvo de titanio Ti6Al4V) una ENDOPRÓTESIS HEMIPÉLVICA PERSONALIZADA 3D: su cuerpo combina una estructura sólida mecánica con superficies altamente POROSAS TRABECULARES (tamaño de poro 500–800 micras, porosidad 65–75 %) en las interfaces hueso-metal para lograr osteointegración biológica rápida y permanente en el ilion o el sacro.",
                            "La prótesis 3D integra orificios pre-orientados en el diseño virtual para dirigir tornillos largos de compresión exactamente hacia las alas sacras S1/S2 o las columnas remanentes sin perforar los forámenes neurales, e incluye una copa preparada para cementar un inserto de DOBLE MOVILIDAD que minimiza la luxación.",
                            "Limitación operativa vital a considerar en la planeación: el diseño, manufactura, esterilización y logística de una prótesis 3D a medida suele tomar de 3 a 6 semanas; funciona perfectamente durante la quimioterapia neoadyuvante de un osteosarcoma o Ewing o en un condrosarcoma de crecimiento lento, pero no es apta para urgencias inmediatas ni tumores de crecimiento explosivo sin control sistémico.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-pelvis-oncologica.svg",
                            "Clasificación de Enneking-Dunham, flujo digital de prótesis pélvicas 3D y estrategia en sarcomas recurrentes.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Complicaciones críticas en pelvis oncológica: infección, sangrado y lesión neurovascular",
                        "rotulos": ["Infección profunda 20–35 %", "Control vascular previo", "Vigilancia visceral"],
                        "puntos": [
                            "La INFECCIÓN PROFUNDA DEL SITIO QUIRÚRGICO es la complicación más frecuente y devastadora de las reconstrucciones pélvicas con megaprótesis (incidencia 20–35 % incluso en centros de excelencia mundial), impulsada por tiempos quirúrgicos largos (6–10 h), grandes espacios muertos intrapélvicos que acumulan seroma/hematoma, inmunosupresión por quimioterapia, radioterapia previa y proximidad a la flora perineal/intestinal.",
                            "Estrategias modernas para reducir la infección en pelvis oncológica: 1) Preparación intestinal y colocación de catéteres ureterales doble J por urología en tumores voluminosos para identificar y proteger el uréter; 2) Cierre y obliteración del espacio muerto usando colgajos musculares pediculados (recto abdominal VRAM o glúteo mayor); 3) Recubrimientos antimicrobianos (plata) en la prótesis cuando están disponibles; y 4) Terapia de presión negativa incisional cerrada sobre la herida.",
                            "El sangrado intraoperatorio puede superar varios litros en tumores hipervasculares o resecciones sacras/pélvicas extensas: se previene mediante embolización arterial selectiva preoperatoria (24–48 h antes en metástasis renales, TCG o tumores sacros), control temporal de vasos ilíacos internos (o balón de oclusión aórtica infrarrenal en sacrectomías altas complejas), ácido tranexámico y protocolo de transfusión balanceada 1:1:1.",
                            "Las complicaciones mecánicas principales son la luxación de la cadera protésica (10–20 %, reducida con doble movilidad y preservación/reinserción del aparato abductor cuando es oncológicamente posible) y el aflojamiento aséptico o rotura de tornillos sacros a mediano plazo.",
                            "Si una prótesis pélvica 3D sufre infección profunda refractaria imposible de erradicar con desbridamiento y recambio modular, el rescate definitivo suele requerir extracción del implante y conversión a transposición de cadera ('cadera colgante') o espaciador temporal en 2 tiempos.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis3d.png",
                            "Fijación sacroilíaca de alta precisión y consideración de cobertura de partes blandas en cirugía pélvica oncológica.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Manejo estratégico de los sarcomas óseos y de partes blandas localmente recurrentes",
                        "rotulos": ["Re-estadificación completa", "Comité multidisciplinario", "Salvamento vs amputación"],
                        "puntos": [
                            "La recurrencia local de un sarcoma (incidencia ~5–10 % en extremidades tras resección amplia, hasta 20–30 % en pelvis o tras cirugías 'whoops' mal manejadas) es un marcador biológico ominoso asociado con un riesgo elevado de metástasis pulmonares sincrónicas o metacrónicas.",
                            "Paso obligatorio #1 ante toda sospecha de recurrencia local: confirmación histológica (biopsia con aguja gruesa para no confundirla con granuloma de cuerpo extraño, pseudotumor metálico o fibrosis posradiación) Y RE-ESTADIFICACIÓN SISTÉMICA COMPLETA (TC de tórax de alta resolución + PET-TC o RM local completa) antes de plantear cualquier rescate quirúrgico.",
                            "Si la enfermedad permanece localizada sin metástasis irresecables, el manejo en comité multidisciplinario evalúa dos preguntas críticas: 1) ¿Puede lograrse un NUEVO margen amplio negativo R0 preservando la extremidad? (a menudo requiere resección en bloque de piel irradiada, vasos reconstruidos con puente y colgajos libres vascularizados); y 2) ¿Qué terapias adyuvantes no se han agotado? (por ejemplo, radioterapia preoperatoria/braquiterapia si no fue irradiado antes, o quimioterapia de segunda línea).",
                            "Cuando un sarcoma de alto grado recurre localmente dentro de un lecho previamente irradiado invadiendo los vasos/nervios principales o contaminando el canal alrededor de una megaprótesis, intentar un segundo salvamento marginal conduce casi siempre a una segunda recurrencia mortal: en estos escenarios la AMPUTACIÓN curativa ofrece el mejor control local y mayor probabilidad de supervivencia.",
                            "En el caso particular de sarcomas de partes blandas retroperitoneales o pélvicos recurrentes de bajo grado (como liposarcoma bien diferenciado), las resecciones reiteradas con márgenes completos pueden ofrecer años de control sintomático.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-pelvis-oncologica.svg",
                            "Algoritmo de evaluación, re-estadificación y decisión entre re-salvamento y amputación en sarcomas recurrentes.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Resecciones complejas con reconstrucción vascular y manejo de tumores sacros",
                        "rotulos": ["Resección vascular en bloque", "Cordoma sacro y raíces S2–S3", "Terapia de protones"],
                        "puntos": [
                            "En cirugía oncológica compleja actual, la infiltración aislada de la arteria o vena femoral/poplítea o ilíaca externa ya NO impide necesariamente el salvamento si se realiza una resección vascular EN BLOQUE (sin 'pelar' el tumor de la adventicia, lo cual deja margen positivo) seguida de reconstrucción vascular inmediata (injerto autólogo de vena safena magna invertida o prótesis de PTFE) en conjunto con cirugía vascular.",
                            "Por el contrario, la infiltración tumoral franca del nervio ciático en la pierna/rodilla suele tener mal pronóstico funcional tras resección (aunque en pacientes seleccionados con resección aislada del ciático en el muslo, una órtesis AFO permite marcha funcional aceptable si conservan el cuádriceps y la piel plantar sana).",
                            "El cordoma sacro (tumor maligno de bajo grado derivado de restos de la notocorda, pico >50–60 años, masa presacra destructiva en línea media) es quimiorresistente y radiorresistente a radiación convencional; los tumores por debajo de S3 se tratan mediante sacrectomía posterior en bloque preservando esfínteres, mientras que los cordomas altos que invaden S1–S2 presentan altísima morbilidad neurológica tras sacrectomía total (incontinencia total y pérdida de estabilidad espinopélvica), por lo que hoy la RADIOTERAPIA DE PARTÍCULAS PESADAS (protones o iones de carbono a altas dosis) ofrece control local competitivo con menor morbilidad esfinteriana en casos seleccionados.",
                            "La coordinación con cirugía colorrectal y urología antes de una resección pélvica o sacra voluminosa (preparación intestinal, stents ureterales y eventual colostomía si hay invasión rectal) evita desastres intraoperatorios.",
                            "El uso de guías de navegación intraoperatoria (registro de TC/RM en tiempo real) resulta especialmente valioso en el sacro donde los puntos de referencia óseos posteriores son limitados.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis3d.png",
                            "Integración entre cirugía oncológica de precisión, navegación 3D y preservación neurovascular pélvica.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Rehabilitación pélvica oncológica y evaluación de resultados funcionales",
                        "rotulos": ["Carga gradual en 3D", "Escala MSTS pélvica", "Soporte psicosocial"],
                        "puntos": [
                            "La rehabilitación tras una reconstrucción hemipélvica 3D exige paciencia biológica: típicamente se mantiene carga parcial protegida (toque de pie o 20 % del peso) durante 6 a 8 semanas para evitar micromovimiento en la interfaz hueso-titanio poroso y permitir la osteointegración primaria, progresando luego a carga completa asistida con bastón hacia las 12 semanas.",
                            "Las puntuaciones funcionales MSTS tras hemipelvectomía interna con reconstrucción 3D moderna o cono de helado suelen ubicarse entre 60 % y 80 %, superiores a la hemipelvectomía externa (amputación interilioabdominal, ~30–40 % y altísimo gasto energético con prótesis de cesta canadiense).",
                            "En resecciones Tipo II tratadas con transposición de cadera (sin megaprótesis), el paciente aprende a caminar con un alza compensatoria en el zapato y suele alcanzar MSTS de ~60–70 % con la enorme ventaja de no tener riesgo de aflojamiento mecánico ni infección tardía de metal masivo.",
                            "La vigilancia oncológica posoperatoria (radiografías/TC de pelvis + TC de tórax cada 3 meses los primeros 2 años y cada 6 meses hasta 5–10 años) detecta tanto recurrencias tempranas como complicaciones mecánicas antes del colapso.",
                            "Ninguna cirugía oncológica pélvica debe emprenderse fuera de un centro multidisciplinario con banco de sangre completo, UCI, cirugía vascular, urología, cirugía plástica y oncología médica.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-pelvis-oncologica.svg",
                            "Resumen de resultados funcionales, vigilancia oncológica y cuidados posoperatorios en pelvis oncológica.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Resección Enneking-Dunham", "Estructura resecada", "Reconstrucción habitual", "Riesgo principal"],
                    "filas": [
                        ["Tipo I", "Ala ilíaca", "Sin prótesis o injerto/fijación posterior", "Lesión glútea superior / sacroilíaca"],
                        ["Tipo II", "Región periacetabular", "Prótesis 3D porosa / cono helado / transpos.", "Infección (20–35 %) y luxación (10–20 %)"],
                        ["Tipo III", "Ramas isquiopúbicas", "Sin prótesis ósea (solo malla pared/piso)", "Hernia inguinal/vesical y lesión obturador"],
                        ["Tipo IV (Sacro)", "Sacro / ala sacra", "Fijación espinopélvica si compromete S1", "Pérdida esfínteres (si sacrifica S2–S3 bilat.)"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una resección pélvica oncológica compleja sin planeación tridimensional (guías PSI o navegación) y sin equipo multidisciplinario (vascular/urología/plástica): dispara márgenes positivos y mortalidad hemorrágica.",
                    "Intentar 'pelar' un sarcoma pegado a la arteria ilíaca externa o femoral en lugar de resecar el vaso en bloque con puente vascular: deja margen positivo microscópico y recurrencia segura.",
                    "Reconstruir una resección pélvica Tipo III (ramas púbicas aisladas) con implantes metálicos masivos innecesarios: eleva el riesgo de infección sin aportar beneficio mecánico.",
                    "Operar una recurrencia local de sarcoma sin biopsia confirmatoria y sin re-estadificar completamente con TC de tórax/PET-TC: riesgo de cirugía mutilante fútil ante metástasis diseminadas.",
                ],
                "perlas": [
                    "Clasificación de Enneking-Dunham: I ala ilíaca, II periacetabular, III ramas isquiopúbicas, IV sacro (sufijo H si incluye fémur proximal).",
                    "Las guías de corte personalizadas 3D (PSI) diseñadas fusionando TC + RM reducen los márgenes positivos en resecciones pélvicas de ~25 % a <5–10 %.",
                    "La complicación más frecuente en endoprótesis pélvicas oncológicas es la INFECCIÓN PROFUNDA (20–35 %); obliterar espacio muerto con colgajos y evitar hematomas es vital.",
                    "En cirugía de cordoma sacro, preservar al menos las raíces S2 bilateralmente (e idealmente una raíz S3) conserva la continencia urinaria y fecal en la mayoría de los pacientes.",
                    "En sarcomas recurrentes dentro de campo previamente irradiado con invasión neurovascular, la amputación curativa supera en control local a un segundo salvamento marginal.",
                ],
            },
            "guion": {
                "entrada": "La pelvis oncológica es considerada por muchos el Everest de la cirugía ortopédica: no tiene compartimentos cerrados, concentra vasos gigantes y vísceras vitales y castiga severamente cualquier error de margen. Hoy vas a dominar cómo clasificar las resecciones de Enneking-Dunham, cómo la impresión 3D y las guías de corte cambiaron la precisión quirúrgica, y cómo abordar tanto los tumores sacros como los sarcomas recurrentes.",
                "puentes": [
                    "Empecemos ordenando el mapa anatómico con Enneking-Dunham y entendiendo por qué las zonas I y III rara vez necesitan una megaprótesis mientras la zona II define todo el reto.",
                    "Entremos al flujo digital moderno: cómo fusionar TC y RM para fabricar guías de corte personalizadas y prótesis hemipélvicas de titanio poroso impresas en 3D.",
                    "Revisemos la cara más dura de la pelvis oncológica: por qué la infección profunda alcanza hasta un 35 % y qué medidas preoperatorias y de cobertura la reducen.",
                    "Pasemos ahora a los sarcomas localmente recurrentes: la regla absoluta de re-estadificar antes de operar y cuándo la amputación salva la vida.",
                    "Analicemos las resecciones vasculares en bloque y el manejo moderno del cordoma sacro protegiendo las raíces S2 y S3.",
                    "Cerramos con la rehabilitación paciente que requiere la osteointegración 3D y las metas funcionales realistas para el paciente.",
                ],
                "cierre": "Llévate estas cuatro ideas clave: no reconstruyas con metal lo que no lo necesita (Tipo III), usa fusión TC-RM y guías 3D para lograr márgenes negativos en Tipo II, protege al máximo contra infección y sangrado en equipo multidisciplinario y re-estadifica siempre toda recurrencia local. Resuelve el caso clínico ahora.",
            },
            "guias": [
                {"t": "Enneking WF, Dunham WK — Resection and Reconstruction for Primary Neoplasms Involving the Innominate Bone (JBJS Am 1978)", "u": "https://pubmed.ncbi.nlm.nih.gov/701308/"},
                {"t": "Angelini A et al. — Custom-Made 3D-Printed Implants for Pelvic Reconstruction After Tumor Resection (Bone Joint J / JAAOS 2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/32349593/"},
                {"t": "Stacchiotti S et al. — Building a Global Consensus Approach to Chordoma (Lancet Oncol 2015)", "u": "https://pubmed.ncbi.nlm.nih.gov/25638683/"},
                {"t": "ESMO-EURACAN-GENTURIS Guidelines — Bone Sarcomas and Local Recurrence (Ann Oncol 2021)", "u": "https://pubmed.ncbi.nlm.nih.gov/34500044/"},
            ],
            "tarjetas": [
                card("¿Qué zonas anatómicas definen los tipos I, II, III y IV de Enneking-Dunham en resecciones pélvicas oncológicas?", "Tipo I: ala ilíaca; Tipo II: región periacetabular; Tipo III: ramas isquiopúbicas; Tipo IV: sacro (H: incluye cabeza/fémur proximal)."),
                card("¿En qué resección pélvica de Enneking-Dunham casi NUNCA se requiere reconstrucción ósea protésica?", "Tipo III (ramas isquiopúbicas: basta malla de pared/piso pélvico para prevenir hernias) y muchos casos de Tipo I aislada."),
                card("¿Qué dos modalidades de imagen se fusionan digitalmente para diseñar guías de corte 3D (PSI) en pelvis oncológica?", "TC de cortes finos (anatomía ósea cortical exacta) + RM (extensión tumoral intramedular y de partes blandas)."),
                card("¿Cuál es el beneficio oncológico demostrado de las guías de corte 3D (PSI) y navegación en resecciones pélvicas?", "Reducen drásticamente la tasa de márgenes quirúrgicos positivos intralesionales de ~20–30 % a <5–10 %."),
                card("¿Qué característica superficial de las endoprótesis pélvicas impresas en 3D en titanio permite su fijación biológica definitiva?", "Interfaces altamente porosas trabeculares (poros de 500–800 micras, porosidad 65–75 %) que promueven osteointegración rápida en el ilion y sacro."),
                card("¿Cuál es la complicación posoperatoria más frecuente y devastadora tras reconstrucciones pélvicas oncológicas con prótesis?", "La infección profunda del sitio quirúrgico (incidencia 20–35 %), seguida de luxación de cadera (10–20 %)."),
                card("¿Qué alternativa reconstructiva SIN prótesis metálica masiva se emplea en resecciones periacetabulares Tipo II en niños o lechos irradiados?", "La transposición de cadera ('hip transposition' suspendiendo el fémur al ilion/sacro con malla) o artrodesis iliofemoral, con mucha menor infección profunda."),
                card("¿Qué raíces nerviosas sacras deben preservarse en una sacrectomía por cordoma para conservar continencia vesical y anal?", "Preservar al menos las raíces S2 bilateralmente (e idealmente una raíz S3 unilateral); sacrificar S2 bilateral produce pérdida esfinteriana."),
                card("¿Cuál es la conducta obligatoria ante un sarcoma pegado circunferencialmente a la arteria ilíaca externa o femoral sin invasión nerviosa irreversible?", "Resección vascular EN BLOQUE junto con el tumor + puente vascular (safena/PTFE) con cirugía vascular; NUNCA 'pelar' el tumor de la pared arterial."),
                card("¿Qué dos pasos son obligatorios ANTES de operar una sospecha de recurrencia local de un sarcoma?", "1) Confirmación histológica con biopsia por aguja gruesa; y 2) Re-estadificación sistémica completa (TC de tórax + PET-TC/RM local)."),
                card("¿Qué terapia radiante avanzada ha ganado papel clave en cordomas sacros altos (S1–S2) para evitar la morbilidad esfinteriana de la sacrectomía total?", "Radioterapia de partículas pesadas (protones o iones de carbono a altas dosis conformadas)."),
                card("¿Qué medida urológica preoperatoria facilita identificar y proteger el uréter durante resecciones pélvicas voluminosas?", "Colocación preoperatoria de catéteres ureterales (doble J o temporales) por urología antes de la disección intrapélvica."),
            ],
            "preguntas": [
                preg("Un paciente de 44 años presenta condrosarcoma grado II periacetabular (Enneking-Dunham Tipo II) sin metástasis pulmonares ni invasión neurovascular. ¿Qué ventaja clave aporta el flujo digital 3D (fusión TC-RM + guías de corte PSI + implante poroso 3D) frente a la resección a manos libres?", ["Logra osteotomías con márgenes negativos precisos (<5–10 % positivos) y un ajuste anatómico exacto en titanio trabecular poroso con tornillos pre-orientados", "Permite eliminar la cirugía usando solo quimioterapia", "Reduce a 0 % el riesgo de infección profunda", "Evita la necesidad de estudios de imagen previos"], 0, "Las guías PSI diseñadas sobre TC+RM aumentan drásticamente la exactitud de los márgenes y la prótesis 3D trabecular facilita osteointegración estable."),
                preg("¿Cuál es la complicación posoperatoria más frecuente que amenaza la supervivencia del implante tras una reconstrucción hemipélvica oncológica Tipo II?", ["Infección profunda del sitio quirúrgico (20–35 %)", "Fractura del peroné distal", "Síndrome del túnel carpiano", "Tendinitis bicipital"], 0, "Por el gran espacio muerto, tiempo prolongado y cercanía perineal, la infección profunda (20–35 %) es el principal reto en pelvis oncológica."),
                preg("Un hombre de 50 años tiene un condrosarcoma grado II estrictamente confinado a la rama isquiopúbica superior e inferior derecha (Enneking-Dunham Tipo III) respetando completamente el acetábulo. Tras resección amplia en bloque, ¿qué reconstrucción ósea necesita?", ["Ninguna reconstrucción ósea protésica (solo reparación del piso/pared inguinal con malla sintética para evitar hernias)", "Endoprótesis hemipélvica total con reemplazo de cadera", "Hemipelvectomía externa (amputación interilioabdominal)", "Artrodesis de rodilla"], 0, "Las resecciones Tipo III preservan el arco de carga sacro-acetabular; colocar metal masivo solo añade riesgo infeccioso innecesario."),
                preg("Un paciente de 63 años presenta un cordoma primario localizado en S3–S5 sin metástasis. Si se realiza sacrectomía posterior en bloque preservando ambas raíces S2 y la raíz S3 derecha, ¿cuál es el pronóstico esperado de control esfinteriano?", ["Conservación de la continencia vesical y anal en la gran mayoría de los pacientes", "Paraplejía completa inmediata en el 100 %", "Incontinencia urinaria y fecal irreversible obligatoria", "Pérdida completa de la estabilidad pélvica requiriendo amputación"], 0, "Preservar S2 bilateral (y una S3) mantiene inervación suficiente del piso pélvico y esfínteres; el sacrificio bilateral de S2 es lo que produce incontinencia total."),
                preg("Un paciente de 36 años con antecedente de osteosarcoma de muslo tratado hace 2 años con salvamento y radioterapia acude con una masa firme nueva de 5 cm junto a la cicatriz. ¿Cuál es la conducta inicial obligatoria?", ["Confirmar histológicamente mediante biopsia con aguja gruesa y realizar re-estadificación completa (RM local + TC de tórax / PET-TC) para discutir en comité oncológico", "Resecar marginalmente la masa hoy asumiendo cicatriz", "Amputar de inmediato sin biopsia ni TC de tórax", "Tratar con antibióticos orales por 4 semanas"], 0, "Toda sospecha de recurrencia requiere biopsia y re-estadificación sistémica completa antes de planear rescate o amputación."),
                preg("Durante una resección de sarcoma pélvico voluminoso, la RM muestra que el tumor rodea en 270° a la arteria ilíaca externa, pero el plexo lumbosacro y el nervio ciático están completamente libres y no hay metástasis. ¿Cuál es la táctica quirúrgica oncológicamente correcta?", ["Resección EN BLOQUE del tumor junto con el segmento arterial afectado y reconstrucción vascular inmediata (injerto de safena o PTFE) en equipo con cirugía vascular", "Disecar y 'pelar' el tumor raspando la adventicia de la arteria para no cortarla", "Abortar el salvamento y amputar siempre que haya contacto arterial aislado", "Dejar el fragmento tumoral pegado a la arteria y cerrar"], 0, "La invasión arterial aislada sin compromiso nervioso irremplazable permite salvamento seguro mediante resección vascular en bloque + puente."),
                preg("En un niño de 9 años con sarcoma de Ewing periacetabular (Tipo II) que recibió radioterapia local previa y necesita resección del acetábulo, ¿qué reconstrucción evita el altísimo riesgo de infección y fallas repetidas de una megaprótesis metálica en campo irradiado?", ["Transposición de cadera ('hip transposition', suspendiendo la cabeza femoral al ilion/sacro con malla sin implante metálico masivo)", "Prótesis total de cadera primaria no cementada", "Curetaje intralesional", "Dejar la herida abierta permanentemente"], 0, "La transposición de cadera ofrece muy baja tasa de infección en niños y tejidos irradiados con función MSTS de ~60–70 %."),
                preg("¿Por qué el diseño y fabricación de una prótesis pélvica personalizada impresa en 3D suele encajar perfectamente en el cronograma de un osteosarcoma o sarcoma de Ewing pélvico?", ["Porque su plazo logístico de 3 a 6 semanas transcurre en paralelo mientras el paciente recibe quimioterapia neoadyuvante sin retrasar la cirugía", "Porque se imprime en 10 minutos dentro del quirófano", "Porque elimina la necesidad de quimioterapia", "Porque sirve únicamente en urgencias de 24 horas"], 0, "El tiempo de manufactura de 3–6 semanas se sincroniza idealmente con las 8–12 semanas de quimioterapia neoadyuvante."),
            ],
            "caso": {
                "titulo": "Resección periacetabular Enneking-Dunham Tipo II con prótesis 3D personalizada",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Presentas en el comité de tumores a un hombre de 45 años con condrosarcoma convencional grado II de 9 cm en el acetábulo derecho (Enneking-Dunham Tipo II) sin metástasis pulmonares en TC de tórax. La RM muestra integridad de los vasos ilíacos externos y del nervio ciático con plano graso libre. ¿Cuál es el plan quirúrgico óptimo?",
                        "opciones": [
                            {"t": "Planeación digital fusionando TC + RM para fabricar guías de corte personalizadas (PSI) y una endoprótesis hemipélvica 3D en titanio poroso trabecular con copa de doble movilidad, más equipo multidisciplinario (urología para stent ureteral y cirugía plástica para cobertura)", "ok": True, "ir": "n2", "fb": "Estrategia de centro de referencia: garantiza márgenes amplios negativos precisos, osteointegración biológica duradera y prevención activa de complicaciones urológicas e infecciosas."},
                            {"t": "Administrar 10 semanas de quimioterapia MAP y luego realizar curetaje intralesional del acetábulo", "ok": False, "ir": "n1", "fb": "Doble error oncológico grave: el condrosarcoma grado II es quimiorresistente y el curetaje pélvico produce recurrencia irresecable casi segura."},
                            {"t": "Indicar hemipelvectomía externa (amputación interilioabdominal) de entrada pese a tener vasos y nervio ciático completamente libres", "ok": False, "ir": "n1", "fb": "Innecesariamente mutilante: con vasos ilíacos y nervio ciático libres de tumor, la hemipelvectomía interna con reconstrucción logra igual sobrevida y mucha mejor función."},
                        ],
                    },
                    "n2": {
                        "texto": "La resección con guías PSI logra márgenes amplios negativos y la prótesis 3D encaja con precisión fijada con tornillos sacros e ilíacos y copa de doble movilidad. Al planear el cierre y el posoperatorio, ¿qué medidas son esenciales para combatir la complicación más frecuente de esta cirugía?",
                        "opciones": [
                            {"t": "Obliterar el espacio muerto pélvico con cierre muscular meticuloso/colgajo (ej. glúteo o recto abdominal), hemostasia exhaustiva, apósito de presión negativa incisional y carga parcial protegida 6–8 semanas para favorecer la osteointegración del titanio poroso", "ok": True, "ir": "fin", "fb": "Manejo posoperatorio experto: ataca de raíz la infección profunda (20–35 %) y protege la estabilidad inicial de la interfaz porosa."},
                            {"t": "Dejar una cavidad vacía sin cerrar planos musculares y autorizar saltos y carga plena desde el día 1", "ok": False, "ir": "n2", "fb": "El espacio muerto acumula hematoma que se infecta rápidamente, y la sobrecarga inmediata provoca micromovimiento que impide la osteointegración."},
                            {"t": "Suspender toda vigilancia oncológica porque el condrosarcoma grado II no da metástasis", "ok": False, "ir": "n2", "fb": "El condrosarcoma grado II sí metastatiza al pulmón (15–25 %) y exige vigilancia seriada con TC de tórax y pelvis durante 5–10 años."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La herida cicatriza sin infección gracias al cierre sin espacio muerto. A las 8 semanas inicia carga progresiva y al año el paciente camina con bastón en exteriores (MSTS 76 %), con osteointegración sólida en TC y libre de enfermedad.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Cuidados paliativos ortopédicos
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r4-adv-paliativos-ortopedicos",
            "titulo": "Cuidados paliativos ortopédicos",
            "anio": "R4",
            "bloque": 3,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Estabilización rápida de metástasis óseas y vertebrales orientada a dolor, movilidad y calidad de vida",
            "minutos": 19,
            "preguntaInicial": "Un hombre de 69 años con cáncer de pulmón metastásico avanzado (metástasis hepáticas y cerebrales controladas, expectativa de vida estimada de 4 a 6 meses según PATHFx) sufre fractura patológica de la diáfisis femoral y dolor intenso al moverse en cama: ¿qué criterios pronósticos respaldan operarlo, qué técnica minimiza estancia hospitalaria permitiendo carga inmediata y cuándo es más ético optar por manejo paliativo no quirúrgico?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "En el paciente con cáncer avanzado y metástasis esqueléticas diseminadas, el objetivo del cirujano ortopedista cambia radicalmente de la curación oncológica radical hacia el alivio inmediato del dolor mecánico, la preservación de la dignidad y la recuperación rápida de la movilidad para que el paciente pase su valioso tiempo en casa con su familia, no internado en un hospital. En el cuarto año de residencia debes dominar las herramientas pronósticas de supervivencia (PATHFx, SORG), las técnicas mínimamente invasivas de estabilización paliativa en columna, pelvis y huesos largos, y el discernimiento bioético de cuándo operar y cuándo abstenerse.",
                "secciones": [
                    {
                        "h": "1. Filosofía de la ortopedia paliativa y estimación objetiva de la expectativa de vida",
                        "rotulos": ["Tiempo en casa sin dolor", "Modelos PATHFx y SORG", "Umbrales de supervivencia"],
                        "puntos": [
                            "La ortopedia paliativa no significa 'no hacer nada': significa intervenir con precisión proporcional a la expectativa de vida real del paciente para lograr cuatro metas inmediatas: 1) Eliminar el dolor mecánico agudo por fractura o inestabilidad; 2) Restaurar la marcha o las transferencias seguras (cama-silla-baño); 3) Facilitar los cuidados básicos de enfermería sin sufrimiento; y 4) Devolver al paciente rápidamente a su hogar y a su terapia sistémica.",
                            "Estimar la supervivencia únicamente por 'intuición clínica' suele ser inexacto (los médicos tendemos a sobreestimar la expectativa de vida en pacientes terminales); por ello se emplean modelos predictivos validados externamente como PATHFx (modelo bayesiano para metástasis de huesos largos) y los nomogramas SORG (Skeletal Oncology Research Group, para columna y extremidades), que integran tumor primario, estado funcional ECOG, metástasis viscerales/cerebrales, hemoglobina, albúmina y linfocitos.",
                            "Los tumores primarios muestran supervivencias medias muy distintas en la era actual de inmunoterapia y terapias dirigidas (por ejemplo, cáncer de pulmón con mutación EGFR/ALK o melanoma con inhibidores de puntos de control ahora sobreviven años, no meses!): consulta SIEMPRE al oncólogo médico antes de asumir un pronóstico terminal.",
                            "Umbrales orientativos clásicos de supervivencia para elegir complejidad quirúrgica: 1) Expectativa <4–6 semanas (fase agónica/terminal): evitar cirugía mayor -> manejo paliativo médico óptimo, órtesis confortable y radioterapia paliativa de dosis única; 2) Expectativa 6 semanas a 6 meses: estabilización rápida mínimamente invasiva (clavo intramedular, hemiartroplastia cementada, tornillos percutáneos espinales o cemento) que permita alta en 24–72 h; y 3) Expectativa >6–12 meses: reconstrucciones más duraderas (prótesis modulares, resección amplia en solitarias) que 'sobrevivan al paciente' sin fallar por fatiga.",
                            "Regla de oro paliativa: jamás sometas a un paciente con 3 meses de vida a una cirugía que requiera 3 meses de descarga o rehabilitación hospitalaria.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-paliativos-ortopedicos.svg",
                            "Algoritmo de ortopedia paliativa: estimación pronóstica (PATHFx/SORG), técnicas rápidas MIS y criterios éticos de no cirugía.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Estabilización mínimamente invasiva en metástasis vertebrales paliativas",
                        "rotulos": ["Tornillos percutáneos MIS", "Cifoplastia + ablación", "Reinicio rápido de QT/RT"],
                        "puntos": [
                            "En la columna vertebral metastásica del paciente paliativo (dolor mecánico incapacitante SINS >=10–13 o compresión epidural sintomática), la cirugía abierta tradicional extensa conlleva gran pérdida sanguínea, estancia prolongada y retraso de 4–6 semanas para iniciar radioterapia o terapia sistémica.",
                            "La cirugía de columna MÍNIMAMENTE INVASIVA (MIS) ha transformado la paliación espinal: la fijación pedicular percutánea (con o sin tornillos fenestrados aumentados con PMMA en hueso osteolítico), combinada con mini-descompresión tubular o cirugía de separación mini-abierta cuando hay compresión epidural Bilsky 2–3, reduce drásticamente el sangrado, el dolor incisional y la infección de herida.",
                            "Beneficio oncológico decisivo de la cirugía MIS espinal: gracias a las incisiones pequeñas con menor riesgo de dehiscencia, el paciente puede recibir radiocirugía estereotáctica (SBRT) o radioterapia externa y reanudar su terapia sistémica a los 7–14 días (en lugar de esperar 4–6 semanas).",
                            "Para metástasis vertebrales dolorosas sin inestabilidad grosera ni compresión medular severa (SINS 7–11), la combinación percutánea de ablación por radiofrecuencia (RFA) intralesional + cifoplastia con balón ('radiofrequency ablation + kyphoplasty') destruye tejido tumoral localmente y estabiliza el cuerpo vertebral de forma ambulatoria con alivio del dolor en >80 % dentro de las primeras 48 horas.",
                            "En pacientes parapléjicos completos (ASIA A) con más de 48–72 horas de paraplejía establecida y pronóstico corto, la descompresión quirúrgica tiene probabilidad mínima (<5–10 %) de recuperar la marcha y suele evitarse a favor de control paliativo del dolor y radioterapia.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-tumor-cifo.png",
                            "Concepto de estabilización espinal mínimamente invasiva y aumentación vertebral para alivio rápido del dolor mecánico.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "3. Estabilización rápida en pelvis periacetabular (Harrington percutáneo) y huesos largos",
                        "rotulos": ["Trípode percutáneo acetabular", "Clavos largos + cemento", "Húmero para muletas"],
                        "puntos": [
                            "Las metástasis periacetabulares (clasificación de Harrington: Clase I defectos contenidos, Clase II deficiencia pared medial, Clase III deficiencia techo/paredes) producen uno de los dolores mecánicos más atroces de la oncología, dejando al paciente postrado en cama incapaz de sentarse.",
                            "Mientras la reconstrucción abierta de Harrington clásica (ATC con anillo/caja reforzado + múltiples pines retrógrados de Steinmann cementados hacia el ilion) sigue siendo excelente para pacientes con buen pronóstico (>6–12 meses), la revolución paliativa actual para pacientes frágiles es la TÉCNICA PERCUTÁNEA DE TRÍPODE DE TORNILLOS + CEMENTOPLASTIA ACETABULAR (colocación percutánea guiada por fluoroscopía/navegación de 3 tornillos canulados largos de 6.5–8.0 mm en columnas anterior, posterior y transilíaca/techo más inyección percutánea de PMMA): cirugía de <90 min con mínimo sangrado que permite caminar con alivio dramático al día siguiente.",
                            "En fracturas patológicas o inminentes del fémur y la tibia (Mirels >=9), la fijación con clavo cefalomedular largo bloqueado (protegiendo todo el hueso) o hemiartroplastia bipolar cementada en cuello femoral garantiza carga total desde el día 1 y alta hospitalaria en 48–72 horas.",
                            "En el HÚMERO metastásico (frecuentemente subestimado), una fractura patológica impide al paciente comer, asearse y usar andadera o muletas si tiene lesiones en piernas: el enclavado intramedular anterógrado bloqueado (o placa con cemento PMMA en lesiones distales) devuelve independencia de inmediato con mínima morbilidad; y para lesiones metastásicas en la diáfisis radial/humeral en pacientes muy frágiles, los sistemas de osteosíntesis con polímero fotocurado intramedular ofrecen estabilización rápida.",
                            "Recuerda siempre coordinar radioterapia posoperatoria (a menudo hipofraccionada en 1 a 5 sesiones) abarcando el implante una vez cicatrizada la piel para evitar progresión osteolítica.",
                        ],
                        "figura": fig_png(
                            "r4-adv-nb3-pelvis-atc.png",
                            "Soporte periacetabular estable orientado a eliminar el dolor mecánico y recuperar deambulación precoz.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "4. Radioterapia paliativa, modificadores óseos y manejo multimodal del dolor oncológico",
                        "rotulos": ["RT dosis única 8 Gy", "Zoledronato / Denosumab", "Escalera analgésica OMS"],
                        "puntos": [
                            "La radioterapia externa paliativa es el pilar no quirúrgico más eficaz para el dolor óseo biológico tumoral (logrando alivio significativo en 60–80 % de los pacientes en 2 a 4 semanas): múltiples ensayos aleatorizados y metaanálisis demuestran que una DOSIS ÚNICA DE 8 Gy ofrece idéntico alivio del dolor que esquemas fraccionados largos (ej. 30 Gy en 10 fracciones), evitando al paciente terminal 10 viajes agotadores al hospital (aunque con una tasa ligeramente mayor de retratamiento si sobrevive mucho tiempo).",
                            "Los agentes modificadores óseos (ácido zoledrónico IV o denosumab SC) disminuyen significativamente las fracturas patológicas, la compresión medular y la hipercalcemia maligna; el ortopedista debe recordar la prevención de osteonecrosis mandibular (valoración dental previa) y de fracturas femorales atípicas en sobrevivientes prolongados.",
                            "En el control del dolor óseo metastásico (que mezcla componente nociceptivo inflamatorio, mecánico y neuropático), el esquema multimodal combina paracetamol/AINE (o COX-2 si no hay falla renal ni riesgo hemorrágico), corticosteroides en ciclos cortos (dexametasona para dolor por edema peritumoral o compresión nerviosa), opioides titulados adecuadamente con profilaxis obligatoria de estreñimiento y neuromoduladores (pregabalina/duloxetina) para dolor radicular.",
                            "La hipercalcemia maligna (frecuente en mieloma, mama, pulmón y riñón: confusión, poliuria, debilidad, acortamiento del QT) debe sospecharse y corregirse de inmediato antes de operar con hidratación salina intensa + ácido zoledrónico o denosumab + calcitonina en casos graves.",
                            "La derivación temprana a la especialidad de Cuidados Paliativos (simultánea al tratamiento oncológico y ortopédico, no solo en los últimos días de vida) ha demostrado en ensayos aleatorizados mejorar la calidad de vida, reducir hospitalizaciones innecesarias e incluso prolongar la supervivencia.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-paliativos-ortopedicos.svg",
                            "Integración de radioterapia de dosis única, analgesia multimodal y cuidados paliativos tempranos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Criterios bioéticos para abstenerse de cirugía y evitar encarnizamiento terapéutico",
                        "rotulos": ["Principio de proporcionalidad", "Futilidad quirúrgica", "Voluntades anticipadas"],
                        "puntos": [
                            "Uno de los actos de mayor sabiduría y compasión del residente de cuarto año es saber cuándo NO operar una fractura patológica: la cirugía en un paciente agónico o en falla orgánica múltiple (expectativa de días a pocas semanas) añade dolor de herida, estancia en UCI lejos de la familia y riesgo de morir en quirófano sin ningún beneficio funcional ('encarnizamiento terapéutico').",
                            "Criterios claros que favorecen manejo paliativo no quirúrgico: paciente encamado crónico previo sin potencial de ambulación (ECOG 4), expectativa de vida <2–4 semanas, coma o delirio irreversible, coagulopatía/falla orgánica refractaria o rechazo informado del paciente tras conocer riesgos y objetivos.",
                            "El manejo no quirúrgico de una fractura patológica terminal nunca equivale a abandono: implica inmovilización acolchada y confortable (férula liviana, órtesis funcional de Sarmiento en húmero o almohadillas que impidan movimiento doloroso al bañar al paciente), bloqueo nervioso regional paliativo (ej. bloqueo PENG o fascia ilíaca con catéter o neurolisis química en cadera terminal inoperable!), radioterapia paliativa de 8 Gy y analgesia parenteral óptima.",
                            "Conversar abiertamente sobre objetivos de cuidado ('goals of care') y documentar voluntades anticipadas y orden de reanimación antes de entrar a quirófano evita conflictos éticos dolorosos si ocurre un paro intraoperatorio.",
                            "El enfoque paliativo compasivo honra simultáneamente los principios de beneficencia, no maleficencia y autonomía.",
                        ],
                        "figura": fig_png(
                            "r3-col-nb3-tumor-cifo.png",
                            "Selección proporcional entre estabilización mínimamente invasiva y manejo paliativo no quirúrgico centrado en el confort.",
                            "Ilustración original de estudio para Resident Study (TyO R4).",
                        ),
                    },
                    {
                        "h": "6. Trabajo en equipo oncológico y seguridad perioperatoria en el paciente frágil",
                        "rotulos": ["Comunicación con oncología", "Neutropenia y anti-VEGF", "Egreso coordinado a casa"],
                        "puntos": [
                            "Antes de fijar una fractura en un paciente bajo quimioterapia activa, verificar siempre recuento absoluto de neutrófilos (riesgo séptico si <1,000/mm3 -> coordinar factor estimulante G-CSF con oncología), plaquetas (>=50,000/mm3 para cirugía de extremidades y >=100,000/mm3 para columna/neurocirugía) y uso reciente de fármacos antiangiogénicos (bevacizumab, lenvatinib, pazopanib -> altísimo riesgo de dehiscencia de herida).",
                            "En el manejo perioperatorio de fracturas femorales metastásicas con clavos largos o cementación, aplicar siempre las medidas anti-embolia grasa/BCIS (lavado del canal, ventilación distal, comunicación con anestesiología y optimización de volumen).",
                            "La profilaxis tromboembólica en el paciente oncológico ortopédico (doble factor de riesgo mayor: neoplasia activa + cirugía de miembro inferior/columna) es obligatoria durante al menos 28–35 días con HBPM o DOACs validados en oncología (apixabán/rivaroxabán/edoxabán, revisando interacciones y riesgo de sangrado GI).",
                            "Planificar el alta a domicilio desde el ingreso (coordinando cama hospitalaria en casa, andadera, enfermería domiciliaria y contacto con cuidados paliativos) maximiza los días de calidad que el paciente disfruta junto a sus seres queridos.",
                            "Acompañar con humanidad a un paciente en etapa paliativa recuerda que curar es posible a veces, aliviar casi siempre y consolar siempre.",
                        ],
                        "figura": fig_svg(
                            "r4-adv-paliativos-ortopedicos.svg",
                            "Checklist de seguridad oncológica perioperatoria (neutrófilos, plaquetas, anti-VEGF y egreso paliativo).",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Expectativa / escenario", "Herramienta clave", "Intervención recomendada", "Meta principal"],
                    "filas": [
                        ["Expectativa <2–4 semanas", "PATHFx / ECOG 4", "NO operar: bloqueo PENG/analgesia + férula + 8 Gy", "Confort máximo en casa / sin futilidad"],
                        ["Expectativa 6 sem–6 meses", "Fémur/húmero patológico", "Clavo largo / hemiartroplastia / trípode acetabular", "Carga inmediata y alta en 48–72 h"],
                        ["Columna inestable paliativa", "SINS >=10–13 / Bilsky", "Tornillos MIS + cifoplastia/separación + SBRT", "Reinicio de RT/QT en 1–2 semanas"],
                        ["Dolor óseo sin inestab.", "Mirels <=7 / SINS <=6", "RT paliativa dosis única 8 Gy + zoledrónico/denos.", "Evitar viajes repetidos y aliviar dolor"],
                    ],
                },
                "banderas_rojas": [
                    "Someter a un paciente agónico (expectativa <2–4 semanas, ECOG 4) a una cirugía mayor con alta mortalidad perioperatoria: encarnizamiento terapéutico evitable mediante bloqueos paliativos y analgesia óptima.",
                    "Subestimar la supervivencia de un paciente con cáncer de pulmón o melanoma sin consultar a oncología médica: las terapias dirigidas e inmunoterapia modernas logran supervivencias de años exigiendo implantes duraderos.",
                    "Operar electivamente una lesión metastásica en un paciente con neutropenia severa (<1,000/mm3), trombocitopenia grave o uso reciente de anti-VEGF sin coordinar con oncología: riesgo extremo de sepsis, hemorragia o dehiscencia.",
                    "Dejar una fractura patológica de húmero sin estabilizar en un paciente que necesita muletas o andadera para caminar: le arrebata de inmediato la independencia funcional.",
                ],
                "perlas": [
                    "Principio rector de la ortopedia paliativa: la construcción debe permitir CARGA INMEDIATA y sobrevivir al paciente, devolviéndolo a casa en 48–72 horas.",
                    "Usa modelos objetivos validados (PATHFx y SORG) junto con el oncólogo médico para estimar la supervivencia antes de elegir el grado de invasión quirúrgica.",
                    "En metástasis periacetabulares de pacientes frágiles, la fijación percutánea en trípode con 3 tornillos largos + cementoplastia alivia el dolor atroz con mínima morbilidad.",
                    "Para dolor óseo metastásico no complicado, una dosis única de radioterapia paliativa de 8 Gy ofrece el mismo alivio que 10 sesiones fraccionadas ahorrando viajes agotadores.",
                    "En fracturas de cadera de pacientes terminales inoperables, un bloqueo regional paliativo (PENG o fascia ilíaca/neurolisis) permite movilizar al paciente en cama sin dolor.",
                ],
            },
            "guion": {
                "entrada": "En la ortopedia paliativa no buscamos curar el cáncer ni construir la radiografía más compleja del congreso: buscamos quitar un dolor atroz en cuarenta y ocho horas y devolverle a un paciente semanas o meses de dignidad caminando en su casa con su familia. Hoy vas a dominar los modelos pronósticos PATHFx y SORG, las fijaciones paliativas mínimamente invasivas de columna y acetábulo, y el criterio bioético para saber cuándo operar y cuándo consolar sin bisturí.",
                "puentes": [
                    "Empecemos definiendo los objetivos de la ortopedia paliativa y por qué las herramientas pronósticas y la charla con oncología superan a la intuición clínica.",
                    "Pasemos a la columna metastásica paliativa: cómo los tornillos percutáneos, la cifoplastia con radiofrecuencia y la cirugía de separación aceleran la radioterapia.",
                    "Veamos el rescate rápido en pelvis y extremidades: el trípode percutáneo acetabular, los clavos largos con carga inmediata y la importancia del húmero.",
                    "Revisemos las herramientas no quirúrgicas esenciales: la radioterapia paliativa de dosis única de ocho grays, los modificadores óseos y el control de la hipercalcemia.",
                    "Entremos a la decisión ética más madura del R4: reconocer la futilidad quirúrgica al final de la vida y ofrecer confort real mediante bloqueos paliativos.",
                    "Cerramos con las precauciones oncológicas perioperatorias —neutrófilos, plaquetas, anti-VEGF y tromboprofilaxis— para un egreso seguro a casa.",
                ],
                "cierre": "Recuerda siempre el norte de la ortopedia paliativa: carga inmediata, estancia mínima, implante que dure más que el paciente y cero cirugías fútiles en la agonía. Pon a prueba tu criterio clínico y ético ahora en el caso clínico.",
            },
            "guias": [
                {"t": "Forsberg JA et al. — External Validation of the Bayesian Estimated Tools for Survival (PATHFx) in Skeletal Metastases (CORR / JBJS)", "u": "https://pubmed.ncbi.nlm.nih.gov/28141417/"},
                {"t": "Yang R et al. — Percutaneous Tripod Fixation and Cementoplasty for Periacetabular Metastatic Disease (JBJS Am 2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/32079884/"},
                {"t": "Chow E et al. — Update on the Systematic Review of Palliative Radiotherapy Trials for Bone Metastases (8 Gy Single Fraction, Clin Oncol)", "u": "https://pubmed.ncbi.nlm.nih.gov/22130630/"},
                {"t": "Temel JS et al. — Early Palliative Care for Patients with Metastatic Non-Small-Cell Lung Cancer (NEJM 2010)", "u": "https://pubmed.ncbi.nlm.nih.gov/20818875/"},
            ],
            "tarjetas": [
                card("¿Cuáles son los dos objetivos mecánicos fundamentales de cualquier fijación quirúrgica en ortopedia paliativa?", "Permitir CARGA TOTAL INMEDIATA (sin meses de descarga) y ser lo suficientemente duradera para 'sobrevivir al paciente'."),
                card("¿Qué dos herramientas pronósticas validadas ayudan a estimar la expectativa de vida en metástasis óseas y espinales?", "PATHFx (huesos largos) y los nomogramas SORG (columna y extremidades), siempre contrastados con el oncólogo médico."),
                card("¿Qué expectativa mínima aproximada de vida justifica una fijación paliativa rápida de hueso largo frente a manejo no quirúrgico?", "Al menos 4 a 6 semanas (para aliviar dolor mecánico y recuperar transferencias/marcha); <2–4 semanas en paciente agónico favorece manejo paliativo no quirúrgico."),
                card("¿Qué ventaja oncológica clave ofrece la fijación espinal percutánea (MIS) sobre la cirugía abierta extensa en metástasis vertebrales?", "Menor sangrado y heridas pequeñas que permiten iniciar radioterapia (SBRT) y reanudar quimioterapia en 7–14 días en lugar de 4–6 semanas."),
                card("¿En qué consiste la técnica percutánea de 'trípode' para metástasis periacetabulares dolorosas en pacientes frágiles?", "Inserción percutánea guiada por imagen de 3 tornillos largos canulados (columnas anterior, posterior y techo) + cementoplastia PMMA, logrando marcha precoz con mínimo sangrado."),
                card("¿Qué ventaja ofrece la radioterapia paliativa de DOSIS ÚNICA de 8 Gy frente a 10 sesiones fraccionadas en metástasis óseas no complicadas?", "Logra idéntico alivio del dolor (60–80 %) en una sola visita, evitando viajes repetidos agotadores al paciente terminal."),
                card("¿Por qué el manejo quirúrgico de una fractura patológica de húmero es altamente prioritario en el paciente paliativo?", "Porque devuelve la capacidad de comer, asearse y utilizar andadera o muletas para caminar (especialmente si tiene metástasis en piernas)."),
                card("¿Qué recurso analgésico intervencionista alivia eficazmente el dolor de una fractura patológica de cadera en un paciente terminal INOPERABLE?", "Bloqueo regional paliativo (bloqueo PENG o fascia ilíaca con catéter continuo o neurolisis química) + órtesis/almohadillas confortables."),
                card("¿Qué umbrales hematológicos básicos deben verificarse antes de operar una metástasis en un paciente bajo quimioterapia?", "Neutrófilos absolutos idealmente >=1,000/mm3 y plaquetas >=50,000/mm3 (extremidades) o >=100,000/mm3 (columna), además de suspender fármacos anti-VEGF."),
                card("¿Cuál es el manejo de urgencia de la hipercalcemia maligna preoperatoria?", "Hidratación vigorosa con solución salina isotónica + ácido zoledrónico o denosumab (+ calcitonina en casos graves sintomáticos)."),
                card("¿Qué demostró el ensayo clásico de Temel (NEJM) sobre la integración TEMPRANA de cuidados paliativos en cáncer metastásico?", "Mejora significativamente la calidad de vida, reduce depresión y hospitalizaciones innecesarias e incluso prolonga la supervivencia global."),
                card("¿Cuál es el pronóstico de recuperación de marcha en una paraplejía completa metastásica (ASIA A) establecida por más de 48–72 horas?", "Muy bajo (<5–10 %), por lo que en pacientes con expectativa corta suele evitarse una cirugía mayor de columna prefiriendo confort y radioterapia."),
            ],
            "preguntas": [
                preg("Un hombre de 69 años con cáncer de pulmón metastásico (mutación EGFR respondiendo a osimertinib, expectativa de vida estimada por oncología y PATHFx de 12–18 meses, ECOG 1) sufre una fractura patológica desplazada del cuello femoral. ¿Cuál es la conducta quirúrgica óptima?", ["Hemiartroplastia bipolar cementada (o ATC cementada) permitiendo carga total inmediata el día 1 y alta pronta a casa", "Abstenerse de operar por ser cáncer de pulmón estadio IV", "Colocar dos tornillos canulados percutáneos con 3 meses sin apoyar", "Tracción esquelética en cama 8 semanas"], 0, "Con terapias dirigidas modernas la supervivencia supera el año; la artroplastia cementada brinda carga inmediata y durabilidad para toda su expectativa."),
                preg("Una mujer de 78 años con cáncer de mama terminal en falla hepática y cerebral progresiva (ECOG 4, postrada en cama hace 2 meses, expectativa estimada de 10 a 14 días) sufre una fractura intertrocantérea patológica con dolor severo al cambiarla de posición. ¿Cuál es el manejo más ético y humano?", ["Evitar cirugía mayor fútil; coordinar bloqueo regional paliativo (PENG/fascia ilíaca o neurolisis), analgesia opioide óptima, inmovilización confortable y cuidados paliativos en casa/hospice", "Llevarla de urgencia a quirófano para reemplazo femoral proximal de 4 horas", "Instalar tracción transesquelética tibial pesada en terapia intensiva", "Retirar toda analgesia para no sedarla"], 0, "Con expectativa de 10–14 días y ECOG 4, la cirugía mayor es fútil y dañina; un bloqueo regional paliativo + analgesia óptima logra confort y dignidad."),
                preg("Un paciente de 66 años con metástasis lítica destructiva periacetabular (Harrington III) por mieloma múltiple tiene dolor 10/10 al apoyar, pero alta fragilidad cardiopulmonar (expectativa ~6 meses). ¿Qué intervención paliativa moderna alivia rápidamente el dolor mecánico con mínimo sangrado?", ["Fijación percutánea en trípode (3 tornillos canulados largos en columnas anterior, posterior y techo) + cementoplastia acetabular bajo guía de imagen", "Hemipelvectomía interna con prótesis 3D de 9 horas", "Artrodesis iliofemoral abierta", "Amputación interilioabdominal"], 0, "La técnica percutánea en trípode + cemento estabiliza el acetábulo en <90 min con mínimo sangrado y alivio dramático del dolor al apoyar."),
                preg("Un paciente con cáncer de próstata metastásico presenta dolor óseo focal en una costilla y una lesión ilíaca estable (sin riesgo de fractura ni compresión medular). ¿Qué esquema de radioterapia paliativa ofrece el mismo alivio del dolor minimizando los traslados al hospital?", ["Radioterapia paliativa en dosis única de 8 Gy", "Esquema prolongado de 30 sesiones durante 6 semanas", "Quimioterapia intratecal", "Cirugía resectiva amplia de la costilla"], 0, "Múltiples ECA demuestran equivalencia analgésica de 8 Gy en dosis única frente a esquemas largos en metástasis óseas no complicadas."),
                preg("Un hombre de 62 años con cáncer renal metastásico y metástasis en T10 con inestabilidad dolorosa (SINS 13) pero sin compresión medular requiere estabilización para volver a caminar y reiniciar inmunoterapia lo antes posible. ¿Qué ventaja clave ofrece la fijación pedicular percutánea (MIS) + cifoplastia frente a cirugía abierta extensa?", ["Mínimo sangrado y heridas pequeñas que permiten iniciar radioterapia estereotáctica (SBRT) y reanudar la terapia sistémica en 1–2 semanas", "Elimina la necesidad de radioterapia", "Cura definitivamente el cáncer renal", "Permite retirar los tornillos al mes"], 0, "La cirugía espinal MIS minimiza el riesgo de dehiscencia de herida, acelerando el reinicio de SBRT e inmunoterapia."),
                preg("Antes de programar una fijación intramedular femoral en un paciente con cáncer de colon metastásico que recibió quimioterapia y bevacizumab (inhibidor anti-VEGF) hace 10 días, ¿qué complicación específica debes anticipar y coordinar con oncología?", ["Riesgo elevado de dehiscencia severa de herida y sangrado por bevacizumab (además de verificar neutrófilos >=1,000 y plaquetas >=50,000)", "Hipersensibilidad al titanio exclusivamente", "Osificación heterotópica inmediata", "Consolidación ósea acelerada en 7 días"], 0, "Los fármacos antiangiogénicos como bevacizumab inhiben la cicatrización vascular de las heridas quirúrgicas y exigen coordinación estrecha y técnicas mínimamente invasivas."),
                preg("Una paciente con cáncer de mama metastásico y fractura inminente femoral llega a urgencias somnolienta, con poliuria, debilidad extrema y calcio sérico corregido de 14.2 mg/dL. ¿Qué debes corregir ANTES de llevarla a quirófano?", ["Tratar de urgencia la hipercalcemia maligna (hidratación salina intensa + ácido zoledrónico/denosumab + calcitonina si es severa) para prevenir arritmias y coma", "Pasarla inmediatamente a anestesia general sin corregir el calcio", "Administrar suplemento de calcio intravenoso", "Restringir líquidos por completo"], 0, "La hipercalcemia maligna >14 mg/dL es una emergencia metabólica potencialmente fatal que debe estabilizarse antes de cualquier anestesia."),
                preg("¿Por qué el estudio de Temel (NEJM) recomienda integrar a la especialidad de Cuidados Paliativos de manera TEMPRANA junto con oncología y ortopedia, y no solo en los últimos días de vida?", ["Porque mejora la calidad de vida, alivia síntomas físicos y emocionales, reduce intervenciones fútiles al final de la vida e incluso mejora la supervivencia", "Porque prohíbe realizar cualquier fijación ortopédica", "Porque sustituye a la radioterapia", "Porque únicamente se encarga de trámites administrativos"], 0, "Los cuidados paliativos tempranos integrados optimizan el bienestar global y las decisiones compartidas a lo largo de toda la enfermedad metastásica."),
            ],
            "caso": {
                "titulo": "Estabilización paliativa rápida vs encarnizamiento terapéutico en metástasis avanzadas",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un hombre de 67 años con cáncer de pulmón de células no pequeñas metastásico en terapia dirigida con buena respuesta sistémica (expectativa estimada por oncología y PATHFx de 10 a 14 meses, ECOG 1 previo). Ayer sufrió una fractura patológica desplazada en el tercio proximal del fémur derecho y tiene además una lesión lítica dolorosa en el acetábulo ipsilateral (Harrington II) sin fractura desplazada. Sus laboratorios muestran Hb 11.2, plaquetas 180,000 y calcio normal. ¿Cuál es la estrategia paliativa óptima?",
                        "opciones": [
                            {"t": "Realizar fijación quirúrgica rápida que permita carga inmediata y proteja todo el hueso (clavo cefalomedular largo bloqueado o hemiartroplastia/ATC cementada según capital proximal, valorando estabilización percutánea acetabular si duele al cargar) seguida de radioterapia paliativa posoperatoria", "ok": True, "ir": "n2", "fb": "Manejo paliativo de excelencia: con expectativa ~1 año y ECOG 1, estabilizar de forma robusta y rápida devuelve la marcha y el confort en días."},
                            {"t": "Rechazar la cirugía y dejarlo en cama con analgesia porque tiene cáncer de pulmón estadio IV", "ok": False, "ir": "n1", "fb": "Error de subtratamiento: con 10–14 meses de expectativa y buen estado funcional previo, dejar una fractura femoral sin fijar condena al paciente a meses de dolor atroz y postración."},
                            {"t": "Planear una hemipelvectomía interna con prótesis 3D a medida que tarde 6 semanas en fabricarse y 3 meses de descarga", "ok": False, "ir": "n1", "fb": "Desproporcionado en contexto paliativo metastásico: consumiría meses de espera y recuperación cuando existe una solución rápida con carga inmediata."},
                        ],
                    },
                    "n2": {
                        "texto": "Diez meses después, la enfermedad progresa a nivel cerebral y hepático (ECOG 4, somnoliento, expectativa estimada por oncología de 2 semanas) y el paciente sufre una fractura patológica no desplazada en el húmero izquierdo que le duele únicamente al moverlo para su aseo en cama. La familia pregunta angustiada si deben volver a operarlo. ¿Cuál es tu recomendación ética y clínica?",
                        "opciones": [
                            {"t": "Conversar con compasión (SPIKES) explicando que una cirugía bajo anestesia general en esta fase terminal sería riesgosa y fútil; ofrecer confort inmediato mediante órtesis funcional liviana acolchada (Sarmiento/cabestrillo), analgesia opioide optimizada y apoyo conjunto de cuidados paliativos en casa", "ok": True, "ir": "fin", "fb": "Verdadera madurez médica: evita el encarnizamiento terapéutico al final de la vida y asegura confort, paz y dignidad junto a su familia."},
                            {"t": "Operarlo hoy de urgencia con placa larga para que la radiografía del húmero quede anatómica", "ok": False, "ir": "n2", "fb": "Encarnizamiento terapéutico: operar a un paciente agónico (expectativa 2 semanas, ECOG 4) solo añade sufrimiento y riesgo de fallecer en quirófano."},
                            {"t": "Decir a la familia que ya no hay nada que hacer y suspender sus visitas de seguimiento", "ok": False, "ir": "n2", "fb": "El abandono jamás es aceptable: los cuidados paliativos activos y el alivio del dolor son un deber médico hasta el último momento."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La familia agradece profundamente tu honestidad y calidez. El paciente egresa a casa con el brazo cómodamente inmovilizado, dolor completamente controlado con infusión subcutánea paliativa y pasa sus últimas dos semanas rodeado de los suyos en paz.",
                    },
                },
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r4_block(3, lessons)
    print("OK: tyo-r4-b3.json guardado (5 temas + pósteres SVG + lote en tyo.json).")


if __name__ == "__main__":
    main()
