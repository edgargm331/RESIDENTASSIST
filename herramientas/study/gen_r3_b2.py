"""Generador de TyO R3 Bloque 2: Artroplastia Primaria de Cadera y Rodilla.
Produce apps/study/galeria/tyo-r3-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r3_helpers import card, fig_png, fig_svg, preg, save_r3_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r3-art-atc-abordajes",
        "Artroplastia total de cadera (ATC) primaria: planificación, abordajes y tribología",
        "Plantillas preoperatorias · Posterolateral vs Lateral Directo vs Anterior Directo · Pares de fricción",
        [
            ("Abordaje Posterior", "Moore/Southern: preserva glúteo medio (0 % cojera abductora), excelente exposición femoral", "Históricamente mayor luxación posterior, hoy casi igualada reparando cápsula posterior y rotadores cortos + cabezas de 32–36 mm. Vigilar nervio ciático."),
            ("Lateral Directo", "Hardinge: menor tasa de luxación, pero divide el 1/3 anterior del glúteo medio", "NUNCA extender la división >5 cm proximal al trocánter mayor (lesión del nervio glúteo superior -> marcha de Trendelenburg)."),
            ("Anterior Directo", "Hueter/Smith-Petersen (Sartorio-RF vs TFL): plano internervioso verdadero, rápida recuperación", "Curva de aprendizaje empinada: riesgo de fractura femoral proximal/perforación, lesión del nervio femorocutáneo lateral (LFCN) y exposición femoral limitada."),
            ("Pares de Fricción", "Estándar actual: Cerámica o CoCr sobre Polietileno altamente entrecruzado (HXLPE)", "Cerámica-Cerámica: desgaste ultrabajo pero riesgo de chirrido ('squeaking') y fractura cerámica. Metal-Metal: abandonado por ALTR/pseudotumores e iones Co/Cr."),
        ],
        nota="El mejor abordaje es el que el cirujano ejecuta con reproducibilidad, correcta orientación de componentes y respeto tisular.",
    )
    write_clinical_svg(
        "r3-art-atc-biomecanica-svg",
        "Biomecánica en ATC: offset, centro de rotación, zona de seguridad y fijación",
        "Palanca abductora · Orientación combinada · Dorr A/B/C · Cementado vs No cementado",
        [
            ("Offset y Palanca", "Offset femoral: distancia horizontal del centro de rotación al eje diafisario femoral", "Restaurar el offset preserva el brazo de palanca del glúteo medio (menor fuerza reactiva articular, menos desgaste y menor luxación) sin alargar la pierna."),
            ("Zona de Seguridad", "Lewinnek clásico: inclinación 40° +/- 10° y anteversión 15° +/- 10° · Anteversión combinada 25–45°", "Hoy se integra la movilidad espinopélvica: una columna lumbar rígida fusionada reduce la retroversión pélvica al sentarse y exige mayor anteversión acetabular."),
            ("Fijación Femoral", "No cementado (osteointegración porosa: estabilidad axial/rotacional <50 um micromovimiento)", "Cementado (PMMA, cemento actúa como lechada/grout): de elección en fémur Dorr C (corticales delgadas 'tubo de estufa') y adultos mayores osteoporóticos."),
            ("Dismetría y Luxación", "Meta de longitud: diferencia <5–10 mm · Luxación posterior (flexión+aducción+RI) vs anterior", "La causa #1 de litigio en ATC es la discrepancia de longitud de miembros; comprobar siempre con referencias fijas, prueba de shuck y estabilidad en todo el arco."),
        ],
        nota="Medializar ligeramente la copa y aumentar proporcionalmente el offset femoral reduce las fuerzas reactivas de carga sobre el polietileno.",
    )
    write_clinical_svg(
        "r3-art-atr-balance",
        "Artroplastia total de rodilla (ATR) primaria: alineación, brechas y diseño CR vs PS",
        "Eje mecánico (0°) vs cinemático · Brecha de extensión y flexión rectangulares · Regla de la tabla 2×2",
        [
            ("Alineación y Cortes", "Corte femoral distal perpendicular al eje mecánico (5–7° valgo respecto al eje anatómico)", "Rotación externa femoral (~3° respecto a cóndilos posteriores, paralelo al eje transepicondíleo y perpendicular a línea de Whiteside) asegura brecha rectangular y tracking patelar."),
            ("Tabla 2×2 de Brechas", "Tensa en EXT + FLEX -> bajar tibia · Laxa en EXT + FLEX -> inserto más grueso", "Tensa SOLO en EXT -> liberar cápsula posterior o resecar fémur distal. Tensa SOLO en FLEX -> reducir talla femoral (posterior) o aumentar pendiente tibial posterior."),
            ("CR vs PS", "CR (retiene LCP): ahorra hueso en cajón, cinemática natural si LCP sano y sin deformidad severa", "PS (sustituye LCP con poste-leva): más predecible en deformidades severas, artritis inflamatoria o patelectomía; riesgo de 'patellar clunk' y fractura condilar en cajón."),
            ("Tracking Patelar", "Prueba 'sin pulgares' (no-thumb test): la rótula debe correr centrada sin subluxarse", "Malrotación interna femoral o tibial es la causa #1 de maltracking patelar y dolor anterior; nunca 'arreglar' un componente mal rotado solo con liberación lateral."),
        ],
        nota="Una brecha asimétrica o desbalanceada entre flexión y extensión provoca inestabilidad en flexión media o rigidez persistente.",
    )
    write_clinical_svg(
        "r3-art-atr-compleja",
        "Deformidades complejas en ATR primaria: varo, valgo, defectos óseos y unicompartimental",
        "Secuencia de liberaciones ligamentosas · Clasificación AORI · Indicaciones estrictas de UKA",
        [
            ("Rodilla en Varo", "Primero retirar TODOS los osteofitos mediales y liberar LCM profundo + cápsula posteromedial", "Secuencia progresiva: semimembranoso -> pie de ganso -> LCM superficial (si severo). En varo extremo considerar reducción ósea tibial medial ('reduction osteotomy')."),
            ("Rodilla en Valgo", "Afecta primero cóndilo femoral lateral (hipoplasia -> usar línea de Whiteside/TEA, NO cóndilos P)", "Liberación en 'pie-crusting': banda iliotibial (tensa en extensión) -> cápsula posterolateral -> LCL/poplíteo si persiste. Cuidar NERVIO PERONEO COMÚN (riesgo de parálisis por estiramiento)."),
            ("Defectos (AORI)", "Tipo 1 (metáfisis intacta) · Tipo 2A/2B (daño metafisario 1 o 2 cóndilos) · Tipo 3 (masivo)", "<5 mm: cemento/injerto. 5–10 mm: tornillos + cemento o cuñas metálicas. >10 mm: aumentos metálicos/conos de tantalio o mangas metafisarias + vástago intramedular."),
            ("Unicompartimental", "Indicada en artrosis aislada de 1 compartimento con LCA íntegro, deformidad corregible (<10–15°)", "Contraindicada en artritis inflamatoria (AR), deficiencia de LCA, contractura en flexión >10–15° o artrosis avanzada patelofemoral lateral/contralateral."),
        ],
        nota="En valgo severo con contractura en flexión, la corrección brusca estira el nervio peroneo común: vigilar y flexionar rodilla si hay déficit.",
    )
    write_clinical_svg(
        "r3-art-complicaciones-svg",
        "Complicaciones de artroplastia primaria: IPP (MSIS/ICM), Vancouver y aflojamiento",
        "Criterios MSIS 2018 · DAIR vs 2 tiempos · Clasificación Vancouver · Osteólisis aséptica",
        [
            ("IPP · Criterios MSIS", "Mayores (1 basta): fístula comunicante O 2 cultivos positivos con mismo germen", "Menores (puntaje >=6 = infectado): PCR/D-dímero, VSG, leucocitos sinoviales (>3,000 crónico / >10,000 agudo), % PMN (>80 % / >90 %), alfa-defensina/esterasa, histología."),
            ("Manejo de IPP", "Aguda (<4 sem posop o <3 sem hematógena) + implante fijo -> DAIR (desbridamiento + cambio PE)", "Crónica (>4 sem) o biofilm maduro -> recambio en 2 TIEMPOS (retiro + espaciador con antibiótico + IV 6 sem + reimplantación) o 1 tiempo en centros seleccionados."),
            ("Fracturas Vancouver", "Tipo A (trocánteres) · Tipo B (alrededor del vástago: B1 fijo, B2 flojo, B3 flojo + mal hueso) · Tipo C (distal)", "B1: placa bloqueada + cerclajes. B2: REVISIÓN con vástago largo que puentee la fractura (>2 diámetros corticales) + cerclajes. B3: vástago modular cónico estriado / aloinjerto."),
            ("Aflojamiento Aséptico", "Desgaste de polietileno -> partículas <1 um -> macrófagos (TNF-alfa, IL-1, RANKL) -> osteólisis", "Causa #1 histórica de revisión tardía en ATC (hoy reducida drásticamente con HXLPE). Diferenciar siempre de infección oculta antes de revisar."),
        ],
        nota="El error más caro en Vancouver B es tratar una B2 (vástago flojo) como si fuera B1 con placa aislada: fracasa en >50 % de los casos.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Artroplastia total de cadera (ATC) primaria
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-art-atc-primaria",
            "titulo": "Artroplastia total de cadera (ATC) primaria",
            "anio": "R3",
            "bloque": 2,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Indicaciones de ATC, plantillas digitales, abordajes quirúrgicos y pares de fricción",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 62 años con coxartrosis primaria severa que impide su vida diaria pregunta qué diferencia práctica existe entre un abordaje posterolateral, uno lateral directo y uno anterior directo, y qué par de fricción tiene mejor evidencia a 20 años: ¿cómo le respondes con base científica?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "La artroplastia total de cadera (ATC) ha sido llamada la 'operación del siglo' por su extraordinario impacto en el alivio del dolor y la calidad de vida. Para el residente de tercer año, dominar la ATC primaria significa mucho más que conocer los pasos técnicos: implica seleccionar correctamente al candidato, ejecutar una planificación preoperatoria con plantillas calibradas, sopesar con rigor las ventajas y riesgos neurovasculares de cada abordaje quirúrgico y elegir el par de fricción adecuado para maximizar la supervivencia protésica.",
                "secciones": [
                    {
                        "titulo": "Indicaciones, contraindicaciones y optimización preoperatoria",
                        "rotulos": [
                            "Indicaciones principales: coxartrosis, NAV avanzada, displasia y artritis inflamatorias",
                            "Contraindicaciones absolutas y relativas que exigen pausa quirúrgica",
                            "Optimización modificable antes de entrar a quirófano (HbA1c, IMC, tabaco, anemia)",
                        ],
                        "puntos": [
                            "La indicación cardinal de una ATC primaria es el DOLOR SEVERO Y LIMITACIÓN FUNCIONAL REFRACTARIA al manejo conservador (analgesia racional, control de peso, bastón contralateral y terapia física) acompañada de pérdida radiográfica del espacio articular. Las etiologías más frecuentes son la osteoartrosis primaria (~75–80 %), la necrosis avascular (NAV) de la cabeza femoral en estadio Ficat III–IV con colapso subcondral, las secuelas de displasia del desarrollo de la cadera (DDC), artritis reumatoide/espondilitis anquilosante, artrosis postraumática y fracturas desplazadas de cuello femoral en adultos mayores activos.",
                            "Las CONTRAINDICACIONES ABSOLUTAS son la infección activa (articular o sistémica a distancia, como infección urinaria sintomática, úlcera infectada o foco dental agudo) y comorbilidades médicas inestables que impidan tolerar la anestesia. Entre las contraindicaciones relativas destacan la artropatía neuropática (Charcot, con altísimo riesgo de luxación), insuficiencia abductora severa irrecuperable y enfermedad vascular periférica crítica.",
                            "La optimización preoperatoria reduce drásticamente las complicaciones: corregir anemia (Hb objetivo >=12–13 g/dL con hierro IV si se requiere), control glucémico estricto (HbA1c <7.5–8.0 %; glucosa perioperatoria <180–200 mg/dL), suspensión de tabaco al menos 4 semanas antes, pérdida de peso ante obesidad mórbida (IMC >40 kg/m² triplica el riesgo de infección periprotésica), descolonización nasal si aplica y ajuste ordenado de fármacos biológicos en artritis reumatoide.",
                        ],
                        "figura": fig_png("r3-art-nb3-atc", "Artroplastia total de cadera primaria no cementada: copa porosa, inserto HXLPE, cabeza cerámica y vástago femoral."),
                    },
                    {
                        "titulo": "Planificación preoperatoria sistemática con plantillas",
                        "rotulos": [
                            "Radiografía AP de pelvis estandarizada con marcador de magnificación",
                            "Medición de discrepancia de longitud, centro de rotación y offset femoral",
                            "Elección del tamaño de copa, nivel de osteotomía del cuello y talla del vástago",
                        ],
                        "puntos": [
                            "La cirugía de cadera se ejecuta dos veces: primero sobre la radiografía con plantillas digitales (templating) y después en quirófano. Necesitas una radiografía AP de pelvis centrada sobre la sínfisis del pubis con ambos pies en 15° de rotación interna (para corregir la anteversión femoral natural y proyectar el cuello en su longitud real) e incluyendo un marcador metálico de calibración (usualmente una esfera de 25 mm a la altura del trocánter mayor para corregir la magnificación de ~15–20 %).",
                            "En la AP traza la línea interlágrima (o interisquiática) como horizontal de referencia y mide la distancia perpendicular al borde superior del trocánter menor en ambos lados para cuantificar la discrepancia radiográfica de longitud. A continuación sitúa la plantilla acetabular apoyada medialmente contra la lámina cuadrilátera (pared lateral de la lágrima) con 40–45° de inclinación, verificando que restaure el centro de rotación anatómico.",
                            "Por último, superpón la plantilla del vástago femoral sobre el canal medular buscando contacto metafisario óptimo (según morfología de Dorr), elige el ángulo cuello-diáfisis (estándar vs alto offset) que reproduzca el offset contralateral, y mide exactamente la distancia desde el trocánter menor hasta el nivel planeado de la osteotomía del cuello femoral. Esa medida en milímetros será tu referencia directa en la mesa quirúrgica.",
                        ],
                        "figura": fig_png("r3-art-nb3-biomecanica", "Parámetros clave de planificación en ATC: centro de rotación, línea interlágrima, offset y nivel de osteotomía."),
                    },
                    {
                        "titulo": "Abordajes quirúrgicos en ATC: posterolateral, lateral directo y anterior directo",
                        "rotulos": [
                            "Abordaje posterolateral (Moore/Southern): exposición líder y reparación capsulotendinosa",
                            "Abordaje lateral directo (Hardinge): baja luxación y límite seguro de 5 cm en glúteo medio",
                            "Abordaje anterior directo (Hueter/Smith-Petersen): plano internervioso y curva de aprendizaje",
                        ],
                        "puntos": [
                            "El abordaje POSTEROLATERAL (Moore o Southern) sigue siendo el más utilizado a nivel mundial. Divide el glúteo mayor, desinserta los rotadores externos cortos y la cápsula posterior respetando por completo los abductores (glúteo medio y menor), lo que ofrece una exposición magnífica y extensible tanto del acetábulo como del fémur y una tasa prácticamente nula de marcha de Trendelenburg. Aunque históricamente presentaba mayor riesgo de luxación posterior, la reparación anatómica transósea de la cápsula y los rotadores cortos junto con cabezas de 32–36 mm ha reducido su luxación a <1–1.5 %.",
                            "El abordaje LATERAL DIRECTO (Hardinge modificado) accede a la cadera desinsertando en continuidad el tercio anterior del glúteo medio y el vasto lateral, conservando intacta la cápsula posterior. Su gran fortaleza es una tasa de luxación posterior extremadamente baja (ideal en pacientes con deterioro cognitivo, alcoholismo o fractura de cuello femoral). Su punto crítico de seguridad es JAMÁS dividir las fibras del glúteo medio más de 5 cm proximales a la punta del trocánter mayor para no lesionar el NERVIO GLÚTEO SUPERIOR (su lesión produce insuficiencia abductora y cojera de Trendelenburg crónica).",
                            "El abordaje ANTERIOR DIRECTO (Smith-Petersen distal o intervalo de Hueter) utiliza un verdadero plano internervioso entre el sartorio/recto femoral (nervio femoral) y el tensor de la fascia lata/glúteo medio (nervio glúteo superior) en decúbito supino, facilitando el uso de fluoroscopía intraoperatoria y logrando menor dolor y marcha más rápida en las primeras 4–6 semanas (aunque los resultados funcionales a los 3–12 meses se igualan entre todos los abordajes). Sus riesgos característicos son lesión del nervio femorocutáneo lateral (LFCN), fractura periprotésica femoral proximal durante la curva de aprendizaje y mayor dificultad para extenderse en revisiones.",
                        ],
                        "figura": fig_svg("r3-art-atc-abordajes", "Comparativa técnica de los tres abordajes principales de ATC primaria y los pares de fricción modernos."),
                        "ejercicio": {
                            "pregunta": "Durante un abordaje lateral directo de Hardinge, un residente extiende la división longitudinal del glúteo medio hasta 7 cm por encima del trocánter mayor para mejorar la visibilidad del techo acetabular. ¿Qué nervio corre riesgo y qué secuela clínica provoca?",
                            "respuesta": "El nervio glúteo superior (que cruza 3–5 cm por encima del trocánter mayor entre glúteo medio y menor); su lesión denerva los abductores provocando insuficiencia abductora y cojera de Trendelenburg persistente.",
                        },
                    },
                    {
                        "titulo": "Tribología y pares de fricción: desgaste, osteólisis y reacciones adversas",
                        "rotulos": [
                            "Polietileno altamente entrecruzado (HXLPE): el gran salto en supervivencia",
                            "Cerámica sobre HXLPE frente a Cobalto-Cromo sobre HXLPE (trunnionosis)",
                            "Cerámica sobre cerámica y por qué se abandonó el par Metal sobre Metal",
                        ],
                        "puntos": [
                            "La tribología estudia el rozamiento, la lubricación y el desgaste entre la cabeza femoral y el inserto acetabular. El desarrollo del POLIETILENO DE ULTRA ALTO PESO MOLECULAR ALTAMENTE ENTRECRUZADO (HXLPE, reticulado mediante radiación gamma/electrones y estabilizado térmicamente o con vitamina E para neutralizar radicales libres) redujo la tasa de desgaste lineal de ~0.1–0.2 mm/año a menos de 0.01–0.04 mm/año, permitiendo emplear cabezas de 32 y 36 mm (más estables) sin disparar la osteólisis.",
                            "Actualmente los dos pares estándar de oro son CERÁMICA SOBRE HXLPE (el preferido en la mayoría de pacientes menores de 70–75 años por su mínimo desgaste y porque prácticamente elimina la corrosión mecánica en el cono cabeza-cuello o 'trunnionosis') y METAL (CoCr) SOBRE HXLPE (excelente historial y menor costo, especialmente en pacientes mayores con menor demanda de ciclos).",
                            "El par CERÁMICA SOBRE CERÁMICA ofrece la tasa de desgaste volumétrico más baja de todos y es biológicamente inerte, pero conlleva riesgos específicos: chirrido audible ('squeaking' en 1–7 %, asociado a bordes verticales o desgaste en banda) y fractura catastrófica de la cerámica (<0.02 % en cerámicas modernas Biolox Delta, pero devastadora si ocurre). Finalmente, el par METAL SOBRE METAL (MoM) de cabeza grande fue prácticamente abandonado por generar reacciones locales adversas a detritos metálicos (ALTR / pseudotumores necrotizantes), elevación de iones cobalto/cromo y alta tasa de falla temprana.",
                        ],
                        "figura": fig_svg("r3-art-atc-abordajes", "Comparación tribológica de pares de fricción en ATC primaria y sus mecanismos específicos de falla."),
                    },
                    {
                        "titulo": "Pasos quirúrgicos esenciales en el acetábulo y el fémur",
                        "rotulos": [
                            "Preparación acetabular: exponer la lámina cuadrilátera y fresado secuencial concéntrico",
                            "Fijación a presión ('press-fit') de la copa y zonas de seguridad de Wasielewski",
                            "Preparación femoral: entrada lateral en fosa piriforme/trocánter y control de versión",
                        ],
                        "puntos": [
                            "En el lado acetabular, la clave de una orientación exacta es la exposición de 360° identificando el ligamento transverso del acetábulo (referencia anatómica valiosa para la versión nativa), la lámina cuadrilátera (trasfondo) y los bordes anterior y posterior. Se fresa primero medialmente hasta alcanzar la tabla interna del trasfondo y luego secuencialmente en incrementos de 1–2 mm hasta lograr sangrado subcondral uniforme preservando el anillo cortical periférico.",
                            "La copa no cementada hemisférica se impacta con técnica de 'press-fit' (copa 1 a 2 mm más grande que la última fresa). Si se colocan tornillos suplementarios, DEBEN ubicarse exclusivamente en el CUADRANTE POSTEROSUPERIOR DE WASIELEWSKI (el más seguro y con mayor espesor óseo ilíaco): el cuadrante anterosuperior pone en peligro la arteria/vena ilíaca externa, el anteroinferior los vasos/nervio obturadores, y el posteroinferior el nervio ciático y los vasos pudendos/glúteos inferiores.",
                            "En el lado femoral, la entrada del canal debe ser suficientemente lateral y posterior (evitando varizar el vástago al chocar contra el trocánter mayor). Se raspa secuencialmente respetando la anteversión femoral deseada (10–20°), se realiza la reducción de prueba evaluando estabilidad en extensión + rotación externa (luxación anterior) y en flexión 90° + aducción + rotación interna (luxación posterior), longitud de extremidades y tensión de partes blandas ('shuck test').",
                        ],
                        "figura": fig_png("r3-art-nb3-atc", "Orientación anatómica de la copa en el cuadrante seguro de Wasielewski y ajuste metafisario del vástago."),
                    },
                    {
                        "titulo": "Protocolo posoperatorio rápido y expectativas funcionales",
                        "rotulos": [
                            "Deambulación el mismo día (ERAS) y tromboprofilaxis moderna",
                            "Criterios radiográficos de control inmediato en recuperación",
                            "Supervivencia a 15–20 años y actividades permitidas al paciente",
                        ],
                        "puntos": [
                            "Los protocolos actuales de recuperación acelerada (ERAS) incluyen ácido tranexámico perioperatorio (reduce sangrado y transfusión en >50 % sin elevar riesgo de TVP), infiltración periarticular analgésica (LIA), anestesia espinal preferente y deambulación asistida con carga a tolerancia el mismo día de la cirugía. La tromboprofilaxis (ácido acetilsalicílico 81–100 mg en riesgo estándar según guías AAOS/ICM recientes, o DOACs/HBPM en riesgo elevado) se mantiene ~28–35 días.",
                            "En la radiografía AP de pelvis posoperatoria verifica cinco puntos: inclinación y anteversión aparente de la copa, relleno y alineación neutra del vástago sin fractura de calcar, restauración de la longitud respecto a la línea interlágrima, restauración del offset y ausencia de cemento extruido o cuerpos extraños.",
                            "Con los implantes y HXLPE contemporáneos, la supervivencia libre de revisión de una ATC primaria supera el 90–95 % a 15 años y ~85 % a 20–25 años; los pacientes retornan habitualmente a caminata, natación, ciclismo, golf y tenis de dobles, desaconsejándose solo deportes de alto impacto repetitivo.",
                        ],
                        "figura": fig_svg("r3-art-atc-abordajes", "Lista de verificación posoperatoria inmediata y seguimiento funcional en ATC primaria."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen comparativo de abordajes y cuadrantes de seguridad en ATC",
                    "columnas": ["Abordaje / Referencia", "Plano anatómico", "Principal ventaja", "Riesgo específico clave"],
                    "filas": [
                        ["Posterolateral (Moore)", "División glúteo mayor + rotadores cortos", "Preserva abductores; excelente exposición extensible", "Luxación posterior (mitigada reparando cápsula + cabeza 32–36 mm) y ciático"],
                        ["Lateral directo (Hardinge)", "1/3 anterior glúteo medio + vasto lateral", "Tasa mínima de luxación posterior", "Lesión nervio glúteo superior si se extiende >5 cm sobre trocánter (Trendelenburg)"],
                        ["Anterior directo (Hueter)", "Sartorio/RF vs TFL/Glúteo medio (internervioso)", "Recuperación más rápida en primeras 4–6 sem; supino", "Curva de aprendizaje: fractura femoral, lesión LFCN"],
                        ["Cuadrantes de Wasielewski", "Línea EIAS-centro copa + perpendicular", "Posterosuperior = ZONA SEGURA para tornillos", "Anterosuperior: vasos ilíacos externos; Posteroinferior: ciático"],
                    ],
                },
                "banderas_rojas": [
                    "Colocar tornillos acetabulares en el cuadrante anterosuperior de Wasielewski: riesgo de perforación letal de la arteria o vena ilíaca externa.",
                    "Dividir el glúteo medio más de 5 cm proximal al trocánter mayor en el abordaje lateral directo: parálisis irreversible del nervio glúteo superior (cojera de Trendelenburg).",
                    "Operar una ATC electiva con foco infeccioso activo (urinario, dental, úlcera cutánea) o HbA1c descontrolada (>8 %): dispara la infección periprotésica.",
                    "Usar una radiografía AP de pelvis con los pies en rotación externa para planificar el offset: subestima dramáticamente el offset femoral real.",
                ],
                "perlas": [
                    "Cuadrante seguro de Wasielewski para tornillos de copa acetabular: siempre el POSTEROSUPERIOR.",
                    "Aunque el abordaje anterior directo acelera la marcha en las primeras 4 a 6 semanas, los desenlaces funcionales a 6–12 meses son equivalentes entre los tres abordajes.",
                    "Cerámica sobre HXLPE es hoy el par preferido en pacientes más jóvenes por mínimo desgaste y prevención de corrosión del cono (trunnionosis).",
                    "La radiografía de planificación debe tomarse con ambos pies en 15° de rotación interna y esfera metálica de calibración.",
                    "La optimización preoperatoria modificable antes de una artroplastia electiva (hemoglobina >=12 g/dL mediante hierro IV si hay anemia ferropénica, HbA1c <7.5 %, suspensión de tabaco >=4 semanas, índice de masa corporal controlado, erradicación de focos dentales o urinarios y descolonización nasal de S. aureus) reduce a menos de la mitad la tasa de infección periprotésica.",
                    "Durante el abordaje posterolateral, la reparación anatómica transósea de la cápsula posterior y de los rotadores externos cortos (piriforme, géminos y obturador interno) hacia el trocánter mayor disminuye la tasa histórica de luxación posterior de ~4–5 % a menos del 1 %.",
                    "En el abordaje anterior directo (Hueter modificado), la curva de aprendizaje de los primeros 50–100 casos concentra las complicaciones técnicas (fractura de trocánter mayor, perforación femoral lateral y neuropraxia del nervio femorocutáneo lateral); una liberación ordenada de la cápsula posterolateral y del tendón conjunto facilita la exposición segura del canal femoral.",
                    "La elección de fijación femoral cementada con técnica de tercera generación (lavado pulsátil, tapón distal, llenado retrógrado con pistola y presurización) en pacientes mayores de 70–75 años con fémur tipo Dorr C (corticales finas en tubo de estufa) reduce significativamente el riesgo de fractura periprotésica intraoperatoria y temprana frente a vástagos no cementados.",
                    "La confirmación intraoperatoria de la estabilidad combinada ('prueba de Shuck' <=2–3 mm, flexión de 90° con 45–60° de rotación interna sin subluxación posterior y extensión con rotación externa sin pinzamiento anterior) junto con la palpación de la tensión del glúteo medio valida tanto el offset como la longitud antes de implantar los componentes definitivos.",
                    "El protocolo actual de tromboprofilaxis en artroplastia primaria electiva sin factores de riesgo tromboembólico alto avala ácido acetilsalicílico a dosis bajas tras un esquema breve inicial o solo desde el día 1 en pacientes seleccionados, combinado siempre con movilización el día cero y compresión neumática intermitente.",
                ],
            },
            "guion": {
                "entrada": "La artroplastia total de cadera transforma la vida de un paciente con artrosis severa, pero su éxito a veinte años se cocina antes de entrar a quirófano: en la optimización médica, las plantillas digitales, la elección del abordaje y el par de fricción. Vamos a dominar cada paso con criterio de R3.",
                "puentes": [
                    "Arranquemos por cuándo operar, qué contraindicaciones exigen frenar y cómo optimizar al paciente antes de la cirugía.",
                    "Veamos cómo realizar el templating preoperatorio sin caer en el error de la rotación externa.",
                    "Comparemos con objetividad los tres grandes abordajes —posterolateral, lateral directo y anterior directo— y qué nervio vigilar en cada uno.",
                    "Analicemos la tribología moderna: por qué el HXLPE cambió el juego y por qué se abandonó el par metal sobre metal.",
                    "Entremos a la mesa quirúrgica para repasar el cuadrante seguro de Wasielewski y la preparación del canal femoral.",
                    "Cerremos con el protocolo ERAS de recuperación acelerada y los cinco puntos que debes revisar en la radiografía posoperatoria.",
                ],
                "cierre": "Llévate cuatro certezas de esta clase: optimiza glucemia, anemia y focos infecciosos antes de operar; toma la radiografía con quince grados de rotación interna; coloca tus tornillos acetabulares exclusivamente en el cuadrante posterosuperior de Wasielewski; y respeta el límite de cinco centímetros en el abordaje lateral directo.",
            },
            "guias": [
                {"nombre": "AAOS Clinical Practice Guideline: Management of Osteoarthritis of the Hip", "anio": 2023, "url": "https://www.aaos.org/quality/quality-programs/lower-extremity-programs/osteoarthritis-of-the-hip/"},
                {"nombre": "NICE Guideline NG157: Joint Replacement (Primary): Hip, Knee and Shoulder", "anio": 2020, "url": "https://www.nice.org.uk/guidance/ng157"},
                {"nombre": "Wasielewski Safe Zones for Acetabular Screws (PubMed)", "anio": 1990, "url": "https://pubmed.ncbi.nlm.nih.gov/2324135/"},
            ],
            "tarjetas": [
                card(1, "¿En qué cuadrante de Wasielewski deben colocarse los tornillos suplementarios de la copa acetabular?", "En el cuadrante posterosuperior (mayor masa ósea ilíaca y máxima distancia de vasos mayores y nervios)."),
                card(2, "¿Qué vaso letal corre directamente profundo al cuadrante anterosuperior de Wasielewski?", "La arteria y vena ilíacas externas."),
                card(3, "¿Por qué se toman las radiografías de planificación de ATC con los pies en 15° de rotación interna?", "Para compensar la anteversión fisiológica del cuello femoral y proyectar el cuello y offset en su longitud real."),
                card(4, "¿Cuál es el límite proximal seguro de división del glúteo medio en el abordaje lateral directo (Hardinge)?", "Máximo 5 cm por encima de la punta del trocánter mayor (más arriba lesiona el nervio glúteo superior -> Trendelenburg)."),
                card(5, "¿Entre qué músculos discurre el intervalo superficial del abordaje anterior directo (Hueter)?", "Entre el sartorio/recto femoral (medialmente, nervio femoral) y el tensor de la fascia lata (lateralmente, nervio glúteo superior)."),
                card(6, "¿Cuál es la principal ventaja del abordaje posterolateral frente al lateral directo?", "Preserva íntegro el aparato abductor (glúteo medio y menor), evitando la cojera de Trendelenburg y facilitando extensiones."),
                card(7, "¿Qué complicación específica motivó el abandono del par de fricción Metal sobre Metal (MoM) de cabeza grande?", "Reacción local adversa a detritos metálicos (ALTR / pseudotumores necrotizantes) y toxicidad por iones de cobalto/cromo."),
                card(8, "¿Qué ventaja ofrece la cabeza cerámica sobre la de CoCr al articularse con polietileno altamente entrecruzado (HXLPE)?", "Menor desgaste y reducción drástica de la corrosión galvánica/mecánica en el cono cabeza-cuello (trunnionosis)."),
                card(9, "¿Qué referencia anatómica intraoperatoria ayuda a orientar la versión de la copa acetabular?", "El ligamento transverso del acetábulo (y el plano pélvico anterior / inclinación pélvica)."),
                card(10, "¿A partir de qué valor de IMC se incrementa marcadamente el riesgo de infección periprotésica en ATC?", "IMC >40 kg/m² (obesidad mórbida) triplica el riesgo de infección y complicaciones de herida."),
                card(11, "¿Qué complicación única (aunque rara) se asocia al par cerámica sobre cerámica?", "Chirrido audible ('squeaking') y fractura catastrófica de la cerámica."),
                card(12, "¿Cómo se comparan los resultados funcionales a 1 año entre abordaje anterior directo, lateral directo y posterolateral?", "A los 6–12 meses los resultados funcionales y de dolor son esencialmente equivalentes; el anterior solo acelera la recuperación en las primeras 4–6 semanas."),
            ],
            "preguntas": [
                preg(1, "Al asegurar una copa acetabular no cementada con dos tornillos suplementarios, ¿en qué cuadrante de Wasielewski existe el mayor riesgo de perforar la arteria o vena ilíaca externa?", [
                    ("Cuadrante anterosuperior", True, "Los vasos ilíacos externos discurren inmediatamente por detrás de la cortical del cuadrante anterosuperior ('cuadrante de la muerte')."),
                    ("Cuadrante posterosuperior", False, "Es la zona segura de elección por su gran espesor óseo ilíaco."),
                    ("Cuadrante posteroinferior", False, "En el posteroinferior el riesgo principal es el nervio ciático y vasos glúteos inferiores/pudendos."),
                    ("Cuadrante anteroinferior", False, "En el anteroinferior la estructura en peligro es el paquete obturador."),
                ]),
                preg(2, "Una mujer de 66 años es sometida a ATC por abordaje lateral directo (Hardinge). A los 4 meses refiere que no tiene dolor, pero cojea con caída de la hemipelvis contralateral al apoyarse en la pierna operada. ¿Qué estructura se lesionó más probablemente?", [
                    ("El nervio glúteo superior por división excesiva (>5 cm) del glúteo medio", True, "El nervio glúteo superior inerva glúteo medio, menor y TFL; su lesión genera marcha de Trendelenburg positiva."),
                    ("El nervio femorocutáneo lateral", False, "Es puramente sensitivo y da parestesias anterolaterales sin cojera motora."),
                    ("El nervio ciático en su rama tibial", False, "Afectaría la flexión plantar del tobillo, no la abducción de cadera."),
                    ("El nervio obturador", False, "Inerva los aductores del muslo, no los abductores."),
                ]),
                preg(3, "¿Qué par de fricción se ha asociado a la formación de pseudotumores necrotizantes (ALTR) y elevación sérica de cobalto y cromo?", [
                    ("Metal sobre Metal (MoM) de cabeza grande", True, "La liberación de nanopartículas metálicas e iones Co/Cr desencadena linfocitosis perivascular, necrosis tisular y pseudotumores."),
                    ("Cerámica sobre polietileno altamente entrecruzado (HXLPE)", False, "Presenta mínima respuesta inflamatoria y prácticamente cero riesgo de ALTR."),
                    ("Cerámica sobre Cerámica", False, "Es biológicamente inerte aunque conlleva riesgo de squeaking o fractura cerámica."),
                    ("Polietileno convencional sobre cabeza de acero inoxidable", False, "Genera osteólisis por desgaste de partículas de polietileno, no ALTR por iones metálicos."),
                ]),
                preg(4, "Un residente prepara las radiografías para realizar plantillas digitales de una ATC primaria. Si el paciente mantuvo las piernas en 30° de rotación externa durante la toma de la AP de pelvis, ¿qué error de planificación ocurrirá?", [
                    ("El cuello femoral se verá acortado en perspectiva y se subestimará el offset femoral real", True, "La rotación externa proyecta el cuello en anteversión acortándolo visualmente; la toma debe hacerse en 15° de rotación interna."),
                    ("Se sobrestimará al doble el tamaño de la copa acetabular", False, "La rotación femoral no altera el diámetro hemisférico del acetábulo."),
                    ("Se invertirá la línea interlágrima", False, "La posición de los pies no modifica las lágrimas pélvicas."),
                    ("Desaparecerá la necesidad de marcador de magnificación", False, "El marcador de calibración es siempre necesario."),
                ]),
                preg(5, "¿Cuál de las siguientes situaciones representa una CONTRAINDICACIÓN ABSOLUTA para realizar hoy una ATC primaria electiva?", [
                    ("Infección urinaria febril aguda o úlcera infectada activa en la extremidad", True, "Cualquier foco infeccioso activo conlleva riesgo inaceptable de siembra hematógena e infección periprotésica catastrófica."),
                    ("Edad de 48 años con necrosis avascular Ficat IV colapsada", False, "La edad joven con colapso severo y dolor incapacitante sí es indicación de ATC moderna con cerámica-HXLPE."),
                    ("Displasia acetabular Crowe II", False, "Es una indicación habitual que solo requiere planificación reconstructiva."),
                    ("Antecedente de artroscopía de rodilla hace 5 años", False, "No representa contraindicación alguna."),
                ]),
                preg(6, "Respecto a la comparación basada en evidencia entre el abordaje anterior directo (DAA) y el posterolateral en ATC primaria, ¿qué afirmación es correcta?", [
                    ("El DAA muestra recuperación funcional ligeramente más rápida en las primeras 4–6 semanas, pero los resultados a 6–12 meses son equivalentes y tiene una curva de aprendizaje mayor", True, "Múltiples ensayos aleatorizados confirman paridad funcional a mediano y largo plazo; la experiencia del cirujano pesa más que el abordaje."),
                    ("El DAA garantiza 0 % de fracturas femorales intraoperatorias", False, "De hecho, la fractura periprotésica femoral es más frecuente durante la curva de aprendizaje del DAA."),
                    ("El abordaje posterolateral actual con reparación capsular sigue teniendo 15 % de luxación", False, "Con reparación capsulotendinosa y cabezas de 32–36 mm la luxación bajó a ~1 %."),
                    ("El DAA no puede realizarse sin mesa de tracción especial", False, "Puede ejecutarse tanto con mesa ortopédica de tracción como en mesa quirúrgica estándar."),
                ]),
                preg(7, "¿Cuál es la ventaja principal del polietileno altamente entrecruzado (HXLPE) sobre el polietileno convencional en ATC?", [
                    ("Reducción drástica del desgaste lineal y volumétrico, permitiendo cabezas más grandes (32–36 mm) con mínima osteólisis", True, "El entrecruzamiento redujo el desgaste en >80 %, transformando la durabilidad a largo plazo de la ATC."),
                    ("Aumento de la flexibilidad para absorber fracturas femorales", False, "El entrecruzamiento aumenta ligeramente la rigidez y exige no usar insertos ultradelgados para evitar fractura del borde."),
                    ("Elimina la necesidad de orientar la copa acetabular", False, "Una copa vertical (>55°) genera carga en el borde y puede fracturar incluso el HXLPE."),
                    ("Permite la osteointegración directa del polietileno al hueso sin copa metálica", False, "El HXLPE no se osteointegra; requiere copa metálica porosa o cementación."),
                ]),
                preg(8, "¿Qué nervio sensitivo es el más frecuentemente afectado (hasta 15–30 % temporal) en el abordaje anterior directo de cadera?", [
                    ("Nervio femorocutáneo lateral (LFCN)", True, "Sus ramas cruzan sobre el vientre del sartorio y TFL en el plano superficial del abordaje anterior."),
                    ("Nervio safeno interno", False, "Discurre en la cara medial del muslo y pierna."),
                    ("Nervio pudendo", False, "Se ubica profundo en la pelvis menor y periné."),
                    ("Nervio glúteo inferior", False, "Inerva el glúteo mayor en la región posterior."),
                ]),
            ],
            "caso": {
                "titulo": "Planificación y seguridad intraoperatoria en ATC",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 59 años con coxartrosis derecha severa e IMC 31 está programado para ATC primaria. En la consulta preanestésica refiere ardor al orinar hace 2 días y el EGO muestra nitritos positivos y bacteriuria sintomática. ¿Qué decides?",
                        "opciones": [
                            {"t": "Diferir la cirugía electiva, tratar la infección urinaria sintomática con antibiótico dirigido y operar una vez resuelta", "ok": True, "ir": "n2", "fb": "Correcto: una infección urinaria sintomática es foco de bacteriemia y contraindicación absoluta para implantar una prótesis electiva."},
                            {"t": "Operar hoy mismo añadiendo una dosis extra de cefazolina en quirófano", "ok": False, "ir": "n1", "fb": "Error grave: la profilaxis estándar no erradica una infección urinaria sintomática y el riesgo de infección periprotésica se dispara."},
                        ],
                    },
                    "n2": {
                        "texto": "Tres semanas después, ya sano, entras a quirófano por abordaje posterolateral. La copa no cementada entra con buen press-fit, pero decides añadir un tornillo suplementario por hueso algo blando. ¿En qué cuadrante de Wasielewski lo colocas?",
                        "opciones": [
                            {"t": "Cuadrante posterosuperior, dirigiendo la broca hacia la masa ósea del ilion", "ok": True, "ir": "fin_ok", "fb": "Exacto: el cuadrante posterosuperior ofrece máximo anclaje óseo y evita los vasos ilíacos externos y el nervio ciático."},
                            {"t": "Cuadrante anterosuperior porque queda más cómodo a la vista", "ok": False, "ir": "fin_mal", "fb": "El cuadrante anterosuperior está directamente sobre la arteria y vena ilíacas externas: riesgo de hemorragia fatal."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Copa estable, tornillo seguro en posterosuperior, par cerámica-HXLPE de 36 mm y reparación capsular. El paciente camina esa misma tarde sin complicaciones."},
                    "fin_mal": {"fin": True, "texto": "Un descuido en el control infeccioso o en la anatomía de los cuadrantes provocó una complicación catastrófica prevenible."},
                },
            },
        },
        # =====================================================================
        # TEMA 2: Biomecánica y fijación en ATC
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-art-atc-biomecanica",
            "titulo": "Biomecánica y fijación en ATC",
            "anio": "R3",
            "bloque": 2,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Offset femoral, centro de rotación, relación espinopélvica, Dorr y prevención de luxación",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 68 años con artrodesis lumbar L4–S1 previa se someterá a una artroplastia total de cadera primaria: ¿por qué tiene un riesgo hasta 3 veces mayor de luxación posterior al sentarse y cómo modificas la orientación acetabular respecto a la zona clásica de Lewinnek?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "La longevidad y estabilidad de una artroplastia total de cadera dependen de leyes mecánicas simples pero implacables. El residente de tercer año debe entender el equilibrio de palancas de Pauwels, cómo restaurar el offset femoral y el centro de rotación sin provocar dismetría, por qué la relación espinopélvica ha redefinido la vieja zona de seguridad de Lewinnek, y cuándo elegir fijación cementada frente a no cementada según la calidad ósea femoral de Dorr.",
                "secciones": [
                    {
                        "titulo": "Palanca de Pauwels, centro de rotación y offset femoral",
                        "rotulos": [
                            "Equilibrio en apoyo monopodal: por qué la fuerza reactiva supera 3 veces el peso corporal",
                            "Offset femoral vs offset global: estabilidad abductor-trocánter sin alargar la pierna",
                            "Efecto de medializar y bajar el centro de rotación hacia el acetábulo verdadero",
                        ],
                        "puntos": [
                            "Durante la fase de apoyo monopodal de la marcha, la cadera actúa como una palanca de primer género cuyo fulcro es el centro de rotación de la cabeza femoral: el brazo de palanca del peso corporal (distancia del centro de gravedad al centro de la cadera) es aproximadamente 2 a 2.5 veces más largo que el brazo de palanca de los músculos abductores (distancia del centro de la cadera a la inserción del glúteo medio en el trocánter mayor). Para mantener la pelvis nivelada, los abductores deben generar una fuerza mayor a 2 veces el peso corporal, por lo que la FUERZA REACTIVA ARTICULAR resultante alcanza 3 a 4 veces el peso del paciente en cada paso.",
                            "El OFFSET FEMORAL es la distancia horizontal perpendicular desde el centro de la cabeza femoral hasta el eje longitudinal de la diáfisis femoral (normal ~40–45 mm). Restaurar adecuadamente el offset femoral (y el offset global = offset femoral + offset acetabular) mantiene tenso el brazo abductor, aumenta el rango de movimiento libre de pinzamiento óseo (menor riesgo de luxación) y disminuye la fuerza reactiva sobre el polietileno (menor desgaste). Si el offset queda corto, el paciente desarrolla debilidad abductor/cojera e inestabilidad; si se exagera en exceso (>5–8 mm), aparece bursitis trocantérica lateral dolorosa.",
                            "La posición del CENTRO DE ROTACIÓN (COR) es igualmente crítica: colocar la copa demasiado alta y lateral (típico en displasia mal reconstruida) acorta el brazo abductor, alarga el brazo del peso corporal y multiplica el desgaste y el aflojamiento precoz. Medializar ligeramente la copa hasta la pared medial (lámina cuadrilátera) y compensar con un vástago de mayor offset reduce la fuerza reactiva y protege el implante.",
                        ],
                        "figura": fig_png("r3-art-nb3-biomecanica", "Equilibrio biomecánico de la cadera en ATC: centro de rotación, offset femoral y brazo de palanca del glúteo medio."),
                    },
                    {
                        "titulo": "Orientación de componentes: zona de Lewinnek, anteversión combinada y relación espinopélvica",
                        "rotulos": [
                            "Zona clásica de Lewinnek (inclinación 40° +/- 10°, anteversión 15° +/- 10°) y sus límites",
                            "Concepto de anteversión combinada (copa + vástago: 25–45°) y test de Ranawat",
                            "Relación cadera-columna (hip-spine): columna rígida y riesgo de luxación posterior",
                        ],
                        "puntos": [
                            "Durante décadas la meta radiográfica fue la ZONA DE SEGURIDAD DE LEWINNEK: inclinación acetabular de 40° +/- 10° (30–50°) y anteversión de 15° +/- 10° (5–25°). Sin embargo, hoy sabemos que más de la mitad de las caderas que se luxan tenían la copa 'dentro' de Lewinnek, porque el acetábulo no es estático: se mueve con la pelvis al pasar de pie a sentado y depende además de la versión del vástago femoral.",
                            "El concepto de ANTEVERSIÓN COMBINADA suma la anteversión de la copa (15–20°) más la del vástago femoral (10–20°), buscando un total funcional de 25–45° (ligeramente mayor en mujeres, 30–45°, que en varones, 25–35°). En quirófano, el signo coplanar de Ranawat comprueba que al flexionar/rotar internamente la cadera ~35–45° el borde de la cabeza y la copa queden paralelos. Un vástago muy retrovertido exige aumentar la anteversión de la copa para evitar luxación posterior.",
                            "El gran avance moderno es la BIOMECÁNICA ESPINOPÉLVICA (hip-spine): normalmente, al sentarse la columna lumbar pierde lordosis y la pelvis se RETROVIERTE ~20° (aumentando el PT y abriendo la anteversión funcional de la copa ~15° para que el fémur flexione sin chocar adelante). En un paciente con COLUMNA RÍGIDA (fusión lumbar L4–S1 o espondilitis anquilosante), la pelvis NO puede retrovertirse al sentarse, por lo que el fémur debe hiperflexionar, choca contra el borde anterior de la copa y la cabeza se palanquea hacia ATRÁS (luxación posterior). En estos pacientes se indica radiografía lateral sentado/de pie preoperatoria, mayor anteversión acetabular (~20–25°), inclinación ~40–45° y considerar copa de DOBLE MOVILIDAD.",
                        ],
                        "figura": fig_svg("r3-art-atc-biomecanica-svg", "Biomecánica de orientación de componentes, zona segura funcional espinopélvica y prevención de luxación."),
                        "ejercicio": {
                            "pregunta": "Al revisar a una paciente de 70 años con artrodesis L3–S1 previa que será operada de ATC, sus radiografías laterales de pie y sentada muestran cambio de inclinación pélvica (delta PT) de solo 3° (pelvis rígida). ¿Qué riesgo mecánico tiene al sentarse y qué ajuste intraoperatorio la protege?",
                            "respuesta": "Al no retrovertirse la pelvis al sentarse, el cuello femoral choca contra el reborde anterior generando luxación posterior; debe aumentarse la anteversión acetabular funcional (~20–25°), optimizar el offset y considerar un implante de doble movilidad.",
                        },
                    },
                    {
                        "titulo": "Fijación biológica (no cementada) y principios de osteointegración",
                        "rotulos": [
                            "Requisitos de osteointegración: estabilidad inicial (<50–150 micras) y tamaño de poro",
                            "Geometrías de vástagos no cementados: cuña plana, ajuste y relleno, y cónico estriado",
                            "Stress shielding (reabsorción proximal por transferencia distal de carga) y dolor de muslo",
                        ],
                        "puntos": [
                            "La fijación NO CEMENTADA busca la fijación biológica definitiva mediante crecimiento óseo hacia el interior de una superficie porosa (ingrowth, ideal con poros de 100–400 micras) o sobre una superficie rugosa/hidroxiapatita (ongrowth). Para que ocurra osteointegración ósea —en lugar de encapsulación fibrosa inestable— se requieren dos condiciones biológicas inviolables: 1) contacto íntimo implante-hueso y 2) ESTABILIDAD MECÁNICA PRIMARIA con micromovimiento menor de 50 micras (un micromovimiento >150 micras produce invariablemente tejido fibroso y aflojamiento).",
                            "Los vástagos no cementados modernos se fabrican casi siempre en aleación de TITANIO (módulo de elasticidad más cercano al hueso cortical que el cobalto-cromo, reduciendo el stress shielding). Sus geometrías clásicas incluyen vástagos en cuña plana proximal (fijación mediolateral metafisaria, muy populares), vástagos de ajuste y relleno metafisario ('fit-and-fill'), vástagos cortos preservadores de hueso y vástagos cónicos estriados de fijación diafisaria (caballo de batalla en displasia y revisión).",
                            "Un fenómeno biomecánico clásico de vástagos cilíndricos rígidos con recubrimiento poroso extenso distal es el STRESS SHIELDING (ley de Wolff): al transmitir la carga distalmente hacia la diáfisis, el fémur proximal descargado se reabsorbe. Además, la discrepancia de rigidez en la punta de vástagos cilíndricos muy gruesos de CoCr producía 'dolor de muslo' al iniciar la marcha, hoy raro con vástagos cónicos de titanio de recubrimiento proximal.",
                        ],
                        "figura": fig_png("r3-art-nb3-atc", "Anclaje biológico metafisario del vástago no cementado de titanio y copa hemisférica porosa."),
                    },
                    {
                        "titulo": "Fijación cementada, morfología femoral de Dorr y técnicas de cementación",
                        "rotulos": [
                            "Clasificación de Dorr (A, B y C): cómo el canal femoral dicta el método de fijación",
                            "Polimetilmetacrilato (PMMA): funciona como lechada mecánica, NO como pegamento",
                            "Vástagos pulidos sin collar ('taper-slip') vs rugosos con collar ('composite beam')",
                        ],
                        "puntos": [
                            "La clasificación de DORR describe la geometría del fémur proximal en la radiografía AP: Dorr A ('copa de champaña': corticales muy gruesas y canal estrecho, típico de jóvenes, ideal para vástago no cementado); Dorr B (corticales moderadas, compatible con ambos métodos); y Dorr C ('tubo de estufa': corticales muy delgadas y canal ancho cilíndrico osteoporótico, típico de mujeres ancianas). En fémures DORR C y en pacientes >75–80 años con fractura de cuello femoral, los registros nacionales (Suecia, Reino Unido, Australia) demuestran consistentemente menor tasa de fractura periprotésica y menor reoperación temprana con VÁSTAGOS CEMENTADOS.",
                            "El cemento óseo (polimetilmetacrilato o PMMA) NO es un adhesivo químico: actúa como una LECHADA MECÁNICA ('grout') que penetra en las trabéculas del hueso esponjoso resistiendo muy bien la compresión pero pobremente la tensión y el cizallamiento. La cementación moderna de 3.ª generación exige tapón medular distal, lavado pulsátil agresivo, secado del canal, mezclado al vacío del cemento (reduce porosidad), llenado retrógrado con pistola, presurización sostenida y centralizador distal para lograr un manto uniforme de al menos 2 mm.",
                            "Existen dos filosofías opuestas de vástago cementado: los vástagos PULIDOS, CÓNICOS Y SIN COLLAR ('force-closed' o taper-slip, como el diseño Exeter, donde el vástago se asienta controladamente 1–2 mm dentro del manto transformando carga axial en compresión radial favorable) y los vástagos MATE/RUGOSOS CON COLLAR ('shape-closed' o composite beam, que buscan unión rígida sin subsidencia; si se aflojan generan muchos detritos de cemento). Vigila siempre durante la presurización el SÍNDROME DE IMPLANTACIÓN DE CEMENTO ÓSEO (hipotensión, hipoxia o paro por embolización grasa/medular): avisa a anestesia antes de presurizar.",
                        ],
                        "figura": fig_svg("r3-art-atc-biomecanica-svg", "Morfología femoral de Dorr A/B/C, filosofía cementada vs no cementada y prevención de dismetría."),
                    },
                    {
                        "titulo": "Discrepancia de longitud de miembros (DLM) y cómo evitarla",
                        "rotulos": [
                            "La causa número uno de insatisfacción y demandas en ATC primaria",
                            "Métodos intraoperatorios confiables para medir longitud real",
                            "Discrepancia funcional aparente (oblicuidad pélvica) frente a discrepancia verdadera",
                        ],
                        "puntos": [
                            "La discrepancia de longitud de miembros (habitualmente alargamiento del lado operado) es la causa más frecuente de insatisfacción del paciente y de litigio médico-legal tras una ATC primaria. La mayoría de los pacientes toleran bien diferencias menores de 5 a 10 mm, pero un alargamiento >10–15 mm se percibe inmediatamente como cojera, dolor lumbar y sensación de 'caminar en desnivel' (además de elevar el riesgo de lesión por elongación del nervio ciático cuando supera 2.5–3 cm).",
                            "En quirófano, NUNCA confíes únicamente en comparar los talones bajo los campos estériles (la posición pélvica varía fácilmente). Combina al menos tres controles objetivos: 1) la distancia planificada en milímetros del trocánter menor al corte del cuello; 2) un pin de referencia fijo en el techo ilíaco con calibrador hacia el trocánter mayor (midiendo antes de luxar y tras reducir las pruebas); y 3) en decúbito supino, control fluoroscópico comparado contra la cadera contralateral.",
                            "Si un paciente a las 4 semanas de operado se queja de 'sentir la pierna larga' pero la radiografía AP muestra diferencia <5 mm, tranquilízalo: suele tratarse de una DISCREPANCIA FUNCIONAL APARENTE causada por contractura abductora u oblicuidad pélvica compensatoria antigua, que suele resolverse por completo entre los 3 y 6 meses con fisioterapia (evitar prescribir alzas en el zapato durante los primeros 3 meses para no fijar la compensación).",
                        ],
                        "figura": fig_png("r3-art-nb3-biomecanica", "Control intraoperatorio del nivel de corte cervical, offset y longitud para prevenir dismetría."),
                    },
                    {
                        "titulo": "Prevención y algoritmo diagnóstico de la luxación en ATC",
                        "rotulos": [
                            "Factores del paciente, del cirujano y del implante (diámetro de cabeza y relación cabeza-cuello)",
                            "Manejo de la primera luxación aguda frente a la inestabilidad recurrente",
                            "Indicaciones de copa de doble movilidad frente a inserto constreñido",
                        ],
                        "puntos": [
                            "La luxación ocurre en ~1–3 % de las ATC primarias (la mayoría en las primeras 6–12 semanas). Sus causas se dividen en tres pilares: 1) FACTORES DEL PACIENTE (rigidez espinopélvica/fusión lumbar, enfermedad de Parkinson/deterioro cognitivo, alcoholismo, fractura de cuello femoral, edad avanzada); 2) FACTORES DEL CIRUJANO (malposición de copa o vástago, pérdida de offset, falla de reparación capsular, pinzamiento óseo por osteofitos residuales); y 3) FACTORES DEL IMPLANTE (cabezas pequeñas de 22–28 mm tienen menor 'distancia de salto' y peor relación cabeza-cuello que las modernas de 32–36 mm).",
                            "Ante un PRIMER episodio de luxación temprana en una prótesis bien orientada en radiografía y TC, la reducción cerrada bajo sedación seguida de educación postural suele resolver el problema en ~60–70 % de los casos. En cambio, ante luxación RECURRENTE es obligatorio solicitar TC de pelvis-rodillas para medir con exactitud la versión real de la copa y del vástago e identificar la causa mecánica específica antes de reintervenir.",
                            "Para pacientes primarios de muy alto riesgo de inestabilidad (columna lumbar fusionada, Parkinson, fractura de cuello femoral en anciano, debilidad abductora leve), la COPA DE DOBLE MOVILIDAD (una cabeza de 28 mm articulada dentro de una gran esfera móvil de polietileno que a su vez gira dentro de una copa metálica pulida) aumenta masivamente la distancia de salto sin generar fuerzas de arranque excesivas. Los insertos constreñidos se reservan como salvamento en pacientes ancianos de baja demanda con insuficiencia abductora total, ya que transmiten alto estrés a la interfaz hueso-copa provocando aflojamiento precoz.",
                        ],
                        "figura": fig_svg("r3-art-atc-biomecanica-svg", "Árbol de decisión preventiva y terapéutica ante inestabilidad y luxación de ATC."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Reglas biomecánicas de oro en artroplastia total de cadera",
                    "columnas": ["Parámetro", "Meta técnica", "Consecuencia de error", "Solución / Recurso clave"],
                    "filas": [
                        ["Offset femoral", "Reproducir offset nativo (~40–45 mm)", "Bajo: cojera/luxación; Muy alto: bursitis trocantérica", "Vástago de alto offset sin alargar innecesariamente la pierna"],
                        ["Orientación combinada", "Copa 40° incl / 15–20° ant; combinada 25–45°", "Retroversión -> luxación P; hiperanteversión -> luxación A", "Evaluar rigidez espinopélvica (Rx sentado/de pie); considerar doble movilidad"],
                        ["Fijación según Dorr", "Dorr A/B: no cementado; Dorr C / anciano: cementado", "No cementado en Dorr C -> fractura periprotésica / subsidencia", "Cementación 3.ª generación (manto >=2 mm) + aviso a anestesia"],
                        ["Longitud de miembros", "Diferencia <5–10 mm", "Alargamiento >10–15 mm -> cojera, lumbalgia, litigio", "Pin ilíaco de referencia + medida desde trocánter menor"],
                    ],
                },
                "banderas_rojas": [
                    "Colocar un vástago no cementado a golpe fuerte en un fémur osteoporótico Dorr C ('tubo de estufa'): riesgo muy alto de fractura periprotésica intraoperatoria o precoz.",
                    "Presurizar cemento óseo (PMMA) sin lavado pulsátil previo ni aviso al anestesiólogo: riesgo de síndrome de implantación de cemento con colapso cardiovascular.",
                    "Ignorar una artrodesis lumbar previa o columna rígida en la planificación de ATC: riesgo elevado de luxación posterior al sentarse pese a una copa 'dentro de Lewinnek'.",
                    "Alargar una extremidad más de 2.5–3 cm en una cadera displásica sin osteotomía de acortamiento: alto riesgo de parálisis del nervio ciático.",
                ],
                "perlas": [
                    "En apoyo monopodal la fuerza reactiva de la cadera equivale a 3–4 veces el peso corporal; medializar la copa y restaurar el offset reduce esa carga.",
                    "Para lograr osteointegración biológica en un implante no cementado, el micromovimiento inicial debe ser menor de 50 micras.",
                    "Dorr C ('tubo de estufa') + adulto mayor = el vástago cementado reduce significativamente las fracturas periprotésicas.",
                    "Una sensación de pierna larga en el primer mes con Rx simétrica (<5 mm) suele ser discrepancia funcional por oblicuidad pélvica y se resuelve sin alzas en 3–6 meses.",
                ],
            },
            "guion": {
                "entrada": "Dos prótesis de cadera pueden verse casi idénticas a simple vista, pero una durará veinticinco años sin problemas y la otra se luxará al primer mes. La diferencia está en la biomecánica: palancas, offset, relación cadera-columna y calidad ósea de Dorr. Vamos a desmenuzarlas hoy.",
                "puentes": [
                    "Empecemos por la balanza de Pauwels: cómo el centro de rotación y el offset femoral reducen la carga sobre el implante.",
                    "Veamos por qué la zona de seguridad de Lewinnek ya no basta sola y cómo la rigidez lumbar cambia la orientación acetabular.",
                    "Pasemos a la fijación biológica no cementada: qué exige el hueso para osteointegrarse y qué es el stress shielding.",
                    "Comparemos con la fijación cementada moderna, la morfología de Dorr y cómo prevenir el síndrome de implantación de cemento.",
                    "Abordemos el tema más sensible para el paciente: cómo medir la longitud intraoperatoria y distinguir una dismetría real de una aparente.",
                    "Cerremos con la estrategia para prevenir y manejar la luxación, incluyendo el papel actual de la doble movilidad.",
                ],
                "cierre": "Recuerda estas cuatro claves mecánicas en toda ATC: restaura el offset y el centro de rotación, investiga siempre la movilidad lumbar antes de orientar la copa, respeta el hueso Dorr C eligiendo un vástago cementado y controla la longitud con referencias fijas, nunca solo mirando los talones.",
            },
            "guias": [
                {"nombre": "Spinopelvic Mobility and Total Hip Arthroplasty Instability (PMC)", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7156574/"},
                {"nombre": "Cemented vs Uncemented Femoral Fixation in Elderly THA (PubMed)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30853283/"},
                {"nombre": "Dual Mobility Articulations in Primary and Revision THA (PMC)", "anio": 2019, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6599394/"},
            ],
            "tarjetas": [
                card(1, "¿Cuál es la magnitud aproximada de la fuerza reactiva articular en la cadera durante el apoyo monopodal?", "De 3 a 4 veces el peso corporal (debido a que el brazo del peso es 2–2.5 veces más largo que el brazo abductor)."),
                card(2, "¿Qué es el offset femoral y qué consecuencia tiene dejarlo corto?", "Distancia horizontal del centro de rotación al eje femoral; dejarlo corto debilita los abductores, produce cojera y eleva el riesgo de luxación por pinzamiento."),
                card(3, "¿Cuál es el límite máximo de micromovimiento inicial que permite la osteointegración biológica de un implante no cementado?", "Idealmente <50 micras (>150 micras produce encapsulación fibrosa y aflojamiento)."),
                card(4, "¿Qué caracteriza a un fémur Dorr tipo C y qué tipo de fijación femoral se prefiere en él?", "Corticales muy delgadas y canal ancho en 'tubo de estufa' (osteoporosis severa); se prefiere fijación cementada para reducir fracturas periprotésicas."),
                card(5, "¿Cómo funciona mecánicamente el cemento óseo (PMMA) en una artroplastia?", "No es pegamento químico: actúa como lechada mecánica ('grout') que se entrelaza en hueso esponjoso resistiendo compresión."),
                card(6, "¿Qué es la zona de seguridad clásica de Lewinnek para la copa acetabular?", "Inclinación de 40° +/- 10° (30–50°) y anteversión de 15° +/- 10° (5–25°)."),
                card(7, "¿Por qué una columna lumbar fusionada o rígida aumenta el riesgo de luxación posterior al sentarse?", "Porque impide la retroversión pélvica fisiológica al sentarse, reduciendo la anteversión funcional de la copa y provocando pinzamiento anterior + luxación posterior."),
                card(8, "¿Qué rango objetivo busca el concepto de anteversión combinada (copa + vástago)?", "Entre 25° y 45° totales (habitualmente 25–35° en varones y 30–45° en mujeres)."),
                card(9, "¿Qué diferencia un vástago cementado 'taper-slip' (pulido sin collar) de uno 'composite beam' (rugoso con collar)?", "El taper-slip se asienta de forma controlada dentro del manto transformando la carga en compresión radial; el composite beam busca unión rígida sin subsidencia."),
                card(10, "¿Qué es el síndrome de implantación de cemento óseo (BCIS) y cómo se previene?", "Hipotensión, hipoxia y posible paro por embolización medular durante la presurización del cemento; se previene con lavado pulsátil, aspiración, oxígeno al 100 % y aviso a anestesia."),
                card(11, "¿Cómo se maneja a un paciente que refiere 'sentir la pierna larga' a las 4 semanas con Rx simétrica (<5 mm)?", "Con tranquilidad y fisioterapia (es discrepancia funcional por oblicuidad pélvica); evitar alzas en los primeros 3–6 meses."),
                card(12, "¿Cuándo se indica una copa de doble movilidad frente a un inserto constreñido?", "Doble movilidad: alto riesgo de luxación (fusión lumbar, Parkinson, fractura cervical). Constreñido: solo salvamento en baja demanda con insuficiencia abductora total."),
            ],
            "preguntas": [
                preg(1, "Un paciente con artrodesis lumbosacra L4–S1 previa se somete a ATC. Al sentarse, su pelvis no se retrovierte. ¿Qué ocurre mecánicamente y cuál es el ajuste técnico más adecuado?", [
                    ("Aumenta el riesgo de pinzamiento anterior y luxación posterior; conviene mayor anteversión acetabular (~20–25°) y considerar doble movilidad", True, "Al no abrirse la copa con la retroversión pélvica al sentarse, aumentar su anteversión funcional y usar doble movilidad compensa la rigidez lumbar."),
                    ("Debe colocarse la copa en retroversión de 5° para compensar", False, "Retrovertir la copa provocaría luxación posterior inmediata."),
                    ("Se prefiere una cabeza pequeña de 22 mm", False, "Las cabezas pequeñas reducen la distancia de salto y empeoran la estabilidad."),
                    ("No existe ninguna relación biomecánica entre columna lumbar y cadera", False, "La rigidez espinopélvica es uno de los mayores predictores modernos de luxación en ATC."),
                ]),
                preg(2, "¿Qué modificación geométrica en una ATC REDUCE la fuerza reactiva articular que soporta el polietileno durante la marcha?", [
                    ("Medializar el centro de rotación al trasfondo verdadero y restaurar el offset femoral", True, "Acorta el brazo de palanca del peso corporal y alarga el brazo de palanca abductor, reduciendo la fuerza reactiva."),
                    ("Elevar y lateralizar el centro de rotación acetabular 2 cm", False, "Aumenta el brazo del peso y acorta el abductor, disparando el desgaste y aflojamiento."),
                    ("Disminuir el offset femoral en 12 mm", False, "Acorta la palanca abductora, eleva la fuerza necesaria y causa cojera e inestabilidad."),
                    ("Colocar la copa con 65° de inclinación vertical", False, "Una copa vertical concentra la carga en el borde superior disparando el desgaste."),
                ]),
                preg(3, "Una mujer de 81 años con fractura desplazada de cuello femoral presenta en la radiografía un fémur proximal con corticales muy delgadas y canal cilíndrico amplio (Dorr tipo C). ¿Qué método de fijación femoral tiene mejor respaldo en los registros nacionales?", [
                    ("Vástago femoral cementado con técnica de tercera generación", True, "En fémur Dorr C y ancianos osteoporóticos, los vástagos cementados reducen significativamente las fracturas periprotésicas y reoperaciones."),
                    ("Vástago no cementado de ajuste a presión impactado con fuerza", False, "Conlleva alto riesgo de fractura periprotésica intraoperatoria y subsidencia precoz en Dorr C."),
                    ("Vástago corto preservador de cuello sin cemento", False, "Requiere buena calidad ósea metafisaria (Dorr A o B)."),
                    ("Clavo cefalomedular sin reemplazar la cabeza", False, "En una fractura desplazada de cuello femoral en >80 años la osteosíntesis tiene altísima falla y NAV."),
                ]),
                preg(4, "¿Qué ocurre biológicamente en la interfaz hueso-implante de un vástago no cementado si el micromovimiento inicial supera las 150 micras?", [
                    ("Se forma una membrana fibrosa inestable en lugar de osteointegración ósea", True, "El exceso de micromovimiento impide la diferenciación osteoblástica y conduce al aflojamiento."),
                    ("Se acelera la osteointegración mediante callo perióstico", False, "El crecimiento óseo poroso requiere estabilidad absoluta (<50 micras), no micromovimiento alto."),
                    ("El titanio se convierte en polimetilmetacrilato", False, "Concepto físicamente imposible."),
                    ("Disminuye el riesgo de infección periprotésica", False, "El tejido fibroso inestable y el aflojamiento no protegen contra infección."),
                ]),
                preg(5, "¿Cuál es la explicación biomecánica del fenómeno de 'stress shielding' en la metáfisis femoral proximal?", [
                    ("Un vástago rígido con fijación distal transfiere las cargas hacia la diáfisis, descargando el hueso proximal que se reabsorbe según la ley de Wolff", True, "Al no recibir estímulo mecánico, el fémur proximal sufre osteopenia por desuso."),
                    ("Reacción alérgica aguda al titanio", False, "Es un fenómeno puramente mecánico, no inmunológico."),
                    ("Infección crónica por Cutibacterium acnes", False, "La infección produce lisis irregular o aflojamiento séptico, no remodelación mecánica por descarga."),
                    ("Fractura por fatiga del polietileno", False, "El desgaste de polietileno produce osteólisis mediada por macrófagos, distinta del stress shielding."),
                ]),
                preg(6, "Justo en el momento de presurizar el cemento óseo en el canal femoral de una paciente de 82 años, la presión arterial cae súbitamente de 125/70 a 68/40 mmHg y la saturación de oxígeno baja a 86 %. ¿Qué evento está ocurriendo?", [
                    ("Síndrome de implantación de cemento óseo (embolización grasa/medular a circulación pulmonar)", True, "La alta presión intramedular empuja grasa, médula y microtrombos hacia los capilares pulmonares causando falla ventricular derecha aguda."),
                    ("Reacción anafiláctica retardada al titanio", False, "El cuadro agudo durante la presurización corresponde al síndrome de implantación de cemento."),
                    ("Lesión del nervio glúteo superior", False, "No produce colapso hemodinámico ni hipoxemia."),
                    ("Luxación intraoperatoria de la prótesis", False, "Ocurre durante el cementado antes de reducir la cadera."),
                ]),
                preg(7, "Un paciente presenta su TERCER episodio de luxación posterior a los 8 meses de una ATC primaria. ¿Cuál es el estudio indispensable antes de planear una cirugía de revisión?", [
                    ("TC de pelvis y rodillas para medir con precisión la anteversión real de la copa y del vástago femoral", True, "Revisar una luxación recurrente sin conocer la versión real de ambos componentes lleva a fallar de nuevo; las Rx simples no miden bien la versión."),
                    ("Resonancia magnética de tobillo", False, "No guarda relación con la inestabilidad de cadera."),
                    ("Colocar inmediatamente un inserto constreñido sin investigar si la copa está retrovertida", False, "Poner un inserto constreñido en una copa mal posicionada provoca arranque mecánico temprano."),
                    ("Solo fisioterapia de aductores", False, "Los aductores favorecen la luxación posterior; la inestabilidad recurrente exige corregir la causa mecánica."),
                ]),
                preg(8, "¿Cuál es la ventaja mecánica principal de usar una cabeza femoral de 36 mm frente a una de 28 mm (manteniendo grosor adecuado de HXLPE)?", [
                    ("Aumenta la relación cabeza-cuello (mayor arco libre de pinzamiento) y aumenta la distancia de salto, reduciendo las luxaciones", True, "Una cabeza más grande debe desplazarse una distancia mayor para salirse del borde de la copa y permite mayor arco antes del pinzamiento."),
                    ("Disminuye a cero el desgaste volumétrico en cualquier condición", False, "Aunque el HXLPE tolera bien 36 mm, el desgaste volumétrico tiende a ser ligeramente mayor si el inserto queda muy delgado."),
                    ("Aumenta el offset femoral automáticamente en 15 mm", False, "El diámetro de la cabeza no cambia el offset (eso lo hace la longitud del cuello o el ángulo del vástago)."),
                    ("Permite colocar la copa con 65° de inclinación sin riesgo", False, "Ninguna cabeza compensa una inclinación excesiva de la copa."),
                ]),
            ],
            "caso": {
                "titulo": "Cadera artrósica en paciente con fusión lumbar",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 72 años con artrodesis lumbar L3–S1 hace 4 años acude por coxartrosis derecha incapacitante. Su fémur es Dorr tipo C osteoporótico. ¿Qué estudio adicional de planificación debes solicitar además de la AP de pelvis calibrada?",
                        "opciones": [
                            {"t": "Radiografías laterales espinopélvicas de pie y sentada para evaluar la rigidez pélvica (cambio de PT)", "ok": True, "ir": "n2", "fb": "Exacto: en pacientes con artrodesis lumbar, la evaluación espinopélvica identifica la falta de retroversión al sentarse que dispara la luxación posterior."},
                            {"t": "Ningún otro estudio; basta con colocar la copa en exactamente 15° de anteversión de Lewinnek", "ok": False, "ir": "n1", "fb": "Error: una copa en 15° estándar puede resultar funcionalmente retrovertida al sentarse en una columna fusionada."},
                        ],
                    },
                    "n2": {
                        "texto": "Las vistas confirman columna rígida (cambio de PT = 2°). En quirófano decides copa con 22° de anteversión + sistema de doble movilidad y vástago femoral cementado. Justo antes de presurizar el cemento óseo, ¿qué medidas tomas?",
                        "opciones": [
                            {"t": "Lavado pulsátil y secado del canal, tapón distal, avisar al anestesiólogo para subir FiO2 y mantener volemia, y presurizar controladamente", "ok": True, "ir": "fin_ok", "fb": "Excelente: reduces al mínimo el riesgo de síndrome de implantación de cemento óseo y aseguras un manto homogéneo >=2 mm."},
                            {"t": "Mezclar cemento a mano sin tapón distal e inyectarlo rápido sin avisar a anestesia", "ok": False, "ir": "fin_mal", "fb": "Aumenta porosidad, falla del manto y riesgo de hipotensión o paro por embolización medular."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Implantación sin incidentes hemodinámicos, estabilidad perfecta en flexión profunda y rotación interna, y longitud simétrica. A un año la paciente camina libre de dolor y sin luxaciones."},
                    "fin_mal": {"fin": True, "texto": "Ignorar la interacción espinopélvica, el hueso Dorr C o el protocolo de cementación expone a complicaciones graves evitables."},
                },
            },
        },
        # =====================================================================
        # TEMA 3: Artroplastia total de rodilla (ATR) primaria
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-art-atr-primaria",
            "titulo": "Artroplastia total de rodilla (ATR) primaria",
            "anio": "R3",
            "bloque": 2,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Alineación mecánica vs cinemática, brechas en flexión/extensión, CR vs PS y tracking patelar",
            "minutos": 18,
            "preguntaInicial": "Durante una artroplastia total de rodilla primaria, al colocar los componentes de prueba notas que la rodilla extiende por completo con buena estabilidad, pero en 90° de flexión la brecha queda muy apretada y el inserto tiende a levantarse adelante ('book-open'): ¿cuál de los cortes debes modificar sin estropear la extensión?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "A diferencia de la cadera —una articulación en bola y cavidad con gran estabilidad ósea—, la rodilla es una articulación bisagra-deslizante cuya estabilidad depende por completo del balance tridimensional de los ligamentos colaterales y las brechas óseas. El residente de tercer año debe dominar el contraste entre alineación mecánica y cinemática, el algoritmo exacto de la tabla 2×2 para balancear brechas de flexión y extensión, la rotación correcta de los componentes para un tracking patelar impecable y la elección entre diseños que preservan (CR) o sustituyen (PS) el ligamento cruzado posterior.",
                "secciones": [
                    {
                        "titulo": "Filosofías de alineación: mecánica clásica, cinemática y funcional",
                        "rotulos": [
                            "Alineación mecánica clásica (eje mecánico neutro 0° +/- 3°)",
                            "Alineación cinemática: restaurar la línea articular preartrósica nativa",
                            "Alineación funcional y papel de la cirugía asistida por robótica/navegación",
                        ],
                        "puntos": [
                            "La ALINEACIÓN MECÁNICA CLÁSICA (Insall) ha sido el estándar de oro durante 40 años con tasas de supervivencia >90–95 % a 15–20 años. Su objetivo es restaurar un eje mecánico neutro (ángulo cadera-rodilla-tobillo HKA = 180° +/- 3°) realizando el corte femoral distal perpendicular al eje mecánico femoral (usualmente 5–7° de valgo respecto al eje anatómico intramedular) y el corte tibial proximal perpendicular al eje mecánico de la tibia (0° en el plano coronal). Para crear una brecha rectangular en flexión tras cortar la tibia a 0° (cuando la tibia nativa tiene ~3° de varo), el componente femoral se rota externamente ~3°.",
                            "Sin embargo, ~15–20 % de los pacientes con ATR mecánicamente 'perfecta' permanecen parcialmente insatisfechos. La ALINEACIÓN CINEMÁTICA busca reproducir la anatomía individual preartrósica del paciente resecando exactamente el mismo grosor de hueso y cartílago desgastado que sustituirá el implante, respetando la oblicuidad nativa de la línea articular (~3° varo tibial y ~3° valgo femoral distal) y minimizando las liberaciones ligamentosas. Actualmente se prefiere la 'alineación cinemática restringida' (límites seguros de +/- 3–5° de HKA global) para evitar sobrecargar el cemento tibial en varos constitucionales extremos.",
                            "La ALINEACIÓN FUNCIONAL (a menudo guiada por brazos robóticos o sensores de presión) combina lo mejor de ambos mundos: ajusta milimétricamente posición y rotación de los componentes dentro de límites seguros antes de cortar el hueso para lograr brechas equilibradas con mínimo daño a las partes blandas.",
                        ],
                        "figura": fig_png("r3-art-nb3-atr", "Artroplastia total de rodilla primaria: alineación mecánica de componentes femoral, polietileno y base tibial."),
                    },
                    {
                        "titulo": "Resección medida frente a balance de brechas y control rotacional",
                        "rotulos": [
                            "Referencias rotacionales femorales: eje transepicondíleo, línea de Whiteside y cóndilos posteriores",
                            "Referencia rotacional tibial: tercio medial de la tuberosidad anterior de la tibia (TAT)",
                            "Por qué la malrotación interna es la causa principal de subluxación patelar y dolor anterior",
                        ],
                        "puntos": [
                            "Existen dos técnicas clásicas para preparar el fémur: la RESECCIÓN MEDIDA (corta según referencias anatómicas fijas —eje transepicondíleo, línea anteroposterior de Whiteside y 3° de rotación externa respecto a la línea bicondílea posterior— y luego libera ligamentos) y el BALANCE DE BRECHAS ('gap balancing', donde se corta primero la tibia, se tensionan los ligamentos en flexión y se corta el fémur posterior paralelo a la tibia tensada). Muchos cirujanos combinan ambos métodos como doble verificación.",
                            "En el fémur, el EJE TRANSEPICONDÍLEO (TEA, del epicóndilo lateral al surco del epicóndilo medial) es la referencia anatómica más fiel del eje de flexo-extensión real, mientras que la LÍNEA DE WHITESIDE (fondo de la tróclea al vértice de la escotadura intercondílea) es perpendicular al TEA y resulta indispensable cuando el cóndilo lateral está hipoplásico (rodilla en valgo). En la tibia, la bandeja debe alinearse rotacionalmente con el TERCIO MEDIAL DE LA TUBEROSIDAD ANTERIOR DE LA TIBIA (TAT) y el centro del tobillo.",
                            "Graba esta ley absoluta de ATR: la MALROTACIÓN INTERNA del componente femoral o tibial desplaza lateralmente el vector del aparato extensor (aumenta el ángulo Q efectivo), produce subluxación/luxación patelar lateral, dolor anterior crónico, inestabilidad en flexión y fracaso prematuro. JAMÁS coloques el fémur o la tibia en rotación interna.",
                        ],
                        "figura": fig_svg("r3-art-atr-balance", "Referencias rotacionales clave, algoritmo de balance de brechas 2×2 y selección entre diseños CR y PS."),
                    },
                    {
                        "titulo": "Dominio de la tabla 2×2 del balance de brechas en flexión y extensión",
                        "rotulos": [
                            "Regla madre: la tibia afecta AMBAS brechas; fémur distal solo EXTENSIÓN; fémur posterior solo FLEXIÓN",
                            "Los cuatro escenarios clásicos de desbalance (tensa/laxa en extensión vs flexión)",
                            "Manejo específico de la elevación iatrogénica de la línea articular ('patella baja')",
                        ],
                        "puntos": [
                            "Toda decisión de balance en ATR obedece una regla geométrica brillante: el CORTE TIBIAL (y el grosor del inserto de polietileno) modifica TANTO la brecha de extensión COMO la brecha de flexión por igual; el FÉMUR DISTAL (y la cápsula posterior) modifica ÚNICAMENTE la brecha de extensión; y el FÉMUR POSTERIOR (talla anteroposterior femoral y pendiente tibial posterior) modifica ÚNICAMENTE la brecha de flexión.",
                            "Aplica la tabla 2×2 en segundos en quirófano: 1) TENSA EN EXTENSIÓN Y FLEXIÓN -> resecar más tibia (o inserto más delgado); 2) LAXA EN EXTENSIÓN Y FLEXIÓN -> colocar un inserto de polietileno más grueso; 3) TENSA SOLO EN EXTENSIÓN (flexión normal -> contractura en flexión) -> primero retirar osteofitos posteriores y liberar la cápsula posterior; si persiste, resecar 2 mm adicionales de fémur distal; y 4) TENSA SOLO EN FLEXIÓN (extensión normal) -> aumentar la pendiente tibial posterior, liberar parcialmente el LCP (en CR) o reducir una talla el componente femoral (desplazando más atrás el corte posterior). Si la rodilla queda LAXA SOLO EN FLEXIÓN (extensión normal), hay que aumentar una talla femoral con aumentos posteriores o resecar más fémur distal y subir el grosor del polietileno.",
                            "Cuidado con resecar en exceso el fémur distal: elevar la línea articular más de 5–8 mm genera 'patella baja' relativa (choque del polo inferior rotuliano contra el polietileno), debilidad del cuádriceps e inestabilidad en flexión media ('mid-flexion instability').",
                        ],
                        "figura": fig_svg("r3-art-atr-balance", "Matriz 2×2 de resolución de brechas desbalanceadas en extensión y flexión durante la ATR."),
                        "ejercicio": {
                            "pregunta": "Durante las pruebas de ATR, la extensión es completa y estable (0°), pero al flexionar a 90° la rodilla está muy apretada y el borde anterior de la bandeja tibial de prueba se levanta ('lift-off'). ¿Por qué NO debes recortar más fémur distal y qué debes hacer en su lugar?",
                            "respuesta": "Recortar fémur distal solo aflojaría la extensión (que ya estaba bien) provocando hiperextensión; para abrir únicamente la brecha de flexión debes aumentar la pendiente tibial posterior, verificar osteofitos/LCP tenso o bajar una talla el componente femoral.",
                        },
                    },
                    {
                        "titulo": "Elección del diseño protésico: preservación (CR) vs sustitución del LCP (PS)",
                        "rotulos": [
                            "Diseño CR (Cruciate-Retaining): preservación ósea y propiocepción del LCP",
                            "Diseño PS (Posterior-Stabilized): mecanismo poste-leva para rollback predecible",
                            "Indicaciones donde PS supera claramente a CR y complicaciones propias de cada uno",
                        ],
                        "puntos": [
                            "El diseño con PRESERVACIÓN DEL LCP (CR) conserva el ligamento cruzado posterior nativo para generar el retroceso femoral ('femoral rollback') al flexionar. Sus ventajas son ahorrar hueso en la escotadura intercondílea (no requiere fresar un cajón central), reducir el riesgo de fractura condilar intraoperatoria, evitar el síndrome de 'patellar clunk' y conservar cierta propiocepción. Requiere un LCP intacto y bien balanceado (un LCP muy tenso provoca 'lift-off' en flexión; uno insuficiente produce inestabilidad posterior tardía).",
                            "El diseño con SUSTITUCIÓN DEL LCP (PS) reseca el LCP y emplea un mecanismo de poste tibial de polietileno que articula con una leva metálica femoral ('cam-post') para forzar el rollback femoral a partir de ~70° de flexión. Ofrece una técnica más reproducible y una flexión final ligeramente mayor en deformidades severas en varo/valgo, contractura en flexión >15–20°, artritis reumatoide (donde el LCP suele debilitarse), antecedente de patelectomía o deficiencia previa del LCP.",
                            "Los resultados funcionales y de supervivencia a largo plazo son equivalentes entre CR y PS en rodillas primarias sin deformidad extrema; también existen insertos ultracongruentes ('anterior-stabilized' o medial-pivot) que ofrecen estabilidad posterior sin fresar el cajón intercondíleo. Conoce las complicaciones propias de PS: 'patellar clunk' (nódulo fibroso suprarrotuliano que chasquea al extender desde flexión) y luxación del poste ('cam jump') si la brecha de flexión queda demasiado laxa.",
                        ],
                        "figura": fig_png("r3-art-nb3-atr", "Geometría de contacto femorotibial y diseño de componentes en artroplastia total de rodilla."),
                    },
                    {
                        "titulo": "Manejo de la rótula y comprobación del tracking patelar",
                        "rotulos": [
                            "Resuperficialización patelar selectiva vs rutinaria y grosor remanente seguro (>=12–15 mm)",
                            "Medialización del botón rotuliano y preservación de la arteria genicular superolateral",
                            "Prueba 'sin pulgares' (no-thumb test) y algoritmo ante subluxación lateral",
                        ],
                        "puntos": [
                            "El manejo de la rótula (resuperficialización con botón de polietileno vs denervación/pateloplastia sin botón) muestra resultados comparables en muchos ensayos, aunque resuperficializar tiende a reducir levemente la tasa de reoperación por dolor anterior y es claramente preferible en artritis inflamatoria (AR), maltracking previo o artrosis patelofemoral severa con hueso expuesto. Si colocas botón patelar, restaura el grosor nativo de la rótula dejando un remanente óseo mínimo de 12 a 15 mm (dejar <10–12 mm multiplica el riesgo de fractura patelar) y coloca el botón ligeramente MEDIALIZADO para favorecer el centrado troclear.",
                            "Al comprobar el recorrido patelar con la prueba SIN PULGARES ('no-thumb test', llevando la rodilla de 0° a 120° con el torniquete desinflado —pues el torniquete aprisiona el cuádriceps simulando maltracking—), la rótula debe permanecer centrada en la tróclea sin despegar su faceta medial.",
                            "Si la rótula se subluxa lateralmente, NUNCA hagas una liberación retinacular lateral como primer reflejo: revisa primero las causas técnicas corregibles (malrotación interna femoral o tibial, valgo excesivo, sobrellenado del compartimento anterior o botón patelar muy lateral). Solo si la alineación y rotación son impecables y persiste tensión lateral, realiza liberación lateral escalonada preservando la arteria genicular superolateral (para evitar necrosis avascular de la rótula).",
                        ],
                        "figura": fig_svg("r3-art-atr-balance", "Verificación del tracking patelar y prevención de malrotación interna en ATR."),
                    },
                    {
                        "titulo": "Fijación, abordaje parapatelar medial y control del dolor en ATR",
                        "rotulos": [
                            "Abordaje parapatelar medial vs subvastus/midvastus y protección del aparato extensor",
                            "Cementación de ATR frente a ATR no cementada moderna de metal trabecular",
                            "Rehabilitación precoz de extensión completa y prevención de rigidez",
                        ],
                        "puntos": [
                            "El abordaje PARAPATELAR MEDIAL es el estándar universal por su exposición excelente y extensible (deja un manguito tendinoso de 5 mm en el borde medial del cuádriceps para cierre hermético); variantes preservadoras del cuádriceps (subvastus/midvastus) reducen el dolor inicial pero son más difíciles en pacientes obesos o muy rígidos. Protege celosamente el TENDÓN ROTULIANO en la tuberosidad tibial durante la eversión o subluxación lateral de la rótula: su avulsión es una de las complicaciones más devastadoras de la ATR.",
                            "La ATR CEMENTADA sigue siendo el estándar de oro por su fiabilidad histórica (>92 % a 15 años), aunque la ATR NO CEMENTADA moderna (metal altamente poroso impreso en 3D) gana terreno en varones jóvenes activos y pacientes obesos con buena calidad ósea, buscando evitar el aflojamiento aséptico tardío del cemento tibial.",
                            "A diferencia de la cadera, la rodilla duele más en el posoperatorio inmediato y tiene tendencia a la artrofibrosis: el bloqueo del canal de los aductores (preserva fuerza del cuádriceps para caminar el día 0), la infiltración periarticular (LIA), el ácido tranexámico y la fisioterapia enfocada desde el día 1 en lograr 0° de extensión y >90–110° de flexión son esenciales. Si a las 6–12 semanas la flexión es <90° pese a terapia intensa, se indica manipulación bajo anestesia (MUA) temprana.",
                        ],
                        "figura": fig_svg("r3-art-atr-balance", "Principios de exposición segura del tendón rotuliano, cementación y recuperación de arco de movilidad."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Tabla 2×2 maestra de balance de brechas en artroplastia total de rodilla",
                    "columnas": ["Brecha de Extensión", "Brecha de Flexión", "Diagnóstico mecánico", "Acción correctora exacta"],
                    "filas": [
                        ["Tensa", "Tensa", "Espacio global insuficiente", "Resecar más tibia (o usar inserto más delgado)"],
                        ["Laxa", "Laxa", "Espacio global excesivo", "Colocar inserto de polietileno más grueso"],
                        ["Tensa", "Normal", "Contractura en flexión", "1) Retirar osteofitos y liberar cápsula posterior; 2) si persiste, resecar +2 mm fémur distal"],
                        ["Normal", "Tensa", "Tensión selectiva en flexión", "Aumentar pendiente tibial posterior, liberar/resecar LCP o bajar 1 talla femoral"],
                        ["Normal", "Laxa", "Inestabilidad en flexión", "Subir 1 talla femoral (aumentos posteriores) o resecar fémur distal + inserto más grueso"],
                    ],
                },
                "banderas_rojas": [
                    "Colocar el componente femoral o tibial en rotación interna: causa principal de subluxación patelar, dolor anterior crónico e inestabilidad en flexión.",
                    "Traccionar bruscamente el tendón rotuliano en una rodilla rígida al intentar evertir la rótula: riesgo de avulsión del tendón rotuliano (catástrofe funcional).",
                    "Dejar un remanente óseo patelar menor de 10–12 mm al resuperficializar la rótula: dispara el riesgo de fractura periprotésica rotuliana.",
                    "Elevar la línea articular >8 mm por resecar fémur distal en exceso: produce 'patella baja' e inestabilidad en flexión media.",
                ],
                "perlas": [
                    "Regla de oro de las brechas: la tibia cambia ambas; el fémur distal solo la extensión; el fémur posterior y la pendiente tibial solo la flexión.",
                    "Desinfla el torniquete antes de juzgar definitivamente un maltracking patelar leve en la prueba 'sin pulgares'.",
                    "Alinea la rotación de la bandeja tibial con el tercio medial de la tuberosidad anterior de la tibia (TAT).",
                    "Si una rodilla queda con <90° de flexión pese a rehabilitación, la manipulación bajo anestesia (MUA) funciona mejor dentro de las primeras 6 a 12 semanas.",
                    "La verificación sistemática del eje rotacional femoral usando al menos dos referencias independientes (eje transepicondíleo quirúrgico, línea anteroposterior de Whiteside y referencia de cóndilos posteriores a 3° de rotación externa en varo) evita la malrotación interna, causa principal de dolor femororrotuliano e inestabilidad patelar.",
                    "En la planificación de la pendiente tibial posterior ('posterior tibial slope'), un implante con retención de cruzado posterior (CR) requiere habitualmente entre 3° y 7° de inclinación posterior para preservar el deslizamiento femoral ('rollback'), mientras que un implante posteroestabilizado (PS) suele colocarse entre 0° y 3° para prevenir pinzamiento anterior del poste de polietileno.",
                    "El posicionamiento del componente tibial en rotación externa apuntando al tercio medial de la tuberosidad anterior de la tibia (línea de Akagi desde el borde medial del tendón rotuliano al centro del LCP) previene el sobrevuelo posterolateral y mejora el recorrido rotuliano.",
                    "La técnica de cementación de alta calidad en ATR incluye secado meticuloso del hueso esponjoso con lavado pulsátil a presión y esponjas secas, aplicación de cemento en fase de trabajo adecuada tanto en el hueso como en la cara inferior del implante, presurización manual y retiro exhaustivo de todo cemento extruido en el compartimento posterior antes del fraguado.",
                    "La evaluación del recorrido rotuliano con la 'prueba sin pulgares' ('no-thumb test') en todo el arco de flexión 0°–120°, preferentemente con el torniquete desinflado para evitar tracción artificial del vasto lateral, permite distinguir un verdadero desequilibrio retinacular de una malrotación de componentes que exige corrección ósea.",
                    "La conservación de la almohadilla grasa de Hoffa cuando es posible y el cierre capsular en flexión de 30°–45° con sutura barbada o puntos separados herméticos disminuyen el riesgo de fístula sinovial, sangrado posoperatorio y rigidez temprana.",
                ],
            },
            "guion": {
                "entrada": "En artroplastia de rodilla no basta con cortar hueso recto: todo el éxito depende de equilibrar dos rectángulos —la brecha de extensión y la brecha de flexión— y rotar los componentes sin jamás caer en rotación interna. Hoy vas a dominar la tabla dos por dos de brechas y la elección entre diseños CR y PS.",
                "puentes": [
                    "Empecemos comparando las tres filosofías actuales de alineación: mecánica clásica, cinemática y funcional.",
                    "Veamos las referencias anatómicas que garantizan una rotación femoral y tibial perfecta para la rótula.",
                    "Ahora memoricemos para siempre la tabla dos por dos de balance de brechas en extensión y flexión.",
                    "Comparemos los diseños que preservan el cruzado posterior frente a los posterior-estabilizados con poste y leva.",
                    "Revisemos el manejo de la rótula, el espesor óseo seguro y cómo resolver un maltracking en la prueba sin pulgares.",
                    "Cerremos con la protección del tendón rotuliano, el control del dolor sin debilidad del cuádriceps y la prevención de rigidez.",
                ],
                "cierre": "Lleva al quirófano estas cuatro reglas de rodilla: nunca coloques un componente en rotación interna; domina la tabla dos por dos recordando que la tibia cambia ambas brechas y el fémur distal solo la extensión; protege siempre el tendón rotuliano; y deja al menos doce a quince milímetros de hueso al resuperficializar la rótula.",
            },
            "guias": [
                {"nombre": "AAOS Clinical Practice Guideline: Surgical Management of Osteoarthritis of the Knee", "anio": 2022, "url": "https://www.aaos.org/quality/quality-programs/lower-extremity-programs/osteoarthritis-of-the-knee/"},
                {"nombre": "Kinematic vs Mechanical Alignment in Total Knee Arthroplasty (PMC)", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7156579/"},
                {"nombre": "Gap Balancing and Flexion-Extension Mismatch in TKA (PubMed)", "anio": 2016, "url": "https://pubmed.ncbi.nlm.nih.gov/27102657/"},
            ],
            "tarjetas": [
                card(1, "¿A qué ángulo respecto al eje anatómico femoral suele cortarse el fémur distal en la alineación mecánica clásica?", "Entre 5° y 7° de valgo (para quedar perpendicular al eje mecánico femoral)."),
                card(2, "¿Cuál es la referencia anatómica rotacional estándar en la tibia para orientar la bandeja tibial?", "El tercio medial de la tuberosidad anterior de la tibia (TAT)."),
                card(3, "¿Qué ejes rotacionales femorales aseguran una rotación externa adecuada (~3°)?", "Paralelo al eje transepicondíleo (TEA), perpendicular a la línea AP de Whiteside y ~3° externos a la línea bicondílea posterior."),
                card(4, "¿Cuál es la causa técnica más frecuente de maltracking lateral de la rótula tras una ATR?", "La malrotación INTERNA del componente femoral o tibial."),
                card(5, "En la tabla 2×2 de brechas, ¿qué solución corresponde si la rodilla está tensa en extensión Y tensa en flexión?", "Resecar más tibia proximal (o disminuir el grosor del inserto de polietileno)."),
                card(6, "En la tabla 2×2 de brechas, ¿qué acción corrige una rodilla tensa SOLO en extensión (flexión normal)?", "Retirar osteofitos posteriores y liberar la cápsula posterior; si persiste, resecar 2 mm adicionales de fémur distal."),
                card(7, "En la tabla 2×2 de brechas, ¿qué acción corrige una rodilla tensa SOLO en flexión (extensión normal)?", "Aumentar la pendiente tibial posterior, liberar parcialmente el LCP (en CR) o reducir una talla el componente femoral."),
                card(8, "¿En qué casos se prefiere un diseño PS (posterior-estabilizado) sobre un CR?", "Deformidades severas en varo/valgo, contractura en flexión marcada, artritis reumatoide, patelectomía previa o LCP incompetente."),
                card(9, "¿Qué es el síndrome de 'patellar clunk' y a qué diseño protésico se asocia?", "Un nódulo fibroso suprarrotuliano que atrapa y salta en el cajón intercondíleo al extender; es clásico de diseños PS."),
                card(10, "¿Cuál es el espesor óseo remanente mínimo seguro al resuperficializar la rótula?", "De 12 a 15 mm (menos de 10–12 mm eleva significativamente el riesgo de fractura rotuliana)."),
                card(11, "¿Por qué debe desinflarse el torniquete antes de realizar una liberación lateral por maltracking patelar leve?", "Porque el torniquete ancla el cuádriceps lateralmente y puede producir un falso positivo en la prueba 'sin pulgares'."),
                card(12, "¿Cuál es la ventana óptima para realizar una manipulación bajo anestesia (MUA) si la rodilla evoluciona rígida (<90° flexión)?", "Entre las 6 y 12 semanas posoperatorias (antes de que las adherencias fibrosas maduren y aumente el riesgo de fractura)."),
            ],
            "preguntas": [
                preg(1, "Durante la reducción de prueba de una ATR primaria, la brecha de extensión es simétrica y permite 0° completos, pero la brecha de flexión a 90° está sumamente tensa con levantamiento anterior del inserto ('lift-off'). ¿Cuál es la corrección mecánica adecuada?", [
                    ("Aumentar la pendiente tibial posterior, verificar tensión del LCP o bajar una talla el componente femoral", True, "Esas maniobras abren selectivamente la brecha de flexión sin alterar la extensión que ya estaba balanceada."),
                    ("Resecar 4 mm adicionales de fémur distal", False, "Resecar fémur distal aflojaría únicamente la extensión, creando hiperextensión sin resolver la flexión."),
                    ("Colocar un inserto de polietileno 4 mm más grueso", False, "Apretaría aún más tanto la flexión como la extensión."),
                    ("Rotar internamente 5° el componente femoral", False, "La rotación interna desestabiliza la rótula y empeora la asimetría en flexión."),
                ]),
                preg(2, "Tras implantar los componentes de prueba de una ATR, la rodilla queda tensa tanto en extensión completa (le faltan 10° para extender) como en flexión a 90°. ¿Qué corte resuelve ambos planos a la vez?", [
                    ("Resecar 2–3 mm adicionales de tibia proximal (o bajar grosor del inserto)", True, "La tibia participa por igual en la brecha de extensión y en la brecha de flexión."),
                    ("Resecar más fémur posterior únicamente", False, "Solo abriría la brecha de flexión dejando persistente la contractura en extensión."),
                    ("Resecar más fémur distal únicamente", False, "Solo abriría la brecha de extensión dejando la flexión apretada."),
                    ("Aumentar el grosor del botón patelar", False, "Aumentaría aún más la tensión anterior en flexión."),
                ]),
                preg(3, "Un paciente de 69 años operado hace 6 meses de ATR consulta por dolor anterior persistente y subluxación lateral de la rótula en la radiografía axial de Merchant. La TC muestra el componente femoral rotado internamente 5° respecto al eje transepicondíleo. ¿Cuál es la causa raíz y el tratamiento definitivo?", [
                    ("Malrotación interna del componente femoral; requiere cirugía de revisión para corregir la rotación del componente", True, "Una liberación lateral de partes blandas aislada fracasa cuando el origen es una malrotación ósea severa del componente."),
                    ("Debilidad aislada del músculo sartorio; se resuelve con hielo", False, "La malrotación mecánica de 5° internos no se corrige con medidas conservadoras."),
                    ("Liberación lateral retinacular artroscópica aislada", False, "No corrige el vector óseo malrotado y suele recidivar."),
                    ("Retiro simple del botón rotuliano dejando el fémur rotado", False, "Dejaría el maltracking y el dolor femororrotuliano sin resolver."),
                ]),
                preg(4, "¿Qué complicación intraoperatoria se previene al dejar un remanente óseo de al menos 12–15 mm y colocar el botón rotuliano ligeramente medializado?", [
                    ("Fractura periprotésica de la rótula y maltracking lateral", True, "Conservar >=12–15 mm protege la resistencia mecánica patelar y medializar el botón reproduce la cresta nativa mejorando el centrado."),
                    ("Lesión del nervio peroneo común", False, "El nervio peroneo es posterolateral, sin relación con el corte rotuliano."),
                    ("Aflojamiento del vástago femoral", False, "No guarda relación con la fijación femoral."),
                    ("Síndrome de embolia grasa", False, "Depende de la instrumentación intramedular, no del botón patelar."),
                ]),
                preg(5, "¿En cuál de estos pacientes tiene una ventaja clara elegir un diseño posterior-estabilizado (PS) sobre uno que retiene el LCP (CR)?", [
                    ("Paciente con artritis reumatoide avanzada, contractura en flexión de 20° y deformidad severa en valgo", True, "En artritis inflamatoria y deformidades severas el LCP suele ser incompetente o dificultar el balance, por lo que el diseño PS es mucho más predecible."),
                    ("Paciente joven con gonartrosis leve medial sin deformidad y LCP sano", False, "En rodillas sin deformidad severa con LCP sano, CR y PS funcionan igualmente bien y CR ahorra hueso."),
                    ("Paciente con sospecha de infección articular activa", False, "Una infección activa contraindica cualquier prótesis primaria, sea CR o PS."),
                    ("Paciente con fractura aguda de meseta tibial sin artrosis", False, "El manejo indicado es osteosíntesis, no ATR primaria."),
                ]),
                preg(6, "¿Por qué el bloqueo del canal de los aductores ha desplazado al bloqueo clásico del nervio femoral en los protocolos modernos de analgesia de ATR?", [
                    ("Bloquea selectivamente el nervio safeno sensitivo preservando la fuerza motora del cuádriceps para caminar el mismo día sin caídas", True, "El bloqueo femoral paraliza el cuádriceps elevando el riesgo de caídas hospitalarias; el canal de los aductores ofrece analgesia similar con fuerza preservada."),
                    ("Elimina la necesidad de tromboprofilaxis", False, "No reemplaza la profilaxis antitrombótica."),
                    ("Anestesia completamente el nervio ciático posterior", False, "El canal de los aductores es anterior/medial y no bloquea el ciático."),
                    ("Cura la artrofibrosis posoperatoria", False, "Facilita la terapia temprana, pero es una técnica analgésica regional."),
                ]),
                preg(7, "En la filosofía de alineación cinemática restringida de ATR, ¿qué busca el cirujano a diferencia de la alineación mecánica clásica?", [
                    ("Restaurar la oblicuidad nativa de la línea articular preartrósica dentro de límites seguros (+/- 3–5° HKA) con mínimas liberaciones ligamentosas", True, "La alineación cinemática respeta la cinemática individual de la rodilla reduciendo la necesidad de liberaciones agresivas."),
                    ("Colocar siempre la rodilla en 12° de varo residual", False, "La alineación cinemática restringida impone límites seguros para evitar sobrecarga tibial por varo extremo."),
                    ("Cortar obligatoriamente la tibia a 0° y liberar siempre el LCM superficial", False, "Eso es contrario al concepto de alineación cinemática."),
                    ("Implantar siempre una prótesis de bisagra rotatoria", False, "Las bisagras se reservan a inestabilidades ligamentosas masivas o revisiones."),
                ]),
                preg(8, "Al realizar una liberación lateral retinacular en ATR por tensión lateral residual tras verificar rotación correcta de componentes, ¿qué vaso debemos respetar para prevenir necrosis avascular de la rótula?", [
                    ("La arteria genicular superolateral", True, "Tras un abordaje parapatelar medial que sacrifica las geniculares mediales, la genicular superolateral es el principal aporte sanguíneo remanente de la rótula."),
                    ("La arteria poplítea", False, "Es posterior, alejada del retináculo lateral."),
                    ("La arteria tibial anterior recurrente distal", False, "Irriga el compartimento anterior proximal, no es el vaso clave del borde superolateral rotuliano."),
                    ("La arteria femoral profunda", False, "Se ubica en el muslo proximal."),
                ]),
            ],
            "caso": {
                "titulo": "Desbalance en extensión y maltracking en ATR",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Operas una ATR primaria en una mujer de 67 años con gonartrosis medial y contractura en flexión de 15°. Tras realizar los cortes iniciales, la brecha de flexión a 90° es excelente y estable, pero en extensión la rodilla se detiene a -12° (muy tensa en extensión). ¿Cuál es tu primer paso correcto?",
                        "opciones": [
                            {"t": "Retirar completamente los osteofitos femorales posteriores y liberar la cápsula posterior; solo si persiste, resecar 2 mm adicionales de fémur distal", "ok": True, "ir": "n2", "fb": "Excelente: los osteofitos posteriores tensan la cápsula impidiendo extender; liberarlos primero corrige la extensión sin elevar innecesariamente la línea articular."},
                            {"t": "Resecar 4 mm adicionales de tibia proximal de inmediato", "ok": False, "ir": "n1", "fb": "Error: resecar más tibia abriría también la brecha de flexión que ya estaba balanceada, provocando inestabilidad en flexión."},
                        ],
                    },
                    "n2": {
                        "texto": "La rodilla ya extiende a 0° con brechas perfectamente rectangulares. Al hacer la prueba 'sin pulgares' con el torniquete inflado notas ligera inclinación lateral de la rótula. ¿Qué haces antes de cortar el retináculo lateral?",
                        "opciones": [
                            {"t": "Comprobar la rotación externa del fémur y la tibia (TAT) y repetir la prueba tras desinflar el torniquete", "ok": True, "ir": "fin_ok", "fb": "Perfecto: siempre se verifica la rotación ósea y se desinfla el torniquete (que tracciona el cuádriceps) antes de hacer una liberación lateral."},
                            {"t": "Seccionar de inmediato todo el retináculo lateral incluyendo la arteria genicular superolateral", "ok": False, "ir": "fin_mal", "fb": "Una liberación innecesaria que sacrifique la genicular superolateral pone en riesgo la vascularización de la rótula."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Al desinflar el torniquete y confirmar rotación neutra-externa perfecta, la rótula corre centrada sin necesidad de liberación lateral. La paciente alcanza 0–125° a las 8 semanas."},
                    "fin_mal": {"fin": True, "texto": "Saltarse la secuencia del balance de brechas o realizar liberaciones sin descartar errores rotacionales compromete el resultado de la ATR."},
                },
            },
        },
        # =====================================================================
        # TEMA 4: Manejo de deformidades complejas en ATR primaria
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-art-atr-deformidades",
            "titulo": "Manejo de deformidades complejas en ATR primaria",
            "anio": "R3",
            "bloque": 2,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Liberaciones en varo/valgo severo, contractura en flexión, defectos AORI y prótesis unicompartimental",
            "minutos": 18,
            "preguntaInicial": "Al planificar una ATR primaria en una paciente con rodilla en valgo fijo de 22°, ¿por qué NO debes usar la referencia clásica de 3° desde los cóndilos posteriores para rotar el fémur y qué nervio periférico debes vigilar estrechamente al despertar?",
            "repasoClase": [1, 2, 4, 6, 8],
            "resumen": {
                "intro": "No todas las rodillas primarias se comportan como casos de libro: los varos severos con defecto tibial posteromedial, las rodillas en valgo con hipoplasia del cóndilo lateral y riesgo peroneo, las contracturas en flexión rígidas y la pérdida ósea metafisaria ponen a prueba el criterio reconstructivo del R3. Además, dominar las indicaciones estrictas de la artroplastia unicompartimental (UKA) te permitirá ofrecer preservación ligamentaria cuando realmente corresponde y evitar fracasos tempranos cuando está contraindicada.",
                "secciones": [
                    {
                        "titulo": "Secuencia escalonada de balance en la rodilla en varo severo",
                        "rotulos": [
                            "Paso 1 obligatorio: resecar TODOS los osteofitos mediales y liberar LCM profundo",
                            "Secuencia progresiva: cápsula posteromedial, semimembranoso, pie de ganso y LCM superficial",
                            "Osteotomía de reducción tibial medial ('reduction osteotomy') como alternativa conservadora",
                        ],
                        "puntos": [
                            "La rodilla en VARO es la deformidad más frecuente en gonartrosis (>80 %). El error más común es cortar estructuras ligamentosas principales demasiado pronto: el PRIMER paso siempre es retirar todos los OSTEOFITOS MEDIALES femorales y tibiales (que actúan como tiendas de campaña tensando el LCM) y liberar subperiósticamente la cápsula anteromedial y el LIGAMENTO COLATERAL MEDIAL PROFUNDO hasta la línea posteromedial. Esto corrige por sí solo la mayoría de los varos leves a moderados.",
                            "Si tras retirar osteofitos y realizar los cortes óseos persiste rigidez medial, sigue una liberación escalonada comprobando con espaciadores tras cada paso: 1) esquina posteromedial y inserción del SEMIMEMBRANOSO (abre especialmente la brecha de extensión); 2) inserción del pie de ganso (pes anserinus); y 3) liberación controlada o 'pie-crusting' (múltiples microincisiones puntiformes) del LIGAMENTO COLATERAL MEDIAL SUPERFICIAL (abre tanto flexión como extensión; nunca seccionarlo de golpe o provocarás inestabilidad medial grave que exigirá inserto constreñido o bisagra).",
                            "Un recurso brillante para varos severos sin destruir el LCM superficial es la OSTEOTOMÍA DE REDUCCIÓN TIBIAL MEDIAL: se desplaza lateralmente una talla la bandeja tibial y se reseca verticalmente el reborde óseo medial sobresaliente (2–4 mm), logrando relajar la manga medial de forma completamente proporcional y segura.",
                        ],
                        "figura": fig_svg("r3-art-atr-compleja", "Secuencia escalonada de liberaciones ligamentosas en varo/valgo, defectos óseos AORI y criterios de UKA."),
                    },
                    {
                        "titulo": "Rodilla en valgo severo: hipoplasia condilar, pie-crusting y nervio peroneo",
                        "rotulos": [
                            "Trampa rotacional del valgo: hipoplasia del cóndilo lateral -> usar Whiteside y TEA",
                            "Estructuras laterales tensas en extensión (BIT) vs flexión (poplíteo/LCL) y pie-crusting",
                            "Prevención y manejo de la parálisis del nervio peroneo común",
                        ],
                        "puntos": [
                            "La rodilla en VALGO (~10–15 % de las ATR, frecuente en mujeres y artritis reumatoide) es técnicamente más engañosa que el varo. Su primera gran trampa es la HIPOPLASIA DEL CÓNDILO FEMORAL LATERAL (sobre todo posterior): si apoyas la guía rotacional en los cóndilos posteriores pensando en 3° externos, acabarás colocando el componente femoral en MALROTACIÓN INTERNA SEVERA con luxación rotuliana garantizada. En toda rodilla en valgo debes orientar la rotación femoral usando la LÍNEA DE WHITESIDE y el EJE TRANSEPICONDÍLEO (y elegir 3–5° de valgo femoral distal en lugar de 6–7° para no hipercorregir).",
                            "En el valgo (clasificación de Ranawat: I corregible, II fija con LCM funcional, III con LCM insuficiente que exige implante constreñido VVC o bisagra), la técnica predilecta hoy es la liberación mediante 'PIE-CRUSTING' controlada (múltiples punciones con bisturí #11 o aguja con la brecha bajo tensión laminar). Recuerda qué estructura tensa cada plano: la BANDA ILIOTIBIAL (BIT) y la cápsula posterolateral tensan sobre todo la EXTENSIÓN; el TENDÓN POPLÍTEO tensa sobre todo la FLEXIÓN; y el LIGAMENTO COLATERAL LATERAL (LCL) tensa ambos planos (preservarlo siempre que sea posible o usar un implante constreñido si cede).",
                            "La complicación neurológica temida al corregir un valgo severo (>15–20°) combinado con contractura en flexión es la PARÁLISIS DEL NERVIO PERONEO COMÚN (0.5–3 %, por tracción aguda al estirar el lado lateral acortado). Vigila dorsiflexión del hallux al despertar: si aparece déficit nuevo, FLEXIONA de inmediato la rodilla 30–40°, retira vendajes apretados y desinfla/revisa cualquier compresión externa.",
                        ],
                        "figura": fig_svg("r3-art-atr-compleja", "Trampa rotacional de la hipoplasia lateral y protocolo de liberación en pie-crusting del valgo severo."),
                        "ejercicio": {
                            "pregunta": "A la hora de salir de quirófano tras una ATR en una rodilla con valgo fijo de 24° y contractura en flexión de 15°, la paciente no logra dorsiflexionar el tobillo ni extender el hallux. ¿Cuál es la primera maniobra inmediata en sala de recuperación?",
                            "respuesta": "Retirar todo vendaje compresivo circunferencial alrededor de la cabeza del peroné y colocar la rodilla en flexión de 30–40° para relajar inmediatamente la tensión sobre el nervio peroneo común, documentando la evolución neurológica seriada.",
                        },
                    },
                    {
                        "titulo": "Contractura en flexión severa y rigidez (rodilla anquilosada)",
                        "rotulos": [
                            "Corrección paso a paso de contractura en flexión sin elevar en exceso la línea articular",
                            "Exposición segura de la rodilla rígida: rectus snip, cuadriceplastia en V-Y y osteotomía de TAT",
                            "Cuándo escalar el nivel de constricción: CR -> PS -> VVC (condilar constreñido) -> Bisagra",
                        ],
                        "puntos": [
                            "Ante contracturas en flexión >15–20°, la secuencia obligatoria es: 1) liberar el LCM/cápsula en su plano; 2) retirar TODOS los osteofitos posteriores y despegar la cápsula posterior del fémur distal con elevador curvo; 3) resecar 2 mm (raramente hasta 4 mm) adicionales de fémur distal si la brecha de extensión sigue estrecha (evitando resecciones masivas que eleven la línea articular y causen patella baja). Recuerda que una contractura residual menor de 5–10° suele mejorar en la rehabilitación, pero >15° persiste y agota el cuádriceps.",
                            "En rodillas muy rígidas (<45–60° de flexión previa) el peligro número uno es arrancar el tendón rotuliano al intentar exponer la tibia. Usa la ESCALERA DE EXPOSICIÓN EXTENSIBLE: primero limpieza profunda de los recesos lateral y medial + liberación de adherencias cuadricipitales; segundo, corte proximal oblicuo en el tendón del cuádriceps ('RECTUS SNIP' a 45° hacia superolateral, excelente y sin cambiar la rehabilitación); y solo en casos extremos, OSTEOTOMÍA DE LA TUBEROSIDAD ANTERIOR DE LA TIBIA (TAT, fragmento largo >=6–8 cm fijado con tornillos/cerclajes) o plastia en V-Y (deja mayor retraso extensor).",
                            "Domina la escalera de CONSTRICCIÓN PROTÉSICA según la competencia ligamentaria final: 1) CR (LCP y colaterales sanos); 2) PS (LCP ausente, colaterales sanos); 3) VVC / Condilar Constreñido en varo-valgo (poste alto y ancho que tolera insuficiencia parcial de LCM o LCL; exige añadir vástagos cortos/medianos para repartir el mayor estrés hacia las diáfisis); y 4) BISAGRA ROTATORIA (insuficiencia ligamentaria masiva, desbalance irreparable de brechas o pérdida severa de stock óseo).",
                        ],
                        "figura": fig_svg("r3-art-atr-compleja", "Escalera de exposición extensible (rectus snip/TAT) y escalera de constricción protésica."),
                    },
                    {
                        "titulo": "Manejo de defectos óseos en ATR: clasificación AORI y reconstrucción",
                        "rotulos": [
                            "Defectos contenidos frente a no contenidos y clasificación AORI (Tipos 1, 2A, 2B y 3)",
                            "Opciones por profundidad: cemento (<5 mm), tornillos+cemento (5–10 mm) y aumentos metálicos (>10 mm)",
                            "Conos de metal trabecular, mangas metafisarias y uso obligatorio de vástagos de descarga",
                        ],
                        "puntos": [
                            "La pérdida ósea (típica en varos crónicos con erosión posteromedial tibial o en secuelas postraumáticas) se clasifica según el sistema AORI (Anderson Orthopaedic Research Institute): Tipo 1 (hueso metafisario intacto, pequeños defectos <5 mm); Tipo 2 (daño metafisario: 2A en un solo cóndilo/platillo, 2B en ambos cóndilos/platillos); y Tipo 3 (pérdida metafisaria masiva que compromete los orígenes de los ligamentos colaterales o el tendón rotuliano).",
                            "La estrategia reconstructiva sigue una regla práctica por tamaño y contención: defectos pequeños <5 mm se rellenan con cemento óseo o autoinjerto de los cortes; defectos de 5 a 10 mm se tratan con técnica de tornillos + cemento ('rebar') en pacientes mayores de baja demanda o con bloques/cuñas metálicas modulares atornilladas a la bandeja; y defectos >10 mm (AORI 2A/2B) requieren AUMENTOS METÁLICOS (bloques o cuñas de titanio/tantalio) o autoinjerto estructural fijado.",
                            "En defectos metafisarios severos (AORI 2B/3), el estándar moderno es lograr fijación biológica zonal (concepto de las 3 zonas de Morgan-Jones: epífisis, metáfisis y diáfisis) utilizando CONOS DE METAL TRABECULAR (tantalio/titanio poroso) o MANGAS METAFISARIAS junto con un VÁSTAGO INTRAMEDULAR que descargue el estrés de la interfaz dañada hacia la diáfisis.",
                        ],
                        "figura": fig_png("r3-art-nb3-atr", "Principios de soporte metafisario y alineación de la bandeja tibial ante defectos óseos mediales."),
                    },
                    {
                        "titulo": "Deformidades extraarticulares concomitantes",
                        "rotulos": [
                            "Cuándo corregir dentro de la articulación vs osteotomía extraarticular",
                            "Regla geométrica de Wolff/Wang: deformidad coronal <20° en fémur o <30° en tibia (alejadas de la rodilla)",
                            "Papel de la navegación/robótica cuando el canal intramedular está obstruido o deformado",
                        ],
                        "puntos": [
                            "En secuelas de fracturas mal consolidadas de fémur o tibia, la decisión crítica es saber si puedes corregir la deformidad mediante cortes intraarticulares durante la ATR o si necesitas una osteotomía correctora extraarticular (en uno o dos tiempos). Cuanto MÁS CERCA de la rodilla esté la deformidad, mayor impacto tiene sobre las inserciones ligamentosas al hacer cortes compensadores.",
                            "Como regla práctica validada: si la línea perpendicular al eje mecánico trazada en el fémur distal o tibia proximal NO violenta las inserciones de los ligamentos colaterales (generalmente deformidades coronales <20° en fémur o <20–30° en tibia ubicadas en el tercio medio/distal alejado de la articulación), suele bastar la corrección intraarticular con balance ligamentario. Si el corte requerido sacrificaría el origen del LCM o LCL, es obligatoria una osteotomía correctora extraarticular.",
                            "Cuando existe material previo retenido o deformidad diafisaria que impide introducir la guía intramedular femoral, la navegación computarizada, guías personalizadas (PSI) o robótica permiten hacer los cortes exactos sin violar el canal medular.",
                        ],
                        "figura": fig_svg("r3-art-atr-compleja", "Criterios de corrección intraarticular frente a osteotomía extraarticular en maluniones."),
                    },
                    {
                        "titulo": "Artroplastia unicompartimental de rodilla (UKA): indicaciones estrictas y límites",
                        "rotulos": [
                            "Criterios clásicos de Kozinn-Scott y criterios modernos ampliados (Oxford)",
                            "Prerrequisitos inviolables: LCA íntegro, deformidad corregible en estrés y compartimento contralateral sano",
                            "Ventajas (cinemática, menor morbilidad) frente a causas principales de revisión",
                        ],
                        "puntos": [
                            "La artroplastia UNICOMPARTIMENTAL DE RODILLA (UKA, ~90 % medial y ~10 % lateral) reemplaza exclusivamente el compartimento desgastado conservando ambos ligamentos cruzados (LCA y LCP) y el resto de la rodilla sana. Sus beneficios demostrados frente a la ATR son menor pérdida sanguínea, menor estancia hospitalaria, menor riesgo de infección y tromboembolismo, recuperación más rápida y una sensación propioceptiva de 'rodilla más natural'.",
                            "Sin embargo, su éxito exige respetar REQUISITOS INVIOLABLES: 1) artrosis sintomática con pérdida completa de espesor ('hueso con hueso') limitada a un solo compartimento (o osteonecrosis espontánea del cóndilo femoral medial); 2) LIGAMENTO CRUZADO ANTERIOR FUNCIONALMENTE ÍNTEGRO (una deficiencia de LCA provoca desgaste posterior rápido y aflojamiento tibial); 3) deformidad en varo/valgo pasivamente corregible en radiografías en estrés (usualmente <10–15°) y contractura en flexión <10–15°; y 4) cartílago preservado en el compartimento contralateral.",
                            "Son CONTRAINDICACIONES ABSOLUTAS para UKA la artritis inflamatoria (artritis reumatoide, psoriásica, condrocalcinosis inflamatoria activa), la deficiencia de LCA, la deformidad fija no corregible y la artrosis tricompartimental o patelofemoral lateral severa con surco óseo (nota: cambios leves asintomáticos en la faceta medial patelar ya no se consideran contraindicación en criterios modernos de Oxford). Las causas principales de revisión en UKA son el aflojamiento aséptico, la progresión de artrosis en el otro compartimento y la luxación del inserto móvil (en diseños mobile-bearing).",
                        ],
                        "figura": fig_svg("r3-art-atr-compleja", "Criterios de selección, contraindicaciones absolutas y perfil de supervivencia de la prótesis unicompartimental."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Protocolo operativo en deformidades complejas y UKA",
                    "columnas": ["Escenario", "Error más peligroso", "Técnica / Regla clave", "Implante / Nivel de constricción"],
                    "filas": [
                        ["Varo severo", "Cortar LCM superficial de golpe", "1) Osteofitos + LCM profundo; 2) semimembranoso; 3) pie-crusting / osteotomía reductora medial", "CR o PS (VVC si falla LCM)"],
                        ["Valgo severo", "Referenciar rotación en cóndilos posteriores (hipoplasia lateral)", "Usar Whiteside + TEA; pie-crusting BIT (ext) y poplíteo (flex); vigilar nervio peroneo", "PS o VVC (si Ranawat III / LCM laxo)"],
                        ["Defecto óseo AORI 2B/3", "Rellenar defecto >10 mm solo con cemento sin vástago", "Aumentos metálicos, conos de tantalio o mangas metafisarias + vástago intramedular", "Vástago + nivel de constricción acorde"],
                        ["Artroplastia unicompartimental (UKA)", "Indicarla con LCA roto o artritis reumatoide", "1 compartimento hueso-con-hueso, LCA intacto, deformidad corregible (<10–15°)", "UKA fija o móvil (contraindicada en AR)"],
                    ],
                },
                "banderas_rojas": [
                    "Referenciar la rotación femoral sobre los cóndilos posteriores en una rodilla en valgo: la hipoplasia del cóndilo lateral produce malrotación interna severa.",
                    "Corregir bruscamente un valgo >20° con contractura en flexión sin vigilar al nervio peroneo común al despertar: riesgo de pie caído permanente.",
                    "Indicar una prótesis unicompartimental en un paciente con deficiencia del LCA o artritis reumatoide: tasa muy alta de aflojamiento y progresión inflamatoria.",
                    "Intentar evertir a la fuerza una rótula en rodilla rígida sin realizar rectus snip: avulsión catastrófica del tendón rotuliano.",
                ],
                "perlas": [
                    "En la rodilla en varo, el 80 % del balance se logra simplemente retirando todos los osteofitos mediales y liberando el LCM profundo antes de tocar el superficial.",
                    "En la rodilla en valgo: banda iliotibial tensa la extensión; tendón poplíteo tensa la flexión; Whiteside y TEA protegen tu rotación femoral.",
                    "El rectus snip (corte oblicuo a 45° hacia superolateral en el tendón cuadricipital) da gran exposición en rodillas rígidas sin modificar el protocolo de rehabilitación.",
                    "Si aumentas el nivel de constricción protésica a VVC o bisagra, debes añadir vástagos intramedulares para repartir las cargas rotacionales y evitar aflojamiento precoz.",
                    "En la rodilla en valgo severo (>15°–20°), el nervio peroneo común corre riesgo de estiramiento agudo tras la corrección del eje mecánico; mantener la rodilla en flexión de 30°–40° las primeras 24–48 horas, aflojar el vendaje compresivo al menor signo de parestesia y evitar bloqueos ciáticos prolongados que enmascaren la dorsiflexión son medidas protectoras esenciales.",
                    "La clasificación AORI (Anderson Orthopaedic Research Institute) guía la reconstrucción de defectos óseos: tipo 1 (<5 mm contenido) se resuelve con cemento y tornillos o autoinjerto; tipo 2A/2B (pérdida metafisaria de uno o ambos cóndilos/mesetas) requiere cuñas metálicas o conos de metal trabecular + vástagos; tipo 3 (pérdida metafisaria masiva con compromiso ligamentario) exige conos/mangas metafisarios, aloinjerto estructural o megaprótesis.",
                    "En deformidades extraarticulares graves (consolidación viciosa femoral >20° o tibial >30° en plano coronal), intentar compensar toda la angulación con cortes intraarticulares compromete las inserciones del LCM o LCL; en esos casos está indicada una osteotomía correctora en uno o dos tiempos o implantes con mayor constricción.",
                    "Para la prótesis unicompartimental medial (UKR), la integridad del ligamento cruzado anterior, un varo pasivamente corregible en radiografías con estrés en valgo, la conservación del espesor del cartílago lateral y una contractura en flexión <10°–15° son requisitos indispensables para igualar o superar la supervivencia de una ATR.",
                    "Cuando la rodilla presenta rigidez severa con arco de movilidad <50°–60°, la secuencia progresiva de exposición segura (sinovectomía amplia y liberación de goteras -> rectus snip -> cuadriceplastia en V-Y de Coonse-Adams -> osteotomía de la tuberosidad tibial de 6–8 cm fijada con tornillos) protege el tendón rotuliano contra una avulsión catastrófica.",
                    "Los conos de tantalio o titanio poroso y las mangas metafisarias permiten lograr fijación zonal metafisaria biológica estable (zona 2 de Morgan-Jones) en huesos osteoporóticos o con defectos complejos, reduciendo el estrés en la interfaz epifisaria.",
                ],
            },
            "guion": {
                "entrada": "Cuando te toca una rodilla con veinticinco grados de valgo, un defecto tibial profundo o una anquilosis fibrosa, los trucos estándar ya no alcanzan. Hoy aprenderás la secuencia exacta de liberaciones en varo y valgo, cómo evitar dañar el nervio peroneo, cómo reconstruir defectos AORI y cuándo elegir una prótesis unicompartimental.",
                "puentes": [
                    "Empecemos por la deformidad más frecuente: la escalera paso a paso de liberaciones en la rodilla en varo severo.",
                    "Ahora pasemos a la rodilla en valgo, donde la hipoplasia del cóndilo lateral y el nervio peroneo exigen máxima cautela.",
                    "Veamos cómo exponer y balancear una rodilla rígida o con contractura en flexión usando el rectus snip y la escalera de constricción.",
                    "Revisemos la clasificación AORI de defectos óseos y cuándo pasar del cemento a los aumentos metálicos, conos y vástagos.",
                    "Analicemos brevemente las deformidades extraarticulares y cómo decidir entre corrección intraarticular u osteotomía.",
                    "Cerremos con las reglas estrictas de la prótesis unicompartimental para saber exactamente quién sí y quién jamás es candidato.",
                ],
                "cierre": "Recuerda siempre estas cuatro reglas en rodillas complejas: en varo empieza siempre por los osteofitos mediales; en valgo ignora los cóndilos posteriores y vigila el nervio peroneo al despertar; en defectos mayores de diez milímetros usa aumentos metálicos o conos con vástago; y jamás indiques una unicompartimental sin ligamento cruzado anterior intacto o en artritis inflamatoria.",
            },
            "guias": [
                {"nombre": "Ranawat CS · Total Knee Arthroplasty for Severe Valgus Deformity (PubMed)", "anio": 2005, "url": "https://pubmed.ncbi.nlm.nih.gov/16140800/"},
                {"nombre": "AORI Classification and Management of Bone Loss in TKA (PMC)", "anio": 2019, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6599397/"},
                {"nombre": "Unicompartmental Knee Arthroplasty Indications and Outcomes (PMC)", "anio": 2020, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7156580/"},
            ],
            "tarjetas": [
                card(1, "¿Cuál debe ser siempre el PRIMER paso para balancear una rodilla en varo antes de liberar el LCM superficial?", "Retirar todos los osteofitos femorales y tibiales mediales y liberar la cápsula anteromedial junto al LCM profundo."),
                card(2, "¿En qué consiste la osteotomía de reducción tibial medial ('reduction osteotomy') en varo severo?", "Lateralizar una talla la bandeja tibial y resecar el reborde óseo medial sobresaliente para relajar la manga medial sin cortar el LCM superficial."),
                card(3, "¿Por qué falla la referencia de los cóndilos posteriores para rotar el fémur en una rodilla en valgo severo?", "Porque el cóndilo femoral lateral suele estar hipoplásico; referenciarse en él produce malrotación interna severa (debe usarse Whiteside y TEA)."),
                card(4, "En el valgo severo, ¿qué estructura lateral tensa preferentemente la extensión y cuál tensa la flexión?", "La banda iliotibial y cápsula posterolateral tensan la extensión; el tendón poplíteo tensa principalmente la flexión."),
                card(5, "¿Qué maniobra inmediata realizas si una paciente operada de valgo severo despierta con pie caído (parálisis del nervio peroneo común)?", "Retirar vendajes compresivos y flexionar la rodilla 30–40° de inmediato para disminuir la tracción sobre el nervio peroneo común."),
                card(6, "¿Cuál es la técnica extensible preferida en primer lugar para proteger el tendón rotuliano en una rodilla rígida?", "El 'rectus snip' (corte oblicuo a 45° hacia superolateral en el tendón del cuádriceps), que no retrasa la rehabilitación."),
                card(7, "¿Qué exige biomecánicamente escalar a un inserto condilar constreñido (VVC) en varo-valgo?", "Añadir vástagos intramedulares (femoral y tibial) para dispersar las mayores fuerzas rotacionales y varo-valgo lejos de la interfaz ósea."),
                card(8, "¿Cómo clasifica AORI los defectos óseos en ATR (Tipos 1, 2A, 2B y 3)?", "Tipo 1: metáfisis intacta (<5 mm); Tipo 2A: daño metafisario de 1 cóndilo/platillo; Tipo 2B: ambos cóndilos/platillos; Tipo 3: pérdida metafisaria masiva."),
                card(9, "¿Cómo se reconstruyen típicamente los defectos óseos tibiales no contenidos mayores de 10 mm (AORI 2A/2B)?", "Con aumentos metálicos (cuñas o bloques), conos de metal trabecular o mangas metafisarias siempre combinados con un vástago intramedular."),
                card(10, "¿Cuál es la regla práctica para saber si una deformidad extraarticular puede corregirse de manera intraarticular durante la ATR?", "Si el corte perpendicular al eje mecánico no lesiona el origen de los ligamentos colaterales (usualmente <20° coronal femoral o <20–30° tibial alejada de la rodilla)."),
                card(11, "¿Qué ligamento debe estar obligatoriamente intacto para indicar una prótesis unicompartimental de rodilla (UKA)?", "El ligamento cruzado anterior (LCA); su deficiencia causa desgaste posterior rápido y aflojamiento tibial."),
                card(12, "¿Por qué la artritis reumatoide es una contraindicación absoluta para una artroplastia unicompartimental (UKA)?", "Porque es una enfermedad panarticular inflamatoria que destruirá inevitablemente los compartimentos no reemplazados."),
            ],
            "preguntas": [
                preg(1, "Al operar una rodilla con valgo fijo de 20° (Ranawat II), ¿qué referencias anatómicas garantizan evitar una malrotación interna del componente femoral?", [
                    ("La línea anteroposterior de Whiteside y el eje transepicondíleo (TEA)", True, "Debido a la hipoplasia del cóndilo lateral posterior en el valgo, Whiteside y TEA son mucho más confiables que la línea bicondílea posterior."),
                    ("Usar exclusivamente 3° desde la línea bicondílea posterior sin otra referencia", False, "La hipoplasia del cóndilo lateral hace que 3° desde posterior resulten en malrotación interna severa."),
                    ("Rotar internamente el fémur 5° para centrar la rótula", False, "La rotación interna empeora drásticamente la subluxación patelar lateral."),
                    ("Alinear el fémur con el borde lateral de la tuberosidad tibial", False, "El borde lateral de la TAT también induce malrotación incorrecta."),
                ]),
                preg(2, "Durante una ATR en rodilla con valgo severo, la brecha de flexión está equilibrada pero el compartimento lateral permanece muy tenso únicamente en extensión. ¿Qué estructura es el objetivo primario de liberación controlada ('pie-crusting')?", [
                    ("La banda iliotibial (BIT) y la cápsula posterolateral", True, "La banda iliotibial actúa en extensión completa y su pie-crusting abre selectivamente el lado lateral en extensión sin desestabilizar la flexión."),
                    ("El tendón poplíteo aislado", False, "El poplíteo actúa principalmente estabilizando la flexión."),
                    ("El ligamento colateral medial (LCM)", False, "El LCM está del lado convexo (laxo/estirado) en el valgo; jamás debe liberarse."),
                    ("El tendón rotuliano", False, "No interviene en el balance mediolateral de extensión."),
                ]),
                preg(3, "En una rodilla con varo severo de 18°, ya retiraste todos los osteofitos mediales y liberaste el LCM profundo y el semimembranoso, pero aún falta balancear 2–3 mm del lado medial. ¿Qué técnica permite equilibrar la brecha sin cortar transversalmente el LCM superficial?", [
                    ("Osteotomía de reducción tibial medial ('reduction osteotomy') o pie-crusting controlado", True, "Lateralizar la bandeja y resecar el exceso óseo medial relaja eficazmente el LCM manteniendo intacta su continuidad y fuerza."),
                    ("Sección completa transversal del LCM superficial con bisturí", False, "Provoca inestabilidad medial severa que obliga a implantar prótesis constreñida o bisagra."),
                    ("Liberación de la banda iliotibial lateral", False, "En una rodilla en varo el lado lateral ya está laxo; liberarlo empeora el varo."),
                    ("Resecar 8 mm adicionales de fémur distal", False, "Solo abriría la extensión globalmente sin corregir la asimetría mediolateral."),
                ]),
                preg(4, "Un varón de 64 años con gonartrosis medial severa aislada tiene artrosis 'hueso con hueso' medial en radiografías con carga, compartimento lateral sano, varo pasivamente corregible de 7°, arco 0–125° y RM previa con rotura crónica completa del LCA e inestabilidad anteroposterior. ¿Cuál es el implante indicado?", [
                    ("Artroplastia total de rodilla (ATR), ya que la deficiencia del LCA contraindica la unicompartimental", True, "La ausencia de LCA provoca sobrecarga posterior del inserto y fracaso precoz de la UKA."),
                    ("Prótesis unicompartimental medial móvil (Oxford) aislada", False, "Requiere un LCA funcionalmente íntegro para controlar la cinemática femorotibial."),
                    ("Artrodesis de rodilla primaria", False, "Totalmente desproporcionada en una gonartrosis primaria estándar."),
                    ("Infiltración única de ácido hialurónico como solución definitiva", False, "No corrige la artrosis avanzada 'hueso con hueso' refractaria."),
                ]),
                preg(5, "Al fresar y cortar la tibia en un varo crónico severo encuentras un defecto óseo no contenido posteromedial de 14 mm de profundidad que afecta un platillo (AORI tipo 2A). ¿Cuál es el método reconstructivo más sólido?", [
                    ("Aumento metálico (cuña o bloque modular) acoplado a la bandeja tibial con un vástago intramedular", True, "Defectos no contenidos >10 mm superan el límite seguro del cemento aislado; los aumentos metálicos con vástago descargan eficazmente el platillo."),
                    ("Rellenar los 14 mm exclusivamente con cemento óseo sin vástago", False, "El cemento en bloque grueso (>5–10 mm) sufre fractura por fatiga, contracción térmica y aflojamiento precoz."),
                    ("Bajar el corte tibial horizontal 14 mm en toda la tibia para eliminar el defecto", False, "Sacrificaría la inserción de la pata de ganso/LCM, dejaría hueso diafisario débil y exigiría un inserto altísimo."),
                    ("Dejar el defecto vacío sin soporte bajo la bandeja tibial", False, "Conduce a colapso en varo inmediato de la bandeja."),
                ]),
                preg(6, "¿Cuál es la principal ventaja del 'rectus snip' sobre la plastia en V-Y del cuádriceps para exponer una rodilla muy rígida?", [
                    ("Amplía eficazmente la exposición sin comprometer la irrigación patelar ni exigir retrasar la flexión posoperatoria", True, "El rectus snip se repara fácilmente y permite rehabilitación estándar inmediata, a diferencia del V-Y que frecuentemente deja rezago extensor."),
                    ("No requiere sutura al finalizar la cirugía", False, "Debe cerrarse anatómicamente junto con la artrotomía."),
                    ("Corrige automáticamente una malrotación tibial", False, "Es un gesto de exposición del aparato extensor, no de rotación tibial."),
                    ("Sustituye la necesidad de retirar osteofitos", False, "Los osteofitos deben retirarse igualmente."),
                ]),
                preg(7, "Si tras corregir una deformidad en valgo Ranawat III (con insuficiencia completa del LCM medial) decides implantar una prótesis condilar constreñida en varo-valgo (VVC), ¿qué elemento adicional es biomecánicamente indispensable?", [
                    ("Vástagos intramedulares (femoral y tibial) para absorber el mayor estrés transmitido a las interfaces", True, "Un poste constreñido transfiere las cargas varo-valgo directamente a la fijación hueso-cemento; sin vástagos, el componente se afloja tempranamente."),
                    ("Eliminar el botón rotuliano obligatoriamente", False, "No está contraindicado resuperficializar la rótula con un implante VVC."),
                    ("Preservar el ligamento cruzado posterior", False, "El diseño VVC sustituye ambos cruzados con un poste central grueso."),
                    ("Usar cemento de baja viscosidad sin lavado pulsátil", False, "La técnica de cementación debe ser aún más meticulosa."),
                ]),
                preg(8, "En una paciente con artritis reumatoide controlada con metotrexato que tiene dolor predominante en el compartimento medial de la rodilla, ¿por qué se indica ATR y NO artroplastia unicompartimental?", [
                    ("Porque la artritis reumatoide es una sinovitis inflamatoria panarticular que deteriorará el compartimento lateral y patelofemoral", True, "Las artritis inflamatorias son contraindicación absoluta clásica para UKA."),
                    ("Porque el metotrexato impide la osteointegración de la UKA exclusivamente", False, "El motivo es la naturaleza panarticular de la enfermedad inflamatoria."),
                    ("Porque en la AR nunca está íntegro el hueso tibial", False, "El problema principal es la afectación inflamatoria de toda la articulación."),
                    ("Porque la UKA solo existe para hombres", False, "La UKA se realiza por igual en mujeres y hombres cuando cumplen indicaciones."),
                ]),
            ],
            "caso": {
                "titulo": "Valgo severo de 22° en el quirófano",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Programas una ATR primaria en una mujer de 71 años con valgo fijo de 22° y contractura en flexión de 10°. Al preparar los cortes rotacionales del fémur, notas un cóndilo femoral lateral claramente aplanado e hipoplásico. ¿Qué referencia usas para definir la rotación externa del componente femoral?",
                        "opciones": [
                            {"t": "Alinear perpendicular a la línea de Whiteside y paralelo al eje transepicondíleo (TEA)", "ok": True, "ir": "n2", "fb": "Correcto: en el valgo, el cóndilo lateral hipoplásico invalida la referencia posterior; Whiteside y TEA aseguran una rotación externa real y tracking patelar centrado."},
                            {"t": "Colocar la guía de referencia posterior estándar a 3° sin revisar Whiteside ni TEA", "ok": False, "ir": "n1", "fb": "Error clásico del valgo: produce malrotación interna severa y subluxación rotuliana lateral."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras el pie-crusting controlado de la banda iliotibial y la implantación de una prótesis PS estable, la paciente despierta en recuperación sin poder extender el hallux ni dorsiflexionar el tobillo (fuerza 0/5). ¿Cuál es tu acción inmediata?",
                        "opciones": [
                            {"t": "Retirar el vendaje compresivo de la rodilla/pierna y colocar la rodilla en flexión de 30–40° para relajar el nervio peroneo común, vigilando estrechamente", "ok": True, "ir": "fin_ok", "fb": "Exacto: la descompresión postural y mecánica inmediata maximiza la recuperación de la neuropraxia por estiramiento del nervio peroneo."},
                            {"t": "Colocar un inmovilizador en extensión completa a 0° para que no vuelva la contractura", "ok": False, "ir": "fin_mal", "fb": "Mantener la rodilla a 0° perpetúa el estiramiento isquémico del nervio peroneo común."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Con el retiro del vendaje y la flexión suave de 35°, la sensibilidad mejora a las 24 horas y la dorsiflexión recupera 4+/5 en 3 meses con prótesis estable y alineada."},
                    "fin_mal": {"fin": True, "texto": "Omitir las referencias rotacionales del valgo o ignorar el manejo inmediato de la parálisis peronea deja secuelas funcionales prevenibles."},
                },
            },
        },
        # =====================================================================
        # TEMA 5: Complicaciones de artroplastia primaria
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r3-art-complicaciones",
            "titulo": "Complicaciones de artroplastia primaria",
            "anio": "R3",
            "bloque": 2,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Infección periprotésica (MSIS/ICM), DAIR vs dos tiempos, fracturas Vancouver y aflojamiento aséptico",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 74 años con ATC no cementada de hace 6 años cae y sufre una fractura diafisaria alrededor de la punta del vástago femoral; en la radiografía el vástago se observa claramente hundido 12 mm con halos periprotésicos pero el hueso cortical conserva buen grosor (Vancouver B2): ¿por qué falla si intentas fijarla solo con placa y cerclajes?",
            "repasoClase": [1, 3, 5, 6, 8],
            "resumen": {
                "intro": "Con millones de prótesis implantadas y pacientes cada vez más longevos, diagnosticar y tratar correctamente las complicaciones mayores de la artroplastia primaria —infección periprotésica (IPP), fracturas periprotésicas y aflojamiento aséptico— es una competencia troncal del residente de tercer año. Un algoritmo diagnóstico disciplinado (criterios MSIS/ICM 2018 antes de dar antibióticos y diferenciación exacta entre Vancouver B1 y B2) evita reoperaciones en cascada y salva la extremidad.",
                "secciones": [
                    {
                        "titulo": "Infección periprotésica (IPP): biofilm y criterios diagnósticos MSIS / ICM 2018",
                        "rotulos": [
                            "Fisiopatología del biofilm (glicocálix) y por qué fracasan los antibióticos solos",
                            "Criterios mayores (1 basta) y puntaje de criterios menores (MSIS / ICM 2018)",
                            "Regla de oro diagnóstica: SIEMPRE aspirar antes de administrar antibióticos empíricos",
                        ],
                        "puntos": [
                            "La INFECCIÓN PERIPROTÉSICA (IPP, incidencia ~1–2 % en primarias) es la complicación más temida de la artroplastia. Las bacterias (Staphylococcus aureus, Staphylococcus epidermidis coagulasa negativo —los más frecuentes—, estreptococos, gramnegativos y Cutibacterium acnes en hombro) se adhieren al metal/polietileno y en pocas semanas producen un BIOFILM (matriz de polisacáridos) que vuelve a los microorganismos hasta 1,000 veces más resistentes a los antibióticos y al sistema inmune. Por eso, una IPP crónica con biofilm maduro JAMÁS se cura con antibióticos orales solos.",
                            "El estándar diagnóstico vigente son los CRITERIOS MSIS / ICM 2018. Existen DOS CRITERIOS MAYORES (basta UNO solo para confirmar IPP): 1) fístula cutánea comunicada con la articulación o prótesis expuesta; o 2) dos cultivos separados positivos para el mismo microorganismo. Si no hay criterio mayor, se suman los CRITERIOS MENORES (puntaje >=6 = infectado; 2–5 = no concluyente; <2 = no infectado): PCR sérica >10 mg/L o D-dímero >860 ng/mL (2 pts), VSG >30 mm/h (1 pt), conteo leucocitario sinovial elevado (>3,000 cél/uL en crónica o >10,000 en aguda) o esterasa leucocitaria ++ (3 pts), alfa-defensina sinovial positiva (3 pts), PMN sinoviales elevados (>80 % crónica o >90 % aguda, 2 pts) y PCR sinovial elevada (1 pt).",
                            "Regla de oro absoluta en toda prótesis dolorosa o drenando: JAMÁS inicies antibióticos empíricos antes de tomar laboratorios (PCR/VSG) y realizar artrocentesis estéril (salvo sepsis fulminante inestable), porque los antibióticos previos negativizan los cultivos en >40 % de los casos y ocultan el germen clave para elegir el tratamiento.",
                        ],
                        "figura": fig_svg("r3-art-complicaciones-svg", "Algoritmo MSIS/ICM 2018 para IPP, manejo DAIR vs dos tiempos, clasificación Vancouver y osteólisis."),
                    },
                    {
                        "titulo": "Tratamiento quirúrgico de la IPP: DAIR, recambio en 2 tiempos y 1 tiempo",
                        "rotulos": [
                            "DAIR (desbridamiento, antibióticos y retención con cambio de partes móviles): ventana aguda",
                            "Recambio en 2 tiempos (estándar de oro en IPP crónica): espaciador con antibiótico + 6 sem IV",
                            "Recambio en 1 tiempo en casos seleccionados y terapia supresora en pacientes inoperables",
                        ],
                        "puntos": [
                            "La elección del procedimiento quirúrgico depende de la madurez del biofilm (tiempo de síntomas) y la estabilidad del implante. El protocolo DAIR (Desbridamiento radical, Antibióticos y Retención del implante) está indicado únicamente en infecciones AGUDAS (<3–4 semanas desde la cirugía primaria o <3 semanas desde el inicio de síntomas en una siembra hematógena aguda), con implantes bien fijos, buenas partes blandas sin fístula y germen susceptible. Un paso obligatorio de DAIR es SIEMPRE cambiar los componentes modulares (inserto de polietileno y cabeza femoral) para limpiar la interfaz y administrar antibióticos dirigidos (incluyendo rifampicina en estafilococos sensibles por su penetración al biofilm).",
                            "En toda IPP CRÓNICA (>4 semanas, fístula o implante flojo), el estándar mundial es el RECAMBIO EN DOS TIEMPOS: 1.º tiempo: explantación completa de todos los implantes y TODO el cemento óseo, desbridamiento radical de tejidos necróticos, toma de 5 muestras profundas de tejido para cultivo (en recipientes separados con instrumental limpio) e implantación de un espaciador articulado o estático de cemento cargado con antibióticos termoestables (vancomicina + tobramicina/gentamicina); seguido de 6 semanas de antibióticos dirigidos, descanso/verificación de descenso de PCR/VSG (y reaspiración si duda) antes del 2.º tiempo de reimplantación definitiva.",
                            "El RECAMBIO EN UN TIEMPO (explantación, desbridamiento agresivo, cambio completo de campos/instrumental y prótesis definitiva nueva en el mismo acto) logra tasas de erradicación similares (~85–90 %) en centros con protocolo estricto SIEMPRE que el germen esté identificado preoperatoriamente, sea altamente sensible a antibióticos, no haya fístula ni sepsis sistémica y exista buen stock óseo y partes blandas.",
                        ],
                        "figura": fig_svg("r3-art-complicaciones-svg", "Árbol terapéutico en infección periprotésica: selección precisa entre DAIR, 1 tiempo y 2 tiempos."),
                    },
                    {
                        "titulo": "Fracturas periprotésicas de cadera: clasificación de Vancouver",
                        "rotulos": [
                            "Tipos A (trocánteres AG/AL), B (alrededor del vástago: B1, B2 y B3) y C (distal a la punta)",
                            "La distinción vital entre Vancouver B1 (vástago fijo) y B2 (vástago flojo)",
                            "Vancouver B3 (vástago flojo + mala calidad ósea): vástagos cónicos estriados y APC",
                        ],
                        "puntos": [
                            "La clasificación de VANCOUVER (actualizada al Sistema Unificado UCS para todas las articulaciones) dicta el tratamiento de las fracturas periprotésicas femorales de ATC según tres variables: localización, estabilidad del vástago y calidad del stock óseo. El Tipo A afecta los trocánteres (AG mayor, AL menor): suele ser no quirúrgico si el desplazamiento es <2 cm y estable (salvo avulsión de calcar que desestabiliza un vástago no cementado -> tratar como B2). El Tipo C ocurre claramente distal a la punta del vástago y se trata mediante reducción abierta y placa bloqueada lateral sin revisar el implante.",
                            "El corazón del examen y de la guardia es el TIPO B (alrededor del vástago o justo en su punta, ~75–80 % del total): B1 = vástago BIEN FIJO con buen hueso -> reducción abierta y fijación interna con placa bloqueada periprotésica + cables/cerclajes proximales y tornillos bicorticales distales (a veces puntal de aloinjerto cortical anterior). B2 = vástago FLOJO con buen stock óseo -> REVISIÓN OBLIGATORIA retirando el vástago flojo e implantando un vástago largo de revisión (cónico estriado no cementado o cementado largo) que puentee el trazo de fractura al menos 2 diámetros corticales (o >=4–6 cm) hacia distal, complementado con cerclajes.",
                            "En el Tipo B3 (vástago flojo + PÉRDIDA ÓSEA SEVERA o conminución osteoporótica extrema) se requieren reconstrucciones mayores: vástagos modulares cónicos estriados de fijación distal, compuesto aloinjerto-prótesis (APC) o reemplazo femoral proximal (megaprótesis tumoral) en ancianos muy frágiles. Regla de oro: si tienes duda en la radiografía sobre si una fractura tipo B es B1 o B2, prueba la estabilidad del vástago intraoperatoriamente (luxando la cadera si es necesario): tratar un B2 como B1 fracasa en más de la mitad de los pacientes.",
                        ],
                        "figura": fig_png("r3-art-nb3-vancouver", "Fractura periprotésica femoral alrededor del vástago (Vancouver B1 vs B2) tratada con placa/cerclajes frente a vástago largo de revisión."),
                        "ejercicio": {
                            "pregunta": "Una radiografía muestra una fractura espiroidea en la punta de un vástago cementado con fractura evidente del manto de cemento y hundimiento de 8 mm del vástago, conservando corticales adecuadas. ¿Cómo la clasificas en Vancouver y cuál es el error más grave que debes evitar?",
                            "respuesta": "Es una fractura Vancouver B2 (vástago flojo con buen stock óseo). El error más grave es intentar fijarla solo con placa y cerclajes sin revisar el vástago; requiere revisión a un vástago largo que puentee la fractura al menos dos diámetros corticales.",
                        },
                    },
                    {
                        "titulo": "Fracturas periprotésicas de rodilla: clasificación de Lewis-Rorabeck y Felix",
                        "rotulos": [
                            "Fracturas supracondíleas femorales (Lewis-Rorabeck I, II y III): clavo retrógrado vs placa bloqueada",
                            "Fracturas periprotésicas de tibia (Felix I–IV) y rótula (Ortiguera-Berry)",
                            "Cuándo revisar el componente en rodilla (aflojamiento o hueso distal insuficiente)",
                        ],
                        "puntos": [
                            "En la rodilla, la fractura periprotésica más frecuente es la supracondílea de fémur distal (Lewis-Rorabeck): Tipo I (no desplazada, prótesis fija -> manejo conservador muy selectivo o fijación percutánea), Tipo II (desplazada, prótesis fija -> osteosíntesis con placa bloqueada lateral distal de fémur o clavo intramedular retrógrado, verificando primero que el diseño de la caja femoral abierta de la prótesis admita el diámetro del clavo y que no haya un vástago de cadera arriba que genere un 'elevador de estrés' interprotésico), y Tipo III (prótesis FLOJA -> revisión con componente femoral con vástago largo o reemplazo femoral distal).",
                            "En las fracturas periprotésicas de rótula (Ortiguera-Berry), la regla es proteger el APARATO EXTENSOR: si el aparato extensor está íntegro y el botón patelar bien fijo (Tipo I), el tratamiento es conservador con inmovilizador en extensión; si el aparato extensor está roto (Tipo II), requiere reparación quirúrgica; si el botón está flojo (Tipo III), requiere revisión/retiro del botón según el hueso remanente.",
                            "En la tibia (clasificación de Felix), toda fractura desplazada que afloja la bandeja tibial (subtipo B) exige revisión con bandeja con vástago intramedular y aumentos/conos para restaurar la estabilidad axial.",
                        ],
                        "figura": fig_png("r3-art-nb3-vancouver", "Principios de fijación periprotésica estable frente a revisión de componentes flojos."),
                    },
                    {
                        "titulo": "Aflojamiento aséptico, osteólisis mediada por partículas y trunnionosis",
                        "rotulos": [
                            "Cascada biológica de la osteólisis: partículas <1 micra -> macrófagos -> RANKL -> osteoclastos",
                            "Diagnóstico radiográfico: líneas radiolúcidas progresivas (>2 mm) en zonas de Gruen y DeLee-Charnley",
                            "Corrosión mecánicamente asistida del cono ('trunnionosis') y cómo diferenciarla de IPP",
                        ],
                        "puntos": [
                            "El AFLOJAMIENTO ASÉPTICO con osteólisis fue históricamente la causa número uno de revisión tardía en ATC y sigue siendo una de las principales en ATR. Su mecanismo celular es una reacción inflamatoria a cuerpo extraño: el desgaste del polietileno genera millones de partículas submicrométricas (<1 micra) que son fagocitadas por macrófagos periprotésicos; al no poder digerirlas, liberan TNF-alfa, IL-1beta, IL-6 y PGE2, lo que dispara la expresión de RANKL, activa masivamente a los osteoclastos y reabsorbe el hueso alrededor del implante.",
                            "Radiográficamente se evalúa en la cadera mediante las 3 zonas acetabulares de DELEE-CHARNLEY y las 7 zonas femorales de GRUEN (14 con la lateral): busca líneas radiolúcidas progresivas mayores de 2 mm, migración o cambio de inclinación de la copa, subsidencia del vástago >3–5 mm o fractura del manto de cemento. Clínicamente produce el clásico 'dolor de arranque' ('start-up pain') en el muslo o ingle al ponerse de pie que cede parcialmente al caminar.",
                            "Antes de etiquetar cualquier aflojamiento como 'aséptico', la regla de oro es SIEMPRE descartar infección periprotésica de bajo grado con PCR y VSG (y punción articular si están elevadas). Además, ante dolor inguinal inexplicado con niveles altos de cobalto (especialmente relación Co/Cr >5:1) y líquido turbio en una ATC con cabeza metálica CoCr grande sobre vástago de titanio, sospecha TRUNNIONOSIS (corrosión en la unión cono-cabeza) y solicita RM con protocolo MARS de supresión de artefacto metálico.",
                        ],
                        "figura": fig_svg("r3-art-complicaciones-svg", "Cascada celular de osteólisis por partículas, zonas de Gruen/DeLee-Charnley y vigilancia de trunnionosis."),
                    },
                    {
                        "titulo": "Complicaciones vasculares, rigidez y estudio sistemático de la prótesis dolorosa",
                        "rotulos": [
                            "Estudio ordenado en 5 pasos ante toda ATC o ATR dolorosa",
                            "Diagnóstico diferencial extrínseco: columna lumbar, patología vascular y tendinitis del psoas",
                            "Pinzamiento del iliopsoas por copa acetabular prominente anteriormente",
                        ],
                        "puntos": [
                            "Ante un paciente con una prótesis dolorosa aplica un algoritmo fijo de 5 pasos: 1) historia del dolor (¿dolió desde el día 1 = infección/malposición/extrínseco, o tras años sin dolor = desgaste/aflojamiento/fractura por estrés?); 2) descartar SIEMPRE infección (PCR/VSG -> artrocentesis); 3) evaluar radiografías seriadas y TC rotacional (en ATR); 4) buscar causas locales específicas (bursitis, pinzamiento del tendón del iliopsoas por borde anterior de copa prominente en ATC —dolor al subir escaleras o entrar al coche—); y 5) descartar causas extrínsecas (radiculopatía lumbar, claudicación vascular, hernia inguinal).",
                            "El pinzamiento del tendón del iliopsoas se confirma mediante infiltración ecoguiada diagnóstica en la vaina del psoas: si la copa sobresale <8 mm suele responder a tenotomía artroscópica del psoas; si sobresale >8–12 mm requiere revisión y reorientación acetabular.",
                            "Nunca indiques una cirugía de revisión 'exploratoria' en una prótesis dolorosa sin diagnóstico etiológico claro: las revisiones por dolor inexplicado tienen tasas de fracaso superiores al 70 %.",
                        ],
                        "figura": fig_svg("r3-art-complicaciones-svg", "Algoritmo diagnóstico en cinco pasos para evaluar sistemáticamente una artroplastia dolorosa."),
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de decisión en complicaciones mayores de artroplastia",
                    "columnas": ["Complicación", "Criterio / Clasificación clave", "Conducta de primera línea", "Trampa a evitar"],
                    "filas": [
                        ["IPP Aguda (<3–4 sem)", "Implante fijo, sin fístula (MSIS >=6 o criterio mayor)", "DAIR + cambio OBLIGATORIO de partes móviles + ATB dirigido", "Dar antibióticos antes de aspirar o no cambiar el polietileno"],
                        ["IPP Crónica (>4 sem)", "Biofilm maduro, fístula o componente flojo", "Recambio en 2 tiempos (espaciador ATB + 6 sem IV) o 1 tiempo selectivo", "Intentar DAIR o supresión oral en paciente operable"],
                        ["Vancouver B1 vs B2", "B1: vástago fijo; B2: vástago flojo (buen hueso)", "B1: placa bloqueada + cerclajes; B2: vástago largo de revisión (>2 diámetros)", "Tratar una B2 como B1 con placa aislada (>50 % fallo)"],
                        ["Aflojamiento aséptico", "Líneas >2 mm progresivas (Gruen / DeLee-Charnley), 'start-up pain'", "Descartar IPP primero (PCR/VSG); luego revisión de componente flojo", "Asumir aflojamiento aséptico sin pedir PCR/VSG"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir antibióticos empíricos orales ante una prótesis con eritema o drenaje antes de realizar aspiración articular: negativiza los cultivos y oculta el microorganismo.",
                    "Fijar una fractura Vancouver B2 (vástago femoral flojo) únicamente con placa y cerclajes sin revisar el vástago: fracaso mecánico en más del 50 % de los casos.",
                    "Ejecutar un protocolo DAIR sin intercambiar los componentes modulares (polietileno/cabeza) o aplicarlo en una infección crónica con fístula.",
                    "Indicar una cirugía de revisión 'exploratoria' por una prótesis dolorosa sin causa diagnóstica demostrada.",
                ],
                "perlas": [
                    "Un solo criterio mayor de MSIS (fístula comunicante o 2 cultivos iguales) confirma infección periprotésica sin necesitar más puntaje.",
                    "Umbrales sinoviales de IPP crónica (MSIS 2018): >3,000 leucocitos/uL y >80 % PMN; en aguda (<6 sem): >10,000 leucocitos/uL y >90 % PMN.",
                    "Partículas de desgaste <1 micra -> fagocitosis por macrófagos -> TNF-alfa / IL-1 / RANKL -> activación osteoclástica -> osteólisis aséptica.",
                    "Dolor inguinal al flexionar activamente la cadera contra resistencia (subir al coche o escaleras) tras ATC orienta a pinzamiento del tendón del iliopsoas.",
                    "En la sospecha de infección periprotésica crónica, nunca se deben iniciar antibióticos empíricos antes de obtener el aspirado articular; idealmente se requieren al menos 14 días libres de antimicrobianos para maximizar la sensibilidad del cultivo, el conteo celular y biomarcadores como la alfa-defensina sinovial.",
                    "Para que un procedimiento DAIR (desbridamiento, antibióticos y retención del implante) alcance tasas de éxito superiores al 70–80 %, deben concurrir tres condiciones: síntomas agudos (<3–4 semanas desde la cirugía o <3 semanas en infección hematógena aguda), implante bien fijo sin fístula ni necrosis cutánea y recambio obligatorio de todos los componentes modulares (polietileno y cabeza femoral).",
                    "El protocolo de recambio en dos tiempos con espaciador articulado cargado con antibióticos termoestables (vancomicina + tobramicina o gentamicina en dosis terapéuticas locales, 2–4 g por cada bolsa de 40 g de cemento) preserva la longitud de la extremidad y la función muscular durante las 6 semanas de terapia antimicrobiana dirigida antes del reimplante.",
                    "En fracturas periprotésicas de cadera tipo Vancouver B2 (vástago aflojado con buen capital óseo), la reducción abierta con placa sola fracasa sistemáticamente; el tratamiento estándar exige revisión a un vástago femoral largo cónico estriado de fijación diafisaria distal (puenteando el foco al menos 2 diámetros corticales) suplementado con cerclajes.",
                    "En fracturas periprotésicas supracondíleas de rodilla tipo Rorabeck II (desplazada con prótesis bien fija), la elección entre placa bloqueada lateral distal y clavo retrógrado femoral depende del diseño de la caja intercondílea ('open box' vs 'closed box') y de la presencia de un vástago femoral proximal que crearía un concentrador de estrés ('stress riser').",
                    "Las radiografías seriadas con líneas radiolúcidas progresivas mayores de 2 mm en las zonas de Gruen (fémur), DeLee-Charnley (acetábulo) o de la Knee Society (rodilla), acompañadas de migración del implante o dolor de arranque ('start-up pain'), orientan a aflojamiento mecánico aséptico una vez descartada infección.",
                ],
            },
            "guion": {
                "entrada": "Cualquier residente puede seguir una técnica primaria rutinaria, pero el criterio real de especialista se demuestra al enfrentar las tres grandes complicaciones de las prótesis: infección periprotésica, fracturas alrededor del implante y aflojamiento aséptico. Hoy vamos a blindar tu algoritmo clínico.",
                "puentes": [
                    "Comencemos por la infección periprotésica: cómo el biofilm protege a la bacteria y cómo aplicar el puntaje MSIS 2018 sin caer en el error de los antibióticos empíricos.",
                    "Ahora definamos con precisión cuándo hacer un DAIR, cuándo el recambio en dos tiempos y cuándo cabe el recambio en un tiempo.",
                    "Pasemos a las fracturas periprotésicas de cadera y a la distinción más importante de Vancouver: B1 frente a B2.",
                    "Revisemos las fracturas alrededor de la prótesis de rodilla en fémur distal, tibia y rótula.",
                    "Expliquemos la biología del aflojamiento aséptico, las zonas de Gruen y la trunnionosis en el cono cabeza-cuello.",
                    "Cerremos con el algoritmo de cinco pasos para investigar cualquier prótesis dolorosa sin operar nunca a ciegas.",
                ],
                "cierre": "Graba estas cuatro reglas definitivas: jamás des antibióticos antes de aspirar una prótesis sospechosa; en un DAIR cambia siempre el polietileno y la cabeza; en Vancouver B2 revisa el vástago puenteando dos diámetros corticales en lugar de poner solo una placa; y ante todo aflojamiento aparente descarta primero infección oculta.",
            },
            "guias": [
                {"nombre": "2018 Definition of Periprosthetic Hip and Knee Infection (MSIS / ICM, PubMed)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29709292/"},
                {"nombre": "Unified Classification System (UCS) and Vancouver Periprosthetic Fractures (PubMed)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24891569/"},
                {"nombre": "AAOS Clinical Practice Guideline: Diagnosis and Prevention of Periprosthetic Joint Infections", "anio": 2019, "url": "https://www.aaos.org/quality/quality-programs/quality-toolkits/periprosthetic-joint-infection/"},
            ],
            "tarjetas": [
                card(1, "¿Cuáles son los dos criterios MAYORES de infección periprotésica (MSIS / ICM 2018) donde basta UNO para confirmar el diagnóstico?", "1) Presencia de fístula comunicante con la articulación/prótesis expuesta; o 2) dos cultivos separados positivos para el mismo microorganismo."),
                card(2, "¿Cuáles son los umbrales de conteo leucocitario y % PMN en líquido sinovial para IPP CRÓNICA (MSIS 2018)?", ">3,000 leucocitos/uL y >80 % de polimorfonucleares (en IPP aguda <6 sem: >10,000 cél/uL y >90 % PMN)."),
                card(3, "¿Qué puntaje total en los criterios menores de MSIS / ICM 2018 confirma una infección periprotésica?", "Puntaje >=6 confirma infección (2–5 es no concluyente y <2 descarta infección)."),
                card(4, "¿Qué paso técnico es obligatorio dentro de todo procedimiento DAIR por infección periprotésica aguda?", "Intercambiar siempre los componentes modulares (inserto de polietileno y cabeza femoral) además del desbridamiento radical."),
                card(5, "¿Por qué se añade rifampicina al esquema antibiótico dirigido de un DAIR por estafilococo sensible?", "Porque penetra eficazmente el biofilm bacteriano adherido al implante (nunca usarla en monoterapia por rápida resistencia)."),
                card(6, "¿Cuál es la diferencia fundamental entre una fractura periprotésica Vancouver B1 y una B2?", "En B1 el vástago femoral está bien fijo (se fija con placa y cerclajes); en B2 el vástago está FLOJO (requiere revisión a vástago largo que puentee la fractura)."),
                card(7, "¿Qué distancia distal más allá del trazo de fractura debe puentear un vástago de revisión en Vancouver B2?", "Al menos 2 diámetros corticales femorales (aproximadamente 4 a 6 cm de anclaje diafisario íntegro distal)."),
                card(8, "¿Qué caracteriza a una fractura Vancouver B3 y cómo suele reconstruirse?", "Vástago flojo + pérdida severa de stock óseo proximal; requiere vástago modular cónico estriado, compuesto aloinjerto-prótesis (APC) o megaprótesis femoral proximal."),
                card(9, "¿Qué mediadores celulares desencadenan la osteólisis aséptica alrededor de una prótesis con desgaste de polietileno?", "Partículas <1 micra fagocitadas por macrófagos -> liberación de TNF-alfa, IL-1beta, IL-6 y RANKL -> activación osteoclástica."),
                card(10, "¿Qué sospechas ante dolor inguinal en una ATC con cabeza metálica CoCr grande y elevación desproporcionada de cobalto sérico (Co/Cr >5:1)?", "Trunnionosis (corrosión mecánicamente asistida en la unión cono-cabeza femoral), a evaluar con RM protocolo MARS."),
                card(11, "¿Cómo se manifiesta clínicamente el pinzamiento del tendón del iliopsoas tras una ATC?", "Dolor inguinal al flexionar activamente la cadera (levantar la pierna recta, subir escaleras o entrar al automóvil), generalmente por copa acetabular prominente anteriormente."),
                card(12, "¿Cómo se trata una fractura periprotésica de rótula con aparato extensor íntegro y botón patelar bien fijo (Ortiguera-Berry I)?", "Tratamiento conservador con inmovilizador en extensión y rehabilitación protegida (la cirugía abierta en rótulas periprotésicas estables tiene alta tasa de complicaciones)."),
            ],
            "preguntas": [
                preg(1, "Un paciente operado hace 14 meses de ATR acude por dolor progresivo y derrame articular sin fiebre. Su PCR sérica es 28 mg/L (2 pts), VSG 52 mm/h (1 pt), y la artrocentesis muestra 7,400 leucocitos/uL (3 pts) con 88 % PMN (2 pts). ¿Qué indica el puntaje MSIS / ICM 2018 y cuál es el manejo de elección?", [
                    ("Puntaje 8 (>=6): infección periprotésica crónica confirmada; manejo estándar mediante recambio en dos tiempos con espaciador cargado con antibiótico", True, "Un puntaje >=6 confirma IPP; al llevar meses de evolución con biofilm maduro, el estándar es explantación y recambio en dos tiempos (o un tiempo selectivo con germen conocido)."),
                    ("Puntaje insuficiente; repetir radiografías en 6 meses", False, "8 puntos supera ampliamente el umbral diagnóstico de 6."),
                    ("Realizar DAIR conservando ambos componentes metálicos porque no tiene fiebre", False, "En infección crónica (>4 semanas) el biofilm está maduro y el DAIR fracasa en >50–70 % de los casos."),
                    ("Iniciar cefalexina oral 14 días y observar sin cirugía", False, "Los antibióticos orales solos nunca erradican un biofilm maduro sobre una prótesis."),
                ]),
                preg(2, "Un varón de 75 años con ATC cementada sufre caída y presenta fractura oblicua alrededor de la porción media del vástago. El manto de cemento está fracturado, el vástago se desplazó 10 mm hacia distal y las corticales femorales tienen buen espesor. ¿Cuál es la clasificación de Vancouver y el tratamiento?", [
                    ("Vancouver B2: revisión a un vástago largo que puentee la fractura al menos 2 diámetros corticales más cerclajes", True, "Un vástago flojo con hueso de buena calidad es B2 y exige revisión del vástago; fijarlo solo con placa fracasa."),
                    ("Vancouver B1: reducción abierta y placa bloqueada lateral sin revisar el vástago", False, "El vástago está claramente flojo (manto roto y hundido 10 mm), por lo que NO es B1."),
                    ("Vancouver C: fijación distal aislada", False, "Vancouver C ocurre completamente distal a la punta del vástago."),
                    ("Vancouver AG: manejo conservador con reposo", False, "Vancouver AG corresponde solo a la fractura del trocánter mayor."),
                ]),
                preg(3, "Una mujer de 66 años acude a urgencias a los 18 días de una ATC primaria con herida eritematosa, drenaje seropurulento de 3 días y PCR de 95 mg/L; la prótesis está radiográficamente bien fija. ¿Cuál es el paso diagnóstico y terapéutico correcto?", [
                    ("NO iniciar antibióticos antes de tomar muestras; realizar aspiración/cultivos profundos y proceder a DAIR urgente con intercambio de cabeza femoral e inserto de polietileno", True, "En una infección aguda (<3–4 semanas) con implantes fijos, el DAIR temprano con cambio obligatorio de partes móviles ofrece tasas de éxito del 70–85 %."),
                    ("Prescribir amoxicilina-clavulanato oral 10 días y citarla a consulta externa", False, "Retrasa el diagnóstico, enmascara los cultivos y permite que el biofilm madure perdiendo la ventana del DAIR."),
                    ("Retirar inmediatamente la copa y el vástago bien osteointegrados sin intentar DAIR", False, "En infección aguda <3 semanas con implantes fijos y buena piel, DAIR es la indicación inicial estándar."),
                    ("Realizar solo lavado superficial de piel sin abrir la fascia", False, "Un lavado superficial nunca controla una infección articular profunda."),
                ]),
                preg(4, "¿Cuál es el tamaño típico de las partículas de desgaste de polietileno que más potentemente activan a los macrófagos para inducir osteólisis periprotésica?", [
                    ("Partículas submicrométricas (0.1 a 1.0 micra)", True, "Las partículas menores de 1 micra son óptimamente fagocitables por los macrófagos y desencadenan la cascada TNF-alfa/IL-1/RANKL."),
                    ("Fragmentos macroscópicos mayores de 5 mm", False, "Los fragmentos grandes se encapsulan por células gigantes sin generar la misma tormenta osteolítica."),
                    ("Iones de calcio libres únicamente", False, "El calcio no es el agente causal de la osteólisis por polietileno."),
                    ("Burbujas microscópicas de nitrógeno", False, "No participan en la osteólisis periprotésica."),
                ]),
                preg(5, "Un paciente con ATR primaria sufre una fractura supracondílea desplazada de fémur distal justo por encima del escudo femoral, pero el componente femoral permanece sólidamente fijo al hueso (Lewis-Rorabeck tipo II). ¿Qué dos opciones de osteosíntesis son estándar?", [
                    ("Placa bloqueada lateral anatómica de fémur distal o clavo intramedular retrógrado (si el cajón femoral es abierto y compatible)", True, "Ambas técnicas ofrecen fijación estable en Lewis-Rorabeck II cuando el componente femoral sigue fijo."),
                    ("Reemplazo inmediato de todo el fémur con megaprótesis tumoral", False, "Se reserva para casos con componente flojo y pérdida masiva de hueso (tipo III severo)."),
                    ("Yeso inguinopédico por 12 semanas", False, "El manejo conservador en fracturas desplazadas produce malunión, rigidez y alta mortalidad por encamamiento."),
                    ("Retirar solo el polietileno y dejar la fractura sin fijar", False, "No estabiliza la fractura supracondílea."),
                ]),
                preg(6, "Durante el primer tiempo de un recambio por IPP crónica, ¿cuántas muestras profundas de tejido periprotésico se recomienda tomar para maximizar la sensibilidad y especificidad microbiológica?", [
                    ("Al menos 5 muestras de tejido profundo (membrana sinovial e interfaz hueso-implante) con instrumental limpio separado", True, "Tomar 5 muestras separadas con instrumental limpio permite confirmar un criterio mayor (2+ cultivos con el mismo germen) y descartar contaminantes."),
                    ("Un solo hisopado superficial de la fístula cutánea", False, "Los hisopados superficiales de fístula reflejan flora cutánea contaminante y tienen pésima correlación con el patógeno profundo."),
                    ("Ninguna muestra si el paciente ya tenía PCR elevada", False, "Identificar el germen y su antibiograma es indispensable para el tratamiento dirigido de 6 semanas."),
                    ("Solo un hemocultivo periférico", False, "La mayoría de las IPP crónicas son infecciones localizadas con hemocultivos negativos."),
                ]),
                preg(7, "Un paciente con ATC de hace 5 años (cabeza metálica de CoCr de 36 mm sobre vástago de titanio) presenta dolor inguinal, derrame en ecografía, cultivos negativos, PCR ligeramente elevada y niveles séricos de cobalto de 12 ppb con cromo de 1.8 ppb. ¿Cuál es el diagnóstico más probable?", [
                    ("Trunnionosis (corrosión mecánicamente asistida en la unión cabeza-cuello) con reacción local adversa tisular (ALTR)", True, "La relación cobalto/cromo marcadamente elevada (>5:1) en un par metal-polietileno con cabeza grande es la firma clásica de trunnionosis."),
                    ("Fractura Vancouver C", False, "No hay fractura diafisaria distal."),
                    ("Osificación heterotópica Brooker IV", False, "Brooker IV produce anquilosis visible en Rx, no elevación de iones cobalto."),
                    ("Gota aguda aislada", False, "No explica los niveles elevados de cobalto sérico."),
                ]),
                preg(8, "Un paciente refiere dolor en la ingle exclusivamente al subir escaleras y al entrar al automóvil 9 meses después de una ATC no cementada; los marcadores infecciosos son normales y la TC muestra la copa acetabular fija pero sobresaliendo 10 mm por delante del borde óseo anterior. ¿Cuál es el diagnóstico más probable?", [
                    ("Pinzamiento del tendón del iliopsoas contra el borde anterior prominente de la copa acetabular", True, "El dolor al flexionar activamente la cadera con copa prominente >8 mm es clásico de pinzamiento del iliopsoas; una prominencia >8–10 mm suele requerir revisión de la copa."),
                    ("Aflojamiento del vástago femoral", False, "El aflojamiento del vástago causa dolor de arranque en la diáfisis del muslo."),
                    ("Infección periprotésica crónica por S. aureus", False, "Los marcadores inflamatorios son normales y el dolor es estrictamente mecánico en flexión activa."),
                    ("Lesión del nervio glúteo superior", False, "Produce cojera indolora de Trendelenburg."),
                ]),
            ],
            "caso": {
                "titulo": "Prótesis dolorosa y drenando en consulta",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Mujer de 68 años operada hace 16 meses de ATR acude a urgencias por dolor de 6 semanas, aumento de volumen moderado y un pequeño orificio sobre la cicatriz que drena líquido turbio. Está afebril y hemodinámicamente estable. ¿Cuál es tu conducta inicial correcta?",
                        "opciones": [
                            {"t": "NO dar antibióticos empíricos; solicitar PCR, VSG y radiografías, diagnosticar IPP crónica (fístula = criterio mayor) y planear recambio en dos tiempos con 5 cultivos profundos en quirófano", "ok": True, "ir": "n2", "fb": "Exacto: una fístula comunicante confirma IPP por criterio mayor y evitar antibióticos previos preserva el rendimiento de los cultivos profundos."},
                            {"t": "Tomar un hisopado superficial del orificio, recetar ciprofloxacino oral 14 días y citarla en 3 semanas", "ok": False, "ir": "n1", "fb": "Error clásico y grave: el hisopado de fístula solo recoge contaminantes y los antibióticos orales no curan una IPP crónica pero arruinan los cultivos futuros."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante el primer tiempo del recambio retiras ambos componentes, desbridas radicalmente y tomas 5 muestras profundas de tejido. ¿Qué colocas en la rodilla antes de cerrar para mantener el espacio articular y liberar antibiótico local?",
                        "opciones": [
                            {"t": "Espaciador de cemento (PMMA) cargado con antibióticos termoestables (vancomicina + tobramicina/gentamicina) seguido de 6 semanas de antibiótico IV dirigido", "ok": True, "ir": "fin_ok", "fb": "Perfecto: el espaciador libera concentraciones locales altísimas de antibiótico, evita retracción de tejidos y prepara el segundo tiempo."},
                            {"t": "Reimplantar de inmediato una prótesis definitiva nueva pese a la fístula y sin germen ni antibiograma conocido", "ok": False, "ir": "fin_mal", "fb": "La presencia de fístula y germen desconocido contraindican el recambio en un tiempo."},
                        ],
                    },
                    "fin_ok": {"fin": True, "texto": "Los cultivos aíslan S. epidermidis sensible; tras 6 semanas de terapia dirigida y normalización de PCR/VSG se completa el segundo tiempo con erradicación de la infección y rodilla funcional."},
                    "fin_mal": {"fin": True, "texto": "Romper el protocolo MSIS/ICM en una IPP crónica provoca reinfección persistente y pérdida progresiva de stock óseo."},
                },
            },
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_r3_block(2, build_lessons())
