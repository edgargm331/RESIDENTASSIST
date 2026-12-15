"""Generador de TyO R2 Bloque 6: Medicina Deportiva y Artroscopía Básica.
Produce apps/study/galeria/tyo-r2-b6.json, 6 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en tyo.json (>=1,850 palabras/tema en un solo paso).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from r2_helpers import card, fig_png, fig_svg, preg, save_r2_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "r2-dep-artroscopia-portales",
        "Artroscopía de rodilla y hombro: óptica, portales y seguridad",
        "Óptica de 30° · Triangulación · Posición silla de playa vs decúbito lateral · Nervios en riesgo",
        [
            ("Óptica y Fluidos", "Lente 30° (rotar poste de luz = barrer visión) · Presión 30-50 mmHg", "Mantener baja presión y epinefrina diluida evita extravasación masiva hacia compartimentos de la pierna o la vía aérea del hombro."),
            ("Portales de Rodilla", "Anterolateral (alto/junto a tendón rotuliano) · Anteromedial (aguja guía)", "Cuidar cuerno anterior del menisco medial y rama infrarrotuliana del safeno. Portal posteromedial siempre con rodilla a 90° protegiendo vena/nervio safeno."),
            ("Posición en Hombro", "Silla de playa (anatomía vertical) vs Decúbito lateral (tracción 10-15 lb)", "En silla de playa mantener PAM cerebral >=70 mmHg (riesgo de hipoperfusión/EVC). En decúbito lateral no exceder tracción por neuropraxia del plexo braquial."),
            ("Portales de Hombro", "Posterior ('soft spot' 2 cm inf / 1 cm med) · Anterior · Lateral subacromial", "Nervio axilar corre ~5 cm distal al borde lateral del acromion (limita portal lateral) y nervio musculocutáneo es medial/inferior a la coracoides."),
        ],
        nota="Nunca raspes cartílago hialino sano forzando instrumentos: domina primero la triangulación con palpador romo.",
    )
    write_clinical_svg(
        "r2-dep-menisco-lca",
        "Menisco ('Salvar el Menisco') y Reconstrucción Anatómica del LCA",
        "Zonas vasculares · Rotura de raíz · Selección de injerto y retorno seguro (>=9 meses)",
        [
            ("Zonas Meniscales", "Roja-Roja (tercio periférico vascular) · Roja-Blanca · Blanca-Blanca (avascular)", "Las fibras circunferenciales absorben cargas en aro ('hoop stresses'). Una rotura de RAÍZ meniscal ('ghost sign' en RM) equivale biomecánicamente a una meniscectomía total."),
            ("Reparar vs Resecar", "Sutura todo-dentro, dentro-fuera (estándar en asa de balde) y fuera-dentro", "Siempre que sea posible, SUTURA el menisco (sobre todo con LCA concomitante). En sutura lateral posterior cuidar arteria poplítea y nervio peroneo; en medial el nervio safeno."),
            ("Diagnóstico del LCA", "Lachman (más sensible) · Pivot-shift (más específico) · Fractura de Segond", "Haz AM tenso en flexión; haz PL tenso en extensión (control rotacional). La fractura de Segond (avulsión capsular anterolateral tibial) es patognomónica de rotura de LCA."),
            ("Injertos y Túneles", "Hueso-Tendón-Hueso (HTH), Isquiotibiales (ST-G) y Cuádriceps (evitar aloinjerto en jóvenes)", "Túnel femoral anatómico por portal anteromedial accesorio. Añadir refuerzo anterolateral (LET/Lemaire) en jóvenes hiperlaxos o pivot-shift grado III. Retorno >=9 meses + LSI >=90%."),
        ],
        nota="Los aloinjertos tienen 3 a 4 veces mayor tasa de re-rotura en atletas jóvenes activos (<25 años).",
    )
    write_clinical_svg(
        "r2-dep-patelofemoral",
        "Inestabilidad patelofemoral (LPFM) y algoritmo de lesiones condrales",
        "Factores anatómicos (Dejour, Caton-Deschamps, TT-TG) · Algoritmo por tamaño de defecto (<2 vs >2 cm²)",
        [
            ("Estabilizadores PF", "LPFM (50-60% de restricción lateral en 0-30° de flexión) + Tróclea ósea (>30°)", "Primer episodio: manejo conservador (fisioterapia VMO/cadera) SALVO cuerpo libre osteocondral desplazado (>1 cm) que exige fijación urgente."),
            ("Factores de Riesgo", "Displasia troclear (Dejour A-D) · Rótula alta (Caton-Deschamps >1.2) · TT-TG >20 mm", "Inestabilidad recurrente: reconstrucción anatómica del LPFM en el punto de Schöttle (jamás sobretensar) +/- osteotomía de tuberosidad tibial (Fulkerson/distalización) si TT-TG >20 mm o rótula alta."),
            ("Cartílago (<2 cm²)", "Outerbridge 0-IV / ICRS · Microfractura vs OATS (mosaicoplastia)", "La microfractura forma fibrocartílago (colágeno tipo I) que deteriora a 2-5 años; OATS trasplanta cartílago hialino verdadero ideal en defectos de 1 a 2.5 cm²."),
            ("Cartílago (>2-4 cm²)", "MACI (implante de condrocitos autólogos en matriz) vs Aloinjerto Osteocondral Fresco (OCA)", "El aloinjerto osteocondral fresco (OCA) es el estándar en defectos grandes (>2-4 cm²), pérdida ósea subcondral, osteocondritis disecante fallida o rescate de microfractura."),
        ],
        nota="Un punto de Schöttle mal colocado o un LPFM sobretensado provoca dolor medial y artrosis patelofemoral precoz.",
    )
    write_clinical_svg(
        "r2-dep-hombro-manguito",
        "Manguito rotador e inestabilidad glenohumeral (concepto Glenoid Track)",
        "Goutallier 0-4 · On-track vs Off-track · Bankart + Remplissage frente a Latarjet",
        [
            ("Manguito Rotador", "Pares de fuerza coronal (deltoides/manguito) y transverso (subescapular/infraespinoso)", "Desgarros agudos traumáticos en activos -> reparación temprana. Crónicos degenerativos -> ensayo de 3-6 m de fisioterapia. Goutallier 3-4 y espacio acromiohumeral <6-7 mm predicen fracaso de sutura."),
            ("Inestabilidad Anterior", "Lesión de Bankart (labrum anteroinferior) + Hill-Sachs (cabeza humeral posterolateral)", "El 95% de las luxaciones son anteriores. Medir SIEMPRE pérdida ósea glenoidea en TC 3D (círculo perfecto) y relación on-track vs off-track (GT = 0.83 x D - d)."),
            ("Bankart vs Latarjet", "Pérdida glenoidea <13.5%: Bankart (+ Remplissage si Hill-Sachs off-track)", "Pérdida ósea glenoidea crítica (>20%, o subcrítica >13.5% en atletas de contacto): cirugía de Latarjet (efecto triple: tope óseo + hamaca del tendón conjunto + cápsula)."),
            ("Posterior y SLAP", "Luxación posterior (convulsiones/descarga) · SLAP tipo II en >35-40 años", "En pacientes >35-40 años con lesión SLAP tipo II sintomática, la tenodesis de la porción larga del bíceps ofrece mejor alivio y menor rigidez que la reparación del SLAP."),
        ],
        nota="Operar una inestabilidad con pérdida ósea glenoidea >15-20% usando solo Bankart blando conlleva altísima recidiva.",
    )
    write_clinical_svg(
        "r2-dep-tendinopatias",
        "Tendinopatías degenerativas y lesiones musculares deportivas (BAMIC)",
        "Continuo de Cook-Purdam · Carga progresiva vs esteroides · Clasificación muscular 0-4 a/b/c",
        [
            ("Fisiopatología Tendinosa", "Tendinosis degenerativa (NO 'tendinitis' inflamatoria): colágeno desorganizado + neovasos", "Por eso los AINEs crónicos no curan y las infiltraciones de corticoides empeoran resultados a 1 año (Coombes en epicondilitis) y arriesgan rotura en Aquiles y tendón rotuliano."),
            ("Carga Terapéutica", "Isométricos (analgesia) -> Resistencia lenta pesada (HSR) / Excéntricos (Alfredson)", "Aquiles porción media (2-6 cm): protocolo de Alfredson. Aquiles insercional (Haglund): evitar dorsiflexión excesiva en escalón. Epicondilitis (ECRB): excéntricos y paciencia."),
            ("Lesiones Musculares", "Unión miotendinosa de músculos biarticulares (bíceps femoral, recto femoral, gemelo medial)", "Clasificación BAMIC (0-4) con sufijo anatómico: 'a' miofascial, 'b' miotendinosa, 'c' intratendinosa (las lesiones tipo 'c' tardan más y tienen la mayor tasa de re-rotura)."),
            ("Urgencias Musculares", "Avulsión proximal completa de isquiotibiales · Contusión de cuádriceps ('charley horse')", "Avulsión isquiotibial proximal (3 tendones o >=2 con retracción >2 cm): reparación quirúrgica temprana. Contusión de cuádriceps grave: flexión inmediata a 120° x 24 h contra miositis osificante."),
        ],
        nota="Jamás infiltres corticoides directamente dentro del tendón de Aquiles o del tendón rotuliano: riesgo alto de rotura.",
    )
    write_clinical_svg(
        "r2-dep-retorno-deporte",
        "Rehabilitación deportiva moderna: PEACE & LOVE y criterios de retorno",
        "Abandono del hielo/AINE agresivo tardío · Criterios objetivos funcionales post-LCA",
        [
            ("PEACE (Agudo)", "Protección · Elevación · Evitar antiinflamatorios agresivos · Compresión · Educación", "Evitar bloquear en exceso la fase inflamatoria inicial que inicia la reparación tisular y educar al atleta contra tratamientos pasivos innecesarios."),
            ("LOVE (Subagudo)", "Carga progresiva (Load) · Optimismo · Vascularización (cardio sin dolor) · Ejercicio activo", "La mecanotransducción dirigida por carga dosificada reorganiza las fibras de colágeno tipo I alineándolas según las demandas del deporte."),
            ("Retorno Post-LCA", "Tiempo mínimo >=9 meses (cada mes antes eleva drásticamente el riesgo de re-rotura)", "Sumado a batería funcional: Índice de Simetría de Miembros (LSI) >=90% en fuerza isocinética de cuádriceps/isquiotibiales y pruebas de salto + preparación psicológica (ACL-RSI)."),
            ("Prevención Primaria", "Programas neuromusculares FIFA 11+ reducen lesiones de LCA y tobillo en 40-50%", "Incluyen control del valgo dinámico de rodilla al aterrizar, fuerza excéntrica de isquiotibiales (Nordic curls) y estabilidad de core y abductores de cadera."),
        ],
        nota="El tiempo por sí solo NO autoriza el regreso al deporte: exige tiempo mínimo + pruebas objetivas de fuerza y salto.",
    )


def build_lessons() -> list[dict]:
    return [
        # =====================================================================
        # TEMA 1: Principios de artroscopía de rodilla y hombro
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-dep-artroscopia-principios",
            "titulo": "Principios de artroscopía de rodilla y hombro",
            "anio": "R2",
            "bloque": 6,
            "numero": 1,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Óptica de 30°, portales seguros y anatomía artroscópica rodilla/hombro",
            "minutos": 18,
            "preguntaInicial": "Un paciente de 55 años operado de hombro en posición de silla de playa bajo anestesia general sufre hipotensión relativa en la cabeza aunque la presión arterial en el tobillo marca 100/60 mmHg: ¿por qué existe riesgo de isquemia cerebral y cómo lo evitas?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "En segundo año das tu salto al quirófano artroscópico. Dominar la artroscopía de rodilla y hombro no consiste en mover rápido el rasurador ('shaver'), sino en controlar la óptica de 30 grados, triangular sin raspar el cartílago hialino, manejar con precisión la bomba de presión y conocer al milímetro qué nervios y vasos acechan detrás de cada portal.",
                "secciones": [
                    {
                        "titulo": "Principios físicos de la óptica, triangulación y manejo seguro de fluidos",
                        "rotulos": [
                            "Óptica de 30° frente a 70° y la regla del poste de luz",
                            "Triangulación sin dañar el cartílago hialino ('respeto condral')",
                            "Bomba de irrigación, efecto Bernoulli y extravasación compartimental",
                        ],
                        "puntos": [
                            "El artroscopio estándar de 4.0 mm con lente angulada a 30 grados es la extensión de tus ojos: su campo de visión mira 30 grados hacia el lado OPUESTO al cable de fibra óptica (poste de luz). El gran error del principiante es empujar o palanquear la cámara por toda la articulación; el experto mantiene la cámara quieta y ROTA EL POSTE DE LUZ con una mano mientras sostiene el horizonte de la cámara vertical con la otra, logrando un barrido panorámico de 360 grados sin traumatizar el cartílago. El lente de 70 grados se reserva para ver 'alrededor de las esquinas' (como el compartimento posteromedial de rodilla o el subescapular profundo del hombro).",
                            "La triangulación consiste en hacer converger el campo visual del artroscopio con la punta del instrumento de trabajo (siempre comenzando con un gancho palpador romo para medir y aprender tacto) en un punto exacto dentro de un espacio tridimensional visto en una pantalla bidimensional. Regla sagrada de quirófano: jamás avances ningún instrumento afilado, rasurador ni radiofrecuencia sin ver su punta en pantalla, y nunca hagas palanca contra los cóndilos femorales o la cabeza humeral provocando lesiones condrales iatrogénicas irreversibles.",
                            "La distensión articular con solución salina isotónica brinda espacio y hemostasia (frecuentemente añadiendo 1 mg de epinefrina por bolsa de 3 litros en hombro para disminuir sangrado capilar). Mantén la presión de la bomba lo más baja eficaz (30–50 mmHg en rodilla; 40–60 mmHg en hombro, con una diferencia de ~30 mmHg por debajo de la presión arterial sistólica). Cuando el flujo se enturbia por sangrado arterial pequeño, evita el 'efecto Bernoulli/Venturi' (abrir la salida de succión baja la presión intrarticular y dispara el sangrado); cierra la salida brevemente, sube momentáneamente la presión y cauteriza el vaso con radiofrecuencia. Vigila siempre el tiempo quirúrgico y la tensión del muslo/pierna o del cuello/hombro: la extravasación masiva de líquido puede provocar síndrome compartimental de la pierna o compresión crítica de la vía aérea en el hombro.",
                        ],
                        "figura": fig_svg("r2-dep-artroscopia-portales", "Principios ópticos de 30°, manejo de fluidos y portales seguros en artroscopía de rodilla y hombro."),
                    },
                    {
                        "titulo": "Artroscopía de rodilla: portales seguros y estructuras neurovasculares en riesgo",
                        "rotulos": [
                            "Portal anterolateral (AL) y portal anteromedial (AM) bajo guía con aguja",
                            "Portales accesorios: superolateral, transpatelar y posteromedial",
                            "Mapa de nervios y vasos en riesgo alrededor de la rodilla",
                        ],
                        "puntos": [
                            "Los dos portales universales de la rodilla se trazan con referencias óseas palpables precisas (borde inferior de rótula, tendón rotuliano y línea articular). El portal ANTEROLATERAL (portal de visión inicial) se ubica en el 'punto blando' justo lateral al tendón rotuliano y ligeramente ALTO (cerca del polo inferior rotuliano) para cruzar limpiamente sobre la almohadilla grasa de Hoffa sin herir el cuerno anterior del menisco lateral. El portal ANTEROMEDIAL (portal de trabajo) se coloca SIEMPRE bajo visión artroscópica directa introduciendo primero una aguja espinal de 18G para comprobar que el ángulo llega cómodamente tanto al cuerno posterior del menisco medial como al surco intercondíleo sin chocar con el cóndilo ni seccionar el menisco medial.",
                            "Para situaciones especiales dispones de portales accesorios clave: el portal anteromedial bajo/accesorio (esencial para perforar un túnel femoral anatómico del LCA en hiperflexión de 120°), el portal superolateral (cerca del borde superolateral de la rótula para ver perfectamente el encaje patelofemoral o drenar grandes cuerpos libres) y el portal POSTEROMEDIAL (para extraer cuerpos libres posteriores, reparar raíces o reconstruir LCP).",
                            "Conoce exactamente qué estructuras proteges en cada portal: en el portal anteromedial la rama infrarrotuliana del nervio safeno (causa frecuente de hipoestesia en la cara anterior de la rodilla); en el portal posteromedial la vena safena mayor y el tronco del nervio safeno (por ello se crea SIEMPRE con la rodilla flexionada a 90° para que el paquete safeno caiga hacia posterior, usando transiluminación y aguja guía detrás del cóndilo medial); y en el compartimento posterior profundo la ARTERIA POPLÍTEA (separada apenas milímetros de la cápsula posterior justo lateral a la línea media detrás del cuerno posterior del menisco lateral).",
                        ],
                        "figura": fig_png("bases-nb3-artroscopia-rodilla", "Anatomía artroscópica intraarticular de la rodilla y recorrido sistemático de todos los compartimentos."),
                    },
                    {
                        "titulo": "Recorrido diagnóstico sistemático de la rodilla en 7 compartimentos",
                        "rotulos": [
                            "Secuencia fija para no pasar nunca por alto una lesión asociada",
                            "Maniobras de estrés en valgo y figura de '4' para abrir compartimentos",
                            "Identificación de plicas, cuerpos libres y lesión en rampa del menisco medial",
                        ],
                        "puntos": [
                            "Toda artroscopía de rodilla —aunque entres por una rotura evidente de LCA o menisco— debe ejecutar SIEMPRE el mismo recorrido diagnóstico completo en orden fijo: 1) bolsa suprarrotuliana (descartar cuerpos libres y sinovitis); 2) articulación patelofemoral (evaluar cartílago de carillas rotulianas y tróclea más seguimiento dinámico al flexionar); 3) gotera parapatelar medial y plica sinovial medial; 4) compartimento tibiofemoral medial (aplicando estrés suave en VALGO con rodilla a 20–30° de flexión para abrir el espacio y palpar todo el menisco medial por arriba y por abajo, además de los cartílagos condilar y tibial); 5) escotadura intercondílea (palpando tensión e inserciones del LCA y LCP); 6) compartimento tibiofemoral lateral (colocando la pierna en POSICIÓN DE FIGURA DE '4' con estrés en varo para abrir ampliamente el compartimento lateral, visualizando el tendón del poplíteo en su hiato y el menisco lateral); y 7) gotera lateral.",
                            "Una maniobra de nivel R2/R3 indispensable en toda reconstrucción de LCA es la visión trans-escotadura de Gillquist (avanzar el artroscopio entre el LCP y el cóndilo femoral medial hacia el receso posteromedial) para buscar una 'lesión en rampa' (desinserción meniscocapsular posterior del menisco medial presente hasta en 15–20% de los LCA y completamente invisible desde adelante).",
                            "Registra siempre con fotografía/video cada compartimento sano y patológico, graduando el cartílago con Outerbridge y documentando el estado de ambos meniscos antes y después del gesto terapéutico.",
                        ],
                        "figura": fig_png("bases-nb3-artroscopia-rodilla", "Inspección secuencial completa desde la bolsa suprarrotuliana hasta los recesos posteriores de la rodilla."),
                    },
                    {
                        "titulo": "Artroscopía de hombro: posición en silla de playa frente a decúbito lateral",
                        "rotulos": [
                            "Silla de playa: ventajas anatómicas y alerta crítica de perfusión cerebral",
                            "Decúbito lateral con tracción: excelente visión inferior y riesgo de plexo braquial",
                            "Bloqueo interescalénico y manejo del sangrado en espacio subacromial",
                        ],
                        "puntos": [
                            "En artroscopía de hombro existen dos posiciones quirúrgicas consolidadas y el R2 debe dominar las ventajas y peligros de ambas. La posición en SILLA DE PLAYA (semi-sentado a 60–70° con la cabeza sujeta neutra sin hiperextensión ni rotación cervical) ofrece orientación anatómica vertical intuitiva, facilidad para manipular libremente el brazo y conversión inmediata a abordaje abierto deltopectoral sin cambiar campos. Sin embargo, conlleva un riesgo vital que debes vigilar con anestesiología: la HIPOPERFUSIÓN CEREBRAL (isquemia retiniana o evento vascular cerebral catastrófico) si se usa hipotensión controlada sin corregir la diferencia hidrostática de altura entre el brazalete en la pierna/brazo y el polígono de Willis (~20–25 mmHg menos en la cabeza); exige mantener la presión arterial media a nivel cerebral >=70 mmHg (o utilizar monitorización de oximetría cerebral NIRS).",
                            "La posición en DECÚBITO LATERAL con el brazo en tracción balanceada (30–45° abducción, 15° flexión anterior, peso máximo de 4.5 a 6.5 kg / 10–15 libras) abre maravillosamente la cápsula inferior y el labrum anteroinferior y posterior —siendo la favorita de muchos cirujanos para inestabilidad de hombro (Bankart/SLAP)— y elimina el riesgo de hipoperfusión cerebral. Su complicación característica es la neuropraxia por tracción del plexo braquial o del nervio peroneo en la pierna inferior (acolcha siempre la cabeza del peroné y el rollo axilar, y limita estrictamente el peso de tracción y tiempo).",
                            "El bloqueo regional interescalénico guiado por ultrasonido reduce drásticamente el dolor postoperatorio y el consumo de opioides, pero recuerda que bloquea transitoriamente el nervio frénico ipsilateral (parálisis hemidiafragmática temporal), por lo que está contraindicado en pacientes con EPOC grave o parálisis diafragmática contralateral.",
                        ],
                        "figura": fig_svg("r2-dep-artroscopia-portales", "Comparación crítica entre silla de playa y decúbito lateral junto con el mapa seguro de portales del hombro."),
                        "ejercicio": {
                            "pregunta": "Durante una reparación de manguito rotador en silla de playa, el brazalete de presión arterial está colocado en la pantorrilla (50 cm más abajo que la cabeza) y marca una PAM de 70 mmHg. ¿Es segura esa presión cerebral?",
                            "respuesta": "NO: cada 10 cm de altura vertical restan ~7.5 mmHg de presión hidrostática, por lo que a nivel cerebral la PAM real es cercana a 35–40 mmHg (riesgo grave de isquemia cerebral o ceguera). La PAM debe calibrarse y corregirse a nivel del conducto auditivo externo (>=70 mmHg).",
                        },
                    },
                    {
                        "titulo": "Portales de artroscopía de hombro y anatomía diagnóstica en 15 puntos",
                        "rotulos": [
                            "Portal posterior estándar, anterior en intervalo rotador y lateral subacromial",
                            "Zonas prohibidas: nervio axilar (5 cm distal al acromion) y musculocutáneo",
                            "Recorrido diagnóstico intraarticular y espacio subacromial (Snyder)",
                        ],
                        "puntos": [
                            "El portal de entrada universal en el hombro es el portal POSTERIOR ('soft spot' entre los músculos infraespinoso y redondo menor), localizado aproximadamente 2 cm inferior y 1–2 cm medial al ángulo posterolateral del acromion, apuntando el trócar romo directamente hacia la apófisis coracoides palpable adelante. Desde adentro se establece el portal ANTERIOR dentro del triángulo del intervalo rotador (delimitado por el tendón de la porción larga del bíceps arriba, el borde superior del subescapular abajo y la cabeza humeral lateral), manteniéndose siempre LATERAL a la apófisis coracoides para no lesionar jamás el nervio musculocutáneo ni el plexo braquial que corren mediales e inferiores a ella, y cuidando la vena cefálica superficial.",
                            "Al pasar al espacio subacromial, el portal LATERAL se sitúa 2–3 cm lateral al borde lateral del acromion en línea con el borde posterior de la clavícula: recuerda la regla anatómica de oro del NERVIO AXILAR, que rodea el cuello quirúrgico del húmero aproximadamente a 5 cm (rango 4–7 cm) por debajo del borde lateral del acromion —nunca coloques portales laterales a más de 3–4 cm del acromion—. Asimismo, en el portal posterior bajo o medial excesivo existe riesgo para el nervio supraescapular en la escotadura espinoglenoidea (a ~2 cm medial al borde posterior glenoideo).",
                            "En la evaluación diagnóstica intraarticular de Snyder revisa siempre: 1) tendón de la porción larga del bíceps y su anclaje superior (complejo bíceps-labrum / SLAP); 2) labrum anterior, anteroinferior y ligamentos glenohumerales (superior, medio e inferior —banda anterior y posterior formando la hamaca axilar—); 3) borde superior del tendón subescapular ('signo de la coma'); 4) superficie articular del supraespinoso e infraespinoso (descartando PASTA) y área desnuda posterior (descartando Hill-Sachs); 5) cartílago glenoideo y humeral; y luego pasa al espacio subacromial para evaluar bursa, cara bursal del manguito, ligamento coracoacromial y articulación acromioclavicular.",
                        ],
                        "figura": fig_png("proc-nb3-infiltracion-hombro", "Referencias óseas del acromion, coracoides y espacio subacromial para establecer portales seguros del hombro."),
                    },
                    {
                        "titulo": "Variantes anatómicas normales del labrum del hombro que NO debes reparar",
                        "rotulos": [
                            "Foramen sublabral (cuadrante anterosuperior, 1–3 en punto)",
                            "Complejo de Buford (ausencia de labrum anterosuperior + LGHD en cordón)",
                            "Diferencia entre variante normal anterosuperior y lesión de Bankart anteroinferior",
                        ],
                        "puntos": [
                            "Un clásico error de novato en artroscopía de hombro es 'reparar' una variante anatómica normal del cuadrante ANTEROSUPERIOR (entre la 1 y las 3 en punto en un hombro derecho), provocando una pérdida dolorosa permanente de la rotación externa. Reconoce tres variantes fisiológicas completamente normales: primero, el receso sublabral (surco liso cubierto de cartílago bajo el labrum superior); segundo, el foramen sublabral (espacio abierto anterosuperior delante del bíceps presente en ~12% de las personas); y tercero, el COMPLEJO DE BUFORD (~1.5–2% de la población), que consiste en la ausencia congénita del labrum anterosuperior compensada por un ligamento glenohumeral medio (LGHD) grueso en forma de cordón que se inserta directamente en la base del bíceps.",
                            "SUTURAR un complejo de Buford a la glena pensando que es un desgarro labral atrapa el LGHD y produce una rigidez severa en rotación externa; déjalo absolutamente tranquilo. En cambio, cualquier desprendimiento del labrum POR DEBAJO del ecuador glenoideo (de las 3 a las 6 en punto en hombro derecho) es SIEMPRE patológico (lesión de Bankart).",
                            "De igual modo, en la cara posterolateral de la cabeza humeral junto a la inserción del infraespinoso existe el 'área desnuda' fisiológica (bare area sin cartílago, normal y plana), que no debe confundirse con una impactación osteocondral de Hill-Sachs (más medial y profunda sobre la superficie cartilaginosa).",
                        ],
                        "figura": fig_svg("r2-dep-hombro-manguito", "Distinción artroscópica entre variantes normales anterosuperiores y lesiones patológicas anteroinferiores de Bankart."),
                    },
                    {
                        "titulo": "Complicaciones en artroscopía y cuidado del instrumental",
                        "rotulos": [
                            "Daño condral iatrogénico, rotura de instrumental y artritis séptica postartroscopía",
                            "Prevención de trombosis venosa profunda y quemaduras por radiofrecuencia",
                            "Checklist de salida y protocolo postoperatorio inmediato",
                        ],
                        "puntos": [
                            "Aunque la artroscopía es mínimamente invasiva, sus complicaciones pueden ser serias si se pierde disciplina: la complicación más común es el daño condral iatrogénico al insertar bruscamente el trócar metálico (usa siempre camisa con obturador romo); la artritis séptica postartroscopía es rara (<0.1–0.5%, más frecuente en reconstrucción de LCA con isquiotibiales —sumergir el injerto en gasa empapada con vancomicina 5 mg/mL reduce casi a cero la infección de LCA según múltiples metaanálisis—); y el uso prolongado de radiofrecuencia con flujo cerrado puede sobrecalentar el líquido articular >50 °C provocando condrolisis masiva (mantén siempre flujo activo continuo al activar radiofrecuencia).",
                            "En rodilla evita tiempos de torniquete mayores de 90–120 minutos y verifica profilaxis mecánica/farmacológica de trombosis en pacientes con factores de riesgo (obesidad, anticonceptivos, cirugía ligamentaria prolongada).",
                            "Al cerrar, aspira suavemente el exceso de líquido articular, infiltra anestésico local SOLO en piel/subcutáneo (nunca bupivacaína intraarticular en bomba continua por condrotoxicidad severa demostrada) y revisa pulsos, temperatura y sensibilidad distal antes de salir de sala.",
                        ],
                        "figura": fig_png("asepsia-nb3-torniquete", "Control seguro de presión de bomba, tiempo de torniquete y prevención de condrotoxicidad en artroscopía."),
                    },
                ],
                "guias": [
                    {"nombre": "AANA / AAOS — Fundamentals of Knee and Shoulder Arthroscopy & Patient Positioning Safety", "anio": 2022, "url": "https://www.aaos.org/"},
                    {"nombre": "PubMed — Cerebral Perfusion Safety in Beach-Chair Position Shoulder Arthroscopy", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31155264/"},
                    {"nombre": "PubMed — Vancomycin Presoaking of Hamstring Autografts in ACL Reconstruction (Meta-analysis)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32222471/"},
                ],
            },
            "tarjetas": [
                card(1, "En un artroscopio de 30 grados, ¿hacia qué dirección mira el campo visual respecto al cable de luz?", "Mira 30 grados hacia el lado OPUESTO al poste de luz; rotar el poste de luz barre 360° sin mover bruscamente la cámara."),
                card(2, "¿Qué es el efecto Bernoulli/Venturi en artroscopía y cómo detienes un sangrado pequeño?", "Abrir mucho la succión cae la presión articular y dispara el sangrado; se controla cerrando brevemente la salida, subiendo ligeramente la presión y cauterizando con radiofrecuencia."),
                card(3, "¿Qué estructura vascular peligrosa corre justo detrás del cuerno posterior del menisco lateral en la rodilla?", "La arteria poplítea (separada apenas por milímetros de la cápsula posterior; máximo riesgo al reparar el cuerno posterior lateral)."),
                card(4, "¿En qué posición de rodilla se debe crear el portal posteromedial y qué estructuras protege esa flexión?", "Con la rodilla flexionada a 90°, lo que desplaza hacia posterior la vena safena mayor y el tronco del nervio safeno."),
                card(5, "¿Qué maniobras de estrés se utilizan en artroscopía de rodilla para abrir los compartimentos medial y lateral?", "Estrés en valgo a 20–30° de flexión para abrir el compartimento medial; posición en figura de '4' (estrés en varo) para abrir el compartimento lateral."),
                card(6, "¿Cuál es la complicación neurológica vital más temida en artroscopía de hombro en posición de silla de playa?", "Hipoperfusión cerebral / evento vascular cerebral o ceguera isquémica por gradiente hidrostático; exige corregir la PAM a nivel cerebral (>=70 mmHg)."),
                card(7, "¿Cuál es la complicación principal de la posición en decúbito lateral con tracción en hombro y el peso máximo seguro?", "Neuropraxia del plexo braquial (y nervio peroneo en pierna inferior); no exceder 10–15 lb (4.5–6.5 kg) de tracción."),
                card(8, "¿A qué distancia por debajo del borde lateral del acromion corre el nervio axilar?", "Aproximadamente a 5 cm (rango 4–7 cm) distal al borde lateral del acromion; limita la ubicación distal de los portales laterales."),
                card(9, "¿Por qué el portal anterior de hombro debe mantenerse SIEMPRE lateral a la apófisis coracoides?", "Para proteger el nervio musculocutáneo y el plexo braquial/vasos axilares que discurren mediales e inferiores a la coracoides."),
                card(10, "¿Qué es el complejo de Buford en artroscopía de hombro y qué ocurre si lo suturas por error?", "Variante anatómica normal (~1.5–2%): ausencia de labrum anterosuperior + ligamento glenohumeral medio en cordón. Suturarlo causa rigidez severa en rotación externa."),
                card(11, "¿Qué medida intraoperatoria sencilla demostró reducir drásticamente la artritis séptica en reconstrucción de LCA con isquiotibiales?", "Envolver el injerto autólogo en gasa empapada con solución de vancomicina (5 mg/mL) durante su preparación."),
                card(12, "¿Por qué están proscritas las bombas intraarticulares continuas de bupivacaína y el uso de radiofrecuencia sin flujo?", "Ambas causan condrotoxicidad severa (química por bupivacaína / térmica >50 °C por radiofrecuencia sin flujo) llevando a condrolisis articular catastrófica."),
            ],
            "preguntas": [
                preg(1, "Durante una artroscopía de rodilla deseas observar el cuerno posterior del menisco medial sin chocar la cámara contra el cóndilo femoral. Con una óptica de 30°, ¿qué movimiento debes ejecutar?", [
                    ("Mantener la cámara estable orientada con horizonte vertical y rotar el poste de luz hacia el lado opuesto al área que deseas inspeccionar.", True, "Correcto: el lente de 30° mira hacia el lado contrario al cable de luz, permitiendo un barrido amplio sin traumatizar el cartílago."),
                    ("Empujar enérgicamente la camisa metálica haciendo palanca contra el cartílago del cóndilo medial.", False, "Causa daño condral iatrogénico irreversible."),
                    ("Apagar el flujo de solución salina para ver en aire.", False, "Colapsa el espacio articular y oscurece la visión."),
                    ("Activar la radiofrecuencia a máxima potencia sin flujo para abrir espacio.", False, "Calienta el líquido >50 °C provocando condrolisis térmica."),
                ]),
                preg(2, "Durante una artroscopía de hombro en un paciente de 32 años, al mirar el cuadrante anterosuperior (entre 1 y 3 en punto) observas ausencia de labrum en esa zona junto con un ligamento glenohumeral medio grueso en forma de cordón insertado en la base del bíceps; el labrum anteroinferior (3 a 6 en punto) es completamente normal. ¿Qué hallazgo es y qué haces?", [
                    ("Complejo de Buford (variante anatómica normal); NO lo suturas ni lo reparas porque provocarías rigidez severa en rotación externa.", True, "Correcto: reconocer el complejo de Buford evita una de las complicaciones iatrogénicas más clásicas del principiante en hombro."),
                    ("Lesión masiva de Bankart; colocar cuatro anclas para suturarlo firmemente a la glena.", False, "Fijar un complejo de Buford bloquea la rotación externa del hombro."),
                    ("Lesión de Hill-Sachs invertida; cirugía de McLaughlin.", False, "Hill-Sachs afecta la cabeza humeral, no el labrum anterosuperior."),
                    ("Rotura completa del tendón subescapular.", False, "El subescapular se visualiza por debajo del intervalo rotador."),
                ]),
                preg(3, "Al establecer un portal anterior de hombro para reparar un labrum, el asistente introduce la aguja guía 2 cm MEDIAL e inferior a la apófisis coracoides. ¿Qué estructura nerviosa pone en peligro directo?", [
                    ("El nervio musculocutáneo (y los fascículos del plexo braquial y vasos axilares).", True, "Correcto: la apófisis coracoides es el 'faro' anatómico del hombro; todo portal artroscópico anterior debe permanecer lateral a ella."),
                    ("El nervio supraescapular en la fosa infraespinosa.", False, "El supraescapular corre en la cara posterior de la escápula."),
                    ("El nervio torácico largo en la pared costal lateral.", False, "Corre superficial al serrato anterior en el tórax lateral."),
                    ("El nervio cubital.", False, "El peligro directo inferomedial a la coracoides es el musculocutáneo y el paquete axilar."),
                ]),
                preg(4, "¿Qué distancia de seguridad desde el borde lateral del acromion debes respetar al crear un portal lateral subacromial en artroscopía de hombro para proteger el nervio axilar?", [
                    ("Colocar el portal a 2–3 cm del borde lateral del acromion (nunca a >=5 cm, donde discurre el nervio axilar).", True, "Correcto: el nervio axilar cruza horizontalmente a ~5 cm del borde lateral acromial."),
                    ("Colocar el portal a 8 cm distal al acromion para tener mejor ángulo.", False, "Atraviesa directamente el trayecto del nervio axilar."),
                    ("El nervio axilar no pasa cerca de la región lateral del deltoides.", False, "Rodea el cuello quirúrgico humeral exactamente bajo el deltoides lateral."),
                    ("Colocarlo directamente atravesando la articulación acromioclavicular.", False, "Daña la articulación AC y no brinda ángulo subacromial lateral."),
                ]),
                preg(5, "Al crear un portal posteromedial en artroscopía de rodilla para extraer un cuerpo libre posterior, ¿en qué posición debe estar la rodilla para alejar la vena y el nervio safeno?", [
                    ("Flexionada a 90 grados (bajo visión directa y transiluminación).", True, "Correcto: la flexión a 90° deja caer el paquete safeno hacia posterior abriendo una ventana segura detrás del cóndilo medial."),
                    ("En hiperextensión completa de 0 grados.", False, "En extensión el paquete safeno se tensa y se acerca directamente al trayecto del portal."),
                    ("En rotación interna forzada con la rodilla extendida.", False, "No relaja ni desplaza hacia posterior el nervio safeno."),
                    ("Sin importar la flexión porque no hay nervios en la cara posteromedial.", False, "La lesión del nervio safeno es la complicación principal de este portal."),
                ]),
                preg(6, "Un paciente operado de artroscopía de hombro en posición de silla de playa sufre un deterioro neurológico cerebral postoperatorio. ¿Cuál es el error fisiopatológico clásico que debe prevenirse en esta posición?", [
                    ("Subestimar el gradiente hidrostático entre el brazalete en pierna/brazo y el cerebro, permitiendo hipotensión cerebral real (PAM cerebral <70 mmHg).", True, "Correcto: la diferencia de altura reduce ~7.5 mmHg por cada 10 cm, exigiendo calibración a nivel cerebral y evitar hipotensión agresiva."),
                    ("Exceso de peso de tracción colgando del brazo.", False, "La tracción longitudinal con polea pertenece a la posición en decúbito lateral."),
                    ("Lesión del nervio peroneo en la mesa.", False, "Ocurre típicamente en la pierna de apoyo en decúbito lateral."),
                    ("Condrolisis por solución salina isotónica fría.", False, "No causa lesión neurológica cerebral."),
                ]),
                preg(7, "Para inspeccionar completamente el compartimento lateral de la rodilla (menisco lateral y tendón del poplíteo) durante una artroscopía diagnóstica, ¿qué posición debes dar a la extremidad?", [
                    ("Posición en figura de '4' aplicando ligero estrés en varo.", True, "Correcto: abre ampliamente la interlínea lateral permitiendo examinar todo el cuerno posterior del menisco lateral sin dañar el cartílago."),
                    ("Estrés máximo en valgo con rodilla en extensión completa.", False, "Eso cierra el compartimento lateral y abre el medial."),
                    ("Hiperflexión máxima sin varo.", False, "Oculta el cuerno posterior lateral."),
                    ("Rotación externa forzada en extensión.", False, "Cierra el compartimento lateral."),
                ]),
                preg(8, "Al finalizar una artroscopía compleja de hombro con múltiples suturas, el equipo propone dejar un catéter intraarticular con bomba elastomérica de bupivacaína al 0.5% durante 48 horas para analgesia. ¿Por qué debes oponerte firmemente?", [
                    ("Por el altísimo riesgo demostrado de condrolisis glenohumeral catastrófica secundaria a condrotoxicidad directa de la bupivacaína en infusión continua.", True, "Correcto: las bombas intraarticulares de anestésicos locales (especialmente bupivacaína con epinefrina) destruyen los condrocitos causando pérdida total del cartílago en meses."),
                    ("Porque la bupivacaína disuelve las anclas de titanio.", False, "No disuelve el metal; destruye los condrocitos articulares."),
                    ("Porque provoca parálisis permanente del nervio cubital.", False, "El riesgo específico documentado es la condrolisis articular."),
                    ("No hay ningún problema y es el estándar mundial.", False, "Están formalmente proscritas en artroscopía articular."),
                ]),
            ],
            "caso": {
                "titulo": "Primera artroscopía diagnóstica de hombro con variante del labrum",
                "intro": "Asistes en la reparación artroscópica de un manguito rotador en un hombre de 54 años hipertenso controlado, colocado en posición de silla de playa bajo anestesia general más bloqueo interescalénico.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Al iniciar la cirugía el monitor muestra una presión arterial medida en la pantorrilla de 90/55 mmHg (PAM 67 mmHg) y el anestesiólogo pregunta si deseas hipotensión controlada más profunda para que sangre menos el espacio subacromial. ¿Qué respondes?",
                        "opciones": [
                            {"t": "NO bajar más la presión: por el gradiente hidrostático de la silla de playa, 67 mmHg en la pantorrilla equivale a <45 mmHg en el cerebro; solicitar calibrar la PAM a nivel cefálico >=70 mmHg y controlar sangrado con bomba adecuada y epinefrina diluida.", "ok": True, "next": "n2", "fb": "Exacto: proteger la perfusión cerebral está siempre por encima de tener un campo ligeramente más seco."},
                            {"t": "Pedir bajar la PAM de la pantorrilla a 50 mmHg para trabajar sin una gota de sangre.", "ok": False, "next": "n1", "fb": "Riesgo altísimo de evento vascular cerebral isquémico o pérdida visual irreversible."},
                            {"t": "Subir la presión de la bomba de líquido a 140 mmHg durante toda la cirugía.", "ok": False, "next": "n1", "fb": "Presiones excesivas provocan extravasación masiva al cuello y obstrucción de la vía aérea."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Al hacer el recorrido intraarticular encuentras el labrum anteroinferior intacto, pero entre la 1 y las 3 en punto no hay tejido labral y en su lugar corre un cordón fibroso grueso (LGHD) hacia la base del bíceps. Tu compañero residente sugiere poner dos anclas ahí para 'reparar el desgarro'. ¿Qué le explicas?",
                        "opciones": [
                            {"t": "Es un complejo de Buford (variante anatómica normal anterosuperior); jamás debe suturarse porque fija el LGHD y produce rigidez dolorosa severa en rotación externa.", "ok": True, "next": "n3", "fb": "Correcto: distinguir variantes normales anterosuperiores de lesiones reales anteroinferiores de Bankart evita secuelas iatrogénicas graves."},
                            {"t": "Tiene razón, cualquier hueco bajo el labrum superior siempre es un Bankart que debe cerrarse.", "ok": False, "next": "n2", "fb": "El Bankart se localiza en el cuadrante anteroinferior (3 a 6 en punto), no en el anterosuperior."},
                            {"t": "Debes cortar por completo el cordón fibroso con radiofrecuencia.", "ok": False, "next": "n2", "fb": "Seccionar el LGHD sano puede causar inestabilidad anterior iatrogénica."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Ahora pasas al espacio subacromial y necesitas colocar un portal lateral de trabajo. ¿Dónde lo ubicas para evitar una lesión nerviosa clásica?",
                        "opciones": [
                            {"t": "A 2–3 cm lateral al borde del acromion (nunca a >=5 cm distal) para mantener amplio margen de seguridad respecto al nervio axilar.", "ok": True, "next": "fin", "fb": "Excelente: respetar la regla de los 5 cm del nervio axilar protege la inervación del deltoides."},
                            {"t": "A 6 cm debajo del borde lateral del acromion para entrar desde muy abajo.", "ok": False, "next": "n3", "fb": "A 5–6 cm distal al acromion atraviesas directamente el tronco del nervio axilar."},
                            {"t": "Medial a la apófisis coracoides.", "ok": False, "next": "n3", "fb": "Pone en riesgo el nervio musculocutáneo y el plexo braquial."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: protegiste la perfusión cerebral en silla de playa, respetaste un complejo de Buford normal y ubicaste el portal lateral protegiendo el nervio axilar.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Arrancamos el bloque seis de Medicina Deportiva y Artroscopía Básica. Antes de suturar un menisco o reconstruir un ligamento cruzado, todo R2 debe dominar el arte y la seguridad del quirófano artroscópico: cómo mirar con un lente de treinta grados, qué nervios vigilar en rodilla y hombro, y qué variantes normales nunca debes tocar.",
                "puentes": [
                    "Empecemos por la física de la óptica de treinta grados, el respeto absoluto al cartílago y cómo evitar el efecto Bernoulli en la bomba de fluidos.",
                    "Pasemos a los portales de la rodilla y los tres peligros neurovasculares clásicos: safeno, infrarrotuliano y arteria poplítea.",
                    "Recorramos la rodilla completa en orden fijo de siete estaciones, sin olvidar la figura de cuatro ni la lesión en rampa posterior.",
                    "Cambiemos al hombro para comparar silla de playa frente a decúbito lateral y la vigilancia vital de la perfusión cerebral.",
                    "Revisemos los portales del hombro protegiendo el nervio axilar a cinco centímetros del acromion y el musculocutáneo medial a la coracoides.",
                    "Conozcamos las variantes anatómicas normales como el complejo de Buford que arruinan un hombro si las suturas por error.",
                    "Cerremos con las complicaciones evitables: vancomicina en injerto de LCA, radiofrecuencia siempre con flujo y prohibición de bombas de bupivacaína.",
                ],
                "cierre": "Excelente base artroscópica. Recuerda siempre: rota el poste de luz sin hacer palanca sobre el cartílago, corrige la PAM cerebral en silla de playa y jamás sutures un complejo de Buford. En la siguiente clase entramos a patología meniscal y lesión del ligamento cruzado anterior.",
            },
        },

        # =====================================================================
        # TEMA 2: Patología meniscal y lesión del ligamento cruzado anterior (LCA)
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-dep-menisco-lca",
            "titulo": "Patología meniscal y lesión del ligamento cruzado anterior (LCA)",
            "anio": "R2",
            "bloque": 6,
            "numero": 2,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Salvar el menisco, raíces meniscales y reconstrucción anatómica de LCA",
            "minutos": 18,
            "preguntaInicial": "Un futbolista de 21 años sufre rotura completa de LCA junto con una rotura vertical longitudinal en asa de balde en la zona roja-roja del menisco medial: ¿por qué debes SUTURAR el menisco en vez de resecarlo y por qué NO debes usar un aloinjerto de banco para su LCA?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "La rodilla deportiva ha vivido dos revoluciones basadas en evidencia en los últimos quince años: el lema mundial 'Save the Meniscus' (preservar y reparar siempre que la biología lo permita, incluidas las raíces meniscales) y la reconstrucción verdaderamente anatómica del ligamento cruzado anterior con criterios objetivos de retorno al deporte no antes de los nueve meses.",
                "secciones": [
                    {
                        "titulo": "Anatomía funcional del menisco, vascularización y filosofía 'Save the Meniscus'",
                        "rotulos": [
                            "Fibras circunferenciales ('hoop stresses') y zonas vasculares roja, roja-blanca y blanca",
                            "Morfología de desgarros: asa de balde, radial, horizontal, complejo y raíz meniscal",
                            "Por qué una rotura de raíz meniscal equivale a una meniscectomía total",
                        ],
                        "puntos": [
                            "Los meniscos medial (forma de C, menos móvil, firmemente unido al ligamento colateral medial profundo y por ello más propenso a desgarrarse) y lateral (forma de O, más móvil y responsable de absorber hasta el 70% de la carga del compartimento lateral) son amortiguadores fibrocartilaginosos esenciales. Su arquitectura de fibras de colágeno tipo I dispuestas circunferencialmente convierte la carga axial vertical de la rodilla en tensión circunferencial en aro ('hoop stresses'), aumentando el área de contacto y protegiendo el cartílago articular. La irrigación arterial proviene del plexo capilar perimeniscal periférico y divide el menisco en tres zonas pronósticas: zona roja-roja (tercio periférico vascularizado con altísimo potencial de cicatrización), zona roja-blanca (tercio medio con potencial intermedio) y zona blanca-blanca (tercio interno avascular nutrido por difusión sinovial).",
                            "Según su geometría en la resonancia magnética y artroscopía, los desgarros se clasifican en verticales longitudinales (cuando se desplazan hacia la escotadura intercondílea forman la clásica 'rotura en asa de balde' con bloqueo mecánico de la extensión y signo del 'doble LCP' en RM sagital), radiales (cortan perpendicularmente las fibras circunferenciales anulando la tensión en aro), horizontales/degenerativos (típicos de adultos >45–50 años), complejos y desgarros de la RAÍZ MENISCAL posterior.",
                            "Una rotura completa de la raíz posterior del menisco medial (a menudo en mujeres >50 años que sienten un 'pop' doloroso posterior al ponerse en cuclillas; visible en RM como 'signo del fantasma' en el corte sagital más extrusión meniscal >3 mm en el coronal) rompe el anclaje del aro circunferencial y eleva las presiones de contacto tibiofemoral exactamente igual que una meniscectomía total, precipitando osteonecrosis subcondral espontánea (SIFK) y artrosis rápida en 2 a 3 años si no se repara mediante reinserción transtibial.",
                        ],
                        "figura": fig_svg("r2-dep-menisco-lca", "Zonas vasculares meniscales, desgarros de raíz y principios modernos de reconstrucción anatómica del LCA."),
                    },
                    {
                        "titulo": "Sutura meniscal frente a meniscectomía parcial y seguridad neurovascular",
                        "rotulos": [
                            "Indicaciones de reparación meniscal y el efecto biológico del LCA concomitante",
                            "Técnicas de sutura: todo-dentro, dentro-fuera y fuera-dentro",
                            "Manejo conservador de los desgarros meniscales degenerativos (ensayo FIDELITY)",
                        ],
                        "puntos": [
                            "La filosofía actual exige intentar la REPARACIÓN MENISCAL en todo paciente joven o activo con tejido de buena calidad en zona roja-roja o roja-blanca (roturas verticales longitudinales, asas de balde reducibles, roturas en rampa, roturas de raíz sin artrosis avanzada Kellgren-Lawrence 0–2 y radiales completas). Un dato biológico fascinante es que las suturas meniscales realizadas simultáneamente durante una reconstrucción de LCA cicatrizan hasta en el 85–90% (frente a ~70% aisladas) porque el sangrado de los túneles óseos libera células madre y factores de crecimiento dentro de la articulación.",
                            "Domina las tres técnicas de sutura y sus riesgos anatómicos: la técnica TODO-DENTRO ('all-inside' con dispositivos de anclaje extracapsular) es rápida e ideal para el cuerno posterior, pero detrás del cuerno posterior del menisco LATERAL exige controlar con milimétrica profundidad la penetración (<=14–16 mm) para no perforar la ARTERIA POPLÍTEA; la técnica DENTRO-FUERA ('inside-out' con agujas flexibles recuperadas por mini-incisión posteromedial o posterolateral) sigue siendo el estándar biomecánico en asas de balde largas —en el lado medial la incisión pasa detrás del LCM y delante del gastrocnemio medial protegiendo el nervio safeno, y en el lado lateral pasa anterior al tendón del bíceps femoral protegiendo el nervio peroneo común—; y la técnica FUERA-DENTRO ('outside-in') es ideal para el cuerno anterior.",
                            "En el polo opuesto, en adultos mayores de 45–50 años con desgarros meniscales DEGENERATIVOS horizontales o complejos sin bloqueo mecánico verdadero, ensayos clínicos doble ciego emblemáticos (como FIDELITY en NEJM) demostraron que la meniscectomía parcial artroscópica NO supera a la cirugía simulada ni a la fisioterapia estructurada y sí acelera la artrosis. Por tanto, el manejo inicial del menisco degenerativo es fisioterapia y analgesia, reservando la meniscectomía parcial conservadora solo para síntomas mecánicos refractarios o colgajos inestables en zona blanca-blanca avascular.",
                        ],
                        "figura": fig_png("bases-nb3-artroscopia-rodilla", "Integridad del menisco medial y lateral y técnicas seguras de sutura protegiendo estructuras neurovasculares posteriores."),
                    },
                    {
                        "titulo": "Lesión del ligamento cruzado anterior (LCA): anatomía, mecanismo y diagnóstico",
                        "rotulos": [
                            "Haces anteromedial (AM) y posterolateral (PL) y mecanismo sin contacto",
                            "Exploración física de oro: Lachman, cajón anterior y pivot-shift",
                            "Signos radiográficos y de RM: fractura de Segond y edema óseo en pivote",
                        ],
                        "puntos": [
                            "El ligamento cruzado anterior (LCA) nace en la cara medial del cóndilo femoral lateral (detrás de la cresta intercondílea lateral o 'cresta del residente') y se inserta en la espina tibial anterior justo lateral a la espina medial. Funcionalmente se organiza en dos haces sinérgicos: el haz ANTEROMEDIAL (AM, más tenso en flexión, principal freno a la traslación tibial anterior) y el haz POSTEROLATERAL (PL, más tenso cerca de la extensión, principal controlador de la estabilidad rotacional). Más del 70% de las roturas ocurren SIN CONTACTO físico durante un cambio brusco de dirección, desaceleración o aterrizaje de un salto con valgo dinámico y rotación interna de la rodilla (4 a 6 veces más frecuente en mujeres atletas por factores neuromusculares, hormonales y anatómicos).",
                            "Clínicamente el atleta refiere un 'pop' audible inmediato, incapacidad para seguir jugando y hemartrosis tensa rápida en las primeras 2 a 6 horas (en >70% de las hemartrosis traumáticas agudas de rodilla existe lesión de LCA). En la exploración física, la PRUEBA DE LACHMAN (traslación anterior de la tibia con la rodilla a 20–30° de flexión evaluando desplazamiento y calidad del tope final firme vs blando) es la maniobra MÁS SENSIBLE (>85–90%), mientras que el PIVOT-SHIFT (estrés en valgo y rotación interna pasando de extensión a flexión, reproduciendo la subluxación y reducción brusca de la meseta tibial lateral a 20–30°) es la maniobra MÁS ESPECÍFICA (>95%) para inestabilidad rotatoria (aunque en fase aguda dolorosa suele requerir exploración bajo anestesia).",
                            "Antes de la resonancia magnética revisa bien la radiografía simple buscando la FRACTURA DE SEGOND (pequeña avulsión cortical vertical del margen anterolateral de la meseta tibial producida por el complejo anterolateral/cápsula): es prácticamente 100% patognomónica de rotura de LCA. En la RM (sensibilidad >95%), además de la discontinuidad fibrilar del LCA, busca el característico patrón de 'contusión ósea en pivote' (edema óseo en la parte central del cóndilo femoral lateral y el margen posterolateral de la meseta tibial) y descarta siempre lesiones asociadas de meniscos, cartílago y esquina posterolateral.",
                        ],
                        "figura": fig_svg("r2-dep-menisco-lca", "Correlación clínica-radiológica del LCA: Lachman, pivot-shift, fractura de Segond y selección de injerto."),
                        "ejercicio": {
                            "pregunta": "Un joven de 22 años cae jugando baloncesto sin contacto y llega con hemartrosis tensa. La radiografía AP de rodilla muestra una pequeña esquirla ósea avulsionada del margen lateral de la meseta tibial proximal. ¿Cómo se llama esa lesión y qué estructura intrarticular está rota con casi 100% de seguridad?",
                            "respuesta": "Fractura de Segond (avulsión del complejo capsular anterolateral), que es patognomónica de rotura completa del ligamento cruzado anterior (LCA).",
                        },
                    },
                    {
                        "titulo": "Indicación quirúrgica, momento ideal y selección racional del injerto de LCA",
                        "rotulos": [
                            "Quien requiere reconstrucción frente a manejo no quirúrgico ('copers')",
                            "Prehabilitación obligatoria antes de operar (extensión completa y rodilla fría)",
                            "Comparación de injertos: HTH, isquiotibiales, cuádriceps y prohibición del aloinjerto en jóvenes",
                        ],
                        "puntos": [
                            "La indicación de reconstrucción quirúrgica del LCA no depende únicamente de la edad cronológica, sino de la demanda funcional (deportes de pivote, corte y giro como futbol, basquetbol o esquí), episodios recurrentes de inestabilidad ('fallo' o giving way) y lesiones meniscales reparables concomitantes (en las que estabilizar el LCA protege directamente el menisco suturado). Pacientes mayores con actividad lineal de bajo impacto (caminar, ciclismo, natación) y sin fallos funcionales pueden evolucionar muy bien con rehabilitación neuromuscular intensiva (como mostró el ensayo KANON).",
                            "Un error técnico clásico es operar una rodilla aguda inflamada, rígida y sin extensión completa a los 3 días de la lesión: operar con pérdida de extensión y derrame severo dispara el riesgo de ARTROFIBROSIS postoperatoria. Salvo en asas de balde bloqueadas irreductibles o luxaciones multiligamentarias, realiza 2 a 4 semanas de 'prehabilitación' hasta lograr tres metas: rodilla desinflamada ('fría'), extensión completa simétrica (0° o hiperextensión simétrica) y buen control activo del cuádriceps.",
                            "Elige el injerto individualizando al paciente: 1) Autoinjerto HUESO-TENDÓN-HUESO (HTH rotuliano): consolidación hueso-hueso más rápida (6–8 sem) y menor tasa histórica de re-rotura en atletas jóvenes de deportes de contacto, pero mayor dolor anterior de rodilla/al arrodillarse y riesgo bajo de fractura rotuliana; 2) Autoinjerto de ISQUIOTIBIALES (semitendinoso y grácil cuádruple/quíntuple, diámetro ideal >=8 mm): mínima morbilidad anterior y cicatriz pequeña, pero integración tendón-hueso más lenta (8–12 sem), debilidad de flexión profunda y ligeramente mayor tasa de laxitud/re-rotura en mujeres jóvenes hiperlaxas; 3) Autoinjerto de TENDÓN CUADRICIPITAL (con o sin pastilla ósea): gran calibre y menor dolor anterior que HTH, hoy en rápido auge; y 4) ALOINJERTO (banco de tejidos): excelente en pacientes >40 años o reconstrucciones multiligamentarias/revisiones, pero CONTRAINDICADO como primera opción en atletas jóvenes (<25 años) por tasas de re-rotura de 3 a 4 veces mayores (hasta 25–35%).",
                        ],
                        "figura": fig_png("bases-nb3-tendon-entesis", "Biomecánica e integración biológica de los distintos injertos tendinosos y hueso-tendón-hueso en reconstrucción ligamentaria."),
                    },
                    {
                        "titulo": "Técnica anatómica moderna del LCA y tenodesis extraarticular lateral (LET)",
                        "rotulos": [
                            "Túnel femoral anatómico (portal anteromedial) frente al error transtibial vertical",
                            "Causa número uno de fracaso técnico del LCA y control de la 'cresta del residente'",
                            "Cuándo añadir refuerzo anterolateral (Lemaire / ALL) según el ensayo STABILITY",
                        ],
                        "puntos": [
                            "La causa técnica número uno de fracaso de una reconstrucción primaria de LCA es la malposición del túnel femoral (demasiado anterior o demasiado vertical 'en las 12 en punto', típico de la antigua técnica transtibial rígida), que deja una rodilla estable en cajón anterior pero con inestabilidad rotatoria persistente (pivot-shift positivo). La técnica moderna perfora el túnel femoral de forma INDEPENDIENTE a través de un portal anteromedial accesorio bajo con la rodilla en hiperflexión (>120°), ubicando la huella anatómica detrás de la cresta intercondílea lateral ('cresta del residente') con al menos 1–2 mm de pared posterior intacta ('no blow-out').",
                            "El túnel tibial se centra en la huella anatómica nativa alineado con el borde posterior del cuerno anterior del menisco lateral (evitando colocarlo demasiado anterior, lo cual produce choque contra el techo de la escotadura —'notch impingement'— y pérdida dolorosa de extensión, o formación de lesión cíclope fibrosa anterior).",
                            "En atletas jóvenes de altísimo riesgo de re-rotura (<25 años en deportes de pivote con pivot-shift grado III, hiperlaxitud ligamentaria generalizada, genu recurvatum >10°, pendiente tibial posterior exagerada >12° o cirugía de revisión), el gran ensayo clínico multicéntrico STABILITY (AJSM 2020) demostró que añadir una TENODESIS EXTRAARTICULAR LATERAL (técnica de Lemaire modificada usando una tira de banda iliotibial pasada bajo el LCL) junto con el LCA redujo en más de un 60% la tasa de re-rotura del injerto y el pivot-shift residual.",
                        ],
                        "figura": fig_svg("r2-dep-menisco-lca", "Ubicación anatómica de túneles y criterio basado en el ensayo STABILITY para añadir refuerzo lateral (LET)."),
                    },
                    {
                        "titulo": "Rehabilitación post-LCA, complicaciones y criterios objetivos de retorno deportivo",
                        "rotulos": [
                            "Prioridad semana 1: extensión completa a 0° y activación del cuádriceps",
                            "Lesión cíclope, rigidez y prevención de artritis séptica con vancomicina",
                            "Regla de los >=9 meses + Índice de Simetría de Miembros (LSI >=90%)",
                        ],
                        "puntos": [
                            "Desde el primer día postoperatorio de un LCA (salvo si una sutura meniscal radial/raíz restringe carga o flexión >90° temporalmente), las dos prioridades absolutas son lograr EXTENSIÓN COMPLETA SIMÉTRICA A 0° (almohada bajo el talón, jamás bajo la rodilla) y despertar la contracción activa del cuádriceps evitando la inhibición artrogénica. El fortalecimiento inicial prioriza ejercicios de cadena cinética cerrada que minimizan la cizalla anterior sobre el injerto en fase de 'ligamentización'.",
                            "Si un paciente pierde los últimos 10–15 grados de extensión con un tope firme doloroso anterior a los 3–6 meses post-LCA, sospecha una LESIÓN CÍCLOPE (nódulo fibrovascular anterior al túnel tibial que se atrapa en el techo intercondíleo al extender), confirmable por RM y resuelta con resección artroscópica rápida. Recuerda también envolver sistemáticamente el injerto en gasa con vancomicina (5 mg/mL) durante la cirugía para casi erradicar el riesgo de artritis séptica.",
                            "La evidencia moderna (Grindem y cols., BJSM) demostró que volver a deportes de pivote ANTES de los 9 meses multiplica drásticamente la tasa de re-rotura (cada mes adicional de maduración hasta los 9 meses reduce el riesgo un ~50%). Por ello, el alta deportiva exige cumplir simultáneamente TRES pilares: 1) tiempo biológico mínimo >=9 meses (9–12 meses en adolescentes); 2) Índice de Simetría de Miembros (LSI) >=90% en fuerza isocinética de cuádriceps e isquiotibiales y batería de saltos (single hop, triple hop, crossover hop) con aterrizaje sin valgo dinámico; y 3) preparación psicológica evaluada con escalas como ACL-RSI.",
                        ],
                        "figura": fig_svg("r2-dep-retorno-deporte", "Criterios objetivos combinados de tiempo (>=9 meses), fuerza/saltos (LSI >=90%) y preparación psicológica para retorno tras LCA."),
                    },
                    {
                        "titulo": "Lesión de LCA en niños con fisis abiertas y prevención neuromuscular",
                        "rotulos": [
                            "Por qué ya NO se 'espera a que crezca' en el niño con LCA roto",
                            "Técnicas respetuosas de la fisis: transfisaria all-epiphyseal y transfisaria de tejido blando",
                            "Programas preventivos FIFA 11+ y reducción del 40–50% de roturas",
                        ],
                        "puntos": [
                            "Antiguamente se difería la cirugía de LCA en niños hasta el cierre de las fisis por miedo al arresto fisario; hoy sabemos que dejar un niño activo inestable durante dos años provoca roturas meniscales irreparables y daño condral precoz en más del 50–70% de los casos. En niños muy pequeños con >3–4 años de crecimiento se realizan técnicas totalmente epifisarias ('all-epiphyseal') o extrafisarias de Micheli-Kocher (banda iliotibial) sin cruzar ninguna fisis; en adolescentes cercanos al cierre se utilizan túneles transfisarios verticales centrales rellenados únicamente con tejido blando (isquiotibiales, jamás pastillas óseas ni tornillos cruzando la fisis).",
                            "En el consultorio y club deportivo promueve activamente programas neuromusculares validados como FIFA 11+ (15 minutos de calentamiento con control del valgo dinámico, aterrizajes suaves en flexión, ejercicios nórdicos de isquiotibiales y estabilidad de core), que han demostrado en ensayos aleatorizados disminuir entre 40% y 50% las roturas de LCA y esguinces graves de tobillo.",
                            "Dominar la dupla menisco-LCA protege no solo la temporada deportiva actual del paciente, sino la salud articular de su rodilla durante los próximos cuarenta años.",
                        ],
                        "figura": fig_svg("r2-dep-retorno-deporte", "Prevención neuromuscular primaria (FIFA 11+) y rehabilitación basada en criterios funcionales objetivos."),
                    },
                ],
                "guias": [
                    {"nombre": "AAOS Clinical Practice Guideline — Management of Anterior Cruciate Ligament Injuries", "anio": 2022, "url": "https://www.aaos.org/quality/quality-programs/lower-extremity-programs/"},
                    {"nombre": "Getgood AMJ et al. — Lateral Extra-articular Tenodesis Reduces Failure of Hamstring Tendon Autograft ACL Reconstruction (STABILITY Trial, AJSM)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31940222/"},
                    {"nombre": "Sihvonen R et al. — Arthroscopic Partial Meniscectomy versus Sham Surgery for a Degenerative Meniscal Tear (FIDELITY Trial, NEJM)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/24369076/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuál es la función mecánica de las fibras circunferenciales meniscales ('hoop stresses')?", "Convierten la carga axial vertical de la rodilla en tensión circunferencial en aro, distribuyendo la carga y protegiendo el cartílago articular."),
                card(2, "¿Por qué una rotura completa de la raíz posterior del menisco medial es una lesión grave y cuál es su signo en RM?", "Anula las fuerzas en aro equivaliendo biomecánicamente a una meniscectomía total (artrosis acelerada); en RM sagital produce el 'signo del fantasma' y extrusión >3 mm en coronal."),
                card(3, "¿Qué demostró el ensayo aleatorizado FIDELITY (NEJM) sobre los desgarros meniscales degenerativos sin bloqueo?", "Que la meniscectomía parcial artroscópica NO es superior a cirugía simulada ni a fisioterapia en desgarros degenerativos sin bloqueo mecánico verdadero."),
                card(4, "¿Por qué las suturas meniscales cicatrizan mejor cuando se realizan junto a una reconstrucción de LCA?", "Porque el sangrado proveniente de los túneles óseos del LCA aporta células madre mesenquimales y factores de crecimiento al sitio de reparación (~85–90% de éxito)."),
                card(5, "¿Qué maniobra clínica es la más SENSIBLE y cuál la más ESPECÍFICA para diagnosticar rotura del LCA?", "Lachman (a 20–30° de flexión) es la más SENSIBLE (>85–90%); Pivot-shift es la más ESPECÍFICA (>95%) para inestabilidad rotatoria."),
                card(6, "¿Qué es la fractura de Segond y cuál es su significado diagnóstico?", "Avulsión cortical del margen anterolateral de la meseta tibial proximal (complejo capsular anterolateral), patognomónica (>95–100%) de rotura del LCA."),
                card(7, "¿Qué dos metas obligatorias debe cumplir la rodilla en 'prehabilitación' antes de operar un LCA agudo para evitar artrofibrosis?", "Rodilla desinflamada ('fría') y recuperación de la extensión completa simétrica (0°) con buena activación del cuádriceps."),
                card(8, "¿Por qué está contraindicado usar aloinjerto de banco como primera opción en un atleta joven (<25 años) con rotura primaria de LCA?", "Porque presenta una tasa de re-rotura de 3 a 4 veces mayor (hasta 25–35%) comparado con los autoinjertos (HTH, cuádriceps o isquiotibiales)."),
                card(9, "¿Cuál es la causa técnica quirúrgica número uno de fracaso en reconstrucción de LCA?", "Malposición del túnel femoral (demasiado anterior o demasiado vertical 'a las 12', frecuente en técnicas transtibiales no anatómicas)."),
                card(10, "¿Qué demostró el ensayo clínico STABILITY (2020) en atletas jóvenes de alto riesgo con rotura de LCA?", "Añadir una tenodesis extraarticular lateral (Lemaire modificada) a la reconstrucción de LCA con isquiotibiales redujo en >60% las re-roturas y el pivot-shift residual."),
                card(11, "¿Qué es una 'lesión cíclope' tras cirugía de LCA y cómo se manifiesta?", "Nódulo fibrovascular anterior al túnel tibial que provoca pérdida dolorosa de los últimos 10–15° de extensión terminal; se resuelve con resección artroscópica."),
                card(12, "¿Cuáles son los criterios mínimos actuales de tiempo y simetría funcional para autorizar el retorno a deportes de pivote tras LCA?", "Mínimo >=9 meses postoperatorios + Índice de Simetría de Miembros (LSI) >=90% en fuerza y saltos + adecuada preparación psicológica (ACL-RSI)."),
            ],
            "preguntas": [
                preg(1, "Un futbolista de 20 años sufre rotura completa de LCA y un desgarro vertical longitudinal en asa de balde de 2.5 cm en la zona roja-roja del menisco medial. ¿Cuál es la conducta quirúrgica óptima?", [
                    ("Reconstrucción anatómica del LCA con autoinjerto (HTH, cuádriceps o isquiotibiales) combinada con reducción y SUTURA MENISCAL estable.", True, "Correcto: la zona roja-roja es vascularizada, el paciente es joven y la reconstrucción simultánea del LCA potencia la cicatrización del menisco suturado."),
                    ("Meniscectomía subtotal del menisco medial y reconstrucción de LCA con aloinjerto irradiado.", False, "La meniscectomía en un joven causa artrosis precoz y el aloinjerto tiene 3–4× mayor re-rotura en <25 años."),
                    ("Dejar el asa de balde bloqueada y manejar con fisioterapia 6 meses.", False, "Un asa de balde desplazada bloquea la extensión, daña el cartílago y requiere reducción/sutura temprana."),
                    ("Meniscectomía aislada sin reconstruir el LCA.", False, "Condena a inestabilidad continua y artrosis acelerada."),
                ]),
                preg(2, "Una mujer activa de 53 años sin artrosis radiográfica (Kellgren-Lawrence 1) siente un 'pop' agudo en la cara posterior de la rodilla medial al agacharse. La RM muestra ausencia de imagen del cuerno posterior en el plano sagital ('signo del fantasma') y extrusión medial de 4.5 mm. ¿Qué lesión presenta y cuál es su tratamiento recomendado?", [
                    ("Rotura completa de la raíz posterior del menisco medial; reparación artroscópica mediante reinserción transtibial para restaurar las tensiones en aro.", True, "Correcto: sin reparar la raíz, la sobrecarga equivale a una meniscectomía total y desencadena artrosis acelerada o fractura subcondral por insuficiencia."),
                    ("Desgarro horizontal degenerativo inocuo; meniscectomía parcial inmediata.", False, "Resecar una rotura de raíz empeora aún más la pérdida de tensión circunferencial."),
                    ("Quiste de Baker roto sin patología meniscal.", False, "El signo del fantasma y la extrusión >3 mm son patognomónicos de rotura de raíz."),
                    ("Rotura aislada del ligamento cruzado posterior.", False, "La lesión descrita afecta la inserción posterior del menisco medial."),
                ]),
                preg(3, "Un paciente de 58 años consulta por dolor medial crónico de 4 meses sin episodios de bloqueo mecánico verdadero. La RM muestra un desgarro horizontal degenerativo del menisco medial con cambios leves de condromalacia. Según el ensayo clínico FIDELITY, ¿cuál es el tratamiento de primera línea?", [
                    ("Fisioterapia estructurada (fortalecimiento de cuádriceps y cadera), control de peso y analgesia, evitando cirugía artroscópica inicial.", True, "Correcto: FIDELITY demostró que la meniscectomía parcial en desgarros degenerativos sin bloqueo no supera a la cirugía simulada ni a la rehabilitación."),
                    ("Meniscectomía parcial artroscópica urgente la próxima semana.", False, "Sin beneficio superior demostrado sobre fisioterapia en desgarros degenerativos sin bloqueo."),
                    ("Sutura meniscal de todo el cuerpo degenerado.", False, "El tejido degenerativo avascular de un paciente de 58 años tiene pésima tasa de cicatrización."),
                    ("Prótesis total de rodilla inmediata.", False, "Injustificada ante cambios condrales leves sin artrosis avanzada."),
                ]),
                preg(4, "Durante una sutura meniscal del cuerno posterior del menisco LATERAL con dispositivo todo-dentro ('all-inside'), ¿qué estructura vital corre mayor peligro si la aguja penetra demasiado profundamente la cápsula posterior?", [
                    ("La arteria poplítea.", True, "Correcto: la arteria poplítea se sitúa a milímetros por detrás del cuerno posterior del menisco lateral; limitar la profundidad a <=14–16 mm es crucial."),
                    ("El nervio femoral.", False, "El nervio femoral termina en el muslo proximal/medio."),
                    ("La vena safena mayor.", False, "Se sitúa en la cara posteromedial de la rodilla."),
                    ("El ligamento rotuliano.", False, "Está en la cara anterior de la rodilla."),
                ]),
                preg(5, "Una jugadora universitaria de futbol de 19 años con hiperlaxitud ligamentaria generalizada, genu recurvatum de 12° y pivot-shift grado III sufre rotura completa de LCA. Decides reconstruir con autoinjerto de isquiotibiales. Según el ensayo aleatorizado STABILITY, ¿qué gesto adicional reduce >60% el riesgo de re-rotura?", [
                    ("Añadir una tenodesis extraarticular lateral (LET / procedimiento de Lemaire modificado con banda iliotibial).", True, "Correcto: en pacientes <25 años de alto riesgo con pivot-shift elevado o hiperlaxitud, LET reduce drásticamente el fracaso del injerto."),
                    ("Sustituir el autoinjerto por aloinjerto de tendón de Aquiles.", False, "Elevaría drásticamente la tasa de re-rotura en una atleta de 19 años."),
                    ("Perforar el túnel femoral en posición vertical alta 'a las 12 en punto'.", False, "Aumenta la inestabilidad rotatoria y el pivot-shift residual."),
                    ("Autorizar regreso a partidos oficiales a los 4 meses.", False, "Antes de 9 meses el riesgo de re-rotura se multiplica."),
                ]),
                preg(6, "Cuatro meses después de una reconstrucción de LCA aparentemente bien realizada, el paciente desarrolla un tope firme doloroso anterior que le impide los últimos 12 grados de extensión terminal con un chasquido al intentar estirar la rodilla. ¿Cuál es la causa más probable?", [
                    ("Lesión cíclope (nódulo fibrovascular anterior al injerto en la escotadura intercondílea).", True, "Correcto: el síndrome cíclope bloquea mecánicamente la extensión terminal y se resuelve limpiamente con resección artroscópica."),
                    ("Re-rotura completa del injerto con inestabilidad severa.", False, "La re-rotura causa laxitud y fallos, no bloqueo firme de la extensión terminal."),
                    ("Fractura de Segond aguda.", False, "Ocurre en el trauma inicial del LCA."),
                    ("Rotura aislada del ligamento colateral medial.", False, "No causa bloqueo mecánico anterior de extensión terminal."),
                ]),
                preg(7, "Un paciente sufre rotura aguda de LCA hace 4 días y presenta derrame abundante, dolor y flexión limitada con déficit de extensión de 15 grados (sin asa de balde bloqueada en RM). ¿Cuál es el momento óptimo para operar el LCA?", [
                    ("Diferir la cirugía 2 a 4 semanas haciendo prehabilitación hasta desinflamar la rodilla y recuperar extensión completa a 0° y activación del cuádriceps.", True, "Correcto: operar una rodilla aguda inflamada y con déficit de extensión eleva fuertemente la artrofibrosis postoperatoria."),
                    ("Operarlo hoy de emergencia para no perder el coágulo.", False, "Aumenta el riesgo de artrofibrosis severa."),
                    ("Esperar exactamente 2 años antes de evaluar cirugía.", False, "Retrasar años expone a lesiones meniscales secundarias por episodios repetidos de fallo."),
                    ("Inmovilizar en yeso largo en 30° de flexión durante 6 semanas antes de operar.", False, "Empeoraría dramáticamente la rigidez en flexión."),
                ]),
                preg(8, "Un futbolista operado de LCA cumple 6 meses postoperatorios, se siente muy bien y pide autorización para volver a jugar partidos competitivos la próxima semana. ¿Cuál es la respuesta basada en evidencia?", [
                    ("Aún NO autorizar deportes de pivote competitivo: esperar mínimo >=9 meses y aprobar la batería funcional con simetría (LSI) >=90% en fuerza y saltos + evaluación psicológica.", True, "Correcto: retornar antes de los 9 meses o con déficit de fuerza/simetría eleva dramáticamente el riesgo de re-rotura del injerto o lesión del LCA contralateral."),
                    ("Autorizarlo de inmediato porque a los 6 meses el injerto ya alcanzó su madurez máxima.", False, "La remodelación biológica y neuromuscular continúa activamente hasta los 9–12 meses."),
                    ("Prohibirle todo deporte de por vida.", False, "Con rehabilitación y criterios objetivos, la mayoría regresan con seguridad."),
                    ("Dar el alta únicamente basándose en que no tiene dolor al caminar.", False, "Caminar sin dolor no predice en absoluto la capacidad de absorber fuerzas de corte y giro."),
                ]),
            ],
            "caso": {
                "titulo": "Futbolista de 21 años con rodilla bloqueada y hemartrosis aguda",
                "intro": "Un universitario de 21 años gira bruscamente con el pie fijo jugando futbol, escucha un 'pop' seco y sufre hemartrosis rápida. Llega al día siguiente sin poder extender por completo la rodilla (bloqueo elástico a -15°).",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La RM urgente confirma rotura completa de LCA más una rotura vertical longitudinal en asa de balde del menisco medial desplazada dentro de la escotadura intercondílea ('signo del doble LCP') en zona roja-roja. ¿Cómo cambia el asa de balde bloqueada tu calendario quirúrgico?",
                        "opciones": [
                            {"t": "A diferencia de un LCA aislado que espera prehabilitación, una rotura en asa de balde desplazada y bloqueada amerita cirugía temprana (1–2 semanas) para reducir y suturar el menisco antes de que se deforme o necrose, reconstruyendo idealmente el LCA en el mismo tiempo si la rodilla se desinflama rápido.", "ok": True, "next": "n2", "fb": "Exacto: el asa de balde desplazada en un joven es una urgencia relativa de preservación meniscal."},
                            {"t": "Esperar 3 meses con la rodilla trabada para hacer prehabilitación.", "ok": False, "next": "n1", "fb": "Un menisco luxado 3 meses pierde su forma, sufre maceración y se vuelve irreparable además de dañar el cartílago."},
                            {"t": "Resecar todo el menisco medial para que extienda rápido y no tocar el LCA.", "ok": False, "next": "n1", "fb": "Sacrificar un menisco medial entero en zona roja-roja a los 21 años garantiza artrosis grave antes de los 35 años."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "A los 10 días la rodilla está controlada; entras a quirófano, reduces anatómicamente el asa de balde y la estabilizas sólidamente con sutura dentro-fuera / todo-dentro. Ahora debes elegir el injerto para su LCA. ¿Cuál eliges?",
                        "opciones": [
                            {"t": "Un AUTOINJERTO (HTH rotuliano, cuádriceps o isquiotibiales >=8 mm envuelto en vancomicina) perforando túnel femoral anatómico independiente por portal anteromedial (valorando LET si pivot-shift grado III).", "ok": True, "next": "n3", "fb": "Correcto: los autoinjertos ofrecen la menor tasa de re-rotura en atletas de 21 años y la técnica anatómica restaura la estabilidad rotatoria."},
                            {"t": "Aloinjerto de tendón tibial anterior irradiado para ahorrar 15 minutos de quirófano.", "ok": False, "next": "n2", "fb": "Los aloinjertos fracasan 3 a 4 veces más en deportistas menores de 25 años."},
                            {"t": "No reconstruir el LCA para no lastimar los túneles.", "ok": False, "next": "n2", "fb": "Una sutura meniscal en una rodilla con LCA roto inestable tiene altísima tasa de fracaso; estabilizar el LCA la protege."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "La cirugía salió impecable. ¿Qué objetivo es prioritario en el postoperatorio inmediato y cuándo podrá volver a jugar futbol competitivo?",
                        "opciones": [
                            {"t": "Priorizar extensión completa a 0° desde el día uno (respetando la limitación temporal de flexión profunda/carga que requiera la sutura meniscal) y autorizar futbol competitivo solo a partir de >=9 meses tras aprobar LSI >=90% en fuerza y saltos.", "ok": True, "next": "fin", "fb": "Excelente: proteges la sutura meniscal, previenes la pérdida de extensión y aseguras un retorno seguro sin re-rotura."},
                            {"t": "Colocar una almohada debajo de la rodilla en 30° de flexión durante 4 semanas para que descanse cómoda.", "ok": False, "next": "n3", "fb": "Poner almohada bajo la rodilla produce contractura fija en flexión; la almohada va siempre bajo el talón."},
                            {"t": "Autorizar partidos oficiales a los 5 meses si ya trota sin dolor.", "ok": False, "next": "n3", "fb": "El regreso antes de 9 meses y sin LSI >=90% dispara el riesgo de nueva rotura."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: reconociste la prioridad del asa de balde bloqueada, salvaste el menisco en zona roja-roja, elegiste autoinjerto anatómico para el LCA y aplicaste criterios objetivos de retorno deportivo.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos hoy de la pareja más famosa de la medicina deportiva: los meniscos y el ligamento cruzado anterior. Si algo quiero que te lleves grabado de esta clase es que el menisco se salva siempre que la biología lo permita, que el LCA se reconstruye de forma verdaderamente anatómica con autoinjerto en jóvenes y que el regreso al deporte nunca se da antes de nueve meses ni sin pruebas objetivas.",
                "puentes": [
                    "Empecemos por las tensiones en aro del menisco, las tres zonas vasculares y por qué una rotura de raíz equivale a perder todo el menisco.",
                    "Pasemos al quirófano meniscal: indicaciones de sutura, riesgos neurovasculares de cada técnica y el mensaje del ensayo FIDELITY en desgarros degenerativos.",
                    "Entremos al ligamento cruzado anterior: mecanismo sin contacto, Lachman frente a pivot-shift y la firma patognomónica de la fractura de Segond.",
                    "Revisemos cuándo operar, por qué la prehabilitación previene la artrofibrosis y cómo comparar HTH, isquiotibiales, cuádriceps y aloinjerto.",
                    "Veamos los secretos técnicos del túnel femoral anatómico y cuándo sumar una tenodesis extraarticular lateral según el ensayo STABILITY.",
                    "Analicemos la rehabilitación desde el día uno, la lesión cíclope y los criterios objetivos de retorno a los nueve meses.",
                    "Cerremos con el LCA en niños con fisis abiertas y el impacto real de los programas preventivos como FIFA once más.",
                ],
                "cierre": "Excelente dominio de menisco y LCA. Recuerda siempre: repara las raíces y asas de balde, jamás uses aloinjerto primario en un joven de 20 años, busca extensión completa desde el día uno y exige nueve meses más LSI del noventa por ciento antes del regreso competitivo. En la próxima clase abordaremos inestabilidad patelofemoral y lesiones condrales.",
            },
        },

        # =====================================================================
        # TEMA 3: Inestabilidad patelofemoral y lesiones condrales básicas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-dep-patelofemoral-condral",
            "titulo": "Inestabilidad patelofemoral y lesiones condrales básicas",
            "anio": "R2",
            "bloque": 6,
            "numero": 3,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "LPFM (punto de Schöttle), Dejour, TT-TG y restauración condral",
            "minutos": 18,
            "preguntaInicial": "Una joven de 17 años sufre su tercer episodio de luxación lateral de rótula; la RM muestra desgarro del LPFM, índice de Caton-Deschamps de 1.1 y distancia TT-TG de 15 mm: ¿por qué una reconstrucción anatómica aislada del LPFM en el punto de Schöttle es superior a una liberación lateral aislada?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "La articulación patelofemoral y el cartílago hialino son dos territorios donde las 'soluciones rápidas' antiguas (como la liberación del retináculo lateral aislada o la microfractura indiscriminada) dejaron décadas de dolor persistente y artrosis precoz. Hoy la cirugía patelofemoral y condral se basa en medir exactamente cada factor anatómico (Dejour, Caton-Deschamps, TT-TG) y en elegir el procedimiento restaurador exacto según el tamaño y profundidad del defecto.",
                "secciones": [
                    {
                        "titulo": "Biomecánica patelofemoral y factores anatómicos de inestabilidad lateral",
                        "rotulos": [
                            "El LPFM (0–30° de flexión) frente a la tróclea ósea (>30°) y el VMO",
                            "Los cuatro factores de riesgo mayores: displasia troclear, rótula alta, TT-TG y rotación",
                            "Exploración física clave: signo de aprensión y signo de la 'J'",
                        ],
                        "puntos": [
                            "La estabilidad lateral de la rótula depende de un relevo perfecto entre partes blandas y geometría ósea conforme la rodilla se flexiona: entre 0° y 30° de flexión (antes de que la rótula encaje profundamente en el surco troclear), el LIGAMENTO PATELOFEMORAL MEDIAL (LPFM) aporta entre el 50% y el 60% de toda la restricción contra el desplazamiento lateral —y se desgarra prácticamente en el 95–100% de las luxaciones agudas de rótula—. Más allá de los 30° de flexión, la tróclea ósea femoral se convierte en el principal estabilizador estático, asistida dinámicamente por las fibras oblicuas del vasto medial (VMO).",
                            "En todo paciente con inestabilidad patelofemoral (que casi siempre es lateral, típica de adolescentes y adultos jóvenes), debes cuantificar sistemáticamente los cuatro factores anatómicos predisponentes en radiografías y RM/TC: 1) DISPLASIA TROCLEAR (clasificada por Dejour en tipos A–D mediante la proyección lateral estricta y cortes axiales: el 'signo del cruce' define el tipo A, el espolón supratroclear el tipo B, el doble contorno el tipo C y el acantilado/asimetría severa el tipo D); 2) RÓTULA ALTA (índice de Caton-Deschamps >1.2 en lateral a 30°, que retrasa la entrada de la rótula en la tróclea); 3) LATERALIZACIÓN DE LA TUBEROSIDAD TIBIAL (distancia TT-TG —tuberosidad tibial a surco troclear— medida en cortes axiales superpuestos de TC/RM: normal <15 mm, zona gris 15–20 mm, francamente patológica >20 mm); y 4) MALALINEAMIENTO GLOBAL (genu valgo o anteversión femoral excesiva).",
                            "En la exploración física, busca el signo de aprensión rotuliana (al empujar la rótula hacia lateral a 20–30° de flexión el paciente contrae bruscamente el cuádriceps y retira la pierna) y el 'signo de la J' (al extender activamente la rodilla desde 90° a 0°, la rótula salta súbitamente hacia lateral al salir de una tróclea displásica o alta).",
                        ],
                        "figura": fig_svg("r2-dep-patelofemoral", "Estabilizadores patelofemorales, factores de riesgo cuantitativos y algoritmo de restauración condral por tamaño."),
                    },
                    {
                        "titulo": "Manejo de la primera luxación rotuliana frente a la inestabilidad recurrente",
                        "rotulos": [
                            "Primera luxación: manejo conservador SALVO fractura osteocondral libre",
                            "Reconstrucción del LPFM, punto radiográfico de Schöttle y riesgo de sobretensión",
                            "Osteotomía de la tuberosidad tibial (Fulkerson / distalización) y abandono de liberación lateral aislada",
                        ],
                        "puntos": [
                            "Tras un PRIMER episodio de luxación lateral aguda de rótula (reducida espontáneamente o extendiendo suavemente la rodilla con suave presión medial), solicita SIEMPRE radiografías (AP, lateral y axial de Merchant) y resonancia magnética para descartar la ÚNICA indicación quirúrgica absoluta en el primer episodio: una FRACTURA OSTEOCONDRAL DESPLAZADA (cuerpo libre intraarticular arrancado típicamente de la faceta medial rotuliana o del cóndilo femoral lateral al reducirse). Si el fragmento osteocondral es grande (>=1–1.5 cm con hueso subcondral) requiere fijación urgente con tornillos biodegradables/sin cabeza; si no existe cuerpo libre, el manejo estándar inicial es conservador (inmovilización breve confortable 1–2 semanas, descarga progresiva y fisioterapia enfocada en cuádriceps/VMO y abductores/rotadores externos de cadera).",
                            "En la inestabilidad RECURRENTE (>=2 episodios o aprensión incapacitante que fracasa a rehabilitación), el procedimiento reconstructivo fundamental es la RECONSTRUCCIÓN ANATÓMICA DEL LPFM (usando autoinjerto de grácil o semitendinoso o aloinjerto). Su éxito depende de dos detalles técnicos absolutos: primero, fijar el túnel femoral exactamente en el PUNTO DE SCHÖTTLE bajo fluoroscopia lateral verdadera (justo anterior a la prolongación de la cortical posterior femoral y entre la línea de Blumensaat y el borde superior del cóndilo posterior —evitando la fisis distal femoral en niños—); y segundo, fijar el injerto SIN SOBRETENSIÓN (como una 'correa de seguridad' isométrica con la rótula centrada en 30–45° de flexión), porque un LPFM demasiado tenso o colocado demasiado anterior/proximal dispara las presiones mediales provocando rigidez en flexión y artrosis patelofemoral rápida.",
                            "Cuando coexisten anomalías óseas mayores se asocian gestos complementarios ('tratamiento a la carta' de la escuela de Lyon): si la distancia TT-TG supera los 20 mm (o existe dolor condral distal-lateral) se añade una osteotomía de anteromedialización de la tuberosidad tibial (técnica de Fulkerson); si existe rótula alta (Caton-Deschamps >1.3–1.4) se añade distalización de la tuberosidad; y en displasia troclear severa Dejour B/D con signo de la J masivo, centros especializados realizan trocleoplastia de profundización. Por último, recuerda que la LIBERACIÓN DEL RETINÁCULO LATERAL AISLADA está formalmente PROSCRITA para inestabilidad de rótula porque no corrige el LPFM roto y puede empeorar la inestabilidad (o causar subluxación medial iatrogénica).",
                        ],
                        "figura": fig_png("inf-nb3-rotula-obenque", "Geometría del aparato extensor, retináculos y punto anatómico de estabilidad rotuliana."),
                        "ejercicio": {
                            "pregunta": "¿Por qué una radiografía y resonancia magnética son obligatorias después de un primer episodio agudo de luxación lateral de rótula con hemartrosis?",
                            "respuesta": "Para detectar una fractura osteocondral desplazada (cuerpo libre de la faceta medial rotuliana o cóndilo femoral lateral), que es la indicación quirúrgica urgente tras un primer episodio, además de cuantificar displasia troclear, Caton-Deschamps y TT-TG.",
                        },
                    },
                    {
                        "titulo": "Biología del cartílago articular y clasificación de lesiones condrales",
                        "rotulos": [
                            "Estructura avascular del cartílago hialino (colágeno tipo II y proteoglicanos)",
                            "Clasificación artroscópica de Outerbridge (0–IV) y sistema ICRS",
                            "Regla de oro antes de reparar cartílago: corregir primero eje, estabilidad y menisco",
                        ],
                        "puntos": [
                            "El cartílago articular hialino es una obra maestra biomecánica compuesta por agua (~70–80%), fibras de colágeno tipo II (que resisten tensión) y proteoglicanos/agrecanos (que retienen agua para resistir compresión) organizados en cuatro capas desde la zona superficial tangencial hasta la zona calcificada y la marca de marea ('tidemark'). Como es completamente AVASCULAR, aneural y alinfático, las lesiones condrales superficiales que no atraviesan el hueso subcondral NO tienen capacidad de reparación espontánea; cuando sí penetran el hueso subcondral, el coágulo medular forma un tejido cicatricial de FIBROCARTÍLAGO (rico en colágeno tipo I), mecánicamente muy inferior al cartílago hialino nativo.",
                            "Artroscópicamente graduamos las lesiones con la escala de Outerbridge: Grado 0 (normal), Grado I (reblandecimiento e hinchazón sin fisuras), Grado II (fisuración o fragmentación superficial <1.25 cm que no llega al hueso subcondral), Grado III (fisuración profunda 'en carne de cangrejo' >1.25 cm que alcanza hasta el hueso subcondral sin exponerlo) y Grado IV (erosión completa con hueso subcondral desnudo expuesto). El sistema ICRS añade precisión porcentual sobre la profundidad (<50% grado 2, >50% grado 3, hueso subcondral expuesto grado 4).",
                            "Regla número uno de toda cirugía de preservación de cartílago: JAMÁS repares un defecto condral de forma aislada ignorando el entorno mecánico ('los antecedentes ambientales'). Si el paciente tiene genu varo/valgo marcado (corregir con osteotomía descargadora), inestabilidad ligamentaria (reconstruir LCA o LPFM) o déficit meniscal (considerar trasplante meniscal), cualquier injerto de cartílago será triturado en meses si no corriges esos factores simultáneamente o antes.",
                        ],
                        "figura": fig_png("bases-nb3-cartilago-capas", "Arquitectura estratificada del cartílago articular hialino y su incapacidad intrínseca de regeneración avascular."),
                    },
                    {
                        "titulo": "Algoritmo moderno de restauración condral según el tamaño del defecto",
                        "rotulos": [
                            "Defectos pequeños (<2 cm²): condroplastia, microfractura y OATS (mosaicoplastia)",
                            "Defectos grandes (>2–4 cm²): MACI (condrocitos autólogos) y aloinjerto fresco (OCA)",
                            "Limitaciones actuales de la microfractura (colágeno tipo I e quistes subcondrales)",
                        ],
                        "puntos": [
                            "Para lesiones sintomáticas de espesor completo (Outerbridge III–IV / ICRS 3–4) en pacientes jóvenes/activos sin artrosis difusa, el algoritmo se organiza principalmente por el ÁREA del defecto (<2 cm² frente a >2–4 cm²) y el compromiso del hueso subcondral. En defectos PEQUEÑOS (<2 cm²) sin pérdida ósea profunda se consideran tres opciones: desbridamiento/condroplastia simple (estabilizar bordes sueltos en baja demanda), estimulación medular / microfractura (crear perforaciones finas en el hueso subcondral para liberar células mesenquimales que forman un coágulo de fibrocartílago —económica y en un tiempo, pero hoy sabemos que su fibrocartílago tipo I suele deteriorarse entre los 2 y 5 años, crea quistes/osteofitos intralesionales y empeora los resultados de una futura MACI—) y el autoinjerto osteocondral (OATS / mosaicoplastia).",
                            "La técnica OATS (Osteochondral Autograft Transfer System) extrae uno o varios cilindros de hueso y CARTÍLAGO HIALINO verdadero de una zona de mínima carga de la propia rodilla (borde superolateral de la tróclea o margen intercondíleo) y los implanta a presión en el defecto: logra excelente durabilidad a largo plazo (superior a la microfractura en atletas) en defectos de 1.0 a 2.5 cm², limitada únicamente por la morbilidad de la zona donadora si se intenta cubrir áreas más grandes.",
                            "En defectos GRANDES (>2 a 4 cm²), lesiones con pérdida de hueso subcondral o fracasos previos de microfractura, existen dos estándares de oro biológicos: 1) MACI (Implante de Condrocitos Autólogos Inducido en Matriz): técnica en DOS tiempos (biopsia artroscópica de cartílago sano -> cultivo y siembra en laboratorio sobre membrana de colágeno -> implantación en el defecto recortado a medida), ideal para defectos condrales puros grandes y lesiones patelofemorales sin pérdida ósea severa; y 2) ALOINJERTO OSTEOCONDRAL FRESCO (OCA): trasplante en UN solo tiempo de cilindros de cartílago hialino maduro vivo con su hueso subcondral proveniente de donador joven (<35–40 años, implantado dentro de 14–28 días tras obtención sin congelar para preservar condrocitos vivos), convirtiéndose hoy en la técnica más versátil y durable para defectos grandes (>2–4 cm²), pérdida ósea y rescate de osteocondritis disecante.",
                        ],
                        "figura": fig_svg("r2-dep-patelofemoral", "Selección racional entre microfractura, OATS, MACI y aloinjerto osteocondral fresco (OCA) según el área del defecto."),
                    },
                    {
                        "titulo": "Osteocondritis disecante (OCD) de rodilla: juvenil frente a adulta",
                        "rotulos": [
                            "Localización clásica (cara lateral del cóndilo femoral medial) y proyección del túnel",
                            "Criterios de inestabilidad en RM (anillo hiperintenso T2 y quistes subcondrales)",
                            "Manejo escalonado: descarga, perforación retrógrada/anterógrada y fijación",
                        ],
                        "puntos": [
                            "La osteocondritis disecante (OCD) es una lesión focal adquirida del hueso subcondral (por microtrauma repetitivo e isquemia local) que compromete secundariamente el cartílago suprayacente, pudiendo desprenderse formando un cuerpo libre articular. Su localización más clásica (>70%) es la cara LATERAL del CÓNDILO FEMORAL MEDIAL (adyacente a la escotadura intercondílea), visible de manera óptima en la proyección radiográfica de escotadura o 'túnel' (rodilla en flexión). Se divide en dos grupos con pronóstico radicalmente distinto: OCD JUVENIL (fisis abiertas: alto potencial de curación espontánea si el fragmento es estable) y OCD ADULTA (fisis cerradas: raramente cura sola y suele progresar a desprendimiento y artrosis).",
                            "La resonancia magnética define si la lesión es ESTABLE o INESTABLE mediante los criterios de De Smet: una lesión es INESTABLE si muestra una línea hiperintensa de líquido en T2 rodeando la interfaz entre el fragmento y el lecho óseo, múltiples quistes subcondrales grandes (>5 mm) debajo del fragmento, ruptura de la superficie cartilaginosa o un fragmento desplazado.",
                            "El tratamiento sigue una escalera limpia: en OCD JUVENIL ESTABLE se indica reposo deportivo de impacto y descarga relativa durante 3 a 6 meses (~50–75% consolidan solos); si no mejora a los 6 meses con cartílago intacto, se realiza perforación artroscópica (transarticular o retrógrada respetando el cartílago) para estimular revascularización. En toda OCD INESTABLE o OCD ADULTA sintomática se indica intervención quirúrgica: si el fragmento es viable con hueso subcondral se reduce, se desbrida el tejido fibroso del lecho, se injerta hueso esponjoso y se fija con tornillos de compresión sin cabeza (retirables) o pines biodegradables; si el fragmento es puramente cartilaginoso fragmentado e irreparable, se extrae y se restaura el lecho con OATS o aloinjerto osteocondral fresco (OCA).",
                        ],
                        "figura": fig_png("bases-nb3-artroscopia-rodilla", "Localización clásica de la osteocondritis disecante en la cara lateral del cóndilo medial y criterios artroscópicos de estabilidad."),
                        "ejercicio": {
                            "pregunta": "Un niño de 11 años con fisis abiertas presenta dolor mecánico leve de rodilla. La proyección del túnel y la RM muestran una OCD en la cara lateral del cóndilo medial con cartílago suprayacente intacto y SIN línea de líquido hiperintensa en T2 detrás del fragmento. ¿Cuál es el manejo inicial?",
                            "respuesta": "Manejo conservador durante 3 a 6 meses con restricción estricta de deportes de impacto y descarga relativa, con control clínico y radiográfico/RM, pues la OCD juvenil estable tiene excelente tasa de curación sin cirugía.",
                        },
                    },
                    {
                        "titulo": "Síndrome de dolor patelofemoral (condromalacia) frente a inestabilidad real",
                        "rotulos": [
                            "Por qué el dolor anterior de rodilla en jóvenes casi nunca es quirúrgico",
                            "Rehabilitación enfocada en abductores y rotadores externos de cadera + cuádriceps",
                            "Cuándo sospechar dolor referido de cadera o patología subcondral",
                        ],
                        "puntos": [
                            "Distingue claramente en consulta el 'síndrome de dolor patelofemoral' (dolor difuso perirrotuliano al subir/bajar escaleras o permanecer sentado —signo del cine— sin episodios reales de luxación ni cuerpos libres) de la inestabilidad patelofemoral verdadera. El dolor patelofemoral simple es un trastorno biomecánico sobrecargado por debilidad de los abductores/rotadores externos de la cadera (que provoca valgo dinámico del fémur al apoyar) y rigidez lateral, NO una indicación de 'limpieza artroscópica'.",
                            "Múltiples ensayos clínicos aleatorizados demuestran que el tratamiento de primera y casi única línea del dolor patelofemoral idiopático es un programa supervisado de 12 semanas de fortalecimiento del glúteo medio, rotadores externos de cadera y cuádriceps + control de carga deportiva + plantillas blandas si existe pronación excesiva. Hacer artroscopía de lavado o liberación lateral por 'condromalacia dolorosa' sin inestabilidad ni lesión focal definida ofrece pésimos resultados.",
                            "Recuerda además descartar siempre patología de cadera (SCFE en adolescentes) y tendinopatía rotuliana antes de etiquetar un dolor anterior de rodilla como simple síndrome patelofemoral.",
                        ],
                        "figura": fig_svg("r2-dep-retorno-deporte", "Control neuromuscular del eje cadera-rodilla como tratamiento primario del síndrome de dolor patelofemoral."),
                    },
                    {
                        "titulo": "Checklist quirúrgico de rodilla patelofemoral y preservación condral",
                        "rotulos": [
                            "Cuatro medidas numéricas obligatorias antes de cualquier cirugía patelofemoral",
                            "Verificación de los tres 'compañeros obligados' antes de injertar cartílago",
                            "Rehabilitación protegida tras cirugía de cartílago y LPFM",
                        ],
                        "puntos": [
                            "Antes de entrar a quirófano por inestabilidad patelofemoral apunta siempre tus cuatro mediciones: tipo de Dejour, índice de Caton-Deschamps (>1.2 rótula alta), distancia TT-TG (>20 mm patológica) y telemetría/perfil rotacional. Confirma el punto de Schöttle en fluoroscopia lateral verdadera con ambos cóndilos exactamente superpuestos y comprueba que la rótula se mueve suave en toda la flexión sin sobrerrestricción medial.",
                            "Antes de realizar OATS, MACI u OCA, verifica tus tres compañeros obligados: eje mecánico en telemetría (corregir varo/valgo con osteotomía si desvía el eje al compartimento enfermo), estabilidad ligamentaria (LCA/LPFM) y estado del menisco.",
                            "Tras una restauración condral (especialmente en zonas de carga femorotibial), respeta rigurosamente las 6 semanas de descarga protegida combinadas con movilización pasiva temprana (el movimiento sin carga nutre los condrocitos por difusión sinovial) antes de progresar la carga y el retorno deportivo (6–12 meses).",
                        ],
                        "figura": fig_png("bases-nb3-cartilago-capas", "Nutrición por difusión sinovial mediante movilidad temprana sin carga tras procedimientos de restauración del cartílago."),
                    },
                ],
                "guias": [
                    {"nombre": "Dejour D et al. — Patellofemoral Instability: Lyon School Algorithm & Trochlear Dysplasia", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32215626/"},
                    {"nombre": "Schöttle PB et al. — Radiographic Landmarks for Femoral Tunnel Placement in MPFL Reconstruction (AJSM)", "anio": 2007, "url": "https://pubmed.ncbi.nlm.nih.gov/17267773/"},
                    {"nombre": "PMC — Articular Cartilage Restoration Algorithms (Microfracture, OATS, MACI, OCA)", "anio": 2021, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8053960/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuál es el principal estabilizador estático contra la luxación lateral de rótula entre 0° y 30° de flexión?", "El ligamento patelofemoral medial (LPFM), que aporta el 50–60% de la restricción lateral antes de que la rótula encaje en la tróclea."),
                card(2, "¿Cuál es la única indicación quirúrgica urgente tras un PRIMER episodio agudo de luxación lateral de rótula?", "La presencia de una fractura osteocondral desplazada (cuerpo libre intraarticular >=1–1.5 cm, generalmente de la faceta medial rotuliana o cóndilo femoral lateral)."),
                card(3, "¿Qué valores definen patología en el índice de Caton-Deschamps y en la distancia TT-TG?", "Caton-Deschamps >1.2 indica rótula alta; distancia TT-TG >20 mm en TC/RM indica lateralización patológica de la tuberosidad tibial."),
                card(4, "¿Qué signos radiográficos en la lateral estricta definen la displasia troclear de Dejour?", "Signo del cruce (tipo A), espolón supratroclear (tipo B), doble contorno (tipo C) y asimetría en acantilado (tipo D)."),
                card(5, "¿Qué es el punto de Schöttle y qué complicación provoca colocar el túnel femoral del LPFM demasiado anterior o sobretensarlo?", "Es la referencia fluoroscópica lateral exacta de inserción femoral anatómica del LPFM; colocarlo anterior/proximal o sobretensarlo causa rigidez en flexión, dolor medial y artrosis patelofemoral."),
                card(6, "¿Cuándo se añade una osteotomía de anteromedialización de la tuberosidad tibial (Fulkerson) a la reconstrucción del LPFM?", "Cuando la distancia TT-TG supera los 20 mm (o existe sobrecarga/lesión condral distal-lateral); si hay rótula alta severa se asocia distalización."),
                card(7, "¿Por qué está proscrita la liberación aislada del retináculo lateral para tratar inestabilidad rotuliana?", "No repara la restricción medial (LPFM roto), presenta altísima recurrencia y puede inducir inestabilidad medial iatrogénica."),
                card(8, "¿Qué tipo de tejido forma la microfractura y por qué ha perdido protagonismo en atletas activos?", "Forma fibrocartílago rico en colágeno tipo I (inferior al cartílago hialino tipo II), que se deteriora a 2–5 años y genera quistes subcondrales que empeoran rescates futuros."),
                card(9, "¿Cuáles son las técnicas ideales para defectos condrales sintomáticos de 1–2 cm² frente a defectos grandes >2–4 cm²?", "1–2 cm²: autoinjerto osteocondral (OATS/mosaicoplastia) o microfractura; >2–4 cm²: aloinjerto osteocondral fresco (OCA, ideal con pérdida ósea) o MACI."),
                card(10, "¿Qué tres factores 'ambientales' deben evaluarse y corregirse antes o durante cualquier trasplante de cartílago?", "Alineación del eje mecánico (osteotomía si varo/valgo), estabilidad ligamentaria (LCA/LPFM) e integridad meniscal."),
                card(11, "¿Cuál es la localización más frecuente de la osteocondritis disecante (OCD) de rodilla y qué proyección simple la muestra mejor?", "Cara lateral del cóndilo femoral medial (>70%); se visualiza óptimamente en la proyección del túnel (escotadura en flexión)."),
                card(12, "¿Qué hallazgo en la RM (criterios de De Smet) indica que una OCD es INESTABLE y requiere cirugía?", "Línea hiperintensa de líquido en T2 rodeando la interfaz detrás del fragmento, quistes subcondrales >5 mm, fisura del cartílago o desplazamiento del fragmento."),
            ],
            "preguntas": [
                preg(1, "Una adolescente de 16 años sufre su primer episodio de luxación lateral de rótula jugando voleibol, con hemartrosis tensa. La radiografía y la RM muestran desgarro del LPFM y un fragmento osteocondral desplazado de 1.8 cm desprendido del cóndilo femoral lateral flotando en la articulación. ¿Cuál es la conducta correcta?", [
                    ("Cirugía temprana para reducción anatómica y fijación interna del fragmento osteocondral (valorando simultáneamente manejo del LPFM).", True, "Correcto: un fragmento osteocondral desplazado viable es indicación quirúrgica urgente tras un primer episodio de luxación rotuliana."),
                    ("Inmovilizador de rodilla por 6 semanas y fisioterapia sin operar.", False, "Dejar un fragmento osteocondral libre de 1.8 cm provoca bloqueo, destrucción condral y pérdida definitiva de superficie articular."),
                    ("Liberación aislada del retináculo lateral sin tocar el fragmento.", False, "Totalmente inadecuado: no fija el fragmento y agrava la inestabilidad."),
                    ("Reemplazo patelofemoral protésico a los 16 años.", False, "Absolutamente contraindicado en adolescentes."),
                ]),
                preg(2, "Un joven de 20 años presenta inestabilidad lateral recurrente de rótula (4 episodios) pese a rehabilitación formal. Sus mediciones son: Dejour tipo A leve, Caton-Deschamps 1.1 (normal) y distancia TT-TG de 14 mm (normal). ¿Cuál es el procedimiento quirúrgico de elección?", [
                    ("Reconstrucción anatómica aislada del ligamento patelofemoral medial (LPFM) con fijación femoral en el punto de Schöttle sin sobretensión.", True, "Correcto: con TT-TG <20 mm y sin rótula alta ni displasia troclear severa, la reconstrucción aislada del LPFM ofrece resultados excelentes (>90% estabilidad)."),
                    ("Liberación aislada del retináculo lateral por artroscopía.", False, "Proscrita en inestabilidad rotuliana por altísima tasa de fallo."),
                    ("Osteotomía de Fulkerson + trocleoplastia + distalización de tuberosidad sin reconstruir el LPFM.", False, "Innecesario con TT-TG y Caton-Deschamps normales y omite reparar el estabilizador primario roto."),
                    ("Patelectomía total.", False, "Cirugía mutilante obsoleta que destruye el brazo de palanca del cuádriceps."),
                ]),
                preg(3, "Una mujer de 22 años con luxaciones rotulianas repetidas tiene una distancia TT-TG de 24 mm, rótula alta leve y lesión condral lateral. ¿Qué gesto óseo debes combinar con la reconstrucción del LPFM?", [
                    ("Osteotomía de anteromedialización de la tuberosidad tibial (técnica de Fulkerson).", True, "Correcto: TT-TG >20 mm exige corregir el vector lateral de tracción medializando la tuberosidad tibial para proteger el nuevo LPFM y descargar la faceta lateral."),
                    ("Osteotomía de lateralización de la tuberosidad tibial.", False, "Aumentaría aún más la TT-TG agravando las luxaciones."),
                    ("Microfractura aislada de la faceta lateral sin alinear la rótula.", False, "Fracasará rápidamente mientras persista el vector lateral excesivo."),
                    ("Reconstrucción del ligamento cruzado posterior.", False, "No tiene relación con la alineación patelofemoral."),
                ]),
                preg(4, "Un paciente de 28 años muy activo presenta un defecto osteocondral focal profundo de 3.8 × 2.5 cm (9.5 cm²) con pérdida de hueso subcondral en el cóndilo femoral medial tras una osteocondritis disecante fallida; su eje mecánico, LCA y menisco son normales. ¿Cuál es la técnica de restauración condral de elección?", [
                    ("Trasplante de aloinjerto osteocondral fresco (OCA) en un solo tiempo.", True, "Correcto: el OCA fresco restaura simultáneamente hueso subcondral y cartílago hialino maduro vivo en defectos grandes (>2–4 cm²) y rescates de OCD."),
                    ("Microfractura simple del defecto de 9.5 cm².", False, "La microfractura fracasa casi universalmente en defectos >2–3 cm² o con pérdida ósea subcondral."),
                    ("Mosaicoplastia con 8 cilindros autólogos (OATS) tomados de la misma rodilla.", False, "Cosechar tantos cilindros para 9.5 cm² causa morbilidad inaceptable de la zona donadora; OATS se limita a <=2–2.5 cm²."),
                    ("Infiltración única de corticoide intraarticular.", False, "No restaura un defecto osteocondral de espesor completo."),
                ]),
                preg(5, "Un corredor de 29 años tiene un defecto condral focal Outerbridge IV de 1.5 cm² en el cóndilo femoral medial, pero en la telemetría en carga presenta un genu varo severo de 10° con el eje mecánico cruzando exactamente sobre el defecto medial. ¿Cuál es el principio quirúrgico indispensable?", [
                    ("Corregir el genu varo con una osteotomía tibial proximal valguizante (cuña de apertura medial) para descargar el compartimento medial, simultáneamente o antes de la restauración condral.", True, "Correcto: nunca se implanta cartílago en un compartimento sobrecargado en varo sin corregir el eje mecánico; el injerto colapsaría en meses."),
                    ("Hacer OATS aislado ignorando el genu varo de 10°.", False, "La sobrecarga mecánica en varo destruye rápidamente el injerto condral."),
                    ("Colocar una prótesis total de rodilla a los 29 años.", False, "Inapropiado en un paciente joven con defecto focal corregible."),
                    ("Hacer meniscectomía medial total para dar más espacio.", False, "Multiplica la presión sobre el defecto condral acelerando la artrosis."),
                ]),
                preg(6, "Un adolescente de 15 años con fisis ya cerradas consulta por dolor y derrame de rodilla de 4 meses. La RM muestra una lesión de osteocondritis disecante (OCD) en la cara lateral del cóndilo femoral medial de 1.8 cm con una línea hiperintensa clara de líquido en T2 detrás del fragmento y dos quistes subcondrales de 6 mm. ¿Qué conducta corresponde?", [
                    ("Cirugía (artroscópica o mini-abierta): el patrón de líquido en T2 y quistes >5 mm confirma OCD INESTABLE en esqueleto maduro; desbridar el lecho, aportar injerto si precisa y fijar el fragmento viable (o restaurar si es irreparable).", True, "Correcto: criterios de De Smet positivos + fisis cerradas implican altísimo riesgo de desprendimiento y casi nula curación espontánea."),
                    ("Reposo de 6 semanas y vuelta al futbol porque todas las OCD curan solas.", False, "Solo la OCD JUVENIL (fisis abiertas) ESTABLE tiene buena tasa de curación conservadora."),
                    ("Inmovilización con yeso durante 1 año.", False, "No revasculariza ni estabiliza un fragmento suelto en un esqueleto maduro."),
                    ("Resección del ligamento cruzado anterior.", False, "Completamente irrelevante."),
                ]),
                preg(7, "¿Qué complicación técnica aparece cuando el túnel femoral de una reconstrucción de LPFM se coloca demasiado ANTERIOR o PROXIMAL al punto de Schöttle y se fija con tensión excesiva?", [
                    ("Aumento de la tensión del injerto al flexionar la rodilla, causando pérdida de flexión, dolor medial intenso y sobrecarga/artrosis patelofemoral.", True, "Correcto: el LPFM debe quedar isométrico o ligeramente relajado en flexión profunda; una fijación anterior/proximal lo tensa progresivamente al doblar la rodilla."),
                    ("Rotura espontánea del tendón de Aquiles.", False, "Sin relación anatómica."),
                    ("Lesión del nervio peroneo común en el lado medial.", False, "El nervio peroneo es lateral."),
                    ("Mejora adicional de la flexión profunda.", False, "Al contrario, bloquea dolorosamente la flexión."),
                ]),
                preg(8, "Una corredora de 24 años sin antecedentes de luxación consulta por dolor difuso alrededor de la rótula al bajar escaleras y al permanecer sentada largo rato ('signo del cine'). Su exploración no muestra derrame, ni aprensión ni bloqueo, pero notas valgo dinámico de rodilla al hacer sentadilla monopodal por debilidad de glúteo medio. ¿Cuál es el tratamiento de primera línea?", [
                    ("Programa supervisado de fisioterapia enfocado en fortalecimiento de abductores/rotadores externos de cadera y cuádriceps + ajuste progresivo de volumen de carrera.", True, "Correcto: síndrome de dolor patelofemoral típico de manejo rehabilitador; jamás requiere limpieza artroscópica inicial."),
                    ("Artroscopía diagnóstica con condroplastia y liberación lateral.", False, "Pésimos resultados en dolor patelofemoral sin inestabilidad ni cuerpo libre."),
                    ("Reconstrucción preventiva del LPFM.", False, "No existe inestabilidad ni luxación rotuliana."),
                    ("Osteotomía de Fulkerson bilateral.", False, "Cirugía mayor totalmente injustificada antes de rehabilitación formal."),
                ]),
            ],
            "caso": {
                "titulo": "Inestabilidad patelofemoral recurrente con lateralización ósea (TT-TG elevada)",
                "intro": "Una mujer de 19 años consulta tras sufrir cuatro episodios de luxación lateral de rótula derecha en los últimos 3 años que no mejoraron con 6 meses de fisioterapia bien hecha.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "Presenta signo de aprensión intensamente positivo y signo de la J moderado. ¿Qué estudios de imagen y mediciones exactas necesitas antes de decidir el plan quirúrgico?",
                        "opciones": [
                            {"t": "Radiografías AP, lateral estricta (para Dejour y Caton-Deschamps), axial de Merchant, telemetría de ejes y RM/TC axial para medir la distancia TT-TG y descartar lesiones condrales.", "ok": True, "next": "n2", "fb": "Exacto: la cirugía patelofemoral moderna es 'a la carta' según las mediciones anatómicas objetivas."},
                            {"t": "Solo una radiografía AP de rodilla y programar liberación lateral artroscópica mañana.", "ok": False, "next": "n1", "fb": "La AP no evalúa displasia troclear, altura rotuliana ni TT-TG, y la liberación lateral aislada está proscrita."},
                            {"t": "Una ecografía simple de partes blandas.", "ok": False, "next": "n1", "fb": "No permite medir TT-TG, displasia troclear ni lesiones osteocondrales profundas."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "Los estudios reportan: eje mecánico neutro, Caton-Deschamps 1.15 (normal), Dejour tipo A leve, LPFM roto en su inserción femoral, cartílago conservado salvo grado II lateral y una distancia TT-TG de 23 mm. ¿Qué plan quirúrgico eliges?",
                        "opciones": [
                            {"t": "Reconstrucción anatómica del LPFM (en el punto de Schöttle sin sobretensión) COMBINADA con osteotomía de anteromedialización de la tuberosidad tibial (Fulkerson) para corregir la TT-TG de 23 mm.", "ok": True, "next": "n3", "fb": "Correcto: abordar tanto la restricción medial rota (LPFM) como la lateralización ósea (>20 mm) ofrece la menor tasa de recurrencia y protege el cartílago lateral."},
                            {"t": "Liberación aislada del retináculo lateral.", "ok": False, "next": "n2", "fb": "Altísima tasa de fracaso y riesgo de inestabilidad medial."},
                            {"t": "Osteotomía de Fulkerson sola sin reconstruir el LPFM roto.", "ok": False, "next": "n2", "fb": "Sin reconstruir el LPFM persiste inestabilidad en los primeros 30° de flexión."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "En quirófano realizas primero la osteotomía de Fulkerson fijada con dos tornillos de compresión y ahora vas a fijar el injerto del LPFM en el fémur. ¿Qué error técnico crítico debes evitar en este paso?",
                        "opciones": [
                            {"t": "Verificar el punto de Schöttle en una proyección fluoroscópica lateral VERDADERA (cóndilos exactamente superpuestos) y fijar el injerto con tensión neutra suave en 30–45° de flexión comprobando flexión completa sin sobretensión.", "ok": True, "next": "fin", "fb": "Excelente: incluso 5–8 mm de error anterior/proximal o una sobretensión del injerto provocan rigidez en flexión y dolor medial crónico."},
                            {"t": "Tensar al máximo el injerto en extensión completa hasta que la rótula no se mueva ni 1 milímetro.", "ok": False, "next": "n3", "fb": "La rótula debe conservar 1–2 cuadrantes de movilidad lateral suave; sobretensar el LPFM causa dolor y artrosis medial."},
                            {"t": "Ubicar el túnel femoral a ojo sin fluoroscopia.", "ok": False, "next": "n3", "fb": "La palpación a ojo falla con frecuencia; el control fluoroscópico del punto de Schöttle es el estándar."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: mediste sistemáticamente Dejour, Caton-Deschamps y TT-TG, combinaste LPFM + Fulkerson por TT-TG >20 mm y respetaste la isometría del punto de Schöttle.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Hablemos hoy de dos áreas fascinantes y muy técnicas de la medicina deportiva: la inestabilidad patelofemoral y las lesiones del cartílago articular. Vamos a desterrar viejos mitos como la liberación lateral aislada y a aprender a diseñar cirugías a la medida con medidas exactas.",
                "puentes": [
                    "Empecemos por la biomecánica del LPFM en los primeros treinta grados y las cuatro medidas obligatorias de la inestabilidad rotuliana.",
                    "Pasemos al manejo clínico: por qué la primera luxación exige descartar cuerpo libre osteocondral y cómo ejecutar un LPFM exacto en el punto de Schöttle.",
                    "Entremos a la biología del cartílago hialino, la clasificación de Outerbridge y la regla de corregir siempre eje, ligamentos y menisco primero.",
                    "Revisemos el algoritmo moderno de restauración condral: cuándo OATS en defectos menores de dos centímetros cuadrados y cuándo MACI u aloinjerto fresco en defectos grandes.",
                    "Veamos la osteocondritis disecante: la gran diferencia entre fisis abiertas y cerradas y los signos de inestabilidad de De Smet en resonancia.",
                    "Diferenciemos claramente el síndrome de dolor patelofemoral simple —que se cura con glúteo medio y fisioterapia— de la inestabilidad verdadera.",
                    "Cerremos con tu checklist quirúrgico y la importancia de la movilidad temprana sin carga para nutrir el cartílago reparado.",
                ],
                "cierre": "Excelente clase. Llévate cuatro cifras clave: TT-TG mayor de 20 milímetros pide Fulkerson, Caton-Deschamps mayor de 1.2 es rótula alta, defecto condral mayor de 2 a 4 centímetros cuadrados piensa en OCA o MACI, y jamás hagas una liberación lateral aislada por inestabilidad. En la siguiente clase nos vamos al hombro deportivo.",
            },
        },

        # =====================================================================
        # TEMA 4: Patología del manguito rotador e inestabilidad de hombro
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-dep-manguito-inestabilidad",
            "titulo": "Patología del manguito rotador e inestabilidad de hombro",
            "anio": "R2",
            "bloque": 6,
            "numero": 4,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Manguito (Goutallier), concepto Glenoid Track, Bankart y Latarjet",
            "minutos": 18,
            "preguntaInicial": "Un jugador de rugby de 22 años suma cinco luxaciones anteriores de hombro; la TC 3D muestra una pérdida ósea del 22% del borde anteroinferior de la glena y una lesión de Hill-Sachs profunda: ¿por qué una reparación artroscópica aislada de Bankart tiene altísimo riesgo de fracasar y qué cirugía eliges?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "El hombro sacrifica congruencia ósea para ganar la mayor movilidad del cuerpo humano, delegando su estabilidad dinámica al manguito rotador y su estabilidad estática al complejo capsulolabral y a la pista glenoidea ('glenoid track'). Dominar la clasificación de Goutallier en manguito rotador y el cálculo de pérdida ósea on-track/off-track en inestabilidad te permite tomar decisiones de nivel subespecialidad desde R2.",
                "secciones": [
                    {
                        "titulo": "Anatomía funcional del manguito rotador, pares de fuerza y exploración dirigida",
                        "rotulos": [
                            "Pares de fuerza coronal y transverso (compresión concéntrica humeral)",
                            "Maniobras específicas para cada uno de los cuatro tendones del manguito",
                            "Pinzamiento subacromial frente a hombro congelado (capsulitis adhesiva)",
                        ],
                        "puntos": [
                            "El manguito rotador (supraespinoso, infraespinoso, redondo menor y subescapular) no es solo un motor de rotación, sino el compresor dinámico que mantiene la cabeza humeral centrada dentro de la glena frente al potente tirón ascendente del deltoides. Opera mediante dos pares de fuerzas equilibrados: el par CORONAL (deltoides hacia arriba contrarrestado por supraespinoso y la porción inferior del manguito hacia abajo/adentro) y el par TRANSVERSO (subescapular por delante balanceado por infraespinoso y redondo menor por detrás). Mientras el par transverso esté íntegro, muchos pacientes con desgarros aislados pequeños del supraespinoso conservan elevación activa completa.",
                            "En consultorio aísla cada tendón con pruebas específicas: para pinzamiento subacromial/bursitis utiliza los signos de Neer (flexión pasiva forzada) y Hawkins-Kennedy (flexión 90° + rotación interna); para el SUPRAESPINOSO la prueba de Jobe ('empty can' en el plano escapular a 30°); para el INFRAESPINOSO la rotación externa resistida con codo pegado al costado y el signo de caída en rotación externa ('external rotation lag sign'); para el REDONDO MENOR el signo de Hornblower (el paciente levanta el codo por encima de la mano al llevarse la mano a la boca); y para el SUBESCAPULAR las pruebas de belly-press (Napoleón), lift-off (Gerber) y bear-hug ('abrazo del oso', la más sensible para desgarros parciales superiores).",
                            "Antes de etiquetar cualquier hombro doloroso como 'manguito rotador', evalúa SIEMPRE la movilidad PASIVA (especialmente rotación externa pasiva con codo al costado): si tanto la movilidad activa como la PASIVA están bloqueadas simétricamente y la radiografía descarta artrosis o luxación posterior bloqueada, el diagnóstico es CAPSULITIS ADHESIVA (hombro congelado, muy frecuente en diabéticos e hipotiroideos), cuyo tratamiento inicial es fisioterapia suave + infiltración intraarticular de corticoide (o liberación capsular solo si fracasa tras 6–12 meses).",
                        ],
                        "figura": fig_svg("r2-dep-hombro-manguito", "Pares de fuerza del manguito rotador, clasificación de Goutallier y árbol de decisión en inestabilidad de hombro."),
                    },
                    {
                        "titulo": "Desgarros del manguito rotador: manejo conservador, reparación y Goutallier",
                        "rotulos": [
                            "Desgarro agudo traumático frente a crónico degenerativo y regla del 50% en PASTA",
                            "Clasificación de infiltración grasa de Goutallier (0–4) y espacio acromiohumeral",
                            "Reparación en doble fila (transósea equivalente) frente a desgarros irreparables",
                        ],
                        "puntos": [
                            "La indicación quirúrgica en desgarros del manguito rotador distingue radicalmente dos escenarios clínicos: primero, el desgarro AGUDO TRAUMÁTICO de espesor completo en un paciente activo (caída o luxación en >40 años con pseudoparálisis o pérdida súbita de fuerza), que amerita REPARACIÓN ARTROSCÓPICA TEMPRANA (<3 meses) antes de que el tendón se retraiga y el músculo sufra atrofia grasa; segundo, el desgarro CRÓNICO DEGENERATIVO (presente en >30–50% de adultos mayores de 65 años, muchos asintomáticos), donde ensayos clínicos aleatorizados (como Kukkonen y Moosmayer) respaldan iniciar un programa estructurado de 3 a 6 meses de fisioterapia de fortalecimiento periescapular y del manguito remanente, operando si persiste dolor incapacitante o progresión de debilidad. En desgarros parciales articulares (PASTA), se recomienda reparar cuando comprometen más del 50% del espesor tendinoso.",
                            "La herramienta pronóstica más importante en la resonancia magnética (corte sagital oblicuo 'en Y escapular' lateral) es la clasificación de infiltración grasa de GOUTALLIER (0: músculo normal sin grasa; 1: estrías grasas leves; 2: menos grasa que músculo; 3: igual grasa que músculo; 4: más grasa que músculo). Los grados Goutallier 3 y 4 —sumados a migración superior de la cabeza humeral con espacio acromiohumeral <6–7 mm en la radiografía AP— indican degeneración muscular irreversible con altísima tasa de re-rotura tras una sutura directa.",
                            "Cuando el tendón es reparable (Goutallier 0–2, buena movilidad tendinosa), la reparación artroscópica con técnica de DOBLE FILA transósea equivalente ('suture bridge') restaura mejor el área de huella anatómica ('footprint') que una fila simple en desgarros medianos y grandes. Para desgarros masivos IRREPARABLES, el manejo depende de la edad y la presencia de artrosis (artropatía por desgarro del manguito, clasificación de Hamada 1–5): en jóvenes activos sin artrosis se consideran reconstrucción capsular superior (SCR), transferencia del trapecio inferior (para pérdida de rotación externa) o transferencia del dorsal ancho/pectoral mayor; en mayores de 65–70 años con pseudoparálisis y/o artrosis avanzada (Hamada 4–5), la PRÓTESIS REVERSA DE HOMBRO (RSA) es el estándar de oro.",
                        ],
                        "figura": fig_png("r2-sup-nb3-hombro-placa", "Relaciones anatómicas de las tuberosidades y la huella de inserción del manguito rotador sobre el húmero proximal."),
                        "ejercicio": {
                            "pregunta": "Un hombre de 73 años presenta imposibilidad para elevar activamente el brazo más allá de 40° (pseudoparálisis) con dolor crónico. La radiografía muestra migración superior de la cabeza humeral tocando el acromion (espacio de 3 mm) y artrosis glenohumeral (Hamada 4B), con Goutallier grado 4 en supraespinoso e infraespinoso. ¿Qué cirugía devuelve la función de forma más predecible?",
                            "respuesta": "Artroplastia reversa total de hombro (RSA), que medializa e inferioriza el centro de rotación para que el deltoides recupere el brazo de palanca y eleve el brazo sin depender del manguito irreparable.",
                        },
                    },
                    {
                        "titulo": "Inestabilidad anterior de hombro: Bankart, Hill-Sachs y concepto Glenoid Track",
                        "rotulos": [
                            "Anatomía de la lesión de Bankart, Bankart óseo y Hill-Sachs",
                            "Cálculo de pérdida ósea glenoidea en TC 3D y concepto On-Track vs Off-Track",
                            "Por qué la edad joven (<20–25 años) dispara el riesgo de recidiva",
                        ],
                        "puntos": [
                            "El 95% de las luxaciones glenohumerales son ANTERIORES (por abducción y rotación externa forzada). En pacientes menores de 25 años la tasa de recidiva tras manejo conservador alcanza entre el 50% y el 90% (y es todavía mayor en deportes de contacto), mientras que en mayores de 40 años el riesgo principal NO es la recidiva labral sino una rotura aguda concomitante del manguito rotador (que debes buscar siempre con ecografía o RM en >40 años tras una luxación). La lesión esencial es la avulsión del complejo labro-ligamentario anteroinferior (lesión de Bankart, acompañada a veces de un fragmento óseo del borde glenoideo = Bankart óseo o fractura por impactación en la cara posterolateral de la cabeza humeral = lesión de Hill-Sachs).",
                            "La gran revolución conceptual moderna es entender que la inestabilidad anterior es un problema BIPOLAR (glena + cabeza humeral interactuando), sintetizado por Itoi y Di Giacomo en el concepto de la PISTA GLENOIDEA ('Glenoid Track', medido en TC 3D con sustracción humeral usando el método del círculo perfecto): el ancho de la pista glenoidea normal equivale al 83% del diámetro del círculo inferior glenoideo menos la pérdida ósea glenoidea anterior (GT = 0.83 × D - d). Luego se compara con el intervalo de Hill-Sachs (HSI: distancia desde la inserción del manguito hasta el borde medial del Hill-Sachs).",
                            "Si HSI <= GT la lesión es ON-TRACK (el Hill-Sachs nunca alcanza el borde anterior de la glena y NO engancha). Si HSI > GT la lesión es OFF-TRACK (el Hill-Sachs engancha sobre el borde anterior glenoideo provocando luxación recurrente inevitable si solo reparas el labrum blando). Además, estudios clave de Shaha demostraron que incluso una pérdida ósea glenoidea 'SUBCRÍTICA' superior al 13.5% ya produce malos resultados funcionales y alta recidiva con un Bankart aislado en atletas de alta demanda.",
                        ],
                        "figura": fig_svg("r2-dep-hombro-manguito", "Cálculo del concepto Glenoid Track (on-track vs off-track) y umbrales de pérdida ósea glenoidea (<13.5% vs >20%)."),
                    },
                    {
                        "titulo": "Algoritmo quirúrgico en inestabilidad anterior: Bankart, Remplissage y Latarjet",
                        "rotulos": [
                            "Pérdida ósea <13.5% on-track: reparación artroscópica de Bankart",
                            "Pérdida <13.5% off-track: Bankart + Remplissage del infraespinoso",
                            "Pérdida crítica (>20%) o subcrítica (>13.5% en contacto): cirugía de Latarjet",
                        ],
                        "puntos": [
                            "Con la TC 3D y el cálculo bipolar en mano, el algoritmo quirúrgico de inestabilidad anterior es cristalino: 1) si la pérdida ósea glenoidea es mínima (<13.5%) y la lesión es ON-TRACK, la reparación artroscópica de Bankart (reinsertando y tensando el labrum anteroinferior con al menos 3 a 4 anclas en las posiciones de 5:30 a 3:00 en hombro derecho) ofrece excelentes resultados; 2) si la pérdida glenoidea es <13.5% pero el Hill-Sachs es grande y OFF-TRACK, añadir el procedimiento de REMPLISSAGE (rellenar el defecto de Hill-Sachs fijando artroscópicamente la cápsula posterior y el tendón del infraespinoso dentro de la muesca, volviéndola extraarticular para que deje de enganchar) iguala las tasas de estabilidad con mínima pérdida de rotación externa.",
                            "3) Cuando existe pérdida ósea glenoidea CRÍTICA (>20%), fracaso de un Bankart previo, o pérdida SUBCRÍTICA (>13.5–15%) en un atleta joven de deportes de contacto/colisión (rugby, futbol americano, artes marciales), el tratamiento estándar de oro es la transferencia ósea de la apófisis coracoides o PROCEDIMIENTO DE LATARJET (abierto por abordaje deltopectoral pasando por una división horizontal del subescapular o artroscópico en centros expertos).",
                            "El éxito extraordinario del Latarjet (tasas de recidiva <3–5%) se explica por su 'EFECTO TRIPLE BLOQUEO': primero, el bloque óseo de la coracoides amplía físicamente la superficie anteroinferior de la glena; segundo, el tendón conjunto (coracobraquial y porción corta del bíceps) al pasar a través del subescapular crea una 'hamaca muscular dinámica' que bloquea la cabeza humeral justo en la posición de riesgo (abducción + rotación externa); y tercero, la sutura del ligamento coracoacromial remanente refuerza la cápsula anterior. Sus riesgos técnicos obligan a proteger el nervio musculocutáneo y el nervio axilar, y a colocar el bloque óseo al ras del cartílago glenoideo (nunca prominente lateralmente -> artrosis rápida).",
                        ],
                        "figura": fig_png("bases-nb3-deltopectoral", "Abordaje deltopectoral utilizado en la transferencia coracoidea de Latarjet protegiendo vena cefálica y nervio musculocutáneo."),
                    },
                    {
                        "titulo": "Inestabilidad posterior, multidireccional (MDI) y lesiones SLAP",
                        "rotulos": [
                            "Inestabilidad posterior: convulsiones, descarga eléctrica y signo de la bombilla",
                            "Inestabilidad multidireccional (MDI) e hiperlaxitud: rehabilitación primero siempre",
                            "Lesiones SLAP (Snyder I–IV): reparación en jóvenes lanzadores vs tenodesis del bíceps en >35–40 años",
                        ],
                        "puntos": [
                            "La inestabilidad POSTERIOR representa solo el 2–5% de las luxaciones, pero es la más frecuentemente pasada por alto en urgencias: sospecha siempre luxación posterior bloqueada tras convulsiones tónico-clónicas, descargas eléctricas o traumas de alta energía si el paciente llega con el brazo atrapado en rotación interna e imposibilidad absoluta para la rotación externa pasiva (en la AP simple da el 'signo de la bombilla'; la proyección AXILAR o TC la confirma siempre). En atletas jóvenes (linieros de futbol americano, levantadores de pesas) la inestabilidad posterior recurrente produce dolor posterior (prueba de Kim y Jerk positivas) y se trata con fisioterapia o plicatura/reparación del Bankart posterior.",
                            "La inestabilidad MULTIDIRECCIONAL (MDI: subluxación sintomática en al menos dos direcciones con signo del surco inferior positivo persistente en rotación externa y frecuentemente escala de Beighton >=4/9) es un trastorno congénito de hiperlaxitud capsular, NO un problema quirúrgico de entrada: su tratamiento de primera línea es un programa intenso de 6 meses de rehabilitación neuromuscular del manguito y estabilizadores escapulares, reservando la plicatura capsular artroscópica pancapsular solo para fracasos refractarios.",
                            "Por último, las lesiones SLAP (Superior Labrum Anterior to Posterior, clasificación de Snyder I–IV; siendo la tipo II el desprendimiento real del anclaje del bíceps del tubérculo supraglenoideo) son frecuentemente sobrediagnosticadas en RM en adultos >40 años. La evidencia actual es contundente: la reparación artroscópica de SLAP tipo II se reserva casi exclusivamente para atletas jóvenes (<30–35 años) lanzadores o de alta demanda sin tendinosis bicipital; en pacientes mayores de 35–40 años la TENODESIS SUBPECTORAL O SUPRAPECTORAL DE LA PORCIÓN LARGA DEL BÍCEPS ofrece mucho mejor alivio del dolor, menor rigidez y mayor retorno al deporte que reparar el labrum superior.",
                        ],
                        "figura": fig_svg("r2-dep-hombro-manguito", "Estrategia diferencial en inestabilidad posterior, multidireccional y lesiones SLAP según edad y demanda."),
                        "ejercicio": {
                            "pregunta": "Un tenista recreativo de 46 años presenta dolor profundo en el hombro que empeora al sacar; la RM y artroscopía muestran una lesión SLAP tipo II con tenosinovitis degenerativa de la porción larga del bíceps. ¿Qué técnica quirúrgica ofrece mejores resultados y menor rigidez a los 46 años?",
                            "respuesta": "Tenodesis de la porción larga del bíceps (subpectoral o suprapectoral), que supera claramente a la reparación artroscópica del SLAP en mayores de 35–40 años.",
                        },
                    },
                    {
                        "titulo": "Patología de la porción larga del bíceps y articulación acromioclavicular",
                        "rotulos": [
                            "Tenotomía frente a tenodesis del bíceps (deformidad de Popeye y calambres)",
                            "Artrosis acromioclavicular sintomática y osteólisis distal clavicular",
                            "Discinesia escapular como acompañante constante del hombro doloroso",
                        ],
                        "puntos": [
                            "La porción larga del bíceps es un generador frecuentísimo de dolor anterior del hombro asociado a desgarros del manguito (especialmente del subescapular, que desestabiliza la polea bicipital medial). Cuando está inflamada, subluxada o parcialmente desgarrada, las dos opciones quirúrgicas son: TENOTOMÍA simple (rápida, rehabilitación inmediata y excelente alivio del dolor, ideal en pacientes >60–65 años de baja demanda estética, asumiendo ~20–30% de signo de Popeye y ocasionales calambres en supinación) y TENODESIS (preferida en jóvenes, trabajadores manuales y deportistas para preservar fuerza de supinación y contorno estético sin Popeye).",
                            "Diferencia el dolor subacromial del dolor de la articulación ACROMIOCLAVICULAR (dolor puntual localizado con un dedo sobre la AC, prueba de aducción horizontal cruzada o 'cross-body adduction' positiva): tanto la artrosis AC sintomática como la osteólisis distal de la clavícula en levantadores de pesas se manejan primero con modificación de banca plana, AINEs e infiltración guiada; si fracasan, la resección artroscópica de 5–8 mm de clavícula distal (procedimiento de Mumford, preservando siempre los ligamentos acromioclaviculares superiores y posteriores para evitar inestabilidad horizontal) resuelve el dolor.",
                            "Evalúa siempre la cintura escapular desde atrás durante la elevación: corregir la discinesia escapular (serrato anterior y trapecio inferior) es tan importante en la rehabilitación como fortalecer el manguito.",
                        ],
                        "figura": fig_png("sup-nb3-acromioclavicular", "Anatomía ligamentaria acromioclavicular y coracoclavicular a preservar durante procedimientos del hombro anterior y superior."),
                    },
                    {
                        "titulo": "Resumen integrado de decisiones en el hombro deportivo",
                        "rotulos": [
                            "Cuatro reglas rápidas de consultorio que evitan errores mayores en hombro",
                            "Protocolo básico de rehabilitación tras manguito rotador y Bankart/Latarjet",
                            "Integración clínica entre edad, imagen y objetivo funcional",
                        ],
                        "puntos": [
                            "Recuerda siempre cuatro reglas maestras del hombro de R2: primera, luxación anterior en >40 años exige descartar rotura aguda del manguito rotador; segunda, luxación en paciente con convulsiones exige proyección axilar para descartar luxación posterior bloqueada; tercera, toda inestabilidad recurrente exige cuantificar pérdida ósea glenoidea en TC 3D antes de entrar a sala; y cuarta, ante pérdida simétrica de movilidad pasiva piensa en hombro congelado antes de operar tendones.",
                            "En el postoperatorio de reparación del manguito rotador protege la sutura tendón-hueso con cabestrillo 4 a 6 semanas (pendulares y movilidad pasiva precoz según tamaño del desgarro), iniciando movilidad activa a las 6 semanas y fortalecimiento recién a las 12 semanas (retorno deportivo completo a los 6 meses).",
                            "Tras un Bankart artroscópico limita la rotación externa pasiva forzada las primeras 4–6 semanas; tras un Latarjet confirma consolidación del injerto coracoideo en radiografía/TC a las 12 semanas antes de autorizar deportes de contacto (4–6 meses).",
                        ],
                        "figura": fig_png("proc-nb3-infiltracion-hombro", "Integración anatómica de la rehabilitación progresiva y protección tendinosa-capsular en el hombro deportivo."),
                    },
                ],
                "guias": [
                    {"nombre": "AAOS Clinical Practice Guideline — Management of Rotator Cuff Injuries", "anio": 2019, "url": "https://www.aaos.org/quality/quality-programs/upper-extremity-programs/"},
                    {"nombre": "Di Giacomo G, Itoi E, Burkhart SS — Evolving Concept of Bipolar Bone Loss and the Hill-Sachs Lesion: From Engaging to On-Track/Off-Track (Arthroscopy)", "anio": 2014, "url": "https://pubmed.ncbi.nlm.nih.gov/24384275/"},
                    {"nombre": "Shaha JS et al. — Redefining 'Critical' Bone Loss in Shoulder Instability: Functional Outcomes Worsen With Subcritical >13.5% Bone Loss (AJSM)", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/25883168/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Qué maniobras clínicas evalúan específicamente el tendón subescapular y cuál es la más sensible para desgarros parciales?", "Belly-press (Napoleón), lift-off (Gerber) y bear-hug ('abrazo del oso', la más sensible para desgarros parciales superiores)."),
                card(2, "¿Qué hallazgo en la exploración física distingue rápidamente una capsulitis adhesiva (hombro congelado) de un desgarro simple del manguito?", "La pérdida simétrica de la movilidad PASIVA (especialmente rotación externa pasiva bloqueada) con radiografía sin artrosis ni luxación posterior."),
                card(3, "¿Qué grados de infiltración grasa de Goutallier en RM sagital y qué espacio acromiohumeral predicen mal pronóstico de sutura del manguito?", "Goutallier grados 3 y 4 (>=50% grasa en el vientre muscular) y espacio acromiohumeral <6–7 mm."),
                card(4, "¿Cuál es la cirugía de elección en un paciente >65–70 años con desgarro masivo irreparable del manguito, pseudoparálisis y artrosis (Hamada 4–5)?", "Artroplastia reversa total de hombro (RSA)."),
                card(5, "Ante una primera luxación anterior de hombro en un paciente MAYOR de 40 años, ¿qué lesión asociada es obligatorio descartar?", "Rotura aguda del manguito rotador (mediante exploración de fuerza tras reducir y ecografía o RM precoz)."),
                card(6, "¿Cómo se define el ancho de la pista glenoidea ('Glenoid Track') y qué significa una lesión OFF-TRACK?", "GT = 0.83 × diámetro glenoideo - pérdida ósea anterior. Si el intervalo de Hill-Sachs > GT es OFF-TRACK, lo que indica riesgo alto de enganche y recidiva con Bankart aislado."),
                card(7, "¿Qué técnica artroscópica complementa al Bankart cuando la pérdida glenoidea es <13.5% pero el Hill-Sachs es OFF-TRACK?", "Procedimiento de Remplissage (fijación de cápsula posterior e infraespinoso dentro de la muesca de Hill-Sachs volviéndola extraarticular)."),
                card(8, "¿Qué porcentaje de pérdida ósea glenoidea indica cirugía ósea de Latarjet (crítica vs subcrítica)?", "Pérdida crítica >20% en cualquier paciente, o pérdida subcrítica >13.5–15% en atletas jóvenes de deportes de contacto/alta demanda (Shaha)."),
                card(9, "¿En qué consiste el 'efecto triple bloqueo' de la transferencia coracoidea de Latarjet?", "1) Tope óseo coracoideo ampliando la glena; 2) hamaca dinámica del tendón conjunto cruzando el subescapular en abducción/RE; 3) refuerzo capsular con ligamento coracoacromial."),
                card(10, "¿Cuál es el signo clínico cardinal de una luxación posterior bloqueada de hombro (convulsiones/descarga) y qué proyección la confirma?", "Bloqueo absoluto de la rotación externa pasiva (brazo fijo en rotación interna); se confirma con proyección axilar (o TC), además del 'signo de la bombilla' en AP."),
                card(11, "¿Cuál es el tratamiento de primera línea en la inestabilidad multidireccional (MDI) con hiperlaxitud?", "Rehabilitación intensiva de 6 meses enfocada en manguito rotador y estabilizadores escapulares (cirugía de plicatura solo si falla)."),
                card(12, "¿Por qué en pacientes >35–40 años con lesión SLAP tipo II sintomática se prefiere tenodesis del bíceps sobre reparación del SLAP?", "Porque ofrece mayor alivio del dolor, menor rigidez postoperatoria y mayor tasa de retorno al deporte evitando reoperaciones por dolor bicipital residual."),
            ],
            "preguntas": [
                preg(1, "Un jugador de rugby de 22 años suma cuatro luxaciones anteriores de hombro derecho. La TC 3D con sustracción humeral muestra una pérdida ósea anteroinferior de la glena del 21% y una lesión de Hill-Sachs profunda off-track. ¿Cuál es el procedimiento quirúrgico con menor tasa de recidiva?", [
                    ("Transferencia ósea coracoidea de Latarjet (aprovechando su efecto triple bloqueo óseo, de hamaca tendinosa y capsular).", True, "Correcto: con pérdida ósea glenoidea crítica >20% en un atleta de contacto, el Latarjet es el estándar de oro con tasas de recidiva <5%."),
                    ("Reparación artroscópica aislada del labrum de Bankart.", False, "Con >20% de pérdida ósea glenoidea, un Bankart blando aislado fracasa en >50–65% de los casos."),
                    ("Fisioterapia exclusiva durante 12 meses.", False, "En un atleta joven con 4 luxaciones y defecto óseo del 21%, el manejo conservador garantiza luxaciones continuas."),
                    ("Prótesis reversa total de hombro.", False, "Inapropiada en un joven de 22 años sin artrosis."),
                ]),
                preg(2, "Un basquetbolista de 21 años con inestabilidad anterior recurrente tiene en su TC 3D una pérdida ósea glenoidea leve del 7%, pero el cálculo bipolar muestra que su Hill-Sachs es OFF-TRACK (enganchante). ¿Qué combinación artroscópica resuelve ambas lesiones con baja morbilidad?", [
                    ("Reparación artroscópica de Bankart combinada con procedimiento de Remplissage del infraespinoso en el defecto de Hill-Sachs.", True, "Correcto: con pérdida glenoidea <13.5% y Hill-Sachs off-track, Bankart + Remplissage convierte la lesión en extraarticular logrando altísima estabilidad."),
                    ("Reparación aislada de Bankart ignorando el Hill-Sachs off-track.", False, "Una lesión off-track sin remplissage ni tope óseo mantiene alta tasa de recurrencia."),
                    ("Tenotomía aislada del bíceps.", False, "No estabiliza la inestabilidad anterior."),
                    ("Acromioplastia subacromial aislada.", False, "Irrelevante para la inestabilidad glenohumeral."),
                ]),
                preg(3, "Una mujer de 54 años diabética consulta por dolor insidioso de hombro izquierdo de 5 meses con incapacidad para peinarse o abrocharse el sostén. En la exploración, tanto la elevación activa como la PASIVA llegan solo a 90° y la rotación externa PASIVA está bloqueada en 5° (frente a 60° en el lado sano). Las radiografías son completamente normales. ¿Cuál es el diagnóstico más probable?", [
                    ("Capsulitis adhesiva (hombro congelado).", True, "Correcto: la pérdida simétrica de movilidad activa Y PASIVA con radiografías normales en paciente diabética es patognomónica de capsulitis adhesiva."),
                    ("Desgarro agudo aislado del supraespinoso.", False, "Un desgarro del manguito limita la elevación activa pero conserva movilidad PASIVA normal."),
                    ("Luxación anterior recidivante.", False, "No hay trauma ni aprensión, y las Rx son normales."),
                    ("Artrosis glenohumeral avanzada Hamada 5.", False, "Las radiografías son completamente normales."),
                ]),
                preg(4, "Un varón activo de 52 años sufre una caída directa sobre el hombro derecho y desde ese día no logra elevar el brazo. La RM realizada a las 3 semanas confirma una rotura aguda de espesor completo del supraespinoso e infraespinoso retraída 2 cm, con infiltración grasa Goutallier grado 0. ¿Cuál es la conducta recomendada?", [
                    ("Reparación artroscópica temprana del manguito rotador (<3 meses) antes de que aparezca retracción fija o atrofia grasa irreversible.", True, "Correcto: los desgarros agudos traumáticos de espesor completo en pacientes activos con buen músculo (Goutallier 0–1) obtienen sus mejores resultados con reparación temprana."),
                    ("Observar durante 2 años esperando ver si cicatriza espontáneamente.", False, "Un desgarro completo retraído no cicatriza solo y en 2 años desarrolla infiltración grasa irreversible Goutallier 3–4."),
                    ("Colocar una prótesis reversa primaria de inmediato a los 52 años con músculo sano.", False, "A los 52 años con Goutallier 0 el manguito es perfectamente reparable."),
                    ("Infiltrar corticoides mensualmente durante un año.", False, "Empeora la calidad tendinosa y retrasa la reparación definitiva."),
                ]),
                preg(5, "Un paciente de 38 años llega a urgencias tras una crisis convulsiva tónico-clónica con dolor intenso en el hombro derecho. Mantiene el brazo pegado al abdomen en rotación interna y es completamente imposible rotarlo pasivamente hacia afuera. La radiografía AP simple 'parece casi normal' pero la cabeza humeral luce redonda como una bombilla. ¿Qué proyección debes exigir de inmediato?", [
                    ("Proyección axilar de hombro (o TC) para confirmar una luxación posterior bloqueada de hombro.", True, "Correcto: más del 50% de las luxaciones posteriores se pierden si solo se pide proyección AP; el bloqueo de rotación externa y el signo de la bombilla obligan a pedir vista axilar."),
                    ("Proyección de Zanca exclusiva para articulación AC.", False, "No descarta luxación glenohumeral posterior."),
                    ("Proyección de Broden.", False, "Es una proyección de calcáneo."),
                    ("Ninguna; dar cabestrillo y AINEs por contractura postconvulsiva.", False, "Dejar una luxación posterior bloqueada provoca un defecto masivo de Hill-Sachs invertido que exige cirugía mayor."),
                ]),
                preg(6, "Un paciente de 48 años con dolor crónico de hombro sin luxaciones tiene una lesión SLAP tipo II confirmada por artro-RM y fracaso tras 4 meses de fisioterapia. ¿Qué procedimiento quirúrgico tiene mayor evidencia de alivio y menor rigidez a su edad?", [
                    ("Tenodesis de la porción larga del bíceps (subpectoral o suprapectoral).", True, "Correcto: en pacientes >35–40 años, la tenodesis bicipital supera a la reparación de SLAP tipo II en dolor, rigidez y tasa de reoperación."),
                    ("Reparación artroscópica de SLAP con cuatro anclas rígidas.", False, "En >40 años la reparación de SLAP se asocia a altas tasas de rigidez y dolor residual."),
                    ("Cirugía de Latarjet.", False, "No existe inestabilidad anterior ni pérdida ósea glenoidea."),
                    ("Resección de la clavícula distal (Mumford).", False, "No trata la patología del complejo bíceps-labrum."),
                ]),
                preg(7, "Una gimnasta de 17 años con hiperlaxitud generalizada (Beighton 7/9) acude por sensación de inestabilidad dolorosa de ambos hombros en múltiples direcciones y signo del surco inferior muy positivo que persiste en rotación externa, sin historia de trauma mayor. ¿Cuál es el tratamiento inicial obligatorio?", [
                    ("Rehabilitación supervisada intensiva de al menos 6 meses enfocada en manguito rotador y control escapular.", True, "Correcto: la inestabilidad multidireccional (MDI) es de manejo fundamentalmente conservador; solo se opera (plicatura capsular) si fracasa rehabilitación prolongada."),
                    ("Cirugía de Latarjet bilateral de entrada.", False, "Contraindicada en MDI atraumática sin pérdida ósea."),
                    ("Reparación de Bankart anterior aislada.", False, "Un gesto unidireccional en MDI desequilibra la cápsula y empeora la inestabilidad hacia el lado opuesto."),
                    ("Artrodesis glenohumeral.", False, "Totalmente absurdo en una gimnasta de 17 años."),
                ]),
                preg(8, "Un hombre de 59 años sufre su primera luxación anterior de hombro tras caer en bicicleta. Se reduce suavemente en urgencias y la radiografía de control es congruente sin fracturas. Tres semanas después sigue sin poder separar el brazo del cuerpo con fuerza 2/5 en abducción y rotación externa. ¿Qué lesión debes descartar con ecografía o RM?", [
                    ("Rotura aguda traumática del manguito rotador (presente en >30–50% de luxaciones en mayores de 40–50 años).", True, "Correcto: en mayores de 40 años la debilidad persistente tras una luxación anterior suele deberse a rotura del manguito rotador y/o lesión del nervio axilar."),
                    ("Complejo de Buford agudo.", False, "Es una variante anatómica congénita asintomática."),
                    ("Osteólisis distal de la clavícula.", False, "Se asocia a sobrecarga crónica de levantamiento de pesas, no a parálisis de abducción post-luxación."),
                    ("Enfermedad de Sever.", False, "Es apofisitis calcánea pediátrica."),
                ]),
            ],
            "caso": {
                "titulo": "Atleta de 23 años con inestabilidad anterior recurrente de hombro",
                "intro": "Un jugador amateur de futbol americano de 23 años acude tras su tercer episodio de luxación anterior del hombro derecho (el último ocurrido con un gesto mínimo al dormir con el brazo elevado).",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "La exploración confirma aprensión anterior franca desde 60° de abducción. Además de la RM, ¿qué estudio es IMPRESCINDIBLE antes de decidir si harás Bankart artroscópico o Latarjet?",
                        "opciones": [
                            {"t": "Tomografía computarizada con reconstrucción 3D y sustracción de la cabeza humeral para medir con precisión el porcentaje de pérdida ósea glenoidea (círculo perfecto) y el estatus on-track vs off-track del Hill-Sachs.", "ok": True, "next": "n2", "fb": "Exacto: el antecedente de luxarse durmiendo (baja energía) grita pérdida ósea bipolar significativa que la RM sola subestima."},
                            {"t": "Ningún estudio adicional; entrar directamente a poner tres anclas de Bankart.", "ok": False, "next": "n1", "fb": "Entrar a ciegas sin cuantificar el defecto óseo glenoideo es la causa número uno de fracaso del Bankart."},
                            {"t": "Solo una ecografía dinámica del bíceps.", "ok": False, "next": "n1", "fb": "La ecografía no mide la geometría ósea glenoidea ni la pista glenoidea."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "La TC 3D revela una pérdida ósea glenoidea anteroinferior del 18% (por encima del umbral subcrítico de 13.5% en deportes de contacto) y un Hill-Sachs claramente OFF-TRACK. ¿Qué cirugía eliges?",
                        "opciones": [
                            {"t": "Procedimiento de Latarjet (transferencia de la apófisis coracoides con el tendón conjunto fijada con dos tornillos al ras de la glena anteroinferior).", "ok": True, "next": "n3", "fb": "Correcto: un jugador de futbol americano con 18% de pérdida ósea glenoidea y Hill-Sachs off-track requiere restauración ósea más el efecto hamaca del Latarjet."},
                            {"t": "Bankart artroscópico aislado sin gesto óseo ni remplissage.", "ok": False, "next": "n2", "fb": "Tiene altísima probabilidad de fracaso en un atleta de contacto con 18% de pérdida ósea."},
                            {"t": "Tenodesis aislada del bíceps.", "ok": False, "next": "n2", "fb": "No trata la inestabilidad anterior ni la pérdida ósea."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Durante el abordaje deltopectoral y la fijación del injerto coracoideo en el Latarjet, ¿qué dos precauciones técnicas previenen sus complicaciones más clásicas?",
                        "opciones": [
                            {"t": "Proteger el nervio musculocutáneo (al movilizar el tendón conjunto) y el nervio axilar (al dividir horizontalmente el subescapular), y colocar el bloque óseo exactamente AL RAS del cartílago glenoideo (nunca prominente lateralmente).", "ok": True, "next": "fin", "fb": "Excelente: un bloque prominente lateralmente provoca artrosis precoz severa, mientras que un posicionamiento al ras y cuidadoso evita neuropraxias y artrosis."},
                            {"t": "Dejar el bloque de coracoides sobresaliendo 5 mm lateralmente sobre el cartílago para que haga un tope más fuerte.", "ok": False, "next": "n3", "fb": "Un injerto prominente lateralmente choca directamente con la cabeza humeral causando artrosis acelerada."},
                            {"t": "Seccionar completamente el tendón conjunto para que la coracoides quede libre.", "ok": False, "next": "n3", "fb": "Cortar el tendón conjunto elimina el crucial efecto hamaca dinámico del Latarjet."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: sospechaste pérdida ósea ante luxación de baja energía, cuantificaste con TC 3D, elegiste Latarjet por pérdida >13.5% en atleta de contacto y cuidaste nervios y rasante glenoidea.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Llegamos a la clase de hombro deportivo: manguito rotador e inestabilidad glenohumeral. Hoy vas a conectar la biomecánica de los pares de fuerza con la clasificación de Goutallier en resonancia, y vas a dominar el concepto de pista glenoidea para saber exactamente cuándo basta un Bankart, cuándo sumar Remplissage y cuándo pasar a Latarjet.",
                "puentes": [
                    "Empecemos por los pares de fuerza del manguito, las pruebas clínicas de cada tendón y cómo no confundir manguito con hombro congelado.",
                    "Entremos al manejo de desgarros del manguito rotador: agudo frente a crónico, grados de Goutallier y cuándo indicar prótesis reversa.",
                    "Pasemos a la inestabilidad anterior: Bankart, Hill-Sachs y el cálculo bipolar del Glenoid Track en tomografía 3D.",
                    "Veamos el algoritmo quirúrgico limpio: Bankart aislado, Bankart más Remplissage y el efecto triple bloqueo del Latarjet.",
                    "Revisemos la inestabilidad posterior bloqueada tras convulsiones, la inestabilidad multidireccional y por qué en SLAP mayores de cuarenta años gana la tenodesis.",
                    "Repasemos la porción larga del bíceps y la articulación acromioclavicular como generadores frecuentes de dolor anterior.",
                    "Cerremos con las cuatro reglas de oro y los tiempos reales de rehabilitación en manguito y estabilidad de hombro.",
                ],
                "cierre": "Excelente manejo del hombro deportivo. Graba cuatro claves: movilidad pasiva perdida piensa en hombro congelado, Goutallier tres y cuatro predice fracaso de sutura, luxación en mayor de cuarenta busca manguito roto, y pérdida glenoidea mayor de 13.5 a 20 por ciento en atletas de contacto pide Latarjet. Cerremos el bloque con tendinopatías y lesiones musculares deportivas.",
            },
        },

        # =====================================================================
        # TEMA 5: Tendinopatías y lesiones musculares deportivas
        # =====================================================================
        {
            "esquema": 1,
            "slug": "r2-dep-tendinopatias-musculo",
            "titulo": "Tendinopatías y lesiones musculares deportivas",
            "anio": "R2",
            "bloque": 6,
            "numero": 5,
            "estado": "educativo",
            "aprobado": None,
            "ilustracion": "Continuo tendinoso (Cook-Purdam), carga HSR y lesiones musculares BAMIC",
            "minutos": 18,
            "preguntaInicial": "Un tenista de 40 años acude por epicondilitis lateral crónica de 5 meses pidiendo 'una inyección de cortisona para jugar el fin de semana': ¿qué demostró el ensayo clínico aleatorizado de Coombes (JAMA) sobre los corticoides al año de seguimiento y qué tratamiento sí cura su tendón?",
            "repasoClase": [1, 3, 5, 7, 8],
            "resumen": {
                "intro": "Las tendinopatías por sobreuso y los desgarros musculares representan la mayoría absoluta de las consultas en medicina deportiva y ortopedia ambulatoria. Abandonar el viejo paradigma antiinflamatorio ('reposo + corticoide') para adoptar la biología moderna de la mecanotransducción (carga progresiva isométrica/excéntrica/HSR) y la clasificación anatómica BAMIC de las lesiones musculares transforma tus resultados clínicos desde el primer día.",
                "secciones": [
                    {
                        "titulo": "Biología de la tendinopatía: del mito de la 'tendinitis' al continuo de Cook y Purdam",
                        "rotulos": [
                            "Histología degenerativa (tendinosis): ausencia de infiltrado inflamatorio clásico",
                            "El modelo continuo de Cook y Purdam: reactiva, fallo reparativo y degenerativa",
                            "Por qué el reposo absoluto y los corticoides intratendinosos fracasan a largo plazo",
                        ],
                        "puntos": [
                            "El cambio conceptual más importante en patología tendinosa moderna fue abandonar el término 'tendinitis' por TENDINOPATÍA: las biopsias de tendones crónicamente dolorosos (Aquiles, rotuliano, extensor radial corto del carpo) NO muestran neutrófilos ni inflamación exudativa clásica, sino un proceso degenerativo de respuesta fallida a la sobrecarga ('hiperplasia angiofibroblástica' de Nirschl) caracterizado por desorganización de las fibras de colágeno tipo I, aumento de colágeno tipo III débil, proliferación de tenocitos redondeados, exceso de proteoglicanos con agua y neovascularización acompañada de neoinervación dolorosa.",
                            "Jill Cook y Craig Purdam ordenaron esta biología en un modelo continuo sumamente práctico en tres fases: 1) tendinopatía REACTIVA (respuesta aguda adaptativa de engrosamiento no inflamatorio tras un pico súbito de carga —ejemplo: doblar kilometraje de carrera—, completamente reversible reduciendo temporalmente la carga de almacenamiento de energía y haciendo ejercicios isométricos); 2) FALLO REPARATIVO ('tendon disrepair', desorganización inicial de matriz y neovasos); y 3) tendinopatía DEGENERATIVA (áreas focales de muerte celular y desestructuración irreversibles rodeadas de tejido sano que SÍ puede fortalecerse y adaptarse: 'trata la dona, no el agujero').",
                            "Entender esta histología explica dos fracasos clásicos: el reposo total prolongado empeora la tendinopatía porque el tendón pierde rigidez y tolerancia a la carga (al volver a correr duele peor); y las infiltraciones repetidas de CORTICOIDES —especialmente en tendones de carga como Aquiles o rotuliano— inhiben la síntesis de colágeno, empeoran los resultados a mediano/largo plazo y conllevan riesgo real de rotura tendinosa catastrófica.",
                        ],
                        "figura": fig_svg("r2-dep-tendinopatias", "Modelo continuo de Cook-Purdam, carga terapéutica HSR/excéntrica y clasificación muscular BAMIC."),
                    },
                    {
                        "titulo": "Tendinopatía de Aquiles y tendinopatía rotuliana: protocolos exactos de carga",
                        "rotulos": [
                            "Aquiles de porción media (2–6 cm) frente a insercional (deformidad de Haglund)",
                            "Protocolo excéntrico de Alfredson y resistencia lenta pesada (HSR)",
                            "Tendinopatía rotuliana ('rodilla del saltador'): manejo y prohibición de esteroides",
                        ],
                        "puntos": [
                            "La tendinopatía de Aquiles se divide en dos entidades con manejo distinto según su localización: la de PORCIÓN MEDIA (zona hipovascular a 2–6 cm proximal a la inserción calcánea, ~75% de los casos) y la INSERCIONAL (en la entesis calcánea, frecuentemente acompañada de bursitis retrocalcánea y prominencia ósea posterosuperior o 'deformidad de Haglund'). En la de porción media el estándar de oro es la carga progresiva durante al menos 12 semanas: ya sea el protocolo excéntrico de Alfredson (descensos lentos de talón en escalón con rodilla extendida y flexionada, 3×15 repeticiones dos veces al día) o el entrenamiento de resistencia lenta pesada (HSR: 3 sesiones/semana, igualmente eficaz y con mayor adherencia).",
                            "En cambio, en la tendinopatía de Aquiles INSERCIONAL el protocolo clásico de Alfredson bajando el talón por debajo de la horizontal en un escalón EMPEORA el dolor porque comprime mecánicamente la inserción contra el hueso calcáneo (Haglund): aquí los ejercicios excéntricos se realizan en SUELO PLANO sin superar la posición neutra del tobillo, combinados con taloneras elevadoras y, solo si fracasan 6 meses de manejo conservador, desbridamiento abierto, resección de la prominencia de Haglund y reinserción del tendón con anclas (o transferencia del FHL si la degeneración supera el 50%).",
                            "La tendinopatía rotuliana ('rodilla del saltador', dolor puntual en el polo inferior de la rótula en atletas de voleibol y baloncesto) responde a la misma lógica escalonada en cuatro fases: 1) analgesia con contracciones ISOMÉTRICAS sostenidas (5×45 segundos al 70% de contracción máxima); 2) fortalecimiento isotónico lento pesado (HSR o sentadilla declinada); 3) ejercicios pliométricos de almacenamiento de energía; y 4) retorno deportivo. Recuerda la prohibición absoluta: JAMÁS infiltres corticoides en el tendón de Aquiles ni en el tendón rotuliano.",
                        ],
                        "figura": fig_png("bases-nb3-tendon-entesis", "Anatomía microscópica de la entesis tendinosa y su adaptación biomecánica mediante mecanotransducción dirigida."),
                    },
                    {
                        "titulo": "Epicondilitis lateral, fascitis plantar y terapias adyuvantes (ondas de choque y PRP)",
                        "rotulos": [
                            "Epicondilitis lateral (ECRB) y la lección del ensayo clínico de Coombes (JAMA)",
                            "Fascitis plantar: estiramiento específico de fascia plantar y férula nocturna",
                            "Evidencia objetiva de ondas de choque extracorpóreas (ESWT) y PRP",
                        ],
                        "puntos": [
                            "La epicondilitis lateral ('codo de tenista') afecta característicamente el origen tendinoso del EXTENSOR RADIAL CORTO DEL CARPO (ECRB) en el epicóndilo lateral (dolor a la extensión resistida de muñeca y del tercer dedo con codo extendido). Aunque el 80–90% resuelven en 6 a 12 meses con educación, modificación de agarre, cincha epicondílea y ejercicios excéntricos/isométricos de extensores de muñeca, durante décadas se infiltraron rutinariamente corticoides. El emblemático ensayo aleatorizado de Coombes (JAMA 2013) demostró un hallazgo que todo R2 debe recordar: la infiltración de corticoide dio alivio rápido a las 4 semanas, PERO produjo tasas de recurrencia altísimas y resultados significativamente PEORES al año de seguimiento comparada con placebo o fisioterapia. La cirugía (desbridamiento abierto o artroscópico de Nirschl respetando el ligamento colateral cubital lateral —LUCL— para no causar inestabilidad rotatoria posterolateral) se reserva solo para <5–10% refractarios tras 6–12 meses.",
                            "La fascitis plantar (fasciopatía degenerativa en la tuberosidad medial del calcáneo, sello clínico de 'dolor punzante en los primeros pasos de la mañana' que mejora tras caminar unos minutos) tiene >90% de resolución conservadora mediante estiramientos específicos de la fascia plantar (dorsiflexionando los dedos antes de levantarse de la cama), estiramiento del gastrocnemio, plantillas blandas de soporte de arco y férula nocturna en dorsiflexión; el 'espolón calcáneo' en la radiografía es solo un hallazgo incidental presente en muchos adultos sanos y NO es la causa del dolor ni requiere resecarse.",
                            "Entre los adyuvantes para tendinopatías crónicas refractarias (>3–6 meses de carga bien hecha), la terapia de ondas de choque extracorpóreas (ESWT) tiene buena evidencia en fascitis plantar crónica y tendinitis calcificante del hombro; el plasma rico en plaquetas (PRP rico en leucocitos) cuenta con evidencia favorable principalmente en epicondilitis lateral crónica refractaria frente a corticoides, pero evidencia inconsistente o negativa en tendinopatía de Aquiles y rotuliana, por lo que nunca sustituye a la rehabilitación con carga.",
                        ],
                        "figura": fig_png("sup-nb3-codo-mason-olecranon", "Inserción anatómica del extensor radial corto del carpo (ECRB) y protección del ligamento colateral cubital lateral en cirugía de epicondilitis."),
                        "ejercicio": {
                            "pregunta": "Durante el desbridamiento quirúrgico de una epicondilitis lateral refractaria de 14 meses (técnica de Nirschl), ¿qué estructura ligamentaria inmediatamente posterior al ecuador de la cabeza radial debes preservar intacta?",
                            "respuesta": "El ligamento colateral cubital lateral (LUCL); su sección iatrogénica provoca inestabilidad rotatoria posterolateral (PLRI) crónica del codo.",
                        },
                    },
                    {
                        "titulo": "Lesiones musculares deportivas: anatomía, clasificación BAMIC y pronóstico",
                        "rotulos": [
                            "Músculos biarticulares vulnerables y sitio de falla en la unión miotendinosa",
                            "Clasificación Británica de Lesiones Musculares en Atletismo (BAMIC 0–4 a/b/c)",
                            "Por qué las lesiones tipo 'c' (intratendinosas) cambian radicalmente el tiempo de baja",
                        ],
                        "puntos": [
                            "Los desgarros musculares indirectos por distensión ocurren casi siempre durante una contracción EXCÉNTRICA de alta velocidad en músculos BIARTICULARES ricos en fibras rápidas tipo II: los tres campeones son los isquiotibiales (especialmente la cabeza larga del bíceps femoral, lesión #1 en futbol y velocistas), el recto femoral del cuádriceps y la cabeza medial del gastrocnemio ('pierna del tenista' en adultos >35–45 años). El punto mecánicamente más vulnerable es la UNIÓN MIOTENDINOSA (MTJ), nunca el tendón sano central.",
                            "Las viejas escalas genéricas de 'grado I, II y III' se han visto superadas en medicina deportiva por la Clasificación Británica de Lesiones Musculares (BAMIC, Pollock y cols.), basada en resonancia magnética y altamente predictiva del tiempo de retorno y riesgo de re-rotura. Combina un número de severidad del 0 al 4 (0: RM normal; 1: lesión pequeña <10% de área transversal o <5 cm; 2: moderada 10–50% o 5–15 cm; 3: extensa >50% o >15 cm; 4: rotura completa de espesor total) con una LETRA ANATÓMICA decisiva: 'a' miofascial (periférica, pronóstico excelente y recuperación rápida en 2–3 semanas), 'b' miotendinosa (clásica, 3–6 semanas) y 'c' INTRATENDINOSA (el desgarro se extiende al tendón central intramuscular, con pérdida de tensión tendinosa).",
                            "Reconocer el sufijo 'c' en la RM es una perla de oro del R2: las lesiones musculares intratendinosas (2c y 3c, frecuentes en bíceps femoral y recto femoral) tardan mucho más en sanar (8 a 12 semanas frente a 3–4 semanas de una 2b) y presentan tasas de RE-ROTURA superiores al 40–60% si se intenta acelerar el retorno deportivo como si fuera un desgarro común.",
                        ],
                        "figura": fig_svg("r2-dep-tendinopatias", "Clasificación BAMIC (grados 0–4 y sufijos a/b/c) demostrando el pronóstico diferencial del compromiso intratendinoso."),
                    },
                    {
                        "titulo": "Urgencias y lesiones musculares quirúrgicas: avulsión isquiotibial, pectoral y cuádriceps",
                        "rotulos": [
                            "Avulsión proximal completa de isquiotibiales (indicación quirúrgica temprana)",
                            "Rotura del tendón del pectoral mayor y avulsiones apofisarias en adolescentes",
                            "Contusión grave de cuádriceps ('charley horse') y protocolo de flexión a 120°",
                        ],
                        "puntos": [
                            "Aunque >95% de los desgarros musculares deportivos son no quirúrgicos, tres roturas musculotendinosas mayores exigen diagnóstico rápido porque requieren reparación quirúrgica temprana en pacientes activos. Primera: la AVULSIÓN PROXIMAL COMPLETA DE ISQUIOTIBIALES de la tuberosidad isquiática (típica de esquí acuático o resbalón con cadera hiperflexionada y rodilla extendida, produciendo gran equimosis posterior del muslo y signo del 'cuerda de arco' ausente): se indica reparación quirúrgica con anclas en la tuberosidad isquiática (protegiendo el nervio ciático adyacente) cuando se arrancan los 3 tendones o >=2 tendones con retracción >2 cm, idealmente antes de 4–6 semanas.",
                            "Segunda: la rotura completa del tendón del PECTORAL MAYOR (clásica durante la fase excéntrica del press de banca, con asimetría evidente del pliegue axilar anterior al aducir el brazo): las roturas de la inserción humeral o unión miotendinosa distal en atletas se benefician claramente de reparación temprana en la corredera bicipital lateral. Tercera: en adolescentes deportistas (13–17 años) con dolor súbito pélvico tras esprintar o patear, piensa siempre en AVULSIONES APOFISARIAS (espina ilíaca anteroinferior por recto femoral, anterosuperior por sartorio, tuberosidad isquiática por isquiotibiales), tratadas habitualmente de forma conservadora salvo desplazamiento >1.5–2 cm en la tuberosidad isquiática.",
                            "Finalmente, ante una contusión directa severa del muslo anterior (hematoma intramuscular del cuádriceps o 'charley horse' por rodillazo en futbol/rugby), el riesgo principal es la miositis osificante traumática (10–20% en contusiones graves): la medida inmediata clásica basada en estudios de cadetes militares (Ryan y cols.) es inmovilizar la rodilla en FLEXIÓN MÁXIMA TOLERABLE (120°) con vendaje compresivo y hielo durante las primeras 24 horas para taponar el sangrado y mantener la longitud del cuádriceps, evitando masajes profundos, calor local y estiramientos pasivos agresivos.",
                        ],
                        "figura": fig_png("inf-nb3-femur-fuerzas", "Dinámica del cuádriceps e isquiotibiales y prevención de miositis osificante tras contusiones musculares severas."),
                    },
                    {
                        "titulo": "Rehabilitación deportiva moderna: del RICE al acrónimo PEACE & LOVE",
                        "rotulos": [
                            "PEACE en fase aguda: por qué evitar AINEs agresivos en los primeros días",
                            "LOVE en fase subaguda: carga progresiva, optimismo y vascularización",
                            "Prevención de re-roturas de isquiotibiales: ejercicios excéntricos nórdicos",
                        ],
                        "puntos": [
                            "El clásico acrónimo RICE de 1978 ha evolucionado hacia PEACE & LOVE (Dubois y Esculier, BJSM 2020), que cubre tanto el manejo agudo como la recuperación subaguda de lesiones de tejidos blandos. En los primeros días aplica PEACE: Protección (descarga breve 1–3 días evitando reposo prolongado), Elevación, Evitar modalidades Antiinflamatorias agresivas (los AINEs a dosis altas en los primeros 3–5 días pueden atenuar la señalización macrofágica que dirige la reparación muscular y tendinosa), Compresión elástica y Educación activa al paciente.",
                            "En cuanto cede el dolor agudo pasa a LOVE: Carga progresiva (Load —retomar carga guiada por síntomas tolerables <=3/10 en escala visual—), Optimismo (el catastrofismo y miedo al movimiento son predictores independientes de discapacidad crónica), Vascularización (ejercicio cardiovascular indoloro temprano que aumenta el flujo sanguíneo local) y Ejercicio activo específico restaurando fuerza, propiocepción y velocidad.",
                            "Para prevenir las altísimas tasas de recurrencia en lesiones de isquiotibiales (causa número uno de recaída en futbol), múltiples ensayos aleatorizados y metaanálisis confirman que los ejercicios excéntricos de alargamiento muscular —específicamente los NORDIC HAMSTRING CURLS— reducen la incidencia de lesiones nuevas y recurrentes de isquiotibiales hasta en un 50% al aumentar la longitud de los fascículos del bíceps femoral.",
                        ],
                        "figura": fig_svg("r2-dep-retorno-deporte", "Principios PEACE & LOVE y fortalecimiento excéntrico preventivo en medicina deportiva moderna."),
                    },
                    {
                        "titulo": "Fracturas por estrés en deportistas: alto riesgo frente a bajo riesgo",
                        "rotulos": [
                            "Tríada de la atleta femenina / síndrome RED-S (deficiencia energética relativa)",
                            "Fracturas por estrés de BAJO RIESGO (manejo conservador) frente a ALTO RIESGO (quirúrgico)",
                            "Las cinco fracturas por estrés de alto riesgo que jamás debes dejar pasar",
                        ],
                        "puntos": [
                            "Cuando un corredor o recluta militar consulta por dolor óseo localizado progresivo con el impacto sin trauma agudo, sospecha una FRACTURA POR ESTRÉS (la radiografía inicial es normal en el 50–70% durante las primeras 2–3 semanas; la RESONANCIA MAGNÉTICA es el estándar de oro diagnóstico). Evalúa siempre la deficiencia energética relativa en el deporte (RED-S, que engloba baja disponibilidad energética, disfunción menstrual/hormonal y baja densidad mineral ósea) más vitamina D y calcio.",
                            "La clasificación clínica más útil divide las fracturas por estrés en BAJO RIESGO (buena vascularidad, lado en compresión: tibia posteromedial, diáfisis del peroné, ramas púbicas, diáfisis del 2.º–4.º metatarsiano —curan en 6–8 semanas con reposo relativo de impacto sin cirugía—) y ALTO RIESGO (mala vascularidad o lado en TENSIÓN con alto riesgo de desplazamiento completo y pseudoartrosis).",
                            "Memoriza las CINCO fracturas por estrés de ALTO RIESGO que exigen descarga estricta inmediata y frecuente fijación quirúrgica profiláctica: 1) cuello femoral del lado de TENSIÓN (superolateral -> fijación quirúrgica urgente con tornillos canulados para evitar fractura desplazada y NAV); 2) cortical ANTERIOR de la tibia ('dreaded black line' -> reposo estricto o clavo intramedular); 3) escafoides tarsal (zona central avascular -> bota sin carga 6–8 sem o fijación); 4) base del quinto metatarsiano (zona 2/Jones -> tornillo intramedular en atletas); y 5) sesamoideos / maléolo medial vertical.",
                        ],
                        "figura": fig_png("inf-nb3-quinto-mtt", "Identificación de zonas de estrés de alto riesgo (base del 5.º MTT, escafoides tarsal, cuello femoral en tensión y cortical anterior tibial)."),
                    },
                ],
                "guias": [
                    {"nombre": "Cook JL, Purdam CR — Is Tendon Pathology a Continuum? A Pathology Model to Explain the Clinical Presentation of Load-Induced Tendinopathy (BJSM)", "anio": 2009, "url": "https://pubmed.ncbi.nlm.nih.gov/18812414/"},
                    {"nombre": "Coombes BK et al. — Effect of Corticosteroid Injection, Physiotherapy, or Both on Clinical Outcomes in Patients With Unilateral Lateral Epicondylalgia (JAMA RCT)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23385272/"},
                    {"nombre": "Dubois B, Esculier JF — Soft-Tissue Injuries Simply Need PEACE and LOVE (BJSM)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/31377722/"},
                ],
            },
            "tarjetas": [
                card(1, "¿Cuáles son las tres etapas del modelo continuo de tendinopatía de Cook y Purdam?", "1) Tendinopatía reactiva (reversible con ajuste de carga), 2) Fallo reparativo (disrepair) y 3) Tendinopatía degenerativa (tratar el tejido sano circundante)."),
                card(2, "¿Por qué el término moderno es 'tendinopatía' y no 'tendinitis' en lesiones crónicas por sobreuso?", "Porque histológicamente carecen de inflamación exudativa clásica y muestran desorganización del colágeno, hiperplasia angiofibroblástica y neovasos."),
                card(3, "¿Cuál es la diferencia clave de rehabilitación entre tendinopatía de Aquiles de porción media e insercional (Haglund)?", "Porción media (2–6 cm): excéntricos en escalón (Alfredson) o HSR. Insercional: excéntricos en SUELO PLANO sin dorsiflexión excesiva para no comprimir la inserción contra el calcáneo."),
                card(4, "¿Qué demostró el ensayo aleatorizado de Coombes (JAMA 2013) sobre la infiltración de corticoides en epicondilitis lateral?", "Alivio corto a las 4 semanas pero altísima recurrencia y resultados significativamente PEORES al año frente a fisioterapia o placebo."),
                card(5, "¿Qué tendón se afecta principalmente en la epicondilitis lateral y qué ligamento debe cuidarse si se opera?", "Se afecta el origen del extensor radial corto del carpo (ECRB); al desbridar se protege el ligamento colateral cubital lateral (LUCL) para evitar inestabilidad posterolateral."),
                card(6, "¿Cuál es el síntoma cardinal de la fascitis plantar y qué papel tiene el 'espolón calcáneo' en la radiografía?", "Dolor punzante en los primeros pasos de la mañana; el espolón calcáneo es un hallazgo incidental y NO es la causa del dolor ni se reseca."),
                card(7, "¿Qué significan los sufijos 'a', 'b' y 'c' en la clasificación muscular deportiva BAMIC (RM)?", "'a': miofascial (mejor pronóstico, 2–3 sem); 'b': miotendinosa (3–6 sem); 'c': intratendinosa (recuperación larga 8–12 sem y mayor riesgo de re-rotura)."),
                card(8, "¿Cuándo está indicada la reparación quirúrgica temprana en una avulsión proximal de isquiotibiales?", "Cuando se avulsionan los 3 tendones o >=2 tendones con retracción >2 cm de la tuberosidad isquiática en pacientes activos (idealmente <4–6 semanas)."),
                card(9, "¿Qué medida inmediata en las primeras 24 horas reduce la miositis osificante tras una contusión grave de cuádriceps ('charley horse')?", "Mantener la rodilla inmovilizada en flexión máxima tolerable (120°) con compresión y hielo durante 24 horas, evitando masajes profundos y calor."),
                card(10, "¿Qué ejercicio preventivo ha demostrado reducir hasta en un 50% las lesiones de isquiotibiales en atletas?", "Los ejercicios excéntricos nórdicos de isquiotibiales ('Nordic hamstring curls')."),
                card(11, "¿Qué significa el acrónimo PEACE & LOVE en rehabilitación de lesiones de partes blandas?", "PEACE (agudo): Protección, Elevación, Evitar AINEs agresivos, Compresión, Educación. LOVE (subagudo): Carga (Load), Optimismo, Vascularización, Ejercicio."),
                card(12, "¿Cuáles son las cinco fracturas por estrés de ALTO RIESGO que requieren manejo agresivo/quirúrgico?", "Cuello femoral lado de tensión (superolateral), cortical anterior de tibia ('dreaded black line'), escafoides tarsal, base del 5.º MTT (Jones) y sesamoideos/maléolo medial."),
            ],
            "preguntas": [
                preg(1, "Un tenista recreativo de 42 años acude por dolor lateral en el codo de 4 meses de evolución compatible con epicondilitis lateral (ECRB). Solicita una inyección de esteroides para 'curarse rápido'. Según el ensayo aleatorizado de Coombes (JAMA), ¿qué debes explicarle?", [
                    ("El corticoide solo da alivio transitorio de pocas semanas pero se asocia a alta recurrencia y PEORES resultados al año que la fisioterapia con carga progresiva (excéntricos/isométricos).", True, "Correcto: Coombes demostró que los corticoides perjudican la recuperación a largo plazo frente a la carga progresiva."),
                    ("Tres inyecciones mensuales de corticoide son el tratamiento curativo definitivo.", False, "Aumentan la degeneración tendinosa y el riesgo de rotura o atrofia subcutánea."),
                    ("Requiere resección inmediata del epicóndilo lateral esta semana.", False, "El 80–90% curan sin cirugía en 6–12 meses."),
                    ("Debe inmovilizar el brazo en yeso braquipalmar durante 8 semanas.", False, "El reposo rígido empeora la tolerancia a la carga del tendón."),
                ]),
                preg(2, "Un corredor de maratón de 36 años presenta tendinopatía de Aquiles INSERCIONAL asociada a prominencia de Haglund. Comenzó por su cuenta ejercicios de Alfredson bajando profundamente el talón en un escalón y su dolor empeoró drásticamente. ¿Por qué ocurrió y cómo lo corriges?", [
                    ("La dorsiflexión profunda en el escalón comprime la inserción del Aquiles contra la prominencia calcánea; debe modificar los ejercicios excéntricos/HSR a SUELO PLANO sin superar la posición neutra y usar talonera.", True, "Correcto: el descenso por debajo de la horizontal solo sirve en la porción media (2–6 cm), nunca en la insercional."),
                    ("Debe infiltrar corticoide directamente dentro de la inserción del Aquiles.", False, "Contraindicado por riesgo catastrófico de rotura completa del tendón de Aquiles."),
                    ("Debe bajar todavía más profundo en el escalón cargando 30 kg en una mochila.", False, "Aumentaría el pinzamiento óseo sobre la entesis."),
                    ("Necesita tenotomía percutánea completa del Aquiles.", False, "Absurdo en un corredor adulto."),
                ]),
                preg(3, "Un velocista de 24 años sufre un desgarro agudo de la cabeza larga del bíceps femoral. La resonancia magnética lo clasifica como BAMIC grado 2c (desgarro moderado que atraviesa el tendón central intramuscular). ¿Cómo impacta la letra 'c' tu pronóstico y plan de retorno?", [
                    ("El compromiso intratendinoso ('c') requiere un periodo de recuperación más prolongado (8–12 semanas) y criterios muy estrictos antes de esprintar, pues tiene la mayor tasa de re-rotura (>40–50% si se apura).", True, "Correcto: la extensión intratendinosa es el principal predictor de baja prolongada y recurrencia en BAMIC."),
                    ("La letra 'c' indica lesión puramente cutánea y puede volver a correr en 7 días.", False, "Totalmente opuesto; las lesiones rápidas periféricas son 'a' (miofasciales)."),
                    ("Todas las lesiones 2c requieren resección quirúrgica del bíceps femoral.", False, "La mayoría de las 2c se manejan conservadoramente con rehabilitación más cauta y progresiva."),
                    ("No cambia nada respecto a un desgarro miofascial grado 2a.", False, "El tiempo de baja y el riesgo de recaída son drásticamente mayores en 2c."),
                ]),
                preg(4, "Un hombre de 38 años cae haciendo esquí acuático con la cadera flexionada y la rodilla extendida, sintiendo un chasquido en el glúteo con gran hematoma en la cara posterior del muslo. La RM confirma avulsión completa de los tres tendones isquiotibiales proximales con retracción distal de 4.5 cm. ¿Cuál es el tratamiento de elección?", [
                    ("Reparación quirúrgica temprana (<4–6 semanas) reinsertando los tendones en la tuberosidad isquiática con anclas y protegiendo el nervio ciático.", True, "Correcto: la avulsión completa de los 3 tendones (o >=2 con >2 cm retracción) en un paciente activo ofrece resultados muy superiores con cirugía temprana; retrasarla causa fibrosis sobre el nervio ciático."),
                    ("Observación y estiramientos pasivos de cadera durante 6 meses.", False, "Deja debilidad severa, calambres, dificultad al sentarse y posible ciatalgia por cicatriz."),
                    ("Inmovilización con yeso pelvipédico en extensión completa.", False, "No aproxima unos tendones retraídos 4.5 cm."),
                    ("Infiltración de PRP en el hematoma glúteo.", False, "Inútil ante una avulsión completa retraída."),
                ]),
                preg(5, "Un jugador de futbol recibe un rodillazo directo severo en la cara anterior del muslo derecho ('charley horse') desarrollando un gran hematoma doloroso en el cuádriceps con pérdida rápida de flexión. ¿Qué intervención inmediata en las primeras 24 horas reduce mejor la rigidez y el riesgo de miositis osificante?", [
                    ("Colocar la rodilla en flexión máxima tolerable (~120°) con vendaje compresivo y hielo durante las primeras 24 horas, evitando masajes profundos y calor local.", True, "Correcto: el protocolo de flexión a 120° tampona el sangrado intramuscular, preserva la longitud muscular y reduce la miositis osificante."),
                    ("Aplicar calor húmedo y masaje profundo vigoroso desde la primera hora para disolver el coágulo.", False, "El calor y el masaje profundo aumentan el sangrado y disparan la miositis osificante."),
                    ("Inmovilizar la rodilla en extensión completa (0°) durante 3 semanas.", False, "Produce contractura severa del cuádriceps con pérdida prolongada de flexión."),
                    ("Infiltrar corticoide dentro del hematoma.", False, "No previene la miositis osificante y eleva el riesgo de infección del hematoma."),
                ]),
                preg(6, "Una corredora de fondo de 23 años con amenorrea secundaria de 8 meses consulta por dolor inguinal profundo al correr. La radiografía es normal pero la RM demuestra una línea de fractura por estrés en el borde SUPEROLATERAL (lado de tensión) del cuello femoral. ¿Cuál es la conducta inmediata?", [
                    ("Descarga absoluta inmediata (muletas/silla) y fijación quirúrgica profiláctica urgente con tornillos canulados (fractura por estrés de ALTO RIESGO), más abordaje multidisciplinario de RED-S.", True, "Correcto: una fractura por estrés del lado de TENSIÓN del cuello femoral tiene altísimo riesgo de completarse y desplazarse provocando necrosis avascular."),
                    ("Continuar corriendo a ritmo suave con AINEs 4 semanas.", False, "Riesgo inminente de fractura desplazada completa del cuello femoral."),
                    ("Tratarla como una fractura de bajo riesgo con solo 2 semanas de reposo.", False, "El lado superolateral es de altísimo riesgo (a diferencia del borde inferomedial en compresión <50%)."),
                    ("Artroscopía de cadera para limar el labrum.", False, "No estabiliza la fractura por estrés femoral."),
                ]),
                preg(7, "¿Cuál de las siguientes fracturas por estrés pertenece al grupo de BAJO RIESGO y suele consolidar predeciblemente con reposo relativo de impacto sin cirugía?", [
                    ("Fractura por estrés de la cortical posteromedial de la diáfisis tibial.", True, "Correcto: la tibia posteromedial (a diferencia de la cortical anterior en tensión) es de bajo riesgo y cura en 6–8 semanas sin cirugía."),
                    ("Fractura por estrés de la cortical ANTERIOR de la tibia ('dreaded black line').", False, "Es de alto riesgo por fuerzas de tensión y propensa a pseudoartrosis."),
                    ("Fractura por estrés del escafoides tarsal.", False, "Alto riesgo por pobre vascularidad central."),
                    ("Fractura por estrés del lado de tensión del cuello femoral.", False, "Emergencia relativa de alto riesgo."),
                ]),
                preg(8, "Un hombre de 49 años acude por dolor plantar agudo en los primeros pasos cada mañana. La radiografía lateral muestra un pequeño espolón óseo plantar en el calcáneo. ¿Cuál es la explicación y manejo de primera línea?", [
                    ("Fascitis plantar (fasciopatía degenerativa); el espolón es un hallazgo incidental que NO se opera; iniciar estiramientos específicos de la fascia plantar y gastrocnemio, soporte blando y férula nocturna.", True, "Correcto: >90% de las fascitis plantares resuelven con estiramiento específico y medidas conservadoras sin necesidad de resecar el espolón."),
                    ("Resección quirúrgica inmediata del espolón calcáneo porque es lo que pincha la planta.", False, "El espolón está en el origen del flexor corto de los dedos y está presente en muchos individuos asintomáticos."),
                    ("Inmovilización con yeso largo sin carga durante 3 meses.", False, "Sobretratamiento innecesario de primera línea."),
                    ("Bifosfonatos intravenosos para disolver el espolón.", False, "No tienen ningún papel en la fascitis plantar."),
                ]),
            ],
            "caso": {
                "titulo": "Atleta saltador de 25 años con tendinopatía rotuliana crónica",
                "intro": "Un jugador semiprofesional de voleibol de 25 años acude por dolor puntual en el polo inferior de la rótula derecha de 5 meses de evolución que ya limita sus saltos. Trae una ecografía que reporta 'tendinosis rotuliana con neovascularización sin rotura completa'.",
                "nodos": [
                    {
                        "id": "n1",
                        "texto": "El atleta te pregunta si puede ponerse una infiltración de corticoide hoy para jugar un torneo el domingo y luego descansar un mes completo sin hacer ejercicio. ¿Qué le explicas?",
                        "opciones": [
                            {"t": "Desaconsejar rotundamente el corticoide intratendinoso (riesgo de rotura rotuliana y peores resultados a largo plazo) y el reposo absoluto prolongado; explicar que el tendón degenerativo necesita carga terapéutica dosificada progresiva.", "ok": True, "next": "n2", "fb": "Exacto: el tendón rotuliano es un tendón de alta carga donde los corticoides son peligrosos y el reposo absoluto debilita aún más su capacidad de carga."},
                            {"t": "Infiltrar triamcinolona directamente en el centro del tendón rotuliano y autorizar el torneo.", "ok": False, "next": "n1", "fb": "Combinar corticoide intratendinoso con saltos máximos de voleibol expone a rotura aguda completa del tendón rotuliano."},
                            {"t": "Prohibir cualquier ejercicio de piernas durante 6 meses.", "ok": False, "next": "n1", "fb": "El desuso prolongado reduce la rigidez y tolerancia del tendón provocando recaída inmediata al volver."},
                        ],
                    },
                    {
                        "id": "n2",
                        "texto": "El paciente acepta rehabilitar bien su tendón. ¿Cuál es la secuencia correcta basada en evidencia para cargar progresivamente una tendinopatía rotuliana?",
                        "opciones": [
                            {"t": "Fase 1: isométricos sostenidos para analgesia; Fase 2: fortalecimiento isotónico lento pesado (HSR / sentadilla declinada tolerable <=3/10); Fase 3: pliométricos de almacenamiento de energía; Fase 4: retorno progresivo a saltos de voleibol.", "ok": True, "next": "n3", "fb": "Correcto: esta progresión respeta el modelo continuo de Cook y Purdam fortaleciendo el tejido sano y recuperando la tolerancia al ciclo estiramiento-acortamiento."},
                            {"t": "Empezar desde el día uno con 200 saltos pliométricos diarios al fallo.", "ok": False, "next": "n2", "fb": "La carga de almacenamiento de energía precoz sobre un tendón irritable dispara la fase reactiva y empeora el dolor."},
                            {"t": "Solo ultrasonido terapéutico pasivo y masajes durante 12 semanas.", "ok": False, "next": "n2", "fb": "Las terapias pasivas solas no generan mecanotransducción ni aumentan la capacidad mecánica del tendón."},
                        ],
                    },
                    {
                        "id": "n3",
                        "texto": "Durante el proceso el jugador te pregunta cuánto dolor es aceptable sentir mientras hace sus ejercicios de carga HSR y al día siguiente. ¿Cuál es la regla práctica de monitorización?",
                        "opciones": [
                            {"t": "Dolor leve tolerable durante el ejercicio (<=3–4/10) que ceda pronto y NO aumente el dolor matutino ni la rigidez a las 24 horas; si empeora a las 24 h se ajusta ligeramente la carga sin abandonar el programa.", "ok": True, "next": "fin", "fb": "Excelente: la regla de respuesta a las 24 horas ('carga semáforo') es la brújula clínica de oro en rehabilitación de tendinopatías."},
                            {"t": "Debe entrenar siempre con dolor de 9/10 para 'romper la fibrosis'.", "ok": False, "next": "n3", "fb": "El dolor intenso agrava la sobrecarga reactiva."},
                            {"t": "Si siente la más mínima molestia de 2/10 debe suspender todo por 2 meses.", "ok": False, "next": "n3", "fb": "Una molestia leve estable que no empeora a las 24 horas es completamente segura y esperada durante la remodelación."},
                        ],
                    },
                    {
                        "id": "fin",
                        "texto": "Caso completado: evitaste corticoides dañinos en tendón de carga, aplicaste la progresión de cuatro fases de Cook-Purdam y guiaste el retorno con la regla de respuesta a las 24 horas.",
                        "opciones": [],
                    },
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque de Medicina Deportiva con las consultas más frecuentes del día a día: tendinopatías crónicas, desgarros musculares y fracturas por estrés. Hoy vamos a desterrar la vieja 'tendinitis tratada con corticoide y reposo' para aplicar la carga terapéutica inteligente, la clasificación BAMIC y el protocolo PEACE and LOVE.",
                "puentes": [
                    "Empecemos entendiendo la histología degenerativa de las tendinopatías y las tres fases del continuo de Cook y Purdam.",
                    "Pasemos a los protocolos exactos de Aquiles de porción media frente a insercional y las cuatro fases de la tendinopatía rotuliana.",
                    "Revisemos la epicondilitis lateral con la lección del ensayo de Coombes en JAMA, la fascitis plantar y el papel real de ondas de choque y PRP.",
                    "Entremos a las lesiones musculares deportivas con la clasificación BAMIC y por qué el sufijo 'c' intratendinoso cambia todo el pronóstico.",
                    "Identifiquemos las lesiones musculares quirúrgicas urgentes —avulsión isquiotibial y pectoral mayor— y el truco de flexión a 120 grados en el charley horse.",
                    "Actualicemos la rehabilitación de tejidos blandos con PEACE and LOVE y los ejercicios nórdicos de isquiotibiales.",
                    "Cerremos con las cinco fracturas por estrés de alto riesgo que jamás debes dejar pasar en un atleta.",
                ],
                "cierre": "¡Bloque 6 de TyO R2 completado! Ya dominas artroscopía de rodilla y hombro, menisco, LCA, patelofemoral, cartílago, manguito, inestabilidad, tendinopatías y lesiones musculares. Solo nos queda el séptimo y último bloque de R2: Columna Básica, Metabolismo Óseo, Abordajes Clásicos y Metodología de la Investigación.",
            },
        },
    ]


def main() -> None:
    build_svgs()
    lessons = build_lessons()
    save_r2_block(6, lessons)


if __name__ == "__main__":
    main()
