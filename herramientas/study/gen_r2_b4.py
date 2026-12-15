"""Generador de TyO R2 Bloque 4: Ortopedia Pediátrica II (Deformidades y Neuromuscular).
Produce apps/study/galeria/tyo-r2-b4.json, 6 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema en un solo paso).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r2_helpers import card, fig_png, fig_svg, preg, save_r2_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r2-ped2-pevac-ponseti",
        "PEVAC: Método de Ponseti en secuencia estricta C-A-V-E",
        "Manipulación semanal · Fulcro en cabeza astragalina · Tenotomía · Férula de abducción",
        [
            ("1. Cavo (1.º yeso)", "Supinar el primer metatarsiano para alinear el antepié", "JAMÁS pronar el antepié (empeora el cavo). Elevar el primer radio alinea el antepié con el retropié y desbloquea la articulación subtalar."),
            ("2. Aducto y 3. Varo", "Abducción progresiva con fulcro en la cabeza LATERAL del astrágalo", "Yesos inguinopédicos semanales (rodilla a 90°). Error clásico de Kite: apoyar el pulgar en la calcaneocuboidea bloquea la rotación del calcáneo."),
            ("4. Equino (Último)", "Tenotomía percutánea completa del tendón de Aquiles (85-90%)", "Se realiza SOLO cuando el pie alcanza >=60-70° de abducción y el varo corrigió (evitar 'rocker-bottom foot'). Último yeso por 3 semanas."),
            ("Férula y Recidivas", "Barra de abducción (70° afectado / 40° sano) hasta 4-5 años", "23 h/día x 3 meses, luego noches y siestas. Incumplimiento = causa #1 de recidiva. Recidiva dinámica >2.5-3 años: re-enyesar + transferencia tibial anterior a 3.ª cuña."),
        ],
        nota="El 95% de los PEVAC idiopáticos corrigen sin cirugía articular extensa si se respeta C-A-V-E y la férula nocturna.",
    )
    write_clinical_svg(
        "r2-ped2-rotacion-blount",
        "Perfil rotacional de Staheli y deformidades angulares (Blount)",
        "Historia natural benigna por edad · Curva de Salenius-Vankka · Ángulo de Levine-Drennan",
        [
            ("Perfil de Staheli", "Ángulo de progresión del pie (FPA), cadera (RI/RE), muslo-pie (TFA) y borde plantar", "Causas de marcha en intrarrotación por edad: <1 año metatarso aducto; 1-3 años torsión tibial interna (TFA negativo); 3-7 años anteversión femoral (RI >70°, posición 'W')."),
            ("Curva Fisiológica", "Genu varo (<2 años) -> Neutro (18-24 m) -> Pico valgo (3-4 años) -> Adulto (5-7° valgo)", "La inmensa mayoría corrige sola sin zapatos ortopédicos ni barras nocturnas. Cirugía solo si deformidad persistente grave (>8-10 años) o síndrome de malalineamiento miserable."),
            ("Blount Infantil vs Fisiológico", "Ángulo metafisodiafisario de Levine-Drennan (MDA) en rodilla", "MDA <11°: genu varo fisiológico (observar). MDA >16° (o progresión >2 años, unilateral, asimétrico): enfermedad de Blount (osteocondrosis fisis tibial posteromedial, Langenskiöld I-VI)."),
            ("Manejo del Blount", "Ortesis KAFO (<3 años, Langenskiöld I-II) vs osteotomía antes de los 4 años", "En >4 años o estadio III-IV: osteotomía valguizante proximal de tibia (hipercorregir a ligero valgo). En Blount adolescente: crecimiento guiado lateral (placas en 8) o fijador circular."),
        ],
        nota="Los zapatos ortopédicos, plantillas y cuñas NO cambian la historia natural de la torsión tibial ni de la anteversión femoral.",
    )
    write_clinical_svg(
        "r2-ped2-pie-plano-coalicion",
        "Pie plano pediátrico: flexible fisiológico frente a coalición tarsal rígida",
        "Prueba de Jack y puntillas · Coalición calcaneonavicular vs talocalcánea",
        [
            ("Pie Plano Flexible", "Arco reaparece en descarga, de puntillas y con prueba de Jack (dorsiflexión del hallux)", "Normal en casi todos los <3 años y 20% de adultos. Si es asintomático: observar y tranquilizar (las plantillas NO crean arco). Si duele con Aquiles corto: estiramientos y soporte blando."),
            ("Pie Plano Rígido", "El arco NO forma de puntillas y la movilidad subtalar está bloqueada/dolorosa", "Diagnóstico obligado en niño/adolescente con esguinces repetidos y espasmo peroneo: COALICIÓN TARSAL (fallo de segmentación mesenquimal, 50% bilateral)."),
            ("Calcaneonavicular (53%)", "Presentación 8-12 años · Rx oblicua 45°: signo de la nariz de oso hormiguero", "Si falla yeso/plantilla: resección de la barra ósea/fibrosa con interposición del músculo extensor corto de los dedos (EDB) o grasa para evitar recurrencia."),
            ("Talocalcánea (37%)", "Presentación 12-16 años · Rx lateral: signo de la 'C' y pico astragalino", "Exige TC/RM para medir el porcentaje de carilla media afectada: si <50% sin artrosis -> resección + interposición; si >50% o artrosis grave -> artrodesis subtalar."),
        ],
        nota="El pie plano valgo convexo rígido del neonato es astrágalo vertical congénito (tratar con Ponseti inverso de Dobbs).",
    )
    write_clinical_svg(
        "r2-ped2-pci-ortopedia",
        "Parálisis cerebral infantil: GMFCS, vigilancia de cadera y SEMLS",
        "Prevención de luxación dolorosa · Prueba de Silfverskiöld · Evitar marcha agazapada iatrogénica",
        [
            ("Clasificación y GMFCS", "Espástica (80%: diplejía, hemiplejía, cuadriplejía) · Niveles funcionales GMFCS I-V", "GMFCS I-II caminan sin ayudas; III con andadera/bastones; IV-V usuarios de silla de ruedas (máximo riesgo de luxación de cadera y escoliosis neuromuscular)."),
            ("Vigilancia de Cadera", "Porcentaje de migración de Reimers (MP) en Rx AP pelvis periódica", "MP >30% en progresión: liberación de aductores e iliopsoas. MP >40-50%: reconstrucción ósea (osteotomía femoral varizante VDRO + acetabuloplastia Dega). GMFCS V luxada dolorosa crónica: rescate."),
            ("Tobillo y Silfverskiöld", "Flexión dorsal con rodilla extendida vs flexionada (aísla gastrocnemio vs sóleo)", "Si corrige al flexionar rodilla -> recesión aislada de gastrocnemio (Strayer/Vulpius). NUNCA sobrealargar el tendón de Aquiles en diplejía espástica: provoca marcha agazapada (crouch gait) irreversible."),
            ("SEMLS y Columna", "Cirugía multinivel en un solo evento guiada por laboratorio de marcha", "Alinea caderas, rodillas (isquiotibiales/recto femoral/extensión femoral) y pies en una sola rehabilitación. Escoliosis >45-50° progresiva en no deambuladores: artrodesis posterior hasta pelvis."),
        ],
        nota="La cirugía más dañina en un niño con diplejía espástica es una tenotomía excesiva del tendón de Aquiles.",
    )
    write_clinical_svg(
        "r2-ped2-displasias-oi",
        "Displasias esqueléticas y osteogénesis imperfecta (OI)",
        "Acondroplasia (FGFR3) · Inestabilidad atlantoaxial · Clasificación de Sillence y clavos telescópicos",
        [
            ("Acondroplasia (FGFR3)", "Talla baja rizomélica, autosómica dominante (80% de novo), inteligencia normal", "Riesgo #1 en lactantes: estenosis del agujero magno (apnea/muerte súbita -> polisomnografía y RM). En niños/adultos: cifosis toracolumbar, genu varo y estenosis lumbar multinivel."),
            ("Inestabilidad C1-C2", "Displasia espondiloepifisaria (COL2A1), Morquio (MPS IV) y Down", "Obligatorio solicitar radiografías cervicales dinámicas en flexo-extensión (o RM) ANTES de cualquier anestesia general o deporte de contacto por hipoplasia odontoidea."),
            ("Osteogénesis Imperfecta", "Mutación colágeno tipo I (COL1A1/2): Sillence I (leve, escleras azules) a IV", "Tipo II letal perinatal; Tipo III deformante severa con fracturas múltiples y escleras grises; Tipo IV moderada con escleras blancas. Diferenciar siempre de maltrato infantil."),
            ("Tratamiento de OI", "Bifosfonatos IV (pamidronato/zoledronato) + clavos telescópicos Fassier-Duval", "Los bifosfonatos aumentan masa cortical y reducen fracturas vertebrales. En fémur/tibia arqueados con fracturas repetidas: osteotomías múltiples y clavo intramedular telescópico que crece con el niño."),
        ],
        nota="Antes de intubar a un niño con SED, Morquio o síndrome de Down, evalúa siempre la estabilidad cervical C1-C2.",
    )
    write_clinical_svg(
        "r2-ped2-algoritmo-marcha",
        "Guía rápida de consulta pediátrica: variantes normales vs patología",
        "Regla de la simetría, dolor y progresión · Cuándo tranquilizar frente a cuándo intervenir",
        [
            ("Variantes Fisiológicas", "Simétricas, indoloras, no progresivas y acordes a la edad del niño", "Genu varo <2 años, genu valgo 3-4 años, pie plano flexible indoloro, torsión tibial interna 1-3 años y anteversión femoral 3-7 años NO requieren zapatos especiales ni plantillas rígidas."),
            ("Banderas Rojas", "Asimetría unilateral, dolor nocturno/mecánico, rigidez o empeoramiento", "Un varo unilateral o >2.5 años (Blount), pie plano rígido (coalición), talla baja severa desproporcionada (displasia) o pérdida de hitos motores (neuromuscular) exigen estudio dirigido."),
            ("Crecimiento Guiado", "Hemiepifisiodesis temporal con placa en 8 en la convexidad de la deformidad", "Aplica el principio de Hueter-Volkmann en deformidades angulares progresivas con >2 años de crecimiento restante; menos invasivo que una osteotomía y reversible al retirar la placa."),
            ("Exostosis Múltiple (MHE)", "Mutación EXT1/EXT2 · Osteocondromas metafisarios múltiples", "Vigilar deformidad en antebrazo/tobillo y riesgo de degeneración maligna a condrosarcoma (~1-5% en adultos): dolor nuevo o crecimiento con capa cartilaginosa >1.5-2 cm en RM."),
        ],
        nota="Las tres preguntas filtro en deformidades pediátricas son: ¿es simétrico?, ¿duele o es rígido?, ¿está progresando?",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Pie equinovaro aducto congénito (PEVAC)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped2-pevac",
            "titulo": "Pie equinovaro aducto congénito (PEVAC)",
            "anio": "R2",
            "bloque": 4,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "PEVAC: secuencia Ponseti C-A-V-E, tenotomía y férula nocturna",
            "minutos": 18,
            "preguntaInicial": "Durante el primer yeso de Ponseti en un recién nacido con PEVAC, ¿por qué debes SUPINAR el primer metatarsiano en lugar de pronarlo, y dónde debes apoyar exactamente el pulgar durante la abducción?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "El pie equinovaro aducto congénito (PEVAC o pie zambo) es una de las deformidades musculoesqueléticas congénitas más frecuentes (~1–2 por cada 1,000 nacidos vivos) y el mayor triunfo de la ortopedia conservadora basada en la biomecánica: el método de Ignacio Ponseti corrige más del 95% de los pies idiopáticos evitando las cirugías extensas de liberación posteromedial que dejaban pies rígidos y dolorosos en la vida adulta.",
                "secciones": [
                    {
                        "titulo": "Anatomía patológica del PEVAC, clasificación y descarte sindrómico",
                        "rotulos": [
                            "Los cuatro componentes C-A-V-E y la subluxación astragaloescafoidea",
                            "PEVAC idiopático frente a postural, neurogénico y sindrómico",
                            "Escalas clínicas de severidad: Pirani (0–6) y Diméglio (0–20)",
                        ],
                        "puntos": [
                            "El PEVAC es una deformidad tridimensional rígida del complejo subastragalino y mediotarsiano integrada por cuatro componentes cuya mnemotecnia universal es C-A-V-E (que además coincide exactamente con el orden obligado de corrección): Cavo (flexión plantar rígida del primer metatarsiano que pronación relativa del antepié), Aducto del antepié (con desplazamiento medial del escafoides hasta tocar el maléolo medial), Varo del retropié (inversión del calcáneo debajo del astrágalo) y Equino del tobillo (flexión plantar fija por acortamiento del tendón de Aquiles y cápsula posterior). Acompañan siempre cierto grado de hipoplasia de los músculos de la pantorrilla y un pie ligeramente más corto (1–1.5 cm en casos unilaterales) que persisten toda la vida incluso tras una corrección anatómica impecable.",
                            "En la primera valoración neonatal debes diferenciar cuatro escenarios: el pie postural (deformidad flexible por posición intrauterina sin pliegues profundos que corrige pasivamente por completo y no requiere yesos), el PEVAC idiopático (80% de los casos, bilateral en el 50%, predominio masculino 2:1), el PEVAC neurogénico (asociado a mielomeningocele o disrafismo espinal) y el PEVAC sindrómico/teratológico (artrogriposis múltiple congénita, síndrome de Larsen, distrofia diastrófica o bandas amnióticas). Por ello explora SIEMPRE la columna lumbar, las caderas (asociación clásica descrita con DDC aunque baja en estudios modernos, sigue siendo obligatorio explorarlas) y el rango articular de rodillas, codos y manos.",
                            "Para cuantificar la gravedad inicial y medir objetivamente la respuesta semanal de los yesos utiliza la puntuación de Pirani (0 a 6 puntos, rápida y reproducible en consultorio: 3 puntos del mediopié —borde lateral curvo, pliegue medial y cobertura lateral de la cabeza del astrágalo— y 3 puntos del retropié —pliegue posterior, equino rígido y talón vacío—) o la escala de Diméglio (0 a 20 puntos en cuatro grados). Un Pirani inicial alto predice mayor número de yesos y casi certeza de necesitar tenotomía del Aquiles.",
                        ],
                        "figura": fig_svg("r2-ped2-pevac-ponseti", "Secuencia biomecánica C-A-V-E de Ponseti, fulcro astragalino, tenotomía percutánea y protocolo de férula."),
                    },
                    {
                        "titulo": "Fundamento biomecánico y técnica exacta del método de Ponseti",
                        "rotulos": [
                            "Primer yeso: corrección exclusiva del cavo mediante supinación del primer radio",
                            "Yesos 2 a 5: abducción progresiva con fulcro sobre la cabeza lateral del astrágalo",
                            "El error histórico de Kite y por qué el yeso debe ser siempre inguinopédico",
                        ],
                        "puntos": [
                            "El tratamiento de Ponseti comienza idealmente durante las primeras una a tres semanas de vida, aprovechando la extrema elasticidad del colágeno neonatal. El primer paso —contra intuitivo para quien no domina la biomecánica— consiste en corregir el CAVO elevando (supinando) el primer metatarsiano para alinear el antepié con el retropié; el pie lucirá momentáneamente 'más chueco' al ojo inexperto, pero jamás debes pronar el antepié porque hacerlo cierra la articulación mediotarsiana y empeora irreversiblemente el cavo.",
                            "A partir del segundo yeso semanal se corrigen simultáneamente el ADUCTO del antepié y el VARO del retropié mediante abducción progresiva del pie supinado alrededor de un fulcro anatómico exacto: el pulgar del médico se apoya EXCLUSIVAMENTE sobre la cara lateral de la CABEZA DEL ASTRÁGALO (justo por delante del maléolo lateral). Al abducir el pie manteniendo fija la cabeza astragalina, el escafoides, el cuboides y el calcáneo rotan en bloque debajo del astrágalo (acoplamiento cinemático subtalar), logrando que el varo del talón se corrija automáticamente sin siquiera tocar ni forzar el calcáneo. Se requieren habitualmente entre cuatro y seis yesos semanales hasta alcanzar 60 a 70 grados de abducción externa con el talón en ligero valgo.",
                            "Evita dos errores técnicos letales: primero, el 'error de Kite' (apoyar el pulgar sobre la articulación calcaneocuboidea en lugar de la cabeza astragalina), que bloquea la abducción del calcáneo y condena el tratamiento al fracaso; y segundo, colocar yesos cortos debajo de la rodilla, porque se resbalan y no controlan la rotación externa del pie. Todos los yesos de Ponseti son inguinopédicos (muslopédicos) con la rodilla flexionada a 90 grados, bien moldeados alrededor del talón y con la plataforma distal plana soportando los dedos para evitar dedos en garra.",
                        ],
                        "figura": fig_png("ao-yesos-material", "Moldeo preciso del yeso inguinopédico con rodilla a 90° protegiendo prominencias óseas y manteniendo la abducción lograda."),
                    },
                    {
                        "titulo": "Corrección del equino, tenotomía percutánea del Aquiles y prevención del pie en mecedora",
                        "rotulos": [
                            "Por qué el equino se corrige SIEMPRE al final (evitar rocker-bottom foot)",
                            "Técnica segura de tenotomía percutánea del Aquiles (85–90% de los casos)",
                            "Último yeso de 3 semanas y regeneración completa del tendón",
                        ],
                        "puntos": [
                            "El EQUINO es siempre el último componente que se corrige, únicamente cuando el cavo, el aducto y el varo están completamente resueltos (pie abducido 60–70° y talón neutro o en ligero valgo). Intentar forzar la dorsiflexión del tobillo antes de desrotar el calcáneo provoca una ruptura falsa del mediopié dejando el retropié todavía en equino y generando la temida deformidad iatrogénica en 'pie en mecedora' (rocker-bottom foot), muy difícil de rescatar.",
                            "En el 85% al 90% de los pies idiopáticos, tras completar la abducción queda un equino residual rígido (<15° de dorsiflexión) por acortamiento estructural del tendón de Aquiles. En ese momento se realiza una tenotomía percutánea completa del tendón de Aquiles (habitualmente en consultorio con anestesia local o en quirófano bajo sedación breve): con el tendón tenso en dorsiflexión máxima, se introduce una hoja de bisturí oftálmico o del número 11/15 desde el borde MEDIAL (aproximadamente 1.5 cm proximal a la inserción calcánea, alejándose hacia posterior para evitar el paquete neurovascular tibial posterior anterior-medial y el nervio sural lateral) y se secciona por completo el tendón hasta sentir un 'pop' nítido que libera inmediatamente 15 a 20 grados adicionales de dorsiflexión.",
                            "Inmediatamente tras la tenotomía se coloca el último yeso inguinopédico durante TRES SEMANAS en posición de máxima corrección (60–70° de abducción y 15–20° de dorsiflexión). Durante esas tres semanas el tendón de Aquiles neonatal se regenera espontáneamente en toda su longitud y espesor con mínima cicatriz, sin pérdida de fuerza funcional del tríceps sural.",
                        ],
                        "figura": fig_svg("r2-ped2-pevac-ponseti", "Indicación estricta de tenotomía percutánea tras lograr 60–70° de abducción para prevenir el pie en mecedora."),
                        "ejercicio": {
                            "pregunta": "Durante el tratamiento de un PEVAC, el residente intenta forzar la dorsiflexión en el tercer yeso cuando el pie aún tiene varo del talón y solo 20° de abducción. ¿Qué complicación iatrogénica está produciendo?",
                            "respuesta": "Un pie en mecedora ('rocker-bottom foot') por quiebre falso en el mediopié mientras el retropié permanece en equino; el equino solo se corrige al final tras completar abducción y varo.",
                        },
                    },
                    {
                        "titulo": "Fase de mantenimiento con férula de abducción y manejo de recidivas",
                        "rotulos": [
                            "Protocolo estricto de la barra de abducción (FAB / Mitchell / Denis Browne)",
                            "Incumplimiento de la férula: causa número uno de recidiva",
                            "Tratamiento de la recidiva y transferencia del tendón tibial anterior (ATTT)",
                        ],
                        "puntos": [
                            "Terminar los yesos con un pie hermoso NO significa curar el PEVAC: el colágeno de los ligamentos mediales mantiene memoria retráctil durante los primeros años de crecimiento, por lo que la fase de mantenimiento con la férula de abducción de pies (Foot Abduction Brace, FAB —botas unidas por una barra a la anchura de los hombros—) es tan decisiva como los yesos. El protocolo estándar de Ponseti establece: en PEVAC bilateral ambas botas se ajustan a 60–70° de rotación externa con 10–15° de dorsiflexión; en PEVAC unilateral la bota afectada va a 60–70° y la sana a 30–40° de rotación externa. Se utiliza 23 horas al día durante los primeros TRES MESES y posteriormente durante todas las noches y siestas (12–14 horas/día) hasta los CUATRO A CINCO AÑOS de edad.",
                            "El incumplimiento familiar de la férula de abducción es, por enorme diferencia, la causa número uno de recidiva (riesgo de recaída >80% si se abandona en el primer año frente a <6–10% con apego riguroso). Por ello, cada visita del R2 debe revisar ampollas, tamaño de bota, educación empática a los padres y signos tempranos de recaída: pérdida de dorsiflexión del tobillo, reaparición de varo del talón o supinación dinámica del antepié durante la fase de balanceo de la marcha.",
                            "Ante cualquier recidiva flexible la primera conducta es SIEMPRE repetir dos a cuatro yesos semanales de Ponseti para recuperar la abducción y dorsiflexión (y reanudar la férula si el niño es pequeño). En niños mayores de dos años y medio a tres años (cuando ya osificó la tercera cuña) que tras re-enyesar mantienen supinación dinámica activa durante la marcha por hiperactividad del tibial anterior frente a unos peroneos débiles, el procedimiento quirúrgico de elección es la transferencia completa del tendón tibial anterior (ATTT) hacia la tercera cuña (cuneiforme lateral), que reequilibra dinámicamente el pie sin abrir las articulaciones del tarso.",
                        ],
                        "figura": fig_png("inf-nb3-lisfranc", "Anatomía del mediopié y las cuñas tarsales donde se reinserta el tendón tibial anterior en las recidivas dinámicas del PEVAC."),
                    },
                    {
                        "titulo": "PEVAC atípico (complejo), pie zambo inveterado y casos sindrómicos",
                        "rotulos": [
                            "Reconocimiento del PEVAC atípico/complejo y modificación de Ponseti",
                            "PEVAC sindrómico (artrogriposis, mielomeningocele) y riesgo de liberación amplia",
                            "Errores críticos de seguimiento que todo R2 debe evitar",
                        ],
                        "puntos": [
                            "Alrededor del 2–5% de los niños presentan un PEVAC atípico o complejo (a veces tras yesos resbalados): es un pie corto, regordete y rígido, con un pliegue plantar transversal profundo que cruza toda la planta, primer metatarsiano muy corto e hiperextendido en la interfalángica y equino muy severo. Estos pies NO toleran la técnica estándar porque el yeso se desliza y empeora el cavo; requieren la modificación de Ponseti para pie complejo (cuatro dedos empujando simultáneamente las cabezas de todos los metatarsianos hacia arriba mientras ambos pulgares estabilizan el cuello del astrágalo, abduciendo solo hasta 30–40° antes de la tenotomía y flexionando la rodilla a 110° para evitar deslizamiento del yeso).",
                            "En pies sindrómicos rígidos (como artrogriposis múltiple congénita o mielomeningocele), el método de Ponseti modificado sigue siendo hoy el punto de partida recomendado porque reduce drásticamente la magnitud de la cirugía necesaria, aunque presentan tasas más altas de recidiva y a veces requieren liberación posterior limitada o talectomía de salvamento en artrogriposis extrema. Recuerda por qué se abandonó la antigua liberación posteromedial extensa (Turco/McKay) como tratamiento inicial del PEVAC idiopático: los estudios a 30 años demostraron que la cirugía articular precoz genera cicatriz fibrosa masiva, pies rígidos, debilidad y artrosis dolorosa en adultos jóvenes, mientras que los pies tratados con Ponseti permanecen flexibles y funcionales.",
                            "Finalmente, en el PEVAC inveterado (niños mayores de dos a diez años sin tratamiento previo en entornos rurales), el protocolo de Ponseti sigue sorprendiendo por su eficacia antes de pensar en osteotomías correctoras (cierre en cuña del cuboides, osteotomía de Lichtblau o triple artrodesis de salvamento en adolescentes mayores con dolor y deformidad rígida).",
                        ],
                        "figura": fig_png("inf-nb3-astragalo-vascular", "Preservación de la congruencia y vascularidad del astrágalo evitando las liberaciones quirúrgicas extensas de primera línea."),
                    },
                    {
                        "titulo": "Diagnóstico diferencial de las deformidades congénitas del pie neonatal",
                        "rotulos": [
                            "Metatarso aducto frente a PEVAC (retropié normal vs varo/equino)",
                            "Pie talo valgo postural frente a astrágalo vertical congénito",
                            "Astrágalo vertical congénito: diagnóstico en flexión plantar y técnica de Dobbs",
                        ],
                        "puntos": [
                            "En el cunero es frecuente recibir interconsultas urgentes por 'pie equinovaro' que en realidad corresponden a otras tres entidades bien distintas. La primera es el metatarso aducto (aducción aislada del antepié con borde lateral convexo pero retropié en posición neutra o valga y dorsiflexión normal del tobillo): si es flexible o corrige más allá de la línea media (estiramientos por los padres), el 90% resuelve espontáneamente; solo los rígidos que persisten tras 4–6 meses ameritan yesos seriados.",
                            "La segunda es el pie talo valgo (calcaneovalgus) postural: deformidad benigna por empaquetamiento intrauterino en la que el dorso del pie casi toca la cara anterior de la tibia, pero la articulación es totalmente flexible y se logra flexión plantar normal; resuelve sola con estiramientos suaves (pero obliga a descartar DDC y arqueamiento posteromedial de la tibia).",
                            "La tercera —verdadera contraparte rígida del pie plano neonatal— es el astrágalo vertical congénito ('pie plano valgo convexo rígido' con planta en balancín, frecuentemente asociado a artrogriposis o anomalías cromosómicas): se caracteriza por luxación dorsal fija del escafoides sobre el cuello del astrágalo. Se diagnostica con una radiografía lateral en FLEXIÓN PLANTAR FORZADA máxima demostrando que el eje del astrágalo sigue apuntando verticalmente hacia la planta sin alinearse con el primer metatarsiano. Su tratamiento moderno es el método de 'Ponseti inverso' de Dobbs (yesos seriados en flexión plantar e inversión seguidos de fijación percutánea astragaloescafoidea y tenotomía de Aquiles).",
                        ],
                        "figura": fig_svg("r2-ped2-pie-plano-coalicion", "Diferenciación neonatal entre deformidades posturales flexibles, PEVAC y astrágalo vertical congénito."),
                        "ejercicio": {
                            "pregunta": "¿Qué proyección radiográfica dinámica confirma un astrágalo vertical congénito diferenciándolo de un pie talo valgo flexible?",
                            "respuesta": "La radiografía lateral en flexión plantar máxima forzada: en el astrágalo vertical congénito el astrágalo permanece vertical e irreductible sin alinearse con el eje del primer metatarsiano.",
                        },
                    },
                    {
                        "titulo": "Protocolo de consulta y comunicación familiar en PEVAC",
                        "rotulos": [
                            "Educación prenatal y en la primera consulta para maximizar el apego",
                            "Revisión práctica de seguridad en cada cambio semanal de yeso",
                            "Expectativas funcionales reales en la infancia y vida adulta",
                        ],
                        "puntos": [
                            "Muchos PEVAC se diagnostican hoy por ecografía prenatal a las 20 semanas; una consulta prenatal tranquila explicando el método de Ponseti elimina la angustia paterna y prepara a la familia para el compromiso de cuatro años con la férula nocturna. Desde el primer día deja claro que la mitad del éxito está en manos del ortopedista (yesos y tenotomía) y la otra mitad en manos de la familia (uso fiel de la barra de abducción).",
                            "En cada cambio semanal de yeso verifica la circulación capilar de los dedos, descarta signos de deslizamiento del yeso (dedos que 'desaparecen' dentro del yeso exigen retiro inmediato por riesgo de úlcera en el dorso del talón), retira el yeso el mismo día de la consulta —jamás la noche anterior, porque el pie pierde corrección en horas— y registra la puntuación de Pirani secuencial.",
                            "Tranquiliza a los padres sobre el pronóstico funcional: un niño con PEVAC idiopático tratado correctamente con Ponseti correrá, practicará deportes de alto nivel y llevará calzado comercial normal, con una pantorrilla ligeramente más delgada y un pie medio número a un número más pequeño en casos unilaterales que no generan limitación funcional.",
                        ],
                        "figura": fig_svg("r2-ped2-pevac-ponseti", "Resumen integral del recorrido del paciente con PEVAC desde el primer yeso hasta el alta a los 5 años."),
                    },
                ],
                "guias": [
                    {"nombre": "Ponseti IV — Congenital Clubfoot: Fundamentals of Treatment & Global Ponseti Consensus", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31415316/"},
                    {"nombre": "PMC — The Ponseti Method for Clubfoot: Technical Pearls and Relapse Management", "anio": 2021, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8081421/"},
                    {"nombre": "AAOS / POSNA — Pediatric Foot Deformities Resources", "anio": 2023, "url": "https://www.aaos.org/quality/quality-programs/pediatric-programs/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuál es la mnemotecnia de los cuatro componentes del PEVAC y su orden estricto de corrección en Ponseti?", "C-A-V-E: 1) Cavo, 2) Aducto, 3) Varo y 4) Equino (el equino SIEMPRE se corrige al final)."),
                card(2, "¿Cómo se corrige el cavo en el primer yeso de Ponseti?", "Supinando (elevando) el primer metatarsiano para alinear el antepié con el retropié; nunca pronar el antepié."),
                card(3, "¿Dónde debe apoyarse el pulgar como fulcro durante los yesos de abducción de Ponseti y cuál es el error de Kite?", "Sobre la cara lateral de la cabeza del astrágalo. El error de Kite consiste en apoyar el pulgar en la articulación calcaneocuboidea, bloqueando la rotación del calcáneo."),
                card(4, "¿Qué deformidad iatrogénica ocurre si se fuerza la dorsiflexión del equino antes de corregir el varo y el aducto?", "Pie en mecedora ('rocker-bottom foot') por quiebre falso en el mediopié mientras el retropié queda en equino."),
                card(5, "¿En qué porcentaje de PEVAC se necesita tenotomía percutánea del Aquiles y cuánto tiempo dura el yeso post-tenotomía?", "En el 85–90% de los casos (tras lograr 60–70° de abducción); el último yeso post-tenotomía se deja 3 semanas para regeneración completa del tendón."),
                card(6, "¿Cuál es el régimen exacto de la férula de abducción (FAB) en Ponseti?", "60–70° rotación externa en el pie afectado (30–40° en el sano), 23 h/día por 3 meses y luego noches y siestas (12–14 h/día) hasta los 4–5 años."),
                card(7, "¿Cuál es la causa número uno de recidiva en el PEVAC tratado con Ponseti?", "El incumplimiento familiar en el uso de la férula de abducción nocturna."),
                card(8, "¿Cuál es el tratamiento quirúrgico de elección para la supinación dinámica recidivante en un niño >2.5–3 años con PEVAC?", "Repetir yesos de Ponseti hasta recuperar flexibilidad y realizar transferencia completa del tendón tibial anterior (ATTT) a la tercera cuña (cuneiforme lateral)."),
                card(9, "¿Por qué el yeso de Ponseti siempre debe ser inguinopédico (por encima de la rodilla a 90°)?", "Porque un yeso corto se resbala y no controla la rotación externa del pie ni la abducción bajo el astrágalo."),
                card(10, "¿Qué caracteriza clínicamente al PEVAC atípico o complejo?", "Pie corto y regordete, pliegue plantar transversal profundo, primer metatarsiano corto e hiperextendido y equino rígido severo (requiere modificación de Ponseti)."),
                card(11, "¿Cómo se diferencia el metatarso aducto simple del PEVAC en un recién nacido?", "En el metatarso aducto la deformidad se limita a aducción del antepié, mientras el retropié es neutro/valgo y la dorsiflexión del tobillo es completamente normal."),
                card(12, "¿Qué proyección confirma el astrágalo vertical congénito y cuál es su técnica moderna de manejo?", "Radiografía lateral en flexión plantar máxima forzada (el astrágalo permanece vertical sin alinearse al 1.º MTT); se trata con método de Dobbs ('Ponseti inverso')."),
            ],
            "preguntas": [
                preg(1, "En el primer yeso de Ponseti de un recién nacido de 10 días con PEVAC idiopático, ¿qué maniobra corrige correctamente el primer componente de la deformidad?", [
                    ("Supinar y elevar el primer metatarsiano para corregir el cavo y alinear el antepié con el retropié.", True, "Correcto: el primer paso en C-A-V-E es corregir el cavo supinando el primer radio."),
                    ("Pronar forzadamente el antepié para bajar el borde medial del pie.", False, "Pronar el antepié empeora el cavo y bloquea la articulación mediotarsiana."),
                    ("Forzar dorsiflexión máxima del tobillo desde el primer yeso.", False, "Forzar el equino antes de desrotar el calcáneo produce pie en mecedora."),
                    ("Realizar liberación posteromedial abierta en quirófano al mes de vida.", False, "La cirugía articular extensa de primera línea está proscrita por causar pies rígidos y artrósicos."),
                ]),
                preg(2, "Durante el tercer yeso de Ponseti para corregir el aducto y el varo, ¿dónde debes colocar el pulgar de contrapresión como fulcro?", [
                    ("Sobre la cara lateral de la cabeza del astrágalo (justo anterior al maléolo lateral).", True, "Correcto: fijar la cabeza astragalina permite que el escafoides, cuboides y calcáneo roten libremente en abducción corrigiendo el varo."),
                    ("Sobre la articulación calcaneocuboidea.", False, "Ese es el clásico error de Kite que bloquea el movimiento subtalar del calcáneo."),
                    ("Directamente sobre la tuberosidad posterior del calcáneo empujando hacia arriba.", False, "No desrota el mediopié y favorece un quiebre en mecedora."),
                    ("Sobre la base del quinto metatarsiano.", False, "No estabiliza el astrágalo y genera presión dolorosa lateral."),
                ]),
                preg(3, "Un lactante con PEVAC bilateral completó 5 yesos semanales logrando 65° de abducción y corrección completa del varo, pero la dorsiflexión del tobillo llega solo a 0°. ¿Cuál es el siguiente paso?", [
                    ("Realizar tenotomía percutánea completa del tendón de Aquiles (abordaje medial) seguida de un yeso inguinopédico por 3 semanas en abducción y dorsiflexión.", True, "Correcto: el 85–90% requieren tenotomía percutánea una vez completada la abducción, con 3 semanas de yeso para regeneración tendinosa."),
                    ("Forzar la dorsiflexión en 4 yesos adicionales sin tenotomía.", False, "Forzar un Aquiles estructuralmente acortado produce pie en mecedora."),
                    ("Suspender los yesos y colocar de inmediato zapatos ortopédicos convencionales.", False, "Dejar el equino sin corregir conduce a recidiva inmediata y marcha de puntillas."),
                    ("Realizar transferencia del tendón tibial anterior a los 2 meses de edad.", False, "La ATTT solo se realiza en recidivas dinámicas después de los 2.5–3 años cuando osifica la tercera cuña."),
                ]),
                preg(4, "Al finalizar el yeso post-tenotomía de un PEVAC unilateral izquierdo, los padres preguntan cómo debe configurarse y cuánto tiempo usará la férula de abducción (FAB). ¿Cuál es la indicación correcta?", [
                    ("Pie izquierdo a 60–70° y sano a 30–40° de rotación externa; 23 h/día por 3 meses y después noches y siestas hasta los 4–5 años.", True, "Correcto: el apego riguroso a este esquema es el principal determinante contra las recidivas."),
                    ("Ambos pies a 0° neutros solo 6 horas nocturnas durante 6 meses.", False, "Rotación neutra y duración corta garantizan recaída superior al 80%."),
                    ("Usar solo una bota en el pie afectado sin barra conectora.", False, "Una bota unilateral sin barra no mantiene la rotación externa y fracasa siempre."),
                    ("No necesita férula si la tenotomía fue exitosa.", False, "Sin férula de mantenimiento la tasa de recidiva supera el 80%."),
                ]),
                preg(5, "Un niño de 3 años y medio tratado al nacer con Ponseti acude por recidiva: al caminar mete la punta del pie y supina dinámicamente el borde interno durante la fase de balanceo, con ligera pérdida de dorsiflexión. Tras recuperar la flexibilidad con 3 yesos semanales, ¿cuál es el procedimiento quirúrgico de elección?", [
                    ("Transferencia completa del tendón tibial anterior (ATTT) a la tercera cuña (cuneiforme lateral).", True, "Correcto: reequilibra la fuerza supinadora dominante en niños >2.5–3 años sin dañar las articulaciones tarsales."),
                    ("Triple artrodesis del tarso.", False, "La triple artrodesis es un procedimiento de salvamento solo para adolescentes mayores (>10–12 años) con deformidad rígida dolorosa."),
                    ("Tenotomía aislada de los tendones peroneos.", False, "Los peroneos son débiles en PEVAC; seccionarlos empeoraría drásticamente la deformidad."),
                    ("Talectomía bilateral.", False, "Solo se reserva para casos sindrómicos rígidos extremos como artrogriposis severa refractaria."),
                ]),
                preg(6, "Los padres de un lactante en su segundo yeso de Ponseti te llaman preocupados porque los dedos del pie 'se metieron hacia adentro del yeso y ya casi no se ven'. ¿Qué debes indicarles?", [
                    ("Acudir de inmediato para retirar el yeso deslizado, revisar la piel del talón y volver a colocar un yeso nuevo bien moldeado.", True, "Correcto: un yeso resbalado comprime el dorso del pie y el talón causando úlceras por presión y favorece un PEVAC complejo iatrogénico."),
                    ("Esperar tranquilos 5 días hasta su cita normal de cambio semanal.", False, "Cinco días con un yeso deslizado producen necrosis cutánea severa."),
                    ("Cortar con tijeras caseras la parte superior del yeso y dejar el pie suelto 4 días.", False, "Dejar el pie sin yeso varios días provoca pérdida inmediata de corrección."),
                    ("Poner crema hidratante dentro del yeso con un hisopo.", False, "No corrige el deslizamiento y macera la piel."),
                ]),
                preg(7, "Un recién nacido presenta pies con la planta rígida en forma de balancín convexo (pie plano convexo rígido). La radiografía lateral en flexión plantar máxima forzada muestra el astrágalo alineado casi verticalmente sin reducirse frente al primer metatarsiano. ¿Qué diagnóstico y tratamiento moderno corresponden?", [
                    ("Astrágalo vertical congénito; manipulación con yesos seriados de Dobbs ('Ponseti inverso') seguida de fijación percutánea astragaloescafoidea y tenotomía de Aquiles.", True, "Correcto: la persistencia vertical del astrágalo en flexión plantar forzada confirma astrágalo vertical congénito y el método de Dobbs es el estándar."),
                    ("Pie talo valgo postural benigno; observación sin tratamiento.", False, "El pie talo valgo postural es completamente flexible y corrige en flexión plantar."),
                    ("Metatarso aducto simple; plantillas rígidas.", False, "El metatarso aducto no presenta planta convexa ni luxación dorsal del escafoides."),
                    ("PEVAC idiopático típico; férula de Pavlik.", False, "Es la deformidad opuesta al PEVAC y el Pavlik es para DDC."),
                ]),
                preg(8, "¿Qué exploración adicional es obligatoria en todo recién nacido que consulta por PEVAC o pie talo valgo?", [
                    ("Exploración completa de caderas, columna vertebral y resto de articulaciones para descartar causas neurogénicas o sindrómicas.", True, "Correcto: permite distinguir PEVAC idiopático de mielomeningocele, artrogriposis o síndromes genéticos y descartar patología de cadera."),
                    ("Biopsia muscular del gastrocnemio de rutina.", False, "Completamente innecesaria."),
                    ("Resonancia magnética del pie bajo anestesia general antes del primer yeso.", False, "El diagnóstico del PEVAC es estrictamente clínico y no requiere RM ni radiografías iniciales."),
                    ("Arteriografía del miembro inferior.", False, "Solo se estudia vascularidad si existe compromiso isquémico o anomalía congénita vascular evidente."),
                ]),
            ],
            "caso": {
                "titulo": "Recién nacido de 14 días con PEVAC bilateral idiopático",
                "intro": "Acuden padres jóvenes con su bebé de 14 días diagnosticado al nacer con PEVAC bilateral. La exploración de columna, caderas y extremidades superiores es normal; ambos pies son rígidos con puntuación de Pirani de 5.5.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Inicias el método de Ponseti ese mismo día. ¿Qué maniobra exacta ejecutas en el primer yeso y qué tipo de yeso colocas?",
                        "opciones": [
                            {"t": "Corregir primero el cavo supinando suavemente el primer metatarsiano y aplicar yesos inguinopédicos con rodilla a 90 grados.", "ok": True, "next": "n2", "fb": "Exacto: el orden C-A-V-E inicia siempre elevando el primer radio en un yeso por encima de la rodilla."},
                            {"t": "Pronar el antepié y forzar dorsiflexión en una bota corta de yeso debajo de la rodilla.", "ok": False, "next": "n1", "fb": "Pronar empeora el cavo, forzar dorsiflexión crea pie en mecedora y la bota corta se desliza."},
                            {"t": "Esperar hasta los 6 meses de edad para empezar yesos cuando el pie sea más grande.", "ok": False, "next": "n1", "fb": "Retrasar el inicio pierde la elasticidad óptima neonatal y prolonga innecesariamente el proceso."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Tras cinco yesos semanales abduciendo con fulcro sobre la cabeza lateral del astrágalo, ambos pies logran 65° de abducción y el varo del talón desapareció, pero persiste equino rígido (dorsiflexión -5°). ¿Cuál es el paso siguiente?",
                        "opciones": [
                            {"t": "Realizar tenotomía percutánea completa de ambos tendones de Aquiles por borde medial y colocar yesos inguinopédicos en 65–70° abducción y 15° dorsiflexión por 3 semanas.", "ok": True, "next": "n3", "fb": "Correcto: el equino residual rígido tras abducción completa se resuelve limpia y seguramente con tenotomía percutánea."},
                            {"t": "Aplicar cuatro yesos forzando el tobillo hacia arriba sin tocar el tendón.", "ok": False, "next": "n2", "fb": "Generaría un pie en mecedora iatrogénico."},
                            {"t": "Realizar liberación posteromedial abierta de todas las articulaciones del tarso.", "ok": False, "next": "n2", "fb": "Sobretratamiento destructivo en un pie que respondió perfectamente a Ponseti."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "A las 3 semanas retiras los yesos con ambos pies plantígrados y 20° de dorsiflexión. Los padres dicen que 'como ya quedaron derechitos, quizá no necesiten la barra nocturna'. ¿Qué les explicas?",
                        "opciones": [
                            {"t": "Sin la férula de abducción (23 h/día x 3 meses y luego noches/siestas hasta los 4–5 años), el riesgo de recidiva supera el 80%; la férula es indispensable para conservar la corrección.", "ok": True, "next": "fin", "fb": "Excelente: la educación clara sobre la fase de mantenimiento es el paso que asegura el éxito definitivo."},
                            {"t": "Tienen razón, basta con usar tenis rígidos de bota alta durante el día.", "ok": False, "next": "n3", "fb": "Los zapatos convencionales u ortopédicos no mantienen la rotación externa y conducen a recidiva."},
                            {"t": "Con usar la barra solo 2 semanas es suficiente.", "ok": False, "next": "n3", "fb": "La tendencia retráctil persiste hasta los 4–5 años de edad."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: aplicaste la secuencia C-A-V-E con fulcro astragalino exacto, ejecutaste la tenotomía en el momento oportuno y aseguraste el apego familiar a la férula de abducción.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Arrancamos Ortopedia Pediátrica dos con una de las mayores historias de éxito de nuestra especialidad: el pie equinovaro aducto congénito. Hoy vamos a dominar cada detalle biomecánico del método de Ponseti para que nunca cometas el error de Kite, nunca produzcas un pie en mecedora y sepas resolver desde un pie complejo hasta una recidiva dinámica.",
                "puentes": [
                    "Empecemos entendiendo los cuatro componentes C-A-V-E, la escala de Pirani y cómo descartar causas sindrómicas o neurogénicas.",
                    "Entremos al corazón del método de Ponseti: supinar el primer radio en el primer yeso y apoyar el pulgar en la cabeza del astrágalo.",
                    "Ahora revisemos por qué el equino siempre va al final y cómo hacer una tenotomía percutánea segura del tendón de Aquiles.",
                    "Pasemos a la fase donde se ganan o se pierden los resultados: la férula de abducción hasta los cinco años y la transferencia del tibial anterior en recidivas.",
                    "Veamos el PEVAC atípico o complejo, los casos sindrómicos y por qué abandonamos las liberaciones extensas de primera línea.",
                    "Comparemos en el cunero el PEVAC frente al metatarso aducto, el talo valgo postural y el astrágalo vertical congénito.",
                    "Cerremos con las reglas prácticas de seguridad del yeso semanal y la comunicación efectiva con los padres.",
                ],
                "cierre": "Excelente dominio del PEVAC. Recuerda siempre: C-A-V-E en orden estricto, fulcro en la cabeza del astrágalo, tenotomía solo tras 60–70° de abducción y barra nocturna hasta los 4–5 años. En la próxima clase abordaremos las alteraciones torsionales y angulares de miembros inferiores.",
            },
        },

        # =====================================================================
        # TEMA 2: Alteraciones torsionales y angulares de miembros inferiores
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped2-torsion-angular",
            "titulo": "Alteraciones torsionales y angulares de miembros inferiores",
            "anio": "R2",
            "bloque": 4,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Perfil de Staheli, curva Salenius-Vankka y enfermedad de Blount",
            "minutos": 18,
            "preguntaInicial": "Un niño de 3 años y medio consulta porque 'mete los pies al caminar y se sienta en W', y otro niño de 2 años y medio con obesidad tiene piernas arqueadas con ángulo metafisodiafisario de 19°: ¿cuál se observa y cuál requiere tratamiento activo hoy?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "Más de la mitad de las consultas de ortopedia pediátrica externa se deben a padres preocupados porque su hijo 'mete las puntas al caminar' o tiene 'las piernas chuecas'. La labor más valiosa del R2 consiste en separar con rigor cuantitativo —usando el perfil rotacional de Staheli y la curva angular de Salenius-Vankka— las variantes fisiológicas benignas que corrigen solas de las patologías progresivas como la enfermedad de Blount o el raquitismo.",
                "secciones": [
                    {
                        "titulo": "Perfil rotacional de Staheli: evaluación sistemática del niño que mete los pies",
                        "rotulos": [
                            "Los cuatro parámetros de Staheli en decúbito prono y marcha",
                            "Causa de marcha en intrarrotación según la edad del niño",
                            "Por qué zapatos ortopédicos, mangueras y plantillas NO corrigen la torsión",
                        ],
                        "puntos": [
                            "El perfil rotacional de Lynn Staheli permite localizar en tres minutos de consultorio el nivel anatómico exacto de cualquier marcha en intrarrotación ('intoeing') o extrarrotación ('outtoeing') sin necesidad de radiografías ni tomografías. Consta de cuatro mediciones reproducibles: primera, el ángulo de progresión del pie (FPA) observando al niño caminar (normal de -5° a +20°, es decir ligeramente hacia afuera); segunda, la rotación de caderas en decúbito prono con rodillas a 90° (rotación interna normal <70° y rotación externa >20°; una rotación interna >70–80° con rotación externa limitada demuestra anteversión femoral aumentada); tercera, el ángulo muslo-pie (TFA) en prono (eje del muslo frente al eje del pie; normal de -5° a +30°; un valor negativo indica torsión tibial interna); y cuarta, el contorno del borde lateral del pie y la línea bisectriz del talón (normalmente cruza entre el segundo y tercer dedo; si pasa lateral al tercer dedo demuestra metatarso aducto).",
                            "La causa dominante de 'intoeing' cambia ordenadamente con la edad del paciente: en menores de 1 año predomina el metatarso aducto (por posición intrauterina); entre 1 y 3 años predomina la torsión tibial interna (el niño empieza a caminar metiendo las puntas con TFA negativo); y entre 3 y 7 años predomina la anteversión femoral excesiva (típica de niñas que se sientan cómodamente en posición de 'W' y corren 'batiendo huevos' con las piernas). La inmensa mayoría de los tres cuadros son variantes fisiológicas con resolución espontánea casi total antes de los 8 a 10 años sin dejar secuelas artrósicas ni deportivas.",
                            "Múltiples ensayos clínicos controlados han demostrado de manera definitiva que los zapatos ortopédicos rígidos, las cuñas, las plantillas desrotadoras, los cables torsionales y las barras nocturnas NO modifican la historia natural de la torsión tibial interna ni de la anteversión femoral; únicamente generan incomodidad, costo económico y estigma psicológico. Por ello el tratamiento es tranquilizar a los padres con datos objetivos, medir y documentar el perfil de Staheli en el expediente, y reservar la osteotomía desrotadora exclusivamente para niños mayores de 8–10 años con deformidad severa incapacitante (ejemplo: anteversión con RI >85° y RE <10° o torsión tibial severa con tropiezos constantes).",
                        ],
                        "figura": fig_svg("r2-ped2-rotacion-blount", "Perfil rotacional de Staheli, evolución angular fisiológica y criterios diferenciales de enfermedad de Blount."),
                    },
                    {
                        "titulo": "Síndrome de malalineamiento miserable y extrarrotación (outtoeing)",
                        "rotulos": [
                            "Definición y clínica del síndrome de malalineamiento miserable",
                            "Causas fisiológicas y patológicas de marcha en extrarrotación",
                            "Cuándo solicitar perfil torsional por tomografía computarizada",
                        ],
                        "puntos": [
                            "Existe un patrón torsional combinado especial que suele debutar en la adolescencia con dolor anterior de rodilla o inestabilidad patelofemoral refractaria a fisioterapia: el síndrome de malalineamiento miserable ('miserable malalignment'). Combina una anteversión femoral excesiva (rodillas que miran hacia adentro o 'rótulas bizcas' al pararse con los pies juntos) compensada distalmente por una torsión tibial externa exagerada (pies que apuntan hacia adelante o afuera), generando un ángulo Q dinámico muy elevado que sobrecarga la articulación patelofemoral. Cuando el dolor incapacitante persiste tras rehabilitación formal en el adolescente maduro, puede requerir osteotomía desrotadora doble (femoral y tibial).",
                            "En el extremo opuesto, la marcha en extrarrotación ('outtoeing') en bebés que recién inician la marcha casi siempre se debe a contractura fisiológica en rotación externa de la cadera por posición intrauterina (resuelve en meses al caminar). Sin embargo, en el niño mayor o adolescente una extrarrotación nueva o asimétrica es una BANDERA ROJA que obliga a descartar epifisiolistesis femoral proximal (SCFE), pie plano severo o torsión tibial externa excesiva.",
                            "La tomografía computarizada rotacional (cortes rápidos en cuello femoral, cóndilos femorales, meseta tibial y eje bimaleolar) NO se solicita para evaluar variantes normales de consultorio; se reserva estrictamente para la planificación preoperatoria de una osteotomía desrotadora o ante inestabilidad rotuliana compleja.",
                        ],
                        "figura": fig_svg("r2-ped2-algoritmo-marcha", "Filtro clínico en consulta pediátrica: simetría, dolor, rigidez y progresión para distinguir variantes normales de patología."),
                    },
                    {
                        "titulo": "Evolución angular fisiológica de la rodilla: curva de Salenius y Vankka",
                        "rotulos": [
                            "Genu varo (<2 años) -> Neutro (18–24 m) -> Genu valgo (3–4 años) -> Adulto (7 años)",
                            "Diferencia entre genu varo fisiológico y patológico",
                            "Evaluación del niño con genu valgo y causas sistémicas (raquitismo)",
                        ],
                        "puntos": [
                            "El eje mecánico coronal de los miembros inferiores experimenta una metamorfosis fisiológica completamente predecible descrita clásicamente por Salenius y Vankka: al nacer todos los lactantes tienen un genu varo fisiológico de 10 a 15 grados; al comenzar la marcha el varo se endereza progresivamente hasta alcanzar un eje neutro alrededor de los 18 a 24 meses; luego sobrecorrige fisiológicamente hacia un genu valgo que alcanza su pico máximo (10–15 grados) entre los 3 y 4 años de edad; y finalmente se atenúa hasta estabilizarse en el valgo adulto definitivo de 5 a 7 grados alrededor de los 7 años.",
                            "El genu varo fisiológico es siempre simétrico, indoloro, en niños menores de 2 años con estatura normal, y muestra un arqueamiento suave distribuido en todo el fémur y la tibia sin angulación aguda metafisaria; en la exploración clínica la distancia intercondílea (DIC) suele ser menor de 5–6 cm y disminuye con los meses. Por el contrario, sospecha genu varo PATOLÓGICO si persiste o progresa después de los 2 a 2.5 años, si es unilateral o marcadamente asimétrico, si presenta empuje lateral ('lateral thrust') al caminar, o si el niño tiene talla baja (percentil <5).",
                            "Ante un niño con genu varo o valgo patológico bilateral con talla baja, solicita de inmediato un perfil bioquímico de raquitismo (calcio, fósforo, fosfatasa alcalina, PTH y 25-OH vitamina D) junto con radiografías de muñeca y rodilla buscando fisis ensanchadas y metáfisis en copa deshilachadas (raquitismo carencial o raquitismo hipofosfatémico ligado al X, que exige tratamiento médico con vitamina D/fosfato o burosumab antes de cualquier cirugía ósea para evitar recurrencia).",
                        ],
                        "figura": fig_svg("r2-ped2-rotacion-blount", "Cronología normal del eje femorotibial de Salenius-Vankka frente a desviaciones patológicas."),
                        "ejercicio": {
                            "pregunta": "Una niña sana de 3 años y medio acude porque sus padres notan que 'choca las rodillas al correr' (genu valgo simétrico de 12°, distancia intermaleolar 5 cm, indoloro, estatura percentil 55). ¿Qué estudio y tratamiento indicas?",
                            "respuesta": "Se encuentra exactamente en el pico fisiológico de genu valgo de la curva de Salenius-Vankka (3–4 años). No requiere radiografías ni plantillas; basta tranquilizar a los padres y reevaluar en 6–12 meses confirmando mejoría progresiva.",
                        },
                    },
                    {
                        "titulo": "Enfermedad de Blount (tibia vara): infantil frente a adolescente",
                        "rotulos": [
                            "Fisiopatología por ley de Hueter-Volkmann y los dos subtipos clínicos",
                            "Ángulo metafisodiafisario de Levine-Drennan (MDA) y estadios de Langenskiöld",
                            "Algoritmo terapéutico: ortesis KAFO, osteotomía antes de los 4 años y crecimiento guiado",
                        ],
                        "puntos": [
                            "La enfermedad de Blount (tibia vara) es un trastorno del crecimiento de la porción posteromedial de la fisis tibial proximal causado por compresión mecánica repetitiva excesiva (ley de Hueter-Volkmann) que inhibe la osificación endocondral medial, generando un círculo vicioso de varo progresivo, procurvatum y torsión tibial interna. Se divide en dos entidades bien diferenciadas: el Blount infantil o de inicio temprano (menores de 4 años, asociado a marcha muy precoz antes de los 10 meses, obesidad, ascendencia afroamericana/hispana y frecuentemente bilateral en 50–80%) y el Blount de inicio tardío o adolescente (mayores de 10 años, típicamente varones con obesidad severa, con mayor frecuencia unilateral y menor depresión epifisaria).",
                            "La herramienta radiográfica clave para distinguir un genu varo fisiológico de un Blount infantil incipiente en niños de 18 a 30 meses es el ángulo metafisodiafisario de Levine-Drennan (MDA, entre una línea perpendicular al eje lateral de la diáfisis tibial y la línea que une los picos metafisarios proximales): un MDA menor de 11 grados indica genu varo fisiológico (observar); entre 11 y 16 grados es zona gris que exige vigilancia estrecha cada 4–6 meses; y un MDA mayor de 16 grados (especialmente con relación epifisodiafisaria femoral/tibial alterada y pico metafisario medial en 'pico de loro') predice con >95% de certeza progresión a enfermedad de Blount. La evolución radiográfica se estadifica en los 6 grados de Langenskiöld (I–II reversibles, III–IV depresión metafisaria medial en escalón, V–VI barra fisaria ósea medial definitiva).",
                            "El tratamiento del Blount infantil depende de la edad y del estadio de Langenskiöld: en menores de 3 años en estadios I–II puede indicarse una ortesis larga valguizante (KAFO) diurna durante un año; sin embargo, si no corrige, si llega en estadio III o superior, o si el niño se acerca a los 4 años, el tratamiento de elección es la osteotomía tibial proximal valguizante y desrotadora (hipercorrigiendo intencionadamente a 5–10° de valgo antes de los 4 años, lo que logra curación definitiva en >85% con mínima recurrencia; operar después de los 4 años multiplica las recaídas). En estadios V–VI con barra medial se requiere resección de barra o elevación de meseta medial más fijador externo circular. En el Blount adolescente el crecimiento guiado lateral (hemiepifisiodesis lateral con placa en ocho) es la primera opción si existe suficiente crecimiento remanente, o bien corrección aguda/gradual con fijador hexápodo en adolescentes obesos severos.",
                        ],
                        "figura": fig_svg("r2-ped2-rotacion-blount", "Diagnóstico cuantitativo de enfermedad de Blount con el ángulo de Levine-Drennan (>16°) y estrategia por edad."),
                    },
                    {
                        "titulo": "Crecimiento guiado (hemiepifisiodesis temporal) en deformidades angulares",
                        "rotulos": [
                            "Principio mecánico de la placa con banda de tensión (placa en 8)",
                            "Indicaciones ideales en genu valgo persistente y Blount adolescente",
                            "Cálculo de tiempo de corrección y vigilancia del efecto rebote",
                        ],
                        "puntos": [
                            "El crecimiento guiado mediante hemiepifisiodesis temporal con placa extraperióstica de dos tornillos ('placa en ocho' o tension-band plate) revolucionó la ortopedia infantil al sustituir numerosas osteotomías mayores por un procedimiento ambulatorio de 30 minutos con mínima morbilidad y apoyo inmediato. Colocada en el lado CONVEXO de la deformidad (lado medial en genu valgo; lado lateral en genu varo) sin lesionar el periostio ni el anillo de LaCroix, actúa como una bisagra extrafisaria que frena el lado convexo mientras el lado cóncavo sigue creciendo libremente, enderezando el eje mecánico aproximadamente a razón de 0.7 a 1 grado por mes en fémur distal y 0.5 grados por mes en tibia proximal.",
                            "Sus indicaciones clásicas son el genu valgo idiopático persistente sintomático en niños mayores de 8–10 años (distancia intermaleolar >8–10 cm o eje mecánico cruzando el cuadrante lateral externo en telemetría de miembros inferiores en bipedestación), deformidades angulares tras trauma o raquitismo ya compensado metabólicamente y Blount adolescente. Para que funcione el paciente debe conservar al menos 12 a 24 meses de crecimiento fisario abierto.",
                            "Exige control clínico y telemetría cada 3 a 4 meses para retirar la placa exactamente al neutralizar el eje mecánico (o con una leve sobrecorrección de 2–3° en niños pequeños para compensar el ligero 'fenómeno de rebote' tras el retiro) evitando jamás producir una sobrecorrección inversa iatrogénica.",
                        ],
                        "figura": fig_png("inf-nb3-tibia-clavo", "Alineación del eje mecánico desde la cabeza femoral hasta el centro del tobillo en la telemetría de miembros inferiores."),
                    },
                    {
                        "titulo": "Telemetría de miembros inferiores, análisis del eje mecánico y CORA",
                        "rotulos": [
                            "Eje mecánico (MAD), ángulos mLDFA y mMPTA normales",
                            "Identificación del centro de rotación de la angulación (CORA)",
                            "Arqueamiento congénito de tibia: posteromedial benigno frente a anterolateral grave",
                        ],
                        "puntos": [
                            "Antes de realizar cualquier hemiepifisiodesis u osteotomía en un niño mayor, solicita una telemetría panorámica de miembros inferiores en bipedestación con las rótulas mirando estrictamente al frente (para evitar falsos varos o valgos por rotación). Traza la línea del eje mecánico desde el centro de la cabeza femoral al centro del tobillo (debe cruzar el centro de la rodilla con desviación media de ~8 mm medial); luego mide el ángulo femoral distal lateral mecánico (mLDFA, normal 87° ± 2°) y el ángulo tibial proximal medial mecánico (mMPTA, normal 87° ± 2°) para saber con precisión si la deformidad proviene del fémur, de la tibia o de ambos, localizando así el CORA (Centro de Rotación de la Angulación).",
                            "En lactantes con arqueamiento congénito de la tibia, la dirección del ápice de la curva separa de inmediato un cuadro benigno de uno sumamente complejo: el arqueamiento POSTEROMEDIAL congénito (asociado a pie talo valgo) es benigno, remodela espontáneamente la angulación aunque suele dejar una discrepancia de longitud de 2–4 cm manejable en la infancia; en cambio, el arqueamiento ANTEROLATERAL congénito se asocia hasta en el 50% a neurofibromatosis tipo 1 (NF1) y precede a la temida pseudoartrosis congénita de tibia (fractura patológica refractaria que exige protección temprana con ortesis rígida y técnicas reconstructivas especializadas).",
                            "Por último, recuerda el arqueamiento anteromedial asociado a hemimelia peronea (la deficiencia longitudinal más común de los huesos largos, que cursa con ausencia parcial/total del peroné, pie equinovalgo, ausencia de radios laterales y acortamiento femoral/tibial).",
                        ],
                        "figura": fig_svg("r2-ped2-algoritmo-marcha", "Análisis sistemático del eje mecánico, dirección del arqueamiento tibial y crecimiento guiado."),
                        "ejercicio": {
                            "pregunta": "Un lactante de 3 meses presenta arqueamiento congénito de la tibia izquierda con el vértice apuntando hacia ANTEROLATERAL y varias manchas café con leche en el tronco. ¿Cuál es la asociación genética y la complicación ortopédica más temida?",
                            "respuesta": "Neurofibromatosis tipo 1 (NF1) y evolución a pseudoartrosis congénita de tibia (fractura patológica sumamente difícil de consolidar; requiere protección inmediata con ortesis rígida tipo clamshell).",
                        },
                    },
                    {
                        "titulo": "Resumen de consultorio: decisiones rápidas en torsión y eje pediátrico",
                        "rotulos": [
                            "Cuándo pedir radiografías y cuándo basta la exploración física",
                            "Checklist del R2 para explicar historia natural a padres ansiosos",
                            "Indicaciones quirúrgicas reales en torsión y deformidad angular",
                        ],
                        "puntos": [
                            "No irradies innecesariamente a niños sanos con variantes fisiológicas: el metatarso aducto flexible, la torsión tibial interna de 1–3 años, la anteversión femoral de 3–7 años, el genu varo simétrico en menores de 2 años y el genu valgo simétrico a los 3–4 años se diagnostican y siguen EXCLUSIVAMENTE con exploración física y medición periódica en el expediente.",
                            "Solicita telemetría AP en bipedestación y perfil metabólico óseo ante cualquiera de las cuatro alertas: asimetría unilateral evidente, genu varo que persiste o progresa después de los 2–2.5 años, genu valgo severo persistente después de los 7–8 años o talla baja desproporcionada.",
                            "Comparte siempre un dibujo sencillo de la curva de Salenius-Vankka o del perfil de Staheli con los padres y programa una foto/medición clínica comparativa en 6 meses: ver el progreso objetivo evita que la familia gaste dinero en zapatos ortopédicos inútiles y garantiza detectar a tiempo cualquier caso verdadero de Blount o raquitismo.",
                        ],
                        "figura": fig_png("bases-nb3-remodelacion", "Remodelación fisiológica del eje óseo pediátrico y vigilancia clínica seriada frente a intervenciones innecesarias."),
                    },
                ],
                "guias": [
                    {"nombre": "Staheli LT — Rotational Problems in Children (JBJS Review)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/8314842/"},
                    {"nombre": "PubMed — Guided Growth With Tension-Band Plates for Angular Deformities in Children", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32379129/"},
                    {"nombre": "PMC — Infantile and Adolescent Blount Disease: Diagnosis and Treatment Review", "anio": 2021, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8340035/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuáles son las tres causas fisiológicas más frecuentes de marcha en intrarrotación ('intoeing') según la edad?", "<1 año: metatarso aducto; 1–3 años: torsión tibial interna; 3–7 años: anteversión femoral excesiva."),
                card(2, "¿Qué cuatro parámetros componen el perfil rotacional de Staheli?", "Ángulo de progresión del pie (FPA), rotación interna/externa de cadera en prono, ángulo muslo-pie (TFA) y línea bisectriz del talón."),
                card(3, "¿Sirven los zapatos ortopédicos, plantillas o barras nocturnas para corregir la torsión tibial interna o la anteversión femoral?", "NO; ensayos clínicos controlados demuestran que no modifican la historia natural benigna y son innecesarios."),
                card(4, "¿Qué componentes conforman el síndrome de malalineamiento miserable?", "Anteversión femoral aumentada ('rótulas bizcas') combinada con torsión tibial externa compensatoria, causando dolor patelofemoral en adolescentes."),
                card(5, "Describe la secuencia normal del eje coronal de la rodilla según Salenius y Vankka.", "Genu varo (<2 años) → eje neutro (18–24 meses) → pico de genu valgo (3–4 años) → valgo adulto de 5–7° (a los 7 años)."),
                card(6, "¿Cómo se interpreta el ángulo metafisodiafisario de Levine-Drennan (MDA) para diferenciar genu varo fisiológico de enfermedad de Blount?", "MDA <11°: genu varo fisiológico; 11–16°: zona gris (vigilar); >16°: alta probabilidad (>95%) de enfermedad de Blount infantil."),
                card(7, "¿Qué ley biomecánica explica la progresión de la enfermedad de Blount?", "La ley de Hueter-Volkmann: la compresión asimétrica excesiva sobre la fisis tibial posteromedial frena su crecimiento agravando el varo."),
                card(8, "¿Antes de qué edad conviene realizar la osteotomía tibial valguizante en el Blount infantil refractario para minimizar recurrencia?", "Antes de los 4 años de edad (y antes del estadio IV de Langenskiöld), hipercorrigiendo a ligero valgo de 5–10°."),
                card(9, "¿En qué lado de la deformidad se coloca la placa en 8 para crecimiento guiado (hemiepifisiodesis temporal)?", "En el lado CONVEXO (lado medial en genu valgo; lado lateral en genu varo) para frenar esa mitad mientras crece la contraria."),
                card(10, "¿Qué valores normales tienen los ángulos mLDFA y mMPTA en una telemetría de miembros inferiores?", "Ambos miden normalmente 87° ± 2° (rango 85–90°), permitiendo identificar si la deformidad proviene del fémur o de la tibia."),
                card(11, "¿Cuál es la diferencia pronóstica entre el arqueamiento congénito posteromedial y el anterolateral de la tibia?", "El posteromedial es benigno (remodela la angulación pero deja discrepancia de longitud); el anterolateral se asocia a NF1 y a pseudoartrosis congénita de tibia."),
                card(12, "¿Qué perfil bioquímico debe pedirse ante un genu varo o valgo patológico bilateral con talla baja?", "Perfil de raquitismo: calcio, fósforo, fosfatasa alcalina, PTH y 25-OH vitamina D (además de Rx de muñeca/rodilla)."),
            ],
            "preguntas": [
                preg(1, "Una niña sana de 4 años consulta porque mete las puntas de los pies al correr y siempre se sienta en posición de 'W'. En el perfil de Staheli en prono tiene rotación interna de cadera de 80°, rotación externa de 15°, ángulo muslo-pie de +10° y borde plantar recto. ¿Cuál es el diagnóstico y tratamiento?", [
                    ("Anteversión femoral fisiológica; tranquilizar a los padres y observar sin zapatos especiales ni férulas.", True, "Correcto: RI >70° con RE disminuida y TFA normal entre 3–7 años es el patrón clásico de anteversión femoral que resuelve espontáneamente hacia los 8–10 años."),
                    ("Torsión tibial interna severa; barra nocturna de Denis Browne durante 2 años.", False, "El ángulo muslo-pie (+10°) es normal y las barras nocturnas no corrigen la torsión fisiológica."),
                    ("Displasia del desarrollo de la cadera bilateral; osteotomía pélvica.", False, "No hay limitación de abducción ni signos de luxación."),
                    ("Osteotomía desrotadora femoral bilateral inmediata a los 4 años.", False, "La cirugía torsional jamás se indica antes de los 8–10 años y solo en casos severos incapacitantes."),
                ]),
                preg(2, "Un niño de 2 años y 4 meses con obesidad (que caminó desde los 9 meses) acude por piernas muy arqueadas que empeoraron en los últimos 6 meses con empuje lateral al caminar. La radiografía AP en bipedestación muestra fragmentación metafisaria tibial medial y ángulo metafisodiafisario (MDA) de 19 grados. ¿Cuál es el diagnóstico?", [
                    ("Enfermedad de Blount infantil (tibia vara).", True, "Correcto: edad >2 años con progresión, obesidad, marcha precoz, lateral thrust y MDA >16° confirman enfermedad de Blount."),
                    ("Genu varo fisiológico normal de la infancia.", False, "El genu varo fisiológico mejora hacia los 18–24 meses y tiene MDA <11°."),
                    ("Fenómeno de Cozen.", False, "Cozen causa valgo progresivo tras una fractura metafisaria tibial, no varo."),
                    ("Hemimelia peronea.", False, "La hemimelia peronea cursa con ausencia del peroné y pie en valgo."),
                ]),
                preg(3, "Una niña de 3 años y 6 meses con enfermedad de Blount infantil en estadio III de Langenskiöld no respondió a la ortesis y mantiene 20° de varo tibial proximal. ¿Cuál es el tratamiento quirúrgico de elección?", [
                    ("Osteotomía tibial proximal valguizante y desrotadora antes de los 4 años (hipercorrigiendo ligeramente a valgo).", True, "Correcto: operar antes de los 4 años en estadio III ofrece >85% de curación definitiva evitando barra fisaria medial."),
                    ("Continuar con ortesis KAFO hasta los 8 años.", False, "En estadio III y >3 años la ortesis fracasa y permite la aparición de barra fisaria irreversible."),
                    ("Epifisiodesis medial de tibia proximal.", False, "Frenar el lado medial empeoraría dramáticamente el genu varo."),
                    ("Prótesis unicompartimental medial de rodilla.", False, "Totalmente contraindicada en niños."),
                ]),
                preg(4, "Un varón de 11 años con genu valgo idiopático progresivo sintomático (distancia intermaleolar 11 cm, eje mecánico cruzando el compartimento lateral externo, mLDFA de 78° y mMPTA de 87°) tiene todavía 3 años de crecimiento remanente. ¿Cuál es la intervención menos invasiva y más eficaz?", [
                    ("Hemiepifisiodesis temporal (crecimiento guiado) con placa en 8 en la fisis MEDIAL del fémur distal.", True, "Correcto: el mLDFA bajo (78°) localiza el valgo en el fémur distal, por lo que frenar la convexidad medial corrige el eje suavemente."),
                    ("Hemiepifisiodesis lateral del fémur distal.", False, "Frenar el lado lateral agravaría el genu valgo."),
                    ("Osteotomía varizante inmediata con placa larga de fémur y tibia.", False, "Con 3 años de crecimiento abierto el crecimiento guiado evita la morbilidad de una osteotomía mayor."),
                    ("Plantillas con cuña medial durante 6 meses.", False, "Las plantillas no corrigen un genu valgo óseo a los 11 años."),
                ]),
                preg(5, "Un niño de 2 años y medio tiene genu varo bilateral severo, talla por debajo del percentil 3 y radiografías con ensanchamiento fisario y metáfisis en copa deshilachadas en ambas rodillas y muñecas. ¿Qué paso es obligatorio ANTES de considerar cualquier cirugía ortopédica?", [
                    ("Estudio metabólico completo y tratamiento médico del raquitismo (calcio, fósforo, FA, PTH, vitamina D y manejo con endocrinología/nefrología pediátrica).", True, "Correcto: operar hueso raquítico sin control metabólico previo garantiza recidiva rápida de la deformidad."),
                    ("Osteotomía tibial bilateral urgente esa semana.", False, "Contraindicado antes de corregir la enfermedad metabólica subyacente."),
                    ("Colocación inmediata de placas en 8 bilaterales sin laboratorios.", False, "El crecimiento guiado también fracasa si persiste el raquitismo activo."),
                    ("Serie esquelética exclusiva por sospecha de maltrato.", False, "El ensanchamiento fisario en copa y talla baja son patognomónicos de raquitismo."),
                ]),
                preg(6, "Un niño de 18 meses consulta por meter los pies al caminar desde que inició la marcha. En el perfil de Staheli las caderas rotan simétricamente (RI 50°, RE 50°), el borde plantar es recto y el ángulo muslo-pie (TFA) es de -15° bilateral. ¿Cuál es el diagnóstico?", [
                    ("Torsión tibial interna fisiológica.", True, "Correcto: TFA negativo con caderas y pies normales entre 1 y 3 años define torsión tibial interna, que corrige espontáneamente en casi todos los casos."),
                    ("Anteversión femoral severa.", False, "Las rotaciones de cadera son completamente simétricas y normales."),
                    ("Metatarso aducto rígido.", False, "El borde plantar del pie es recto."),
                    ("Síndrome de malalineamiento miserable.", False, "No hay anteversión femoral ni torsión tibial externa."),
                ]),
                preg(7, "¿Qué hallazgo en la exploración de un niño con deformidad torsional o angular te obliga a descartar patología subyacente en lugar de tranquilizar por variante fisiológica?", [
                    ("Deformidad unilateral asimétrica, dolor mecánico/nocturno, rigidez articular o progresión fuera del rango de edad normal.", True, "Correcto: las variantes fisiológicas son simétricas, indoloras, flexibles y regresan con la edad."),
                    ("Genu valgo simétrico de 10 grados a los 3 años y medio.", False, "Corresponde al pico fisiológico normal de Salenius-Vankka."),
                    ("Sentarse en posición de 'W' de forma simétrica e indolora a los 4 años.", False, "Hallazgo clásico de anteversión femoral fisiológica."),
                    ("Genu varo simétrico de 10 grados a los 11 meses de edad.", False, "Completamente normal antes de los 18–24 meses."),
                ]),
                preg(8, "Un recién nacido presenta arqueamiento congénito de la tibia derecha con ápice dirigido hacia POSTEROMEDIAL y un pie talo valgo flexible. ¿Qué debes explicar a los padres sobre el pronóstico?", [
                    ("Es una condición benigna cuya angulación suele remodelar significativamente en los primeros años, pero requiere seguimiento porque casi siempre desarrolla una discrepancia de longitud (2–4 cm) que se maneja al crecer.", True, "Correcto: el arqueamiento posteromedial NO produce pseudoartrosis, pero sí deja acortamiento tibial progresivo que suele requerir epifisiodesis contralateral o alargamiento."),
                    ("Evolucionará casi seguro a pseudoartrosis congénita de tibia y amputación.", False, "Eso ocurre con el arqueamiento ANTEROLATERAL asociado a NF1, no con el posteromedial."),
                    ("Requiere amputación de Syme al año de vida.", False, "Totalmente falso en arqueamiento posteromedial."),
                    ("Está causado por hipotiroidismo congénito.", False, "No tiene relación endocrina."),
                ]),
            ],
            "caso": {
                "titulo": "Niño de 2 años y medio con piernas arqueadas progresivas",
                "intro": "Acude un varón de 2 años y 6 meses con obesidad (IMC >percentil 97) que comenzó a caminar a los 9 meses. Su madre refiere que sus piernas estaban algo curvas al año, pero en los últimos 6 meses se han arqueado notablemente más, especialmente la izquierda.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Al caminar observas un claro empuje lateral ('lateral thrust') de la rodilla izquierda y asimetría evidente. ¿Cuál es el paso diagnóstico correcto?",
                        "opciones": [
                            {"t": "Solicitar radiografía AP en bipedestación de ambos miembros inferiores (midiendo ángulo metafisodiafisario de Levine-Drennan) y descartar raquitismo si hay hallazgos sospechosos.", "ok": True, "next": "n2", "fb": "Exacto: varo que progresa después de los 2 años, asimétrico y con lateral thrust sale por completo de lo fisiológico y exige radiografía en carga."},
                            {"t": "Tranquilizar a la madre y citarlo hasta los 5 años porque el genu varo siempre es normal.", "ok": False, "next": "n1", "fb": "El genu varo fisiológico corrige hacia los 18–24 meses y nunca empeora con asimetría a los 2.5 años."},
                            {"t": "Indicar zapatos ortopédicos con cuña externa sin tomar radiografías.", "ok": False, "next": "n1", "fb": "Los zapatos ortopédicos son inútiles en enfermedad de Blount y retrasan el tratamiento efectivo."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "La radiografía muestra metáfisis tibial proximal izquierda en pico medial con depresión en escalón (Langenskiöld estadio III) y MDA de 21° (derecha 13°), sin signos de raquitismo. ¿Qué tratamiento eliges para la tibia izquierda?",
                        "opciones": [
                            {"t": "Planificar osteotomía tibial proximal valguizante y desrotadora antes de los 4 años de edad (hipercorrigiendo ligeramente a valgo) para evitar barra fisaria medial.", "ok": True, "next": "n3", "fb": "Correcto: en estadio III con MDA de 21°, la ortesis tiene alta tasa de fallo y la osteotomía precoz (<4 años) ofrece la mayor tasa de curación definitiva."},
                            {"t": "Observación expectante hasta los 6 años.", "ok": False, "next": "n2", "fb": "Esperar permite la evolución a estadios V–VI con barra fisaria definitiva y depresión articular grave."},
                            {"t": "Colocar placa en 8 en el lado MEDIAL de la tibia izquierda.", "ok": False, "next": "n2", "fb": "Frenar el lado medial agravaría el varo; el lado medial ya está frenado por la enfermedad."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Operas la tibia izquierda con excelente corrección. ¿Qué conducta mantienes respecto a la pierna derecha (MDA de 13°, zona gris) y el peso del niño?",
                        "opciones": [
                            {"t": "Vigilar estrechamente la pierna derecha cada 4–6 meses (con clínica y Rx) para actuar precozmente si progresa, y referir a nutrición pediátrica para reducir la carga mecánica medial.", "ok": True, "next": "fin", "fb": "Excelente: el Blount infantil es bilateral en más del 50% de los casos y controlar el peso corporal protege ambas fisis."},
                            {"t": "Dar de alta definitiva la pierna derecha porque 13° descarta Blount por completo.", "ok": False, "next": "n3", "fb": "Entre 11° y 16° es zona gris con riesgo real de progresión en un niño con Blount contralateral."},
                            {"t": "Operar profilácticamente la tibia derecha de inmediato sin evidencia de progresión.", "ok": False, "next": "n3", "fb": "No se opera una zona gris sin documentar progresión o estadio II–III."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: diferenciaste genu varo fisiológico de enfermedad de Blount mediante criterios clínicos y el MDA, indicaste osteotomía precoz oportuna y vigilaste el lado contralateral.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hoy nos metemos al pan de cada día de la consulta externa pediátrica: el niño que mete las puntas al caminar o que tiene las piernas arqueadas o en equis. Vamos a dominar el perfil rotacional de Staheli, la curva de Salenius y Vankka, la enfermedad de Blount y el crecimiento guiado con placas en ocho para nunca sobretratar lo normal ni pasar por alto lo patológico.",
                "puentes": [
                    "Empecemos por el perfil rotacional de Staheli en cuatro pasos y por qué los zapatos ortopédicos no cambian la torsión.",
                    "Revisemos el síndrome de malalineamiento miserable y cuándo la marcha en extrarrotación es una bandera roja.",
                    "Pasemos al plano coronal con la curva fisiológica de Salenius-Vankka y el descarte obligatorio del raquitismo.",
                    "Entremos a la enfermedad de Blount: cómo usar el ángulo de Levine-Drennan para no confundirla con genu varo fisiológico y cuándo operar antes de los cuatro años.",
                    "Veamos la elegancia biomecánica del crecimiento guiado con placas en ocho en la convexidad de la deformidad.",
                    "Analicemos la telemetría panorámica (mLDFA y mMPTA) y la gran diferencia entre arqueamiento tibial posteromedial y anterolateral.",
                    "Cerremos con las reglas rápidas de consultorio para decidir cuándo observar y cómo comunicar seguridad a los padres.",
                ],
                "cierre": "Excelente dominio del eje y la rotación pediátrica. Quédate con estas cifras: MDA mayor de 16 grados es Blount, pico fisiológico de valgo es a los 3–4 años, placa en ocho siempre en la convexidad y arqueamiento anterolateral piensa en NF1. En la siguiente clase revisaremos el pie plano pediátrico y las coaliciones tarsales.",
            },
        },

        # =====================================================================
        # TEMA 3: Pie plano pediátrico y coaliciones tarsales
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped2-pie-plano-coaliciones",
            "titulo": "Pie plano pediátrico y coaliciones tarsales",
            "anio": "R2",
            "bloque": 4,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Pie plano flexible vs rígido, coaliciones tarsales y escafoides accesorio",
            "minutos": 18,
            "preguntaInicial": "Un niño de 11 años acude por 'pie plano' y esguinces recurrentes de tobillo; al pedirle pararse de puntillas el arco NO se forma y el retropié permanece rígido en valgo: ¿qué patología oculta debes buscar y en qué proyección radiográfica?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "El 'pie plano' es quizá el motivo de consulta más malinterpretado en ortopedia infantil. Tu misión como R2 es separar de golpe el 95% de pies planos flexibles fisiológicos —que jamás deben recibir zapatos ortopédicos rígidos ni cirugías preventivas— del pie plano RÍGIDO o doloroso, cuya causa reina en el niño mayor y adolescente es la coalición tarsal.",
                "secciones": [
                    {
                        "titulo": "Pie plano flexible fisiológico: historia natural y pruebas dinámicas",
                        "rotulos": [
                            "Desarrollo normal del arco longitudinal medial en la primera década",
                            "Prueba de puntillas, prueba de Jack (Hubscher) y exploración del Aquiles",
                            "Por qué las plantillas y zapatos ortopédicos NO forman el arco",
                        ],
                        "puntos": [
                            "Prácticamente todos los lactantes y niños menores de dos a tres años presentan pie plano flexible por una combinación normal de almohadilla grasa plantar abundante y hiperlaxitud ligamentaria fisiológica. El arco longitudinal medial se desarrolla espontáneamente a lo largo de la primera década de la vida (alrededor de los 6 a 8 años), y hasta el 15–20% de la población adulta conserva un pie plano flexible completamente asintomático y de alto rendimiento deportivo.",
                            "La exploración física divide en treinta segundos el pie plano en dos mundos completamente distintos: FLEXIBLE frente a RÍGIDO. Para confirmar que un pie plano es flexible utiliza dos maniobras dinámicas: primera, la prueba de elevación de puntillas ('tiptoe test', donde al ponerse de puntillas se recrea un arco medial nítido y el calcáneo bascula desde valgo hacia VARO); y segunda, la prueba de Jack o de Hubscher (en bipedestación se dorsiflexiona pasivamente el hallux activando el mecanismo de torno de la fascia plantar, lo que eleva inmediatamente el arco medial). Completa siempre la exploración valorando la flexibilidad pasiva de la articulación subtalar y la prueba de Silfverskiöld para descartar un tendón de Aquiles acortado (<10° de dorsiflexión con rodilla extendida y retropié invertido).",
                            "Estudios prospectivos clásicos (como el de Wenger y cols.) demostraron concluyentemente que los zapatos ortopédicos de horma rígida, los tacones de Thomas y las plantillas correctoras NO modifican en absoluto el desarrollo anatómico del arco en niños con pie plano flexible asintomático. Por ello, el tratamiento del pie plano flexible INDOLORO es simplemente educar a los padres, permitir calzado deportivo flexible y cómodo (e incluso caminar descalzo en superficies seguras) y evitar gastos o tratamientos innecesarios.",
                        ],
                        "figura": fig_svg("r2-ped2-pie-plano-coalicion", "Algoritmo diferencial entre pie plano flexible fisiológico y pie plano rígido secundario a coalición tarsal."),
                    },
                    {
                        "titulo": "Pie plano flexible doloroso y opciones terapéuticas escalonadas",
                        "rotulos": [
                            "Manejo conservador de primera línea: estiramientos del Aquiles y soporte blando",
                            "Evaluación radiográfica en carga (Meary, pitch calcáneo, cobertura astragaloescafoidea)",
                            "Opciones quirúrgicas cuando falla el manejo conservador: Evans y artrorrisis",
                        ],
                        "puntos": [
                            "Cuando un niño o adolescente con pie plano FLEXIBLE refiere fatiga real del arco, dolor plantar medial tras actividad deportiva o callosidades bajo la cabeza del astrágalo —especialmente si existe retracción del complejo gastrocnemio-sóleo—, el tratamiento es escalonado y casi siempre no quirúrgico. La primera línea consiste en un programa diario estructurado de estiramiento del tendón de Aquiles/gastrocnemio (al menos 12 semanas), fortalecimiento de la musculatura intrínseca del pie y plantillas prefabricadas blandas/semirrígidas exclusivamente para confort sintomático (no para 'curar' la forma).",
                            "Si el dolor persiste pese a seis meses de manejo conservador bien ejecutado, se solicitan radiografías AP y lateral del pie EN CARGA (bipedestación) para cuantificar objetivamente la deformidad: el ángulo astrágalo-primer metatarsiano de Meary en la lateral (normal 0° ± 4°; en pie plano el vértice apunta hacia plantar), el ángulo de inclinación (pitch) del calcáneo (normal 20–30°; disminuido en pie plano) y la cobertura astragaloescafoidea en la AP (descubrimiento medial de la cabeza astragalina >30–40%).",
                            "En el pequeño subgrupo con pie plano flexible sintomático refractario severo (o asociado a acortamiento severo del Aquiles), la cirugía reconstructiva preserva siempre las articulaciones (nunca artrodesis en pie flexible): la técnica de elección más predecible es el alargamiento de la columna lateral del calcáneo mediante osteotomía de Evans (con cuña de injerto óseo a 1.5 cm proximal a la calcaneocuboidea, que corrige tridimensionalmente el valgo, la abducción y el arco) combinada con recesión del gastrocnemio (Strayer) y, si persiste supinación del antepié, osteotomía de Cotton en la primera cuña. En niños de 8 a 12 años seleccionados algunos centros utilizan también artrorrisis subtalar (implante en el seno del tarso o calcaneo-stop), aunque presenta mayor tasa de dolor del seno del tarso y necesidad de retiro.",
                        ],
                        "figura": fig_png("inf-nb3-calcaneo-bohler", "Anatomía lateral del calcáneo y del seno del tarso en la evaluación del pie plano severo y la osteotomía de columna lateral."),
                    },
                    {
                        "titulo": "Coaliciones tarsales: fisiopatología, presentación clínica y 'pie plano espástico peroneo'",
                        "rotulos": [
                            "Fallo de segmentación mesenquimal y edad típica de osificación",
                            "Esguinces recurrentes, dolor en el seno del tarso y espasmo peroneo",
                            "Por qué la coalición es bilateral en el 50% de los pacientes",
                        ],
                        "puntos": [
                            "Una coalición tarsal es una conexión anormal fibrosa (sindesmosis), cartilaginosa (sincondrosis) u ósea (sinostosis) entre dos o más huesos del tarso debida a un fallo de diferenciación y segmentación del mesénquima embrionario (herencia autosómica dominante con penetrancia variable). Aunque está presente desde el nacimiento, el niño permanece completamente asintomático durante la primera infancia porque la unión cartilaginosa inicial conserva cierta elasticidad; los síntomas debutan bruscamente al final de la infancia o inicio de la adolescencia justo cuando esa barra comienza a OSIFICARSE y bloquea la biomecánica subtalar.",
                            "La presentación clásica en la guardia o consulta externa es un niño de 8 a 16 años con dolor insidioso profundo en el seno del tarso o cara medial del retropié que empeora en terrenos irregulares, acompañado de 'esguinces repetidos de tobillo' que nunca terminan de curar. En la exploración física el hallazgo definitorio es un pie plano RÍGIDO: al ponerse de puntillas el arco NO aparece y el talón NO invierte a varo, la inversión-eversión pasiva subtalar está abolida o muy dolorosa, y el acortamiento adaptativo o espasmo reflejo de los músculos peroneos produce el clásico cuadro denominado 'pie plano espástico peroneo'.",
                            "Dos coaliciones representan el 90% de todos los casos: la coalición calcaneonavicular (~53%, debuta más temprano entre 8 y 12 años) y la coalición talocalcánea de la carilla subtalar media (~37%, debuta más tarde entre 12 y 16 años). Recuerda siempre explorar y estudiar ambos pies, porque las coaliciones tarsales son BILATERALES en el 50% al 60% de los pacientes (aunque con frecuencia solo duele un lado).",
                        ],
                        "figura": fig_svg("r2-ped2-pie-plano-coalicion", "Diferenciación diagnóstica y terapéutica entre coalición calcaneonavicular (8–12 años) y talocalcánea (12–16 años)."),
                        "ejercicio": {
                            "pregunta": "Un adolescente de 13 años con antecedentes de tres esguinces de tobillo en un año consulta por dolor crónico en el retropié medial. Tiene abolición casi completa de la inversión subtalar y el arco no corrige de puntillas. ¿Qué entidad sospechas en primer lugar y qué porcentaje de bilateralidad tiene?",
                            "respuesta": "Una coalición tarsal (probablemente talocalcánea por su edad de 13 años); es bilateral en aproximadamente el 50% de los pacientes.",
                        },
                    },
                    {
                        "titulo": "Imagenología de las coaliciones tarsales: signos clásicos y valor de la TC/RM",
                        "rotulos": [
                            "Coalición calcaneonavicular: proyección oblicua a 45° y signo de la nariz de oso hormiguero",
                            "Coalición talocalcánea: signo de la 'C' y pico astragalino en la lateral",
                            "Papel obligatorio de la TC (o RM en barras fibrosas) para planificar la cirugía",
                        ],
                        "puntos": [
                            "El estudio inicial de todo pie plano rígido incluye radiografías AP, lateral y OBLICUA INTERNA a 45 grados del pie en carga. La coalición calcaneonavicular se identifica de forma ideal en la proyección oblicua a 45°, donde se visualiza directamente el puente óseo o irregularidad entre el proceso anterior del calcáneo y el escafoides; además, en la proyección lateral produce el famoso 'signo de la nariz de oso hormiguero' ('anteater nose sign') por elongación tubular del proceso anterior del calcáneo.",
                            "La coalición talocalcánea (habitualmente en la carilla media a nivel del sustentaculum tali) es mucho más difícil de ver directamente en radiografías simples porque las estructuras se superponen; en la proyección lateral debes buscar tres signos indirectos de alta sospecha: el 'signo de la C' de Lateur (un anillo en forma de C continua formado por el contorno medial del domo astragalino y el borde inferior del sustentaculum tali), el pico astragalino dorsal ('talar beaking', osteofito por tracción capsular secundaria al exceso de movilidad compensatoria astragaloescafoidea —que NO significa necesariamente artrosis irreversible—) y el aplanamiento o borramiento de la carilla subtalar media.",
                            "Una vez sospechada una coalición —especialmente talocalcánea—, solicita SIEMPRE una tomografía computarizada (TC) en cortes coronales y axiales (evaluando ambos pies simultáneamente) para confirmar el diagnóstico, descartar coaliciones múltiples y medir con exactitud el PORCENTAJE de la carilla articular subtalar comprometida por la barra y el grado de valgo del retropié. En niños menores de 10 años donde la barra todavía es puramente fibrosa o cartilaginosa (invisible en TC), la resonancia magnética es superior porque demuestra la barra no osificada y el edema óseo reactivo adyacente.",
                        ],
                        "figura": fig_png("inf-nb3-astragalo-vascular", "Relaciones articulares subtalares y astragaloescafoideas evaluadas mediante cortes coronales de TC en coaliciones tarsales."),
                    },
                    {
                        "titulo": "Tratamiento conservador y quirúrgico de las coaliciones tarsales",
                        "rotulos": [
                            "Prueba conservadora inicial obligatoria: bota corta de yeso 4–6 semanas",
                            "Resección de coalición calcaneonavicular con interposición (EDB o grasa)",
                            "Algoritmo en coalición talocalcánea: regla del 50% y corrección del valgo severo",
                        ],
                        "puntos": [
                            "Toda coalición tarsal sintomática merece primero un ensayo formal de tratamiento conservador durante seis semanas: inmovilización estricta en bota corta de yeso (o bota walker rígida sin retirar) para apagar la inflamación de la sincondrosis y el espasmo peroneo, seguida de plantillas con cazoleta rígida del talón y modificación temporal de actividades de impacto. Alrededor del 30% de los pacientes quedan completamente asintomáticos tras este ciclo y evitan la cirugía.",
                            "Si el dolor incapacitante recurre al retirar la bota, está indicada la cirugía. En la coalición CALCANEONAVICULAR el tratamiento quirúrgico de elección tiene resultados excelentes (>85% de alivio): mediante un abordaje dorsolateral de Ollier sobre el seno del tarso se reseca ampliamente un bloque rectangular completo de la barra (al menos 1 cm de brecha hasta ver el cartílago sano de las articulaciones vecinas) y se interpone el origen del músculo extensor corto de los dedos (EDB) o un injerto autólogo de grasa (técnica cada vez más preferida para evitar debilidad o prominencia lateral) impidiendo la reosificación del puente.",
                            "En la coalición TALOCALCÁNEA el abordaje es medial sobre el sustentaculum tali (protegiendo el paquete neurovascular tibial posterior y el flexor largo del hallux) y la decisión depende de tres factores medidos en la TC: el porcentaje de la carilla subtalar afectada, la ausencia de artrosis subtalar y la alineación del retropié. Si la barra afecta MENOS del 50% de la superficie articular subtalar posterior/media sin artrosis, el procedimiento ideal es la resección de la barra con interposición de grasa o mitad del tendón flexor largo del hallux (combinada con osteotomía medializadora de calcáneo o alargamiento de columna lateral si el valgo del retropié supera 16–20°). Si la barra ocupa MÁS del 50% de la articulación o ya existe artrosis subtalar establecida, la resección suele fracasar y el tratamiento definitivo es la artrodesis subtalar in situ (o triple artrodesis si hay artrosis pancarpiana/mediotarsiana).",
                        ],
                        "figura": fig_svg("r2-ped2-pie-plano-coalicion", "Algoritmo quirúrgico de coaliciones: resección con interposición frente a artrodesis subtalar según la regla del 50%."),
                    },
                    {
                        "titulo": "Escafoides accesorio sintomático, enfermedad de Köhler y enfermedad de Sever",
                        "rotulos": [
                            "Clasificación del escafoides accesorio (tipos I–III) y procedimiento de Kidner",
                            "Apofisitis calcánea de Sever y osteocondrosis de Köhler / Freiberg",
                            "Cuándo sospechar tumores, infecciones o artritis juvenil en el pie infantil",
                        ],
                        "puntos": [
                            "El escafoides accesorio (os tibiale externum, presente en 10–15% de la población) es la causa más frecuente de dolor puntual sobre una prominencia ósea en el borde medial del pie en niñas y niños de 10 a 14 años, a menudo confundido con 'dolor de pie plano'. Se clasifica en tres tipos: tipo I (huesecillo sesamoideo pequeño dentro del tendón tibial posterior, casi siempre asintomático), tipo II (el más sintomático: núcleo triangular de 8–12 mm unido al escafoides por una sincondrosis fibrosa que sufre microfracturas por tracción del tibial posterior) y tipo III (fusión ósea formando un escafoides cornuado prominente que roza el calzado). Tras intentar bota de descarga, plantillas y AINEs, si el dolor tipo II persiste se realiza escisión simple del fragmento con reinserción subperióstica del tibial posterior (procedimiento de Kidner modificado).",
                            "Otras tres entidades benignas frecuentes del pie en crecimiento que todo R2 debe reconocer en minutos son: la enfermedad de Sever (apofisitis por tracción del Aquiles en el calcáneo posterior en deportistas de 8–12 años; diagnóstico estrictamente CLÍNICO por prueba de compresión lateral del talón positiva —la fragmentación esclerótica de la apófisis en Rx es un hallazgo normal— y manejo con taloneras de gel, hielo y estiramientos de gemelos); la enfermedad de Köhler (osteocondrosis avascular del escafoides tarsal en niños de 4–7 años con escafoides aplanado y denso en Rx; autolimitada, cura totalmente en meses con bota corta 4–6 semanas); y la enfermedad de Freiberg (necrosis avascular de la cabeza del segundo metatarsiano en adolescentes mujeres).",
                            "Mantén siempre encendida tu alarma ante dolor nocturno que despierta al niño (osteoma osteoide, lesión hematológica), fiebre/eritema (osteomielitis calcánea o artritis séptica) o rigidez matutina poliarticular (artritis idiopática juvenil).",
                        ],
                        "figura": fig_png("inf-nb3-quinto-mtt", "Localización de apofisitis, centros accesorios y puntos de sobrecarga en el pie pediátrico en crecimiento."),
                    },
                    {
                        "titulo": "Resumen práctico del pie pediátrico en consulta externa",
                        "rotulos": [
                            "Exploración en 60 segundos: puntillas, Jack, subtalar y Silfverskiöld",
                            "Criterios claros para solicitar radiografías o TC del pie infantil",
                            "Errores frecuentes que producen sobretratamiento o retraso diagnóstico",
                        ],
                        "puntos": [
                            "Sistematiza tu consulta de pie infantil en sesenta segundos: primero mira al niño de pie desde atrás (valgo del talón) y pídele pararse de puntillas (¿forma arco e invierte el calcáneo?); segundo realiza la prueba de Jack; tercero moviliza pasivamente la articulación subtalar descartando rigidez o dolor; y cuarto valora el tendón de Aquiles con Silfverskiöld y palpa específicamente la apófisis calcánea (Sever) y el borde medial (escafoides accesorio).",
                            "No solicites radiografías ni plantillas en un pie plano flexible indoloro con puntillas positivas y subtalar libre. En cambio, solicita radiografías en carga (AP, lateral y oblicua a 45°) ante cualquier pie plano rígido, dolor persistente, asimetría unilateral o antecedente de esguinces repetidos de tobillo.",
                            "Recuerda que el peor error en pie infantil tiene dos caras opuestas: recetar años de zapatos ortopédicos rígidos a un niño sano con pie plano flexible indoloro, o ignorar como 'simple pie plano' a un niño de 12 años con una coalición tarsal rígida y dolorosa.",
                        ],
                        "figura": fig_svg("r2-ped2-algoritmo-marcha", "Flujo de decisión rápida entre observación en pie plano flexible y estudio dirigido en pie rígido o doloroso."),
                    },
                ],
                "guias": [
                    {"nombre": "PubMed — Wenger DR et al. Corrective Shoes and Inserts as Treatment for Flexible Flatfoot in Infants and Children (JBJS)", "anio": 1989, "url": "https://pubmed.ncbi.nlm.nih.gov/2663868/"},
                    {"nombre": "PMC — Tarsal Coalitions: Diagnosis, Imaging, and Surgical Management", "anio": 2021, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8176293/"},
                    {"nombre": "AAOS / POSNA — Pediatric Flexible Flatfoot & Tarsal Coalition Guidelines", "anio": 2023, "url": "https://www.aaos.org/quality/quality-programs/pediatric-programs/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Qué dos pruebas dinámicas confirman que un pie plano pediátrico es FLEXIBLE?", "La prueba de puntillas ('tiptoe test': el arco aparece y el calcáneo invierte a varo) y la prueba de Jack/Hubscher (dorsiflexión del hallux recrea el arco)."),
                card(2, "¿Cuál es el tratamiento basado en evidencia para un pie plano flexible ASINTOMÁTICO en un niño?", "Observación y tranquilidad a los padres con calzado deportivo cómodo; las plantillas y zapatos ortopédicos NO cambian el desarrollo del arco."),
                card(3, "¿Cuál es la causa más frecuente de pie plano RÍGIDO doloroso en niños mayores y adolescentes?", "La coalición tarsal (fallo de segmentación mesenquimal; bilateral en ~50% de los casos)."),
                card(4, "¿Cuáles son los dos tipos de coalición tarsal más frecuentes y a qué edad suele debutar cada una?", "Calcaneonavicular (~53%, debut 8–12 años) y talocalcánea de la carilla media (~37%, debut 12–16 años)."),
                card(5, "¿Qué proyección radiográfica y qué signo clásico caracterizan a la coalición calcaneonavicular?", "Proyección oblicua interna a 45° (muestra directamente la barra) y signo de la 'nariz de oso hormiguero' en la proyección lateral."),
                card(6, "¿Qué signos indirectos sugieren una coalición talocalcánea en la radiografía lateral del pie?", "El signo de la 'C' de Lateur, el pico astragalino dorsal ('talar beaking') y el borramiento de la carilla subtalar media."),
                card(7, "¿Cuál es siempre el primer escalón terapéutico en una coalición tarsal sintomática antes de operar?", "Inmovilización con bota corta de yeso o bota walker rígida durante 4 a 6 semanas (~30% resuelven sin cirugía)."),
                card(8, "¿Cuál es la regla del 50% en la cirugía de una coalición talocalcánea evaluada en TC?", "Si compromete <50% de la carilla subtalar sin artrosis -> resección + interposición (grasa/tendón); si >50% o con artrosis -> artrodesis subtalar."),
                card(9, "¿Qué técnica quirúrgica preserva las articulaciones en un pie plano flexible sintomático refractario severo?", "Alargamiento de la columna lateral del calcáneo (osteotomía de Evans) combinado con recesión del gastrocnemio si hay Aquiles corto."),
                card(10, "¿Qué tipo de escafoides accesorio suele causar dolor medial en adolescentes y qué cirugía se realiza si falla el manejo conservador?", "Tipo II (unido por sincondrosis fibrosa que sufre microfracturas por tracción del tibial posterior); se trata con escisión y reinserción del tendón (Kidner modificado)."),
                card(11, "¿Cómo se diagnostica la enfermedad de Sever (apofisitis calcánea) y qué hallazgo radiográfico es engañoso?", "Diagnóstico estrictamente CLÍNICO (dolor a la compresión mediolateral del talón en deportistas de 8–12 años); la esclerosis/fragmentación apofisaria en Rx es normal en niños sanos."),
                card(12, "¿Qué es la enfermedad de Köhler y cuál es su pronóstico?", "Osteocondrosis avascular autolimitada del escafoides tarsal en niños de 4–7 años; excelente pronóstico con descarga breve en bota corta (4–6 semanas)."),
            ],
            "preguntas": [
                preg(1, "Un niño sano de 5 años acude a consulta porque sus padres notan que 'no tiene puente en los pies'. Corre sin dolor ni cansancio; al ponerse de puntillas se forma inmediatamente un arco medial normal y sus talones invierten a varo. ¿Cuál es la conducta basada en evidencia?", [
                    ("Explicar que es un pie plano flexible fisiológico normal para su edad, no indicar plantillas rígidas ni zapatos ortopédicos y permitir calzado deportivo flexible.", True, "Correcto: el estudio clásico de Wenger demostró que el pie plano flexible indoloro no necesita plantillas y que estas no modifican el arco."),
                    ("Prescribir botas ortopédicas rígidas con tacón de Thomas por 4 años.", False, "Completamente ineficaz, incómodo e innecesario."),
                    ("Solicitar TC bilateral de pies para descartar coalición tarsal.", False, "Un pie que forma arco de puntillas e invierte el calcáneo es flexible, no rígido."),
                    ("Programar osteotomía de alargamiento de columna lateral (Evans) preventiva.", False, "Jamás se opera un pie plano flexible asintomático."),
                ]),
                preg(2, "Un niño de 10 años deportista consulta por dolor en el seno del tarso y cuatro esguinces de tobillo en los últimos 8 meses. En la exploración tiene limitación dolorosa de la inversión subtalar y el arco NO se eleva al pararse de puntillas. ¿Qué proyección radiográfica simple tiene la mayor sensibilidad para el tipo de coalición más probable a su edad?", [
                    ("Proyección oblicua interna del pie a 45 grados (para visualizar coalición calcaneonavicular).", True, "Correcto: entre los 8 y 12 años la coalición más común es la calcaneonavicular y la oblicua a 45° la expone directamente."),
                    ("Proyección axial de rótula de Merchant.", False, "No evalúa el pie."),
                    ("Proyección de Broden exclusiva sin oblicua.", False, "Broden evalúa la carilla posterior del calcáneo, no la barra calcaneonavicular."),
                    ("Ninguna radiografía; iniciar estiramientos pasivos forzados.", False, "Todo pie plano rígido doloroso exige estudio de imagen para descartar coalición tarsal."),
                ]),
                preg(3, "Un adolescente de 14 años presenta pie plano rígido doloroso con signo de la 'C' en la radiografía lateral. La TC coronal demuestra una coalición talocalcánea que compromete el 32% de la superficie articular subtalar, sin cambios artrósicos y con valgo leve del talón. Tras fracasar 6 semanas de bota corta de yeso, ¿cuál es el tratamiento quirúrgico de elección?", [
                    ("Resección quirúrgica de la barra talocalcánea por abordaje medial con interposición de grasa autóloga o tendón.", True, "Correcto: con afectación <50% de la carilla subtalar y sin artrosis, la resección con interposición preserva movilidad y ofrece excelentes resultados."),
                    ("Triple artrodesis del tarso de primera intención.", False, "Sacrificaría innecesariamente tres articulaciones sanas."),
                    ("Artrodesis tibioastragalina.", False, "El tobillo no es el sitio de la coalición."),
                    ("Tenotomía de los tendones peroneos sin resecar la barra.", False, "El espasmo peroneo es secundario a la barra; cortar los peroneos empeora la inestabilidad sin resolver la causa."),
                ]),
                preg(4, "En el mismo escenario de coalición talocalcánea refractaria a manejo conservador, la TC revela en cambio que la sinostosis ocupa el 68% de la articulación subtalar con esclerosis y quistes subcondrales artrósicos. ¿Qué cirugía ofrece el mejor alivio predecible del dolor?", [
                    ("Artrodesis subtalar (in situ o correctora del valgo si es severo).", True, "Correcto: cuando la barra supera el 50% de la carilla o hay artrosis subtalar establecida, la resección fracasa y la artrodesis subtalar es el estándar."),
                    ("Resección simple de la barra sin interposición.", False, "Alta tasa de dolor residual, colapso y reosificación cuando supera el 50%."),
                    ("Artrorrisis subtalar con tornillo en el seno del tarso.", False, "Contraindicada en pie plano rígido por coalición."),
                    ("Infiltraciones semanales con esteroides de por vida.", False, "No corrige la artrosis mecánica y debilita partes blandas."),
                ]),
                preg(5, "Una niña de 12 años jugadora de voleibol acude por dolor puntual sobre una prominencia dura en el borde medial del mediopié que empeora al apretar los tenis. La radiografía muestra un hueso accesorio triangular de 10 mm separado del cuerpo del escafoides por una línea radiolúcida (sincondrosis). ¿Cuál es el diagnóstico?", [
                    ("Escafoides accesorio tipo II sintomático (os tibiale externum).", True, "Correcto: la sincondrosis del tipo II sufre micromovilidad dolorosa por tracción del tendón tibial posterior."),
                    ("Enfermedad de Köhler.", False, "Köhler ocurre entre los 4 y 7 años con aplanamiento y esclerosis de todo el cuerpo del escafoides."),
                    ("Fractura de Jones del quinto metatarsiano.", False, "Se localiza en el borde lateral del pie, no en el medial."),
                    ("Coalición calcaneonavicular.", False, "Conecta el calcáneo anterior con el escafoides lateralmente, no forma un huesecillo medial."),
                ]),
                preg(6, "Un niño de 10 años que entrena futbol diario consulta por dolor en la parte posterior de ambos talones al terminar los partidos. La prueba de compresión mediolateral del calcáneo posterior reproduce exactamente su dolor, sin eritema ni fiebre. ¿Cuál es el diagnóstico y manejo?", [
                    ("Enfermedad de Sever (apofisitis calcánea); reposo relativo de impacto, hielo, taloneras de silicona y estiramientos diarios de gastrocnemio-sóleo.", True, "Correcto: cuadro clásico de apofisitis calcánea autolimitada de manejo conservador."),
                    ("Fractura por avulsión quirúrgica de la tuberosidad calcánea; osteosíntesis con tornillos.", False, "Es una inflamación apofisaria por tracción sin avulsión desplazada."),
                    ("Osteomielitis crónica de calcáneo; antibiótico IV por 6 semanas.", False, "Afebril, bilateral y mecánico tras deporte descarta infección aguda."),
                    ("Pie equinovaro tardío; yesos de Ponseti.", False, "No existe deformidad en equinovaro."),
                ]),
                preg(7, "¿Qué hallazgo en la radiografía lateral de pie es característico de la coalición calcaneonavicular?", [
                    ("Signo de la nariz de oso hormiguero ('anteater nose sign') por elongación del proceso anterior del calcáneo.", True, "Correcto: es el signo clásico en la lateral de la coalición calcaneonavicular (junto con la visualización directa en la oblicua a 45°)."),
                    ("Signo de la 'C' rodeando el sustentaculum tali.", False, "El signo de la 'C' es característico de la coalición talocalcánea."),
                    ("Signo de la semiluna subcondral de Caffey.", False, "Pertenece a la enfermedad de Perthes en la cadera."),
                    ("Signo del fragmento caído.", False, "Pertenece al quiste óseo unicameral fracturado."),
                ]),
                preg(8, "Un niño de 5 años consulta por cojera y dolor en el dorso medial del pie derecho de 3 semanas, sin fiebre. La radiografía muestra el escafoides tarsal derecho estrecho, aplanado y marcadamente esclerótico comparado con el izquierdo. ¿Cuál es el diagnóstico y pronóstico?", [
                    ("Enfermedad de Köhler (osteocondrosis del escafoides); condición benigna autolimitada con curación radiográfica y clínica completa tras descarga breve (bota corta 4–6 semanas).", True, "Correcto: Köhler afecta niños de 4–7 años y prácticamente siempre remodela por completo sin cirugía."),
                    ("Enfermedad de Freiberg; resección de la cabeza del segundo metatarsiano.", False, "Freiberg afecta la cabeza del 2.º metatarsiano en adolescentes."),
                    ("Sarcoma de Ewing del tarso; biopsia urgente.", False, "El aplanamiento esclerótico puro del escafoides en un niño de 5 años sin masa ni destrucción cortical es típico de Köhler."),
                    ("Luxación traumática de Lisfranc; reducción abierta urgente.", False, "No hay trauma mayor ni diástasis tarsometatarsiana."),
                ]),
            ],
            "caso": {
                "titulo": "Niño de 11 años con 'pie plano' y esguinces repetidos de tobillo",
                "intro": "Un varón de 11 años llega referido por 'pie plano que no mejoró con 3 años de plantillas' y por sufrir cuatro esguinces de tobillo derecho en el último año al jugar futbol.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Al explorarlo observas retropié derecho en valgo; al pedirle que se pare de puntillas, el pie izquierdo forma arco normalmente pero el derecho permanece plano sin invertir el talón, y la inversión subtalar derecha está bloqueada y duele en el seno del tarso. ¿Cuál es tu diagnóstico presuntivo y estudio inicial?",
                        "opciones": [
                            {"t": "Pie plano rígido sospechoso de coalición tarsal (probablemente calcaneonavicular por su edad); solicitar Rx AP, lateral y oblicua interna a 45° de AMBOS pies en carga.", "ok": True, "next": "n2", "fb": "Exacto: un pie plano rígido con esguinces repetidos en un niño de 11 años es una coalición tarsal hasta demostrar lo contrario, y siempre se evalúan ambos pies por 50% de bilateralidad."},
                            {"t": "Cambiarle las plantillas por unas más altas sin pedir radiografías.", "ok": False, "next": "n1", "fb": "Un pie plano rígido nunca debe tratarse empíricamente sin imagen diagnóstica."},
                            {"t": "Diagnosticar pie plano flexible fisiológico y darlo de alta.", "ok": False, "next": "n1", "fb": "El arco no se formó de puntillas y la subtalar está bloqueada: es un pie RÍGIDO, no flexible."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "La proyección oblicua a 45° confirma una coalición calcaneonavicular fibrosa/ósea derecha (con signo de la nariz de oso hormiguero en la lateral) e izquierda asintomática. ¿Cuál es el PRIMER paso terapéutico recomendado antes de programar quirófano?",
                        "opciones": [
                            {"t": "Prueba conservadora con bota corta de yeso (o bota walker rígida estricta) durante 4 a 6 semanas para desinflamar la sincondrosis y relajar el espasmo peroneo.", "ok": True, "next": "n3", "fb": "Correcto: cerca del 30% de los pacientes resuelven sus síntomas por completo tras un ciclo de inmovilización en bota, evitando cirugía innecesaria."},
                            {"t": "Operar de inmediato al día siguiente sin ensayo conservador.", "ok": False, "next": "n2", "fb": "Las guías recomiendan intentar primero 4–6 semanas de descarga en bota corta."},
                            {"t": "Realizar artrodesis subtalar bilateral profiláctica.", "ok": False, "next": "n2", "fb": "Jamás se opera una coalición asintomática ni se artrodesa una calcaneonavicular reseccionable."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "El dolor desapareció con la bota pero regresó con fuerza a las dos semanas de volver a caminar, impidiéndole hacer deporte. ¿Qué cirugía eliges para el pie derecho?",
                        "opciones": [
                            {"t": "Resección quirúrgica amplia de la barra calcaneonavicular por abordaje dorsolateral de Ollier con interposición de grasa autóloga o músculo extensor corto de los dedos (EDB).", "ok": True, "next": "fin", "fb": "Excelente: la resección con interposición preserva las articulaciones tarsales y logra >85% de resultados buenos o excelentes en coalición calcaneonavicular."},
                            {"t": "Triple artrodesis del pie derecho.", "ok": False, "next": "n3", "fb": "Totalmente excesiva en una coalición calcaneonavicular sin artrosis."},
                            {"t": "Osteotomía de Evans sin tocar la coalición.", "ok": False, "next": "n3", "fb": "Dejar la barra intacta mantiene el bloqueo y el dolor."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: diferenciaste con la prueba de puntillas el pie plano rígido del flexible, diagnosticaste la coalición calcaneonavicular en la oblicua a 45°, agotaste el manejo en bota y ejecutaste resección con interposición.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos hoy de uno de los mitos más arraigados en la práctica diaria: el pie plano infantil. Al terminar esta clase sabrás exactamente por qué el noventa y cinco por ciento de los niños no necesitan zapatos ortopédicos y cómo cazar sin fallo el cinco por ciento que realmente oculta una coalición tarsal, un escafoides accesorio o una apofisitis.",
                "puentes": [
                    "Empecemos por las dos pruebas de treinta segundos —puntillas y Jack— que separan el pie plano flexible fisiológico del rígido.",
                    "Veamos qué hacemos cuando un pie plano flexible sí duele y cómo actúan los estiramientos y la osteotomía de Evans.",
                    "Entremos al pie plano rígido por excelencia: las coaliciones tarsales y el cuadro clásico de esguinces repetidos.",
                    "Revisemos las radiografías clave: nariz de oso hormiguero en la oblicua a 45° para calcaneonavicular y signo de la C más TC para talocalcánea.",
                    "Pasemos al algoritmo terapéutico de coaliciones: prueba inicial con bota, resección con interposición y la regla del cincuenta por ciento.",
                    "Repasemos tres diagnósticos diferenciales muy frecuentes en consulta: escafoides accesorio tipo dos, enfermedad de Sever y enfermedad de Köhler.",
                    "Cerremos con el protocolo de exploración de sesenta segundos para que ningún pie plano rígido vuelva a pasar desapercibido.",
                ],
                "cierre": "Fantástico repaso. Graba estas tres claves: pie plano flexible indoloro se observa sin plantillas, pie plano rígido en niño mayor con esguinces busca coalición tarsal en oblicua a 45° y TC, y en Sever el diagnóstico es puramente clínico. Vamos ahora a uno de los temas más integradores de R2: parálisis cerebral infantil.",
            },
        },

        # =====================================================================
        # TEMA 4: Parálisis cerebral infantil (enfoque ortopédico)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped2-paralisis-cerebral",
            "titulo": "Parálisis cerebral infantil (enfoque ortopédico)",
            "anio": "R2",
            "bloque": 4,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "PCI: GMFCS, vigilancia de cadera (Reimers), Silfverskiöld y SEMLS",
            "minutos": 18,
            "preguntaInicial": "Un niño de 7 años con parálisis cerebral espástica tipo diplejía (GMFCS II) camina de puntillas; al flexionar la rodilla a 90° el tobillo dorsiflexiona normalmente a +15°: ¿por qué hacer una tenotomía completa del tendón de Aquiles sería un error catastrófico?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "La parálisis cerebral infantil (PCI) es un trastorno permanente y NO progresivo del movimiento y la postura causado por una lesión en el cerebro inmaduro (<2 años), pero sus manifestaciones musculoesqueléticas SÍ son progresivas conforme el niño crece (contracturas fijas, torsiones óseas, luxación de cadera y escoliosis). El ortopedista no cura la lesión cerebral: su misión es prevenir el dolor, preservar la postura sentada y optimizar la eficiencia de la marcha trabajando dentro de un equipo multidisciplinario.",
                "secciones": [
                    {
                        "titulo": "Clasificación clínica, escala GMFCS y fisiopatología de las deformidades",
                        "rotulos": [
                            "Patrón motor (espástica, discinética, atáxica) y distribución topográfica",
                            "Escala funcional GMFCS I a V y su relación con la marcha y la cadera",
                            "Diferencia entre espasticidad dinámica y contractura miotendinosa fija",
                        ],
                        "puntos": [
                            "La PCI se clasifica por dos ejes complementarios: el trastorno motor predominante —espástica (80%, lesión piramidal con hipertonía velocidad-dependiente e hiperreflexia), discinética/distónica/atetósica (lesión de ganglios basales, donde los resultados de cirugías tendinosas son impredecibles y a menudo decepcionantes) y atáxica (cerebelo)— y su topografía: hemiplejía (un hemicuerpo), diplejía (ambas piernas mucho más afectadas que brazos, típica de prematuridad y leucomalacia periventricular) y cuadriplejía o afectación corporal total (los cuatro miembros y tronco).",
                            "El lenguaje universal que predice la función y dicta la vigilancia ortopédica es el Sistema de Clasificación de la Función Motora Gruesa (GMFCS, niveles I a V): los niveles I y II caminan de forma independiente (sin ayudas técnicas); el nivel III camina con andadera o bastones en distancias cortas y usa silla en largas; y los niveles IV y V dependen de silla de ruedas y tienen escaso control cefálico/troncal. Conocer el GMFCS es vital porque el riesgo de luxación de cadera pasa de casi 0% en GMFCS I a 60–90% en GMFCS V.",
                            "En el músculo espástico, el crecimiento longitudinal del hueso supera la capacidad de elongación del músculo hiperactivo. Al principio la deformidad es DINÁMICA (cede bajo anestesia o toxina botulínica A y se maneja con fisioterapia, ortesis AFO y bloqueos musculares); con los años el sarcómero se acorta irreversiblemente formando una contractura FIJA y provocando deformidades óseas secundarias por remodelación anormal ('enfermedad de brazos de palanca' con anteversión femoral persistente, torsión tibial externa y pie plano valgo severo). La cirugía ortopédica corrige contracturas fijas y brazos de palanca óseos, nunca sustituye el control neurológico de la espasticidad (baclofeno, rizotomía dorsal selectiva).",
                        ],
                        "figura": fig_svg("r2-ped2-pci-ortopedia", "Clasificación GMFCS, vigilancia sistemática de cadera de Reimers, prueba de Silfverskiöld y principios de SEMLS."),
                    },
                    {
                        "titulo": "Vigilancia sistemática de la cadera en PCI y porcentaje de migración de Reimers",
                        "rotulos": [
                            "Por qué la cadera en PCI se subluxa silenciosamente y protocolo de cribado",
                            "Cálculo del porcentaje de migración de Reimers (MP) y umbrales de acción",
                            "Escalera quirúrgica: partes blandas, reconstrucción VDRO+Dega y rescate",
                        ],
                        "puntos": [
                            "La luxación espástica de cadera en niños con PCI (especialmente cuadriplejía GMFCS IV y V) NO es congénita: los bebés nacen con caderas normales, pero la tracción continua de aductores e iliopsoas espásticos combinada con anteversión femoral excesiva y falta de carga va empujando la cabeza femoral hacia posterosuperior y aplanando el borde acetabular. Cuando finalmente se luxa por completo, hasta el 50–70% desarrollan dolor severo crónico, oblicuidad pélvica, úlceras por presión y dificultad extrema para la higiene perineal y la sedestación.",
                            "La herramienta más poderosa de prevención son los programas estandarizados de vigilancia de cadera (como el registro sueco CPUP): se realiza una radiografía AP de pelvis neutra cada 6 a 12 meses en niños GMFCS III–V y se mide el PORCENTAJE DE MIGRACIÓN DE REIMERS (MP), que es la proporción de la anchura de la cabeza femoral que sobresale lateralmente a la línea vertical de Perkin. Un MP <30% es normal/estable; un MP entre 30% y 40% (especialmente si avanza >7–10% al año o con abducción <30°) define una cadera 'en riesgo'; y un MP >40–50% representa subluxación franca con alto riesgo de luxación inminente.",
                            "La intervención sigue tres escalones precisos: 1) en niños pequeños (2–6 años) con MP de 30–40% sin displasia acetabular severa, se realiza cirugía preventiva de partes blandas (tenotomía bilateral de aductor largo, gracilis y liberación del iliopsoas) para reequilibrar fuerzas; 2) cuando el MP supera el 40–50% o la cadera ya está luxada pero el cartílago es viable, se requiere reconstrucción ósea en un tiempo: osteotomía femoral varizante desrotadora y de acortamiento (VDRO) combinada con acetabuloplastia pélvica de Dega o San Diego (para reconstruir la pared posterosuperior deficiente) y liberación de partes blandas; y 3) en adolescentes GMFCS V con luxación crónica dolorosa e irreconstructible con cartílago destruido, se indican cirugías de salvamento analgésico (resección proximal femoral de Castle con interposición muscular u osteotomía valguizante de soporte de McHale).",
                        ],
                        "figura": fig_png("inf-nb3-cadera-fracturas", "Medición del porcentaje de migración de Reimers y reconstrucción combinada femoral (VDRO) y acetabular (Dega) en cadera espástica."),
                        "ejercicio": {
                            "pregunta": "Un niño de 6 años con PCI cuadripléjica GMFCS V presenta en su control radiográfico anual un porcentaje de migración de Reimers de 55% en la cadera derecha (hace un año era 36%) y acetábulo inclinado, aún sin dolor. ¿Esperas a que duela o intervienes ahora?",
                            "respuesta": "Se interviene AHORA mediante reconstrucción ósea (VDRO femoral + acetabuloplastia de Dega + liberación de aductores/psoas), antes de que la cadera se luxe por completo y destruya el cartílago haciéndose dolorosa e irreconstructible.",
                        },
                    },
                    {
                        "titulo": "Tobillo equino, prueba de Silfverskiöld y prevención de la marcha agazapada (crouch gait)",
                        "rotulos": [
                            "Ejecución e interpretación exacta de la prueba de Silfverskiöld",
                            "Recesión aislada del gastrocnemio (Strayer/Vulpius) frente a alargamiento del Aquiles",
                            "Por qué el sobrealargamiento del Aquiles destruye la marcha en diplejía",
                        ],
                        "puntos": [
                            "El equino dinámico o fijo es la deformidad más frecuente en niños deambuladores con PCI, pero jamás debe tratarse con una receta única. El examen decisivo es la PRUEBA DE SILFVERSKIÖLD (siempre bloqueando el retropié en ligera inversión para evitar falsa dorsiflexión a través de un mediopié colapsado): mide primero la dorsiflexión del tobillo con la rodilla extendida (evalúa gastrocnemio + sóleo) y luego con la rodilla flexionada a 90 grados (relaja los gastrocnemios biarticulares y evalúa únicamente el sóleo). Si el equino DESAPARECE al flexionar la rodilla (prueba positiva), la contractura es exclusiva del gastrocnemio; si el equino PERSISTE con la rodilla flexionada (prueba negativa), tanto el gastrocnemio como el sóleo están acortados.",
                            "Esta distinción anatómica define el éxito o el desastre quirúrgico: en niños con diplejía espástica (GMFCS I–III) y prueba de Silfverskiöld positiva, la cirugía correcta es una recesión aponeurótica selectiva del gastrocnemio (zona 2: técnica de Strayer o Vulpius), que corrige el equino preservando íntegra la potencia del músculo sóleo, responsable fundamental del 'acoplamiento flexión plantar-extensión de rodilla' durante el apoyo medio de la marcha.",
                            "El error iatrogénico más grave y famoso de la ortopedia neuromuscular es realizar un alargamiento completo del tendón de Aquiles (zona 3, tipo Hoke o Z-plastia) en un niño con diplejía espástica: al debilitar el sóleo se pierde el freno tibial anterior, el tobillo cae en dorsiflexión excesiva (calcáneo), las rodillas se hunden en flexión progresiva y el niño queda condenado a una 'marcha agazapada' (crouch gait) sumamente agotadora que suele hacerle perder la capacidad de caminar en la adolescencia. El alargamiento en zona 3 del Aquiles se reserva casi exclusivamente para hemiplejía espástica con contractura severa real del sóleo.",
                        ],
                        "figura": fig_svg("r2-ped2-pci-ortopedia", "Prueba de Silfverskiöld para elegir recesión selectiva del gastrocnemio y evitar la marcha agazapada iatrogénica."),
                    },
                    {
                        "titulo": "Análisis instrumentado de marcha y cirugía multinivel en un solo evento (SEMLS)",
                        "rotulos": [
                            "Abandono del 'síndrome de cumpleaños' hacia la filosofía SEMLS",
                            "Manejo de la marcha agazapada (crouch) y marcha con rodilla rígida (stiff-knee)",
                            "Corrección de deformidades rotacionales y pie equinovaro / equinovalgo",
                        ],
                        "puntos": [
                            "Históricamente, los niños con PCI pasaban por el 'síndrome de cumpleaños': a los 5 años se alargaba el Aquiles, a los 6 los isquiotibiales, a los 7 los aductores y a los 8 se desrotaba el fémur, perdiendo cada año escolar en yesos y rehabilitación porque corregir un solo nivel desenmascaraba la deformidad del nivel vecino. El estándar moderno en niños deambuladores (habitualmente entre 6 y 10 años, cuando el patrón de marcha maduró) es la Cirugía Multinivel en un Solo Evento (SEMLS): tras un análisis tridimensional instrumentado de marcha (cinemática, cinética y electromiografía dinámica), se corrigen en un ÚNICO acto quirúrgico todas las contracturas tendinosas y deformidades óseas de ambas extremidades, seguido de una sola rehabilitación intensa de 6 a 12 meses.",
                            "Dos alteraciones clásicas de rodilla se abordan dentro de SEMLS: primera, la marcha con rodilla rígida ('stiff-knee gait', imposibilidad de flexionar la rodilla al despegar el pie arrastrando los dedos por co-contracción inapropiada del recto femoral en la fase de balanceo, confirmada por prueba de Duncan-Ely positiva y EMG), tratada con transferencia distal del recto femoral hacia los isquiotibiales mediales; y segunda, la marcha agazapada severa ('crouch gait' con contractura fija en flexión de rodilla >15–20° y rótula alta por elongación del tendón rotuliano), tratada mediante osteotomía femoral distal de extensión (DFEO) combinada con avance/acortamiento del tendón rotuliano (PTA) —no alargando más unos isquiotibiales que ya están elongados en el crouch—.",
                            "En el pie del niño con PCI, recuerda la tendencia topográfica: la hemiplejía suele producir pie equinovaro por hiperactividad del tibial posterior o anterior (manejado con transferencia dividida del tibial posterior o anterior, SPLATT/SPOTT), mientras que la diplejía y cuadriplejía suelen generar pie planovalgo severo por espasticidad peronea y gastrocnemio corto (manejado con alargamiento de columna lateral de Evans o artrodesis subtalar extraarticular/triple en casos severos no deambuladores).",
                        ],
                        "figura": fig_png("bases-nb3-tendon-entesis", "Equilibrio mecánico entre brazos de palanca óseos y unidades músculo-tendinosas en cirugía multinivel SEMLS."),
                    },
                    {
                        "titulo": "Manejo médico de la espasticidad, miembro superior y columna neuromuscular",
                        "rotulos": [
                            "Toxina botulínica A, bomba de baclofeno intratecal y rizotomía dorsal selectiva",
                            "Deformidades frecuentes del miembro superior espástico (pulgar incluido en palma)",
                            "Escoliosis neuromuscular: progresión tras la madurez y fusión hasta la pelvis",
                        ],
                        "puntos": [
                            "La ortopedia en PCI actúa en sincronía con el manejo médico-neuroquirúrgico del tono: la toxina botulínica tipo A es ideal para espasticidad focal dinámica en niños pequeños (2–6 años) permitiendo retrasar la cirugía hasta la edad óptima de SEMLS; el baclofeno intratecal mediante bomba programable controla la espasticidad global o distonía severa en cuadriplejía GMFCS IV–V; y la rizotomía dorsal selectiva (sección selectiva de raicillas sensitivas lumbosacras) beneficia a niños muy seleccionados con diplejía espástica pura (GMFCS II–III), buena fuerza subyacente y sin distonía.",
                            "En el miembro superior espástico (típico de la hemiplejía), el patrón clásico combina aducción-rotación interna del hombro, flexión y pronación fija del codo/antebrazo, flexión y desviación cubital de la muñeca (por hiperactividad del flexor cubital del carpo, FCU) y deformidad del 'pulgar incluido en palma' (por espasticidad del aductor del pulgar y primer interóseo dorsal). Cuando existe control voluntario y sensibilidad preservada, las transferencias tendinosas —como transferir el FCU al extensor radial corto del carpo (ECRB), liberar el pronador redondo y liberar el aductor del pulgar con refuerzo del extensor largo del pulgar— mejoran notablemente la prensión bimanual y la higiene.",
                            "La escoliosis neuromuscular afecta hasta el 60–75% de los pacientes con cuadriplejía GMFCS IV–V, adopta un patrón clásico en 'C' larga toracolumbar con oblicuidad pélvica y, a diferencia de la escoliosis idiopática, CONTINÚA PROGRESANDO incluso después de terminar el crecimiento, comprometiendo la sedestación y la función pulmonar. Los corsés blandos solo facilitan sentarse pero NO detienen la curva; cuando supera los 45–50 grados con progresión documentada, el tratamiento es la artrodesis vertebral posterior larga desde T2 hasta la pelvis (tornillos ilíacos o sacro-ilíacos S2AI) logrando un tronco nivelado y sedestación indolora.",
                        ],
                        "figura": fig_png("sup-nb3-flexores-mano", "Anatomía funcional de flexores de muñeca y pulgar evaluada en las transferencias tendinosas del miembro superior espástico."),
                        "ejercicio": {
                            "pregunta": "¿Por qué en un paciente con cuadriplejía espástica GMFCS V y escoliosis neuromuscular progresiva de 60° con oblicuidad pélvica se extiende la instrumentación posterior hasta la PELVIS (a diferencia de la escoliosis idiopática del adolescente)?",
                            "respuesta": "Porque la falta de control troncal y la oblicuidad pélvica severa hacen que una fusión corta hasta L4/L5 colapse en desequilibrio y siga empeorando la sedestación; anclar la fusión a la pelvis (tornillos S2AI o ilíacos) nivela el tronco y permite una sedestación cómoda y estable.",
                        },
                    },
                    {
                        "titulo": "Ortesis funcionales (AFO) y rehabilitación postoperatoria en PCI",
                        "rotulos": [
                            "Tipos de ortesis tobillo-pie (AFO sólida, articulada y GRAFO)",
                            "Cuidados perioperatorios críticos en PCI: analgesia, espasmos y nutrición",
                            "Metas realistas compartidas con la familia según el nivel GMFCS",
                        ],
                        "puntos": [
                            "Las ortesis tobillo-pie (AFO) son compañeras permanentes de la cirugía en PCI: una AFO articulada con tope plantar a 90° controla el equino dinámico permitiendo dorsiflexión libre; una AFO sólida se usa cuando hay inestabilidad severa o post-SEMLS inmediato; y una AFO de reacción al suelo (GRAFO) con apoyo anterior en la tibia genera un momento extensor sobre la rodilla muy útil en niños con marcha agazapada leve.",
                            "En el perioperatorio de cualquier niño con PCI (especialmente tras VDRO o fusión espinal en GMFCS IV–V) extrema tres cuidados médicos que previenen complicaciones graves: primero, optimiza el estado nutricional (albúmina y peso, pues muchos tienen reflujo/disfagia y requieren gastrostomía) y controla la epilepsia y neumopatía crónica con pediatría; segundo, combate agresivamente los espasmos musculares postoperatorios dolorosos con diazepam/baclofeno y analgesia epidural/regional (el dolor desencadena espasmo y el espasmo multiplica el dolor); y tercero, recuerda que los niños no deambuladores con anticonvulsivos y falta de carga tienen osteopenia marcada y alto riesgo de fracturas patológicas de fémur distal al retirar yesos prolongados.",
                            "Finalmente, alinea siempre tus objetivos quirúrgicos con el nivel GMFCS: en GMFCS I–II buscas optimizar velocidad y eficiencia de marcha; en GMFCS III mantener transferencias y marcha asistida con menor gasto energético; y en GMFCS IV–V las metas supremas son caderas indoloras reducidas, columna balanceada, facilidad de higiene y máxima calidad de vida en silla.",
                        ],
                        "figura": fig_svg("r2-ped2-pci-ortopedia", "Integración de metas funcionales GMFCS, ortesis AFO y cuidados perioperatorios en parálisis cerebral."),
                    },
                    {
                        "titulo": "Checklist de errores frecuentes en el manejo ortopédico de la PCI",
                        "rotulos": [
                            "Los cuatro errores quirúrgicos clásicos que todo R2 debe evitar",
                            "Cuándo sospechar distonía oculta antes de indicar una transferencia tendinosa",
                            "Seguimiento longitudinal hasta la edad adulta joven",
                        ],
                        "puntos": [
                            "Graba cuatro errores prohibidos en ortopedia de PCI: primero, alargar el tendón de Aquiles en zona 3 en una diplejía espástica con prueba de Silfverskiöld positiva (causa crouch gait iatrogénico); segundo, alargar isquiotibiales de forma aislada en una marcha agazapada donde el problema real es contractura capsular posterior de rodilla y rótula alta (aumenta la inclinación pélvica anterior y empeora la marcha); tercero, omitir radiografías periódicas de pelvis en niños GMFCS IV–V permitiendo que la cadera se luxe en silencio; y cuarto, operar músculos espásticos sin corregir simultáneamente las deformidades rotacionales óseas (enfermedad de brazos de palanca).",
                            "Antes de indicar transferencias tendinosas en mano o pie verifica cuidadosamente si el niño presenta un componente DISTÓNICO importante (posturas cambiantes y fluctuantes con el estrés o el movimiento): en la distonía pura las transferencias tendinosas suelen sobrecorregir hacia la deformidad opuesta, por lo que primero se controla el tono médicamente o se opta por estabilizaciones óseas selectivas.",
                            "Acompaña al adolescente en su transición hacia servicios de adultos manteniendo las metas de movilidad indolora, salud ósea (vitamina D y calcio) y adaptación ergonómica de su silla o ayudas técnicas.",
                        ],
                        "figura": fig_png("bioetica-nb3-piramide-mbe", "Toma de decisiones centrada en la calidad de vida, funcionalidad GMFCS y trabajo multidisciplinario en PCI."),
                    },
                ],
                "guias": [
                    {"nombre": "AACPDM / CPUP — Hip Surveillance Guidelines for Children With Cerebral Palsy", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31845318/"},
                    {"nombre": "PMC — Single-Event Multilevel Surgery (SEMLS) in Cerebral Palsy: Principles and Outcomes", "anio": 2021, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8007184/"},
                    {"nombre": "NICE Guideline — Spasticity in Under 19s: Management", "anio": 2023, "url": "https://www.nice.org.uk/guidance/cg145"},
                ],
            },
            "tarjetas": [
                card(1, "¿La lesión cerebral en la PCI es progresiva? ¿Y sus deformidades musculoesqueléticas?", "La lesión cerebral es fija y NO progresiva; las deformidades musculoesqueléticas (contracturas, luxación de cadera, escoliosis) SÍ progresan con el crecimiento."),
                card(2, "¿Qué niveles del GMFCS presentan el mayor riesgo de luxación espástica de cadera y escoliosis neuromuscular?", "Los niveles GMFCS IV y V (usuarios de silla de ruedas no deambuladores, con riesgo de 60–90% de desplazamiento de cadera)."),
                card(3, "¿Qué mide el porcentaje de migración de Reimers (MP) en la radiografía AP de pelvis?", "El porcentaje de la anchura de la cabeza femoral que se encuentra lateral a la línea vertical de Perkin (>30% en riesgo; >40–50% indicación de reconstrucción ósea)."),
                card(4, "¿Qué dos procedimientos óseos se combinan en la reconstrucción de una cadera espástica con Reimers >40–50%?", "Osteotomía femoral varizante desrotadora y de acortamiento (VDRO) + acetabuloplastia pélvica de Dega o San Diego (más liberación de aductores e iliopsoas)."),
                card(5, "¿Qué indica una prueba de Silfverskiöld POSITIVA (el equino corrige al flexionar la rodilla a 90°)?", "Contractura aislada de los gastrocnemios (sóleo sano); la cirugía indicada es recesión selectiva del gastrocnemio (Strayer o Vulpius)."),
                card(6, "¿Qué complicación catastrófica ocurre si se realiza alargamiento completo del tendón de Aquiles en una diplejía espástica?", "Debilidad del sóleo y caída progresiva en 'marcha agazapada' (crouch gait) severa, que suele hacer perder la marcha en la adolescencia."),
                card(7, "¿Qué significa SEMLS y cuál es su objetivo frente al antiguo 'síndrome de cumpleaños'?", "Single-Event Multilevel Surgery: corregir todas las contracturas y brazos de palanca óseos en un solo evento quirúrgico guiado por laboratorio de marcha, con una sola rehabilitación."),
                card(8, "¿Cuál es la causa y el tratamiento quirúrgico de la marcha con rodilla rígida ('stiff-knee gait') en PCI?", "Co-contracción inapropiada del recto femoral en la fase de balanceo (prueba de Duncan-Ely positiva); se trata con transferencia distal del recto femoral."),
                card(9, "¿Cómo se trata la marcha agazapada ('crouch gait') severa con contractura fija en flexión de rodilla >15–20° y rótula alta?", "Osteotomía femoral distal de extensión (DFEO) combinada con avance/acortamiento del tendón rotuliano (PTA)."),
                card(10, "¿Qué deformidad de pie predomina en hemiplejía espástica frente a diplejía/cuadriplejía?", "En hemiplejía predomina el equinovaro (tibial posterior/anterior); en diplejía y cuadriplejía predomina el pie planovalgo."),
                card(11, "¿Cómo se comporta la escoliosis neuromuscular en GMFCS IV–V al terminar el crecimiento y hasta dónde se instrumenta?", "Continúa progresando tras la madurez ósea; si supera 45–50° requiere artrodesis posterior larga desde T2 hasta la PELVIS (tornillos ilíacos/S2AI)."),
                card(12, "¿Por qué las transferencias tendinosas suelen fallar en pacientes con PCI discinética/distónica pura?", "Porque el tono cambiante e impredecible provoca frecuentemente sobrecorrección hacia la deformidad opuesta."),
            ],
            "preguntas": [
                preg(1, "Un niño de 7 años con parálisis cerebral espástica tipo diplejía (GMFCS II) presenta marcha en equino bilateral. En la exploración (con el retropié bloqueado en ligera inversión), la dorsiflexión del tobillo es -10° con la rodilla extendida, pero alcanza +15° al flexionar la rodilla a 90°. ¿Qué cirugía es la correcta?", [
                    ("Recesión aponeurótica selectiva del gastrocnemio (Strayer o Vulpius en zona 2) preservando la potencia del sóleo.", True, "Correcto: prueba de Silfverskiöld positiva confirma contractura aislada del gastrocnemio; preservar el sóleo previene la marcha agazapada."),
                    ("Tenotomía percutánea completa de ambos tendones de Aquiles (zona 3).", False, "Debilita el sóleo y desencadena una marcha agazapada (crouch gait) devastadora en diplejía."),
                    ("Triple artrodesis bilateral a los 7 años.", False, "Completamente inapropiada para un equino por gastrocnemio corto en un niño de 7 años."),
                    ("Transferencia completa del tibial anterior al tendón de Aquiles.", False, "Agravaría el equino y destruiría la dorsiflexión."),
                ]),
                preg(2, "Una niña de 5 años con PCI cuadripléjica (GMFCS V) acude a control sin dolor aparente. La radiografía AP de pelvis muestra un porcentaje de migración de Reimers de 48% en la cadera izquierda (subió desde 32% el año previo) con techo acetabular displásico. ¿Cuál es la conducta recomendada?", [
                    ("Reconstrucción quirúrgica preventiva de la cadera (VDRO femoral + acetabuloplastia de Dega + liberación de aductores/psoas).", True, "Correcto: con Reimers >40–50% en progresión la luxación completa es inminente y la reconstrucción temprana evita el dolor crónico y la destrucción cartilaginosa."),
                    ("Esperar hasta que la cadera se luxe completamente y le duela antes de operar.", False, "Esperar a que duela destruye la cabeza femoral y obliga a cirugías de salvamento con peores resultados."),
                    ("Indicar arnés de Pavlik por 3 meses.", False, "El arnés de Pavlik es inútil en niños de 5 años con espasticidad."),
                    ("Hacer resección proximal femoral de Castle en una cadera aún subluxada y con cartílago sano.", False, "La cirugía de salvamento se reserva para luxaciones crónicas dolorosas irreconstructibles en adolescentes."),
                ]),
                preg(3, "Un adolescente de 13 años con diplejía espástica (GMFCS III) a quien le alargaron los tendones de Aquiles a los 6 años camina hoy con las rodillas flexionadas 35° durante todo el apoyo ('crouch gait'), contractura fija de rodilla de 25° y rótula alta en la radiografía lateral. ¿Qué combinación quirúrgica corrige este problema?", [
                    ("Osteotomía femoral distal de extensión (DFEO) combinada con avance/acortamiento del tendón rotuliano (PTA).", True, "Correcto: la DFEO corrige la contractura fija en flexión y el avance patelar restaura la eficacia extensora del cuádriceps."),
                    ("Alargamiento adicional del tendón de Aquiles bilateral.", False, "Empeoraría aún más la caída en crouch gait."),
                    ("Alargamiento aislado agresivo de isquiotibiales sin tocar la contractura articular ni la rótula.", False, "Aumenta la inclinación pélvica anterior y no corrige la insuficiencia del aparato extensor."),
                    ("Férula nocturna blanda sin cirugía.", False, "No corrige una contractura fija ósea/capsular de 25° ni la rótula alta."),
                ]),
                preg(4, "Un niño de 9 años con PCI presenta marcha con rodilla rígida ('stiff-knee gait'), arrastrando la punta del pie durante la fase de balanceo, con prueba de Duncan-Ely positiva y actividad inapropiada del recto femoral en el laboratorio de marcha. ¿Qué procedimiento corrige específicamente esta alteración?", [
                    ("Transferencia distal del tendón del recto femoral hacia los isquiotibiales mediales.", True, "Correcto: convierte el recto femoral espástico de freno extensor durante el balanceo en un coadyuvante de flexión."),
                    ("Tenotomía del tendón rotuliano completo.", False, "Destruiría por completo la extensión de rodilla impidiendo pararse."),
                    ("Osteotomía desrotadora de tibia.", False, "No resuelve la co-contracción del recto femoral."),
                    ("Artrodesis de rodilla.", False, "Destruye la marcha funcional."),
                ]),
                preg(5, "Un adolescente de 14 años con PCI cuadripléjica GMFCS V presenta escoliosis neuromuscular en 'C' de 62° con oblicuidad pélvica severa que le impide permanecer sentado sin apoyarse con las manos. ¿Cuál es el tratamiento definitivo?", [
                    ("Artrodesis vertebral posterior instrumentada larga (T2 a pelvis con tornillos ilíacos o S2AI).", True, "Correcto: curvas >45–50° progresivas en GMFCS IV–V requieren fusión larga hasta la pelvis para restaurar equilibrio sentado y proteger función respiratoria."),
                    ("Corsé rígido de Boston hasta que cierre la fisis de Risser 5 porque entonces dejará de progresar.", False, "Los corsés no frenan la escoliosis neuromuscular y esta continúa progresando incluso tras la madurez ósea."),
                    ("Fusión selectiva corta de T6 a L1.", False, "Dejar libre la pelvis provoca descompensación rápida y empeoramiento de la oblicuidad pélvica."),
                    ("Toxina botulínica paravertebral cada 3 meses.", False, "Ineficaz para corregir una escoliosis estructural de 62°."),
                ]),
                preg(6, "¿Cuál es la principal ventaja del concepto SEMLS (Cirugía Multinivel en un Solo Evento) en niños deambuladores con PCI?", [
                    ("Alinea simultáneamente todas las articulaciones y brazos de palanca óseos en una sola cirugía y un solo periodo de rehabilitación, evitando el 'síndrome de cumpleaños'.", True, "Correcto: evita múltiples ingresos repetitivos y el desequilibrio que produce operar un solo nivel aislado."),
                    ("Elimina por completo la lesión cerebral original.", False, "Ninguna cirugía ortopédica cura la lesión cerebral primaria."),
                    ("Evita la necesidad de fisioterapia y ortesis AFO tras la cirugía.", False, "La rehabilitación postoperatoria y el uso de AFO son fundamentales para consolidar las ganancias de SEMLS."),
                    ("Permite operar siempre antes de los 2 años de edad.", False, "SEMLS suele realizarse cuando el patrón de marcha maduró (típicamente 6–10 años)."),
                ]),
                preg(7, "Un niño de 4 años con PCI cuadripléjica GMFCS IV tiene en su primera radiografía de pelvis un porcentaje de migración de Reimers de 34% bilateral (sin displasia acetabular grave) y abducción limitada a 25°. ¿Cuál es el procedimiento preventivo más adecuado a esta edad?", [
                    ("Liberación quirúrgica de partes blandas (tenotomía bilateral de aductor largo/gracilis y liberación de iliopsoas) + vigilancia radiográfica continua.", True, "Correcto: en niños pequeños con MP entre 30–40% y acetábulo aún conservado, equilibrar los aductores/psoas previene o retrasa la subluxación progresiva."),
                    ("Resección proximal femoral de Castle bilateral.", False, "Salvamento extremo jamás indicado en un niño de 4 años con cadera reducida."),
                    ("Prótesis total de cadera bilateral.", False, "Contraindicada en la infancia."),
                    ("Suspender radiografías de pelvis hasta los 15 años.", False, "La vigilancia periódica debe mantenerse hasta la madurez esquelética."),
                ]),
                preg(8, "En un adolescente de 15 años con PCI hemiplejía espástica con buena sensibilidad y control voluntario pero muñeca flexionada y desviada a cubital por hiperactividad del flexor cubital del carpo (FCU), ¿qué transferencia tendinosa mejora la posición funcional de la muñeca y la prensión?", [
                    ("Transferencia del flexor cubital del carpo (FCU) al extensor radial corto del carpo (ECRB).", True, "Correcto: la transferencia FCU -> ECRB elimina una fuerza deformante en flexión/desviación cubital y la convierte en extensora funcional de muñeca."),
                    ("Tenotomía de todos los flexores profundos de los dedos.", False, "Aboliría toda capacidad de agarre de la mano."),
                    ("Resección de la primera fila del carpo sin balance tendinoso.", False, "No corrige la fuerza deformante espástica."),
                    ("Inmovilización con yeso durante 1 año.", False, "No corrige la espasticidad crónica y produce atrofia."),
                ]),
            ],
            "caso": {
                "titulo": "Niño de 8 años con diplejía espástica GMFCS II y marcha en puntillas",
                "intro": "Un niño de 8 años con antecedente de prematuridad (29 semanas) y parálisis cerebral espástica tipo diplejía (GMFCS II) camina de forma independiente, pero se cansa rápido y apoya principalmente en antepié con rotación interna de rodillas.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Al explorar sus tobillos (con el retropié bloqueado en ligera inversión), la dorsiflexión llega a -10° con las rodillas extendidas, pero alcanza +15° al flexionar las rodillas a 90°; además tiene anteversión femoral severa (RI 85°, RE 5°) con pies en neutro. ¿Qué estudio y filosofía de tratamiento eliges?",
                        "opciones": [
                            {"t": "Planificar una Cirugía Multinivel en un Solo Evento (SEMLS) apoyada idealmente en laboratorio de marcha, abordando tanto el gastrocnemio como el brazo de palanca rotacional femoral en un solo tiempo.", "ok": True, "next": "n2", "fb": "Exacto: corregir simultáneamente partes blandas y brazos de palanca óseos evita cirugías repetidas cada año."},
                            {"t": "Hacer solo una tenotomía percutánea completa de ambos Aquiles hoy y ver en dos años qué pasa con las caderas.", "ok": False, "next": "n1", "fb": "Cortar el Aquiles en zona 3 en diplejía causa crouch gait y operar un solo nivel perpetúa el síndrome de cumpleaños."},
                            {"t": "Declararlo inoperable y prescribir silla de ruedas definitiva.", "ok": False, "next": "n1", "fb": "Es un deambulador comunitario GMFCS II que se beneficia enormemente de SEMLS."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Para corregir el equino de este niño con prueba de Silfverskiöld positiva (contractura exclusiva del gastrocnemio), ¿qué técnica específica ejecutas en el tríceps sural?",
                        "opciones": [
                            {"t": "Recesión aponeurótica selectiva del gastrocnemio en zona 2 (técnica de Strayer o Vulpius), dejando intactas las fibras y la potencia del músculo sóleo.", "ok": True, "next": "n3", "fb": "Correcto: preserva el acoplamiento flexión plantar-extensión de rodilla del sóleo y protege contra el crouch gait."},
                            {"t": "Alargamiento en Z del tendón de Aquiles en zona 3 llevando el tobillo a +30° de dorsiflexión.", "ok": False, "next": "n2", "fb": "El sobrealargamiento del Aquiles en diplejía espástica es la causa principal de marcha agazapada iatrogénica."},
                            {"t": "Artrodesis tibiotalar bilateral en 0°.", "ok": False, "next": "n2", "fb": "Completamente innecesaria y destructiva en un tobillo móvil."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Además de la recesión de Strayer y la osteotomía femoral desrotadora bilateral, ¿qué elemento postoperatorio es clave para consolidar el resultado en los siguientes 6 a 12 meses?",
                        "opciones": [
                            {"t": "Control adecuado del dolor y espasmos en el postoperatorio inmediato, movilización/carga precoz segura, uso de ortesis AFO adaptadas y fisioterapia orientada a fuerza y marcha.", "ok": True, "next": "fin", "fb": "Excelente: en SEMLS la cirugía prepara la biomecánica, pero la rehabilitación estructurada y las AFO materializan la ganancia funcional."},
                            {"t": "Mantener al niño 6 meses en cama sin fisioterapia.", "ok": False, "next": "n3", "fb": "La inmovilización prolongada provoca pérdida profunda de fuerza y osteopenia."},
                            {"t": "Suspender definitivamente todo control radiográfico de caderas.", "ok": False, "next": "n3", "fb": "Se mantiene vigilancia clínica y radiográfica acorde a su evolución hasta la madurez."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: aplicaste la prueba de Silfverskiöld, elegiste recesión selectiva de gastrocnemio dentro de una estrategia SEMLS evitando el crouch gait y aseguraste la rehabilitación integral.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos de parálisis cerebral infantil desde el enfoque estratégico del ortopedista R2. Recuerda nuestra premisa central: la lesión neurológica no avanza, pero el crecimiento del niño hace que las contracturas y palancas óseas sí avancen. Hoy vamos a dominar GMFCS, la vigilancia de cadera de Reimers, la prueba de Silfverskiöld y la filosofía SEMLS.",
                "puentes": [
                    "Empecemos ordenando los tipos motores, la escala funcional GMFCS y el paso de espasticidad dinámica a contractura fija.",
                    "Entremos a la prioridad número uno en GMFCS cuatro y cinco: vigilancia de cadera con el porcentaje de migración de Reimers y la reconstrucción VDRO más Dega.",
                    "Ahora repasemos la prueba más rentable del tobillo en PCI: Silfverskiöld y por qué jamás debes sobrealargar el Aquiles en una diplejía.",
                    "Pasemos al enfoque moderno SEMLS: cirugía multinivel en un solo tiempo, transferencia del recto femoral y manejo de la marcha agazapada.",
                    "Veamos el trabajo conjunto con toxina botulínica, baclofeno, miembro superior espástico y la escoliosis neuromuscular fusionada hasta pelvis.",
                    "Revisemos el uso correcto de ortesis AFO y los cuidados perioperatorios que previenen espasmos y fracturas osteopénicas.",
                    "Cerremos con los cuatro errores quirúrgicos prohibidos y la importancia de detectar distonía oculta antes de transferir tendones.",
                ],
                "cierre": "Gran trabajo con un tema exigente. Llévate cuatro reglas inquebrantables: vigila las caderas con Reimers antes de que duelan, haz Silfverskiöld siempre antes de tocar un Aquiles, piensa en SEMLS para evitar el síndrome de cumpleaños y fusiona la escoliosis neuromuscular progresiva hasta la pelvis. Cerremos el bloque con displasias esqueléticas y osteogénesis imperfecta.",
            },
        },

        # =====================================================================
        # TEMA 5: Displasias esqueléticas y osteogénesis imperfecta
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-ped2-displasias-oi",
            "titulo": "Displasias esqueléticas y osteogénesis imperfecta",
            "anio": "R2",
            "bloque": 4,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Acondroplasia (FGFR3), C1-C2, exostosis múltiple y OI (Sillence)",
            "minutos": 18,
            "preguntaInicial": "Un niño de 6 años con displasia espondiloepifisaria congénita (o síndrome de Morquio) va a entrar a quirófano para una osteotomía de rodilla: ¿qué estudio cervical es OBLIGATORIO antes de la intubación anestésica y por qué puede salvarle la vida?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "Aunque cada displasia esquelética individual es poco frecuente, en conjunto superan las 450 entidades y el residente de traumatología y ortopedia las enfrentará en quirófano, urgencias y consulta externa. Reconocer sus defectos moleculares clásicos, sus riesgos vitales anestésicos (estenosis del agujero magno e inestabilidad atlantoaxial C1–C2) y el tratamiento moderno de la osteogénesis imperfecta con bifosfonatos y clavos telescópicos marca la diferencia entre una práctica segura y un desastre evitable.",
                "secciones": [
                    {
                        "titulo": "Enfoque diagnóstico de la talla baja desproporcionada y displasias esqueléticas",
                        "rotulos": [
                            "Talla baja proporcionada frente a desproporcionada (rizomélica, mesomélica, acromélica)",
                            "Afectación anatómica: epifisaria, metafisaria, diafisaria y espondilo-epifisaria",
                            "Mapa molecular esencial para examen y consulta (FGFR3, COL2A1, COL1A1, EXT1/2)",
                        ],
                        "puntos": [
                            "El primer filtro ante un niño con talla baja (<percentil 3) consiste en medir la relación entre el segmento superior (tronco) y el segmento inferior (piernas) junto con la envergadura de los brazos. Las causas endocrinas, nutricionales o constitucionales suelen producir talla baja PROPORCIONADA; en cambio, las displasias esqueléticas generan talla baja DESPROPORCIONADA que se clasifica en dos grandes grupos: tronco corto (displasias espondiloepifisarias o mucopolisacaridosis) o extremidades cortas, subdivididas según el segmento más acortado en rizomélica (húmero y fémur proximales, ejemplo clásico acondroplasia), mesomélica (antebrazo y pierna) y acromélica (manos y pies).",
                            "En el mapa radiográfico sistemático (serie ósea de displasia) observa qué zona del hueso está alterada: la EPÍFISIS (displasia epifisaria múltiple —MED— y displasia espondiloepifisaria —SED—, que causan artrosis precoz de caderas y rodillas e imitan enfermedad de Perthes bilateral simétrica), la METÁFISIS (condrodisplasia metafisaria de Schmid, que imita raquitismo pero con calcio/fósforo normales), o la DIÁFISIS (osteogénesis imperfecta, osteopetrosis y enfermedad de Camurati-Engelmann).",
                            "Cinco asociaciones gen-enfermedad son de dominio obligado para el R2: FGFR3 (ganancia de función -> acondroplasia e hipocondroplasia), COL2A1 (colágeno tipo II -> displasia espondiloepifisaria congénita y síndrome de Stickler), COL1A1 / COL1A2 (colágeno tipo I -> osteogénesis imperfecta), EXT1 / EXT2 (exostosis múltiple hereditaria) y COMP (pseudoacondroplasia y displasia epifisaria múltiple).",
                        ],
                        "figura": fig_svg("r2-ped2-displasias-oi", "Acondroplasia, vigilancia cervical C1–C2, clasificación de Sillence y manejo moderno de osteogénesis imperfecta."),
                    },
                    {
                        "titulo": "Acondroplasia: genética, emergencias neuroquirúrgicas y ortopedia de miembros",
                        "rotulos": [
                            "Mutación FGFR3 (G380R), fenotipo clásico e inteligencia normal",
                            "Estenosis del agujero magno en lactantes y estenosis lumbar en adultos",
                            "Cifosis toracolumbar del lactante y genu varo (crecimiento guiado / osteotomía)",
                        ],
                        "puntos": [
                            "La acondroplasia es la displasia esquelética con talla baja desproporcionada más frecuente (~1 en 25,000 nacidos vivos), causada por una mutación puntual activadora (ganancia de función, G380R) del receptor FGFR3 que frena la zona PROLIFERATIVA de la osificación endocondral (respetando la osificación intramembranosa, por lo que la bóveda craneal y las clavículas crecen normalmente). Su herencia es autosómica dominante, pero el 80% se debe a mutaciones espontáneas de novo asociadas a edad paterna avanzada. Sus rasgos clínicos clásicos son acortamiento rizomélico de extremidades, macrocefalia con frente prominente e hipoplasia mediofacial, mano en tridente, hiperlordosis lumbar e inteligencia completamente normal.",
                            "La prioridad vital número uno en el lactante con acondroplasia es la ESTENOSIS DEL AGUJERO MAGNO (compresión cervicomedular), causa principal de apnea central y muerte súbita infantil en menores de un año: todo lactante diagnosticado requiere evaluación neurológica estrecha, polisomnografía y resonancia magnética craneocervical para descomprimir quirúrgicamente de manera oportuna si existe compresión medular o mielomalacia. Al crecer hacia la adolescencia y vida adulta, el acortamiento congénito de los pedículos vertebrales (estrechamiento progresivo de la distancia interpedicular de L1 a L5 en la radiografía AP —lo opuesto a la columna normal—) provoca estenosis del canal lumbar sintomática con claudicación neurogénica que requiere laminectomía descompresiva multinivel.",
                            "En el plano ortopédico vigila dos problemas frecuentes: primero, la cifosis toracolumbar flexible del lactante (que suele resolver al iniciar la marcha si se prohíbe sentarlo sin soporte en asientos blandos tipo hamaca durante el primer año; solo si persiste rígida >40–50° a los 3–5 años requiere corsé o cirugía); y segundo, el genu varo progresivo (frecuentemente acompañado de sobrecrecimiento relativo del peroné y laxitud lateral), que se trata si es sintomático o severo con hemiepifisiodesis guiada o osteotomía tibial/femoral valguizante. En años recientes, el análogo de péptido natriurético tipo C (vosoritida) aprobado desde la infancia inhibe la señalización excesiva de FGFR3 incrementando la velocidad de crecimiento longitudinal.",
                        ],
                        "figura": fig_svg("r2-ped2-displasias-oi", "Vigilancia crítica del agujero magno, estenosis lumbar y manejo ortopédico de extremidades en acondroplasia."),
                    },
                    {
                        "titulo": "Inestabilidad cervical C1–C2 en displasias esqueléticas y síndromes asociados",
                        "rotulos": [
                            "Displasia espondiloepifisaria (SED), síndrome de Morquio (MPS IV) y síndrome de Down",
                            "Evaluación preoperatoria obligatoria con Rx dinámicas C1–C2 y RM",
                            "Pseudoacondroplasia (COMP) frente a acondroplasia",
                        ],
                        "puntos": [
                            "Nunca lleves a quirófano a un niño con displasia espondiloepifisaria congénita (SED, mutación COL2A1), mucopolisacaridosis tipo IV (síndrome de Morquio, deficiencia enzimática con acumulación de queratán sulfato y cuerpos vertebrales con 'pico central anterior'), displasia diastrófica (orejas en coliflor, pulgar de autoestopista, PEVAC rígido) o síndrome de Down sin haber evaluado previamente la estabilidad atlantoaxial C1–C2. Estas entidades asocian hipoplasia o aplasia de la apófisis odontoides y laxitud del ligamento transverso: una simple hiperextensión del cuello durante la intubación endotraqueal puede provocar tetraplejía irreversible o muerte.",
                            "El protocolo preanestésico obligatorio consiste en radiografías laterales cervicales en flexión y extensión controladas voluntariamente por el paciente (evaluando el intervalo atlanto-odontoideo anterior —ADI >4.5–5 mm patológico en niños— y el espacio disponible para la médula —SAC <13–14 mm—) complementadas con resonancia magnética cervical ante cualquier inestabilidad o signo de mielopatía (hiperreflexia, debilidad, clonus o pérdida de hitos motores). Ante inestabilidad significativa (>8 mm o compresión medular) se realiza artrodesis cervical posterior C1–C2 (o occipitocervical) antes de otras cirugías electivas.",
                            "Aprende también a diferenciar la pseudoacondroplasia (mutación COMP) de la acondroplasia: en la pseudoacondroplasia la cara y la cabeza son completamente NORMALES (sin macrocefalia ni hipoplasia mediofacial), el diagnóstico suele notarse recién entre los 2 y 3 años al caminar, y presenta hiperlaxitud ligamentaria severa con deformidades de rodilla en 'ráfaga de viento' (una en varo y otra en valgo) y artrosis temprana de caderas.",
                        ],
                        "figura": fig_svg("r2-ped2-displasias-oi", "Protocolo de cribado preanestésico de la unión craneocervical en SED, Morquio y síndrome de Down."),
                        "ejercicio": {
                            "pregunta": "¿Qué dos hallazgos clínicos diferencian rápidamente en consulta a un niño con pseudoacondroplasia (COMP) de uno con acondroplasia (FGFR3)?",
                            "respuesta": "En la pseudoacondroplasia la cara y el tamaño craneal son completamente normales (sin frente prominente ni hipoplasia mediofacial) y la hiperlaxitud articular es marcada con rodillas frecuentemente en ráfaga de viento y artrosis precoz.",
                        },
                    },
                    {
                        "titulo": "Exostosis múltiple hereditaria (MHE) y displasia fibrosa",
                        "rotulos": [
                            "Genética (EXT1/EXT2), deformidades del antebrazo y riesgo de condrosarcoma",
                            "Signos de alarma de transformación maligna en adultos (>1.5–2 cm capa cartilaginosa)",
                            "Displasia fibrosa (GNAS), síndrome de McCune-Albright y deformidad en cayado de pastor",
                        ],
                        "puntos": [
                            "La exostosis múltiple hereditaria (osteocondromatosis múltiple, herencia autosómica dominante por mutaciones en los genes supresores tumorales EXT1 y EXT2) provoca múltiples osteocondromas sésiles o pediculados que brotan de las metáfisis alejándose de las articulaciones (con continuidad demostrable de la cortical y de la médula ósea con el hueso huésped). En niños puede producir discrepancia de longitud, acortamiento relativo del cúbito con arqueamiento radial y luxación de cabeza radial (clasificación de Masada), así como valgo de tobillo por acortamiento del peroné. Los osteocondromas dejan de crecer al cerrarse las fisis y solo se resecan si causan dolor mecánico, compresión neurovascular o deformidad progresiva.",
                            "La complicación tardía más temida de la MHE es la degeneración maligna hacia condrosarcoma secundario (~1–5% en MHE frente a <1% en osteocondroma solitario), especialmente en lesiones axiales (pelvis, escápula, fémur proximal). Advierte a todo paciente adulto con MHE sobre las dos señales de alarma absolutas: dolor nuevo o crecimiento renovado de una lesión después de la madurez esquelética; la resonancia magnética mide el grosor de la capa cartilaginosa hialina —un espesor mayor de 1.5 a 2.0 cm en un adulto es altamente sospechoso de condrosarcoma y exige referencia inmediata a oncología ortopédica.",
                            "Otra entidad fibro-ósea clave de R2 es la displasia fibrosa (mutación somática postcigótica del gen GNAS, no hereditaria, que sustituye hueso normal por tejido fibroso con aspecto radiográfico en 'vidrio esmerilado'). Puede ser monostótica o poliostótica —y asociarse a manchas café con leche de bordes irregulares ('costa de Maine') y pubertad precoz en el síndrome de McCune-Albright—. En el fémur proximal produce la clásica deformidad en 'cayado de pastor' (coxa vara severa) propensa a fracturas por fatiga que requieren osteotomía valguizante y fijación intramedular estable (los injertos óseos corticales/esponjosos suelen reabsorberse dentro de la lesión, por lo que manda el soporte metálico intramedular).",
                        ],
                        "figura": fig_svg("r2-ped2-algoritmo-marcha", "Vigilancia de osteocondromas en exostosis múltiple hereditaria y criterios de sospecha de condrosarcoma."),
                    },
                    {
                        "titulo": "Osteogénesis imperfecta (OI): genética, clasificación de Sillence y diagnóstico diferencial",
                        "rotulos": [
                            "Defecto cuantitativo frente a cualitativo del colágeno tipo I (COL1A1/COL1A2)",
                            "Los cuatro tipos clásicos de Sillence (I a IV) y el tipo V hiperplásico",
                            "Diferenciación rigurosa entre osteogénesis imperfecta y maltrato infantil",
                        ],
                        "puntos": [
                            "La osteogénesis imperfecta ('enfermedad de los huesos de cristal') es un trastorno hereditario del tejido conectivo causado en el 85–90% de los casos por mutaciones autosómicas dominantes en los genes COL1A1 o COL1A2 que codifican las cadenas alfa del colágeno tipo I. El mecanismo molecular explica la severidad clínica: los defectos CUANTITATIVOS (menor cantidad de colágeno estructuralmente normal) producen formas leves, mientras que los defectos CUALITATIVOS (sustitución de glicina en la triple hélice generando colágeno defectuoso) producen formas graves y deformantes. Además de fragilidad ósea y osteopenia generalizada, afecta otras estructuras ricas en colágeno tipo I: escleras azuladas, dentinogénesis imperfecta (dientes translúcidos y frágiles), pérdida auditiva precoz por otosclerosis e hiperlaxitud ligamentaria.",
                            "La clasificación clínica de Sillence ordena los cuatro tipos clásicos: Tipo I (la más frecuente y leve, defecto cuantitativo, escleras AZULES, estatura casi normal, fracturas al iniciar la marcha que disminuyen tras la pubertad); Tipo II (perinatal letal por insuficiencia respiratoria y fracturas intrauterinas múltiples con costillas arrosariadas); Tipo III (la forma sobreviviente más severa y progresivamente deformante, talla muy baja, escleras grises/blancas con el tiempo, fracturas múltiples, fémures arqueados en acordeón, dentinogénesis imperfecta y escoliosis/impresión basilar); y Tipo IV (severidad moderada con escleras BLANCAS o levemente azuladas al nacer, lo que dificulta más su reconocimiento). El Tipo V (mutación IFITM5) se distingue por formación de callos óseos hiperplásicos exuberantes (imitadores de osteosarcoma), calcificación de la membrana interósea del antebrazo y luxación de cabeza radial.",
                            "En urgencias pediátricas, el tipo IV (escleras blancas sin antecedente familiar por mutación de novo) es el principal imitador médico del maltrato infantil. A favor de OI orientan: osteopenia radiográfica difusa, huesos wormianos (>10 huesos accesorios en las suturas craneales), fracturas de huesos largos con trauma mínimo documentado, hipoacusia o fracturas familiares y ausencia de lesiones metafisarias en esquina o hematomas TEN-4; ante duda real se solicita secuenciación genética del panel COL1A1/COL1A2 junto con la evaluación multidisciplinaria.",
                        ],
                        "figura": fig_svg("r2-ped2-displasias-oi", "Clasificación de Sillence (I–IV) y manejo médico-quirúrgico integral de la osteogénesis imperfecta."),
                    },
                    {
                        "titulo": "Tratamiento moderno de la OI: bifosfonatos y clavos telescópicos (Fassier-Duval)",
                        "rotulos": [
                            "Efecto de los bifosfonatos IV (pamidronato / ácido zoledrónico) en niños con OI",
                            "Principio de las osteotomías múltiples y clavo telescópico Fassier-Duval",
                            "Por qué las placas rígidas están proscritas en huesos largos con OI",
                        ],
                        "puntos": [
                            "El tratamiento de la osteogénesis imperfecta moderada y severa es multidisciplinario y se apoya en dos pilares transformadores: farmacológico y quirúrgico. Farmacológicamente, los ciclos intravenosos de BIFOSFONATOS (pamidronato o ácido zoledrónico) inhiben la resorción osteoclástica desmedida, engrosan la cortical ósea, disminuyen el dolor óseo crónico, reducen la incidencia de fracturas vertebrales por compresión (incluso permitiendo remodelación de cuerpos vertebrales en niños pequeños) y dejan unas características bandas metafisarias transversales densas ('líneas de cebra') visibles en cada ciclo en las radiografías.",
                            "Quirúrgicamente, cuando un niño con OI tipos III o IV desarrolla arqueamiento progresivo de fémures o tibias o fracturas repetitivas que le impiden pararse y caminar, el tratamiento estándar es la realineación mediante osteotomías múltiples (técnica de Sofield-Millar) estabilizadas con un CLAVO INTRAMEDULAR TELESCÓPICO (como el clavo de Fassier-Duval). Este implante ingenioso consta de una vaina externa 'hembra' anclada en la metáfisis/epífisis proximal y un vástago interno 'macho' roscado que atraviesa el centro de la fisis distal y se ancla en la epífisis distal: a medida que el hueso del niño crece, los dos componentes se deslizan telescópicamente alargándose junto con el fémur o la tibia, brindando férula interna continua y reduciendo drásticamente las reoperaciones frente a clavos rígidos fijos.",
                            "Regla biomecánica absoluta en OI: JAMÁS utilices placas con tornillos en las diáfisis de fémur o tibia de un niño con OI, porque el cambio brusco de rigidez en los extremos de la placa crea elevadores de estrés ('stress risers') que garantizan una nueva fractura peri-implante en semanas. Además, vigila siempre la unión craneocervical en OI tipo III y IV (riesgo de invaginación o impresión basilar con cefalea occipital y signos de tronco encefálico) y recuerda que la consolidación de una fractura en OI ocurre en tiempo normal —el problema es la calidad mecánica del hueso, no la velocidad de callo—.",
                        ],
                        "figura": fig_png("inf-nb3-femur-fuerzas", "Principio de soporte intramedular axial continuo frente a la prohibición de placas rígidas creadoras de concentradores de estrés en OI."),
                        "ejercicio": {
                            "pregunta": "¿Por qué en fracturas o deformidades diafisarias de fémur en niños con osteogénesis imperfecta se prefiere un clavo intramedular telescópico (Fassier-Duval) y se evitan las placas con tornillos?",
                            "respuesta": "Porque el clavo telescópico protege toda la longitud del hueso conforme crece el niño, mientras que una placa rígida crea concentradores de estrés en sus extremos que precipitan fracturas peri-implante repetitivas en hueso osteopénico.",
                        },
                    },
                    {
                        "titulo": "Osteopetrosis y resumen de seguridad anestésica en displasias",
                        "rotulos": [
                            "Osteopetrosis ('hueso de mármol'): fallo osteoclástico y dificultad técnica de fresado",
                            "Checklist preoperatorio del R2 ante cualquier paciente con displasia esquelética",
                            "Consejo genético y enfoque de calidad de vida",
                        ],
                        "puntos": [
                            "En el polo opuesto de densidad mineral se encuentra la osteopetrosis ('enfermedad de Albers-Schönberg' o hueso de mármol), causada por fallo en la resorción ósea de los osteoclastos (por ejemplo, defecto de la anhidrasa carbónica II o bomba de protones): los huesos lucen extremadamente blancos y densos en la radiografía ('vértebras en sándwich' y 'hueso dentro de hueso'), pero carecen de remodelación y son paradójicamente FRÁGILES como la tiza, fracturándose con trazos transversos limpios. Además, la obliteración del canal medular provoca pancitopenia (anemia, infecciones) y compresión de pares craneales. Si operas una fractura en osteopetrosis prepárate con múltiples brocas nuevas de acero/tungsteno, irrigación fría constante y placas bloqueadas o implantes extramedulares, porque intentar fresar un canal inexistente rompe brocas y quema el hueso.",
                            "Antes de llevar a quirófano a cualquier niño con displasia esquelética ejecuta este checklist de cuatro puntos: 1) vía aérea y unión craneocervical (estenosis del agujero magno en acondroplasia; estabilidad C1–C2 en SED, Morquio y Down; impresión basilar en OI); 2) posicionamiento acolchado meticuloso en mesa quirúrgica (evitando fracturas iatrogénicas en OI); 3) disponibilidad de implantes pediátricos de tamaño y geometría adecuados (clavos telescópicos, brocas extra en osteopetrosis); y 4) coordinación con genética, neumología y endocrinología pediátrica.",
                            "Recuerda finalmente que el éxito en displasias esqueléticas no se mide por 'normalizar' radiografías estéticas, sino por preservar la función neurológica, la marcha independiente y la autonomía del paciente.",
                        ],
                        "figura": fig_png("bases-nb3-biomateriales", "Selección racional de implantes y precauciones técnicas ante alteraciones extremas de la densidad y geometría ósea."),
                    },
                ],
                "guias": [
                    {"nombre": "American Academy of Pediatrics — Health Supervision for Children With Achondroplasia", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32312912/"},
                    {"nombre": "PMC — Osteogenesis Imperfecta: Multidisciplinary Medical and Surgical Management", "anio": 2021, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8299441/"},
                    {"nombre": "PubMed — Cervical Spine Instability in Skeletal Dysplasias: Preoperative Evaluation", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31094943/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Qué gen y qué zona fisaria se afectan en la acondroplasia y cuál es su modo de herencia?", "Mutación de ganancia de función del gen FGFR3 (G380R) que inhibe la zona proliferativa fisaria; herencia autosómica dominante (80% mutación de novo)."),
                card(2, "¿Cuál es la principal causa de muerte súbita infantil en lactantes con acondroplasia y cómo se vigila?", "Estenosis del agujero magno (compresión cervicomedular con apnea central); vigilancia clínica, polisomnografía y RM craneocervical."),
                card(3, "¿Qué patrón radiográfico lumbar clásico predispone a estenosis espinal en adultos con acondroplasia?", "Estrechamiento progresivo de la distancia interpedicular de L1 hacia L5 (inverso a lo normal) y pedículos cortos."),
                card(4, "¿En qué entidades pediátricas es OBLIGATORIO descartar inestabilidad atlantoaxial C1–C2 antes de cualquier anestesia general?", "Displasia espondiloepifisaria (SED, COL2A1), síndrome de Morquio (MPS IV), displasia diastrófica y síndrome de Down."),
                card(5, "¿Cómo se distingue clínicamente la pseudoacondroplasia (COMP) de la acondroplasia (FGFR3)?", "En la pseudoacondroplasia la cara y el cráneo son completamente normales (sin macrocefalia ni hipoplasia mediofacial) y existe marcada hiperlaxitud articular."),
                card(6, "¿Qué genes se mutan en la exostosis múltiple hereditaria (MHE) y qué grosor de capa cartilaginosa en adultos sugiere condrosarcoma?", "Genes EXT1 y EXT2; dolor nuevo, crecimiento tras la madurez o capa cartilaginosa >1.5–2.0 cm en RM en adultos sugiere transformación maligna (~1–5%)."),
                card(7, "¿Qué aspecto radiográfico y qué deformidad femoral clásica produce la displasia fibrosa (gen GNAS)?", "Lesiones medulares en 'vidrio esmerilado' y deformidad en 'cayado de pastor' (coxa vara severa) del fémur proximal (asociada a síndrome de McCune-Albright)."),
                card(8, "¿Qué genes se mutan en la osteogénesis imperfecta y qué diferencia los defectos cuantitativos de los cualitativos?", "COL1A1 y COL1A2 (colágeno tipo I). Defectos cuantitativos (menos colágeno normal) dan OI tipo I leve; cualitativos (colágeno anómalo) dan formas graves (II, III y IV)."),
                card(9, "Resume los cuatro tipos clásicos de Sillence de la osteogénesis imperfecta.", "Tipo I: leve, escleras azules; Tipo II: letal perinatal; Tipo III: deformante severa sobreviviente; Tipo IV: moderada con escleras blancas (principal imitador de maltrato)."),
                card(10, "¿Qué signo radiográfico distintivo aparece en el cráneo de niños con OI y qué líneas dejan los bifosfonatos en los huesos largos?", "Huesos wormianos (>10 en suturas craneales) y 'líneas de cebra' metafisarias transversales densas por cada ciclo de bifosfonato IV."),
                card(11, "¿Cuál es el implante quirúrgico de elección para fémures/tibias deformados en OI y por qué se prohíben las placas rígidas?", "Clavo intramedular telescópico (Fassier-Duval) que se alarga al crecer el hueso; las placas rígidas crean concentradores de estrés ('stress risers') que causan fracturas peri-implante."),
                card(12, "¿Qué célula falla en la osteopetrosis ('hueso de mármol') y qué reto quirúrgico presenta?", "Fallo de resorción de los osteoclastos; el hueso hiperdenso es quebradizo como tiza y sin canal medular, rompiendo brocas e impidiendo el fresado convencional."),
            ],
            "preguntas": [
                preg(1, "Un lactante de 3 meses con diagnóstico clínico y genético de acondroplasia (FGFR3) acude a control pediátrico y ortopédico. ¿Cuál es la complicación potencialmente letal prioritaria que debes vigilar activamente durante el primer año de vida?", [
                    ("Estenosis del agujero magno con compresión cervicomedular y apnea central (evaluar con polisomnografía y RM craneocervical).", True, "Correcto: la estenosis del foramen magno es la causa número uno de muerte súbita infantil en acondroplasia."),
                    ("Fracturas intrauterinas múltiples con costillas arrosariadas.", False, "Eso corresponde a la osteogénesis imperfecta tipo II."),
                    ("Degeneración maligna a condrosarcoma en el primer año.", False, "La transformación maligna ocurre en adultos con exostosis múltiple hereditaria."),
                    ("Pancitopenia medular por obliteración del canal óseo.", False, "Eso es propio de la osteopetrosis infantil maligna."),
                ]),
                preg(2, "Un niño de 7 años con síndrome de Morquio (mucopolisacaridosis IV) será sometido a cirugía ortopédica de rodillas bajo anestesia general. ¿Qué valoración es OBLIGATORIA antes de pasarlo a quirófano?", [
                    ("Radiografías cervicales dinámicas en flexión y extensión (y RM si hay anomalía) para descartar hipoplasia odontoidea e inestabilidad atlantoaxial C1–C2.", True, "Correcto: Morquio, SED y síndrome de Down conllevan altísimo riesgo de lesión medular cervical durante la intubación."),
                    ("Arteriografía cerebral de cuatro vasos.", False, "No es el estudio indicado para estabilidad ósea cervical."),
                    ("Biopsia ósea de cresta ilíaca.", False, "Innecesaria para seguridad anestésica."),
                    ("Ningún estudio cervical si el niño no tiene dolor de cuello.", False, "La inestabilidad C1–C2 suele ser completamente asintomática hasta el momento catastrófico de la intubación."),
                ]),
                preg(3, "Un adulto de 28 años con exostosis múltiple hereditaria (MHE) nota que un osteocondroma de su pelvis izquierda que había estado quieto desde los 16 años comenzó a doler y crecer en los últimos 5 meses. La RM muestra una capa cartilaginosa hialina de 2.8 cm de espesor. ¿Cuál es el diagnóstico más probable?", [
                    ("Transformación maligna a condrosarcoma secundario.", True, "Correcto: dolor nuevo, crecimiento post-madurez y capa cartilaginosa >1.5–2.0 cm en RM en adultos son los signos cardinales de condrosarcoma secundario."),
                    ("Crecimiento fisiológico benigno residual de la fisis.", False, "A los 28 años todas las fisis están cerradas; un osteocondroma benigno no vuelve a crecer."),
                    ("Enfermedad de Sever tardía.", False, "Sever ocurre en niños de 8–12 años en el calcáneo."),
                    ("Osteogénesis imperfecta tipo V.", False, "La OI tipo V produce callo hiperplásico tras fractura, no osteocondromas con capa cartilaginosa."),
                ]),
                preg(4, "Una niña de 5 años con osteogénesis imperfecta tipo III (mutación cualitativa COL1A2) ya recibe ciclos IV de ácido zoledrónico pero ha sufrido cuatro fracturas del fémur derecho, que presenta un arqueamiento anterolateral severo de 40° impidiéndole pararse. ¿Cuál es el tratamiento quirúrgico de elección?", [
                    ("Osteotomías correctoras múltiples y estabilización con clavo intramedular telescópico (Fassier-Duval).", True, "Correcto: realinea el eje mecánico y proporciona soporte intramedular continuo conforme el fémur sigue creciendo."),
                    ("Placa bloqueada lateral de fémur de 4.5 mm.", False, "Las placas rígidas en huesos largos con OI provocan fracturas peri-implante en los extremos por concentración de estrés."),
                    ("Fijador externo circular durante 1 año.", False, "Los clavos externos se aflojan con facilidad en hueso osteopénico severo y dejan orificios débiles."),
                    ("Yeso pelvipédico prolongado sin alinear el arqueamiento.", False, "La inmovilización prolongada empeora la osteopenia por desuso y mantiene el brazo de palanca arqueado que vuelve a fracturarse."),
                ]),
                preg(5, "¿Qué tipo de osteogénesis imperfecta de Sillence cursa con fragilidad ósea moderada y escleras BLANCAS, convirtiéndose en el principal imitador diagnóstico del maltrato infantil cuando no hay antecedente familiar?", [
                    ("Tipo IV de Sillence.", True, "Correcto: las escleras normales/blancas del tipo IV hacen fácil pasarlo por alto si no se buscan osteopenia, huesos wormianos y panel genético."),
                    ("Tipo I de Sillence.", False, "El tipo I cursa clásicamente con escleras francamente azules."),
                    ("Tipo II de Sillence.", False, "El tipo II es perinatal letal con fracturas masivas desde el nacimiento."),
                    ("Acondroplasia clásica.", False, "La acondroplasia no cursa con fragilidad ósea ni fracturas múltiples."),
                ]),
                preg(6, "Un niño de 9 años con osteogénesis imperfecta tipo V sufre una fractura diafisaria de fémur. A las 5 semanas la radiografía muestra una masa calcificada gigantesca alrededor del foco de fractura que preocupa al médico de guardia por posible sarcoma. ¿Cuál es la característica típica de la OI tipo V?", [
                    ("Formación de callos óseos hiperplásicos benignos exuberantes (junto con calcificación de la membrana interósea del antebrazo y luxación de cabeza radial).", True, "Correcto: reconocer el callo hiperplásico benigno de la OI tipo V evita biopsias o cirugías oncológicas mutilantes innecesarias."),
                    ("Evolución obligatoria a osteosarcoma telangiectásico en 100% de los casos.", False, "Es un proceso hiperplásico reactivo benigno propio de la mutación IFITM5."),
                    ("Ausencia total de consolidación ósea en todos los pacientes.", False, "Los pacientes con OI consolidan en tiempo normal."),
                    ("Cierre inmediato del agujero magno.", False, "La estenosis del agujero magno es típica de acondroplasia."),
                ]),
                preg(7, "Una niña de 10 años con manchas café con leche de bordes irregulares y antecedente de pubertad precoz presenta coxa vara progresiva severa ('deformidad en cayado de pastor') en el fémur proximal izquierdo ocupado por una lesión medular homogénea en 'vidrio esmerilado'. ¿Cuál es el diagnóstico?", [
                    ("Displasia fibrosa poliostótica en el contexto de síndrome de McCune-Albright (mutación GNAS).", True, "Correcto: la tríada clásica de McCune-Albright es displasia fibrosa poliostótica, manchas café con leche ('costa de Maine') y endocrinopatía hiperfuncionante como pubertad precoz."),
                    ("Neurofibromatosis tipo 1.", False, "NF1 presenta manchas de bordes lisos ('costa de California') y arqueamiento anterolateral de tibia."),
                    ("Osteopetrosis benigna.", False, "Produce hueso hiperdenso en mármol, no lesiones en vidrio esmerilado."),
                    ("Displasia epifisaria múltiple.", False, "Afecta las epífisis articulares simulando Perthes bilateral."),
                ]),
                preg(8, "Un adulto joven con osteopetrosis benigna ('hueso de mármol', vértebras en sándwich) sufre una fractura transversa subtrocantérica de fémur tras un tropiezo leve. ¿Por qué esta cirugía representa un reto técnico extremo?", [
                    ("El hueso carece de canal medular y es extremadamente duro pero quebradizo, por lo que rompe brocas, se sobrecalienta al perforar y hace sumamente difícil el fresado intramedular.", True, "Correcto: exige planificación especial, múltiples brocas nuevas de tungsteno/acero con irrigación fría constante y con frecuencia fijación con placa bloqueada."),
                    ("El hueso es tan blando como esponja que los tornillos no agarran.", False, "Al contrario, es extraordinariamente denso por fallo osteoclástico."),
                    ("El defecto está en el colágeno tipo II del cartílago articular exclusivamente.", False, "El defecto es en la función resortiva de los osteoclastos."),
                    ("No requiere fijación porque consolida en 10 días con vendaje.", False, "Al carecer de remodelación osteoclástica normal, la consolidación es lenta y propensa a pseudoartrosis."),
                ]),
            ],
            "caso": {
                "titulo": "Niño de 6 años con displasia espondiloepifisaria programado para cirugía de rodilla",
                "intro": "Un niño de 6 años con talla baja desproporcionada de tronco corto y diagnóstico genético de displasia espondiloepifisaria congénita (mutación COL2A1) está programado para hemiepifisiodesis bilateral por genu valgo progresivo.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Al revisar el expediente el día previo en el pase de visita preoperatorio, notas que las radiografías de rodilla y los laboratorios están listos, pero no existe ningún estudio de la columna cervical. ¿Qué decides?",
                        "opciones": [
                            {"t": "Posponer la cirugía hasta obtener radiografías cervicales laterales en flexión y extensión controladas (y RM cervical si existe anomalía) para descartar hipoplasia odontoidea e inestabilidad C1–C2.", "ok": True, "next": "n2", "fb": "Exacto: en SED (COL2A1) la inestabilidad atlantoaxial puede ser silente y provocar lesión medular catastrófica durante la laringoscopia e intubación."},
                            {"t": "Operar mañana normalmente porque el niño no refiere dolor de cuello ni hormigueos.", "ok": False, "next": "n1", "fb": "La ausencia de síntomas NO descarta inestabilidad atlantoaxial peligrosa en SED o Morquio."},
                            {"t": "Pedir solo una radiografía de tórax para anestesia.", "ok": False, "next": "n1", "fb": "La placa de tórax no evalúa la articulación atlantoaxial C1–C2."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Las radiografías dinámicas muestran hipoplasia de la odontoides con un intervalo atlanto-odontoideo (ADI) que se abre a 9 mm en flexión, y la RM confirma estrechamiento crítico del canal medular en C1–C2 con contacto medular incipiente. ¿Cuál es la prioridad quirúrgica absoluta ahora?",
                        "opciones": [
                            {"t": "Referir y priorizar la estabilización/artrodesis cervical posterior C1–C2 (con neurocirugía/columna pediátrica e intubación fibroóptica despierta/en línea) ANTES de cualquier cirugía electiva de rodillas.", "ok": True, "next": "n3", "fb": "Correcto: proteger la médula espinal cervical es siempre la prioridad absoluta frente a una deformidad angular electiva de rodilla."},
                            {"t": "Colocar collarín blando de espuma durante la cirugía de rodillas y operar igual.", "ok": False, "next": "n2", "fb": "Un collarín blando no impide el desplazamiento C1–C2 durante la intubación ni trata una compresión medular real."},
                            {"t": "Indicar ejercicios diarios de flexo-extensión cervical forzada.", "ok": False, "next": "n2", "fb": "Peligrosísimo: podría precipitar tetraplejía aguda."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Un año después, con la columna cervical fusionada y estable, el niño regresa para sus rodillas y además sus padres preguntan qué otra articulación deben vigilar especialmente en SED. ¿Qué les explicas?",
                        "opciones": [
                            {"t": "Vigilar estrechamente las caderas (riesgo alto de coxa vara y artrosis epifisaria temprana) y mantener revisiones oftalmológicas periódicas por la asociación del colágeno tipo II con miopía alta y desprendimiento de retina.", "ok": True, "next": "fin", "fb": "Excelente: COL2A1 forma tanto el cartílago articular como el humor vítreo ocular; vigilar caderas y retina completa el cuidado integral de R2."},
                            {"t": "Una vez estable el cuello, la SED ya no produce problemas articulares.", "ok": False, "next": "n3", "fb": "Las displasias epifisarias predisponen de por vida a coxa vara y artrosis temprana."},
                            {"t": "Iniciar bifosfonatos IV porque la SED es igual a la osteogénesis imperfecta.", "ok": False, "next": "n3", "fb": "SED afecta colágeno tipo II cartilaginoso, no la densidad mineral ósea por colágeno tipo I."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: detuviste a tiempo una cirugía electiva para detectar una inestabilidad C1–C2 silente de alto riesgo, priorizaste la estabilización medular e integraste la vigilancia articular y oftalmológica del colágeno tipo II.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Cerramos nuestro segundo bloque de ortopedia pediátrica con un tema que separa a un residente promedio de un residente verdaderamente seguro en quirófano: displasias esqueléticas y osteogénesis imperfecta. Hoy vamos a conectar genética básica con decisiones que salvan vidas —desde el agujero magno en acondroplasia y la inestabilidad C1-C2 en SED y Morquio hasta los clavos telescópicos en OI.",
                "puentes": [
                    "Empecemos ordenando la talla baja desproporcionada y el mapa molecular esencial de cinco genes clave.",
                    "Entremos a la acondroplasia: FGFR3, la emergencia del agujero magno en el lactante y la estenosis lumbar del adulto.",
                    "Ahora el punto de seguridad anestésica más importante de toda la clase: inestabilidad atlantoaxial C1-C2 en SED, Morquio y síndrome de Down.",
                    "Revisemos la exostosis múltiple hereditaria con la alarma de condrosarcoma en adultos y la displasia fibrosa con su cayado de pastor.",
                    "Pasemos a la osteogénesis imperfecta: colágeno tipo uno, los cuatro tipos de Sillence, el tipo cinco hiperplásico y el diagnóstico diferencial con maltrato.",
                    "Veamos el tratamiento moderno de la OI: bifosfonatos intravenosos, clavos telescópicos Fassier-Duval y por qué prohibimos las placas rígidas.",
                    "Cerremos con la osteopetrosis de hueso de mármol y tu checklist preoperatorio definitivo en displasias esqueléticas.",
                ],
                "cierre": "¡Bloque 4 de TyO R2 completado! Terminamos toda la sección de Ortopedia Pediátrica I y II. Recuerda siempre: revisa C1–C2 antes de intubar en SED o Morquio, vigila el agujero magno en acondroplasia y jamás pongas una placa rígida diafisaria en osteogénesis imperfecta. En el siguiente bloque entraremos de lleno a infecciones osteoarticulares complejas y complicaciones de fracturas.",
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r2_block(4, lessons)


if __name__ == "__main__":
    main()
