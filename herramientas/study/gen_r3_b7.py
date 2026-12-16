"""Generador de TyO R3 Bloque 7: Rehabilitación, Bioética e Investigación (Nivel R3).
Produce apps/study/galeria/tyo-r3-b7.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r3_helpers import card, fig_png, fig_svg, preg, save_r3_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r3-ges-rehab-protesis",
        "Rehabilitación ortopédica avanzada, órtesis y prescripción de prótesis de miembro",
        "Movilización precoz posartroplastia · Retorno deportivo LCA · Niveles K (K0–K4) en prótesis",
        [
            ("Artroplastia", "Día 0: bipedestación y marcha con andadera + bombas de tobillo · Meta ATR: extensión 0° y flexión >=90° al alta", "Control multimodal del dolor y edema permite recuperación acelerada; vigilar signo de alarma de rigidez en ATR (<90° a las 6–8 sem -> valorar MUA)."),
            ("Reconstrucción LCA", "Fases guiadas por CRITERIOS (no solo calendario): extensión 0° desde sem 1, control de derrame y cuádriceps", "Retorno al deporte de pivote (>=9 meses): índice de simetría de extremidades (LSI) >=90 % en fuerza y pruebas de salto + confianza psicológica."),
            ("Órtesis (AFO / KAFO)", "AFO (tobillo-pie): corrige pie caído (parálisis peronea) · KAFO: controla rodilla inestable", "AFO en ligera dorsiflexión frena el equino; AFO articulada permite movimiento controlado en rehabilitación neurológica."),
            ("Prótesis (K0–K4)", "K0: sin potencial de marcha · K1: traslados/casa · K2: comunidad limitada · K3: velocidad variable · K4: atleta/niño", "Componentes críticos: encaje (socket, causa #1 de rechazo si molesta), rodilla (microprocesador en K3–K4 reduce caídas) y pie dinámico de fibra de carbono."),
        ],
        nota="El gasto energético de la marcha sube ~25–40 % en amputación transtibial y ~65–100 % en transfemoral: preservar la rodilla salva independencia.",
    )
    write_clinical_svg(
        "r3-ges-eras-perioperatorio",
        "Manejo perioperatorio avanzado (ERAS en ortopedia): TXA, bloqueos y optimización",
        "Prehabilitación · Ácido tranexámico · Bloqueo canal aductor · Control glucémico y ayuno corto",
        [
            ("Preoperatorio", "Optimizar anemia (Hb >=12 g/dL, hierro IV), HbA1c <7.5–8 %, suspender tabaco >=4 sem y carga de carbohidratos 2 h antes", "Evitar ayunos prolongados de 12 h innecesarios (Guías ASA/ERAS: líquidos claros hasta 2 h antes reducen resistencia a la insulina y delirio)."),
            ("Ácido Tranexámico", "Antifibrinolítico (inhibe plasminógeno): 1 g IV (o 15 mg/kg) antes de incisión + 2.ª dosis a las 3 h (o tópico/oral)", "Reduce sangrado y transfusiones en ~50–70 % en ATC/ATR/columna SIN elevar el riesgo de TVP/TEP en múltiples ensayos y metaanálisis."),
            ("Analgesia Regional", "Bloqueo del CANAL DEL ADUCTOR (nervio safeno -> sensitivo puro, preserva fuerza del cuádriceps para caminar el día 0)", "Supera al bloqueo femoral clásico (que paralizaba el cuádriceps y causaba caídas). Combinar con infiltración periarticular (LIA) + IPACK en ATR."),
            ("Posoperatorio", "Deambulación en las primeras 4–6 h, evitar drenajes y sondas Foley de rutina, control glucémico 110–180 mg/dL", "Ahorro de opioides (paracetamol + AINE/COX-2 + gabapentinoides selectivos) disminuye náusea, íleo, delirio y estancia hospitalaria."),
        ],
        nota="El bloqueo del canal del aductor + ácido tranexámico + deambulación el día cero son el trío que transformó la artroplastia en cirugía ambulatoria segura.",
    )
    write_clinical_svg(
        "r3-ges-investigacion-kaplan",
        "Metodología de la investigación y bioestadística (Nivel R3): supervivencia y metaanálisis",
        "Curvas Kaplan-Meier · Datos censurados · Forest Plot e heterogeneidad I² · Avance de tesis",
        [
            ("Kaplan-Meier", "Estima probabilidad acumulada de supervivencia de implantes (ej. prótesis libre de revisión) a lo largo del tiempo", "Maneja DATOS CENSURADOS (pacientes perdidos de vista o vivos sin falla al final del estudio). Comparación de curvas: prueba de Log-Rank (o modelo de Cox -> Hazard Ratio)."),
            ("Metaanálisis", "Síntesis cuantitativa de estudios homogéneos visualizada en el FOREST PLOT (rombo global e IC 95 %)", "Si el IC 95 % del RR/OR cruza 1.0 (o diferencia de medias cruza 0), NO es estadísticamente significativo. Heterogeneidad I² >50–75 % exige modelo de efectos aleatorios."),
            ("Sesgos y Validez", "Sesgo de selección, medición, confusión y publicación (evaluado con FUNNEL PLOT asimétrico)", "Distinguir significancia estadística (p <0.05) de relevancia clínica (MCID: diferencia mínima clínicamente importante en escalas KOOS/DASH/ODI)."),
            ("Tesis de R3", "Pregunta PICO precisa -> protocolo aprobado por Comité de Ética/Investigación -> tamaño muestral -> análisis reproducible", "Registrar protocolos (PROSPERO/ClinicalTrials) y seguir guías de reporte: CONSORT (ECA), STROBE (observacionales) y PRISMA (revisiones sistemáticas)."),
        ],
        nota="Una diferencia con p = 0.001 de 2 puntos en una escala de 100 puede ser estadísticamente significativa pero clínicamente irrelevante si el MCID es de 10 puntos.",
    )
    write_clinical_svg(
        "r3-ges-seguridad-paciente",
        "Seguridad del paciente en cirugía ortopédica: lateralidad, TVP/TEP y auditoría de infecciones",
        "Protocolo Universal OMS · Riesgo tromboembólico · Bundle antiinfección (ISQ)",
        [
            ("Error Lateralidad", "Ortopedia concentra >40 % de los errores de sitio quirúrgico: 100 % prevenible con Protocolo Universal", "1) Verificación preoperatoria · 2) Marcaje indeleble del sitio CON el paciente despierto por el cirujano · 3) Pausa quirúrgica ('Time-Out') antes de incidir."),
            ("Tromboprofilaxis", "Estratificación de riesgo (Caprini / ICM-VTE): movilización temprana + compresión neumática + fármaco", "En ATC/ATR sin alto riesgo: AAS dosis baja (81–100 mg) es no inferior y más segura en sangrado que anticoagulantes potentes; alto riesgo (TVP previa, cáncer) -> HBPM/DOAC."),
            ("Bundle Infección", "Cefazolina 2 g IV (3 g si >=120 kg) dentro de los 60 min previos a incisión; redosificar cada 4 h o si sangrado >1.5 L", "Antisepsia con clorhexidina alcohólica, normotermia (>36 °C), glucemia <180 mg/dL, rasurado con recortadora (NUNCA navaja) y minimizar tráfico en quirófano."),
            ("Cultura Seguridad", "Auditoría prospectiva de tasas de infección (ISQ), notificación no punitiva de eventos centinela y análisis causa raíz", "El conteo estricto de gasas/compresas e instrumental y el uso sistemático de la Lista de Verificación OMS reducen mortalidad y complicaciones mayores."),
        ],
        nota="Marcar el sitio quirúrgico con tus iniciales junto al paciente despierto y hacer un Time-Out real con todo el equipo elimina el error de lateralidad.",
    )
    write_clinical_svg(
        "r3-ges-bioetica-comunicacion",
        "Bioética clínica, toma de decisiones compartida y relación ética con la industria",
        "4 principios bioéticos · Consentimiento informado · Conflictos de interés (COI)",
        [
            ("Principios Éticos", "Autonomía · Beneficencia · No maleficencia ('primum non nocere') · Justicia distributiva", "El consentimiento informado es un proceso continuo de diálogo (riesgos, beneficios, alternativas incluida NO operar), jamás solo una firma apresurada en camilla."),
            ("Decisión Compartida", "En cirugía electiva (artrosis, manguito, hernia discal), el paciente elige alineado con sus valores y metas reales", "Usar lenguaje claro sin jerga, expectativas realistas sobre dolor/rehabilitación y ayudas visuales mejora adherencia y reduce litigios."),
            ("Industria e Implantes", "Regla de transparencia absoluta (AAOS/Sunshine Act): declarar todo conflicto de interés (honorarios, regalías, becas)", "La elección del implante debe guiarse por evidencia de registros y beneficio al paciente, NUNCA por incentivos comerciales, viajes o obsequios."),
            ("Manejo del Error", "Comunicación honesta, empática y oportuna ('disclosure') ante una complicación o evento adverso", "Reconocer con claridad lo sucedido, explicar el plan de corrección y acompañar al paciente preserva la dignidad ética y reduce conflictos médico-legales."),
        ],
        nota="Nunca elijas un implante más caro o novedoso sin respaldo en registros nacionales solo por presión comercial: la lealtad del cirujano pertenece exclusivamente al paciente.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Rehabilitación ortopédica integral y órtesis/prótesis
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-ges-rehabilitacion-protesis",
            "titulo": "Rehabilitación ortopédica integral y órtesis/prótesis",
            "anio": "R3",
            "bloque": 7,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Protocolos acelerados posartroplastia y LCA, órtesis (AFO) y prescripción de prótesis (K0–K4)",
            "minutos": 19,
            "preguntaInicial": "Un hombre de 48 años con amputación transtibial postraumática bien cicatrizada desea regresar a caminar en terrenos irregulares, subir escaleras y variar su velocidad de marcha en su trabajo comunitario: ¿qué nivel funcional de Medicare (K0–K4) le corresponde, qué componentes protésicos debes prescribir (encaje, suspensión y pie) y por qué la conservación de su rodilla reduce drásticamente el gasto energético?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Una cirugía ortopédica técnicamente brillante solo alcanza su verdadero valor cuando se traduce en recuperación funcional real para el paciente. En el tercer año de residencia ya no basta con escribir en las indicaciones 'enviar a rehabilitación': debes prescribir protocolos precisos por fases y criterios objetivos tras artroplastia y reconstrucción ligamentaria, seleccionar correctamente órtesis según biomecánica articular y redactar prescripciones fundamentadas de prótesis de miembro basadas en niveles funcionales K0–K4 y gasto energético.",
                "secciones": [
                    {
                        "h": "1. Rehabilitación acelerada tras artroplastia de cadera y rodilla",
                        "rotulos": ["Movilización día cero", "Metas en ATR y ATC", "Rigidez pos-ATR (MUA)"],
                        "puntos": [
                            "La rehabilitación contemporánea en artroplastia total de cadera (ATC) y rodilla (ATR) abandonó el reposo en cama y el uso rutinario de aparatos de movimiento pasivo continuo (CPM, sin beneficio demostrado a mediano plazo en múltiples ECA): hoy el estándar es la bipedestación y deambulación supervisada dentro de las primeras 4 a 6 horas tras la cirugía ('día cero'), lo que reduce TVP, atelectasias, delirio y estancia hospitalaria.",
                            "En ATR, las metas tempranas más importantes no son levantar la pierna sola sino lograr EXTENSIÓN COMPLETA a 0° desde la primera semana (un déficit de extensión de 10° altera severamente la marcha y cansa el cuádriceps) y alcanzar >=90° de flexión al egreso o a las 2–3 semanas (se requieren ~65° para caminar en plano, ~83° para subir escaleras y ~105°–115° para sentarse cómodamente y atarse los zapatos).",
                            "Regla clave ante rigidez pos-ATR (artrofibrosis): si pese a buena rehabilitación y analgesia el paciente no alcanza >=90° de flexión o presenta déficit de extensión >10° entre las 6 y 12 semanas posoperatorias (descartando infección y malposición protésica), la manipulación suave bajo anestesia (MUA) dentro de esa ventana (<3 meses) logra ganancias promedio de 25°–35° con mínimo riesgo, perdiendo eficacia si se retrasa más allá de 3–4 meses.",
                            "En ATC primaria moderna con cabezas grandes (>=32–36 mm) y reparación capsular posterior impecable, las antiguas 'precauciones estrictas universales de cadera' (cojines abductores, elevadores de sanitario por 3 meses) se han flexibilizado notablemente sin aumentar luxaciones en pacientes de riesgo estándar, reservándose restricciones específicas (evitar flexión >90° + aducción + rotación interna en vía posterior; evitar extensión + rotación externa en vía anterior) para pacientes de alto riesgo (cirugía de revisión, fusión espinal rígida o déficit neuromuscular).",
                            "El entrenamiento progresivo del glúteo medio (evitando la marcha de Trendelenburg) en ATC y la activación temprana del cuádriceps (combatiendo la inhibición muscular artrogénica causada por el derrame articular) en ATR son determinantes del resultado a los 6–12 meses.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-protesis.png",
                            "Biomecánica de la rehabilitación funcional y componentes principales de una prótesis transtibial moderna (encaje, suspensión, pilón y pie dinámico).",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Rehabilitación basada en criterios tras reconstrucción de LCA y manguito rotador",
                        "rotulos": ["Criterios vs calendario", "Retorno >=9 meses (LSI >=90 %)", "Cicatrización tendinosa"],
                        "puntos": [
                            "El error histórico en la rehabilitación de la reconstrucción del ligamento cruzado anterior (LCA) fue autorizar el retorno al deporte de pivote a los 6 meses mirando solo el calendario: estudios de cohorte grandes demostraron que volver antes de los 9 meses multiplica drásticamente la tasa de re-rotura (cada mes adicional hasta los 9 meses reduce el riesgo de nueva lesión en ~50 %).",
                            "La rehabilitación moderna del LCA avanza por CRITERIOS OBJETIVOS en cuatro fases: 1) Fase aguda (0–2 sem): control estricto de derrame, extensión pasiva 0° completa desde el día 1 y activación del cuádriceps; 2) Fuerza y control neuromuscular (sem 3–12): cadena cinética cerrada, equilibrio y marcha simétrica; 3) Trote y agilidad (meses 3–6): solo tras fuerza de cuádriceps >=70–80 % y sin derrame; y 4) Retorno deportivo (>=9 meses): exigir simultáneamente índice de simetría de extremidades (LSI) >=90 % en fuerza isocinética de cuádriceps e isquiotibiales, >=90 % en batería de pruebas de salto monopodal ('hop tests'), calidad de aterrizaje sin valgo dinámico y preparación psicológica (escala ACL-RSI).",
                            "Si la reconstrucción de LCA se acompañó de reparación meniscal (especialmente roturas radiales o de raíz meniscal), la protección de la sutura meniscal manda sobre la aceleración del LCA: típicamente se restringe la flexión con carga >90° (o descarga parcial 4–6 semanas en lesiones de raíz/radiales).",
                            "En cirugía del manguito rotador, la rehabilitación respeta la biología de cicatrización hueso-tendón (fase inflamatoria 0–2 sem, proliferativa 2–6 sem, remodelación >6–16 sem): inmovilización en cabestrillo 4–6 semanas, movilidad pasiva controlada evitando carga activa temprana en desgarros grandes, movilidad activa asistida a las 6 semanas y fortalecimiento progresivo recién a las 10–12 semanas.",
                            "La inhibición muscular artrogénica (reflejo espinal inhibitorio del cuádriceps desencadenado por dolor y derrame intraarticular) se combate eficazmente desde la primera semana con crioterapia, compresión, ejercicios isométricos y estimulación eléctrica neuromuscular (NMES).",
                        ],
                        "figura": fig_svg(
                            "r3-ges-rehab-protesis.svg",
                            "Criterios objetivos de rehabilitación en artroplastia y LCA, selección de órtesis y escala funcional K0–K4 en prótesis.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Principios biomecánicos y prescripción de órtesis de extremidades y columna",
                        "rotulos": ["Sistema de 3 puntos", "AFO rígida vs articulada", "Férulas de columna y mano"],
                        "puntos": [
                            "Casi todas las órtesis ortopédicas operan bajo el principio mecánico del sistema de tres puntos de fuerza (dos fuerzas en un sentido y una contrafuerza central opuesta) para inmovilizar, alinear, descargar peso o asistir un movimiento deficiente; la nomenclatura internacional describe las articulaciones que abarca (AFO = tobillo-pie, KAFO = rodilla-tobillo-pie, TLSO = toracolumbosacra, WHO = muñeca-mano).",
                            "La órtesis tobillo-pie (AFO) es la prescripción ortésica más frecuente en ortopedia: en parálisis del nervio peroneo común (pie caído / marcha en estepaje), una AFO termoplástica posterior o de fibra de carbono en 0°–5° de dorsiflexión impide el arrastre de los dedos durante la fase de balanceo y evita la contractura fija del tendón de Aquiles. Una AFO rígida en ligera flexión plantar genera un momento extensor en la rodilla (útil en debilidad moderada del cuádriceps), mientras que una AFO en dorsiflexión facilita la flexión de rodilla.",
                            "Las rodilleras de descarga unicompartimental ('unloader brace') aplican tres puntos de fuerza en valgo para reducir la carga del compartimento medial en artrosis leve-moderada; por su parte, las rodilleras funcionales profilácticas post-LCA NO han demostrado reducir las tasas de re-rotura en adultos, aunque algunos pacientes reportan mejor propiocepción subjetiva.",
                            "En columna vertebral, el collarín cervical rígido (Aspen/Miami J) controla principalmente flexoextensión (~60–70 %) pero ofrece control parcial de rotación; el chaleco con halo es el dispositivo externo de mayor rigidez (especialmente en C1-C2); y el corsé hiperextensor de Jewett controla la flexión toracolumbar pero NO controla la rotación ni el cizallamiento (contraindicado en lesiones inestables B/C).",
                            "Al prescribir cualquier órtesis en pacientes diabéticos o con neuropatía periférica, es obligatorio indicar revisión diaria de la piel sobre prominencias óseas (maléolos, cabeza del peroné, base del 5.° MTT) para prevenir úlceras por presión iatrogénicas en menos de 48 horas.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-protesis.png",
                            "Interfaz mecánica entre el muñón o la extremidad y los dispositivos ortésicos y protésicos de miembro inferior.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Fisiología del amputado y prescripción de prótesis de miembro inferior (niveles K0–K4)",
                        "rotulos": ["Gasto energético", "Niveles funcionales K0–K4", "Encaje, rodilla y pie"],
                        "puntos": [
                            "El nivel de amputación determina directamente el costo metabólico de caminar y la probabilidad de rehabilitación exitosa: frente a la marcha normal, una amputación transtibial unilateral eleva el gasto energético en ~25–40 %, una transfemoral unilateral en ~65–100 %, una transtibial bilateral en ~40–60 % y una transfemoral bilateral supera el 200 % (con altísimo abandono protésico en ancianos). De ahí la regla de oro: conservar la articulación de la rodilla siempre que sea oncológica y vascularmente seguro.",
                            "La prescripción protésica estandarizada clasifica el potencial ambulatorio del paciente en 5 niveles funcionales de Medicare (K-levels): K0 (sin capacidad ni potencial para caminar ni trasladarse con seguridad -> no candidato a prótesis funcional); K1 (capacidad para traslados y marcha en superficies planas en interiores a cadencia fija); K2 (deambulador comunitario limitado capaz de sortear obstáculos bajos como banquetas o escalones); K3 (deambulador comunitario ilimitado con cadencia variable capaz de la mayoría de actividades laborales y recreativas); y K4 (demandas altas de impacto, energía y estrés: niños, adultos muy activos y atletas).",
                            "El componente más crítico de cualquier prótesis es el ENCAJE (socket: interfaz personalizada de contacto total con forro de silicona/gel y suspensión por pin, vacío o manga); un encaje mal ajustado provoca úlceras por fricción, hiperplasia verrucosa por edema distal y abandono inmediato de la prótesis aunque tenga la rodilla más costosa del mercado.",
                            "Selección de pie y rodilla protésicos según nivel K: para K1–K2 se prescriben pies SACH (talón acolchado de tobillo sólido) o de eje único y rodillas mecánicas de bloqueo manual o fricción constante por máxima estabilidad contra caídas; para K3–K4 se indican pies dinámicos de respuesta energética de fibra de carbono (ESAR) y, en amputados transfemorales K3–K4 (y cada vez más K2 seleccionados), rodillas controladas por MICROPROCESADOR (que ajustan la resistencia hidráulica en milisegundos, reduciendo significativamente tropiezos, caídas y carga cognitiva al caminar).",
                            "En el posoperatorio inmediato de una amputación transtibial, el vendaje compresivo elástico en espiga (forma de ocho, más firme distalmente para dar forma cónica al muñón y evitar edema bulboso en 'orejas de perro'), la prevención de contractura en flexión de rodilla y cadera (evitar almohadas debajo del muñón) y la desensibilización preparan el muñón para el primer encaje provisional hacia las 6–8 semanas.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-rehab-protesis.svg",
                            "Correlación entre nivel de amputación, gasto energético, nivel funcional K0–K4 y componentes protésicos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Prótesis de miembro superior y principios de control mioeléctrico",
                        "rotulos": ["Estética vs mecánica vs mioeléctrica", "Ventana de oro 30–90 días", "TMR en extremidad superior"],
                        "puntos": [
                            "La rehabilitación del amputado de miembro superior es un reto singular porque la mano combina destreza fina con retroalimentación sensitiva insustituible; el abandono protésico es mucho mayor que en miembro inferior (~20–40 % en transradiales y >50 % en transhumerales) si no se realiza ajuste temprano.",
                            "Regla de la 'ventana de oro' de adaptación: iniciar el entrenamiento y protetización provisional dentro de los primeros 30 a 90 días tras la amputación maximiza la aceptación cortical de la prótesis antes de que el paciente consolide hábitos permanentes de uso exclusivo unilateral con la mano sana.",
                            "Existen cuatro grandes categorías de prótesis de miembro superior: 1) Pasiva/cosmética (ligera, estética y sirve de apoyo bimanual); 2) Impulsada por el cuerpo / mecánica (arnés en figura de 8 con cable operado por protracción escapular o flexión humeral -> duradera, ligera, resistente al agua y aporta retroalimentación propioceptiva de tensión); 3) Mioeléctrica (sensores EMG sobre los músculos remanentes del antebrazo/brazo controlan motores eléctricos -> gran fuerza de agarre, sin arnés incómodo, mejor apariencia, pero más pesada y costosa); y 4) Híbrida (combina codo mecánico con mano mioeléctrica en amputaciones proximales).",
                            "En amputaciones transhumerales o desarticulaciones de hombro, la cirugía de Reinervación Muscular Dirigida (TMR) transfiere los nervios amputados (mediano, cubital, radial) hacia segmentos musculares del pectoral mayor o bíceps/tríceps para crear nuevas señales mioeléctricas intuitivas que permiten mover codo, muñeca y mano simultáneamente.",
                            "El manejo integral del dolor del miembro fantasma y los neuromas combina terapia en espejo ('mirror therapy'), imaginería motora graduada, neuromoduladores (gabapentina/pregabalina) y prevención quirúrgica mediante TMR o RPNI.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-protesis.png",
                            "Principios de adaptación de interfaz protésica, alineación y entrenamiento funcional multidisciplinario.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Evaluación de la marcha protésica y resolución de desviaciones frecuentes",
                        "rotulos": ["Desviaciones de marcha", "Marcha en abducción / circunducción", "Equipo multidisciplinario"],
                        "puntos": [
                            "El residente R3 debe reconocer al menos tres desviaciones clásicas de la marcha en amputados transfemorales para coordinar ajustes precisos con el protesista y el médico rehabilitador: 1) Marcha en CIRCUNDUCCIÓN o elevación de cadera contralateral ('vaulting'): causada frecuentemente por una prótesis demasiado LARGA, miedo a doblar la rodilla protésica o flexión insuficiente en fase de balanceo; 2) Marcha en ABDUCCIÓN (base ancha): causada por borde medial del encaje demasiado alto que golpea dolorosamente la rama isquiopubiana, contractura en abducción o prótesis larga; y 3) Inclinación lateral del tronco hacia el lado protésico: por debilidad del glúteo medio o falta de soporte lateral del encaje.",
                            "En amputados transtibiales, una inestabilidad súbita de la rodilla en flexión al apoyar el talón indica que el pie protésico está demasiado dorsiflexionado o el talón es demasiado rígido; por el contrario, una sensación de 'caminar cuesta arriba' o hiperextensión de rodilla indica pie en exceso de flexión plantar o demasiado anterior.",
                            "La evaluación de las presiones del muñón al retirar el encaje tras caminar 15 minutos es sencilla y valiosa: un enrojecimiento homogéneo que desaparece en <10–15 minutos es normal; un enrojecimiento localizado persistente, flictena o dolor punzante sobre la cresta tibial anterior o la cabeza del peroné exige alivio inmediato del encaje antes de que abra una úlcera.",
                            "La rehabilitación ortopédica integral requiere trabajo coordinado entre ortopedista, médico especialista en medicina física y rehabilitación (fisiatra), fisioterapeuta, terapeuta ocupacional, protesista certificado y psicología clínica.",
                            "El uso de escalas funcionales validadas (prueba de levantarse y andar cronometrada TUG, caminata de 6 minutos y cuestionario PLUS-M en amputados) objetiva el progreso real y justifica ante aseguradoras o sistemas públicos la prescripción de componentes de nivel K3–K4.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-rehab-protesis.svg",
                            "Guía rápida de resolución de desviaciones de la marcha protésica y vigilancia de la piel del muñón.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Escenario", "Criterio / nivel clave", "Prescripción óptima", "Error a evitar"],
                    "filas": [
                        ["ATR posoperatoria", "Extensión 0° + flexión >=90°", "Marcha día 0 + control derrame/dolor", "Retrasar MUA más allá de 3–4 meses"],
                        ["Reconstrucción LCA", "Criterios objetivos >=9 meses", "LSI >=90 % fuerza y saltos + ACL-RSI", "Retorno deportivo a 6 meses por calendario"],
                        ["Parálisis peronea", "Pie caído / marcha estepaje", "AFO en 0°–5° dorsiflexión", "Dejar desarrollar equino fijo de Aquiles"],
                        ["Amputado K3 transfem.", "Comunitario cadencia variable", "Encaje contacto total + rodilla microproc. + ESAR", "Almohada bajo muñón (contractura flexión)"],
                    ],
                },
                "banderas_rojas": [
                    "Colocar almohadas debajo de la rodilla o del muñón tras una amputación transtibial o transfemoral: induce rápidamente contractura fija en flexión que imposibilita usar la prótesis.",
                    "Autorizar retorno a deportes de pivote a los 6 meses tras reconstrucción de LCA sin cumplir criterios de fuerza y saltos (LSI >=90 %): multiplica drásticamente la re-rotura.",
                    "Enrojecimiento localizado persistente (>15 min) o flictena sobre la cresta tibial o cabeza del peroné en un amputado diabético: suspender uso inmediato y ajustar el encaje antes de ulcerar.",
                    "Rigidez de rodilla tras ATR (<90° de flexión) ignorada hasta los 6 meses: se pierde la ventana terapéutica ideal de la manipulación bajo anestesia (6–12 semanas).",
                ],
                "perlas": [
                    "Gasto energético al caminar: +25–40 % en amputación transtibial vs +65–100 % en transfemoral; conservar la rodilla cambia el destino funcional del paciente.",
                    "En el nivel funcional K3 (marcha comunitaria a cadencia variable), el pie de fibra de carbono (ESAR) y la rodilla con microprocesador reducen caídas y fatiga.",
                    "El encaje (socket) es el componente más importante de toda prótesis: si lastima o queda flojo, el paciente abandonará incluso la prótesis más avanzada.",
                    "Retorno deportivo seguro tras LCA: esperar al menos 9 meses Y cumplir LSI >=90 % en fuerza y saltos más preparación psicológica.",
                    "Marcha en circunducción o 'vaulting' en un amputado transfemoral obliga a revisar primero si la prótesis quedó demasiado LARGA.",
                ],
            },
            "guion": {
                "entrada": "Operar con precisión es solo la primera mitad de nuestro trabajo: la segunda mitad es devolver al paciente a su vida con protocolos modernos de rehabilitación, órtesis bien indicadas y prótesis prescritas con rigor biomecánico. Hoy vas a dominar las metas posartroplastia y de LCA basadas en criterios, las órtesis AFO y la prescripción completa de prótesis de miembro por niveles K.",
                "puentes": [
                    "Arrancamos con la rehabilitación acelerada tras artroplastia de cadera y rodilla, las metas críticas de extensión y la ventana de oro de la manipulación bajo anestesia.",
                    "Pasemos a la medicina deportiva: por qué el retorno tras reconstrucción de LCA se decide por criterios objetivos a partir de los nueve meses y nunca solo por calendario.",
                    "Revisemos la biomecánica de tres puntos detrás de las órtesis AFO, rodilleras y corsés espinales, y cómo proteger la piel neuropática.",
                    "Entremos a la prescripción protésica de miembro inferior: el impacto del gasto energético, los niveles K0 a K4 y cómo elegir encaje, rodilla con microprocesador y pie dinámico.",
                    "Veamos las diferencias clave en prótesis de miembro superior, la ventana de oro de los primeros 90 días y el papel de la reinervación muscular dirigida.",
                    "Cerramos aprendiendo a leer las desviaciones clásicas de la marcha protésica como la circunducción y el 'vaulting' para indicar ajustes inmediatos.",
                ],
                "cierre": "Llévate estas cuatro ideas prácticas: logra extensión cero desde la primera semana en rodilla, protege siempre la rodilla al amputar cuando sea seguro, evalúa el nivel K antes de elegir componentes protésicos y recuerda que un buen encaje vale más que cualquier tecnología. Ponlo en práctica en el caso clínico.",
            },
            "guias": [
                {"t": "Grindem et al. — Simple Decision Rules Can Reduce Reinjury Risk by 84 % After ACL Reconstruction (BJSM 2016)", "u": "https://pubmed.ncbi.nlm.nih.gov/27162233/"},
                {"t": "Wainwright et al. — Consensus Statement for Perioperative Care in Total Hip and Knee Replacement (ERAS Society, Acta Orthop 2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/31663402/"},
                {"t": "VA/DoD Clinical Practice Guideline — Rehabilitation of Individuals with Lower Limb Amputation", "u": "https://pubmed.ncbi.nlm.nih.gov/31390301/"},
                {"t": "AAOS / OrthoInfo — Rehabilitation & Prosthetics After Lower-Extremity Amputation", "u": "https://orthoinfo.aaos.org/en/recovery/"},
            ],
            "tarjetas": [
                card("¿Cuándo se debe iniciar la bipedestación y marcha supervisada tras una artroplastia primaria moderna (ATC/ATR)?", "El mismo día de la cirugía ('día cero', dentro de las primeras 4–6 horas tras resolución del bloqueo motor)."),
                card("¿Cuál es la ventana temporal óptima para una manipulación bajo anestesia (MUA) ante rigidez (<90°) tras una ATR?", "Entre las 6 y 12 semanas posoperatorias (descartando infección o malposición de componentes)."),
                card("¿Por qué se recomienda esperar al menos 9 meses y exigir criterios funcionales (LSI >=90 %) antes de volver al deporte tras LCA?", "Cada mes adicional hasta los 9 meses reduce drásticamente el riesgo de re-rotura; la fuerza simétrica (>=90 %), pruebas de salto y ACL-RSI validan la recuperación real."),
                card("¿Qué es la inhibición muscular artrogénica tras cirugía de rodilla y cómo se combate?", "Reflejo inhibitorio del cuádriceps causado por derrame y dolor articular; se combate con control del edema, crioterapia, isométricos y estimulación eléctrica (NMES)."),
                card("¿Qué órtesis corrige el pie caído por lesión del nervio peroneo común y previene la contractura del Aquiles?", "Órtesis tobillo-pie (AFO) manteniendo el tobillo en 0°–5° de dorsiflexión."),
                card("¿Cuánto aumenta aproximadamente el gasto energético al caminar en una amputación transtibial vs transfemoral unilateral?", "Transtibial unilateral: +25–40 %; Transfemoral unilateral: +65–100 % (conservar la rodilla reduce dramáticamente la fatiga)."),
                card("¿Qué definen los niveles funcionales de Medicare K1, K2, K3 y K4 en la prescripción de prótesis?", "K1: interiores/traslados; K2: comunidad limitada (obstáculos bajos); K3: comunidad ilimitada a cadencia variable; K4: alto impacto/atletas/niños."),
                card("¿Qué componentes protésicos corresponden a un amputado transfemoral nivel funcional K3?", "Encaje de contacto total con suspensión estable, rodilla controlada por microprocesador (reduce caídas) y pie dinámico de fibra de carbono (ESAR)."),
                card("¿Cuál es el componente más determinante para que un paciente acepte o abandone su prótesis?", "El encaje ('socket'): un mal ajuste causa dolor, úlceras por fricción y rechazo inmediato de la prótesis."),
                card("¿Qué error postural posoperatorio en un paciente recién amputado debe prohibirse estrictamente en piso?", "Colocar almohadas debajo de la rodilla o debajo del muñón femoral (produce contractura fija en flexión que impide la adaptación protésica)."),
                card("¿Cuál es la causa protésica más frecuente de marcha en circunducción o 'vaulting' en un amputado transfemoral?", "Prótesis demasiado LARGA (o temor a flexionar la rodilla protésica durante la fase de balanceo)."),
                card("¿Cuál es la 'ventana de oro' para adaptar una prótesis provisional en un amputado de extremidad superior?", "Dentro de los primeros 30 a 90 días posamputación, antes de consolidar dependencia exclusiva unilateral."),
            ],
            "preguntas": [
                preg("Un hombre de 48 años con amputación transtibial traumática cicatrizada desea volver a su trabajo comunitario caminando sobre terrenos irregulares, subiendo escaleras y variando su velocidad de paso. ¿Qué nivel funcional K y tipo de pie protésico prescribirías?", ["Nivel K3; encaje de contacto total con pie dinámico de respuesta energética de fibra de carbono (ESAR)", "Nivel K0; silla de ruedas exclusivamente sin prótesis", "Nivel K1; pie SACH rígido para interiores exclusivamente", "Nivel K2; muletas definitivas sin pie protésico"], 0, "La deambulación comunitaria con cadencia variable y terrenos irregulares define el nivel K3, candidato a pie ESAR de fibra de carbono."),
                preg("Una futbolista de 20 años operada de reconstrucción de LCA hace 6 meses refiere sentirse bien y pide alta para jugar un torneo competitivo este fin de semana; su fuerza de cuádriceps medida es 74 % respecto a la pierna sana. ¿Cuál es tu recomendación basada en evidencia?", ["Diferir el retorno competitivo al menos hasta los 9 meses y hasta alcanzar un índice de simetría (LSI) >=90 % en fuerza y pruebas de salto", "Dar el alta inmediata porque ya cumplió 6 meses exactos", "Indicar una rodillera funcional y autorizar el torneo de inmediato", "Reoperar el LCA porque a los 6 meses debería estar al 100 %"], 0, "Volver antes de los 9 meses y con asimetría de fuerza (<90 %) dispara exponencialmente el riesgo de re-rotura del injerto y del LCA contralateral."),
                preg("A las 8 semanas de una artroplastia total de rodilla primaria bien alineada y sin signos de infección, una paciente de 65 años presenta arco de movilidad estancado en 5°–72° pese a fisioterapia diaria. ¿Cuál es la intervención más efectiva en esta ventana?", ["Manipulación suave bajo anestesia (MUA) seguida de fisioterapia intensiva inmediata", "Esperar 12 meses para revisar los componentes", "Colocar una férula en extensión por 6 semanas", "Infiltrar ácido hialurónico"], 0, "La ventana ideal de la MUA para artrofibrosis pos-ATR es entre las 6 y 12 semanas, logrando ganancias significativas con baja morbilidad."),
                preg("¿Qué indicación de enfermería es OBLIGATORIA en el posoperatorio inmediato de un amputado transtibial para prevenir una contractura que impida usar prótesis?", ["Mantener la rodilla en extensión completa (prohibiendo almohadas debajo de la rodilla/muñón) y aplicar vendaje compresivo en espiga", "Colocar dos almohadas grandes bajo la rodilla para comodidad", "Dejar el muñón colgando fuera de la cama todo el día", "Aplicar vendaje circular apretado solo en el muslo proximal"], 0, "Las almohadas bajo el muñón inducen rápidamente contracturas en flexión de rodilla o cadera que dificultan gravemente la protetización."),
                preg("Un paciente con amputación transfemoral acude a revisión de su prótesis nueva porque describe que debe balancear la pierna hacia afuera en semicírculo (circunducción) y ponerse de puntillas con el pie sano ('vaulting') para no tropezar. ¿Cuál es la causa mecánica más probable?", ["La prótesis es demasiado LARGA (o la rodilla no flexiona adecuadamente en fase de balanceo)", "La prótesis es 5 cm demasiado corta", "El paciente tiene un neuroma de Morton en el pie protésico", "Falta un corsé de Jewett"], 0, "Una prótesis excesivamente larga obliga al paciente a hacer circunducción o elevarse sobre la pierna contralateral para despejar el pie del suelo."),
                preg("¿Qué ventaja clínica demostrada ofrecen las rodillas protésicas controladas por microprocesador frente a las mecánicas convencionales en amputados transfemorales activos (K3)?", ["Ajustan la resistencia en tiempo real reduciendo significativamente caídas, tropiezos y gasto cognitivo/energético", "No requieren ningún encaje en el muñón", "Evitan la necesidad de rehabilitación inicial", "Pesan menos de 50 gramos"], 0, "Las rodillas con microprocesador previenen el colapso inesperado en tropiezos y facilitan bajar escaleras y rampas con seguridad."),
                preg("¿Por qué el cirujano ortopedista se esfuerza por conservar el nivel transtibial frente al transfemoral siempre que la perfusión y los márgenes lo permitan?", ["Porque el gasto energético al caminar aumenta solo ~25–40 % en transtibial frente a ~65–100 % en transfemoral, multiplicando la independencia ambulatoria", "Porque no existen prótesis transfemorales", "Porque las heridas transtibiales nunca se infectan", "Porque elimina el dolor de miembro fantasma en 100 % de los casos"], 0, "Preservar la articulación nativa de la rodilla reduce drásticamente el costo metabólico y mejora el equilibrio y la tasa de uso protésico."),
                preg("Un paciente diabético con neuropatía severa y parálisis peronea recibe una AFO nueva. ¿Qué precaución indispensable debes indicarle para las primeras 48 horas?", ["Inspeccionar visualmente toda la piel del pie y tobillo cada vez que se la quite (especialmente maléolos y cabeza del peroné) para detectar enrojecimiento antes de que ulcere", "Usarla 24 horas continuas sin quitársela durante una semana", "Cortar la órtesis si siente que aprieta un poco", "Dejarla puesta al bañarse"], 0, "Sin sensibilidad protectora, un punto de presión mínimo dentro de una AFO puede crear una úlcera profunda en cuestión de horas."),
            ],
            "caso": {
                "titulo": "Rehabilitación integral y prescripción protésica de un amputado transfemoral activo",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un ingeniero de 39 años que hace 10 días sufrió una amputación transfemoral izquierda tras un accidente industrial con aplastamiento vascular irrecuperable. Al pasar visita lo encuentras cómodo en cama con una almohada grande doblada debajo del muñón (cadera flexionada a 40° y abducida). La herida evoluciona limpia y sin signos de infección. ¿Cuál es tu corrección inmediata y plan preprotésico?",
                        "opciones": [
                            {"t": "Retirar la almohada bajo el muñón de inmediato, indicar periodos diarios en decúbito prono para estirar el iliopsoas, vendaje compresivo en espiga en figura de 8 y ejercicios de fortalecimiento de glúteos y core", "ok": True, "ir": "n2", "fb": "Intervención esencial: prevenir la contractura en flexión-abducción de cadera desde la primera semana es decisivo para lograr una marcha protésica eficiente."},
                            {"t": "Dejar la almohada bajo el muñón las próximas 6 semanas para disminuir el dolor y mantenerlo quieto", "ok": False, "ir": "n1", "fb": "Error grave: mantener el muñón sobre almohadas induce una contractura rígida del iliopsoas que impide alinear correctamente el encaje transfemoral."},
                            {"t": "Colocarle hoy mismo al día 10 un encaje definitivo de fibra de carbono con carga completa", "ok": False, "ir": "n1", "fb": "Prematuro: el muñón aún está edematoso y cicatrizando; primero se moldea con compresión hasta retirar puntos y estabilizar volumen (~6–8 semanas)."},
                        ],
                    },
                    "n2": {
                        "texto": "A las 8 semanas el muñón está bien moldeado, sin contractura en flexión y con excelente fuerza de glúteos. El paciente desea caminar largas distancias en obra, subir escaleras y variar velocidad libremente. ¿Qué prescripción protésica redactas?",
                        "opciones": [
                            {"t": "Nivel funcional K3: encaje de contacto total con contención isquiática y suspensión por vacío/succión, rodilla controlada por microprocesador y pie dinámico de fibra de carbono (ESAR)", "ok": True, "ir": "fin", "fb": "Prescripción de excelencia: maximiza confort, estabilidad contra tropiezos en obra y eficiencia energética acorde al nivel K3."},
                            {"t": "Nivel K1: rodilla rígida bloqueada manualmente en extensión y pie SACH sólido", "ok": False, "ir": "n2", "fb": "Subprescripción severa: una rodilla bloqueada obliga a un adulto joven de 39 años a caminar en circunducción con enorme gasto energético."},
                            {"t": "Rodilla con microprocesador acoplada a un encaje estándar genérico sin molde personalizado", "ok": False, "ir": "n2", "fb": "El encaje personalizado es el pilar de toda prótesis; un encaje mal ajustado provoca úlceras y abandono del dispositivo."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Con su prótesis transfemoral K3 bien ajustada y entrenamiento de marcha en rehabilitación, el paciente logra caminar sin bastón, sube escaleras con seguridad y se reintegra plenamente a su labor de ingeniería a los 5 meses.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 2: Manejo perioperatorio avanzado (ERAS en ortopedia)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-ges-eras-perioperatorio",
            "titulo": "Manejo perioperatorio avanzado (ERAS en ortopedia)",
            "anio": "R3",
            "bloque": 7,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Ácido tranexámico, bloqueos regionales, control glucémico y reducción de estancia hospitalaria",
            "minutos": 19,
            "preguntaInicial": "Preparas a una paciente de 68 años con diabetes controlada (HbA1c 7.1 %) y hemoglobina de 10.6 g/dL (ferritina baja) para una artroplastia total de rodilla electiva dentro de 6 semanas: ¿qué optimización preoperatoria reduce drásticamente el riesgo transfusional, qué bloqueo regional alivia el dolor permitiendo caminar el día cero sin caídas y cuál es el esquema estándar de ácido tranexámico?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "Los protocolos de Recuperación Acelerada Después de Cirugía (ERAS, Enhanced Recovery After Surgery) han revolucionado la cirugía ortopédica electiva y de trauma geriátrico al atacar de forma coordinada el estrés quirúrgico, el sangrado, el dolor agudo y el inmovilismo. Gracias a ERAS, procedimientos como la artroplastia total de cadera y rodilla redujeron su estancia hospitalaria de 5–7 días a 0–2 días y disminuyeron las tasas de transfusión y complicaciones médicas en más de la mitad. En esta clase dominarás cada componente basado en evidencia de ERAS en ortopedia.",
                "secciones": [
                    {
                        "h": "1. Optimización preoperatoria (prehabilitación) y manejo moderno del ayuno",
                        "rotulos": ["Anemia y hierro IV", "HbA1c <7.5–8 % y tabaco", "Carga de carbohidratos"],
                        "puntos": [
                            "La filosofía ERAS comienza semanas ANTES de entrar al quirófano mediante la optimización de factores de riesgo modificables (el concepto 'mejor entrar sano que rescatar complicado'): 1) Detección y tratamiento de ANEMIA preoperatoria (presente en ~20–30 % de pacientes de artroplastia; meta Hb >=12 g/dL en mujeres y >=13 g/dL en hombres): si hay ferropenia (ferritina <30–100 ng/mL o saturación de transferrina <20 %), el hierro intravenoso administrado 3–4 semanas antes sube la hemoglobina eficazmente y evita transfusiones alogénicas (las cuales aumentan la infección periprotésica).",
                            "2) Control glucémico: una HbA1c >7.5–8.0 % o una glucemia perioperatoria descontrolada (>180–200 mg/dL) duplica o triplica el riesgo de infección del sitio quirúrgico y dehiscencia; en cirugía electiva conviene diferir y optimizar antes de operar.",
                            "3) Suspensión estricta del tabaquismo y nicotina al menos 4 semanas antes de cirugía (mejora oxigenación tisular, cicatrización y tasas de fusión ósea); 4) Optimización nutricional (albúmina >=3.5 g/dL, evitando malnutrición incluso en pacientes con obesidad); y 5) Erradicación de focos infecciosos (salud dental, infección urinaria sintomática —OJO: la bacteriuria ASINTOMÁTICA en adultos mayores NO requiere antibióticos ni retrasar artroplastia según guías IDSA/ICM—) y descolonización nasal/cutánea de Staphylococcus aureus (mupirocina/povidona nasal + baños de clorhexidina).",
                            "Manejo moderno del ayuno (guías ASA y ERAS Society): el ayuno tradicional 'nada por boca desde medianoche' durante 12–16 horas provoca deshidratación, resistencia a la insulina, catabolismo proteico y delirio posoperatorio. El estándar actual permite alimentos sólidos hasta 6 horas antes y LÍQUIDOS CLAROS (idealmente una bebida rica en carbohidratos complejos en no diabéticos mal controlados) hasta 2 HORAS antes de la inducción anestésica.",
                            "La educación preoperatoria estructurada del paciente y su cuidador ('escuela de prótesis' con metas claras de movilización el día cero y plan de alta) reduce la ansiedad, el consumo de opioides y la estancia hospitalaria.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-eras-perioperatorio.svg",
                            "Pilares del protocolo ERAS en ortopedia: optimización preoperatoria, ácido tranexámico, bloqueo del canal del aductor y movilización el día cero.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Manejo de sangre del paciente y ácido tranexámico (TXA): farmacología y seguridad",
                        "rotulos": ["Inhibe fibrinólisis", "Dosis 1 g IV / 15 mg/kg", "Seguridad trombótica"],
                        "puntos": [
                            "El ácido tranexámico (TXA) es un análogo sintético de la lisina que bloquea de forma reversible los sitios de unión del plasminógeno a la fibrina, inhibiendo la degradación del coágulo (antifibrinolítico) sin activar la cascada de coagulación de novo.",
                            "En cirugía ortopédica mayor (ATC, ATR, fracturas de cadera y cirugía de columna de múltiples niveles), el TXA reduce la pérdida sanguínea perioperatoria en ~300–500 mL y disminuye la necesidad de transfusión sanguínea alogénica entre 50 % y 70 %, con un costo mínimo.",
                            "Esquemas de dosificación respaldados por las guías AAOS/AAHKS: 1) Vía intravenosa (estándar #1): 1 g IV (o 10–15 mg/kg) administrado en 10 minutos justo ANTES de la incisión quirúrgica (o antes de inflar/soltar el torniquete), seguido de una segunda dosis de 1 g IV a las 3 horas (o al cierre); 2) Vía tópica/intraarticular (1.5–3 g diluidos en 50–100 mL de solución salina dejados en la articulación 5 minutos antes del cierre): eficacia equivalente con mínima absorción sistémica; 3) Vía oral (1.95 g 2 h preop): eficacia similar a bajo costo. En el ensayo CRASH-2 de trauma severo (1 g IV en <3 h + 1 g en 8 h), administrarlo después de las 3 horas del trauma perdió beneficio.",
                            "Seguridad tromboembólica (guías conjuntas AAHKS/AAOS/ASRA): múltiples ensayos aleatorizados y metaanálisis con cientos de miles de pacientes confirman que el TXA NO aumenta el riesgo de TVP, TEP, infarto de miocardio ni evento vascular cerebral en artroplastia primaria, incluso en pacientes con antecedente trombótico antiguo bajo profilaxis adecuada (aunque en trombosis venosa aguda activa, stent coronario reciente o alergia conocida se individualiza prefiriendo vía tópica o evitando su uso; precaución con dosis muy altas en insuficiencia renal avanzada o historia de convulsiones por antagonismo GABA).",
                            "Junto con el TXA, las guías ERAS recomiendan políticas transfusionales RESTRICTIVAS (umbral de transfusión Hb <7–8 g/dL en pacientes estables sin isquemia miocárdica activa) y abandonar el uso rutinario de drenajes aspirativos cerrados en artroplastias primarias (aumentan sangrado y transfusión sin reducir hematomas ni infecciones).",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-canal-aductor.png",
                            "Anatomía sonoanatómica del bloqueo del canal del aductor (nervio safeno lateral a la arteria femoral superficial bajo el sartorio) preservando la fuerza del cuádriceps.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "3. Anestesia neuroaxial y bloqueos regionales motores-preservadores (canal del aductor e IPACK)",
                        "rotulos": ["Anestesia raquídea", "Canal del aductor (safeno)", "IPACK + LIA periarticular"],
                        "puntos": [
                            "La anestesia regional neuroaxial (raquídea/espinal de acción intermedia como mepivacaína o bupivacaína a dosis calibradas) se asocia frente a la anestesia general con menor sangrado intraoperatorio, menor náusea/vómito, menor tasa de TVP y menor delirio posoperatorio en adultos mayores, facilitando la movilización precoz.",
                            "La gran revolución analgésica en cirugía de rodilla (ATR y LCA) ha sido reemplazar el antiguo bloqueo del nervio femoral (que paralizaba el cuádriceps y multiplicaba las caídas hospitalarias) por el BLOQUEO DEL CANAL DEL ADUCTOR (ACB, Adductor Canal Block) guiado por ultrasonido: a nivel del tercio medio del muslo, debajo del músculo sartorio y lateral a la arteria femoral superficial, se deposita anestésico local alrededor del nervio SAFENO (puramente sensitivo para la cara anteromedial de la rodilla) y el nervio del vasto medial, logrando analgesia potente con preservación casi completa de la fuerza del cuádriceps para caminar el mismo día.",
                            "Para controlar el dolor de la cápsula POSTERIOR de la rodilla en ATR sin provocar pie caído (como hacía el bloqueo ciático), se combina el bloqueo del canal del aductor con la infiltración analgésica periarticular de alto volumen (LIA: ropivacaína + ketorolaco + adrenalina diluida en cápsula posterior y retináculos) o el bloqueo IPACK (Infiltration between the Popliteal Artery and Capsule of the Knee, guiado por ultrasonido preservando los nervios tibial y peroneo).",
                            "En cirugía de cadera (ATC y fracturas de cadera geriátricas), el bloqueo PENG (Pericapsular Nerve Group, que bloquea ramas articulares sensitivas del femoral, obturador y obturador accesorio respetando la fuerza motora) y el bloqueo de la fascia ilíaca suprainguinal reducen drásticamente el consumo de opioides y el delirio.",
                            "En cirugía de hombro, el bloqueo interescalénico ofrece analgesia extraordinaria, pero recuerda su efecto secundario casi constante (>90 % con dosis estándar): bloqueo ipsilateral del NERVIO FRÉNICO con paresia hemidiafragmática transitoria (contraindicado en pacientes con EPOC severo o enfermedad pulmonar restrictiva grave; alternativa: bloqueo supraescapular + axilar).",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-canal-aductor.png",
                            "Localización del canal del aductor bajo el músculo sartorio para analgesia sensitiva pura sin bloqueo motor del cuádriceps.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Analgesia multimodal ahorradora de opioides y prevención de náusea y delirio",
                        "rotulos": ["Escala multimodal", "Dexametasona IV perioper.", "Evitar delirio geriátrico"],
                        "puntos": [
                            "La analgesia multimodal ERAS ataca simultáneamente las vías periféricas y centrales del dolor antes de la incisión y de forma pautada (no 'por razón necesaria'), minimizando los opioides (principales culpables de náusea, prurito, retención urinaria, íleo, depresión respiratoria, delirio y dependencia crónica).",
                            "El esquema multimodal típico incluye paracetamol pautado (1 g c/6–8 h, máx. 3–4 g/día), un AINE o inhibidor selectivo COX-2 (ej. celecoxib, que no altera la agregación plaquetaria ni aumenta el sangrado quirúrgico; vigilar función renal y riesgo cardiovascular) y DEXAMETASONA IV perioperatoria (8–10 mg en la inducción y opcionalmente a las 24 h: reduce drásticamente el dolor, la náusea/vómito posoperatorio y la respuesta inflamatoria sin elevar infecciones ni complicaciones de herida en múltiples ensayos grandes, controlando la glucemia en diabéticos).",
                            "El uso rutinario de gabapentinoides (gabapentina/pregabalina) en adultos mayores ha pasado de ser universal a muy selectivo en las guías ERAS más recientes debido a su riesgo aumentado de sedación excesiva, mareo, caídas y delirio posoperatorio.",
                            "En el paciente ortogeriátrico (fractura de cadera o artroplastia >75 años), la prevención del DELIRIO posoperatorio (asociado a mayor mortalidad y estancia) exige evitar benzodiacepinas, anticolinérgicos (difenhidramina), meperidina y sondas urinarias innecesarias, devolver inmediatamente lentes y aparatos auditivos, mantener ciclo sueño-vigilia, controlar el dolor con bloqueos regionales y corregir hipoxia, anemia e hiponatremia.",
                            "Evitar el uso rutinario de sondas vesicales (Foley) en artroplastias primarias y retirarlas idealmente en <24 h cuando se colocan reduce drásticamente las infecciones de vías urinarias asociadas a catéter y acelera la deambulación.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-eras-perioperatorio.svg",
                            "Estrategia multimodal ahorradora de opioides, control de glucemia y prevención de delirio en ortopedia.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Control glucémico, normotermia y manejo de fluidos guiado por metas",
                        "rotulos": ["Normotermia >36 °C", "Glucemia 110–180 mg/dL", "Fluidos balanceados"],
                        "puntos": [
                            "La hipotermia perioperatoria inadvertida (<36.0 °C) deteriora la función plaquetaria y de la cascada de coagulación (aumentando el sangrado ~15–20 %), induce vasoconstricción cutánea que reduce la presión tisular de oxígeno y eleva hasta 2–3 veces la tasa de infección del sitio quirúrgico; se previene con mantas de aire caliente convectivo desde el preoperatorio y líquidos IV tibios.",
                            "El control glucémico perioperatorio estricto-moderado (meta 110–180 mg/dL tanto en diabéticos como en hiperglucemia de estrés de no diabéticos) disminuye significativamente las infecciones profundas evitando al mismo tiempo los peligros de la hipoglucemia grave (<70 mg/dL) observada con protocolos ultra-estrictos antiguos.",
                            "El manejo de fluidos intraoperatorios debe evitar tanto la hipovolemia (hipotensión ortostática que impide caminar el día cero y lesión renal aguda) como la sobrecarga excesiva de solución salina 0.9 % (acidosis hiperclorémica, edema pulmonar e íleo), prefiriendo cristaloides balanceados (Ringer lactato / Plasma-Lyte) guiados por metas hemodinámicas.",
                            "En el manejo del torniquete neumático en ATR, las tendencias ERAS modernas utilizan el torniquete solo durante la cementación o realizan cirugía sin torniquete + TXA, lo cual disminuye el dolor de muslo posoperatorio y el edema temprano permitiendo una activación más rápida del cuádriceps.",
                            "La nutrición oral temprana (líquidos y dieta blanda tan pronto el paciente está despierto y sin náusea en las primeras 2–4 horas) frena el catabolismo y acelera la recuperación intestinal.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-canal-aductor.png",
                            "Integración de analgesia regional, control fisiológico y deambulación temprana el día cero.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Cirugía ambulatoria segura en artroplastia y criterios objetivos de egreso",
                        "rotulos": ["Criterios de alta segura", "Red de apoyo en casa", "Seguimiento digital/telefónico"],
                        "puntos": [
                            "La implementación completa de ERAS ha hecho realidad la artroplastia total de cadera y rodilla ambulatoria (egreso el mismo día o en <24 h) en pacientes seleccionados (generalmente ASA I–II o III bien compensados, sin apnea obstructiva grave no tratada ni cardiopatía descompensada, y con red de apoyo familiar confirmada en casa), demostrando tasas de reingreso y complicaciones iguales o menores que la hospitalización tradicional.",
                            "El egreso hospitalario en ERAS NUNCA se basa en un 'día arbitrario' sino en el cumplimiento de CRITERIOS OBJETIVOS de alta: 1) Signos vitales estables sin hipotensión ortostática; 2) Dolor controlado (EVA <=4) con analgésicos ORALES; 3) Tolerancia a la vía oral sin náuseas y micción espontánea confirmada; 4) Herida seca sin sangrado activo; y 5) Movilización segura independiente con andadera/muletas (levantarse de la cama, caminar 15–30 m y subir/bajar escalones si su casa los tiene).",
                            "Un programa ERAS eficaz incluye comunicación proactiva posalta (llamada telefónica o contacto a las 24–48 horas) y canales directos de alerta para resolver dudas de herida, edema o medicación y evitar visitas innecesarias a urgencias.",
                            "Los pacientes con fractura de cadera geriátrica también se benefician enormemente de principios ERAS adaptados (vía rápida ortogeriátrica): bloqueo regional desde urgencias, cirugía dentro de las primeras 24–48 horas (incluso optimizando anticoagulantes), TXA, movilización con carga total al día siguiente y evaluación secundaria de osteoporosis.",
                            "La auditoría continua de indicadores clave de proceso (adherencia a TXA, porcentaje de movilización día 0, estancia media, tasa de transfusión y reingresos a 30 días) permite detectar cuellos de botella y mejorar constantemente el programa.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-eras-perioperatorio.svg",
                            "Lista de verificación de criterios objetivos de egreso seguro y auditoría de indicadores ERAS.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Componente ERAS", "Práctica obsoleta", "Estándar ERAS actual", "Beneficio demostrado"],
                    "filas": [
                        ["Ayuno preoperatorio", "Nada por boca >12 horas", "Líquidos claros/carbs hasta 2 h antes", "Menor catabolismo, sed y delirio"],
                        ["Control de sangrado", "Drenaje cerrado + transfusión Hb <10", "TXA 1 g IV + sin drenaje + umbral Hb 7–8", "Reduce transfusiones 50–70 %"],
                        ["Analgesia rodilla", "Bloqueo femoral + opioides IV", "Canal del aductor + LIA/IPACK + multimodal", "Preserva cuádriceps -> camina día 0"],
                        ["Movilización / alta", "Reposo 48 h + alta día 5", "Marcha 4–6 h posop + alta por criterios", "Menor TVP, delirio y estancia"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar un bloqueo clásico del nervio femoral en una ATR planeada para deambulación el día cero: produce debilidad del cuádriceps y alto riesgo de caídas con fractura periprotésica.",
                    "Administrar bloqueo interescalénico estándar de hombro en un paciente con EPOC severo o enfermedad pulmonar restrictiva grave: la parálisis casi universal del nervio frénico puede desencadenar insuficiencia respiratoria.",
                    "Prescribir benzodiacepinas, difenhidramina o meperidina en adultos mayores operados de cadera o rodilla: disparan el delirio posoperatorio y las caídas.",
                    "Tratar con antibióticos o diferir una artroplastia por un urocultivo positivo en un paciente completamente ASINTOMÁTICO (bacteriuria asintomática): genera resistencia y efectos adversos sin reducir infección periprotésica.",
                ],
                "perlas": [
                    "Bloqueo del canal del aductor (nervio safeno) + IPACK/LIA controlan el dolor anterior y posterior de la ATR preservando al 100 % el cuádriceps y el pie.",
                    "Ácido tranexámico (1 g IV preincisión + 1 g a las 3 h, o tópico) reduce transfusiones 50–70 % SIN elevar el riesgo de TVP/TEP.",
                    "Meta glucémica perioperatoria segura: 110–180 mg/dL (evita infecciones sin causar hipoglucemias graves); normotermia obligatoria >36.0 °C.",
                    "La bacteriuria ASINTOMÁTICA en adultos mayores no exige antibióticos ni cancelar una artroplastia electiva (sí la infección urinaria sintomática).",
                    "Una dosis perioperatoria de dexametasona IV (8–10 mg) reduce dolor, náuseas y estancia en ATC/ATR sin incrementar infecciones del sitio quirúrgico.",
                ],
            },
            "guion": {
                "entrada": "Si hoy un paciente operado de prótesis total de rodilla puede ponerse de pie y caminar cuatro horas después de salir de quirófano sin transfusiones ni sonda vesical, no es suerte: es ciencia perioperatoria aplicada. Hoy vas a dominar los protocolos ERAS en ortopedia, desde el hierro intravenoso y el ácido tranexámico hasta el bloqueo del canal del aductor y el control glucémico.",
                "puentes": [
                    "Empecemos semanas antes de la cirugía con la prehabilitación, la corrección de la anemia y el abandono de los ayunos prolongados de doce horas.",
                    "Entremos al fármaco estrella del ahorro sanguíneo en ortopedia: el ácido tranexámico, sus esquemas de dosis y la evidencia real sobre seguridad trombótica.",
                    "Pasemos a la analgesia regional moderna que permite caminar el día cero: bloqueo del canal del aductor, IPACK, PENG y la precaución del frénico en hombro.",
                    "Revisemos la analgesia multimodal ahorradora de opioides, el valor de la dexametasona perioperatoria y cómo blindar al anciano contra el delirio.",
                    "Veamos los detalles fisiológicos intraoperatorios que marcan diferencia: normotermia, glucemia entre 110 y 180 mg/dL y fluidos balanceados.",
                    "Cerramos con la cirugía ambulatoria segura y los criterios objetivos que determinan cuándo un paciente está realmente listo para volver a casa.",
                ],
                "cierre": "Llévate esta fórmula ERAS que transforma cualquier servicio de ortopedia: optimiza anemia y glucosa antes de operar, administra ácido tranexámico, usa bloqueos motores-preservadores como el canal del aductor, evita drenajes y sondas de rutina y moviliza a tu paciente el día cero. Practícalo en el caso clínico.",
            },
            "guias": [
                {"t": "Wainwright et al. — Consensus Statement for Perioperative Care in Total Hip and Knee Replacement (ERAS Society, Acta Orthop 2020)", "u": "https://pubmed.ncbi.nlm.nih.gov/31663402/"},
                {"t": "Fillingham et al. — The Efficacy and Safety of Tranexamic Acid in Total Joint Arthroplasty (AAHKS/AAOS/ASRA CPG, J Arthroplasty 2018)", "u": "https://pubmed.ncbi.nlm.nih.gov/30017218/"},
                {"t": "ASA Practice Guidelines for Preoperative Fasting (Anesthesiology 2017/2023)", "u": "https://pubmed.ncbi.nlm.nih.gov/36594757/"},
                {"t": "IDSA Clinical Practice Guideline for the Management of Asymptomatic Bacteriuria (CID 2019)", "u": "https://pubmed.ncbi.nlm.nih.gov/30895288/"},
            ],
            "tarjetas": [
                card("¿Cómo actúa farmacológicamente el ácido tranexámico (TXA) y cuál es su dosis IV estándar en artroplastia?", "Inhibe competitivamente la activación del plasminógeno (antifibrinolítico); dosis IV estándar: 1 g (o 10–15 mg/kg) antes de incisión + 2.ª dosis a las 3 h."),
                card("¿Aumenta el ácido tranexámico el riesgo de TVP/TEP en artroplastia total primaria según las guías AAHKS/AAOS?", "NO; múltiples ensayos clínicos y metaanálisis confirman reducción de transfusiones del 50–70 % sin incremento de eventos tromboembólicos."),
                card("¿Por qué el bloqueo del canal del aductor (ACB) sustituyó al bloqueo del nervio femoral en artroplastia de rodilla?", "Porque bloquea selectivamente el nervio safeno (sensitivo puro), logrando excelente analgesia mientras preserva la fuerza del cuádriceps para caminar el día 0 sin caídas."),
                card("¿Qué estructura controla el bloqueo IPACK en artroplastia de rodilla sin producir pie caído?", "Infiltra entre la arteria poplítea y la cápsula posterior de la rodilla, bloqueando ramas sensitivas articulares posteriores y respetando los nervios tibial y peroneo."),
                card("¿Qué bloqueo regional motor-preservador se emplea en cirugía de cadera y fractura de cadera geriátrica?", "Bloqueo PENG (Pericapsular Nerve Group) o bloqueo de fascia ilíaca suprainguinal."),
                card("¿Qué efecto adverso casi constante tiene el bloqueo interescalénico en cirugía de hombro y cuándo está contraindicado?", "Parálisis ipsilateral del nervio frénico (>90 %); contraindicado en EPOC severo o enfermedad pulmonar restrictiva grave."),
                card("¿Cuál es la recomendación actual de ayuno preoperatorio según guías ASA y ERAS?", "Sólidos hasta 6 horas antes y líquidos claros (bebida con carbohidratos) hasta 2 horas antes de la anestesia."),
                card("¿Qué debe hacerse ante una anemia ferropénica (Hb 10.5 g/dL, ferritina baja) detectada 4–6 semanas antes de una ATR electiva?", "Tratar con hierro intravenoso preoperatorio para llevar la Hb >=12 g/dL y evitar transfusiones alogénicas."),
                card("¿Cuál es la meta recomendada de glucemia perioperatoria y temperatura corporal en ERAS ortopédico?", "Glucemia entre 110 y 180 mg/dL (evitando hipoglucemias) y normotermia estricta >=36.0 °C."),
                card("¿Cuál es la conducta recomendada ante una bacteriuria ASINTOMÁTICA antes de una artroplastia electiva (IDSA/ICM)?", "NO solicitar urocultivo de tamizaje rutinario en asintomáticos ni administrar antibióticos ni cancelar la cirugía (sí tratar la ITU sintomática)."),
                card("¿Cuál es el papel de los drenajes cerrados de succión y la sonda Foley rutinaria en protocolos ERAS de artroplastia primaria?", "Se desaconseja su uso rutinario: los drenajes aumentan el sangrado/transfusión y las sondas Foley elevan las ITU y retrasan la deambulación."),
                card("¿Qué fármacos deben EVITARSE en adultos mayores hospitalizados para prevenir el delirio posoperatorio?", "Benzodiacepinas, antihistamínicos anticolinérgicos (difenhidramina), meperidina y exceso de opioides o gabapentinoides."),
            ],
            "preguntas": [
                preg("Una mujer de 68 años programada para artroplastia total de rodilla en 5 semanas presenta Hb 10.4 g/dL, VCM 76 fL y ferritina 14 ng/mL. ¿Cuál es la intervención ERAS más efectiva antes de la cirugía?", ["Administrar hierro intravenoso preoperatorio para corregir la anemia ferropénica antes de operar", "Operar con Hb 10.4 y transfundir 2 paquetes globulares de rutina en quirófano", "Colocar dos drenajes aspirativos posoperatorios", "Ayunar 16 horas antes de la cirugía"], 0, "Optimizar la anemia ferropénica con hierro IV 3–4 semanas antes sube la hemoglobina y evita transfusiones alogénicas y sus riesgos."),
                preg("¿Qué combinación de bloqueos regionales proporciona la mejor analgesia anterior y posterior tras una ATR preservando al mismo tiempo la fuerza del cuádriceps y evitando el pie caído?", ["Bloqueo del canal del aductor (ACB) más infiltración periarticular (LIA) o bloqueo IPACK", "Bloqueo clásico del nervio femoral más bloqueo troncular del nervio ciático", "Anestesia general profunda más morfina IV exclusivamente", "Bloqueo interescalénico bilateral"], 0, "ACB respeta el cuádriceps (nervio safeno sensitivo) y LIA/IPACK cubren la cápsula posterior sin bloquear el nervio peroneo."),
                preg("¿Cuál de las siguientes afirmaciones sobre el ácido tranexámico (TXA) en artroplastia primaria está respaldada por las guías AAHKS/AAOS?", ["Reduce la pérdida sanguínea y las transfusiones en ~50–70 % sin aumentar el riesgo de TVP ni TEP", "Duplica la incidencia de embolia pulmonar mortal", "Solo funciona por vía oral y nunca por vía IV o tópica", "Está contraindicado si se usa anestesia espinal"], 0, "Múltiples ensayos y metaanálisis demuestran que el TXA IV, tópico u oral es seguro y altamente eficaz para reducir transfusiones."),
                preg("Un paciente de 71 años asintomático urinario va a someterse mañana a artroplastia de cadera; alguien le pidió por rutina un examen general de orina y urocultivo que reporta E. coli >100,000 UFC/mL sin disuria, sin fiebre ni síntomas urinarios. Según guías IDSA e ICM, ¿cuál es la conducta basada en evidencia?", ["Proceder con la cirugía bajo profilaxis antibiótica quirúrgica estándar sin cancelar ni dar antibiótico prolongado por bacteriuria asintomática", "Cancelar la prótesis 1 mes y dar 14 días de carbapenémico IV", "Instalar una sonda Foley permanente por 7 días", "Duplicar la dosis de vancomicina por 10 días"], 0, "La bacteriuria asintomática en mayores no causa infección periprotésica por el mismo germen; tratarla solo selecciona resistencia bacteriana."),
                preg("Un hombre de 74 años con EPOC grave oxígeno-dependiente será operado de prótesis reversa de hombro. ¿Por qué debes evitar un bloqueo interescalénico convencional a dosis estándar?", ["Porque produce bloqueo del nervio frénico ipsilateral con paresia hemidiafragmática en >90 % de los casos, arriesgando insuficiencia respiratoria aguda", "Porque no provee analgesia en el hombro", "Porque paraliza permanentemente el nervio cubital", "Porque bloquea la arteria femoral"], 0, "La parálisis hemidiafragmática por bloqueo del frénico puede descompensar gravemente a un paciente con EPOC severo; usar bloqueo supraescapular + axilar."),
                preg("¿Cuál es la meta de glucemia perioperatoria recomendada por ERAS y guías quirúrgicas para minimizar infecciones sin provocar hipoglucemias graves?", ["Entre 110 y 180 mg/dL", "Menor de 70 mg/dL", "Entre 220 y 280 mg/dL", "No se mide glucemia en cirugía ortopédica"], 0, "Mantener la glucemia <180 mg/dL (rango 110–180 mg/dL) reduce significativamente la infección del sitio quirúrgico evitando hipoglucemia peligrosa."),
                preg("Un paciente de 82 años operado de fractura de cadera presenta inquietud nocturna leve. ¿Cuál de las siguientes medidas aumenta peligrosamente el riesgo de delirio posoperatorio y debe EVITARSE?", ["Prescribir diazepam (benzodiacepina) o difenhidramina y dejar sonda Foley innecesaria", "Devolverle sus lentes y audífono, controlar el dolor con paracetamol/bloqueo y orientarlo en la habitación", "Retirar la sonda urinaria tempranamente y movilizarlo a silla", "Verificar saturación de oxígeno, hemoglobina y sodio"], 0, "Benzodiacepinas y anticolinérgicos (difenhidramina) son precipitantes clásicos de delirio posoperatorio en ancianos."),
                preg("Según las guías modernas de ayuno preoperatorio (ASA / ERAS), ¿hasta cuántas horas antes de la inducción anestésica puede un paciente sano ingerir líquidos claros o una bebida con carbohidratos?", ["Hasta 2 horas antes de la anestesia", "Mínimo 14 horas antes", "Hasta 15 minutos antes", "No puede beber líquidos desde la tarde del día previo"], 0, "El vaciamiento gástrico de líquidos claros ocurre en <2 horas; evitar ayunos de 12 h reduce sed, catabolismo y resistencia a la insulina."),
            ],
            "caso": {
                "titulo": "Diseño de vía clínica ERAS para artroplastia total de rodilla en paciente diabética",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Evalúas en consulta preoperatoria a una mujer de 67 años con gonartrosis severa candidata a ATR en 6 semanas. Tiene diabetes tipo 2 (HbA1c 7.2 %), IMC 29, hemoglobina 10.5 g/dL (ferritina 16 ng/mL, hierro bajo) y fuma 6 cigarros diarios. Está muy ansiosa por el dolor y el tiempo en cama. ¿Qué paquete de optimización ERAS indicas durante estas 6 semanas previas?",
                        "opciones": [
                            {"t": "Administrar hierro IV para elevar Hb >=12 g/dL, suspender tabaco al menos 4 semanas antes, educación preoperatoria ('escuela de prótesis') y mantener líquidos claros hasta 2 h antes de la cirugía", "ok": True, "ir": "n2", "fb": "Optimización ERAS completa: ataca los tres grandes modificables (anemia, tabaco y ansiedad/ayuno) reduciendo transfusiones e infección."},
                            {"t": "Operar mañana mismo transfundiendo sangre en quirófano sin suspender el tabaco", "ok": False, "ir": "n1", "fb": "Error: operar electivamente con Hb 10.5 y tabaquismo activo eleva innecesariamente transfusiones, necrosis cutánea e infección periprotésica."},
                            {"t": "Indicar 16 horas de ayuno absoluto antes de la cirugía y solicitar urocultivo rutinario aunque esté asintomática", "ok": False, "ir": "n1", "fb": "Prácticas obsoletas contrarias a ERAS/IDSA que empeoran el catabolismo y promueven antibióticos innecesarios."},
                        ],
                    },
                    "n2": {
                        "texto": "Llegado el día de la cirugía, su hemoglobina subió a 12.6 g/dL y dejó de fumar hace 5 semanas. ¿Qué combinación intraoperatoria y posoperatoria inmediata garantiza máximo ahorro sanguíneo, mínimo dolor y marcha segura el mismo día?",
                        "opciones": [
                            {"t": "Anestesia espinal + bloqueo del canal del aductor + LIA/IPACK + TXA 1 g IV preincisión y a las 3 h + dexametasona 8 mg IV + sin drenaje ni sonda Foley de rutina + marcha en 4–6 h vigilando glucemia 110–180 mg/dL", "ok": True, "ir": "fin", "fb": "Ejecución ERAS de nivel internacional: protege fuerza del cuádriceps, controla sangrado y dolor sin exceso de opioides y permite recuperación acelerada segura."},
                            {"t": "Bloqueo del nervio femoral completo + drenaje aspirativo + sonda Foley por 3 días + morfina IV en bomba + reposo absoluto 48 horas", "ok": False, "ir": "n2", "fb": "Antítesis de ERAS: debilita el cuádriceps (caídas), aumenta transfusiones, eleva ITU y prolonga la hospitalización."},
                            {"t": "Omitir TXA por miedo a trombosis y mantener temperatura de quirófano baja sin manta térmica", "ok": False, "ir": "n2", "fb": "Doble error: omitir TXA aumenta sangrado y la hipotermia <36 °C eleva hemorragia e infección quirúrgica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La paciente camina 25 metros con andadera a las 5 horas de operada con EVA 2/10, glucemias entre 135 y 165 mg/dL y hemoglobina de 11.4 g/dL al día siguiente sin transfusiones. Cumple todos los criterios objetivos y egresa a casa a las 24 horas con seguimiento telefónico exitoso.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 3: Metodología de la investigación y bioestadística (nivel R3)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-ges-investigacion-bioestadistica",
            "titulo": "Metodología de la investigación y bioestadística (nivel R3)",
            "anio": "R3",
            "bloque": 7,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Supervivencia de implantes (Kaplan-Meier), metaanálisis (Forest plot, I²) y avance de tesis",
            "minutos": 19,
            "preguntaInicial": "Lees un artículo de registro de artroplastias que compara dos copas acetabulares a 10 años con curvas de Kaplan-Meier (Log-Rank p = 0.03) y un metaanálisis cuyo Forest plot muestra un RR de 0.78 (IC 95 %: 0.59–1.04) con heterogeneidad I² = 78 %: ¿qué significa un dato censurado en Kaplan-Meier, es estadísticamente significativo ese metaanálisis y qué indica una I² tan alta?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "En el tercer año de residencia, la investigación científica deja de ser teoría abstracta: estás diseñando o ejecutando tu tesis de especialidad y leyendo cada semana ensayos clínicos, registros nacionales de implantes y metaanálisis que influyen en qué prótesis o técnica eliges para tus pacientes. Dominar el análisis de supervivencia de Kaplan-Meier, la lectura crítica de Forest plots y heterogeneidad, la diferencia entre significancia estadística y relevancia clínica (MCID), y la gestión ética y metodológica de tu tesis te convierte en un cirujano con criterio científico propio.",
                "secciones": [
                    {
                        "h": "1. Análisis de supervivencia de implantes: curvas de Kaplan-Meier, censura y riesgo competitivo",
                        "rotulos": ["Datos censurados", "Log-Rank y Cox (HR)", "Riesgo competitivo"],
                        "puntos": [
                            "El análisis de supervivencia evalúa el tiempo transcurrido hasta que ocurre un evento binario definido (por ejemplo, revisión quirúrgica de una artroplastia por aflojamiento o muerte). A diferencia de una proporción simple de fracasos, el método de KAPLAN-MEIER aprovecha la información de pacientes con tiempos de seguimiento desiguales.",
                            "Concepto clave de DATO CENSURADO (censura por la derecha): ocurre cuando un paciente llega al final del estudio sin haber sufrido el evento (implante intacto), se pierde durante el seguimiento o fallece por otra causa sin falla protésica; en la curva aparece como una marca vertical ('tick') y sale del denominador en los intervalos posteriores sin contarse como fracaso.",
                            "La prueba estadística no paramétrica estándar para comparar dos o más curvas de Kaplan-Meier es la prueba de LOG-RANK (p <0.05 indica diferencia global entre las curvas). Cuando se requiere ajustar por múltiples covariables confusoras (edad, IMC, sexo, diagnóstico) se utiliza el modelo de regresión de riesgos proporcionales de COX, que arroja un Hazard Ratio (HR) con intervalo de confianza del 95 %.",
                            "Trampa metodológica crucial en registros ortopédicos (artroplastias en ancianos): el método de Kaplan-Meier asume censura no informativa y tiende a SOBREESTIMAR la tasa acumulada de revisión en poblaciones añosas donde la muerte del paciente impide observar futuras revisiones (riesgo competitivo); por ello, los registros modernos (NJR, AOANJRR, Sueco) complementan Kaplan-Meier con funciones de incidencia acumulada (CIF / modelo de Fine-Gray) que consideran la muerte como evento competitivo.",
                            "Al leer una curva de Kaplan-Meier, verifica siempre la tabla inferior de 'pacientes en riesgo' ('number at risk'): si al año 10 quedan muy pocos pacientes en riesgo (<20–30), el tramo final de la curva tiene intervalos de confianza amplísimos y escasa precisión.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-kaplan.png",
                            "Representación conceptual de curvas de supervivencia de implantes (Kaplan-Meier con marcas de censura) y síntesis cuantitativa en Forest plot.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Revisiones sistemáticas y metaanálisis: lectura del Forest Plot, I² y Funnel Plot",
                        "rotulos": ["Forest Plot e IC 95 %", "Heterogeneidad I²", "Sesgo publicación (Funnel)"],
                        "puntos": [
                            "Un metaanálisis combina estadísticamente los resultados de múltiples estudios primarios que responden la misma pregunta PICO, aumentando el poder estadístico y la precisión del estimador global (Nivel I de evidencia cuando agrupa ensayos clínicos aleatorizados homogéneos de alta calidad; ¡pero un metaanálisis de estudios observacionales sesgados sigue teniendo evidencia de baja certeza: 'basura que entra, basura que sale'!).",
                            "Lectura rápida y exacta de un FOREST PLOT: cada estudio se grafica como un cuadrado (cuyo tamaño refleja su peso estadístico) cruzado por una línea horizontal (su intervalo de confianza del 95 %), y al pie aparece un ROMBO que representa el efecto combinado global. La línea vertical central es la línea de NO EFECTO (valor 1.0 para Odds Ratio, Riesgo Relativo y Hazard Ratio; valor 0 para Diferencia de Medias). Regla de oro: si el IC 95 % del rombo CRUZA la línea de no efecto, el resultado NO es estadísticamente significativo (p >=0.05).",
                            "La heterogeneidad entre estudios (variabilidad real más allá del azar) se cuantifica con el estadístico I² de Higgins (0 % a 100 %): <25 % baja, 25–50 % moderada, >50–75 % sustancial/alta. Ante heterogeneidad importante (>50 %) debe emplearse un modelo de EFECTOS ALEATORIOS (en lugar de efectos fijos) y explorar subgrupos o metarregresión para explicar por qué difieren los estudios.",
                            "El sesgo de publicación (tendencia a publicar estudios con resultados positivos y engavetar estudios negativos) se evalúa visualmente mediante el FUNNEL PLOT (gráfico de embudo: efecto vs precisión/tamaño muestral): un embudo simétrico sugiere bajo sesgo; un embudo asimétrico con 'hueco' en una esquina inferior sugiere estudios pequeños negativos no publicados (confirmable con la prueba de Egger).",
                            "Toda revisión sistemática y metaanálisis riguroso debe registrarse prospectivamente en PROSPERO antes de iniciar la extracción de datos y reportarse siguiendo la lista de verificación PRISMA 2020 y la evaluación de riesgo de sesgo (RoB 2 para ECA, ROBINS-I/Newcastle-Ottawa para observacionales) más certeza de la evidencia con GRADE.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-investigacion-kaplan.svg",
                            "Guía práctica de lectura crítica: Kaplan-Meier, Forest Plot, heterogeneidad I², MCID y diseño de tesis R3.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Significancia estadística vs relevancia clínica: MCID, PASS, NNT y poder estadístico",
                        "rotulos": ["Error alfa y beta", "MCID y PASS", "NNT y NNH"],
                        "puntos": [
                            "Un error frecuente al interpretar artículos ortopédicos es confundir significancia estadística (valor p <0.05, probabilidad de observar ese resultado por azar si la hipótesis nula fuera cierta) con importancia clínica real para el paciente.",
                            "La Diferencia Mínima Clínicamente Importante (MCID, Minimal Clinically Important Difference) define el cambio más pequeño en una escala reportada por el paciente (PROMs como KOOS, IKDC, DASH, ODI o EVA) que el paciente percibe realmente como beneficioso (por ejemplo, ~10–15 puntos en DASH o ~1.5–2 cm en EVA). Si un estudio enorme con 5,000 pacientes encuentra que una prótesis robótica mejora 2.1 puntos en KOOS con p = 0.001, pero el MCID es 10 puntos, el hallazgo es estadísticamente significativo pero CLÍNICAMENTE IRRELEVANTE.",
                            "El Estado de Síntomas Aceptable para el Paciente (PASS, Patient Acceptable Symptom State) complementa al MCID indicando el puntaje absoluto a partir del cual el paciente se siente satisfecho con su estado actual ('sentirse bien' vs 'sentirse un poco mejor').",
                            "Para traducir riesgos absolutos a la práctica clínica diaria utiliza el Número Necesario a Tratar (NNT = 1 / Reducción Absoluta de Riesgo [RAR]): si un tratamiento baja las infecciones de 4 % a 2 % (RAR = 2 % = 0.02), el NNT es 1 / 0.02 = 50 (necesitas tratar a 50 pacientes para evitar 1 infección). Compara siempre el NNT frente al Número Necesario para Dañar (NNH) y desconfía cuando un folleto comercial anuncia solo la Reducción Relativa de Riesgo ('50 % menos riesgo') ocultando una RAR minúscula.",
                            "En el diseño de estudios: el Error Tipo I (alfa, usualmente 0.05) es el falso positivo (rechazar una hipótesis nula verdadera); el Error Tipo II (beta, usualmente 0.20) es el falso negativo (no detectar una diferencia real por falta de tamaño muestral). El PODER ESTADÍSTICO (1 − beta, meta >=80 %) depende del tamaño de la muestra, la magnitud del efecto buscado y la variabilidad de los datos.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-kaplan.png",
                            "Interpretación integrada de curvas de tiempo al evento y precisión de intervalos de confianza en estudios ortopédicos.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Jerarquía de evidencia, pruebas estadísticas básicas y control de sesgos",
                        "rotulos": ["Niveles de evidencia I–V", "Elección de prueba estadística", "Sesgo de confusión"],
                        "puntos": [
                            "La jerarquía clásica de niveles de evidencia (OCEBM / JBJS): Nivel I (ECA de alta calidad o revisión sistemática de ECA homogéneos), Nivel II (estudios de cohorte prospectivos o ECA de menor calidad), Nivel III (estudios de casos y controles o cohortes retrospectivas), Nivel IV (series de casos sin grupo control) y Nivel V (opinión de expertos o estudios biomecánicos/cadavéricos).",
                            "Guía práctica rápida para elegir la prueba estadística en tu tesis: 1) Variables categóricas (ej. infección sí/no entre dos técnicas): Chi-cuadrada (o prueba exacta de Fisher si alguna celda esperada es <5); 2) Variable continua con distribución NORMAL entre 2 grupos independientes: t de Student (o ANOVA si >=3 grupos); 3) Variable continua NO normal u ordinal entre 2 grupos independientes: U de Mann-Whitney (o Kruskal-Wallis si >=3 grupos); 4) Comparación pareada antes-después en el mismo paciente: t pareada (normal) o Wilcoxon (no normal); y 5) Tiempo hasta un evento: Kaplan-Meier + Log-Rank / regresión de Cox.",
                            "Principales sesgos en investigación ortopédica: sesgo de selección (asignar casos fáciles a la técnica nueva), sesgo de detección/medición (evaluador no cegado al tipo de prótesis), sesgo de desgaste ('attrition bias' cuando se pierde >20 % del seguimiento, invalidando conclusiones) y SESGO DE CONFUSIÓN (una tercera variable asociada tanto a la exposición como al desenlace, ej. edad o tabaquismo; se controla mediante aleatorización en el diseño o regresión multivariable/emparejamiento por propensión en el análisis).",
                            "En ensayos clínicos aleatorizados, el análisis por INTENCIÓN DE TRATAR (ITT: analizar a cada paciente en el grupo al que fue aleatorizado originalmente, aunque haya cruzado al otro brazo) preserva el balance de la aleatorización y refleja la efectividad real en el mundo clínico (un análisis solo 'por protocolo' introduce sesgo de selección).",
                            "Conoce las guías internacionales EQUATOR de reporte obligatorio según diseño: CONSORT (ensayos aleatorizados), STROBE (estudios observacionales: cohortes, casos-controles y transversales), PRISMA (revisiones sistemáticas y metaanálisis), STARD (estudios de pruebas diagnósticas) y CARE (reportes de caso).",
                        ],
                        "figura": fig_svg(
                            "r3-ges-investigacion-kaplan.svg",
                            "Mapa rápido de selección de pruebas estadísticas y guías EQUATOR (CONSORT, STROBE, PRISMA) para tesis de R3.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Ejecución eficiente y ética de la tesis de especialidad en R3",
                        "rotulos": ["Pregunta FINER / PICO", "Comité de Ética (CEI)", "Base de datos limpia"],
                        "puntos": [
                            "El tercer año es el punto de inflexión para la tesis de posgrado: llegar a R4 sin protocolo aprobado ni recolección avanzada genera estrés extremo y trabajos de baja calidad. Todo protocolo sólido arranca con una pregunta estructurada PICO (Población, Intervención/Exposición, Comparador, Desenlace/Outcome y Tiempo) que cumpla los criterios FINER (Factible, Interesante, Novedosa, Ética y Relevante).",
                            "Errores que bloquean tesis de residentes: elegir una pregunta demasiado ambiciosa para el volumen real de pacientes del hospital, no calcular el tamaño de muestra a priori (resultando en un estudio sin poder estadístico) o recolectar variables desordenadas en texto libre en lugar de una base codificada numéricamente desde el día 1.",
                            "Requisitos éticos y regulatorios obligatorios en México (Reglamento de la Ley General de Salud en Materia de Investigación para la Salud, NOM-012-SSA3-2012 y Declaración de Helsinki): NINGÚN estudio con pacientes o expedientes puede iniciar recolección sin aprobación formal del Comité de Investigación y Comité de Ética en Investigación (CEI) de la sede, consentimiento informado cuando corresponda y disociación/anonimización estricta de datos personales (LFPDPPP: jamás guardar nombres completos ni números de afiliación en hojas de cálculo personales o la nube).",
                            "Buenas prácticas en manejo de datos: construir un diccionario de variables cerrado, respaldar periódicamente copias anonimizadas, usar un folio de estudio independiente del expediente y utilizar software reproducible (R, Jamovi, JASP, SPSS o Python) documentando cada paso del análisis estadístico.",
                            "Si se emplean cuestionarios o escalas funcionales en español (KOOS, ODI, DASH, Constant, AOFAS), utilizar SIEMPRE versiones previamente validadas transculturalmente en español (evitando traducciones improvisadas no validadas).",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-kaplan.png",
                            "Aplicación práctica de análisis estadístico reproducible en el avance de tesis de especialidad.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Lectura crítica de registros de implantes e integridad científica",
                        "rotulos": ["Registros nacionales", "p-hacking y HARKing", "Criterios ICMJE autoría"],
                        "puntos": [
                            "Los registros nacionales de artroplastias (Reino Unido NJR, Australia AOANJRR, Suecia, EE. UU. AJRR) vigilan cientos de miles de implantes en el mundo real con >95 % de captura, permitiendo detectar tempranamente implantes defectuosos (como ocurrió con las prótesis metal-metal de gran diámetro) mucho antes que las series pequeñas de centros individuales.",
                            "Prácticas cuestionables de investigación que debes identificar al leer artículos y evitar en tu tesis: el 'p-hacking' (hacer decenas de comparaciones múltiples sin corrección hasta pescar una p <0.05 por azar), el 'HARKing' (formular la hipótesis después de ver los resultados) y el 'spin' editorial (concluir en el resumen que un tratamiento es 'prometedor' cuando el desenlace primario no fue significativo).",
                            "Los cuatro criterios acumulativos de autoría del ICMJE (International Committee of Medical Journal Editors) exigen que TODO coautor haya: 1) Contribuido sustancialmente a la concepción/diseño o adquisición/análisis de datos; 2) Redactado o revisado críticamente el manuscrito; 3) Aprobado la versión final; y 4) Aceptado responsabilidad pública por la integridad del trabajo (la autoría honorífica o fantasma es una falta ética).",
                            "Al presentar resultados en un congreso o tesis, reportar intervalos de confianza del 95 % y tamaños del efecto (no solo valores p aislados) y reconocer abiertamente las limitaciones del estudio demuestran madurez académica.",
                            "La literatura científica es dinámica: contrastar cada recomendación nueva con ensayos aleatorizados replicados y guías independientes blinda tu práctica clínica frente a modas pasajeras financiadas por la industria.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-investigacion-kaplan.svg",
                            "Criterios de integridad científica, lectura de registros de implantes y estándares de publicación biomédica.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Herramienta / prueba", "Cuándo se usa", "Interpretación clave", "Trampa común"],
                    "filas": [
                        ["Kaplan-Meier + Log-Rank", "Supervivencia de implantes con censura", "Probabilidad acumulada libre de revisión", "Pocos 'en riesgo' al final / muerte competitiva"],
                        ["Metaanálisis (Forest Plot)", "Sintetizar estudios PICO homogéneos", "Rombo con IC 95 % sin cruzar 1 (RR/OR)", "I² >50 % indica alta heterogeneidad"],
                        ["MCID vs valor p", "Evaluar si una mejora importa al paciente", "Cambio real >= umbral percibido", "p <0.05 con cambio clínico minúsculo"],
                        ["Chi² / t / Mann-Whitney", "Comparar 2 grupos en tesis R3", "Según variable (categ., normal, no normal)", "Usar t de Student en datos muy asimétricos"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar recolección de datos o revisión de expedientes para tu tesis sin aprobación del Comité de Ética e Investigación (NOM-012-SSA3-2012) o guardando nombres/CURP sin anonimizar: falta ética y legal grave.",
                    "Concluir que una técnica quirúrgica es superior porque el metaanálisis muestra RR 0.78 cuando su IC 95 % es 0.59–1.04: al cruzar 1.0 NO es estadísticamente significativo.",
                    "Cambiar tu técnica quirúrgica por una diferencia de 2 puntos en una escala de 100 solo porque tuvo p = 0.002 cuando el MCID es 12 puntos: significancia estadística sin beneficio clínico.",
                    "Aceptar resultados de un ensayo clínico con >25 % de pérdidas de seguimiento o sin análisis por intención de tratar sin cuestionar su validez interna.",
                ],
                "perlas": [
                    "Un dato censurado en Kaplan-Meier es un paciente que no presentó el evento durante su tiempo observado (sigue sano al cierre, se perdió o murió por otra causa).",
                    "En un Forest plot: si el intervalo de confianza del 95 % cruza 1.0 (en RR/OR/HR) o 0 (en diferencia de medias), NO hay significancia estadística.",
                    "NNT = 1 / Reducción Absoluta de Riesgo (RAR); desconfía cuando solo te muestran la Reducción Relativa de Riesgo sin el riesgo basal.",
                    "Guías de reporte EQUATOR: CONSORT = ensayos clínicos; STROBE = observacionales; PRISMA = revisiones sistemáticas y metaanálisis.",
                    "La asimetría en un Funnel Plot (gráfico de embudo) sugiere sesgo de publicación (estudios pequeños con resultados negativos no publicados).",
                ],
            },
            "guion": {
                "entrada": "Un cirujano ortopedista sin lectura crítica queda a merced del último folleto comercial que le dejan en el quirófano. En el R3 necesitas dominar la bioestadística real de nuestra especialidad: cómo leer una curva de supervivencia de implantes de Kaplan-Meier, cómo descifrar en diez segundos un Forest plot, por qué un valor p pequeño no siempre implica beneficio clínico y cómo llevar tu tesis a buen puerto.",
                "puentes": [
                    "Empecemos por la herramienta insignia de los registros de prótesis: las curvas de Kaplan-Meier, el concepto de datos censurados y la trampa del riesgo competitivo.",
                    "Pasemos a las revisiones sistemáticas y metaanálisis: cómo leer el rombo del Forest plot, la heterogeneidad I cuadrada y el gráfico de embudo.",
                    "Ahora resolvamos la confusión más común de la literatura médica: significancia estadística frente a diferencia mínima clínicamente importante y número necesario a tratar.",
                    "Revisemos la tabla rápida para elegir la prueba estadística correcta en tu tesis y cómo identificar sesgos de confusión o pérdida de seguimiento.",
                    "Bajemos a tierra con tu proyecto de R3: cómo estructurar una pregunta PICO viable, cumplir la NOM-012 ante el comité de ética y proteger la privacidad de datos.",
                    "Cerramos abordando la lectura de registros nacionales, las prácticas cuestionables como el p-hacking y los criterios reales de autoría.",
                ],
                "cierre": "Llévate esta caja de herramientas metodológicas: revisa siempre el número en riesgo en Kaplan-Meier, comprueba si el intervalo de confianza cruza la línea de no efecto en el Forest plot, exige superar el MCID antes de cambiar tu práctica y blinda tu tesis con comité de ética y anonimización. Resuelve el caso clínico ahora.",
            },
            "guias": [
                {"t": "Page MJ et al. — The PRISMA 2020 Statement for Reporting Systematic Reviews (BMJ 2021)", "u": "https://pubmed.ncbi.nlm.nih.gov/33782057/"},
                {"t": "Ranstam J, Robertsson O — Statistical Analysis of Arthroplasty Register Data (Acta Orthop / Kaplan-Meier vs Competing Risk)", "u": "https://pubmed.ncbi.nlm.nih.gov/20170422/"},
                {"t": "NOM-012-SSA3-2012 — Criterios para la ejecución de proyectos de investigación para la salud en seres humanos (DOF México)", "u": "https://dof.gob.mx/nota_detalle.php?codigo=5284148&fecha=04/01/2013"},
                {"t": "Jaeschke R, Singer J, Guyatt GH — Measurement of Health Status: Ascertaining the Minimal Clinically Important Difference (MCID)", "u": "https://pubmed.ncbi.nlm.nih.gov/2691207/"},
            ],
            "tarjetas": [
                card("¿Qué es un 'dato censurado' en una curva de supervivencia de implantes de Kaplan-Meier?", "Un paciente que no presentó el evento (revisión) hasta su último contacto observado (sigue sano al fin del estudio, se perdió o murió por otra causa)."),
                card("¿Qué prueba compara dos curvas de Kaplan-Meier y qué modelo permite ajustar por covariables confusoras?", "Prueba de Log-Rank para comparar curvas; modelo de riesgos proporcionales de Cox (arroja Hazard Ratio) para ajustar covariables."),
                card("¿Por qué el método de Kaplan-Meier sobreestima el riesgo acumulado de revisión protésica en cohortes muy ancianas?", "Porque trata la muerte del paciente como censura no informativa en lugar de riesgo competitivo (donde se prefieren funciones de incidencia acumulada CIF)."),
                card("¿Cuándo es estadísticamente significativo el rombo global de un Forest plot para Riesgo Relativo (RR) u Odds Ratio (OR)?", "Cuando su intervalo de confianza del 95 % NO cruza el valor de no efecto 1.0 (o 0 si se trata de diferencia de medias)."),
                card("¿Qué mide el estadístico I² en un metaanálisis y qué implica un valor >50–75 %?", "Mide el porcentaje de variabilidad entre estudios debido a heterogeneidad real (no al azar); >50–75 % indica heterogeneidad sustancial y obliga a usar efectos aleatorios y buscar causas."),
                card("¿Qué sesgo detecta un Funnel Plot (gráfico de embudo) marcadamente asimétrico?", "Sesgo de publicación (estudios pequeños con resultados negativos o nulos que nunca fueron publicados)."),
                card("¿Qué es la Diferencia Mínima Clínicamente Importante (MCID)?", "El cambio más pequeño en una escala clínica (ej. KOOS, DASH, EVA) que el paciente percibe realmente como un beneficio significativo, independientemente del valor p."),
                card("¿Cómo se calcula el Número Necesario a Tratar (NNT) si un protocolo baja las infecciones del 5 % al 3 %?", "RAR = 5 % − 3 % = 2 % (0.02); NNT = 1 / 0.02 = 50 pacientes tratados para evitar 1 infección."),
                card("¿Qué diferencia al Error Tipo I (alfa) del Error Tipo II (beta) y cómo se define el poder estadístico?", "Error alfa = falso positivo (usualmente 0.05); Error beta = falso negativo (usualmente 0.20); Poder estadístico = 1 − beta (meta >=80 %)."),
                card("¿Qué prueba estadística usarías para comparar dolor EVA (no normal) entre 2 grupos independientes, y cuál para infección sí/no?", "EVA no normal entre 2 grupos: U de Mann-Whitney; infección sí/no (categórica): Chi-cuadrada o prueba exacta de Fisher."),
                card("¿Qué guía de reporte EQUATOR corresponde a ensayos clínicos, observacionales y revisiones sistemáticas?", "CONSORT (ensayos clínicos aleatorizados), STROBE (estudios observacionales) y PRISMA (revisiones sistemáticas/metaanálisis)."),
                card("¿Qué norma mexicana regula los proyectos de investigación en seres humanos y exige aprobación de Comité de Ética antes de iniciar la tesis?", "La NOM-012-SSA3-2012 (junto con el Reglamento de la Ley General de Salud y protección de datos LFPDPPP)."),
            ],
            "preguntas": [
                preg("Un metaanálisis sobre fijación de fracturas de tobillo presenta un Forest plot con un Odds Ratio combinado de 0.74 (IC 95 %: 0.52 a 1.06) y una heterogeneidad I² = 76 %. ¿Cuál es la interpretación correcta?", ["La diferencia NO es estadísticamente significativa (el IC 95 % cruza 1.0) y existe heterogeneidad sustancial entre los estudios incluidos", "La diferencia es altamente significativa porque el OR es menor a 1", "La I² de 76 % demuestra que todos los estudios son idénticos", "Prueba de manera definitiva que el nuevo implante es superior"], 0, "Todo IC 95 % de OR/RR que incluye el 1.0 carece de significancia estadística (p >=0.05), e I² >75 % muestra gran heterogeneidad."),
                preg("En una curva de supervivencia de Kaplan-Meier de una prótesis total de cadera a 12 años, un paciente fallece de infarto a los 7 años con su prótesis funcionando perfectamente sin dolor ni aflojamiento. ¿Cómo se maneja este paciente en Kaplan-Meier?", ["Se registra como dato censurado en el año 7 (contribuye hasta el año 7 y no se cuenta como falla del implante)", "Se elimina por completo desde el día cero del estudio", "Se contabiliza como falla protésica en el año 7", "Se asume que habría llegado intacto al año 12"], 0, "En Kaplan-Meier los pacientes que mueren con el implante intacto o se pierden se censuran en su último tiempo observado (si bien en ancianos conviene analizar muerte como riesgo competitivo)."),
                preg("Un ensayo clínico con 4,000 pacientes compara cirugía robótica vs convencional en ATR y encuentra una diferencia en la escala KOOS de 2.4 puntos a favor del robot (p = 0.003). Sabiendo que el MCID de KOOS es de 10 puntos, ¿cómo interpretas este resultado?", ["Es estadísticamente significativo por el enorme tamaño muestral, pero NO es clínicamente relevante para el paciente (menor al MCID)", "Es clínicamente revolucionario porque p <0.01", "Demuestra un error tipo II por falta de muestra", "Indica que la cirugía convencional empeora a los pacientes"], 0, "Muestras gigantescas detectan diferencias diminutas con p <0.05 que quedan muy por debajo del umbral perceptible por el paciente (MCID)."),
                preg("Un protocolo de profilaxis antibiótica reduce la infección profunda en fracturas de tibia del 6 % al 2 %. ¿Cuál es el Número Necesario a Tratar (NNT)?", ["25 pacientes", "4 pacientes", "67 pacientes", "100 pacientes"], 0, "Reducción Absoluta de Riesgo (RAR) = 6 % − 2 % = 4 % (0.04); NNT = 1 / 0.04 = 25."),
                preg("En tu tesis de R3 deseas comparar el puntaje funcional DASH (que NO sigue una distribución normal) entre dos grupos independientes de 40 pacientes cada uno (placa volar vs fijador externo). ¿Qué prueba estadística es la apropiada?", ["Prueba U de Mann-Whitney", "Prueba de Chi-cuadrada", "Prueba t de Student pareada", "Regresión de Kaplan-Meier"], 0, "Para comparar una variable continua u ordinal sin distribución normal entre dos grupos independientes se emplea la prueba no paramétrica U de Mann-Whitney."),
                preg("Al evaluar la calidad de un ensayo clínico aleatorizado en trauma ortopédico, observas que 18 % de los pacientes asignados a manejo conservador terminaron operándose, pero los autores los analizaron dentro de su grupo original asignado al azar. ¿Cómo se llama este análisis y por qué es deseable?", ["Análisis por intención de tratar (ITT); preserva el balance de la aleatorización y evita sesgo de selección", "Sesgo de publicación; invalida el estudio", "p-hacking; manipula los resultados", "Análisis per-protocolo; duplica el sesgo de confusión"], 0, "El análisis por intención de tratar (ITT) es el estándar de oro en ECA porque mantiene la equivalencia pronóstica lograda por la aleatorización."),
                preg("¿Qué hallazgo en un Funnel Plot (gráfico de embudo) de un metaanálisis alerta sobre un probable sesgo de publicación?", ["Asimetría marcada con ausencia de estudios pequeños en la esquina de resultados negativos o nulos", "Un embudo completamente simétrico alrededor del estimador global", "Un valor de p = 0.001 en el estudio más grande", "Presencia de más de 5 estudios incluidos"], 0, "Cuando faltan estudios pequeños con efecto nulo/negativo en un lado de la base del embudo, sospechamos sesgo de publicación."),
                preg("Un residente de R3 quiere iniciar hoy mismo la revisión retrospectiva de 120 expedientes para su tesis y guardar en su laptop personal una hoja de Excel con nombre completo, número de expediente y diagnóstico de cada paciente. ¿Qué dos normas fundamentales está infringiendo?", ["Debe obtener primero aprobación del Comité de Ética e Investigación (NOM-012-SSA3-2012) y anonimizar/disociar los datos personales sin guardar identificadores directos (LFPDPPP)", "Ninguna, porque es un estudio retrospectivo", "Solo necesita permiso verbal del residente de R4", "Debe pagar regalías a la revista antes de revisar expedientes"], 0, "Incluso los estudios retrospectivos requieren dictamen de Comité de Ética/Investigación y estricta anonimización de datos personales."),
            ],
            "caso": {
                "titulo": "Lectura crítica de un implante nuevo y diseño correcto de tesis de R3",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "En una sesión bibliográfica, un representante presenta un metaanálisis patrocinado sobre un nuevo vástago femoral que anuncia '25 % de reducción relativa de revisiones' (RR 0.75, IC 95 %: 0.54–1.05, I² = 81 %) y una mejora de 1.8 puntos en el Harris Hip Score (p = 0.02, MCID = 10 puntos), basado en 4 series retrospectivas no aleatorizadas. Tu jefe de servicio te pide tu evaluación crítica de R3. ¿Cuál es tu conclusión metodológica?",
                        "opciones": [
                            {"t": "Evidencia insuficiente para cambiar de implante: el RR no es significativo (IC cruza 1.0), hay muy alta heterogeneidad (I² 81 %), la mejora en Harris Hip Score es clínicamente irrelevante (<MCID) y proviene de estudios retrospectivos con posible sesgo", "ok": True, "ir": "n2", "fb": "Lectura crítica magistral: desmontas el 'spin' comercial aplicando IC 95 %, I², MCID y nivel de evidencia en segundos."},
                            {"t": "Adoptar inmediatamente el vástago porque p = 0.02 en el Harris Hip Score y 25 % de reducción relativa demuestran superioridad clínica", "ok": False, "ir": "n1", "fb": "Caíste en tres trampas clásicas: un IC que cruza 1.0 no es significativo, 1.8 puntos no alcanzan el MCID y una reducción relativa sin significancia ni riesgo absoluto engaña."},
                            {"t": "El estudio es Nivel I de evidencia automática porque tiene la palabra 'metaanálisis' en el título", "ok": False, "ir": "n1", "fb": "Error: un metaanálisis de series retrospectivas no alcanza Nivel I; la certeza de la evidencia depende de la calidad de los estudios primarios."},
                        ],
                    },
                    "n2": {
                        "texto": "Al terminar la sesión, avanzas en tu propia tesis de R3 comparando la supervivencia a 5 años libre de revisión de dos tipos de clavos cefalomedulares en 160 pacientes con fractura de cadera geriátrica (donde 35 pacientes fallecieron de causas cardiovasculares durante el seguimiento con la fractura consolidada). ¿Qué método estadístico y qué pasos éticos debes planear en tu protocolo?",
                        "opciones": [
                            {"t": "Registrar el protocolo y obtener aprobación del Comité de Ética/Investigación (NOM-012), anonimizar los expedientes con folios, y analizar con curvas de Kaplan-Meier + Log-Rank complementadas con riesgo competitivo (CIF) por la mortalidad geriátrica", "ok": True, "ir": "fin", "fb": "Diseño de tesis sobresaliente: cumple ética regulatoria, protege privacidad y elige el método exacto para supervivencia con mortalidad competitiva."},
                            {"t": "Contar a los 35 pacientes fallecidos como 'falla del clavo' y usar una prueba t de Student simple sin registrar el protocolo", "ok": False, "ir": "n2", "fb": "Triple error: sin comité de ética no es publicable ni legal, contar muertes cardiovasculares como falla del implante sesga totalmente los resultados y la t de Student no analiza tiempo al evento."},
                            {"t": "Usar solo la lista de pacientes que acudieron a los 5 años excluyendo a todos los demás y guardando nombres completos en una carpeta pública", "ok": False, "ir": "n2", "fb": "Genera sesgo severo de desgaste/selección e infringe la protección de datos personales."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tu protocolo es aprobado sin observaciones por el Comité de Ética e Investigación. Al año siguiente presentas un análisis riguroso con curvas de supervivencia e incidencia acumulada siguiendo guías STROBE, listo para titulación oportuna y publicación indexada.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 4: Seguridad del paciente en cirugía ortopédica
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-ges-seguridad-paciente",
            "titulo": "Seguridad del paciente en cirugía ortopédica",
            "anio": "R3",
            "bloque": 7,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Prevención de error de lateralidad, tromboprofilaxis basada en riesgo y auditoría de infecciones",
            "minutos": 19,
            "preguntaInicial": "Te preparas para operar una artroscopía de rodilla izquierda en una sala con cambios recientes de programación; al revisar el expediente ves que la nota de ingreso dice 'rodilla derecha' mientras la resonancia y el paciente señalan 'rodilla izquierda': ¿qué protocolo de seguridad detiene el proceso antes de la anestesia y qué medidas del paquete preventivo ('bundle') reducen al mínimo las infecciones del sitio quirúrgico?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La cirugía ortopédica posee características que la convierten en una de las especialidades de mayor exposición a eventos adversos prevenibles: operamos estructuras anatómicas pares (derecho/izquierdo, múltiples dedos y niveles vertebrales), implantamos biomateriales permanentes vulnerables a la biopelícula bacteriana y movilizamos pacientes con alto riesgo tromboembólico. Para el residente de tercer año, dominar el Protocolo Universal contra el error de lateralidad, la estratificación moderna de tromboprofilaxis y los paquetes basados en evidencia contra la infección del sitio quirúrgico es una responsabilidad profesional ineludible.",
                "secciones": [
                    {
                        "h": "1. Prevención del error de lateralidad y sitio quirúrgico: Protocolo Universal y Lista OMS",
                        "rotulos": ["Evento centinela prevenible", "Marcaje con paciente despierto", "Time-Out activo"],
                        "puntos": [
                            "La cirugía en sitio, lado, nivel o paciente equivocado ('Wrong-Site Surgery') es un evento centinela ('never event') devastador y 100 % prevenible; ortopedia encabeza históricamente las estadísticas (~40–50 % de todos los casos) por la simetría de extremidades, dedos y niveles vertebrales.",
                            "El Protocolo Universal (Joint Commission / campaña 'Sign Your Site' de la AAOS) establece tres barreras obligatorias redundantes: 1) VERIFICACIÓN PREOPERATORIA de identidad, consentimiento informado, historia clínica e estudios de imagen concordantes ANTES de sedar al paciente (cualquier discrepancia DETIENE el ingreso a quirófano hasta resolverse con certeza absoluta); 2) MARCAJE DEL SITIO QUIRÚRGICO con marcador indeleble ('SÍ' o iniciales del cirujano —NUNCA marcar con una 'X' que puede malinterpretarse como 'no operar'—) realizado por el cirujano participante CON EL PACIENTE DESPIERTO Y PARTICIPANDO, visible tras la antisepsia y colocación de campos; y 3) PAUSA QUIRÚRGICA ('Time-Out') inmediatamente antes de la incisión con TODO el equipo detenido y en silencio.",
                            "La Lista de Verificación de Seguridad Quirúrgica de la OMS (estudio seminal de Haynes en NEJM demostró reducción de mortalidad de 1.5 % a 0.8 % y complicaciones de 11 % a 7 %) consta de tres momentos formales: Entrada (antes de inducción anestésica), Pausa Quirúrgica (antes de incidir piel: paciente, lado, procedimiento, antibiótico profiláctico administrado, implantes verificados e imágenes visibles) y Salida (antes de que el paciente salga de sala: conteo exacto de gasas, compresas, agujas e instrumental, etiquetado de muestras de patología/cultivo y plan crítico posoperatorio).",
                            "Reglas especiales de lateralidad en ortopedia: en cirugía de MANO marcar específicamente el dedo y la cara exacta; en cirugía de COLUMNA marcar el nivel aproximado preoperatoriamente y realizar SIEMPRE verificación radiográfica/fluoroscópica intraoperatoria contando desde un punto fijo anatómico (sacro o C2); y en BLOQUEOS REGIONALES realizar una mini-pausa dedicada de lateralidad justo antes de insertar la aguja.",
                            "La seguridad psicológica en quirófano ('speaking up') exige que cualquier miembro del equipo —interno, enfermera circulante o anestesiólogo— tenga autoridad plena para detener la cirugía ('stop the line') ante cualquier duda de lateralidad, alergia o esterilidad sin temor a represalias.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-seguridad.png",
                            "Pilares de seguridad en el quirófano ortopédico: Protocolo Universal contra error de lateralidad, paquete preventivo de infecciones y estratificación tromboembólica.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "2. Tromboprofilaxis basada en riesgo en cirugía ortopédica (ICM-VTE y AAOS)",
                        "rotulos": ["Estratificación de riesgo", "AAS dosis baja en ATC/ATR", "Trauma y fractura de cadera"],
                        "puntos": [
                            "El tromboembolismo venoso (TVP y TEP) es una causa mayor de morbimortalidad prevenible tras cirugía ortopédica mayor por la concurrencia de la tríada de Virchow (estasis venosa por inmovilización/torniquete, lesión endotelial por manipulación vascular/fresado e hipercoagulabilidad por trauma quirúrgico). El equilibrio clínico clave es prevenir el TEP sin provocar sangrado articular/hematoma que dispare la infección periprotésica.",
                            "El Consenso Internacional sobre Tromboembolismo Venoso en Ortopedia (ICM-VTE 2022) y el gran ensayo clínico aleatorizado CRISTAL/EPCAT II consolidaron la tromboprofilaxis ESTRATIFICADA POR RIESGO en artroplastia primaria: en pacientes de RIESGO ESTÁNDAR (sin antecedente personal de TVP/TEP, trombofilia conocida ni cáncer activo) sometidos a protocolos ERAS con movilización día 0, el ÁCIDO ACETILSALICÍLICO (AAS) a dosis bajas (81–100 mg cada 12 o 24 horas durante 2–4 semanas, o tras 5 días de rivaroxabán) combinado con compresión neumática intermitente ofrece excelente protección con menor riesgo de sangrado y herida que anticoagulantes potentes.",
                            "En pacientes de ALTO RIESGO tromboembólico (antecedente personal de TVP/TEP, trombofilia hereditaria/adquirida, cáncer activo, obesidad mórbida, inmovilidad prolongada o cirugía bilateral simultánea) y en FRACTURAS DE CADERA, PELVIS Y ACETÁBULO, el estándar farmacológico son las heparinas de bajo peso molecular (HBPM, ej. enoxaparina 40 mg SC c/24 h) o los anticoagulantes orales directos (DOACs: rivaroxabán 10 mg o apixabán 2.5 mg c/12 h en artroplastia electiva) durante 28–35 días en cadera/pelvis y 10–14 días en rodilla.",
                            "En cirugía ambulatoria menor de extremidad superior, artroscopía simple de rodilla o cirugía de antepié en pacientes sanos con movilización inmediata sin factores de riesgo, la profilaxis farmacológica rutinaria NO está indicada (el riesgo de sangrado supera al beneficio; basta movilización precoz).",
                            "Las medidas mecánicas (compresión neumática intermitente desde el perioperatorio y deambulación temprana el día cero) tienen cero riesgo hemorrágico y son obligatorias especialmente cuando el sangrado activo o trauma craneal contraindican temporalmente los anticoagulantes.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-seguridad-paciente.svg",
                            "Protocolo Universal de seguridad quirúrgica, algoritmo de tromboprofilaxis estratificada y bundle antiinfección.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "3. Paquete preventivo ('bundle') basado en evidencia contra la infección del sitio quirúrgico (ISQ)",
                        "rotulos": ["Cefazolina <60 min (2–3 g)", "Clorhexidina alcohólica", "Rasurado y tráfico en sala"],
                        "puntos": [
                            "La prevención de la infección del sitio quirúrgico (ISQ) y de la infección periprotésica no depende de un solo gesto mágico sino de la aplicación simultánea y disciplinada de un paquete ('bundle') respaldado por la OMS, los CDC y el Consenso Internacional de Infecciones Musculoesqueléticas (ICM):",
                            "1) PROFILAXIS ANTIBIÓTICA OPORTUNA Y DOSIFICADA POR PESO: cefazolina IV (primera generación, cobertura óptima contra S. aureus sensible y estreptococos) a dosis de 2 g IV (o 3 g IV en pacientes >=120 kg) administrada DENTRO de los 60 minutos previos a la incisión (idealmente 30–60 min antes, y SIEMPRE completada antes de inflar el torniquete). Redosificar cefazolina cada 4 horas de cirugía o ante sangrado >1,500 mL. En alergia anafiláctica real a betalactámicos o colonización probada por SARM: vancomicina 15 mg/kg IV iniciada 60–120 min antes (infusión lenta para evitar síndrome del hombre rojo). ¡OJO!: >85 % de las 'alergias a penicilina' reportadas en historia clínica NO son alergias graves mediadas por IgE y toleran cefazolina con seguridad (la cadena lateral R1 de cefazolina no cruza con penicilinas); sustituir innecesariamente cefazolina por vancomicina/clindamicina AUMENTA el riesgo de infección.",
                            "2) DURACIÓN DE PROFILAXIS POSOPERATORIA: las guías CDC y OMS recomiendan NO prolongar antibióticos profilácticos tras el cierre de la herida en cirugías limpias (dosis única preoperatoria o máximo <=24 horas según protocolo institucional); mantener antibióticos 3–5 días 'por seguridad' NO reduce infecciones y provoca colitis por Clostridioides difficile y resistencia bacteriana.",
                            "3) ANTISEPSIA Y PREPARACIÓN CUTÁNEA: preparación cutánea con solución de CLORHEXIDINA ALCOHÓLICA al 2 % (o yodopovidona alcohólica) respetando el tiempo completo de secado (evitando quemaduras eléctricas por alcohol acumulado); eliminación del vello SOLO si interfiere con la incisión y ÚNICAMENTE con recortadora eléctrica ('clipper') fuera de quirófano —JAMÁS con rastrillo/navaja porque las microabrasiones duplican las infecciones.",
                            "4) CONTROL AMBIENTAL Y DISCIPLINA DE QUIRÓFANO: normotermia >=36.0 °C, glucemia <180 mg/dL, doble guante con cambio de guantes externos antes de manipular implantes definitivos, reducción estricta del tráfico y apertura de puertas en sala (cada apertura altera la presión positiva y eleva partículas bacterianas en el aire) y lavado del campo con solución diluida de yodopovidona estéril (0.35 %) antes del cierre en artroplastias.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-seguridad.png",
                            "Barreras redundantes del paquete preventivo contra infección del sitio quirúrgico y verificación de implantes.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "4. Seguridad con torniquetes, radiación fluoroscópica, electrocauterio y cemento óseo",
                        "rotulos": ["Torniquete seguro", "Principio ALARA", "Seguridad con implantes"],
                        "puntos": [
                            "Seguridad con torniquete neumático: usar manguito ancho contorneado con acolchado suave sin arrugas ni acumulación de solución alcohólica debajo (riesgo de quemadura química), ajustar presión según presión de oclusión de extremidad (típicamente PAS + 50–100 mmHg en miembro superior y PAS + 100–150 mmHg en inferior, evitando presiones arbitrarias excesivas) y limitar el tiempo de isquemia continua a <=90–120 minutos (desinflar al menos 15–20 min si requiere reinflado para prevenir parálisis nerviosa por compresión).",
                            "Protección radiológica en fluoroscopía (principio ALARA: tan baja como sea razonablemente alcanzable): maximizar distancia al tubo, minimizar tiempo con fluoroscopía pulsada y colimación, colocar el tubo de rayos X DEBAJO de la mesa quirúrgica y el intensificador ARRIBA (reduce drásticamente la radiación dispersa hacia los ojos y tiroides del cirujano), usar delantal plomado + collarín tiroideo + gafas plomadas y jamás colocar las manos directamente dentro del haz primario.",
                            "Seguridad del cemento óseo (PMMA): el síndrome de implantación de cemento óseo (BCIS: hipoxia súbita, hipotensión y posible paro cardíaco al presurizar cemento en el canal femoral, especialmente en ancianos con fractura de cadera y baja reserva cardiopulmonar) exige aviso verbal explícito al anestesiólogo ANTES de mezclar y cementar ('cement time-out'), lavado pulsátil exhaustivo del canal para remover grasa/médula, ventilación distal con catéter de succión y optimización de volumen y FiO2.",
                            "Seguridad de implantes y trazabilidad: verificar verbalmente y por escrito la compatibilidad de tamaño, lado y caducidad de cada componente protésico (ej. cabeza femoral de 36 mm con inserto de 36 mm y cuello cónico 12/14 compatible) durante la apertura antes de implantar, registrando los lotes y códigos UDI en el expediente.",
                            "Seguridad del conteo quirúrgico: toda discrepancia en el conteo de gasas, compresas o agujas al cierre obliga a búsqueda meticulosa y radiografía intraoperatoria antes de despertar al paciente.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-seguridad-paciente.svg",
                            "Controles de seguridad física en quirófano: torniquete, fluoroscopía ALARA, cement time-out y trazabilidad de implantes.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "5. Auditoría de infecciones, vigilancia epidemiológica y análisis de causa raíz (RCA)",
                        "rotulos": ["Definición ISQ (CDC)", "Vigilancia a 90 días", "Modelo queso suizo / RCA"],
                        "puntos": [
                            "Una auditoría real de infecciones exige criterios estandarizados (CDC/NHSN): las infecciones del sitio quirúrgico se dividen en superficial (piel y subcutáneo, vigilada a 30 días), profunda (fascia y músculo) y de órgano/espacio (articulación o implante), con ventana de vigilancia obligatoria de 90 DÍAS para procedimientos con implantes ortopédicos (artroplastias, placas, clavos y fusión espinal).",
                            "En el modelo del 'queso suizo' de James Reason, los eventos adversos catastróficos rara vez se deben a una sola persona 'descuidada', sino a la alineación de múltiples fallas latentes del sistema (sobrecarga laboral, falta de estandarización, mala comunicación en relevos y ausencia de listas de verificación).",
                            "Cuando ocurre un evento centinela o un brote de infecciones en un servicio, la herramienta profesional es el Análisis de Causa Raíz (RCA, Root Cause Analysis) bajo cultura justa (no punitiva ante errores humanos involuntarios, pero estricta en responsabilidad ante violaciones temerarias), buscando rediseñar procesos a prueba de errores ('forcing functions') en lugar de culpar únicamente al residente más joven.",
                            "La entrega de guardia estructurada (técnica I-PASS o SBAR: Situación, Antecedentes, Evaluación y Recomendación) reduce significativamente los errores médicos prevenibles durante los cambios de turno en piso y urgencias.",
                            "Reportar y auditar periódicamente indicadores clave en sesiones de morbimortalidad constructivas (tasas de ISQ por procedimiento, adherencia a profilaxis antibiótica <60 min, reingresos a 30 días y complicaciones de implantes) eleva objetivamente la calidad del hospital.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-seguridad.png",
                            "Cultura de seguridad sistémica, auditoría de tasas de infección y mejora continua en el servicio de ortopedia.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "6. Conciliación de medicamentos y manejo perioperatorio de anticoagulantes",
                        "rotulos": ["DOACs y warfarina", "Antiagregantes y stents", "FAME biológicos"],
                        "puntos": [
                            "La conciliación medicamentosa preoperatoria evita hemorragias masivas e infecciones evitables: en cirugía electiva ortopédica de alto riesgo hemorrágico, los anticoagulantes orales directos (rivaroxabán, apixabán, dabigatrán) se suspenden habitualmente 48 horas antes (72–96 h para dabigatrán si depuración renal reducida), y la warfarina 5 días antes buscando INR <1.5 (sin terapia puente con heparina de rutina salvo alto riesgo trombótico como válvula mecánica mitral o evento reciente, según ensayo BRIDGE).",
                            "En fractura de cadera urgente en paciente bajo DOACs, las guías modernas recomiendan operar idealmente dentro de las 24–48 horas una vez pasada la ventana de seguridad o con niveles bajos, evitando esperas injustificadas de 5–7 días que disparan la mortalidad geriátrica.",
                            "Con antiagregantes plaquetarios: la aspirina en prevención secundaria generalmente se CONTINÚA en artroplastias y trauma; el clopidogrel se suspende 5–7 días en cirugía electiva, pero si el paciente tiene un stent coronario liberador de fármacos reciente (<3–6 meses) NUNCA suspender doble antiagregación sin coordinación directa con cardiología por riesgo mortal de trombosis del stent.",
                            "Con fármacos antirreumáticos en pacientes con artritis reumatoide (guías ACR/AAHKS): continuar los FAME sintéticos convencionales (metotrexato, leflunomida, hidroxicloroquina, sulfasalazina) durante el perioperatorio de artroplastia porque no aumentan infección y evitan brotes; en cambio, SUSPENDER los agentes BIOLÓGICOS (anti-TNF, rituximab, etc.) un ciclo completo de dosificación antes de la cirugía y reiniciarlos tras cicatrización de la herida (~14 días).",
                            "La doble verificación de dosis en prescripciones de alto riesgo (anticoagulantes, insulina, vancomicina y opioides) en el expediente electrónico previene la mayoría de los errores de medicación hospitalaria.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-seguridad-paciente.svg",
                            "Guía práctica perioperatoria para anticoagulantes, antiagregantes, FAME biológicos y prevención de errores sistémicos.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Área de seguridad", "Estándar obligatorio", "Momento / umbral", "Error frecuente"],
                    "filas": [
                        ["Lateralidad", "Protocolo Universal + Lista OMS", "Paciente despierto + Time-Out", "Marcar con 'X' o ignorar discrepancia"],
                        ["Profilaxis ATB", "Cefazolina 2 g IV (3 g si >=120 kg)", "<60 min preincisión; redosis 4 h", "Dar vancomicina por alergia no real o >24 h"],
                        ["Tromboprofilaxis", "Estratificada (riesgo estándar vs alto)", "AAS baja dosis vs HBPM/DOAC", "Mismo esquema potente sin evaluar riesgo"],
                        ["FAME en AR", "Guía ACR/AAHKS", "Seguir metotrexato; parar biológicos", "Suspender metotrexato o seguir anti-TNF"],
                    ],
                },
                "banderas_rojas": [
                    "Discrepancia entre consentimiento, expediente, estudio de imagen y lo que refiere el paciente sobre el lado a operar: DETENER de inmediato la cirugía hasta resolverlo con certeza absoluta.",
                    "Rasurar el sitio quirúrgico con rastrillo/navaja la noche previa o en sala: provoca microheridas colonizadas que duplican la tasa de infección del sitio quirúrgico.",
                    "Prolongar antibióticos profilácticos durante 5 días en una cirugía limpia 'por si acaso': no previene infección periprotésica y promueve C. difficile y bacterias multirresistentes.",
                    "Suspender unilateralmente doble antiagregación en un paciente con stent coronario reciente (<3–6 meses) sin autorización de cardiología: riesgo alto de trombosis aguda mortal del stent.",
                ],
                "perlas": [
                    "Marca siempre el sitio quirúrgico con tus iniciales o 'SÍ' CON el paciente despierto (nunca una 'X') y detén toda la sala durante el Time-Out.",
                    "Cefazolina 2 g IV (3 g si >=120 kg) dentro de los 60 minutos previos a la incisión; redosificar a las 4 horas o si sangrado >1.5 L.",
                    "En cirugía con fluoroscopía, coloca el tubo de rayos X DEBAJO de la mesa y el intensificador ARRIBA para reducir al mínimo la radiación dispersa a ojos y tiroides.",
                    "Antes de cementar un vástago femoral en un anciano con fractura de cadera, realiza un 'cement time-out' con anestesiología y lava/ventila el canal para prevenir BCIS.",
                    "En artritis reumatoide antes de artroplastia: CONTINÚA metotrexato y SUSPENDE biológicos un ciclo antes hasta cicatrizar la herida (guías ACR/AAHKS).",
                ],
            },
            "guion": {
                "entrada": "La excelencia quirúrgica no se mide solo por lo bonita que queda una radiografía, sino por lo seguro que es el sistema que rodea a tu paciente desde que entra a admisión hasta que vuelve a su casa. Hoy vamos a repasar las barreras que salvan vidas y reputaciones en ortopedia: cero errores de lateralidad, tromboprofilaxis inteligente, el paquete completo contra infecciones y la seguridad física en quirófano.",
                "puentes": [
                    "Comenzamos por el evento centinela que más golpea a nuestra especialidad: cómo el Protocolo Universal y la Lista OMS blindan contra el error de lateralidad.",
                    "Pasemos ahora a la tromboprofilaxis estratificada por riesgo: cuándo basta aspirina a dosis bajas en protocolos ERAS y cuándo se exigen anticoagulantes formales.",
                    "Entremos al paquete basado en evidencia contra la infección del sitio quirúrgico: dosis exacta de cefazolina por peso, manejo de falsas alergias a penicilina y disciplina en quirófano.",
                    "Revisemos la seguridad física diaria del equipo y del paciente: tiempos de torniquete, principio ALARA en fluoroscopía y el cement time-out.",
                    "Veamos cómo se auditan las infecciones a noventa días y cómo un análisis de causa raíz mejora el hospital en lugar de buscar culpables.",
                    "Cerramos con el manejo perioperatorio práctico de anticoagulantes, antiagregantes y fármacos biológicos de artritis reumatoide.",
                ],
                "cierre": "Recuerda que la seguridad del paciente es trabajo en equipo: marca siempre con el paciente despierto, respeta el Time-Out sin prisas, da cefazolina a tiempo y por peso, estratifica el riesgo trombótico y atrévete a detener la sala ante cualquier discrepancia. Resuelve ahora el caso clínico.",
            },
            "guias": [
                {"t": "WHO Global Guidelines for the Prevention of Surgical Site Infection & Safe Surgery Checklist", "u": "https://www.who.int/publications/i/item/9789241550475"},
                {"t": "ICM-VTE — Recommendations from the ICM-VTE: General & Hip/Knee Arthroplasty (JBJS Am 2022)", "u": "https://pubmed.ncbi.nlm.nih.gov/35315607/"},
                {"t": "CDC Guideline for the Prevention of Surgical Site Infection (Berríos-Torres et al., JAMA Surg 2017)", "u": "https://pubmed.ncbi.nlm.nih.gov/28467526/"},
                {"t": "Goodman et al. — 2022 ACR/AAHKS Guideline for Perioperative Management of Antirheumatic Medication in Arthroplasty", "u": "https://pubmed.ncbi.nlm.nih.gov/35718999/"},
            ],
            "tarjetas": [
                card("¿Cuáles son los tres pasos del Protocolo Universal para prevenir la cirugía en sitio equivocado?", "1) Verificación preoperatoria de documentos/imágenes; 2) Marcaje indeleble del sitio CON el paciente despierto (iniciales/'SÍ', nunca 'X'); 3) Pausa quirúrgica ('Time-Out') antes de incidir."),
                card("¿Cuál es la dosis y momento óptimo de cefazolina profiláctica en cirugía ortopédica limpia?", "2 g IV (3 g si peso >=120 kg) dentro de los 60 minutos previos a la incisión (y antes de inflar torniquete); redosificar cada 4 horas o si sangrado >1.5 L."),
                card("¿Qué recomiendan las guías CDC/OMS sobre continuar antibióticos profilácticos después de cerrar la herida en cirugía limpia?", "NO prolongarlos tras el cierre (o máximo <=24 h según protocolo); extenderlos 3–5 días no baja la ISQ y aumenta C. difficile y resistencia."),
                card("¿Por qué el reporte de 'alergia a penicilina' no grave NO debe hacerte cambiar automáticamente cefazolina por vancomicina?", "Porque >85 % no son alergias anafilácticas reales y la cadena lateral de cefazolina no cruza con penicilinas; sustituir innecesariamente cefazolina eleva el riesgo de infección."),
                card("¿Cuál es el antiséptico cutáneo de primera elección y cómo debe manejarse el vello en el sitio quirúrgico?", "Clorhexidina alcohólica al 2 % (dejándola secar); retirar vello solo si estorba usando recortadora eléctrica ('clipper'), NUNCA rastrillo/navaja."),
                card("¿Cuándo es adecuada la aspirina (AAS) a dosis bajas para tromboprofilaxis en artroplastia primaria según ICM-VTE?", "En pacientes de riesgo tromboembólico estándar (sin TVP/TEP previa, cáncer activo ni trombofilia) bajo movilización precoz y compresión mecánica."),
                card("¿Qué profilaxis tromboembólica y duración se recomiendan tras fractura de cadera o pelvis/acetábulo?", "Compresión mecánica + profilaxis farmacológica (HBPM o anticoagulante indicado) extendida durante 28 a 35 días."),
                card("¿Cuál es el tiempo máximo recomendado de isquemia continua con torniquete neumático?", "90 a 120 minutos continuos (desinflando al menos 15–20 min si se requiere continuar, usando presión ajustada a la PAS)."),
                card("¿Cómo debe orientarse el arco en C de fluoroscopía para reducir la radiación dispersa al cirujano (principio ALARA)?", "Tubo de rayos X DEBAJO de la mesa quirúrgica e intensificador de imagen ARRIBA, usando modo pulsado, colimación y protección plomada."),
                card("¿Qué es el 'cement time-out' y qué complicación previene en cirugía de cadera geriátrica?", "Pausa de aviso al anestesiólogo antes de mezclar/presurizar cemento femoral (sumado a lavado y ventilación del canal) para prevenir el síndrome de implantación de cemento óseo (BCIS)."),
                card("¿Cuál es la ventana estándar de vigilancia epidemiológica de infección del sitio quirúrgico (CDC/NHSN) en cirugías con implantes ortopédicos?", "90 días para infecciones profundas o de órgano/espacio (30 días para superficiales)."),
                card("Según guías ACR/AAHKS 2022, ¿qué se hace con el metotrexato vs los fármacos biológicos (anti-TNF) antes de una artroplastia en artritis reumatoide?", "CONTINUAR metotrexato (y otros FAME sintéticos convencionales); SUSPENDER los agentes biológicos un ciclo de dosificación antes y reiniciar al cicatrizar (~14 días)."),
            ],
            "preguntas": [
                preg("Justo antes de pasar a un paciente de 45 años a quirófano para artroscopía de rodilla, notas que el consentimiento firmado dice 'rodilla derecha', la resonancia muestra rotura meniscal 'izquierda' y el paciente afirma que su dolor es en la izquierda. ¿Cuál es la acción obligatoria?", ["Detener el ingreso a quirófano antes de sedar al paciente, resolver la discrepancia con el cirujano tratante, corregir y volver a firmar el consentimiento y marcar la rodilla correcta con el paciente despierto", "Pasarlo a anestesia y confirmar ya dormido abriendo primero la izquierda", "Marcar una 'X' grande sobre la rodilla derecha", "Operar ambas rodillas para no equivocarse"], 0, "Toda discrepancia de lateralidad detiene el proceso ANTES de sedar al paciente hasta lograr concordancia 100 % verificada."),
                preg("Un hombre de 128 kg será sometido a una artroplastia total de rodilla primaria sin antecedentes de alergias ni colonización por SARM. ¿Cuál es la dosis y momento óptimos de su profilaxis antibiótica?", ["Cefazolina 3 g IV administrada dentro de los 60 minutos previos a la incisión (y antes de inflar el torniquete), redosificando a las 4 horas", "Cefazolina 1 g IV administrada 30 minutos después de cerrar la piel", "Vancomicina 500 mg IV sola", "Cefazolina 2 g IV continuada durante 7 días"], 0, "En pacientes >=120 kg la dosis profiláctica obligatoria de cefazolina sube de 2 g a 3 g IV dentro de los 60 min previos a incidir."),
                preg("Una mujer de 62 años con artritis reumatoide bien controlada con metotrexato semanal y adalimumab (anti-TNF) cada 2 semanas está programada para prótesis total de cadera electiva. Según las guías ACR/AAHKS 2022, ¿cómo debes ajustar estos medicamentos?", ["Continuar el metotrexato sin interrupción y programar la cirugía al final del intervalo del adalimumab (suspendiéndolo hasta cicatrización de la herida ~14 días)", "Suspender el metotrexato 3 meses antes y mantener el adalimumab el día de la cirugía", "Suspender ambos 6 meses antes", "Duplicar la dosis de adalimumab la semana previa"], 0, "El metotrexato no incrementa las infecciones periprotésicas y evita brotes incapacitantes; los biológicos sí se suspenden un ciclo completo."),
                preg("Durante un enclavado de fémur con arco en C en quirófano, ¿qué configuración del fluoroscopio minimiza la exposición de tus ojos y tiroides a la radiación dispersa?", ["Colocar el tubo emisor de rayos X DEBAJO de la mesa y el intensificador ARRIBA, usar modo pulsado, colimar y portar delantal, collarín tiroideo y gafas plomadas", "Colocar el tubo de rayos X arriba pegado a tu cara", "Usar fluoroscopía continua sin colimar sosteniendo el fémur con la mano dentro del haz", "Retirar el collarín tiroideo para mayor comodidad"], 0, "La radiación dispersa máxima proviene del lado del tubo emisor; ponerlo bajo la mesa protege cabeza, ojos y tiroides."),
                preg("Un hombre de 64 años sano (sin antecedentes de TVP/TEP, sin cáncer ni trombofilia, IMC 27) es operado de ATR primaria bajo protocolo ERAS y camina el día cero. Según el consenso ICM-VTE 2022, ¿qué opción tromboembólica ofrece eficacia excelente con menor riesgo de sangrado y hematoma de herida?", ["Compresión neumática intermitente + ácido acetilsalicílico (AAS) a dosis bajas (81–100 mg)", "Heparina no fraccionada en infusión terapéutica plena", "Colocación de filtro profiláctico de vena cava inferior", "Ninguna movilización durante 14 días"], 0, "En pacientes de riesgo estándar con movilización temprana, la aspirina a dosis bajas logra protección comparable con menor sangrado de herida."),
                preg("¿Qué práctica de preparación preoperatoria de la piel está estrictamente CONTRAINDICADA porque duplica el riesgo de infección del sitio quirúrgico?", ["Rasurar el sitio quirúrgico con rastrillo/navaja manual", "Usar recortadora eléctrica ('clipper') solo si el vello interfiere", "Aplicar clorhexidina alcohólica al 2 % y esperar su secado", "Mantener normotermia >36 °C"], 0, "Las navajas producen microabrasiones que se colonizan rápidamente por bacterias cutáneas y multiplican las infecciones."),
                preg("¿Cuál es la ventana estándar de vigilancia epidemiológica (CDC/NHSN) para detectar y auditar infecciones profundas o periprotésicas tras colocar un implante ortopédico?", ["90 días posoperatorios", "7 días posoperatorios", "14 días posoperatorios", "Solo durante la estancia hospitalaria"], 0, "Para cirugías con implantes ortopédicos, la vigilancia obligatoria de ISQ profunda y de órgano/espacio es de 90 días."),
                preg("Tras un evento centinela donde casi se opera el dedo equivocado de un paciente en tu hospital, ¿cuál es el enfoque más efectivo según la ciencia moderna de seguridad del paciente?", ["Realizar un Análisis de Causa Raíz (RCA) identificando fallas latentes del sistema y reforzar barreras redundantes (marcaje digital específico y Time-Out estricto)", "Ocultar el incidente para evitar mala reputación", "Culpar y sancionar únicamente al médico interno sin cambiar el proceso", "Eliminar las listas de verificación porque quitan tiempo"], 0, "El modelo del queso suizo y el RCA corrigen las brechas del sistema para que el error no vuelva a ocurrir."),
            ],
            "caso": {
                "titulo": "Detener una cadena de errores antes de una hemiartroplastia de cadera",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Vas a operar una hemiartroplastia bipolar cementada de cadera IZQUIERDA en una mujer de 83 años con fractura de cuello femoral (peso 62 kg, antecedente de 'salpullido leve en la infancia con amoxicilina' sin anafilaxia ni urticaria severa). Al llegar al transfer notas que no tiene marca en la piel y la programación del pizarrón dice 'cadera derecha'. ¿Qué secuencia segura ejecutas antes de permitir la anestesia?",
                        "opciones": [
                            {"t": "Detener el paso a sala, verificar identidad, expediente, consentimiento y radiografías junto a la paciente despierta, corregir el pizarrón y marcar la cadera IZQUIERDA con tus iniciales en marcador indeleble", "ok": True, "ir": "n2", "fb": "Acción salvadora del Protocolo Universal: detectaste y frenaste la alineación de fallas antes de la sedación."},
                            {"t": "Ingresarla a sala para no retrasar el quirófano y revisar las radiografías mientras ya la duermen", "ok": False, "ir": "n1", "fb": "Error crítico: la prisa y llevar una discrepancia sin resolver a la sala son la causa #1 de cirugía en sitio equivocado."},
                            {"t": "Poner una 'X' grande en la cadera derecha para recordar que esa no se opera", "ok": False, "ir": "n1", "fb": "Prohibido por el Protocolo Universal: marcar el lado sano con una 'X' genera confusión frecuente y causa cirugías en lado equivocado."},
                        ],
                    },
                    "n2": {
                        "texto": "Ya en sala, durante el Time-Out confirmas lateralidad izquierda, profilaxis con cefazolina 2 g IV administrada hace 35 min (alergia no IgE leve descartada) y normotermia 36.6 °C. Llega el momento de cementar el vástago femoral en esta paciente de 83 años con reserva cardiopulmonar limitada. ¿Qué protocolo ejecutas justo antes de introducir el cemento?",
                        "opciones": [
                            {"t": "Hacer un 'cement time-out' avisando a anestesiología para optimizar FiO2 y volumen, lavar exhaustivamente el canal con lavado pulsátil y secar/ventilar el canal distal antes de introducir el cemento sin presurización extrema", "ok": True, "ir": "fin", "fb": "Prevención impecable del síndrome de implantación de cemento óseo (BCIS): protege a la paciente anciana contra colapso hemodinámico intraoperatorio."},
                            {"t": "Inyectar el cemento rápidamente bajo máxima presión sin avisar a anestesiología para terminar 3 minutos antes", "ok": False, "ir": "n2", "fb": "Alto riesgo de BCIS mortal (embolización de grasa/médula y colapso cardiovascular agudo)."},
                            {"t": "Indicar 7 días de vancomicina + meropenem posoperatorios 'para asegurar que no se infecte'", "ok": False, "ir": "n2", "fb": "Error antibiótico: prolongar profilaxis de amplio espectro tras una cirugía limpia no reduce ISQ y eleva nefrotoxicidad y C. difficile."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "La cirugía transcurre sin incidentes hemodinámicos ni de seguridad. La paciente inicia marcha asistida al día siguiente con profilaxis de enoxaparina por 35 días y completa 90 días de vigilancia sin infección ni complicaciones.",
                    },
                },
            },
        },
        # =====================================================================
        # TEMA 5: Bioética clínica y comunicación
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-ges-bioetica-comunicacion",
            "titulo": "Bioética clínica y comunicación",
            "anio": "R3",
            "bloque": 7,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Toma de decisiones compartida en cirugía electiva y manejo ético con la industria de implantes",
            "minutos": 19,
            "preguntaInicial": "Un paciente de 63 años con gonartrosis moderada acude pidiendo 'la prótesis nueva impresa con robot que vio en televisión'; paralelamente, un representante comercial te invita a un congreso con gastos pagados si pruebas 10 sistemas de su nueva marca sin datos de registro a 10 años: ¿cómo aplicas la toma de decisiones compartida con tu paciente y qué principios éticos regulan tu relación con la industria de implantes?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "El conocimiento técnico sin brújula ética puede causar tanto daño como la ignorancia quirúrgica. En el tercer año de residencia ya lideras conversaciones complejas con pacientes y familias, recabas consentimientos informados reales, enfrentas complicaciones inevitables y comienzas a recibir invitaciones de la industria de implantes ortopédicos. Dominar los principios de la bioética clínica, la toma de decisiones compartida en cirugía electiva, la comunicación honesta ante eventos adversos y la gestión transparente de conflictos de interés define la estatura profesional del cirujano ortopedista.",
                "secciones": [
                    {
                        "h": "1. Los cuatro principios de la bioética aplicados a la cirugía ortopédica",
                        "rotulos": ["Principialismo (Beauchamp)", "Autonomía vs paternalismo", "Justicia distributiva"],
                        "puntos": [
                            "La bioética clínica contemporánea (Beauchamp y Childress) descansa en cuatro principios cardinales que deben equilibrarse en cada decisión quirúrgica: 1) AUTONOMÍA (respeto al derecho del paciente informado y competente para decidir sobre su propio cuerpo y elegir o rechazar tratamientos); 2) BENEFICENCIA (actuar siempre buscando el máximo bienestar clínico del paciente); 3) NO MALEFICENCIA ('primum non nocere': evitar daño innecesario, cirugías fútiles o riesgos desproporcionados); y 4) JUSTICIA (distribución equitativa de recursos limitados, tiempo de quirófano e implantes sin discriminación).",
                            "En cirugía ortopédica electiva (artrosis, hernia discal sin déficit, hallux valgus, desgarro crónico degenerativo de manguito), la decisión raramente es de vida o muerte: es una cirugía de CALIDAD DE VIDA ('preference-sensitive care'). Por ello, el modelo paternalista tradicional ('yo soy el doctor, fírmeme aquí que lo opero el lunes') resulta ética y clínicamente obsoleto frente a la autonomía informada.",
                            "El consentimiento informado (regulado en México por la NOM-004-SSA3-2012 y la Ley General de Salud) NO es un trámite administrativo ni una hoja firmada a la carrera en la camilla antes de entrar a quirófano: es un PROCESO comunicativo continuo y documentado que exige cuatro elementos esenciales: capacidad de decisión del paciente, divulgación comprensible (diagnóstico, procedimiento propuesto, riesgos frecuentes y graves, beneficios reales y alternativas —incluyendo SIEMPRE la opción de NO operar—), comprensión verificada y voluntariedad libre de coacción.",
                            "La justicia distributiva cobra enorme relevancia en hospitales públicos y sistemas de salud con presupuestos finitos: utilizar un implante tres veces más costoso que no ha demostrado ventaja clínica o de supervivencia sobre un implante probado con 15 años en registros nacionales priva a otros pacientes de recursos esenciales.",
                            "Cuando un paciente adulto competente rechaza una cirugía recomendada (o una transfusión sanguínea por convicciones religiosas como Testigos de Jehová), el principio de autonomía prevalece tras confirmar comprensión plena de las consecuencias y explorar alternativas compatibles (como protocolos de manejo sin sangre con hierro IV, eritropoyetina, TXA y cell saver), documentando todo respetuosamente en el expediente.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-bioetica-comunicacion.svg",
                            "Marco bioético en ortopedia: cuatro principios, toma de decisiones compartida, comunicación del error e independencia ante la industria.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "2. Toma de decisiones compartida (Shared Decision-Making) en cirugía electiva",
                        "rotulos": ["Modelo de 3 charlas", "Alinear expectativas", "Ayudas visuales"],
                        "puntos": [
                            "La toma de decisiones compartida (SDM) es un proceso colaborativo en el que el cirujano aporta la mejor evidencia científica (probabilidades de éxito, tiempos de recuperación, tasas de complicación) y el paciente aporta sus valores, temores, demandas laborales y metas personales para construir juntos la mejor decisión.",
                            "El modelo práctico de las 'Tres Charlas' (Elwyn): 1) Charla de equipo (explicar claramente que existen varias opciones legítimas y que decidiremos juntos); 2) Charla de opciones (comparar de forma equilibrada tratamiento conservador vs quirúrgico usando cifras comprensibles en frecuencias naturales —'de cada 100 pacientes, 85 mejoran notablemente y 1–2 pueden presentar infección'— en vez de jerga estadística); y 3) Charla de decisión (explorar qué valora más el paciente y confirmar su elección con la técnica de enseñanza inversa o 'teach-back': pedirle que explique con sus palabras qué entendió).",
                            "Alinear expectativas reales ANTES de operar es el mayor predictor de satisfacción posoperatoria: por ejemplo, en artroplastia total de rodilla, el 15–20 % de los pacientes reportan insatisfacción residual frecuentemente ligada a expectativas irreales (esperar arrodillarse sin molestias o correr a las 6 semanas). Explicar desde la consulta la duración real de la rehabilitación (3–6 meses de edema/adaptación, 1 año de resultado definitivo) previene decepciones y conflictos legales.",
                            "El uso de herramientas de apoyo a la decisión ('decision aids': folletos ilustrados, videos breves y resúmenes claros) ha demostrado en revisiones Cochrane mejorar el conocimiento del paciente, reducir el conflicto decisorio y disminuir las cirugías electivas innecesarias sin empeorar desenlaces.",
                            "Regla de oro comunicativa: jamás minimices una complicación grave ni prometas 'cero riesgos' o '100 % garantizado'; la medicina trabaja con probabilidades, no con garantías absolutas.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-seguridad.png",
                            "Integración entre comunicación clínica transparente, seguridad del paciente y toma de decisiones basada en evidencia.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "3. Manejo ético de la relación con la industria de implantes y conflictos de interés (COI)",
                        "rotulos": ["Conflicto de interés", "Transparencia y registros", "Regla de no reciprocidad"],
                        "puntos": [
                            "La cirugía ortopédica mantiene una estrecha colaboración histórica con la industria de dispositivos médicos: muchos avances (clavos bloqueados, superficies porosas, prótesis reversas) nacieron del trabajo conjunto entre cirujanos e ingenieros. Sin embargo, esa cercanía genera CONFLICTO DE INTERÉS (COI): una situación en la que el juicio profesional sobre el bienestar primario del paciente puede verse indebidamente influido por un interés secundario (económico, académico o personal).",
                            "La psicología conductual demuestra consistentemente que incluso regalos pequeños (comidas gratuitas, viajes a congresos, muestras o atenciones sociales) crean un sesgo inconsciente de reciprocidad que altera los patrones de prescripción y selección de implantes, aunque el médico esté convencido de ser 'inmune a la influencia'.",
                            "Estándares éticos internacionales (Código de Ética de la AAOS, AdvaMed Code y normativa de transparencia tipo Sunshine Act): 1) PROHIBIDO recibir obsequios personales, entretenimiento, viajes turísticos o pagos condicionados al volumen de uso de un implante ('kickbacks' o comisiones por caso, práctica gravemente ilegal y antiética); 2) Cualquier consultoría, diseño de patentes o docencia remunerada debe responder a trabajo real a valor justo de mercado y DECLARARSE públicamente en conferencias, artículos y frente al paciente cuando sea pertinente; y 3) El apoyo educativo a residentes debe canalizarse mediante becas institucionales transparentes administradas por la sede o sociedad médica, nunca directamente al bolsillo del médico.",
                            "Regla clínica frente a la innovación comercial ('curva de Gartner' en implantes): exigir datos independientes de registros nacionales (>=5–10 años de supervivencia) y evitar adoptar masivamente un implante más caro sin evidencia clínica superior solo porque es 'la última generación' (recordar lecciones históricas dolorosas como las prótesis metal-metal de gran diámetro o ciertos vástagos de cuello modular que tuvieron tasas masivas de falla).",
                            "El papel del técnico o representante comercial en quirófano está estrictamente limitado a asesoría logística y técnica sobre su instrumental/implantes bajo autoridad del cirujano: JAMÁS debe tocar al paciente, ingresar al campo estéril ni dictar decisiones clínicas intraoperatorias.",
                        ],
                        "figura": fig_svg(
                            "r3-ges-bioetica-comunicacion.svg",
                            "Principios de independencia profesional, declaración de conflictos de interés y límites del representante en quirófano.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "4. Comunicación honesta ante complicaciones y eventos adversos ('Disclosure') y protocolo SPIKES",
                        "rotulos": ["Protocolo SPIKES", "Divulgación honesta", "Segunda víctima"],
                        "puntos": [
                            "Incluso en las mejores manos ocurren complicaciones (infección periprotésica, lesión neurológica, pseudoartrosis) y ocasionalmente errores médicos. La forma en que el cirujano comunica una mala noticia o un evento adverso marca la diferencia entre una alianza terapéutica sólida y una demanda judicial impulsada por la sensación de abandono o engaño.",
                            "El protocolo SPIKES organiza en 6 pasos la entrega de malas noticias (ej. diagnóstico de sarcoma óseo, necesidad de amputación o lesión medular irreversible): S (Setting: lugar privado, sentado al nivel del paciente, sin prisas ni teléfono), P (Perception: preguntar primero qué sabe o sospecha el paciente), I (Invitation: explorar cuánto detalle desea recibir), K (Knowledge: dar la información con lenguaje llano en dosis pequeñas, precedida de un aviso empático), E (Emotions: validar el llanto, el silencio o el enojo sin defensividad) y S (Strategy/Summary: trazar los pasos concretos inmediatos y asegurar acompañamiento).",
                            "Ante un evento adverso o error médico ('open disclosure'): 1) Comunicar oportunamente con claridad y empatía los hechos conocidos (sin especular ni culpar a terceros); 2) Expresar pesar sincero por el daño sufrido por el paciente ('lamento profundamente lo que está pasando'); 3) Explicar exactamente el plan médico inmediato para corregirlo o mitigarlo; y 4) Documentar con objetividad clínica en el expediente y notificar al área de calidad/dirección médica. Múltiples programas hospitalarios demuestran que la divulgación honesta y el acompañamiento cercano REDUCEN las demandas legales.",
                            "No abandones jamás al paciente complicado: el reflejo humano de pasar visitas más cortas o evitar la mirada del paciente cuya prótesis se infectó destruye la confianza; el paciente complicado necesita que su cirujano esté MÁS presente que nunca.",
                            "Reconoce también el fenómeno de la 'segunda víctima': el desgaste emocional, culpa o ansiedad que sufre el residente o cirujano tras una complicación grave; buscar apoyo entre pares, mentores y espacios institucionales saludables es parte de una carrera quirúrgica sostenible.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-seguridad.png",
                            "Comunicación empática estructurada y transparencia clínica ante complicaciones y eventos adversos.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                    {
                        "h": "5. Confidencialidad, redes sociales médicas y protección de datos personales (LFPDPPP)",
                        "rotulos": ["Secreto profesional", "Redes sociales y WhatsApp", "Expediente clínico (NOM-004)"],
                        "puntos": [
                            "Un riesgo bioético y legal creciente entre médicos residentes es compartir fotografías clínicas, radiografías con el nombre/fecha visibles o videos quirúrgicos en grupos de mensajería (WhatsApp) o redes sociales personales sin consentimiento informado escrito específico del paciente y sin anonimización irreversible.",
                            "En México, la Ley Federal de Protección de Datos Personales (LFPDPPP), la Ley General de Salud y la NOM-004-SSA3-2012 clasifican los datos de salud como DATOS PERSONALES SENSIBLES de máxima protección: publicar una radiografía o fotografía identificable (incluidos tatuajes, rostro o metadatos DICOM) sin autorización explícita constituye una violación grave del secreto profesional y de la ley.",
                            "Para uso académico o científico legítimo (sesiones clínicas, tesis o publicaciones), toda imagen debe despojarse por completo de identificadores (nombre, expediente, fecha de nacimiento, institución si permite reidentificación) y, cuando exista cualquier posibilidad de reconocimiento facial o corporal, contar con consentimiento escrito específico para publicación.",
                            "La calidad del expediente clínico (notas legibles, fechadas, firmadas, objetivas, sin juicios despectivos ni comentarios defensivos sobre colegas, y reflejando fielmente el diálogo de consentimiento informado) es simultáneamente un instrumento de continuidad asistencial y la mejor protección médico-legal del equipo.",
                            "El profesionalismo dentro del hospital incluye también el respeto hacia pacientes vulnerables (adultos mayores con deterioro cognitivo, menores de edad cuyo asentimiento debe escucharse junto al consentimiento de los padres, y personas en situación de pobreza o barrera lingüística).",
                        ],
                        "figura": fig_svg(
                            "r3-ges-bioetica-comunicacion.svg",
                            "Normativa de confidencialidad, uso ético de imágenes clínicas y redacción defensiva-ética del expediente clínico.",
                            "Esquema técnico elaborado para Resident Study.",
                        ),
                    },
                    {
                        "h": "6. Liderazgo ético del R3: enseñanza sin maltrato y cirugía supervisada segura",
                        "rotulos": ["Autonomía progresiva", "Docencia con respeto", "Límites de competencia"],
                        "puntos": [
                            "Como residente de tercer año ejerces un liderazgo diario decisivo sobre médicos internos, R1 y R2: la enseñanza quirúrgica basada en el respeto, la retroalimentación constructiva inmediata y la seguridad psicológica produce mejores cirujanos y menos errores clínicos que el modelo arcaico de humillación o maltrato jerárquico.",
                            "La autonomía quirúrgica progresiva exige honestidad absoluta sobre los propios límites: pedir ayuda oportuna al adscrito o al R4 cuando una reducción se complica o un plano anatómico no es claro NO es debilidad, sino la máxima expresión del principio de no maleficencia.",
                            "Los pacientes tienen derecho ético a saber que se atienden en un hospital escuela donde participan médicos residentes bajo supervisión adecuada del médico tratante responsable; el consentimiento informado institucional debe reflejarlo con transparencia.",
                            "Al emitir una segunda opinión sobre un paciente operado previamente por otro colega que presentó una complicación, la ética profesional prohíbe emitir juicios descalificadores precipitados sin conocer las condiciones originales de la cirugía: enfócate objetivamente en el estado actual del paciente y en las opciones constructivas de solución.",
                            "Integrar rigor científico, humanidad en el trato y rectitud ética ante incentivos externos es lo que convierte a un técnico hábil en un verdadero médico especialista en traumatología y ortopedia.",
                        ],
                        "figura": fig_png(
                            "r3-ges-nb3-seguridad.png",
                            "Liderazgo formativo, supervisión segura y cultura profesional de respeto en el equipo quirúrgico.",
                            "Ilustración original de estudio para Resident Study (TyO R3).",
                        ),
                    },
                ],
                "tabla_rapida": {
                    "encabezados": ["Situación ética", "Principio en juego", "Conducta ética correcta", "Conducta inaceptable"],
                    "filas": [
                        ["Cirugía electiva artrosis", "Autonomía + Beneficencia", "Decisiones compartidas (3 charlas, opción no operar)", "Presionar cirugía o prometer 100 % éxito"],
                        ["Regalo / viaje de industria", "Independencia + Justicia", "Rechazar incentivos; elegir implante por registros", "Recibir comisiones por volumen ('kickbacks')"],
                        ["Complicación posoperatoria", "Veracidad + No abandono", "Disclosure honesto + plan inmediato + acompañar", "Ocultar error, culpar otros o evitar visitas"],
                        ["Foto clínica en WhatsApp", "Confidencialidad (LFPDPPP)", "Anonimizar totalmente + consentimiento escrito", "Subir Rx con nombre o herida a redes sociales"],
                    ],
                },
                "banderas_rojas": [
                    "Aceptar pagos por caso, comisiones ('kickbacks') o viajes turísticos de una casa comercial de implantes condicionados a usar su marca: falta ética grave e ilegal.",
                    "Permitir que un representante comercial de implantes toque al paciente, cruce al campo estéril o decida pasos quirúrgicos dentro de quirófano: estrictamente prohibido.",
                    "Evitar pasar visita o minimizar verbalmente una complicación grave (como una lesión nerviosa o infección) frente al paciente y su familia: erosiona la confianza y dispara demandas.",
                    "Compartir fotografías clínicas o radiografías con nombres, rostros o números de expediente en redes sociales o chats sin anonimización ni consentimiento escrito.",
                ],
                "perlas": [
                    "El consentimiento informado es un proceso dialogado (capacidad, divulgación incluida la opción de NO operar, comprensión y voluntariedad), jamás solo una firma en camilla.",
                    "Usa el modelo de las 3 charlas + técnica 'teach-back' (que el paciente explique con sus palabras lo entendido) en toda cirugía ortopédica electiva.",
                    "Para malas noticias aplica SPIKES (Setting, Perception, Invitation, Knowledge, Emotions, Strategy); ante un error aplica divulgación honesta y presencia constante.",
                    "El sesgo de reciprocidad hace que incluso regalos pequeños de la industria influyan inconscientemente en la elección de implantes: guía tu práctica por evidencia de registros.",
                    "En cirugía con Testigos de Jehová u objeciones de transfusión, respeta la autonomía documentada y optimiza manejo sin sangre (hierro IV, TXA, cell saver) antes de operar.",
                ],
            },
            "guion": {
                "entrada": "Cerramos todo el año de R3 con una clase que ningún examen técnico puede reemplazar: cómo ser un cirujano íntegro, claro al comunicar e independiente frente a presiones comerciales. Hoy vas a dominar la toma de decisiones compartida en cirugía electiva, el protocolo SPIKES ante malas noticias y eventos adversos, y las reglas éticas que protegen tu relación con la industria de implantes.",
                "puentes": [
                    "Empecemos aplicando los cuatro principios de la bioética directamente a la ortopedia y recordando por qué el consentimiento informado nunca es solo un papel.",
                    "Pasemos a la consulta electiva con el modelo de las tres charlas de toma de decisiones compartida y cómo alinear expectativas antes de operar una prótesis.",
                    "Hablemos sin rodeos sobre la industria de implantes: el sesgo de reciprocidad, los límites del representante en quirófano y el valor de los registros independientes.",
                    "Revisemos cómo enfrentar uno de los momentos más difíciles de la profesión: entregar malas noticias con SPIKES y comunicar honestamente una complicación sin abandonar al paciente.",
                    "Analicemos los riesgos actuales de confidencialidad en redes sociales, chats médicos y la redacción ética del expediente clínico.",
                    "Cerramos reflexionando sobre tu liderazgo diario como R3: enseñar con respeto, reconocer límites y cuidar a quienes vienen detrás de ti.",
                ],
                "cierre": "Cuando termines tu guardia o tu consulta, hazte siempre esta pregunta sencilla: ¿la decisión que acabo de tomar la recomendaría igual para mi propia madre o mi propio hijo con la evidencia en la mano? Si la respuesta es sí, estás honrando lo mejor de nuestra especialidad. Resuelve el último caso clínico de R3.",
            },
            "guias": [
                {"t": "AAOS Standards of Professionalism — Orthopaedist-Industry Conflicts of Interest & Ethical Practice", "u": "https://www.aaos.org/about/bylaws-policies/standards-of-professionalism/"},
                {"t": "Elwyn et al. — Shared Decision Making: A Model for Clinical Practice (J Gen Intern Med 2012)", "u": "https://pubmed.ncbi.nlm.nih.gov/22618581/"},
                {"t": "Baile et al. — SPIKES: A Six-Step Protocol for Delivering Bad News (Oncologist 2000)", "u": "https://pubmed.ncbi.nlm.nih.gov/10964998/"},
                {"t": "NOM-004-SSA3-2012 — Del Expediente Clínico y Consentimiento Informado (DOF México)", "u": "https://dof.gob.mx/nota_detalle.php?codigo=5272787&fecha=15/10/2012"},
            ],
            "tarjetas": [
                card("¿Cuáles son los cuatro principios fundamentales de la bioética clínica (Beauchamp y Childress)?", "Autonomía, Beneficencia, No maleficencia ('primum non nocere') y Justicia distributiva."),
                card("¿Cuáles son los cuatro elementos esenciales de un consentimiento informado ético y válido?", "Capacidad de decisión, divulgación completa y comprensible (riesgos, beneficios y alternativas incluida NO operar), comprensión verificada y voluntariedad."),
                card("¿Qué son las 'Tres Charlas' del modelo de toma de decisiones compartida (Elwyn)?", "1) Charla de equipo (hay opciones y decidimos juntos); 2) Charla de opciones (comparar riesgos/beneficios con claridad); 3) Charla de decisión (alinear con valores del paciente)."),
                card("¿En qué consiste la técnica 'teach-back' al finalizar una consulta preoperatoria?", "Pedir al paciente que explique con sus propias palabras lo que entendió del procedimiento, riesgos y recuperación para verificar comprensión real."),
                card("¿Qué sesgo psicológico explica que incluso pequeños regalos o comidas de la industria alteren la elección de implantes?", "El sesgo inconsciente de reciprocidad, documentado ampliamente incluso en médicos que creen no ser influenciables."),
                card("¿Qué prácticas están estrictamente prohibidas en la relación entre ortopedistas y la industria de implantes?", "Recibir comisiones por volumen ('kickbacks'), regalos personales, viajes turísticos o permitir que un representante tome decisiones clínicas o invada el campo estéril."),
                card("¿Cómo debe elegirse entre un implante ortopédico nuevo costoso y uno consolidado?", "Basándose en evidencia independiente de registros nacionales (>=5–10 años de supervivencia), ensayos aleatorizados y relación beneficio-costo para el paciente."),
                card("¿Qué significan las siglas del protocolo SPIKES para entregar malas noticias?", "Setting (entorno), Perception (percepción), Invitation (invitación), Knowledge (conocimiento), Emotions (emociones) y Strategy/Summary (plan y cierre)."),
                card("¿Cuál es la conducta ética y legalmente más protectora cuando ocurre un error médico o complicación grave?", "Divulgación honesta y oportuna ('open disclosure'), expresar pesar sincero, trazar plan correctivo inmediato, documentar objetivamente y acompañar activamente al paciente."),
                card("¿Qué es el fenómeno de la 'segunda víctima' en cirugía?", "El impacto emocional, culpa y desgaste psicológico que sufre el médico o residente tras un evento adverso grave, requiriendo apoyo institucional y de pares."),
                card("¿Qué requisitos exige la LFPDPPP y la NOM-004 antes de usar una fotografía o radiografía clínica con fines académicos?", "Anonimización completa e irreversible (sin nombre, expediente ni metadatos) y consentimiento escrito específico si el paciente pudiera ser identificado."),
                card("¿Cuál es la conducta ética cuando un paciente adulto competente rechaza transfusiones sanguíneas (ej. Testigo de Jehová) para una cirugía electiva?", "Respetar su autonomía tras verificar comprensión plena y planificar manejo optimizado sin sangre (hierro IV, TXA, cell saver) o referir si el cirujano tiene objeción de conciencia sin abandonar al paciente."),
            ],
            "preguntas": [
                preg("Un paciente de 63 años con gonartrosis moderada (aún no ha probado bajar de peso ni fisioterapia estructurada) llega pidiendo 'la prótesis con robot de la televisión que garantiza cero dolor'. ¿Cómo aplicas la toma de decisiones compartida?", ["Explicar en lenguaje claro todas las opciones (empezando por manejo conservador efectivo), aclarar con datos reales las expectativas y riesgos de una ATR y decidir juntos según sus metas y valores", "Programar la prótesis robótica de inmediato para no contrariar su autonomía", "Decirle bruscamente que los pacientes no saben de medicina y ordenarle fisioterapia sin explicarle", "Prometerle que con la prótesis robótica tendrá 0 % de riesgo de complicaciones"], 0, "La toma de decisiones compartida equilibra evidencia médica (incluida la opción de no operar aún) con los valores del paciente y expectativas realistas."),
                preg("Un representante comercial te ofrece financiar tu vuelo y hotel a un congreso internacional de playa con la condición implícita de probar 10 prótesis de una marca nueva que aún no tiene datos de registros a 5 años. ¿Cuál es la respuesta ética obligatoria?", ["Rechazar el incentivo comercial; elegir implantes exclusivamente por evidencia clínica independiente y seguridad para el paciente", "Aceptar el viaje porque estás seguro de que no influirá en tu criterio médico", "Usar la prótesis nueva sin informar al comité ni verificar evidencia", "Pedir que pongan el viaje a nombre de un familiar"], 0, "Aceptar viajes o beneficios condicionados al uso de un implante viola la ética médica (AAOS) y expone al paciente a implantes sin respaldo de largo plazo."),
                preg("Durante una osteosíntesis de húmero diafisario por abordaje posterior ocurre una lesión iatrogénica del nervio radial (mano caída al despertar). ¿Cuál es la conducta ética y comunicativa correcta?", ["Informar oportuna y honestamente al paciente y familia sobre lo ocurrido, expresar pesar sincero, explicar el plan de estudio/tratamiento y acompañar estrechamente su seguimiento", "Decirle que es solo efecto prolongado del bloqueo y evitar pasar visita personalmente", "Culpar al anestesiólogo en la nota del expediente sin hablar con el paciente", "Dar de alta temprana sin mencionar el déficit motor"], 0, "La divulgación honesta ('open disclosure') con plan terapéutico claro y presencia constante del cirujano es el estándar ético y reduce demandas."),
                preg("En el protocolo SPIKES para comunicar a un adolescente y sus padres el diagnóstico confirmado de osteosarcoma de fémur distal, ¿cuál es el propósito del paso 'P' (Perception)?", ["Explorar primero qué sabe, qué le han dicho y qué sospecha la familia antes de entregar nueva información", "Prescribir inmediatamente la quimioterapia antes de hablar", "Pedir la firma del consentimiento quirúrgico al minuto uno", "Pronosticar un porcentaje exacto de muerte en el pasillo"], 0, "Evaluar la percepción previa permite ajustar el lenguaje, corregir ideas erróneas y dosificar la información con empatía."),
                preg("Durante una artroplastia de rodilla, el representante técnico de la empresa de prótesis sugiere entrar con guantes estériles para 'ayudarte a impactar la guía tibial más rápido'. ¿Cuál es la respuesta correcta?", ["Rechazar firmemente: el representante comercial tiene estrictamente prohibido tocar al paciente, entrar al campo estéril o ejecutar maniobras clínicas", "Aceptar porque conoce muy bien su instrumental", "Dejarlo entrar solo si el residente de R1 sale de la sala", "Permitirle suturar la piel al final"], 0, "La función del representante se limita a asesoría técnica externa sobre instrumental/implantes; nunca interviene sobre el paciente ni en el campo estéril."),
                preg("Un residente toma una foto en quirófano de una fractura expuesta severa y la comparte en su perfil público de Instagram junto con la radiografía donde se alcanza a leer el nombre del paciente y la fecha. ¿Qué falta cometió?", ["Violación grave del secreto profesional y de la protección de datos personales sensibles (LFPDPPP / NOM-004)", "Ninguna falta porque es con fines educativos", "Solo es falta si el paciente lo denuncia", "Es aceptable siempre que no aparezca el rostro"], 0, "Publicar datos identificables o imágenes clínicas en redes sin anonimización absoluta ni consentimiento escrito vulnera la ley y la ética médica."),
                preg("¿En qué consiste el principio de 'justicia distributiva' al seleccionar un implante en un hospital público con presupuesto limitado?", ["Elegir el implante con mejor relación efectividad-seguridad-costo respaldada en registros para beneficiar al mayor número de pacientes sin desperdiciar recursos", "Comprar siempre el implante más barato aunque tenga tasa de falla del 40 %", "Reservar los mejores implantes solo para pacientes conocidos", "Usar el implante más caro en todos los casos aunque no aporte beneficio clínico"], 0, "La justicia distributiva busca maximizar el beneficio sanitario equitativo evitando gastos injustificados sin evidencia superior."),
                preg("¿Qué herramienta comunicativa sencilla al final de la consulta permite comprobar si el paciente comprendió realmente los riesgos y la rehabilitación de su cirugía?", ["Técnica 'teach-back' (pedirle amablemente que resuma con sus propias palabras qué entendió del plan y sus riesgos)", "Preguntar únicamente '¿entendió todo?' y aceptar un 'sí' rápido", "Entregarle un contrato de 15 páginas en letra pequeña", "Hablar exclusivamente con el acompañante ignorando al paciente competente"], 0, "Preguntar '¿entendió?' produce falsos 'sí' por pena; el teach-back confirma comprensión genuina y permite aclarar dudas al instante."),
            ],
            "caso": {
                "titulo": "Conflicto de interés, decisión compartida y manejo ético de una complicación",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un paciente de 62 años con artrosis moderada de rodilla acude a consulta solicitando una prótesis 'de diseño experimental' que vio anunciada en redes sociales. Aún no ha completado rehabilitación ni control de peso y camina 6 cuadras con dolor moderado ocasional. Al mismo tiempo, la empresa de ese implante (sin datos a 5 años en registros) te invitó a un viaje pagado si programas casos este mes. ¿Cómo conduces éticamente la consulta?",
                        "opciones": [
                            {"t": "Rechazar el viaje comercial, aplicar toma de decisiones compartida explicando que hoy tiene opciones conservadoras muy efectivas antes de una prótesis, y explicar con transparencia que si en el futuro requiere ATR elegirás un implante respaldado por registros de largo plazo", "ok": True, "ir": "n2", "fb": "Integridad profesional completa: protege al paciente de una cirugía prematura y de un implante sin evidencia, honrando autonomía, no maleficencia e independencia."},
                            {"t": "Programar la prótesis experimental la próxima semana para aprovechar el viaje al congreso y complacer al paciente", "ok": False, "ir": "n1", "fb": "Falta ética grave: antepone un beneficio personal comercial al bienestar del paciente y lo expone a cirugía innecesaria con un implante no probado."},
                            {"t": "Despedir al paciente de la consulta sin escucharlo por haber leído información en redes sociales", "ok": False, "ir": "n1", "fb": "Falla comunicativa: las dudas traídas de internet son una oportunidad para educar con empatía y fortalecer la alianza terapéutica."},
                        ],
                    },
                    "n2": {
                        "texto": "Dos años después, tras agotar adecuadamente el manejo conservador, operas a ese mismo paciente con una prótesis probada; desafortunadamente a las 3 semanas desarrolla una infección periprotésica aguda confirmada. El paciente está molesto y asustado. ¿Cuál es tu respuesta ética y clínica?",
                        "opciones": [
                            {"t": "Reunirte en privado con el paciente y su familia (SPIKES), explicar con absoluta honestidad y empatía el diagnóstico de infección aguda, proponer el plan inmediato (DAIR + antibiótico dirigido) y acompañarlo personalmente durante todo el proceso", "ok": True, "ir": "fin", "fb": "Liderazgo médico verdadero: la veracidad, la empatía y la presencia constante ante una complicación son el sello del cirujano íntegro."},
                            {"t": "Minimizar la secreción diciendo que es 'una pequeña reacción a los puntos', recetar antibiótico oral sin cultivos y derivarlo con otro médico para no dar la cara", "ok": False, "ir": "n2", "fb": "Doble falta clínica y ética: arruina la ventana de salvamento del implante (DAIR) y el abandono casi garantiza una demanda legal."},
                            {"t": "Culpar a la enfermería del hospital delante de la familia para deslindarte de toda responsabilidad", "ok": False, "ir": "n2", "fb": "Antiprofesional y destructivo: las complicaciones requieren responsabilidad compartida del equipo y análisis interno objetivo, nunca señalamientos frente al paciente."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Gracias a tu comunicación transparente y actuación rápida (DAIR con recambio de polietileno y antibiótico dirigido), la infección se erradica completamente. El paciente conserva su prótesis bien fija, agradece profundamente tu honestidad y mantiene plena confianza en el equipo.",
                    },
                },
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r3_block(7, lessons)
    print("OK: tyo-r3-b7.json guardado (5 temas + pósteres SVG + lote en tyo.json).")


if __name__ == "__main__":
    main()
