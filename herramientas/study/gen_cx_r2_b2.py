"""Generador de Cirugía General R2 Bloque 2: Cirugía Hepatobiliar y Pancreática Intermedia.
Produce apps/study/galeria/cx-r2-b2.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,870–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r2-b2-svg-colecistectomia-lvb",
        "Colecistectomía difícil y lesión de vía biliar",
        "Cultura segura (CVS y B-SAFE) · Estrategias de rescate · CIO/ICG · Strasberg A–E",
        [
            ("Seguridad y CVS", "Visión crítica, B-SAFE y pausa quirúrgica", "Limpiar triángulo hepatocístico, despegar tercio inferior de placa cística y ver exactamente dos estructuras entrando a la vesícula; detenerse ante duda anatómica."),
            ("Rescate (Bailout)", "Colecistectomía subtotal, conversión o drenaje", "Subtotal fenestrada (más fuga biliar, menos cálculos recurrentes) vs. reconstitutiva (cierra remanente, riesgo de litiasis); conversión si mejora exposición, o colecistostomía."),
            ("Imagen Ductal", "Colangiografía intraoperatoria (CIO) e ICG", "CIO define anatomía aberrante, descarta litos y detecta lesiones en tiempo real; fluorescencia con verde de indocianina (ICG) mapea conductos sin radiación ni canulación."),
            ("Strasberg A–E", "Reconocimiento y referencia temprana a centro HPB", "A: fuga cístico/Luschka; B/C: sectorial aberrante; D: lesión lateral; E1–E5: transección principal. Si falta experiencia HPB: drenar y referir para hepaticoyeyunostomía en Y de Roux."),
        ],
        nota="La mejor reparación de una lesión de vía biliar ocurre en manos de un cirujano HPB experimentado; un intento improvisado compromete el pronóstico definitivo.",
    )
    write_clinical_svg(
        "cx-r2-b2-svg-coledocolitiasis-colangitis",
        "Coledocolitiasis y colangitis aguda",
        "Riesgo ASGE 2019 · CPRM/USE · Criterios de Tokio TG18 · CPRE vs. ELVB · Mirizzi",
        [
            ("Riesgo ASGE 2019", "Alto, intermedio y bajo para coledocolitiasis", "Alto: lito en colédoco, colangitis o BT >4 mg/dL + vía >6 mm (CPRE o ELVB). Intermedio: BT 1.8–4, dilatación o PFH alteradas (CPRM/USE). Bajo: colecistectomía directa."),
            ("Colangitis TG18", "Diagnóstico A+B+C y gravedad grados I, II y III", "A: inflamación sistémica; B: colestasis; C: dilatación o etiología en imagen. Grado III implica disfunción orgánica y exige descompresión biliar de urgencia inmediata."),
            ("Descompresión", "Antibióticos empíricos y drenaje biliar oportuno", "Cobertura contra bacilos gramnegativos entéricos y anaerobios según gravedad; drenaje endoscópico por CPRE (stent/esfinterotomía) o percutáneo CTPH si fracasa."),
            ("CPRE vs. ELVB", "Estrategia en un tiempo, Mirizzi y colecistectomía", "CPRE + colecistectomía en mismo internamiento (<72 h ideal) vs. exploración laparoscópica transcística/coledocotomía en un tiempo. Mirizzi tipo II–IV requiere plan HPB."),
        ],
        nota="En colangitis aguda grado III la descompresión biliar urgente controla la sepsis; tras CPRE exitosa la colecistectomía en la misma hospitalización previene recurrencias.",
    )
    write_clinical_svg(
        "cx-r2-b2-svg-pancreatitis-stepup",
        "Pancreatitis aguda grave y enfoque escalonado",
        "Atlanta revisada · WATERFALL · Nutrición enteral · Step-up en necrosis infectada",
        [
            ("Atlanta Revisada", "Cuatro colecciones y falla orgánica persistente", "<4 sem: colección líquida aguda (APFC) o necrótica aguda (ANC). >4 sem: pseudoquiste (sin necrosis) o necrosis encapsulada (WON). Grave = falla orgánica >48 h."),
            ("Soporte Temprano", "Reanimación moderada (WATERFALL) y vía enteral", "Ringer lactato moderado (1.5 mL/kg/h; bolo 10 mL/kg solo si hipovolemia) reduce sobrecarga hídrica. Nutrición enteral temprana preserva barrera intestinal; cero antibiótico profiláctico."),
            ("Enfoque Step-Up", "Posponer >=4 semanas, drenar y luego desbridar", "Ante necrosis infectada: carbapenémico + diferir a WON (>=4 sem), drenaje percutáneo o endoscópico transmural primero y escalar a VARD o necrosectomía endoscópica si no responde."),
            ("Complicaciones", "Pseudoquiste, pseudoaneurisma y litiasis biliar", "Pseudoquiste sintomático: cistogastrostomía endoscópica. Pseudoaneurisma (esplénica/GDA): angioembolización urgente. Biliar leve: colecistectomía en mismo ingreso; grave: diferida."),
        ],
        nota="Retrasar la intervención hasta la encapsulación (>=4 semanas) y evitar la necrosectomía abierta precoz reduce drásticamente falla orgánica y mortalidad (ensayo PANTER).",
    )
    write_clinical_svg(
        "cx-r2-b2-svg-quistes-abscesos-hepaticos",
        "Lesiones quísticas y abscesos hepáticos",
        "Absceso piógeno vs. amebiano · Quiste simple · Cistoadenoma mucinoso · Hidatidosis",
        [
            ("Absceso Piógeno", "Origen biliar/portal, drenaje percutáneo + antibióticos", "Klebsiella, E. coli, estreptococos y anaerobios. Primera línea: antibióticos IV + drenaje percutáneo guiado (catéter si >5 cm). Cirugía si ruptura, falla percutánea o patología biliar concomitante."),
            ("Absceso Amebiano", "E. histolytica, metronidazol + agente luminal", "Serología positiva y aspirado en 'pasta de anchoas'. Tratamiento médico con metronidazol + paromomicina; drenar solo si riesgo de ruptura en lóbulo izquierdo (>5 cm) o falla a 72 h."),
            ("Quistes Benignos", "Quiste simple vs. cistoadenoma biliar mucinoso", "Quiste simple asintomático: observar; si sintomático, fenestración laparoscópica amplia. Cistoadenoma mucinoso (tabiques, nódulos murales): resección completa por riesgo maligno."),
            ("Hidatidosis (OMS)", "E. granulosus: albendazol, PAIR o periquistectomía", "Estadios CE1–CE3a seleccionables para PAIR con albendazol perioperatorio; CE2/CE3b, quistes complicados o comunicación biliar requieren cirugía (periquistectomía) sin derrame."),
        ],
        nota="Nunca realices fenestración simple ante sospecha de cistoadenoma mucinoso ni punción sin protección en quiste hidatídico por riesgo de recidiva maligna o anafilaxia.",
    )
    write_clinical_svg(
        "cx-r2-b2-svg-patologia-bazo",
        "Patología quirúrgica del bazo y prevención OPSI",
        "Indicaciones hematológicas · Técnica laparoscópica · Bazos accesorios · Vacunación",
        [
            ("Indicaciones", "PTI refractaria, esferocitosis, AHAI y lesiones", "Esplenectomía laparoscópica en PTI crónica refractaria, esferocitosis hereditaria sintomática, anemia hemolítica autoinmune, quistes no parasitarios grandes y abscesos refractarios."),
            ("Técnica Quirúrgica", "Decúbito lateral derecho, hilio y cola pancreática", "Posición lateral derecha (gravedad retrae vísceras), división de vasos cortos y ligamentos, engrapado vascular hiliar protegiendo la cola pancreática y búsqueda de bazos accesorios (15–30 %)."),
            ("Prevención OPSI", "Vacunas 14 días antes o 14 días después y alarma", "Inmunizar contra Streptococcus pneumoniae, Neisseria meningitidis y Haemophilus influenzae tipo b; educar consulta inmediata y antibiótico de rescate ante cualquier fiebre >38 °C."),
            ("Preservación y TVP", "Trauma estable, preservación y trombosis portal", "En trauma esplénico estable preferir manejo no operatorio o angioembolización; vigilar trombosis esplenoportal posesplenectomía (especialmente en esplenomegalia o trastornos mieloproliferativos)."),
        ],
        nota="La búsqueda sistemática de bazos accesorios (hilio, ligamento esplenocólico y epiplón mayor) previene la recaída hematológica tras esplenectomía por PTI.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b2-colecistectomia-dificil-lvb",
            "numero": 1,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Colecistectomía difícil y lesión de vía biliar",
            "subtitulo": "Cultura de colecistectomía segura (CVS, B-SAFE, Parkland/Nassar), rescate subtotal, CIO/ICG, clasificación de Strasberg y referencia HPB",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Visión crítica de seguridad, regla B-SAFE, colecistectomía subtotal fenestrada vs. reconstitutiva, CIO/ICG y clasificación de Strasberg A–E",
            "preguntaInicial": "Durante una colecistectomía laparoscópica por colecistitis crónica escleroatrófica, el triángulo hepatocístico aparece fusionado por fibrosis densa y no logras despegar el infundíbulo de la placa hiliar tras 25 minutos de disección cuidadosa: ¿cómo aplicas las estrategias de rescate seguro y qué conducta seguirías si identificas una salida de bilis desde un conducto mayor?",
            "resumen": {
                "intro": "La colecistectomía laparoscópica es uno de los procedimientos más frecuentes en Cirugía General, pero la inflamación grave, la fibrosis crónica y las variantes anatómicas transforman una disección rutinaria en un escenario de alto riesgo para lesión de vía biliar (LVB), cuya incidencia persiste en 0.3 a 0.6 %. A nivel R2, el dominio técnico consiste tanto en ejecutar metódicamente la visión crítica de seguridad como en reconocer oportunamente cuándo detener la disección, usar imagen ductal intraoperatoria, ejecutar una estrategia de rescate y referir sin demora ni reparaciones improvisadas toda lesión biliar mayor.",
                "secciones": [
                    {
                        "titulo": "Cultura de colecistectomía segura: CVS, regla B-SAFE y pausa quirúrgica",
                        "rotulos": [
                            "Tres criterios de CVS",
                            "Referencias B-SAFE",
                            "Pausa quirúrgica",
                            "Escalas Parkland/Nassar",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b2-svg-colecistectomia-lvb",
                            "Algoritmo integral de colecistectomía segura, técnicas de rescate, imagen ductal y clasificación de Strasberg.",
                        ),
                        "puntos": [
                            "La visión crítica de seguridad (CVS) de Strasberg exige cumplir de manera estricta y verificada tres requisitos antes de colocar cualquier grapa o seccionar estructuras: limpiar por completo el triángulo hepatocístico de toda grasa y tejido fibroso, separar el tercio inferior de la vesícula de la placa cística hepática exponiendo el lecho, y confirmar con certeza que única y exclusivamente dos estructuras tubulares ingresan a la vesícula biliar (conducto y arteria císticos), documentándola fotográficamente cuando esté disponible.",
                            "La mnemotecnia B-SAFE orienta la navegación anatómica incluso en campos inflamados mediante referencias fijas: B (bile duct o conducto biliar común), S (surco de Rouvière, plano seguro por encima del cual debe mantenerse la disección), A (arteria hepática), F (fisura umbilical) y E (entérico, duodeno). Mantener la disección craneal a la línea imaginaria entre el surco de Rouvière y la base del segmento IVb evita lesiones graves.",
                            "La pausa quirúrgica obligatoria (time-out antes de clipar o cortar) detiene la inercia operatoria durante unos segundos para corroborar la CVS en vista anterior y posterior (técnica de doble vista), solicitar la opinión de un segundo cirujano ante duda anatómica y evitar el error cognitivo de ilusión óptica donde el colédoco alineado se confunde con un conducto cístico corto.",
                            "Las escalas intraoperatorias de dificultad como Parkland (grados 1 a 5 según inflamación, adherencias, necrosis o perforación) y Nassar (grados 1 a 4 considerando vesícula, pedículo cístico y adherencias) permiten objetivar precozmente la complejidad real del caso. Un grado Parkland 4 o 5 anticipa imposibilidad de lograr una CVS segura y justifica activar temprano estrategias de rescate.",
                        ],
                    },
                    {
                        "titulo": "Mecanismos de lesión biliar, variantes anatómicas y errores técnicos evitables",
                        "rotulos": [
                            "Ilusión clásica del colédoco",
                            "Lesión térmica y eléctrica",
                            "Variantes ductales clave",
                            "Lesión vasculobiliar",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Disciplina de campo quirúrgico, ergonomía de tracción lateral y control seguro de energía en disección biliar.",
                        ),
                        "puntos": [
                            "Más del 70 % de las lesiones mayores de vía biliar derivan de una percepción visual errónea (misidentification) y no de torpeza manual. Traccionar el infundíbulo en sentido cefálico alinea el conducto cístico con el colédoco; al contrario, la tracción inferolateral del infundíbulo abre el triángulo hepatocístico y separa claramente el ángulo entre el cístico y la vía biliar principal.",
                            "El uso excesivo o ciego de electrocauterio monopolar dentro del triángulo hepatocístico o cerca de la placa hiliar provoca quemaduras térmicas por conducción o acoplamiento capacitivo. Estas lesiones pasan inadvertidas durante la operación y debutan semanas después como estenosis isquémicas tardías de la confluencia hiliar o fugas biliares diferidas al desprenderse la escara necrótica.",
                            "Hasta en 20 a 30 % de los pacientes existen variaciones anatómicas relevantes: conducto sectorial posterior derecho desembocando en el cístico o hepático común, cístico paralelo de inserción baja o espiral medial, y arteria hepática derecha en 'joroba de oruga' (caterpillar hump) adosada al cuello vesicular. Cortar cualquier estructura antes de confirmar la placa cística pone en peligro estos conductos aberrantes.",
                            "Cuando se lesiona simultáneamente la vía biliar principal y la arteria hepática derecha se configura una lesión vasculobiliar, presente en 15 a 25 % de las LVB mayores. El compromiso arterial agrava la isquemia del plexo epicoledociano, acelera el colapso de reparaciones tempranas, puede provocar necrosis hepática segmentaria o abscesos y obliga a angiografía por TC durante el estudio especializado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colecistectomía difícil por colecistitis grado Parkland 4, observas un conducto de 4 mm en la profundidad del triángulo fibroso y una estructura vascular gruesa pulsátil muy adherida al cuello vesicular. ¿Qué maniobra inmediata previene una lesión vasculobiliar?",
                            "respuesta": "Suspende la disección dentro del triángulo hepatocístico, aplica una pausa quirúrgica y evita usar cauterio monopolar o colocar grapas a ciegas. Realiza imagen ductal (CIO/ICG) si es factible o cambia de inmediato a una estrategia de rescate como colecistectomía subtotal segura.",
                        },
                    },
                    {
                        "titulo": "Estrategias de rescate (bailout): subtotal fenestrada, reconstitutiva y alternativas",
                        "rotulos": [
                            "Subtotal fenestrada",
                            "Subtotal reconstitutiva",
                            "Conversión a cirugía abierta",
                            "Colecistostomía de rescate",
                        ],
                        "puntos": [
                            "Cuando la inflamación densa o la fibrosis impiden obtener la visión crítica de seguridad, el consenso SAGES/IHPBA y TG18 recomiendan activar una operación de rescate en lugar de insistir en la disección del hilio. La colecistectomía subtotal fenestrada reseca la mayor parte de la vesícula dejando abierta la porción infundibular adherida, extrae todos los cálculos, cauteriza la mucosa residual y puede suturar internamente el orificio del cístico.",
                            "La colecistectomía subtotal reconstitutiva reseca igualmente el cuerpo vesicular, evacua todos los litos y cierra el manguito infundibular remanente con sutura o engrapadora para reconstruir un pequeño muñón cerrado. Frente a la variante fenestrada, la reconstitutiva presenta menor tasa de fuga biliar posoperatoria temprana, pero mayor riesgo tardío de colecistitis recurrente o litiasis en la bolsa residual si se deja demasiado tejido.",
                            "La conversión a cirugía abierta es una decisión de madurez quirúrgica y nunca un fracaso; sin embargo, conviene recordar que convertir no disuelve por sí sola la fibrosis del triángulo hepatocístico ni elimina el riesgo de lesión biliar si se insiste en disecar el hilio congelado. Está indicada ante hemorragia no controlable por laparoscopía, imposibilidad de exposición adecuada, sospecha de fístula bilioentérica, lesión visceral concomitante o necesidad de palpación directa en un campo complejo, pudiendo combinarse con técnica subtotal.",
                            "La colecistostomía quirúrgica o percutánea representa la opción de rescate más conservadora en pacientes críticamente enfermos, sépticos inestables o con hipertensión portal grave y colaterales varicosas masivas alrededor del hilio. Permite descomprimir la vesícula, controlar la sepsis aguda y diferir una cirugía definitiva tras 6 a 8 semanas cuando disminuya el edema inflamatorio.",
                        ],
                    },
                    {
                        "titulo": "Imagen ductal intraoperatoria: colangiografía (CIO) y fluorescencia con ICG",
                        "rotulos": [
                            "Indicaciones de CIO",
                            "Lectura sistemática de CIO",
                            "Fluorescencia con ICG",
                            "Ultrasonido laparoscópico",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-via-biliar-ictericia",
                            "Anatomía del árbol biliar extrahepático e intrahepático como referencia para interpretar CIO y colangiografía fluorescente.",
                        ),
                        "puntos": [
                            "La colangiografía intraoperatoria (CIO) selectiva está fuertemente indicada cuando la anatomía del triángulo hepatocístico genera incertidumbre, cuando se sospecha lesión biliar en curso o ante sospecha de coledocolitiasis no aclarada preoperatoriamente. Aunque no elimina al 100 % las lesiones, permite detectar precozmente una disección errónea del colédoco antes de seccionarlo por completo.",
                            "Toda CIO debe interpretarse sistemáticamente comprobando cinco elementos esenciales: paso libre de contraste al duodeno, ausencia de defectos de llenado sugestivos de litos, visualización nítida de los conductos hepáticos derecho e izquierdo (incluyendo sus ramas sectoriales para descartar transección aberrante), calibre ductal normal y ausencia de extravasación hacia el lecho quirúrgico.",
                            "La colangiografía por fluorescencia con verde de indocianina (ICG) administrado por vía intravenosa entre 45 minutos y varias horas antes de la incisión (excreción biliar exclusiva) permite mapear en tiempo real el árbol biliar extrahepático con cámara de infrarrojo cercano sin radiación ionizante ni necesidad de canular el cístico. Su limitación principal es la penetración tisular restringida (<10 mm) en inflamación o grasa muy gruesa.",
                            "El ultrasonido laparoscópico intraoperatorio constituye un complemento no invasivo de gran valor en manos entrenadas para localizar el colédoco, la vena porta y la arteria hepática derecha antes de disecar, así como para confirmar coledocolitiasis. Ninguna modalidad de imagen sustituye a la disciplina de la CVS, pero juntas reducen errores catastróficos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Realizas una CIO ante duda anatómica y observas llenado del colédoco distal con paso al duodeno, pero no se pintan los conductos hepáticos proximales ni las ramas intrahepáticas. ¿Qué sospechas y cuál es la conducta inmediata?",
                            "respuesta": "Sospecha canulación directa del conducto biliar común (colédoco) confundido con el cístico o una obstrucción/clipaje proximal de la vía biliar principal. Detén de inmediato toda disección o corte, no coloques más grapas, mantén la anatomía estable y solicita apoyo HPB urgente.",
                        },
                    },
                    {
                        "titulo": "Clasificación de Strasberg (A–E) y diagnóstico posoperatorio de lesión biliar",
                        "rotulos": [
                            "Tipos A, B, C y D",
                            "Lesiones mayores E1–E5",
                            "Presentación posoperatoria",
                            "Estudio de imagen completo",
                        ],
                        "puntos": [
                            "La clasificación de Strasberg categoriza las lesiones biliares laparoscópicas con implicación pronóstica y terapéutica directa: tipo A corresponde a fuga de conductos menores en continuidad con la vía principal (muñón cístico o conductos subvesiculares de Luschka); tipo B es oclusión de un conducto sectorial derecho aberrante; tipo C es sección con fuga del mismo sin continuidad; y tipo D es lesión lateral (<50 % circunferencia) del conducto principal.",
                            "El tipo E engloba las lesiones circunferenciales o transecciones de la vía biliar principal, subclasificadas según Bismuth de acuerdo con la distancia a la confluencia hiliar: E1 (>2 cm distal), E2 (<2 cm distal), E3 (en la confluencia intacta), E4 (destrucción de la confluencia separando hepáticos derecho e izquierdo) y E5 (lesión combinada de la vía principal y un conducto sectorial derecho).",
                            "Cuando la LVB no se identifica en el quirófano, suele manifestarse en los primeros días con dolor abdominal persistente, náusea, fiebre, bilioma, fuga de bilis por drenaje o ictericia colestásica progresiva. Una evolución posoperatoria 'anormal' tras colecistectomía —el paciente que no mejora a las 24–48 horas— obliga siempre a descartar fuga u obstrucción biliar mediante pruebas hepáticas y ultrasonido o TC abdominal.",
                            "El mapa definitivo de la lesión posoperatoria exige una colangiopancreatografía por resonancia magnética (CPRM) para delinear el nivel exacto de transección y el árbol proximal, junto con tomografía trifásica con angiografía para identificar colecciones (biliomas) y lesiones vasculares asociadas de la arteria hepática derecha antes de planificar cualquier reconstrucción.",
                        ],
                    },
                    {
                        "titulo": "Manejo inicial de la LVB y principios de reconstrucción en centro HPB",
                        "rotulos": [
                            "No reparar sin experiencia HPB",
                            "Control de sepsis y drenaje",
                            "Endoscopía en Strasberg A y D",
                            "Hepaticoyeyunostomía Y de Roux",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-hepatitis-autoinmune-biliar",
                            "Integridad del árbol biliar intra y extrahepático: objetivo de preservación y derivación libre de tensión en centro HPB.",
                        ),
                        "puntos": [
                            "Si se reconoce una lesión biliar mayor intraoperatoria y el cirujano actuante carece de entrenamiento específico en cirugía hepatopancreatobiliar (HPB), la regla de oro respaldada por SAGES y WSES es NO intentar una reparación ni convertir para explorar agresivamente el hilio. Se debe controlar sangrado sin cauterio excesivo, colocar drenajes cerrados subhepáticos adecuados, documentar con claridad y referir de inmediato a un centro HPB.",
                            "Las reparaciones término-terminales primarias sobre conductos seccionados o térmicamente dañados fracasan con estenosis en más del 60 a 80 % de los casos, y cada intento fallido consume longitud ductal proximal hacia la confluencia hiliar empeorando el pronóstico a largo plazo. Estabilizar primero la sepsis biliar con antibióticos y drenaje percutáneo de biliomas salva vidas y prepara el terreno reconstructivo.",
                            "Las lesiones menores Strasberg A (fuga del muñón cístico o Luschka) y algunas lesiones laterales pequeñas Strasberg D sin pérdida de sustancia suelen resolverse exitosamente mediante CPRE con esfinterotomía y colocación de prótesis plástica temporal que reduce el gradiente de presión transpapilar y permite el cierre espontáneo de la fístula biliar en pocas semanas.",
                            "El estándar definitivo para las lesiones mayores Strasberg E1 a E5 es la hepaticoyeyunostomía término-lateral en Y de Roux (técnica de Hepp-Couinaud ampliando el hepático izquierdo) realizada por un equipo HPB sobre mucosa bien vascularizada, sin tensión y con asa alimentaria de 50 a 70 cm. Cuando la detección es posoperatoria con inflamación o sepsis, suele preferirse control séptico inicial y reconstrucción diferida a 6–8 semanas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: Clasificación de Strasberg y conducta recomendada",
                    "columnas": ["Tipo Strasberg", "Lesión anatómica", "Presentación habitual", "Manejo de elección"],
                    "filas": [
                        ["Tipo A", "Fuga de muñón cístico o conducto de Luschka", "Bilioma o débito biliar con vía principal íntegra", "Drenaje de colección + CPRE con prótesis biliar"],
                        ["Tipos B y C", "Oclusión (B) o fuga (C) de sectorial derecho aberrante", "Dolor/atrofia (B) o bilioma sin comunicación en CPRE (C)", "Drenaje percutáneo; valoración HPB (reimplante o resección si persiste)"],
                        ["Tipo D", "Lesión lateral parcial del conducto principal", "Fuga biliar temprana o detección intraoperatoria", "CPRE con stent o sutura fina sobre tubo/stent por HPB si es mínima"],
                        ["Tipos E1–E5", "Transección/estenosis de vía biliar principal (Bismuth I–V)", "Ictericia obstructiva, colangitis o fuga masiva", "Drenaje y referencia a HPB; hepaticoyeyunostomía en Y de Roux"],
                    ],
                },
                "banderas_rojas": [
                    "Clipar o seccionar cualquier estructura tubular sin haber verificado los tres criterios de la visión crítica de seguridad (CVS).",
                    "Intentar una reparación ductal término-terminal primaria o una biliodigestiva sin entrenamiento HPB tras reconocer una transección mayor.",
                    "Usar electrocauterio monopolar a alta potencia para controlar sangrado cerca del hilio hepático, provocando lesión térmica o vasculobiliar.",
                    "Dar de alta sin reevaluación ni imagen a un paciente poscolecistectomía que cursa con dolor persistente, fiebre, taquicardia o elevación de bilirrubina/FA.",
                    "Confundir una colecistectomía subtotal fenestrada con cirugía incompleta fallida y reintervenir innecesariamente en lugar de manejar una fuga menor con CPRE.",
                ],
                "perlas": [
                    "Mantener siempre la disección craneal al plano del surco de Rouvière y la fisura umbilical protege la vía biliar principal y la arteria hepática derecha.",
                    "La tracción inferolateral del infundíbulo abre el triángulo hepatocístico; la tracción puramente cefálica alinea el cístico con el colédoco y precipita lesiones.",
                    "La subtotal fenestrada conlleva mayor fuga biliar transitoria pero menor recurrencia litiásica; la reconstitutiva fuga menos pero puede formar litos en el muñón.",
                    "Si una CIO solo opacifica el colédoco distal sin pintar el árbol intrahepático proximal, detente de inmediato: probablemente canulaste el colédoco.",
                    "Hasta una cuarta parte de las lesiones biliares mayores asocian lesión de la arteria hepática derecha; toda LVB compleja requiere TC angiográfica en centro HPB.",
                    "En una lesión Strasberg E reconocida por un cirujano general sin experiencia HPB, drenar adecuadamente y referir sin reparar ofrece los mejores resultados a largo plazo.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos Cirugía General R2 Bloque 2 con el reto técnico más temido de la cirugía biliar: la colecistectomía difícil y la lesión de vía biliar. Dominarás la cultura de seguridad SAGES, las cirugías de rescate, la colangiografía y el manejo correcto según Strasberg.",
                "puentes": [
                    "Primero consolidemos las barreras activas contra el error: visión crítica de seguridad, referencias B-SAFE, pausa quirúrgica y escalas de dificultad.",
                    "Ahora analicemos cómo se producen las lesiones biliares y vasculobiliares por ilusión visual, energía térmica y variantes anatómicas.",
                    "Veamos cuándo detener la disección y elegir con criterio entre colecistectomía subtotal fenestrada, reconstitutiva, conversión o colecistostomía.",
                    "Pasemos a las herramientas de mapeo ductal intraoperatorio: colangiografía convencional, verde de indocianina y ultrasonido laparoscópico.",
                    "Estructuraremos la clasificación de Strasberg de la A a la E y el abordaje diagnóstico cuando la lesión aparece en el posoperatorio.",
                    "Cerraremos con la regla de oro ante una lesión confirmada: control de sepsis, papel de la CPRE y referencia oportuna a un centro HPB.",
                ],
                "cierre": "Recuerda siempre en quirófano: ninguna vesícula difícil vale una lesión de vía biliar; si no puedes demostrar la visión crítica de seguridad, activa una estrategia de rescate a tiempo.",
            },
            "tarjetas": [
                card("¿Qué estructuras anatómicas integran la mnemotecnia B-SAFE para orientar una colecistectomía laparoscópica difícil?", "B: bile duct (colédoco), S: surco de Rouvière, A: arteria hepática, F: fisura umbilical y E: entérico (duodeno)."),
                card("¿Cuál es la utilidad del surco de Rouvière durante la disección del triángulo hepatocístico?", "Marca el plano de la placa hiliar derecha; mantener la disección siempre por encima (craneal) del nivel del surco de Rouvière evita lesionar la vía biliar principal."),
                card("¿Qué evalúan las escalas intraoperatorias de Parkland (1–5) y Nassar (1–4) en colecistectomía?", "Gradúan objetivamente la dificultad quirúrgica según inflamación, adherencias, necrosis vesicular y complejidad del pedículo para anticipar una estrategia de rescate."),
                card("¿Qué dirección de tracción del infundíbulo vesicular abre el triángulo hepatocístico y previene la ilusión del colédoco?", "La tracción inferolateral del infundíbulo abre el ángulo entre conducto cístico y colédoco, mientras que la tracción cefálica los alinea peligrosamente."),
                card("¿Cuál es la diferencia técnica y clínica entre colecistectomía subtotal fenestrada y reconstitutiva?", "La fenestrada deja abierto el remanente infundibular (más fuga biliar temprana, menos litiasis recurrente); la reconstitutiva cierra el muñón (menos fuga, mayor riesgo de litiasis residual)."),
                card("¿Qué hallazgo en una colangiografía intraoperatoria (CIO) alerta que posiblemente se canuló el colédoco en lugar del cístico?", "Opacificación del colédoco distal con paso al duodeno pero ausencia de llenado de los conductos hepáticos proximales y ramas intrahepáticas."),
                card("¿Cuál es la principal ventaja y la limitación técnica de la colangiografía por fluorescencia con verde de indocianina (ICG)?", "Mapea la anatomía biliar en tiempo real sin radiación ni canulación ductal, pero su penetración tisular es limitada (<10 mm) en inflamación o grasa densa."),
                card("¿Cómo clasifica Strasberg las lesiones biliares tipos A, B, C y D?", "A: fuga del muñón cístico o Luschka; B: oclusión de conducto sectorial aberrante; C: fuga de conducto sectorial aberrante sin continuidad; D: lesión lateral del conducto principal."),
                card("¿Qué distingue a las lesiones Strasberg E3 y E4 en la clasificación de vía biliar?", "E3 compromete la confluencia hiliar pero mantiene comunicación entre hepáticos derecho e izquierdo; E4 destruye la confluencia separando ambos conductos hepáticos."),
                card("¿Qué porcentaje aproximado de lesiones mayores de vía biliar asocia lesión vascular de la arteria hepática derecha y cómo se estudia?", "Alrededor de 15 a 25 % (lesión vasculobiliar), y debe evaluarse mediante tomografía trifásica con angiografía arterial junto con CPRM."),
                card("¿Cuál es la conducta inmediata recomendada por SAGES/WSES si reconoces una lesión Strasberg E intraoperatoria sin entrenamiento HPB?", "No intentar reparación ductal ni explorar agresivamente el hilio; controlar sangrado, colocar drenajes subhepáticos cerrados y referir de inmediato a un centro HPB."),
                card("¿Cuál es el procedimiento reconstructivo definitivo de elección para una lesión mayor Strasberg E1–E5 en un centro HPB?", "Hepaticoyeyunostomía término-lateral en Y de Roux (frecuentemente técnica de Hepp-Couinaud) sin tensión sobre mucosa biliar bien vascularizada."),
            ],
            "preguntas": [
                preg(
                    "Durante una colecistectomía laparoscópica por colecistitis crónica escleroatrófica, logras limpiar parcialmente el triángulo hepatocístico, pero el infundíbulo está fusionado a la placa hiliar y tras 20 minutos no consigues separar el tercio inferior vesicular ni confirmar solo dos estructuras. ¿Cuál es la decisión más segura?",
                    [
                        "Aplicar cauterio monopolar de alta potencia para labrar un plano posterior profundo",
                        "Realizar pausa quirúrgica y activar una estrategia de rescate (colecistectomía subtotal segura) en vez de forzar la disección del hilio",
                        "Colocar dos grapas en la estructura tubular más gruesa asumiendo que es un conducto cístico ancho",
                        "Seccionar primero el conducto visible y confirmar su identidad al terminar la operación",
                    ],
                    1,
                    "Cuando la inflamación o fibrosis impide demostrar los tres criterios de la CVS, SAGES y TG18 indican activar una técnica de rescate (bailout) como la colecistectomía subtotal.",
                ),
                preg(
                    "¿Cuál de los siguientes enunciados describe correctamente la comparación entre colecistectomía subtotal fenestrada y reconstitutiva?",
                    [
                        "La fenestrada tiene menor fuga biliar temprana pero mayor incidencia de cálculos sintomáticos en el remanente",
                        "Ambas técnicas exigen disecar circunferencialmente el colédoco para asegurar el cierre del conducto cístico",
                        "La fenestrada presenta mayor riesgo de fuga biliar posoperatoria temprana pero menor riesgo de litiasis recurrente en la bolsa remanente",
                        "La reconstitutiva está estrictamente contraindicada cuando la pared vesicular permite un cierre seguro del manguito",
                    ],
                    2,
                    "Al dejar abierto el infundíbulo, la subtotal fenestrada fuga más bilis inicialmente (manejable por drenaje/CPRE), mientras la reconstitutiva deja una neo-vesícula con riesgo de litiasis recurrente.",
                ),
                preg(
                    "Al realizar una colangiografía intraoperatoria (CIO) selectiva por anatomía incierta, el fluoroscopio muestra excelente paso de contraste al duodeno pero ausencia total de opacificación del árbol biliar intrahepático proximal. ¿Cuál es la interpretación prioritaria?",
                    [
                        "Anatomía normal con drenaje preferencial hacia el duodeno por gravedad",
                        "Espasmo fisiológico del esfínter de Oddi sin relevancia quirúrgica",
                        "Presencia exclusiva de un conducto accesorio de Luschka",
                        "Posible canulación del colédoco o clipaje/transección proximal de la vía biliar principal; detener disección de inmediato",
                    ],
                    3,
                    "Una CIO válida exige visualizar ambos conductos hepáticos proximales; su ausencia sugiere canulación errónea del colédoco o interrupción proximal de la vía biliar.",
                ),
                preg(
                    "En el día 4 posoperatorio tras colecistectomía laparoscópica difícil, un paciente consulta por dolor en hipocondrio derecho, febrícula y líquido subhepático en TC; la CPRM muestra vía biliar principal continua de calibre normal y fuga confinada al muñón del conducto cístico. ¿Cómo se clasifica según Strasberg y cuál es el tratamiento inicial de elección?",
                    [
                        "Strasberg tipo A; drenaje percutáneo de la colección y CPRE con esfinterotomía/prótesis biliar temporal",
                        "Strasberg tipo E2; laparotomía urgente para hepaticoyeyunostomía en Y de Roux",
                        "Strasberg tipo C; hepatectomía derecha de urgencia",
                        "Strasberg tipo B; observación ambulatoria exclusiva sin estudios adicionales",
                    ],
                    0,
                    "La fuga del muñón cístico o de un conducto de Luschka corresponde a Strasberg tipo A y responde >90 % de las veces a drenaje del bilioma y descompresión endoscópica por CPRE.",
                ),
                preg(
                    "Un residente R2 acompaña una colecistectomía donde se identifica una transección completa del conducto hepático común a 1 cm por debajo de la confluencia hiliar (Strasberg E2), sin cirujano HPB disponible en ese hospital comunitario. ¿Cuál es la conducta recomendada por las guías internacionales?",
                    [
                        "Realizar inmediatamente anastomosis término-terminal con sutura continua sobre tubo en T",
                        "Controlar hemorragia sin cauterio hiliar excesivo, colocar drenaje cerrado subhepático y referir de inmediato a un centro especializado HPB",
                        "Ligar firmemente el cabo proximal del hepático común y cerrar sin drenajes",
                        "Ampliar la incisión para disecar el hilio y realizar una coledocoduodenostomía de urgencia",
                    ],
                    1,
                    "Las guías SAGES y WSES enfatizan 'drenar y transferir' cuando no existe experiencia HPB: reparar sin experiencia eleva al >70 % la estenosis y complica la cirugía definitiva.",
                ),
                preg(
                    "¿Cuál de las siguientes lesiones se clasifica como Strasberg tipo E4?",
                    [
                        "Fuga aislada de un conducto subvesicular de Luschka en el lecho hepático",
                        "Lesión lateral del colédoco que compromete menos de un tercio de su circunferencia",
                        "Transección o estenosis que destruye la confluencia hiliar separando el conducto hepático derecho del izquierdo",
                        "Oclusión inadvertida de un conducto sectorial posterior derecho aberrante con vía principal intacta",
                    ],
                    2,
                    "Strasberg E4 equivale a Bismuth IV: destrucción de la confluencia biliar con pérdida de comunicación entre el hepático derecho y el izquierdo, exigiendo reconstrucción compleja.",
                ),
                preg(
                    "¿Qué combinación de estudios de imagen ofrece el mapa preoperatorio más completo antes de reconstruir una lesión Strasberg E diagnosticada en el posoperatorio?",
                    [
                        "Radiografía simple de abdomen y ultrasonido transabdominal aislado",
                        "Gammagrafía ósea y endoscopía digestiva alta",
                        "Colangiografía intravenosa exclusiva",
                        "Colangiopancreatografía por resonancia magnética (CPRM) más tomografía trifásica con angiografía",
                    ],
                    3,
                    "La CPRM define con precisión el nivel de la lesión biliar y el árbol proximal, mientras la TC trifásica angiográfica identifica biliomas y lesiones asociadas de la arteria hepática derecha.",
                ),
                preg(
                    "Respecto al uso de verde de indocianina (ICG) para colangiografía fluorescente en colecistectomía laparoscópica, es correcto afirmar que:",
                    [
                        "Permite delinear el árbol biliar extrahepático antes de disecar sin radiación ni canulación, aunque pierde penetración en tejidos inflamados muy gruesos",
                        "Reemplaza por completo la necesidad de verificar la visión crítica de seguridad en cualquier paciente",
                        "Requiere inyección directa dentro de la luz del colédoco mediante aguja percutánea",
                        "Está contraindicado en cualquier paciente con colecistitis aguda por riesgo de colangitis química",
                    ],
                    0,
                    "El ICG intravenoso se excreta exclusivamente por bilis y ofrece mapeo sin radiación ni canulación ductal, aunque su penetración (<10 mm) disminuye en inflamación severa.",
                ),
            ],
            "caso": {
                "titulo": "Quirófano R2: colecistectomía Parkland 5 y rescate seguro",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Asistes a una colecistectomía laparoscópica en un varón de 59 años con colecistitis aguda de 6 días de evolución. Al introducir la cámara observas plastrón denso, pared vesicular necrótica perforada y triángulo hepatocístico totalmente fusionado a la placa hiliar (Parkland 5). Tras 20 minutos de disección suave no logras identificar el plano del triángulo ni el surco de Rouvière libre. ¿Cuál es tu decisión prioritaria?",
                        "opciones": [
                            {"t": "Insistir con gancho monopolar en la profundidad del plastrón hasta aislar dos conductos a toda costa", "ok": False, "ir": "n1", "fb": "Alto riesgo de lesión mayor de vía biliar y lesión térmica vasculobiliar cuando no se ve el plano seguro."},
                            {"t": "Hacer pausa quirúrgica, reconocer imposibilidad de obtener CVS y cambiar a estrategia de rescate con colecistectomía subtotal segura", "ok": True, "ir": "n2", "fb": "Excelente criterio quirúrgico: activar a tiempo un procedimiento de rescate evita lesiones biliares catastróficas."},
                            {"t": "Colocar grapas en el tejido fibroso más estrecho del cuello sin abrir la vesícula", "ok": False, "ir": "n1", "fb": "Clipar a ciegas en un triángulo fusionado es el mecanismo clásico de transección del colédoco."},
                        ],
                    },
                    "n2": {
                        "texto": "Optas por abrir el cuerpo vesicular, evacuar todos los cálculos y resecar la pared anterior y lateral. El infundíbulo residual es muy friable y está íntimamente adherido al hilio, por lo que una sutura hermética podría desgarrar o estrechar el colédoco. ¿Qué variante de rescate ejecutas?",
                        "opciones": [
                            {"t": "Colecistectomía subtotal fenestrada: cauterizar mucosa remanente, confirmar ausencia de litos, intentar cierre interno del cístico solo si es visible y seguro, y dejar drenaje subhepático cerrado", "ok": True, "ir": "n3", "fb": "Correcto: la subtotal fenestrada con drenaje controlado protege el hilio cuando el manguito es demasiado friable o corto."},
                            {"t": "Disecar por detrás del infundíbulo adherido hasta resecar el 100 % de la pared posterior sobre el lecho hepático y el hilio", "ok": False, "ir": "n2", "fb": "Riesgoso: desprender la pared posterior fusionada puede provocar sangrado venoso grave o lesionar el hepático derecho."},
                            {"t": "Cerrar la laparoscopía dejando los cálculos dentro de la vesícula abierta sin drenaje", "ok": False, "ir": "n2", "fb": "Dejar litos libres y bilis sin evacuación ni drenaje genera abscesos y peritonitis biliar."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día 3 posoperatorio el paciente está afebril y estable, sin peritonitis, pero el drenaje subhepático mantiene un gasto biliar limpio de 280 mL/24 h. La TC descarta colecciones no drenadas y la CPRM confirma vía biliar principal intacta con fuga del muñón cístico (Strasberg A). ¿Cuál es el manejo definitivo?",
                        "opciones": [
                            {"t": "Reintervenir de urgencia por laparotomía para intentar una hepaticoyeyunostomía en Y de Roux", "ok": False, "ir": "n3", "fb": "Innecesario y mórbido: la vía biliar principal está intacta y se trata de una fuga esperada tipo A."},
                            {"t": "Retirar el drenaje de inmediato para forzar que la fístula cierre sola", "ok": False, "ir": "n3", "fb": "Peligroso: retirar el drenaje con fuga activa de 280 mL/día provocaría bilioma y peritonitis biliar."},
                            {"t": "Mantener el drenaje funcional y solicitar CPRE con esfinterotomía y prótesis biliar temporal para abatir la presión ductal", "ok": True, "ir": "fin", "fb": "Conducta óptima: la descompresión endoscópica resuelve >90 % de las fugas Strasberg A tras subtotal fenestrada."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Aplicaste la pausa quirúrgica, elegiste una colecistectomía subtotal fenestrada segura y resolviste una fuga Strasberg A sin morbilidad mayor.",
                    },
                },
            },
            "guias": [
                {"nombre": "SAGES / AHPBA / IHPBA / SSAT / EAES — Safe Cholecystectomy Multi-Society Practice Guideline on Prevention of Bile Duct Injury (Brunt LM et al., Ann Surg)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32585465/"},
                {"nombre": "WSES — 2020 Guidelines for the Detection and Management of Bile Duct Injury During Cholecystectomy (de'Angelis N et al., World J Emerg Surg)", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34112197/"},
                {"nombre": "Tokyo Guidelines 2018 (TG18) — Surgical Management of Acute Cholecystitis: Safe Steps in Laparoscopic Cholecystectomy (Wakabayashi G et al., J Hepatobiliary Pancreat Sci)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/29334705/"},
                {"nombre": "SAGES — Safe Cholecystectomy Program: Strategies for Minimizing Bile Duct Injuries", "anio": 2024, "url": "https://www.sages.org/safe-cholecystectomy-program/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b2-coledocolitiasis-colangitis",
            "numero": 2,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Coledocolitiasis y colangitis aguda",
            "subtitulo": "Estratificación ASGE 2019, CPRM/USE, Criterios de Tokio TG18, descompresión biliar urgente, CPRE vs. exploración laparoscópica y síndrome de Mirizzi",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estratificación ASGE 2019, criterios diagnósticos y gravedad TG18 de colangitis, CPRE vs. ELVB en un tiempo y síndrome de Mirizzi",
            "preguntaInicial": "Un varón de 76 años con colelitiasis acude con fiebre de 39.2 °C, confusión mental, presión arterial de 84/52 mmHg, bilirrubina total de 6.8 mg/dL, creatinina de 2.3 mg/dL y colédoco de 12 mm con lito impactado en ultrasonido: ¿cómo estadificas esta colangitis con TG18, qué antibióticos inicias, qué urgencia tiene el drenaje biliar y cuándo programas la colecistectomía?",
            "resumen": {
                "intro": "La migración de cálculos hacia la vía biliar principal ocurre en 10 a 20 % de los pacientes con colelitiasis sintomática y puede manifestarse desde una ictericia indolora hasta una colangitis aguda ascendente con choque séptico de alta mortalidad. Para el residente R2 de Cirugía General, el manejo moderno exige dominar la estratificación de riesgo ASGE 2019 para evitar CPRE innecesarias, aplicar los Criterios de Tokio TG18 en la colangitis, elegir racionalmente entre CPRE y exploración laparoscópica de vía biliar, reconocer el síndrome de Mirizzi y definir el momento óptimo de la colecistectomía definitiva.",
                "secciones": [
                    {
                        "titulo": "Estratificación de riesgo de coledocolitiasis ASGE 2019 y estudios de confirmación",
                        "rotulos": [
                            "Criterios de riesgo alto",
                            "Riesgo intermedio y bajo",
                            "CPRM frente a USE",
                            "Evitar CPRE diagnóstica",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b2-svg-coledocolitiasis-colangitis",
                            "Estratificación ASGE 2019, diagnóstico y gravedad TG18 de colangitis aguda y estrategias de depuración ductal.",
                        ),
                        "puntos": [
                            "La actualización ASGE 2019 refinó los criterios de riesgo alto (>50 % probabilidad) para reducir CPRE negativas: presencia directa de un cálculo en el colédoco en ultrasonido o tomografía, cuadro clínico de colangitis aguda ascendente, o combinación simultánea de bilirrubina total >4 mg/dL más dilatación del colédoco >6 mm (o >8 mm en pacientes con colecistectomía previa). Estos pacientes proceden directamente a CPRE terapéutica o exploración quirúrgica.",
                            "El grupo de riesgo intermedio (10–50 % probabilidad) incluye pacientes sin criterios de alto riesgo que presentan pruebas hepáticas bioquímicas anormales (elevación de fosfatasa alcalina, GGT o transaminasas), edad >55 años o dilatación aislada de la vía biliar en ultrasonido sin lito visible. Los pacientes sin ninguno de estos predictores tienen riesgo bajo (<10 %) y deben someterse directamente a colecistectomía laparoscópica sin estudios ductales preoperatorios.",
                            "En el grupo de riesgo intermedio se recomienda confirmar la presencia de litos mediante colangiopancreatografía por resonancia magnética (CPRM) o ultrasonido endoscópico (USE), o bien mediante colangiografía intraoperatoria durante la colecistectomía. La CPRM no es invasiva y supera el 90 % de sensibilidad para litos >4–5 mm, mientras el USE ofrece la mayor sensibilidad (>95 %) para microlitiasis (<3 mm) y permite realizar CPRE en la misma sesión sedada.",
                            "La CPRE conlleva una tasa de complicaciones significativas de 5 a 10 %, incluyendo pancreatitis pos-CPRE (3–10 %), hemorragia posesfinterotomía, colangitis y perforación duodenal retroperitoneal. Por ello, la regla fundamental en cirugía hepatobiliar moderna es que la CPRE debe utilizarse como herramienta terapéutica y nunca como prueba meramente diagnóstica en escenarios de riesgo intermedio o bajo.",
                        ],
                    },
                    {
                        "titulo": "Colangitis aguda: fisiopatología, Criterios de Tokio TG18 y gravedad I–III",
                        "rotulos": [
                            "Hipertensión ductal séptica",
                            "Diagnóstico TG18 (A+B+C)",
                            "Grados I y II (TG18)",
                            "Grado III y disfunción orgánica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-via-biliar-ictericia",
                            "Obstrucción del conducto biliar común, colestasis ascendente y vías de estudio de la ictericia obstructiva.",
                        ),
                        "puntos": [
                            "La colangitis aguda requiere la coexistencia de obstrucción biliar y colonización bacteriana ascendente desde el duodeno o vía portal. Cuando la presión intraductal supera 20–25 cmH2O se abren las uniones estrechas hepatocelulares y ocurre reflujo colangiovenoso y colangiolinfático masivo de bacterias y endotoxinas hacia la circulación sistémica, desencadenando bacteriemia rápida y choque séptico.",
                            "Dado que la tríada clásica de Charcot (fiebre, ictericia, dolor en hipocondrio derecho) tiene baja sensibilidad (~50–60 %) y la péntada de Reynolds aparece en menos del 10 %, los Criterios de Tokio TG18 son el estándar diagnóstico. Integran tres dominios: A (inflamación sistémica: fiebre/escalofríos o leucocitos anormales/PCR alta), B (colestasis: bilirrubina >=2 mg/dL o FA/GGT/AST/ALT >1.5 veces el límite superior) y C (imagen: dilatación biliar o evidencia de lito/estenosis/stent). Diagnóstico definitivo exige A+B+C.",
                            "La estratificación de gravedad TG18 guía la urgencia del drenaje. El Grado III (grave) se define por disfunción de al menos un órgano: cardiovascular (hipotensión que requiere dopamina o noradrenalina), neurológica (alteración del estado de alerta), respiratoria (PaO2/FiO2 <300), renal (oliguria o creatinina >2.0 mg/dL), hepática (INR >1.5) o hematológica (plaquetas <100,000/µL).",
                            "El Grado II (moderado) carece de disfunción orgánica pero reúne al menos dos de cinco factores predictivos de deterioro: leucocitos >12,000 o <4,000/µL, fiebre alta >=39 °C, edad >=75 años, hiperbilirrubinemia total >=5 mg/dL o hipoalbuminemia (<0.7 veces el límite inferior normal). El Grado I (leve) corresponde a cuadros sin criterios de grado II ni III que responden bien al tratamiento médico inicial.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 68 años acude con fiebre de 39.4 °C, bilirrubina total de 5.6 mg/dL, leucocitos de 14,800/µL, PA 118/72 mmHg, creatinina 0.9 mg/dL, plaquetas 190,000/µL, alerta y con colédoco de 11 mm en ultrasonido. ¿Qué diagnóstico y grado TG18 tiene y cuál es la ventana de drenaje biliar?",
                            "respuesta": "Tiene diagnóstico definitivo de colangitis aguda (cumple A+B+C) de gravedad Grado II (moderada) por reunir tres criterios sin disfunción orgánica (fiebre >=39 °C, leucocitos >12,000 y bilirrubina >=5 mg/dL). Requiere antibióticos inmediatos y drenaje biliar temprano (idealmente dentro de las primeras 24 horas).",
                        },
                    },
                    {
                        "titulo": "Antibioticoterapia empírica y descompresión biliar de urgencia",
                        "rotulos": [
                            "Microbiología biliar típica",
                            "Esquemas según gravedad",
                            "Momento del drenaje biliar",
                            "Vías alternativas de drenaje",
                        ],
                        "puntos": [
                            "La flora predominante en la colangitis aguda está conformada por bacilos gramnegativos entéricos (Escherichia coli, Klebsiella pneumoniae, Enterobacter), cocos grampositivos (Enterococcus) y anaerobios (Bacteroides fragilis, especialmente en pacientes ancianos, con anastomosis biliodigestiva previa o manipulación endoscópica previa). Es indispensable obtener hemocultivos antes de la primera dosis antibiótica y cultivar la bilis al descomprimir.",
                            "En colangitis comunitaria Grado I se emplean esquemas como ceftriaxona más metronidazol, cefotaxima más metronidazol o ampicilina-sulbactam según resistencia local. En Grado II–III o casos asociados a cuidados de la salud (stents previos, instrumentación reciente) se escalona de inicio a piperacilina-tazobactam, cefepime más metronidazol o un carbapenémico (meropenem o imipenem), añadiendo vancomicina si existe riesgo de Enterococcus resistente o sepsis grave.",
                            "La descompresión biliar es el verdadero control de foco porque los antibióticos penetran mal en un árbol biliar obstruido a alta presión. En Grado III el drenaje debe ejecutarse de urgencia tan pronto se estabilice la vía aérea y hemodinamia (idealmente <12–24 h); en Grado II se recomienda drenaje temprano (<24 h) y en Grado I puede diferirse 24–48 h si mejora rápidamente, realizándolo antes si no hay respuesta.",
                            "La CPRE constituye la vía de elección para la descompresión biliar; en el paciente séptico inestable grado III suele bastar colocar rápidamente una prótesis plástica o sonda nasobiliar sin prolongar el procedimiento intentando extraer cálculos grandes ni hacer esfinterotomía amplia si hay coagulopatía. Si fracasa la CPRE o existe anatomía quirúrgica alterada (Y de Roux), se recurre a colangiografía transhepática percutánea (CTPH) o drenaje guiado por USE.",
                        ],
                    },
                    {
                        "titulo": "CPRE con esfinterotomía frente a exploración laparoscópica de vía biliar (ELVB)",
                        "rotulos": [
                            "Estrategia en dos tiempos",
                            "ELVB en un solo tiempo",
                            "Abordaje transcístico",
                            "Coledocotomía laparoscópica",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Activación inflamatoria endotelial en la sepsis biliar: fundamento para la descompresión rápida y control antimicrobiano.",
                        ),
                        "puntos": [
                            "El enfoque secuencial en dos tiempos (CPRE preoperatoria con esfinterotomía endoscópica y extracción de litos seguida de colecistectomía laparoscópica) es la estrategia más difundida en la mayoría de los hospitales debido a su amplia disponibilidad endoscópica. Sin embargo, expone al paciente a dos procedimientos sedados/anestésicos, riesgo de pancreatitis pos-CPRE y potencial destrucción permanente del esfínter de Oddi.",
                            "La exploración laparoscópica de vía biliar (ELVB) en un solo tiempo, combinada con colecistectomía laparoscópica, ofrece tasas equivalentes de depuración ductal (>85–95 %), menor estancia hospitalaria total, menor costo global y preservación del esfínter de Oddi en centros con experiencia laparoscópica avanzada y coledocoscopio flexible disponible. Además evita el problema de CPRE fallidas en pacientes con bypass gástrico en Y de Roux.",
                            "El abordaje transcístico es la técnica preferida dentro de la ELVB siempre que se cumplan condiciones favorables: cálculos únicos o escasos, diámetro del lito <=6–8 mm (o menor que el conducto cístico dilatado), ubicación distal al cístico e inserción lateral sin angulación aguda. Permite extraer litos con canastilla de Dormia o balón bajo guía fluoroscópica o coledocoscópica con morbilidad similar a una colecistectomía simple.",
                            "Cuando los cálculos son grandes (>8–10 mm), múltiples, proximales (hepáticos) o el cístico es muy estrecho y tortuoso, la ELVB se realiza mediante coledocotomía longitudinal anterior siempre que el colédoco mida al menos 8–10 mm de diámetro para evitar estenosis posoperatoria. Tras comprobar depuración completa por coledocoscopía, suele preferirse el cierre primario con sutura absorbible fina monofilamento (4-0 o 5-0) sobre el clásico tubo en T, salvo colangitis purulenta o duda de depuración.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colecistectomía laparoscópica en un paciente de 42 años con riesgo intermedio, la CIO revela dos litos de 4 mm en el colédoco distal con un conducto cístico dilatado de 5 mm e inserción lateral favorable. ¿Qué modalidad de depuración ductal preserva mejor el esfínter de Oddi y resuelve todo en un tiempo?",
                            "respuesta": "Exploración laparoscópica de vía biliar por vía transcística (lavado con glucagón, extracción con canastilla o balón bajo coledocoscopía/fluoroscopía). Evita coledocotomía, preserva la integridad del esfínter de Oddi y resuelve vesícula y colédoco en una sola intervención.",
                        },
                    },
                    {
                        "titulo": "Síndrome de Mirizzi: clasificación de Csendes y táctica quirúrgica segura",
                        "rotulos": [
                            "Fisiopatología de Mirizzi",
                            "Clasificación de Csendes I–V",
                            "Sospecha preoperatoria clave",
                            "Reparación según estadio",
                        ],
                        "puntos": [
                            "El síndrome de Mirizzi es una complicación infrecuente (0.5–2 % de colecistectomías) pero de altísimo riesgo para lesión de vía biliar, causada por un cálculo grande impactado en la bolsa de Hartmann o conducto cístico que comprime extrínsecamente el conducto hepático común y, por inflamación crónica e isquemia por presión, llega a erosionar su pared creando una fístula colecistobiliar.",
                            "La clasificación de Csendes modificada por Beltrán define cinco tipos con conducta quirúrgica diferenciada: tipo I corresponde a compresión extrínseca sin fístula; tipo II presenta fístula colecistobiliar que compromete <33 % de la circunferencia ductal; tipo III compromete entre 33 y 66 %; tipo IV destruye >66 % o la totalidad de la pared del conducto principal; y tipo V asocia además una fístula bilioentérica con o sin íleo biliar.",
                            "Clínicamente se sospecha ante ictericia obstructiva con dilatación intrahepática y del hepático común por encima del cuello vesicular, pero con colédoco distal de calibre normal en CPRM o CPRE. Reconocerlo antes de operar cambia el plan radicalmente: la fibrosis hiliar hace inviable la visión crítica de seguridad convencional y obliga a descartar cáncer de vesícula (presente hasta en 5–15 % de los casos).",
                            "En Mirizzi tipo I puede realizarse colecistectomía subtotal segura (frecuentemente abierta o laparoscópica avanzada) dejando un pequeño remanente infundibular sobre la pared ductal. Los tipos II y III suelen requerir plastia del defecto usando un parche de pared vesicular (coledocoplastia) o tubo en T, mientras que el tipo IV con destrucción circunferencial exige reconstrucción mediante hepaticoyeyunostomía en Y de Roux por cirujano HPB.",
                        ],
                    },
                    {
                        "titulo": "Momento óptimo de la colecistectomía tras CPRE y prevención de recurrencias",
                        "rotulos": [
                            "Colecistectomía en mismo ingreso",
                            "Duración de antibióticos TG18",
                            "Litiasis difícil y litotricia",
                            "Seguimiento y alto riesgo",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Soporte hemodinámico y reanimación guiada en el paciente con colangitis aguda grado III y choque séptico.",
                        ),
                        "puntos": [
                            "Una vez depurado el colédoco mediante CPRE y controlada la colangitis o la ictericia, la colecistectomía laparoscópica debe realizarse durante la misma hospitalización (idealmente dentro de las primeras 24 a 72 horas tras la CPRE). Postergarla semanas eleva hasta 20–35 % el riesgo de nuevos episodios de cólico biliar, colecistitis aguda, pancreatitis o recurrencia de coledocolitiasis, además de endurecer la inflamación del triángulo hepatocístico.",
                            "Según las guías TG18 y el ensayo STOP-IT extrapolado a infección biliar, una vez alcanzada una descompresión biliar efectiva la antibioticoterapia puede limitarse a 4–7 días en la mayoría de los casos no complicados (y hasta 24–48 horas tras control completo en grado I), reservando cursos de 14 días si existe bacteriemia documentada por cocos grampositivos (como Enterococcus o Streptococcus) por riesgo de endocarditis.",
                            "En pacientes con coledocolitiasis gigante (>15 mm), cálculos impactados o estenosis distal que fracasan a la extracción estándar con balón o canastilla, las técnicas avanzadas de CPRE incluyen dilatación papilar con balón grande tras esfinterotomía limitada (EPLBD) y litotricia intraductal guiada por colangioscopía (láser o electrohidráulica). Si persiste cálculo no extraíble en un paciente frágil, se coloca una prótesis plástica temporal con recambio programado.",
                            "En el paciente anciano con alto riesgo quirúrgico extremo en quien no es factible la colecistectomía, la esfinterotomía endoscópica definitiva reduce parcialmente el riesgo de colangitis recurrente pero no elimina la colecistitis futura. Para todo candidato quirúrgico operable, la colecistectomía temprana cierra el ciclo terapéutico con la menor tasa global de reingresos.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: Estratificación de riesgo ASGE 2019 y gravedad TG18",
                    "columnas": ["Escenario clínico", "Criterios clave", "Estudio / acción inmediata", "Conducta definitiva"],
                    "filas": [
                        ["ASGE Riesgo Alto", "Lito en colédoco en imagen, colangitis, o BT >4 mg/dL + colédoco >6 mm", "CPRE terapéutica o ELVB directa", "Depuración ductal + colecistectomía en mismo ingreso"],
                        ["ASGE Riesgo Intermedio", "PFH alteradas, edad >55 años o vía biliar dilatada sin criterios altos", "CPRM, USE o CIO intraoperatoria", "CPRE o ELVB solo si se confirma cálculo"],
                        ["Colangitis TG18 Grado II", ">=2 de: GB >12k/<4k, T >=39 °C, edad >=75, BT >=5, albúmina baja", "Antibióticos IV + drenaje biliar temprano (<24 h)", "Colecistectomía tras resolución en el mismo ingreso"],
                        ["Colangitis TG18 Grado III", "Disfunción orgánica (choque, neurológica, PaFi <300, Cr >2, INR >1.5, Plaq <100k)", "UCI + antibióticos amplios + drenaje biliar URGENTE", "Stent rápido inicial; depuración y colecistectomía al estabilizar"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar CPRE diagnóstica de rutina en pacientes con riesgo intermedio sin confirmación previa por CPRM, USE o CIO.",
                    "Retrasar la descompresión biliar en una colangitis TG18 Grado III esperando que el paciente mejore únicamente con antibióticos IV.",
                    "Prolongar una CPRE con extracción difícil de cálculos o esfinterotomía amplia en un paciente con choque séptico y coagulopatía en vez de colocar una prótesis rápida.",
                    "Intentar colecistectomía laparoscópica estándar sin mapeo preoperatorio ante ictericia con dilatación proximal y colédoco distal normal (síndrome de Mirizzi).",
                    "Dar de alta tras CPRE exitosa sin programar la colecistectomía durante la misma hospitalización en un paciente operable.",
                ],
                "perlas": [
                    "En ASGE 2019, la bilirrubina >4 mg/dL por sí sola ya no basta para riesgo alto: debe acompañarse de dilatación del colédoco (>6 mm) para indicar CPRE directa.",
                    "La ausencia de la tríada de Charcot NO descarta colangitis aguda; aplica siempre los tres dominios A+B+C de Tokio TG18.",
                    "La descompresión biliar en colangitis grado III reduce la presión intraductal y frena el reflujo colangiovenoso de bacterias hacia la circulación sistémica.",
                    "La exploración laparoscópica transcística resuelve litiasis vesicular y coledocolitiasis en un solo acto preservando el esfínter de Oddi.",
                    "La coledocotomía laparoscópica requiere un colédoco >=8–10 mm de diámetro para evitar estenosis iatrogénica al suturarlo.",
                    "Todo síndrome de Mirizzi obliga a descartar cáncer de vesícula concomitante (5–15 %) y a planificar reconstrucción HPB en tipos III–IV.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al segundo tema de Cirugía Hepatobiliar R2: coledocolitiasis y colangitis aguda. Aprenderás a usar la estratificación ASGE 2019, graduar la colangitis con Tokio TG18, elegir entre CPRE y exploración laparoscópica y reconocer a tiempo el síndrome de Mirizzi.",
                "puentes": [
                    "Empecemos filtrando correctamente el riesgo de coledocolitiasis con ASGE 2019 para reservar la CPRE únicamente a quien la necesita.",
                    "Ahora repasemos la fisiopatología séptica y los criterios diagnósticos y de gravedad TG18 de la colangitis aguda.",
                    "Revisemos la elección de antibióticos empíricos y los tiempos críticos de descompresión biliar de urgencia.",
                    "Comparemos la estrategia clásica en dos tiempos con CPRE frente a la exploración laparoscópica de vía biliar en un solo tiempo.",
                    "Detengámonos en el síndrome de Mirizzi, su clasificación de Csendes y por qué representa una trampa mayor en quirófano.",
                    "Cerraremos precisando cuándo operar la vesícula tras la CPRE y cuánto tiempo sostener la antibioticoterapia.",
                ],
                "cierre": "En la vía biliar obstruida e infectada, el antibiótico compra tiempo pero el drenaje salva la vida; y tras limpiar el colédoco, la colecistectomía en el mismo internamiento cierra la puerta a nuevas complicaciones.",
            },
            "tarjetas": [
                card("¿Qué tres escenarios definen riesgo ALTO de coledocolitiasis según la guía ASGE 2019?", "Cálculo visible en el colédoco por imagen, clínica de colangitis aguda, o combinación simultánea de bilirrubina total >4 mg/dL más colédoco dilatado >6 mm."),
                card("¿Qué estudios se prefieren en pacientes con riesgo INTERMEDIO de coledocolitiasis antes de decidir CPRE?", "Colangiopancreatografía por resonancia magnética (CPRM), ultrasonido endoscópico (USE) o colangiografía intraoperatoria (CIO)."),
                card("¿En qué situación diagnóstica supera el ultrasonido endoscópico (USE) a la CPRM en sospecha de coledocolitiasis?", "En microlitiasis (<3–4 mm) y barro biliar distal, donde el USE alcanza >95 % de sensibilidad y permite realizar CPRE en el mismo acto."),
                card("¿Qué mecanismo fisiopatológico explica la bacteriemia rápida en la colangitis aguda obstructiva?", "Al superar la presión intraductal 20–25 cmH2O se abren las uniones estrechas hepatocelulares generando reflujo colangiovenoso y colangiolinfático hacia la circulación sistémica."),
                card("¿Qué tres dominios exige la guía de Tokio 2018 (TG18) para establecer diagnóstico definitivo de colangitis aguda?", "A: inflamación sistémica (fiebre/escalofríos o GB/PCR anormales), B: colestasis (BT >=2 mg/dL o PFH colestásicas >1.5x) y C: imagen (dilatación o etiología biliar)."),
                card("¿Qué cinco criterios determinan gravedad Grado II (moderada, requiere >=2 sin falla orgánica) en colangitis aguda TG18?", "Leucocitos >12,000 o <4,000/µL, fiebre >=39 °C, edad >=75 años, bilirrubina total >=5 mg/dL e hipoalbuminemia."),
                card("¿Qué seis disfunciones orgánicas definen colangitis aguda Grado III (grave) en TG18?", "Cardiovascular (vasopresores), neurológica (alteración del alerta), respiratoria (PaFi <300), renal (oliguria o Cr >2.0 mg/dL), hepática (INR >1.5) y hematológica (plaquetas <100,000/µL)."),
                card("¿Cuál es el gesto endoscópico más seguro durante una CPRE urgente en un paciente con colangitis Grado III en choque y coagulopatía?", "Descompresión rápida colocando una prótesis plástica (o sonda nasobiliar) sin prolongar el acto ni realizar esfinterotomía amplia ni extracciones complejas en ese momento."),
                card("¿Qué condiciones anatómicas permiten una exploración laparoscópica de vía biliar (ELVB) por vía transcística?", "Litos escasos y pequeños (<=6–8 mm), ubicados distales al conducto cístico, con cístico amplio/dilatable e inserción lateral sin angulación aguda."),
                card("¿Qué calibre mínimo del colédoco se recomienda para realizar una coledocotomía laparoscópica segura sin riesgo alto de estenosis?", "Al menos 8 a 10 mm de diámetro, prefiriéndose el cierre primario con sutura absorbible fina monofilamento cuando se confirma depuración ductal completa."),
                card("¿Qué define al síndrome de Mirizzi tipo I frente a los tipos II–IV de la clasificación de Csendes?", "Tipo I: compresión extrínseca del hepático común sin fístula; tipos II (<33 %), III (33–66 %) y IV (>66 %/total) presentan fístula colecistobiliar con erosión progresiva de la pared ductal."),
                card("¿Cuándo debe efectuarse la colecistectomía laparoscópica en un paciente operable tras una CPRE exitosa por coledocolitiasis?", "Durante la misma hospitalización (idealmente en las primeras 24 a 72 horas), ya que diferirla eleva notablemente el riesgo de recurrencia biliar y pancreatitis."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 58 años con colelitiasis sintomática acude con dolor en hipocondrio derecho sin fiebre; su bilirrubina total es 2.4 mg/dL, fosfatasa alcalina 240 U/L y el ultrasonido muestra vesícula con litos y colédoco de 7 mm sin cálculo intraductal visible. Según ASGE 2019, ¿cuál es su categoría de riesgo y siguiente paso?",
                    [
                        "Riesgo intermedio; realizar CPRM o USE (o CIO intraoperatoria) antes de indicar CPRE",
                        "Riesgo alto; proceder de inmediato a CPRE con esfinterotomía",
                        "Riesgo bajo; realizar colecistectomía laparoscópica sin ninguna evaluación biliar",
                        "Colangitis grado II; iniciar carbapenémico y drenaje percutáneo urgente",
                    ],
                    0,
                    "Según ASGE 2019, la combinación de BT 1.8–4 mg/dL, PFH alteradas y dilatación sin lito visible clasifica como riesgo intermedio y exige confirmar con CPRM/USE o CIO antes de exponer a CPRE.",
                ),
                preg(
                    "Varón de 72 años consulta con fiebre de 38.9 °C, ictericia (bilirrubina total 6.2 mg/dL), hipotensión de 82/48 mmHg que requiere noradrenalina, creatinina 2.4 mg/dL y colédoco de 13 mm con cálculo distal. ¿Qué grado de colangitis TG18 presenta y cuál es la prioridad terapéutica?",
                    [
                        "Grado I; manejo ambulatorio con fluoroquinolona oral y revaloración en 5 días",
                        "Grado III (grave); reanimación en UCI, antibióticos IV de amplio espectro y descompresión biliar de urgencia",
                        "Grado II; observación con antibióticos por 72 horas y colecistectomía directa",
                        "No cumple criterios de colangitis porque no tiene dolor abdominal intenso",
                    ],
                    1,
                    "Cumple criterios diagnósticos A+B+C de TG18 y disfunción cardiovascular y renal (Grado III), lo que exige antibióticos de amplio espectro y drenaje biliar urgente.",
                ),
                preg(
                    "¿Cuál es el esquema antibiótico empírico más apropiado para una colangitis aguda TG18 Grado III adquirida tras colocación previa de prótesis biliar endoscópica?",
                    [
                        "Cefazolina en monoterapia por 24 horas",
                        "Metronidazol oral aislado",
                        "Piperacilina-tazobactam o meropenem (valorando agregar vancomicina para cobertura de Enterococcus resistente)",
                        "Amoxicilina simple sin inhibidor de betalactamasa",
                    ],
                    2,
                    "La colangitis grave o asociada a prótesis/cuidados de la salud tiene alto riesgo de gramnegativos resistentes, anaerobios y Enterococcus, requiriendo cobertura de amplio espectro desde el ingreso.",
                ),
                preg(
                    "En un paciente de 45 años sometido a colecistectomía laparoscópica cuya colangiografía intraoperatoria demuestra un cálculo único de 12 mm impactado en el hepático común con un colédoco dilatado de 12 mm y conducto cístico estrecho de 2 mm, ¿qué técnica laparoscópica en un tiempo resulta más apropiada si el equipo tiene experiencia?",
                    [
                        "Forzar la dilatación del conducto cístico de 2 mm hasta 12 mm para extracción transcística",
                        "Cerrar el abdomen sin tratar el cálculo y observar evolución",
                        "Realizar una duodenotomía transduodenal de rutina",
                        "Coledocotomía laparoscópica longitudinal anterior con extracción bajo coledocoscopía y cierre primario tras confirmar depuración",
                    ],
                    3,
                    "Un cálculo de 12 mm proximal con cístico fino no es candidato a vía transcística; el colédoco dilatado (>=8–10 mm) permite una coledocotomía segura y cierre primario tras verificar limpieza completa.",
                ),
                preg(
                    "Durante una CPRM preoperatoria en un paciente con ictericia obstructiva se observa un cálculo de 2.5 cm impactado en la bolsa de Hartmann que erosiona más de dos tercios de la pared del conducto hepático común, con colédoco distal normal. ¿Cómo se clasifica y qué reconstrucción quirúrgica suele requerir?",
                    [
                        "Síndrome de Mirizzi tipo IV de Csendes; hepaticoyeyunostomía en Y de Roux y descartar cáncer vesicular",
                        "Síndrome de Mirizzi tipo I; colecistectomía laparoscópica convencional sin precauciones adicionales",
                        "Enfermedad de Caroli; drenaje percutáneo exclusivo",
                        "Strasberg tipo A; observación clínica con ácido ursodesoxicólico",
                    ],
                    0,
                    "La destrucción >66 % de la circunferencia del hepático común define Mirizzi tipo IV de Csendes y exige derivación biliodigestiva en Y de Roux, descartando neoplasia vesicular concomitante.",
                ),
                preg(
                    "¿Cuál es la ventaja clínica demostrada de realizar la colecistectomía laparoscópica durante la misma hospitalización tras una CPRE exitosa por coledocolitiasis?",
                    [
                        "Aumenta significativamente el riesgo de conversión a cirugía abierta por edema reciente",
                        "Disminuye de forma marcada los reingresos por recurrencia de cólico biliar, colecistitis aguda, colangitis o pancreatitis biliar",
                        "Elimina por completo la necesidad de realizar visión crítica de seguridad",
                        "Solo está indicada si el paciente tiene más de 80 años",
                    ],
                    1,
                    "Diferir la colecistectomía tras la CPRE genera tasas de recurrencia biliar de 20–35 % en el periodo de espera; operarla en el mismo ingreso (<72 h ideal) reduce reingresos y morbimortalidad.",
                ),
                preg(
                    "En un paciente con antecedente de bypass gástrico en Y de Roux que desarrolla colangitis aguda grado III por coledocolitiasis y en quien no se dispone de enteroscopía asistida ni acceso EDGE inmediato, ¿cuál es la vía de rescate más rápida y efectiva para descomprimir la vía biliar?",
                    [
                        "Repetir intentos fallidos de CPRE convencional durante 48 horas",
                        "Mantener exclusivamente antibióticos intravenosos durante dos semanas",
                        "Drenaje biliar transhepático percutáneo (CTPH) guiado por imagen",
                        "Colecistectomía laparoscópica de urgencia sin drenar el colédoco",
                    ],
                    2,
                    "Ante anatomía alterada (Y de Roux) o fracaso de CPRE en colangitis grave, la CTPH ofrece descompresión rápida y segura para controlar la sepsis biliar.",
                ),
                preg(
                    "Una vez lograda la descompresión biliar adecuada en una colangitis aguda comunitaria Grado II sin bacteriemia por cocos grampositivos ni abscesos hepáticos, ¿cuál es la duración habitual recomendada de la antibioticoterapia según TG18?",
                    [
                        "28 días obligatorios de terapia intravenosa hospitalaria",
                        "Dosis profiláctica única sin mantenimiento posterior",
                        "14 a 21 días únicamente con metronidazol oral",
                        "4 a 7 días tras el control efectivo del foco y mejoría clínica",
                    ],
                    3,
                    "Las guías TG18 recomiendan 4–7 días de antibióticos efectivos tras asegurar la descompresión biliar, extendiéndolos a 14 días solo si existe bacteriemia por Enterococcus o Streptococcus.",
                ),
            ],
            "caso": {
                "titulo": "Guardia R2: colangitis aguda TG18 grado III y secuencia terapéutica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Ingresa a urgencias un varón de 77 años con fiebre de 39.3 °C, ictericia, somnolencia (Glasgow 13), PA 80/48 mmHg que responde parcialmente a cristaloides y requiere noradrenalina, creatinina 2.2 mg/dL, plaquetas 88,000/µL y bilirrubina total 7.4 mg/dL. El ultrasonido al pie de cama muestra vesícula litiásica y colédoco de 14 mm con cálculo distal. ¿Cómo clasificas el cuadro y cuál es la conducta inmediata?",
                        "opciones": [
                            {"t": "Colangitis aguda TG18 Grado II; iniciar ceftriaxona sola y programar CPRM electiva en 48 horas", "ok": False, "ir": "n1", "fb": "Subestimación peligrosa: tiene disfunción cardiovascular, neurológica, renal y hematológica (Grado III) y ya se visualizó el lito en el colédoco."},
                            {"t": "Colangitis aguda TG18 Grado III; soporte en UCI, hemocultivos, antibióticos IV de amplio espectro (ej. piperacilina-tazobactam o meropenem) y activar CPRE de descompresión urgente", "ok": True, "ir": "n2", "fb": "Correcto: identificaste la falla orgánica múltiple TG18 Grado III e integraste reanimación, cobertura amplia y control urgente del foco."},
                            {"t": "Llevar de inmediato a laparotomía exploradora abierta para colecistectomía y coledocotomía de urgencia", "ok": False, "ir": "n1", "fb": "La cirugía abierta de urgencia en colangitis grado III con choque y trombocitopenia conlleva mortalidad >30–40 % frente a la descompresión endoscópica."},
                        ],
                    },
                    "n2": {
                        "texto": "Durante la CPRE urgente a las 6 horas del ingreso, el endoscopista observa salida de pus franco por la papila y un cálculo grande de 14 mm impactado; el paciente sigue con noradrenalina y plaquetas de 85,000/µL (INR 1.6). ¿Qué estrategia endoscópica recomiendas priorizar en este momento?",
                        "opciones": [
                            {"t": "Descompresión biliar rápida mediante colocación de prótesis plástica sin esfinterotomía amplia ni maniobras prolongadas de litotricia", "ok": True, "ir": "n3", "fb": "Exacto: priorizar el drenaje rápido de bilis purulenta con mínima manipulación reduce el tiempo anestésico y el riesgo hemorrágico en choque séptico."},
                            {"t": "Esfinterotomía máxima con dilatación papilar con balón grande y litotricia mecánica prolongada por 90 minutos", "ok": False, "ir": "n2", "fb": "Peligroso en paciente coagulopático y vasopresor-dependiente: eleva el riesgo de hemorragia grave y descompensación hemodinámica."},
                            {"t": "Abortar el procedimiento sin colocar prótesis porque el cálculo es demasiado grande", "ok": False, "ir": "n2", "fb": "Dejar la vía biliar obstruida con pus perpetúa la sepsis letal."},
                        ],
                    },
                    "n3": {
                        "texto": "A los 5 días el paciente se encuentra afebril, sin vasopresores, con función renal normalizada y coagulación corregida; una segunda CPRE limpia por completo el cálculo de 14 mm. El paciente tiene buen estado funcional basal (ASA II–III compensado). ¿Cuál es el paso final ideal?",
                        "opciones": [
                            {"t": "Dar de alta sin cirugía vesicular porque la esfinterotomía evita definitivamente cualquier complicación futura", "ok": False, "ir": "n3", "fb": "Falso: mantener la vesícula litiásica conlleva alto riesgo de colecistitis aguda y recurrencia de litos ductales."},
                            {"t": "Programar la colecistectomía electiva dentro de 6 meses para evitar inflamación", "ok": False, "ir": "n3", "fb": "Demorar meses eleva 20–35 % los reingresos por complicaciones biliares recurrentes."},
                            {"t": "Realizar colecistectomía laparoscópica durante esta misma hospitalización (dentro de 24–72 h tras la limpieza ductal) y completar 4–7 días de antibióticos efectivos", "ok": True, "ir": "fin", "fb": "Manejo integral de excelencia: previenes recurrencias tempranas y cumples la duración óptima de antibióticos TG18."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Dominaste la estratificación TG18 Grado III, la descompresión biliar rápida en choque séptico y el cierre quirúrgico oportuno en el mismo internamiento.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASGE — Guideline on the Role of Endoscopy in the Evaluation and Management of Choledocholithiasis (Buxbaum JL et al., Gastrointest Endosc)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/30979521/"},
                {"nombre": "Tokyo Guidelines 2018 (TG18) — Diagnostic Criteria and Severity Grading of Acute Cholangitis (Kiriyama S et al., J Hepatobiliary Pancreat Sci)", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/28830138/"},
                {"nombre": "Surgical Infection Society (SIS) — Revised Guidelines on the Management of Intra-Abdominal Infection (Mazuski JE et al., Surg Infect)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28085573/"},
                {"nombre": "SAGES / AHPBA / IHPBA — Safe Cholecystectomy Multi-Society Practice Guideline (Brunt LM et al., Ann Surg)", "anio": 2020, "url": "https://pubmed.ncbi.nlm.nih.gov/32585465/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b2-pancreatitis-aguda-grave",
            "numero": 3,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Pancreatitis aguda grave y sus complicaciones quirúrgicas",
            "subtitulo": "Clasificación de Atlanta revisada, reanimación WATERFALL, nutrición enteral temprana, enfoque step-up en necrosis infectada, pseudoquiste y pseudoaneurisma",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Colecciones de Atlanta revisada, reanimación moderada WATERFALL, enfoque step-up (drenaje + VARD/endoscopía) y complicaciones vasculares",
            "preguntaInicial": "Un paciente de 54 años con pancreatitis biliar necrotizante evoluciona en la semana 5 con fiebre de 38.9 °C, leucocitosis creciente, deterioro hemodinámico leve y TC contrastada que muestra una colección pancreática encapsulada de 11 cm con gas extraluminal en su interior: ¿cómo clasificas la colección, qué antibiótico inicias y por qué el enfoque escalonado sustituyó a la necrosectomía abierta precoz?",
            "resumen": {
                "intro": "Aunque cerca del 80 % de los episodios de pancreatitis aguda cursan de manera leve y autolimitada, el 15 a 20 % que progresa hacia pancreatitis necrotizante o falla orgánica persistente representa una de las urgencias abdominales de mayor mortalidad y complejidad multidisciplinaria. En los últimos quince años, el manejo quirúrgico vivió una revolución basada en ensayos clínicos emblemáticos (PANTER, TENSION y WATERFALL): abandonar la hidratación agresiva desmedida, nutrir tempranamente por vía enteral, retrasar la intervención hasta la encapsulación y aplicar un enfoque escalonado mínimamente invasivo ante necrosis infectada.",
                "secciones": [
                    {
                        "titulo": "Clasificación de Atlanta revisada: gravedad, falla orgánica y cuatro colecciones",
                        "rotulos": [
                            "Gravedad y falla orgánica",
                            "Colecciones <4 semanas",
                            "Pseudoquiste vs. WON",
                            "Papel de la TC contrastada",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b2-svg-pancreatitis-stepup",
                            "Clasificación de Atlanta revisada, soporte temprano WATERFALL y algoritmo step-up en necrosis pancreática infectada.",
                        ),
                        "puntos": [
                            "La clasificación de Atlanta revisada (2012) estratifica la gravedad según la presencia de complicaciones locales y la duración de la falla orgánica evaluada mediante el puntaje de Marshall modificado (respiratoria, cardiovascular y renal): leve sin falla orgánica ni complicaciones; moderadamente grave con falla orgánica transitoria (<48 horas) o complicaciones locales/sistémicas; y grave cuando existe falla orgánica persistente (>48 horas), cuya mortalidad supera el 30 %.",
                            "Desde el punto de vista morfológico, distingue la pancreatitis edematosa intersticial de la necrotizante y clasifica estrictamente las colecciones según el tiempo de evolución (<4 semanas frente a >=4 semanas) y la presencia de tejido necrótico. Antes de las 4 semanas, sin pared definida, se distinguen la colección líquida peripancreática aguda (APFC, solo líquido en pancreatitis intersticial) y la colección necrótica aguda (ANC, mezcla heterogénea de líquido y tejido necrótico pancreático o peripancreático).",
                            "Pasadas las 4 semanas, estas colecciones maduran desarrollando una pared fibrosa inflamatoria bien delimitada: la APFC evoluciona a pseudoquiste pancreático (colección puramente líquida con pared no epitelizada) y la ANC evoluciona a necrosis encapsulada o walled-off necrosis (WON), caracterizada por contenido heterogéneo con detritos sólidos y líquidos rodeado por una cápsula reactiva que facilita intervenciones seguras.",
                            "La tomografía computarizada con contraste intravenoso no suele requerirse al ingreso si el diagnóstico clínico-bioquímico es claro; su momento óptimo para cuantificar la necrosis pancreática es entre las 72 y 96 horas del inicio del dolor, cuando la isquemia glandular ya se ha establecido. Solicitarla antes subestima la extensión real de la necrosis y expone innecesariamente a contraste y radiación.",
                        ],
                    },
                    {
                        "titulo": "Soporte fisiológico temprano: reanimación WATERFALL, analgesia y nutrición enteral",
                        "rotulos": [
                            "Reanimación WATERFALL",
                            "Ringer lactato balanceado",
                            "Nutrición enteral temprana",
                            "Cero antibiótico profiláctico",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "Anatomía pancreatobiliar y extensión peripancreática de las colecciones líquidas y necróticas agudas.",
                        ),
                        "puntos": [
                            "El ensayo clínico multicéntrico WATERFALL (NEJM 2022) cambió el paradigma histórico de la hidratación masiva al demostrar que la reanimación agresiva (bolo 20 mL/kg + 3 mL/kg/h) no redujo la pancreatitis moderada ni grave frente a la reanimación moderada (bolo de 10 mL/kg únicamente si hay hipovolemia, seguido de 1.5 mL/kg/h), pero casi triplicó la sobrecarga hídrica (20.5 % frente a 6.3 %), obligando a detener el estudio precozmente.",
                            "El cristaloide de primera elección es el Ringer lactato frente a solución salina 0.9 %, ya que atenúa la acidosis metabólica hiperclorémica y reduce marcadores inflamatorios sistémicos como la PCR. Las metas de perfusión deben reevaluarse dinámicamente cada 8 a 12 horas vigilando frecuencia cardiaca, presión arterial media, gasto urinario (>0.5 mL/kg/h), descenso del nitrógeno ureico (BUN) y hematocrito, evitando balances positivos excesivos.",
                            "La nutrición enteral temprana (vía oral a tolerancia en casos leves o mediante sonda nasogástrica o nasoyeyunal dentro de las primeras 24 a 72 horas en pancreatitis grave) constituye una intervención terapéutica que salva vidas. Mantener el flujo luminal preserva el trofismo de la mucosa intestinal, evita la atrofia vellositaria y frena la translocación bacteriana responsable de infectar la necrosis pancreática; la nutrición parenteral se reserva solo para intolerancia absoluta.",
                            "Las guías WSES 2019 e IAP/APA son tajantes respecto a la profilaxis antimicrobiana: NO se deben administrar antibióticos profilácticos en pancreatitis aguda grave ni en necrosis pancreática estéril, pues no disminuyen la infección ni la mortalidad y sí seleccionan cepas multidrogorresistentes y candidiasis invasiva. Los antibióticos se indican únicamente ante infección pancreática o extrapancreática confirmada o fuertemente sospechada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 49 años con pancreatitis aguda biliar ingresa normovolémico, con presión arterial 126/78 mmHg y hematocrito 43 %. ¿Qué régimen hídrico inicial con Ringer lactato aplicas según el estudio WATERFALL y cuándo inicias antibióticos?",
                            "respuesta": "Al estar normovolémico, omite el bolo inicial (que se reserva a 10 mL/kg solo en hipovolemia) e inicia infusión moderada de Ringer lactato a 1.5 mL/kg/h con reevaluación clínica cada 12 horas. No inicies antibióticos profilácticos en ausencia de colangitis o infección documentada.",
                        },
                    },
                    {
                        "titulo": "Sospecha diagnóstica y manejo antimicrobiano de la necrosis pancreática infectada",
                        "rotulos": [
                            "Clínica de infección tardía",
                            "Gas en TC vs. punción PAAF",
                            "Carbapenémicos y penetración",
                            "Por qué esperar >=4 semanas",
                        ],
                        "puntos": [
                            "La infección de la necrosis pancreática afecta a 30–40 % de los pacientes con pancreatitis necrotizante, generalmente a partir de la segunda o tercera semana por translocación de flora intestinal (Escherichia coli, Klebsiella, Enterococcus, Pseudomonas y anaerobios). Se sospecha ante deterioro clínico tardío tras una estabilización inicial, fiebre persistente, taquicardia, empeoramiento de falla orgánica y ascenso sostenido de PCR o procalcitonina (>1.8–3.8 ng/mL).",
                            "El hallazgo tomográfico de gas extraluminal dentro de una colección necrótica pancreática o peripancreática es prácticamente patognomónico de infección y permite confirmar el diagnóstico sin necesidad de biopsia. La aspiración con aguja fina guiada por TC (PAAF) ya NO se realiza de forma rutinaria debido a falsos negativos (10–25 %) y riesgo de contaminar necrosis estéril; se reserva solo para duda diagnóstica persistente.",
                            "Confirmada o fuertemente sospechada la necrosis infectada, se inician antibióticos intravenosos con alta penetración en el tejido pancreático necrótico: los carbapenémicos (meropenem o imipenem-cilastatina) representan la primera línea habitual; las quinolonas más metronidazol o cefepime más metronidazol son alternativas válidas. Los antifúngicos no se administran de rutina, sino ante aislamiento de Candida o sospecha alta tras antibioticoterapia prolongada.",
                            "Incluso ante necrosis infectada, el principio moderno es 'posponer, drenar y desbridar' (delay, drain, debride): siempre que el paciente responda al soporte crítico y antibióticos, se pospone cualquier intervención invasiva hasta completar al menos 4 semanas desde el inicio del cuadro para que la necrosis se demarque y encapsule (WON). Intervenir en necrosis líquida no delimitada eleva dramáticamente sangrado, fístulas y mortalidad.",
                        ],
                    },
                    {
                        "titulo": "Enfoque escalonado (step-up approach): drenaje inicial, VARD y necrosectomía endoscópica",
                        "rotulos": [
                            "Evidencia PANTER y TENSION",
                            "Drenaje percutáneo/transmural",
                            "Técnica quirúrgica VARD",
                            "Evitar cirugía abierta precoz",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Monitoreo de perfusión, control de falla orgánica persistente y soporte hemodinámico en la UCI quirúrgica.",
                        ),
                        "puntos": [
                            "El histórico ensayo aleatorizado PANTER (NEJM 2010) demostró que el enfoque escalonado mínimamente invasivo (step-up approach) frente a la necrosectomía abierta primaria redujo las complicaciones mayores o muerte de 69 % a 40 %, disminuyó la falla orgánica múltiple nueva (12 % frente a 40 %), bajó la incidencia de diabetes y hernias incisionales, y permitió que el 35 % de los pacientes se curara únicamente con drenaje por catéter sin requerir nunca cirugía.",
                            "El primer peldaño del step-up consiste en drenar la colección infectada mediante abordaje endoscópico transmural guiado por USE (cistogastrostomía o cistoduodenostomía con prótesis metálica de aposición luminal LAMS o doble cola de cochino) cuando la WON contacta la pared gástrica/duodenal, o mediante catéter percutáneo retroperitoneal izquierdo (preferiblemente 12–14 Fr, escalable) cuando se extiende por las correderas paracólicas.",
                            "Si tras 48 a 72 horas de drenaje efectivo y lavados no hay mejoría clínica ni bioquímica, se escala al segundo peldaño mínimamente invasivo: necrosectomía endoscópica directa a través del stent transmural (ensayo TENSION demostró menor tasa de fístula pancreática externa y menor estancia frente a la vía quirúrgica) o desbridamiento retroperitoneal asistido por video (VARD), que accede por una incisión subcostal izquierda de 5 cm siguiendo el trayecto del catéter percutáneo.",
                            "La laparotomía abierta precoz (<2–4 semanas) se evita sistemáticamente por su mortalidad superior al 40–60 %. Sus escasas indicaciones vigentes de rescate son síndrome compartimental abdominal refractario a manejo médico y descompresión percutánea (presión intraabdominal >20 mmHg con falla orgánica nueva), isquemia o perforación intestinal masiva, hemorragia catastrófica no controlable por radiología intervencionista o falla completa del enfoque escalonado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente en la semana 5 de pancreatitis necrotizante tiene WON infectada de 12 cm extendida hacia la corredera parietocólica izquierda y no mejora tras 72 horas de meropenem y un catéter percutáneo retroperitoneal izquierdo de 14 Fr permeable. ¿Cuál es el siguiente paso del enfoque escalonado?",
                            "respuesta": "Escalar al siguiente peldaño mínimamente invasivo: optimizar el calibre/lavado del drenaje y realizar desbridamiento retroperitoneal asistido por video (VARD) siguiendo el trayecto del catéter izquierdo, evitando una laparotomía abierta transperitoneal.",
                        },
                    },
                    {
                        "titulo": "Complicaciones locales tardías: pseudoquiste sintomático, pseudoaneurisma y conducto desconectado",
                        "rotulos": [
                            "Manejo del pseudoquiste",
                            "Pseudoaneurisma y embolización",
                            "Trombosis venosa esplénica",
                            "Conducto pancreático desconectado",
                        ],
                        "puntos": [
                            "El pseudoquiste pancreático maduro (>4 semanas, sin necrosis sólida) suele resolverse espontáneamente cuando es pequeño y asintomático, sin importar estrictamente el tamaño histórico de 6 cm como criterio aislado. El drenaje se indica ante síntomas persistentes (dolor, saciedad temprana), obstrucción gástrica o biliar, infección o crecimiento rápido; la cistogastrostomía endoscópica guiada por USE es el estándar por encima del drenaje quirúrgico abierto o laparoscópico.",
                            "La erosión enzimática de arterias peripancreáticas (con mayor frecuencia arteria esplénica, seguida de gastroduodenal y pancreatoduodenal) genera pseudoaneurismas con riesgo letal de hemorragia masiva intraquística, retroperitoneal o hemosuccus pancreaticus. Ante caída súbita de hemoglobina, sangrado por drenajes o dolor agudo en un paciente con pancreatitis necrotizante o pseudoquiste, se debe efectuar angiotomografía inmediata seguida de angioembolización transcatéter de urgencia.",
                            "La inflamación peripancreática produce trombosis de la vena esplénica en 10 a 20 % de las pancreatitis necrotizantes, generando hipertensión portal izquierda (segmentaria) con várices gástricas fúndicas aisladas. La anticoagulación rutinaria en trombosis esplénica aislada es controvertida si existe alto riesgo hemorrágico; la esplenectomía se reserva únicamente para hemorragia variceal refractaria no controlable endoscópicamente.",
                            "Cuando la necrosis destruye por completo un segmento del cuello o cuerpo pancreático dejando una cola viable aislada sin drenaje al duodeno, surge el síndrome del conducto pancreático desconectado (DPDS). Se manifiesta como colecciones recurrentes o fístulas pancreáticas externas persistentes y se maneja manteniendo stents plásticos transmurales a largo plazo o mediante pancreatectomía distal en centros HPB.",
                        ],
                    },
                    {
                        "titulo": "Momento óptimo de la colecistectomía en pancreatitis biliar leve frente a grave",
                        "rotulos": [
                            "Biliar leve: mismo ingreso",
                            "Biliar grave: cirugía diferida",
                            "Papel de la CPRE en biliar",
                            "Síndrome compartimental",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Cascada inflamatoria sistémica, daño endotelial y sepsis tardía por translocación bacteriana en necrosis pancreática.",
                        ),
                        "puntos": [
                            "En la pancreatitis aguda biliar leve (sin colecciones peripancreáticas ni necrosis), el ensayo aleatorizado PONCHO demostró de forma concluyente que realizar la colecistectomía laparoscópica durante la misma hospitalización (una vez resuelto el dolor y tolerada la vía oral) reduce drásticamente las complicaciones biliares recurrentes (5 % frente a 17 %) sin incrementar dificultades técnicas ni lesiones biliares frente a la cirugía de intervalo.",
                            "Por el contrario, en la pancreatitis biliar necrotizante o complicada con colecciones peripancreáticas moderadas o graves, la colecistectomía temprana aumenta significativamente la morbilidad infecciosa y el riesgo quirúrgico. Debe diferirse al menos 6 semanas hasta que haya cedido la inflamación activa y las colecciones se hayan resuelto, estabilizado o drenado adecuadamente.",
                            "En pancreatitis biliar aguda SIN colangitis ni obstrucción biliar persistente, el ensayo APEC confirmó que la CPRE urgente (<24 horas) no reduce la mortalidad ni las complicaciones graves frente al manejo conservador. Por ello, la CPRE urgente en pancreatitis biliar se indica únicamente ante colangitis aguda concomitante o colestasis obstructiva persistente demostrada.",
                            "En la fase hiperaguda de pancreatitis grave, la vigilancia seriada de la presión intraabdominal (PIA) mediante sonda vesical permite detectar hipertensión intraabdominal (>12 mmHg) y síndrome compartimental abdominal (>20 mmHg con nueva falla orgánica). Antes de recurrir a laparostomía descompresiva de última línea, deben agotarse medidas no operatorias: descompresión nasogástrica/rectal, paracentesis de ascitis pancreática, balance hídrico estricto y relajación neuromuscular transitoria.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: Colecciones de Atlanta revisada y manejo intervencionista",
                    "columnas": ["Colección (Atlanta 2012)", "Tiempo", "Contenido y pared", "Manejo quirúrgico/intervencionista"],
                    "filas": [
                        ["APFC (líquida aguda)", "<4 semanas", "Líquido homogéneo, sin necrosis ni pared", "Manejo conservador; suele resolverse sola (no drenar)"],
                        ["Pseudoquiste pancreático", ">=4 semanas", "Líquido homogéneo con pared fibrosa definida", "Observar si asintomático; cistogastrostomía USE si sintomático"],
                        ["ANC (necrótica aguda)", "<4 semanas", "Líquido + necrosis sólida, sin pared madura", "Soporte + carbapenémico si infectada; diferir drenaje salvo sepsis refractaria"],
                        ["WON (necrosis encapsulada)", ">=4 semanas", "Detritos necróticos + líquido con pared madura", "Si infectada/sintomática: step-up (drenaje transmural/percutáneo -> endoscopía/VARD)"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar reanimación hídrica agresiva (20 mL/kg + 3 mL/kg/h) de rutina en pancreatitis aguda, triplicando la sobrecarga pulmonar y el síndrome compartimental.",
                    "Prescribir antibióticos profilácticos en pancreatitis aguda grave o necrosis estéril sin evidencia clínica ni radiológica de infección.",
                    "Ejecutar necrosectomía quirúrgica abierta precoz (<4 semanas) en una colección necrótica aguda no encapsulada.",
                    "Pasar por alto un descenso súbito de hemoglobina o sangrado por un drenaje pancreático sin realizar angiotomografía urgente por sospecha de pseudoaneurisma.",
                    "Dar de alta tras una pancreatitis biliar leve sin realizar colecistectomía en la misma hospitalización (o realizarla prematuramente en una necrotizante activa).",
                ],
                "perlas": [
                    "El ensayo WATERFALL demostró que la reanimación moderada con Ringer lactato (1.5 mL/kg/h) iguala eficacia clínica con 3 veces menos sobrecarga hídrica.",
                    "La tomografía contrastada para cuantificar necrosis pancreática debe solicitarse a las 72–96 horas del inicio del cuadro, no en el minuto cero.",
                    "El gas extraluminal dentro de una colección necrótica en la TC confirma necrosis pancreática infectada sin necesidad de punción PAAF.",
                    "En el ensayo PANTER, el 35 % de los pacientes con necrosis pancreática infectada se curó solo con drenaje por catéter sin llegar nunca a necrosectomía.",
                    "El pseudoaneurisma de la arteria esplénica o gastroduodenal se trata de primera línea mediante angioembolización transcatéter, no con laparotomía inicial.",
                    "En pancreatitis biliar leve, la colecistectomía en el mismo internamiento (ensayo PONCHO) evita recurrencias tempranas; en la necrotizante se difiere >=6 semanas.",
                ],
            },
            "guion": {
                "entrada": "Entramos al tercer tema de Cirugía Hepatobiliar y Pancreática R2: la pancreatitis aguda grave y sus complicaciones quirúrgicas. Revisarás Atlanta revisada, el estudio WATERFALL, la nutrición enteral temprana y el enfoque escalonado step-up que transformó la sobrevida.",
                "puentes": [
                    "Primero dominemos el lenguaje exacto de Atlanta revisada: gravedad por falla orgánica y las cuatro colecciones según tiempo y necrosis.",
                    "Ahora actualicemos el soporte temprano con la evidencia de WATERFALL, el papel del Ringer lactato y la nutrición enteral protectora.",
                    "Pasemos a la sospecha clínica y tomográfica de necrosis pancreática infectada y la selección de antibióticos con penetración glandular.",
                    "Analicemos paso a paso el enfoque escalonado step-up: diferir a cuatro semanas, drenar primero y desbridar con endoscopía o VARD.",
                    "Abordemos tres complicaciones tardías decisivas: pseudoquiste sintomático, pseudoaneurisma arterial y conducto pancreático desconectado.",
                    "Cerraremos definiendo el momento exacto de la colecistectomía en pancreatitis biliar y la vigilancia del síndrome compartimental abdominal.",
                ],
                "cierre": "En pancreatitis necrotizante la paciencia basada en evidencia salva vidas: hidrata con moderación, nutre por intestino, espera la encapsulación y sube la escalera terapéutica desde lo menos invasivo.",
            },
            "tarjetas": [
                card("¿Qué diferencia a una colección necrótica aguda (ANC) de una necrosis encapsulada (WON) en la clasificación de Atlanta revisada?", "Ambas contienen necrosis pancreática o peripancreática, pero la ANC ocurre <4 semanas sin pared definida y la WON aparece >=4 semanas rodeada por una pared fibrosa madura."),
                card("¿En qué se diferencia un pseudoquiste pancreático de una necrosis encapsulada (WON) pasadas las 4 semanas?", "El pseudoquiste surge de pancreatitis intersticial y contiene solo líquido homogéneo sin necrosis; la WON deriva de pancreatitis necrotizante y alberga detritos sólidos y líquidos."),
                card("¿Cuál fue el hallazgo central del ensayo WATERFALL (NEJM 2022) sobre líquidos en pancreatitis aguda?", "La hidratación agresiva (20 mL/kg + 3 mL/kg/h) no redujo la pancreatitis moderada/grave frente a la moderada (10 mL/kg solo si hipovolemia + 1.5 mL/kg/h), pero aumentó sobrecarga hídrica (20.5 % vs. 6.3 %)."),
                card("¿Cuál es la ventana ideal para solicitar TC contrastada cuando se busca cuantificar la extensión de necrosis pancreática?", "Entre las 72 y 96 horas desde el inicio del dolor, ya que una TC muy precoz puede subestimar áreas de isquemia glandular aún en evolución."),
                card("¿Por qué está contraindicada la administración rutinaria de antibióticos profilácticos en necrosis pancreática estéril?", "No reduce la infección secundaria ni la mortalidad (guías WSES/IAP-APA) y favorece sobreinfección por bacterias multidrogorresistentes y hongos."),
                card("¿Qué hallazgo tomográfico confirma necrosis pancreática infectada sin requerir aspiración con aguja fina (PAAF)?", "La presencia de burbujas de gas extraluminal dentro de la colección necrótica pancreática o peripancreática."),
                card("¿Qué familia antibiótica representa la primera línea en necrosis pancreática infectada por su excelente penetración tisular?", "Los carbapenémicos (meropenem o imipenem-cilastatina), con cefepime o quinolonas más metronidazol como alternativas."),
                card("¿Qué demostró el ensayo PANTER al comparar el enfoque step-up frente a la necrosectomía abierta primaria?", "Redujo complicaciones mayores o muerte (40 % vs. 69 %) y nueva falla multiorgánica (12 % vs. 40 %), resolviendo 35 % de los casos únicamente con drenaje percutáneo."),
                card("¿Qué significa VARD en el tratamiento quirúrgico escalonado de la necrosis pancreática infectada?", "Desbridamiento retroperitoneal asistido por video (Video-Assisted Retroperitoneal Debridement), ejecutado a través de una pequeña incisión subcostal izquierda siguiendo el trayecto del drenaje percutáneo."),
                card("¿Cuál es la arteria más frecuentemente afectada por un pseudoaneurisma en pancreatitis necrotizante y cuál es su tratamiento de elección?", "La arteria esplénica (seguida de la gastroduodenal), y su tratamiento de primera línea es la angioembolización transcatéter urgente."),
                card("¿Cuándo está indicada la colecistectomía en pancreatitis aguda biliar grave o necrotizante con colecciones frente a la leve?", "En biliar leve se realiza en el mismo internamiento (ensayo PONCHO); en grave/necrotizante se difiere >=6 semanas hasta resolver inflamación activa y colecciones."),
                card("¿Qué hallazgo define el síndrome del conducto pancreático desconectado (DPDS) tras pancreatitis necrotizante?", "Disrupción completa del conducto pancreático principal con un segmento distal (cola) viable pero desconectado del duodeno, causando fístulas o colecciones persistentes."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 50 años lleva 5 semanas hospitalizado por pancreatitis aguda necrotizante biliar; la TC de control muestra una colección heterogénea de 10 cm con pared fibrosa gruesa, detritos sólidos en su interior y sin gas. ¿Cómo se clasifica según Atlanta revisada?",
                    [
                        "Necrosis encapsulada o walled-off necrosis (WON) estéril",
                        "Pseudoquiste pancreático simple",
                        "Colección líquida peripancreática aguda (APFC)",
                        "Colección necrótica aguda (ANC) infectada",
                    ],
                    0,
                    "Una colección >4 semanas con pared bien definida y contenido heterogéneo con detritos necróticos corresponde a necrosis encapsulada (WON); al no haber clínica séptica ni gas se considera estéril.",
                ),
                preg(
                    "De acuerdo con el ensayo clínico WATERFALL (2022), ¿qué esquema de reanimación con Ringer lactato se recomienda en un paciente con pancreatitis aguda que llega con signos clínicos de hipovolemia moderada?",
                    [
                        "Bolo rápido de 30 mL/kg seguido de infusión fija de 4 mL/kg/h durante 48 horas",
                        "Bolo inicial de 10 mL/kg seguido de infusión moderada a 1.5 mL/kg/h, reevaluando clínicamente cada 12 horas",
                        "Restricción hídrica absoluta con diurético de asa desde la primera hora",
                        "Infusión exclusiva de solución salina 0.9 % a 3 mL/kg/h sin vigilancia de balance",
                    ],
                    1,
                    "El protocolo moderado de WATERFALL administra 10 mL/kg solo si existe hipovolemia y continúa a 1.5 mL/kg/h con reevaluaciones periódicas para evitar sobrecarga hídrica.",
                ),
                preg(
                    "Un paciente en el día 10 de pancreatitis aguda grave con 50 % de necrosis pancreática en TC cursa con falla respiratoria persistente pero sin fiebre, sin gas en TC y con cultivos negativos. ¿Cuál es la conducta correcta respecto a nutrición y antibióticos?",
                    [
                        "Ayuno total con nutrición parenteral obligatoria y meropenem profiláctico por 14 días",
                        "Dieta líquida únicamente después de 3 semanas y vancomicina profiláctica",
                        "Iniciar o mantener nutrición enteral temprana por sonda (nasogástrica o nasoyeyunal) y NO administrar antibióticos profilácticos",
                        "Laparotomía exploradora inmediata para lavado retroperitoneal preventivo",
                    ],
                    2,
                    "La nutrición enteral temprana protege la barrera mucosa y disminuye infecciones; la necrosis estéril nunca justifica antibióticos profilácticos ni cirugía precoz.",
                ),
                preg(
                    "En la semana 5 de una pancreatitis necrotizante, un paciente presenta fiebre de 39 °C, deterioro clínico, procalcitonina elevada y TC con WON de 11 cm adyacente a la pared posterior del estómago con gas extraluminal. ¿Cuál es la estrategia inicial basada en evidencia?",
                    [
                        "Necrosectomía abierta inmediata por laparotomía media xifopúbica",
                        "Observación sin antibióticos ni drenaje durante 4 semanas adicionales",
                        "Resección pancreatoduodenal (Whipple) de urgencia",
                        "Iniciar carbapenémico intravenoso y realizar drenaje transmural guiado por USE (o percutáneo) como primer paso del enfoque escalonado",
                    ],
                    3,
                    "Con WON encapsulada (>=4 semanas) e infectada, el step-up approach inicia con carbapenémico y drenaje mínimamente invasivo (endoscópico transmural si adyacente al estómago o percutáneo), reservando necrosectomía solo si falla.",
                ),
                preg(
                    "Un varón de 60 años con pancreatitis necrotizante y catéter percutáneo retroperitoneal presenta súbitamente hipotensión de 84/50 mmHg, caída de hemoglobina de 10.5 a 7.1 g/dL y salida de sangre roja rutilante por el drenaje. ¿Cuál es la sospecha prioritaria y el abordaje diagnóstico-terapéutico de elección?",
                    [
                        "Rotura de pseudoaneurisma arterial peripancreático (arteria esplénica/GDA); angiotomografía inmediata y angioembolización transcatéter urgente",
                        "Úlcera duodenal por estrés aislada; indicar únicamente inhibidor de bomba de protones oral",
                        "Efecto esperado del lavado del catéter; pinzar el drenaje y observar 24 horas",
                        "Coledocolitiasis residual; solicitar CPRE electiva al día siguiente",
                    ],
                    0,
                    "El sangrado agudo centinela o masivo por un drenaje en pancreatitis necrotizante obliga a descartar y embolizar urgentemente un pseudoaneurisma visceral mediante angiografía.",
                ),
                preg(
                    "Una paciente de 44 años cursa con un pseudoquiste pancreático de 7 cm a las 6 semanas de una pancreatitis edematosa intersticial, completamente asintomática, sin obstrucción digestiva ni infección y con tamaño estable. ¿Cuál es el manejo indicado?",
                    [
                        "Cistogastrostomía quirúrgica abierta urgente porque supera los 6 cm",
                        "Manejo conservador con seguimiento clínico e imagenológico, pues un pseudoquiste asintomático no requiere drenaje solo por tamaño",
                        "Aspiración percutánea simple con aguja fina repetida cada semana",
                        "Pancreatectomía distal con esplenectomía",
                    ],
                    1,
                    "Las guías modernas abandonaron la regla rígida de drenar todo pseudoquiste >6 cm; solo se drenan los sintomáticos, complicados (infección, obstrucción) o en crecimiento progresivo.",
                ),
                preg(
                    "¿Cuál de las siguientes situaciones constituye una indicación válida de cirugía abierta de rescate durante la fase temprana de una pancreatitis aguda grave?",
                    [
                        "Necrosis pancreática estéril extensa mayor al 50 % con paciente estable",
                        "Elevación aislada de amilasa sérica mayor a 1,500 U/L al tercer día",
                        "Síndrome compartimental abdominal refractario a medidas médicas y descompresión percutánea (PIA >20 mmHg con falla orgánica nueva) o perforación intestinal",
                        "Presencia de colección líquida peripancreática aguda (APFC) sin infección",
                    ],
                    2,
                    "La laparotomía temprana en pancreatitis grave se reserva estrictamente para emergencias catastróficas como SCA refractario, isquemia/perforación intestinal o sangrado no embolizable.",
                ),
                preg(
                    "Según el ensayo PONCHO y las guías internacionales, ¿cuál es el momento recomendado para la colecistectomía laparoscópica en un paciente recuperado de una pancreatitis aguda biliar leve frente a uno con pancreatitis biliar necrotizante moderada-grave?",
                    [
                        "Diferir 12 semanas en la biliar leve y operar en las primeras 48 horas en la necrotizante",
                        "No operar la vesícula en ninguno de los dos escenarios si la CPRE fue exitosa",
                        "Operar de urgencia en las primeras 24 horas del ingreso en ambos grupos",
                        "Realizar colecistectomía en la misma hospitalización en la biliar leve, y diferirla >=6 semanas hasta resolución de inflamación/colecciones en la necrotizante",
                    ],
                    3,
                    "En biliar leve la colecistectomía en el mismo ingreso evita recurrencias tempranas sin añadir riesgo; en pancreatitis necrotizante operar precozmente eleva infección y morbilidad, debiendo diferirse >=6 semanas.",
                ),
            ],
            "caso": {
                "titulo": "UCI Quirúrgica R2: pancreatitis necrotizante y escalera step-up",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a un varón de 56 años en el día 2 de pancreatitis aguda biliar con SIRS persistente y oliguria leve, normotenso (PA 116/72 mmHg), sin colangitis (BT 1.4 mg/dL, vía biliar no dilatada). El residente menor propone administrar 4 litros rápidos de NaCl 0.9 %, iniciar imipenem profiláctico y dejar ayuno absoluto con NPT. ¿Qué plan corriges de inmediato?",
                        "opciones": [
                            {"t": "Aprobar los 4 litros de NaCl 0.9 % y el imipenem profiláctico para prevenir necrosis infectada", "ok": False, "ir": "n1", "fb": "Error triple: el exceso de NaCl 0.9 % causa acidosis y sobrecarga (WATERFALL), los antibióticos profilácticos no sirven y la NPT precoz aumenta infecciones."},
                            {"t": "Cambiar a reanimación moderada con Ringer lactato (1.5 mL/kg/h; bolo de 10 mL/kg solo si persiste hipovolemia), omitir antibióticos profilácticos y planear nutrición enteral temprana", "ok": True, "ir": "n2", "fb": "Excelente aplicación de WATERFALL y WSES 2019: proteges la perfusión sin encharcar al paciente y preservas la barrera intestinal."},
                            {"t": "Solicitar CPRE urgente inmediata pese a no tener colangitis ni obstrucción biliar", "ok": False, "ir": "n1", "fb": "El ensayo APEC demostró que la CPRE urgente sin colangitis ni obstrucción no aporta beneficio en pancreatitis biliar."},
                        ],
                    },
                    "n2": {
                        "texto": "El paciente evoluciona con pancreatitis necrotizante del cuerpo pancreático (45 % necrosis en TC a las 96 h) y logra estabilizarse con soporte en UCI y nutrición enteral. Al iniciar la semana 5 desarrolla fiebre de 38.8 °C, leucocitos de 19,200/µL y la TC revela una WON encapsulada de 11 cm con burbujas de gas extraluminal adosada a la pared gástrica posterior. ¿Qué conducta eliges?",
                        "opciones": [
                            {"t": "Iniciar meropenem IV y realizar drenaje endoscópico transmural guiado por USE (o percutáneo si no hay acceso endoscópico) como primer peldaño del step-up", "ok": True, "ir": "n3", "fb": "Decisión óptima: confirmaste WON infectada por gas en TC, cubriste con carbapenémico y elegiste el drenaje mínimamente invasivo inicial."},
                            {"t": "Programar laparotomía media abierta inmediata para necrosectomía amplia con abdomen abierto", "ok": False, "ir": "n2", "fb": "La necrosectomía abierta primaria incrementa drásticamente falla orgánica nueva y complicaciones mayores frente al enfoque step-up (PANTER)."},
                            {"t": "Puncionar con aguja fina (PAAF) para confirmar infección antes de dar antibióticos", "ok": False, "ir": "n2", "fb": "Innecesario: el gas extraluminal dentro de la WON en la TC es diagnóstico de infección sin requerir PAAF."},
                        ],
                    },
                    "n3": {
                        "texto": "Cuatro días después del drenaje transmural y lavado, el paciente persiste con fiebre de 38.5 °C y detritos necróticos sólidos abundantes retenidos en la cavidad WON, sin hemorragia ni perforación. ¿Cuál es el siguiente paso dentro del protocolo escalonado?",
                        "opciones": [
                            {"t": "Retirar el stent endoscópico y suspender los antibióticos por falta de respuesta", "ok": False, "ir": "n3", "fb": "Retirar el drenaje dejaría una necrosis infectada cerrada con alto riesgo de choque séptico."},
                            {"t": "Convertir directamente a pancreatectomía total abierta", "ok": False, "ir": "n3", "fb": "Cirugía desproporcionada y de mortalidad prohibitiva en inflamación aguda."},
                            {"t": "Escalar a necrosectomía endoscópica directa (o VARD si se utilizó ruta percutánea retroperitoneal) y diferir la colecistectomía biliar hasta resolución completa (>=6 semanas)", "ok": True, "ir": "fin", "fb": "Manejo de libro: completas el step-up mínimamente invasivo y difieres la colecistectomía hasta extinguir la inflamación peripancreática."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste reanimación WATERFALL, nutrición enteral temprana, diagnóstico de WON infectada y ejecución completa del enfoque escalonado step-up.",
                    },
                },
            },
            "guias": [
                {"nombre": "Acute Pancreatitis Classification Working Group — Revised Atlanta Classification 2012 (Banks PA et al., Gut)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/23100216/"},
                {"nombre": "WSES — 2019 Guidelines for the Management of Severe Acute Pancreatitis (Leppäniemi A et al., World J Emerg Surg)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31210778/"},
                {"nombre": "WATERFALL Trial — Aggressive or Moderate Fluid Resuscitation in Acute Pancreatitis (de-Madaria E et al., N Engl J Med)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/36103838/"},
                {"nombre": "IAP / APA — Evidence-Based Guidelines for the Management of Acute Pancreatitis (Working Group IAP/APA, Pancreatology)", "anio": 2013, "url": "https://pubmed.ncbi.nlm.nih.gov/24054878/"},
                {"nombre": "PANTER Trial — A Step-Up Approach or Open Necrosectomy for Necrotizing Pancreatitis (van Santvoort HC et al., N Engl J Med)", "anio": 2010, "url": "https://doi.org/10.1056/NEJMoa0908821"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b2-quistes-abscesos-hepaticos",
            "numero": 4,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Lesiones quísticas y abscesos hepáticos",
            "subtitulo": "Absceso hepático piógeno frente a amebiano, drenaje percutáneo y quirúrgico, quistes hepáticos simples, cistoadenoma mucinoso y enfermedad hidatídica OMS",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Diferenciación absceso piógeno vs. amebiano, quiste simple vs. cistoadenoma mucinoso y algoritmo OMS-PAIR/cirugía en hidatidosis hepática",
            "preguntaInicial": "Un varón de 38 años originario de zona endémica acude con 8 días de fiebre de 38.9 °C, dolor en hipocondrio derecho y hepatomegalia dolorosa; la TC contrastada revela una lesión hipodensa única de 7.5 cm con pared realzada en el lóbulo izquierdo hepático adyacente al pericardio: ¿cómo distingues un absceso amebiano de uno piógeno, qué tratamiento inicias y cuándo está indicado el drenaje inmediato?",
            "resumen": {
                "intro": "Las lesiones focales con contenido líquido del hígado abarcan un espectro muy amplio que exige precisión diagnóstica absoluta antes de introducir una aguja o un trócar laparoscópico. Confundir un absceso piógeno con uno amebiano retrasa el control de foco; fenestrar un cistoadenoma biliar mucinoso creyendo que es un quiste simple condena a la recidiva neoplásica; y puncionar sin cobertura antiparasitaria un quiste hidatídico puede precipitar choque anafiláctico letal. A nivel R2, diferenciar estas cinco entidades mediante clínica, serología e imagen guía intervenciones seguras y curativas.",
                "secciones": [
                    {
                        "titulo": "Absceso hepático piógeno: etiología, microbiología y control de foco percutáneo o quirúrgico",
                        "rotulos": [
                            "Vías biliar y portal",
                            "Flora y Klebsiella virulenta",
                            "Drenaje percutáneo + IV",
                            "Indicaciones de cirugía",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b2-svg-quistes-abscesos-hepaticos",
                            "Abordaje comparativo del absceso piógeno y amebiano, quiste simple, cistoadenoma mucinoso e hidatidosis hepática.",
                        ),
                        "puntos": [
                            "El absceso hepático piógeno (AHP) tiene hoy como causa principal el origen biliar ascendente (colangitis, coledocolitiasis, estenosis biliares o neoplasias periampulares en 40–60 %), seguido por diseminación portal desde focos intraabdominales (diverticulitis, apendicitis perforada, enfermedad inflamatoria intestinal), siembra arterial hematógena, traumatismo o criptogénico en diabéticos. Suele afectar el lóbulo derecho por el flujo portal preferencial y puede ser único o múltiple.",
                            "La microbiología suele ser polimicrobiana con Escherichia coli, Klebsiella pneumoniae, estreptococos del grupo anginosus (milleri), Enterococcus y anaerobios (Bacteroides fragilis). Las cepas hipervirulentas de K. pneumoniae (fenotipo hipermucoviscoso K1/K2) originan abscesos monomicrobianos en pacientes diabéticos o sin patología biliar previa y pueden causar complicaciones metastásicas graves como endoftalmitis o meningitis séptica.",
                            "El tratamiento de primera línea combina antibióticos intravenosos empíricos de amplio espectro (ceftriaxona + metronidazol, piperacilina-tazobactam o meropenem según gravedad, ajustando por cultivos y manteniendo 2–6 semanas según respuesta) junto con drenaje percutáneo guiado por ultrasonido o TC. En abscesos >5 cm el drenaje con catéter continuo supera a la aspiración con aguja única; lesiones muy pequeñas (<3 cm) pueden responder a antibióticos solos con vigilancia estrecha.",
                            "El drenaje quirúrgico (laparoscópico o abierto) del absceso piógeno se reserva para indicaciones precisas: ruptura libre a cavidad peritoneal con peritonitis difusa, abscesos grandes multiloculados con pus espeso que fracasan tras drenaje percutáneo, localización anatómica inaccesible de forma segura por radiología intervencionista, o existencia de una patología quirúrgica subyacente simultánea que requiera resolución operatoria (como diverticulitis perforada o obstrucción biliar no resolvible por CPRE).",
                        ],
                    },
                    {
                        "titulo": "Absceso hepático amebiano: diagnóstico serológico, tratamiento médico y criterios de drenaje",
                        "rotulos": [
                            "Entamoeba y epidemiología",
                            "Serología y 'pasta de anchoas'",
                            "Metronidazol + luminal",
                            "Cuándo drenar un amebiano",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Respuesta inflamatoria sistémica y daño microvascular en abscesos hepáticos complicados con sepsis.",
                        ),
                        "puntos": [
                            "El absceso hepático amebiano (AHA) es la manifestación extraintestinal más común de la infección por Entamoeba histolytica, particularmente prevalente en México y regiones tropicales en varones adultos jóvenes (relación hombre:mujer cercana a 7–10:1). Los trofozoítos invaden la mucosa colónica, alcanzan el hígado por la vena porta y producen necrosis licuefactiva hepatocelular con mínimo infiltrado purulento verdadero, localizándose en 70–80 % como lesión única en el lóbulo derecho.",
                            "La serología para anticuerpos anti-E. histolytica (ELISA o hemaglutinación indirecta) posee una sensibilidad superior al 90–95 % tras la primera semana y es la prueba confirmatoria de elección, ya que el examen coproparasitoscópico resulta negativo en más de la mitad de los pacientes. Si se llega a aspirar, el contenido clásico es un material achocolatado inodoro descrito como 'pasta de anchoas', habitualmente estéril sin trofozoítos en el centro necrótico.",
                            "A diferencia del absceso piógeno, el tratamiento de primera línea del AHA no complicado es exclusivamente médico: metronidazol (750 mg VO/IV cada 8 horas por 7–10 días) o tinidazol, logrando defervescencia y mejoría del dolor en 48 a 72 horas en más del 85 % de los casos. Es obligatorio completar siempre con un agente amebicida luminal (paromomicina o diyodohidroxiquinoleína/diloxanida) para erradicar quistes intestinales y evitar recaídas.",
                            "El drenaje percutáneo guiado en un absceso amebiano NO es rutinario, pero tiene cuatro indicaciones bien definidas: ausencia de mejoría clínica o persistencia febril tras 48–72 horas de metronidazol, riesgo inminente de ruptura (especialmente abscesos >5 cm en el lóbulo hepático izquierdo por riesgo letal de taponamiento cardiaco al romperse hacia el pericardio, o lesiones >10 cm con pared delgada), duda diagnóstica con absceso piógeno o sobreinfección bacteriana demostrada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 34 años con antecedente de diarrea disenteriforme hace un mes presenta fiebre de 38.7 °C, leucocitos 14,000/µL, serología positiva para E. histolytica y lesión única de 6.5 cm en el lóbulo izquierdo hepático a 4 mm de la cápsula subdiafragmática pericárdica. ¿Basta el metronidazol aislado?",
                            "respuesta": "No. Aunque se debe iniciar de inmediato metronidazol IV/VO (y luego un agente luminal como paromomicina), un absceso amebiano >5 cm en el lóbulo izquierdo con margen delgado adyacente al pericardio tiene indicación formal de drenaje percutáneo guiado temprano para prevenir ruptura pericárdica mortal.",
                        },
                    },
                    {
                        "titulo": "Quistes hepáticos simples y enfermedad poliquística: observación y fenestración laparoscópica",
                        "rotulos": [
                            "Imagen de quiste simple",
                            "Indicación solo si síntomas",
                            "Fenestración laparoscópica",
                            "Poliquistosis hepática",
                        ],
                        "puntos": [
                            "Los quistes hepáticos simples son lesiones congénitas benignas revestidas por epitelio biliar cuboidal que carecen de comunicación con el árbol biliar y se hallan incidentalmente en 2 a 5 % de la población adulta. En ultrasonido y TC muestran criterios estrictos: lesión redondeada anecoica/hipodensa de contenido líquido homogéneo, pared imperceptible sin realce con contraste, sin tabiques gruesos, calcificaciones ni nódulos murales.",
                            "La guía EASL 2022 establece de forma contundente que los quistes hepáticos simples asintomáticos NO requieren tratamiento ni seguimiento imagenológico periódico, independientemente de su tamaño. La intervención se reserva exclusivamente para pacientes con síntomas claramente atribuibles al efecto de masa (dolor en hipocondrio derecho, saciedad temprana, disnea, compresión biliar o vascular) o complicaciones como hemorragia intraquística o infección.",
                            "La aspiración percutánea simple de un quiste hepático tiene tasas de recurrencia cercanas al 100 % porque el epitelio continúa secretando líquido; la escleroterapia percutánea con etanol o polidocanol es una alternativa para pacientes de alto riesgo quirúrgico. El tratamiento quirúrgico definitivo de elección es la fenestración (destechamiento amplio o unroofing) laparoscópica resecando la mayor porción posible de la cúpula extrahepática, verificando ausencia de fugas biliares y enviando toda la pared a patología para descartar neoplasia oculta.",
                            "En la enfermedad poliquística hepática (aislada o asociada a poliquistosis renal autosómica dominante), las opciones escalonan desde análogos de somatostatina (lanreótido/octreótido) y fenestración laparoscópica de quistes dominantes superficiales hasta resección hepática parcial o trasplante hepático en casos con hepatomegalia masiva incapacitante, desnutrición o hipertensión portal refractaria.",
                        ],
                    },
                    {
                        "titulo": "Neoplasias quísticas mucinosas del hígado (cistoadenoma biliar mucinoso)",
                        "rotulos": [
                            "Signos de alarma en imagen",
                            "Estroma de tipo ovárico",
                            "Nunca fenestrar ni aspirar",
                            "Resección R0 completa",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-shr-chc-celiaca",
                            "Caracterización por imagen de lesiones focales hepáticas complejas y diferenciación entre quiste simple y neoplasia quística.",
                        ),
                        "puntos": [
                            "La neoplasia quística mucinosa hepática (MCN-L, clásicamente llamada cistoadenoma biliar mucinoso) es una lesión premaligna poco frecuente (<5 % de quistes hepáticos) que predomina ampliamente en mujeres de mediana edad (40–60 años) y se ubica con mayor frecuencia en el lóbulo izquierdo (segmento IV). Su importancia quirúrgica radica en su potencial de transformación maligna hacia cistoadenocarcinoma mucinoso en 10 a 20 % de los casos.",
                            "Las guías EASL 2022 destacan los rasgos radiológicos de sospecha en RM o TC contrastada que diferencian una MCN-L de un quiste simple: lesión multilocular con septos internos engrosados que captan contraste, pared gruesa o irregular, nódulos murales, proyecciones papilares, calcificaciones parietales o dilatación ductal biliar aguas arriba. Los marcadores séricos (CA 19-9 o CEA) tienen baja sensibilidad y nunca excluyen el diagnóstico.",
                            "Histopatológicamente se define por un epitelio mucinoso columnar sustentado sobre un estroma subepitelial denso similar al estroma ovárico (positivo para receptores de estrógeno y progesterona), sin comunicación franca con el árbol biliar principal —lo que la distingue de la neoplasia papilar intraductal biliar (IPNB)—. La biopsia preoperatoria o aspiración del líquido quístico suele evitarse por riesgo de diseminación peritoneal y bajo rendimiento diagnóstico.",
                            "La regla quirúrgica inquebrantable ante sospecha de cistoadenoma mucinoso hepático es la resección quirúrgica completa con márgenes libres (R0), mediante enucleación anatómica o hepatectomía formal según la relación con pedículos vasculobiliares. Realizar fenestración simple o marsupialización conduce a recidiva en >80 % de los pacientes y siembra peritoneal maligna si existía foco invasor.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 51 años acude por plenitud posprandial; la RM hepática muestra una lesión quística de 8 cm en el segmento IV con tres tabiques gruesos que realzan con gadolinio y un nódulo mural de 9 mm. ¿Por qué está contraindicada la fenestración laparoscópica?",
                            "respuesta": "Los septos realzados y el nódulo mural son criterios clásicos de neoplasia quística mucinosa hepática (cistoadenoma/cistoadenocarcinoma biliar). Fenestrarla provoca recidiva local en >80 % y riesgo de siembra maligna; exige resección quirúrgica completa (hepatectomía o resección anatómica R0).",
                        },
                    },
                    {
                        "titulo": "Enfermedad hidatídica hepática (Echinococcus granulosus) y clasificación OMS",
                        "rotulos": [
                            "Ciclo y anatomía del quiste",
                            "Estadios OMS CE1 a CE5",
                            "Riesgos de ruptura y fístula",
                            "Serología y diagnóstico",
                        ],
                        "puntos": [
                            "La equinococosis quística hepática es una zoonosis causada por la fase larvaria del cestodo Echinococcus granulosus, donde los perros son hospedadores definitivos, los ovinos son intermediarios y el humano es un hospedador accidental tras ingerir huevos fecales. El quiste hidatídico maduro consta de tres capas: periquiste externo (reacción fibrosa del hígado huésped), membrana laminada acelular intermedia y capa germinativa interna productora de vesículas hijas y arenilla hidatídica.",
                            "El Consenso WHO-IWGE clasifica los quistes hidatídicos por ultrasonido en cinco estadios activos, transicionales o inactivos que dirigen el tratamiento: CE1 (unilocular anecoico con doble línea o signo de 'tormenta de nieve', activo), CE2 (multivesicular en 'roseta' o 'panal de abejas' con vesículas hijas, activo), CE3a (membrana desprendida flotando en signo del 'nenúfar', transicional), CE3b (vesículas hijas en matriz sólida, transicional) y CE4–CE5 (contenido heterogéneo sólido o calcificación gruesa en cáscara, inactivos).",
                            "El diagnóstico integra antecedente epidemiológico (convivencia con perros/ganado en zona rural endémica), ultrasonido de alta resolución —mejor que la TC para clasificar el estadio OMS—, RM o TC para evaluar relación vasculobiliar y serología específica (ELISA/Western blot). La eosinofilia periférica aparece en menos del 25 % y suele elevarse principalmente tras fisuración o ruptura del quiste.",
                            "Las complicaciones más temidas de la hidatidosis hepática son la comunicación cistobiliar (presente en 10–25 %, causando colangitis obstructiva por paso de membranas al colédoco), la infección bacteriana secundaria del quiste y la ruptura intraperitoneal o intratorácica con choque anafiláctico grave e hidatidosis peritoneal diseminada. Por ello toda manipulación exige protección farmacológica y técnica estricta.",
                        ],
                    },
                    {
                        "titulo": "Tratamiento de la hidatidosis hepática: albendazol, técnica PAIR y periquistectomía",
                        "rotulos": [
                            "Albendazol perioperatorio",
                            "Indicaciones de PAIR",
                            "Cirugía radical vs. conservadora",
                            "Vigilancia en CE4–CE5",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-hepatitis-autoinmune-biliar",
                            "Relaciones del parénquima hepático con el árbol biliar principal: clave para detectar fístulas cistobiliares en hidatidosis.",
                        ),
                        "puntos": [
                            "El manejo según estadio WHO-IWGE exige iniciar albendazol oral (10–15 mg/kg/día dividido en dos dosis) antes y después de cualquier procedimiento invasivo (usualmente desde al menos 4 días a 4 semanas antes y continuando 1 a 3 meses después) para inactivar protoescólices y prevenir recurrencia o siembra secundaria. En quistes CE1 o CE3a pequeños (<5 cm), el albendazol exclusivo puede lograr curación médica.",
                            "La técnica PAIR (Punción percutánea guiada, Aspiración del contenido, Inyección de agente escolicida como solución salina hipertónica al 20 % o etanol al 95 %, y Reaspiración tras 15–20 minutos) está indicada en quistes activos uniloculares CE1 y CE3a mayores de 5 cm sin comunicación biliar. Está estrictamente contraindicada en quistes con comunicación cistobiliar (por riesgo de colangitis esclerosante química), quistes superficiales con riesgo de ruptura y estadios multivesiculares CE2 o CE3b.",
                            "La cirugía es el tratamiento de elección para quistes grandes multivesiculares CE2 y CE3b, quistes complicados con fístula cistobiliar, compresión vascular/biliar, infección o localización superficial riesgosa. Protegiendo el campo con compresas empapadas en salina hipertónica, las técnicas radicales (periquistectomía total cerrada o hepatectomía) ofrecen menores tasas de recidiva y fuga biliar frente a las técnicas conservadoras (destechamiento + evacuación + cierre de comunicaciones biliares y omentoplastia), reservadas cuando el periquiste adhiere a vasos mayores.",
                            "Finalmente, los quistes inactivos no complicados estadios CE4 y CE5 (especialmente calcificados y asintomáticos) NO requieren cirugía ni albendazol: se manejan bajo vigilancia ecográfica periódica ('watch and wait') para confirmar estabilidad y ausencia de reactivación. Esta selección por estadio evita morbilidad quirúrgica innecesaria en lesiones biológicamente muertas.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: Diagnóstico diferencial y manejo de lesiones líquidas hepáticas",
                    "columnas": ["Entidad", "Claves diagnósticas", "Tratamiento de primera línea", "Indicación quirúrgica principal"],
                    "filas": [
                        ["Absceso piógeno", "Origen biliar/portal, fiebre, cultivo (+), K. pneumoniae/E. coli", "Antibióticos IV amplios + drenaje percutáneo (>5 cm catéter)", "Ruptura peritoneal, falla percutánea, multiloculado o causa quirúrgica"],
                        ["Absceso amebiano", "Zona endémica, lesión única derecha, serología E. histolytica (+)", "Metronidazol + agente luminal (paromomicina)", "Drenaje si lóbulo izquierdo >5 cm (riesgo pericárdico) o falla a 72 h"],
                        ["Quiste hepático simple", "Anecoico, pared fina sin septos ni nódulos (EASL)", "Observar si asintomático; fenestración laparoscópica si síntomas", "Síntomas de masa o complicación (enviar pared a patología)"],
                        ["Cistoadenoma mucinoso", "Mujer mediana edad, tabiques realzados, nódulos murales", "Resección quirúrgica completa R0 (nunca fenestrar)", "Siempre resección por riesgo de malignización (10–20 %)"],
                        ["Quiste hidatídico (OMS)", "E. granulosus, estadios CE1–CE5 por US, serología", "Albendazol; PAIR en CE1/CE3a (>5 cm sin fístula); observar CE4–5", "CE2/CE3b, fístula cistobiliar o complicados -> periquistectomía"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir el amebicida luminal (paromomicina/diloxanida) tras curar un absceso hepático amebiano con metronidazol, propiciando recaídas intestinales y hepáticas.",
                    "Mantener manejo exclusivamente médico en un absceso amebiano grande del lóbulo izquierdo (>5 cm) adyacente al pericardio sin evaluar drenaje preventivo.",
                    "Ejecutar fenestración laparoscópica en un quiste hepático con tabiques gruesos realzados o nódulos murales (posible cistoadenoma mucinoso).",
                    "Inyectar un agente escolicida (etanol o salina hipertónica) en un quiste hidatídico sin descartar comunicación cistobiliar, causando colangitis esclerosante química grave.",
                    "Puncionar o intervenir un quiste hidatídico activo sin cobertura previa con albendazol ni preparación contra anafilaxia.",
                ],
                "perlas": [
                    "El absceso hepático piógeno >5 cm se trata con antibióticos IV más catéter percutáneo continuo; el amebiano no complicado responde en >85 % solo a metronidazol.",
                    "Los abscesos monomicrobianos por Klebsiella pneumoniae hipervirulenta en diabéticos obligan a buscar focos metastásicos oculares (endoftalmitis) o meníngeos.",
                    "Un quiste hepático simple asintomático jamás se opera ni se vigila de rutina, sin importar que supere los 10 cm (EASL 2022).",
                    "Ante septos gruesos realzados o nódulos murales en un quiste hepático, sospecha neoplasia mucinosa y planifica resección completa R0 en lugar de fenestración.",
                    "La técnica PAIR está indicada en hidatidosis CE1 y CE3a (>5 cm) sin comunicación biliar; los estadios CE2 y CE3b requieren manejo quirúrgico.",
                    "Los quistes hidatídicos inactivos y calcificados CE4–CE5 asintomáticos se manejan conservadoramente con estrategia 'watch and wait' sin cirugía.",
                ],
            },
            "guion": {
                "entrada": "Seguimos en Cirugía Hepatobiliar R2 abordando un desafío diagnóstico clásico: lesiones quísticas y abscesos hepáticos. Aprenderás a distinguir sin errores un absceso piógeno de uno amebiano, un quiste simple de un cistoadenoma mucinoso y a aplicar el algoritmo OMS en hidatidosis.",
                "puentes": [
                    "Comencemos con el absceso hepático piógeno: sus vías de entrada, el papel de Klebsiella hipervirulenta y el drenaje percutáneo frente a cirugía.",
                    "Comparemos de inmediato con el absceso hepático amebiano: diagnóstico serológico, metronidazol más agente luminal y excepciones de drenaje urgente.",
                    "Ahora pasemos a los quistes hepáticos simples: cuándo tranquilizar sin operar y cómo ejecutar una fenestración laparoscópica segura.",
                    "En cuarto lugar identifiquemos las señales de alarma del cistoadenoma biliar mucinoso y por qué exige resección completa R0.",
                    "Entremos en la enfermedad hidatídica por Echinococcus granulosus y la lectura práctica de los estadios ecográficos OMS CE1 a CE5.",
                    "Cerraremos eligiendo con precisión entre albendazol, técnica PAIR, periquistectomía y vigilancia conservadora en hidatidosis.",
                ],
                "cierre": "Antes de tocar cualquier lesión líquida del hígado pregúntate siempre si es infecciosa, parasitaria o neoplásica: la imagen precisa y la decisión correcta previenen recidivas, sepsis y anafilaxia.",
            },
            "tarjetas": [
                card("¿Cuál es actualmente la vía etiológica más frecuente del absceso hepático piógeno (AHP)?", "La vía biliar ascendente (colangitis, coledocolitiasis, estenosis o neoplasia biliar en 40–60 %), seguida de diseminación portal por diverticulitis o apendicitis."),
                card("¿Qué complicaciones metastásicas específicas deben vigilarse en abscesos hepáticos por Klebsiella pneumoniae hipervirulenta (K1/K2)?", "Endoftalmitis séptica, absceso cerebral o meningitis y embolismos sépticos pulmonares, especialmente en pacientes con diabetes mellitus."),
                card("¿Cuál es la estrategia de primera línea en un absceso hepático piógeno mayor de 5 cm no roto?", "Antibioticoterapia intravenosa de amplio espectro más drenaje percutáneo guiado por imagen mediante catéter continuo (superior a aspiración única)."),
                card("¿Qué indicaciones justifican el drenaje quirúrgico de un absceso hepático piógeno?", "Ruptura libre con peritonitis, fracaso del drenaje percutáneo en absceso multiloculado, localización inaccesible o patología abdominal quirúrgica concomitante."),
                card("¿Cuál es el estudio confirmatorio no invasivo más sensible para absceso hepático amebiano y cuál es su tratamiento médico completo?", "Serología para anticuerpos anti-Entamoeba histolytica (>90–95 % sensibilidad); se trata con metronidazol (o tinidazol) seguido obligatoriamente de un agente luminal (paromomicina)."),
                card("¿Cuáles son las indicaciones formales de drenaje percutáneo en un absceso hepático amebiano?", "Falta de respuesta clínica tras 48–72 h de metronidazol, riesgo de ruptura en lóbulo izquierdo (>5 cm cercano al pericardio) o lesión muy grande (>10 cm), duda diagnóstica o sobreinfección."),
                card("¿Cuál es la conducta recomendada por EASL 2022 ante un quiste hepático simple asintomático frente a uno sintomático?", "Asintomático: observación sin seguimiento ni cirugía independientemente del tamaño. Sintomático: fenestración (unroofing) laparoscópica amplia enviando la pared a patología."),
                card("¿Qué hallazgos en RM o TC obligan a sospechar un cistoadenoma biliar mucinoso (MCN-L) en vez de un quiste simple?", "Lesión multilocular con tabiques gruesos que captan contraste, pared engrosada, nódulos murales o calcificaciones, habitualmente en mujeres de mediana edad."),
                card("¿Por qué está contraindicada la fenestración simple ante sospecha de cistoadenoma biliar mucinoso hepático?", "Por su riesgo de transformación maligna (10–20 %), tasa de recidiva >80 % tras fenestración y peligro de siembra peritoneal; exige resección quirúrgica completa R0."),
                card("¿Qué caracterizan los estadios ecográficos OMS CE1, CE2, CE3a y CE4–CE5 en hidatidosis hepática?", "CE1: unilocular activo; CE2: multivesicular en roseta activo; CE3a: membrana desprendida (signo del nenúfar, transicional); CE4–CE5: sólidos o calcificados inactivos."),
                card("¿Qué significa PAIR en hidatidosis hepática y cuáles son sus dos contraindicaciones principales?", "Punción, Aspiración, Inyección de escolicida y Reaspiración (para CE1/CE3a >5 cm); contraindicada si existe comunicación cistobiliar (colangitis química) o quistes multivesiculares CE2/CE3b."),
                card("¿Cuál es la ventaja de la periquistectomía radical frente a técnicas conservadoras en quistes hidatídicos quirúrgicos y qué fármaco debe asociarse?", "Reduce recurrencia local y fugas biliares posoperatorias (cuando el periquiste no compromete vasos mayores), siempre combinada con albendazol perioperatorio."),
            ],
            "preguntas": [
                preg(
                    "Un paciente de 67 años con antecedente de coledocolitiasis presenta fiebre en picos, escalofríos, fosfatasa alcalina elevada y TC abdominal con una lesión hipodensa única de 7 cm en el segmento VII con realce periférico y tabiques finos; serología amebiana negativa. ¿Cuál es el manejo inicial de elección?",
                    [
                        "Antibióticos intravenosos de amplio espectro más drenaje percutáneo guiado por imagen con colocación de catéter continuo y cultivo del pus",
                        "Metronidazol oral en monoterapia y cita en consulta externa en 2 semanas",
                        "Laparotomía inmediata para hepatectomía derecha reglada",
                        "Observación sin antibióticos hasta obtener hemocultivos definitivos en 5 días",
                    ],
                    0,
                    "El absceso hepático piógeno >5 cm de origen biliar se maneja de primera línea con antibióticos IV empíricos amplios más catéter percutáneo continuo guiado por imagen.",
                ),
                preg(
                    "Un hombre de 35 años residente en zona tropical consulta por 6 días de fiebre y dolor en hipocondrio derecho; la TC revela una lesión única de 6 cm en el segmento VI (lóbulo derecho) con parénquima residual grueso y la serología ELISA para Entamoeba histolytica es intensamente positiva. El paciente está estable. ¿Qué esquema terapéutico indicas?",
                    [
                        "Drenaje quirúrgico laparoscópico urgente con resección del segmento VI",
                        "Metronidazol (VO/IV 7–10 días) seguido de un amebicida luminal (paromomicina), vigilando respuesta clínica en las siguientes 48–72 horas",
                        "Albendazol oral durante 3 meses y vigilancia ecográfica",
                        "Aspiración percutánea inmediata sin tratamiento farmacológico",
                    ],
                    1,
                    "El absceso hepático amebiano no complicado en lóbulo derecho se resuelve con tratamiento médico exclusivo (metronidazol + agente luminal); el drenaje se reserva si falla a 72 h o hay riesgo de ruptura.",
                ),
                preg(
                    "¿Cuál de los siguientes abscesos hepáticos amebianos tiene indicación formal de drenaje percutáneo temprano además del metronidazol?",
                    [
                        "Absceso de 4 cm en el segmento VI con excelente defervescencia a las 36 horas",
                        "Absceso de 3.5 cm en el segmento VII en paciente afebril tras 48 horas de tratamiento",
                        "Absceso de 7 cm en el lóbulo izquierdo hepático adyacente al pericardio con borde parenquimatoso delgado",
                        "Absceso de 5 cm en lóbulo derecho con disminución progresiva del dolor al segundo día",
                    ],
                    2,
                    "Los abscesos amebianos grandes (>5 cm) del lóbulo izquierdo cercanos al pericardio conllevan riesgo letal de ruptura intrapericárdica y taponamiento cardiaco, justificando drenaje percutáneo temprano.",
                ),
                preg(
                    "Una mujer de 62 años sin síntomas digestivos se realiza un ultrasonido por chequeo rutinario que identifica un quiste hepático simple de 9 cm en el segmento V, anecoico, de pared imperceptible y sin tabiques ni nódulos. Según la guía EASL 2022, ¿cuál es la conducta correcta?",
                    [
                        "Fenestración laparoscópica profiláctica obligatoria por superar 5 cm",
                        "Aspiración percutánea guiada con aguja fina para evitar malignización",
                        "Resección hepática anatómica del segmento V",
                        "Tranquilizar a la paciente y no realizar tratamiento ni vigilancia imagenológica rutinaria",
                    ],
                    3,
                    "Los quistes hepáticos simples asintomáticos no tienen potencial maligno y según EASL 2022 no requieren intervención ni seguimiento periódico independientemente de su tamaño.",
                ),
                preg(
                    "Una paciente de 48 años consulta por molestia crónica en epigastrio; la RM con gadolinio muestra una lesión quística de 7.5 cm en el lóbulo izquierdo con múltiples tabiques engrosados que captan contraste y un nódulo mural hipercaptante. ¿Cuál es el diagnóstico más probable y su manejo quirúrgico?",
                    [
                        "Neoplasia quística mucinosa hepática (cistoadenoma biliar mucinoso); resección quirúrgica completa con márgenes libres (R0)",
                        "Quiste hepático simple hemorrágico; aspiración percutánea simple",
                        "Absceso piógeno crónico; metronidazol oral por 7 días",
                        "Quiste hidatídico estadio CE5; observación sin cirugía",
                    ],
                    0,
                    "Los tabiques gruesos realzados y nódulos murales caracterizan a la neoplasia quística mucinosa hepática, que requiere resección completa R0 y jamás fenestración.",
                ),
                preg(
                    "Un ganadero de 44 años presenta en ultrasonido hepático un quiste de 8 cm en el lóbulo derecho con múltiples vesículas hijas en su interior formando un patrón clásico en 'roseta' o 'panal de abejas' (estadio OMS CE2) y serología positiva para Echinococcus granulosus. ¿Cuál es el tratamiento de elección?",
                    [
                        "Técnica PAIR percutánea exclusiva sin cirugía ni albendazol",
                        "Albendazol perioperatorio más tratamiento quirúrgico (periquistectomía o resección protegiendo el campo y descartando fístula biliar)",
                        "Vigilancia expectante ('watch and wait') sin medicación",
                        "Fenestración laparoscópica simple dejando las membranas libres",
                    ],
                    1,
                    "El estadio multivesicular CE2 es una contraindicación para PAIR debido a las múltiples vesículas hijas; requiere albendazol perioperatorio y cirugía (idealmente periquistectomía radical).",
                ),
                preg(
                    "¿Por qué debe descartarse cuidadosamente la existencia de una comunicación cistobiliar antes de inyectar solución salina hipertónica o etanol durante una técnica PAIR en un quiste hidatídico CE1?",
                    [
                        "Porque el agente escolicida pierde eficacia si entra en contacto con el hierro biliar",
                        "Porque la comunicación biliar convierte al quiste en un estadio CE5 inactivo",
                        "Porque el paso del agente escolicida al árbol biliar provoca colangitis esclerosante química severa e irreversible",
                        "Porque impide administrar albendazol oral después del procedimiento",
                    ],
                    2,
                    "La inyección de etanol o salina hipertónica en presencia de fístula cistobiliar difunde hacia el árbol biliar y produce una colangitis esclerosante química devastadora.",
                ),
                preg(
                    "Durante una evaluación por lumbalgia se descubre incidentalmente en un paciente asintomático de 60 años un quiste hepático de 4.5 cm totalmente calcificado con pared gruesa en cáscara de huevo (estadio OMS CE5) y serología positiva antigua. ¿Cuál es la conducta recomendada por WHO-IWGE?",
                    [
                        "Hepatectomía derecha urgente por riesgo inminente de anafilaxia",
                        "Técnica PAIR con etanol al 95 % en dos sesiones",
                        "Albendazol continuo durante 12 meses",
                        "Estrategia conservadora 'watch and wait' con seguimiento ecográfico periódico sin cirugía ni fármacos",
                    ],
                    3,
                    "Los estadios CE4 y CE5 asintomáticos representan quistes hidatídicos inactivos o degenerados y se manejan de manera segura mediante vigilancia ecográfica sin intervención.",
                ),
            ],
            "caso": {
                "titulo": "Consulta y Guardia R2: lesiones quísticas y abscesos hepáticos",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Evaluas a un varón diabético de 61 años que ingresa con 4 días de fiebre de 39.2 °C, dolor en hipocondrio derecho, leucocitos 21,400/µL y bilirrubina normal. La TC contrastada muestra una colección hepática hipodensa de 6.8 cm con realce en anillo y gas en el segmento VII, sin antecedentes de viaje ni disentería. ¿Cuál es tu diagnóstico presuntivo y primera intervención?",
                        "opciones": [
                            {"t": "Absceso hepático piógeno; obtener hemocultivos, iniciar antibióticos IV de amplio espectro (ej. ceftriaxona + metronidazol o piperacilina-tazobactam) y solicitar drenaje percutáneo guiado con catéter", "ok": True, "ir": "n2", "fb": "Excelente: en un diabético con gas intralesional y fiebre alta el origen piógeno es prioritario y exige drenaje percutáneo temprano junto con antibióticos IV."},
                            {"t": "Quiste hepático simple; dar de alta con analgésicos y sin antibióticos", "ok": False, "ir": "n1", "fb": "Error grave: fiebre alta, realce en anillo y gas intralesional confirman una colección infecciosa aguda."},
                            {"t": "Absceso amebiano no complicado; prescribir metronidazol oral ambulatorio y revisar en 10 días", "ok": False, "ir": "n1", "fb": "Peligroso: el gas intralesional y el perfil diabético sugieren fuertemente absceso piógeno (posible K. pneumoniae o anaerobios) que requiere manejo hospitalario y drenaje."},
                        ],
                    },
                    "n2": {
                        "texto": "El drenaje percutáneo evacua 140 mL de pus espeso y el cultivo aísla Klebsiella pneumoniae multisensible. Al día 2 el paciente refiere disminución súbita de la agudeza visual y dolor en el ojo izquierdo. ¿Qué sospechas y cuál es la conducta inmediata?",
                        "opciones": [
                            {"t": "Conjuntivitis irritativa hospitalaria; indicar lágrimas artificiales y esperar al egreso", "ok": False, "ir": "n2", "fb": "Peligroso: en absceso hepático por K. pneumoniae en diabético, un ojo rojo doloroso con pérdida visual es una emergencia oftalmológica."},
                            {"t": "Endoftalmitis séptica metastásica por Klebsiella pneumoniae hipervirulenta; interconsulta URGENTE a oftalmología manteniendo cobertura IV con penetración ocular", "ok": True, "ir": "n3", "fb": "Acertaste una perla crítica de R2: reconocer precozmente la endoftalmitis metastásica puede salvar la visión del paciente."},
                            {"t": "Retirar el catéter hepático de inmediato porque causó hipertensión ocular", "ok": False, "ir": "n2", "fb": "El catéter está controlando el foco primario y no tiene relación mecánica con el ojo."},
                        ],
                    },
                    "n3": {
                        "texto": "Semanas después, en tu consulta externa HPB, atiendes a otra paciente de 49 años con una lesión quística hepática de 8 cm en el segmento IV con tabiques gruesos que captan contraste y un nódulo mural en RM, sin fiebre ni serología hidatídica positiva. ¿Qué plan quirúrgico propones?",
                        "opciones": [
                            {"t": "Fenestración laparoscópica simple para aliviar síntomas", "ok": False, "ir": "n3", "fb": "Contraindicado: los tabiques realzados y el nódulo mural sugieren cistoadenoma mucinoso, donde la fenestración produce >80 % de recidiva."},
                            {"t": "Aspiración percutánea con etanol al 95 %", "ok": False, "ir": "n3", "fb": "Incorrecto: la escleroterapia no es segura ni curativa en una lesión quística neoplásica premaligna."},
                            {"t": "Resección quirúrgica completa (R0) mediante hepatectomía/resección anatómica por alta sospecha de neoplasia quística mucinosa hepática (MCN-L)", "ok": True, "ir": "fin", "fb": "Decisión oncológicamente segura: garantizas curación definitiva y estadificación patológica completa sin diseminación."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste el control percutáneo del absceso piógeno, la detección de complicaciones metastásicas de Klebsiella y la resección R0 del cistoadenoma mucinoso.",
                    },
                },
            },
            "guias": [
                {"nombre": "EASL — Clinical Practice Guidelines on the Management of Cystic Liver Diseases (EASL, J Hepatol)", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35728731/"},
                {"nombre": "WHO-IWGE — Expert Consensus for the Diagnosis and Treatment of Cystic and Alveolar Echinococcosis in Humans (Brunetti E et al., Acta Trop)", "anio": 2010, "url": "https://pubmed.ncbi.nlm.nih.gov/19931502/"},
                {"nombre": "Surgical Infection Society (SIS) — Revised Guidelines on the Management of Intra-Abdominal Infection (Mazuski JE et al., Surg Infect)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28085573/"},
                {"nombre": "WHO — Echinococcosis: Clinical Management & Epidemiological Guidance", "anio": 2021, "url": "https://www.who.int/news-room/fact-sheets/detail/echinococcosis"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r2-b2-patologia-quirurgica-bazo",
            "numero": 5,
            "anio": "R2",
            "bloque": 2,
            "titulo": "Patología quirúrgica del bazo",
            "subtitulo": "Indicaciones hematológicas de esplenectomía laparoscópica, bazos accesorios, quistes y abscesos esplénicos, técnica operatoria, prevención de OPSI y preservación esplénica",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Indicaciones hematológicas, técnica laparoscópica lateral derecha, búsqueda de bazos accesorios, vacunación OPSI y trombosis esplenoportal",
            "preguntaInicial": "Una mujer de 32 años con trombocitopenia inmune primaria (PTI) crónica de 18 meses refractaria a esteroides y agonistas del receptor de trombopoyetina es referida para esplenectomía laparoscópica con plaquetas de 24,000/µL: ¿cómo la preparas hematológicamente y con vacunas contra encapsulados, qué pasos técnicos protegen la cola pancreática y dónde buscas bazos accesorios?",
            "resumen": {
                "intro": "El bazo cumple funciones inmunológicas y hematológicas irreemplazables como principal filtro fagocítico de bacterias encapsuladas y sitio de depuración de células sanguíneas opsonizadas o deformes. En la práctica moderna de Cirugía General R2, el manejo quirúrgico esplénico abarca tanto la esplenectomía laparoscópica electiva en trastornos hematológicos y lesiones focales como el compromiso activo con la preservación esplénica en trauma estable, la prevención obligatoria de la sepsis fulminante posesplenectomía (OPSI) y el diagnóstico temprano de la trombosis del eje esplenoportal.",
                "secciones": [
                    {
                        "titulo": "Indicaciones hematológicas de esplenectomía laparoscópica y preparación preoperatoria",
                        "rotulos": [
                            "PTI crónica refractaria",
                            "Esferocitosis hereditaria",
                            "AHAI y talasemias",
                            "Hiperesplenismo y preparación",
                        ],
                        "figura": fig_svg(
                            "cx-r2-b2-svg-patologia-bazo",
                            "Indicaciones hematológicas, técnica laparoscópica lateral derecha, prevención vacunal de OPSI y complicaciones.",
                        ),
                        "puntos": [
                            "La trombocitopenia inmune primaria (PTI) constituye la indicación hematológica electiva más frecuente de esplenectomía. Según las guías ASH 2019, suele diferirse al menos 12 meses desde el diagnóstico para permitir remisión espontánea o respuesta a terapias médicas (esteroides, agonistas TPO, rituximab); en casos crónicos refractarios o dependientes de esteroides, la esplenectomía logra respuestas duraderas en 60 a 70 % de los adultos.",
                            "La esferocitosis hereditaria es el trastorno hemolítico congénito con mejor respuesta curativa a la esplenectomía (resolución de la hemólisis y normalización de la hemoglobina en >90 %). Se indica en enfermedad moderada o grave, retrasando la cirugía idealmente después de los 6 años para reducir riesgo de OPSI y evaluando siempre colelitiasis concomitante (presente en 30–50 %) para combinar colecistectomía en el mismo acto quirúrgico.",
                            "Otras indicaciones hematológicas incluyen anemia hemolítica autoinmune (AHAI) por anticuerpos calientes refractaria a corticosteroides y rituximab, talasemia mayor con requerimiento transfusional creciente por hiperesplenismo, y citopenias sintomáticas o esplenomegalia masiva dolorosa en linfomas esplénicos o trastornos mieloproliferativos seleccionados tras evaluación multidisciplinaria con hematología.",
                            "La preparación preoperatoria en PTI busca llevar las plaquetas a un umbral seguro (idealmente >=30,000–50,000/µL) mediante pulso de esteroides o inmunoglobulina intravenosa (IVIG) 3 a 5 días antes; se evita transfundir plaquetas de forma rutinaria antes de controlar la arteria esplénica porque son destruidas de inmediato por los macrófagos esplénicos. Además debe cuantificarse el tamaño esplénico por imagen (>20 cm aumenta conversión o técnica mano-asistida).",
                        ],
                    },
                    {
                        "titulo": "Bazos accesorios, quistes esplénicos y abscesos esplénicos",
                        "rotulos": [
                            "Bazos accesorios (15–30 %)",
                            "Sitios de búsqueda obligada",
                            "Quistes esplénicos",
                            "Absceso esplénico",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-cirrosis-hipertension-portal",
                            "Fisiopatología de esplenomegalia congestiva, hiperesplenismo y circulación venosa del eje esplenoportal.",
                        ),
                        "puntos": [
                            "Los bazos accesorios (esplenúnculos) son restos embrionarios de tejido esplénico funcional presentes en 15 a 30 % de la población general y hasta en 30–40 % de los pacientes con trastornos hematológicos. Pasar por alto un bazo accesorio durante una esplenectomía por PTI o esferocitosis hereditaria permite que este se hipertrofie y provoque recaída hematológica meses o años después, confirmable por gammagrafía con eritrocitos marcados desnaturalizados.",
                            "Antes de manipular el hilio esplénico (cuando el campo aún está exangüe), el cirujano debe realizar una búsqueda metódica de bazos accesorios en orden de frecuencia decreciente: hilio esplénico (~75 %), cola pancreática y ligamento esplenorrenal, ligamento gastroesplénico, ligamento esplenocólico, epiplón mayor y mesenterio. Cualquier nódulo esplénico hallado debe resecarse íntegro y evitar la rotura capsular del bazo principal para no inducir esplenosis peritoneal.",
                            "Los quistes esplénicos se dividen en parasitarios (Echinococcus granulosus, manejados con albendazol y resección sin derrame) y no parasitarios: verdaderos (epiteliales/epidermoides con revestimiento celular) y pseudoquistes postraumáticos (sin epitelio, ~80 % en zonas no endémicas). Los quistes no parasitarios asintomáticos <5 cm se observan; los >=5 cm o sintomáticos se tratan preservando parénquima mediante fenestración laparoscópica amplia o esplenectomía parcial.",
                            "El absceso esplénico es una entidad poco común pero grave (mortalidad >15–20 % si se retrasa), originada por siembra hematógena (endocarditis bacteriana, bacteriemia), infarto esplénico sobreinfectado o inmunosupresión. Los abscesos uniloculares bien definidos en pacientes estables pueden tratarse inicialmente con antibióticos IV de amplio espectro más drenaje percutáneo guiado; los abscesos múltiples, multiloculados, rotos o refractarios requieren esplenectomía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente operada de esplenectomía laparoscópica por PTI hace 14 meses reingresa con recaída grave de trombocitopenia (18,000/µL) y ausencia de cuerpos de Howell-Jolly en el frotis de sangre periférica. ¿Qué sospechas y qué estudio confirma el diagnóstico?",
                            "respuesta": "La ausencia de cuerpos de Howell-Jolly indica presencia de tejido esplénico funcional residual (bazo accesorio hipertrofiado o esplenosis por rotura capsular previa). Se confirma mediante TC contrastada y especialmente gammagrafía con eritrocitos autólogos marcados con Tc-99m dañados por calor.",
                        },
                    },
                    {
                        "titulo": "Técnica de esplenectomía laparoscópica: posición, control hiliar y cola pancreática",
                        "rotulos": [
                            "Posición lateral derecha",
                            "Secuencia de ligamentos",
                            "Control vascular hiliar",
                            "Protección de cola pancreática",
                        ],
                        "puntos": [
                            "El estándar de oro para la esplenectomía electiva (EAES) es el abordaje laparoscópico en decúbito lateral derecho completo (o semilateral a 45–60°) con flexión de la mesa abriendo el espacio entre el reborde costal izquierdo y la cresta ilíaca. Esta posición aprovecha la gravedad para desplazar el estómago, el colon y el epiplón hacia la derecha, exponiendo naturalmente el hilio esplénico y los vasos cortos con cuatro trócares subcostales izquierdos.",
                            "La disección segura inicia liberando el ligamento esplenocólico (bajando el ángulo esplénico del colon), seguida de la división secuencial de los vasos gástricos cortos en el ligamento gastroesplénico con dispositivo de energía bipolar avanzada o ultrasónica —teniendo extremo cuidado de no producir lesiones térmicas en la curvatura mayor gástrica— y la apertura del ligamento esplenorrenal posterior dejando un pequeño anclaje diafragmático superior temporal para suspender el bazo.",
                            "El control vascular del hilio esplénico (arteria y vena esplénicas, generalmente de patrón distribuido o magistral) se efectúa con engrapadora lineal endoscópica de carga vascular (grapas blancas o grises) tras disecar suavemente la cara posterior del pedículo. En esplenomegalias masivas (>20–25 cm), el control temprano de la arteria esplénica en el borde superior del páncreas o la cirugía laparoscópica mano-asistida (HALS) reducen hemorragia y conversión.",
                            "La cola del páncreas llega íntimamente al hilio esplénico (a <1 cm de la cápsula en más del 70 % de los pacientes), por lo que aplicar la engrapadora hiliar demasiado medial o con mala visualización es la causa clásica de fístula pancreática posoperatoria (amilasa en drenaje >3 veces el límite sérico normal). Identificar visualmente el borde distal pancreático antes de disparar la engrapadora y extraer el bazo dentro de bolsa resistente sin derrame previenen fístulas y esplenosis.",
                        ],
                    },
                    {
                        "titulo": "Sepsis fulminante posesplenectomía (OPSI) y esquema de inmunización obligatorio",
                        "rotulos": [
                            "Fisiopatología de OPSI",
                            "Microorganismos encapsulados",
                            "Ventana de 14 días",
                            "Educación y rescate febril",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Preparación quirúrgica segura, control de campo en posición lateral derecha y prevención de contaminación intraoperatoria.",
                        ),
                        "puntos": [
                            "La infección fulminante posesplenectomía (OPSI, Overwhelming Post-Splenectomy Infection) ocurre en aproximadamente 0.1 a 0.5 % por paciente-año con riesgo acumulado de por vida de 1 a 5 %, siendo máxima durante los primeros 2 a 3 años tras la cirugía y en niños pequeños o pacientes con neoplasias hematológicas. Aunque infrecuente, progresa de síntomas gripales inespecíficos a choque séptico, coagulación intravascular diseminada y muerte en menos de 24 a 48 horas, con mortalidad de 50 a 70 %.",
                            "Al perder los macrófagos esplénicos y los linfocitos B de la zona marginal productores de IgM rápida, el paciente asplénico queda vulnerable principalmente frente a bacterias encapsuladas: Streptococcus pneumoniae (responsable del 50–80 % de los casos), Neisseria meningitidis y Haemophilus influenzae tipo b, así como Capnocytophaga canimorsus tras mordeduras de perro y parásitos intraeritrocitarios (Babesia, Plasmodium).",
                            "El calendario vacunal obligatorio (CDC/ACIP) incluye vacuna antineumocócica conjugada de amplio espectro (PCV20 o PCV21; o esquema secuencial PCV15 + PPSV23), meningocócicas MenACWY y MenB, Haemophilus influenzae tipo b (Hib) e influenza anual. En cirugía electiva deben administrarse al menos 14 días ANTES de la esplenectomía para lograr respuesta inmune óptima; en esplenectomía de urgencia por trauma se aplican a partir del día 14 posoperatorio (o antes del egreso si hay alto riesgo de pérdida de seguimiento).",
                            "La educación estructurada del paciente es igual de vital que las vacunas: portar identificación médica de asplenia, acudir de inmediato a urgencias ante cualquier fiebre >=38.0 °C, escalofríos o malestar súbito, y disponer según indicación de una dosis de rescate antibiótico oral (ej. amoxicilina-clavulanato o levofloxacino) si se encuentra lejos de atención hospitalaria, además de profilaxis temprana tras mordeduras animales.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 26 años sufrió esplenectomía de urgencia por trauma esplénico grado V inestable y evolucionó favorablemente en hospitalización; hoy está en el día 4 posoperatorio listo para alta en una comunidad rural remota con probable pérdida de seguimiento. ¿Cuál es la recomendación práctica respecto al momento de vacunación?",
                            "respuesta": "Aunque la respuesta inmunogénica óptima tras esplenectomía urgente se logra administrando las vacunas (neumococo, MenACWY, MenB y Hib) al día 14 posoperatorio, si existe riesgo real de que el paciente no regrese a control ambulatorio las guías CDC/ACIP recomiendan vacunar antes del egreso hospitalario, asegurando protección inmediata y reforzando educación de alarma por fiebre.",
                        },
                    },
                    {
                        "titulo": "Complicaciones posoperatorias: trombosis esplenoportal, trombocitosis y fístula pancreática",
                        "rotulos": [
                            "Trombosis esplenoportal (PVST)",
                            "Factores de riesgo y manejo",
                            "Trombocitosis reactiva",
                            "Fístula pancreática y sangrado",
                        ],
                        "puntos": [
                            "La trombosis del eje venoso esplenoportal (PVST) es una complicación subdiagnosticada que ocurre en 5 a 15 % de los pacientes sintomáticos (y hasta >20–30 % en tamizajes por imagen tras esplenomegalia masiva). Se origina por el flujo lento en el muñón venoso esplénico ciego, lesión endotelial hiliar y estado protrombótico posoperatorio, manifestándose días o semanas después con dolor abdominal inespecífico, fiebre persistente, leucocitosis, náusea o elevación leve de transaminasas.",
                            "Los factores de mayor riesgo para PVST son esplenomegalia masiva (peso esplénico >650–1,000 g), trastornos mieloproliferativos, anemias hemolíticas crónicas y trombofilias. Ante sospecha clínica en las primeras semanas posoperatorias, la TC abdominal contrastada en fase venosa portal o el ultrasonido Doppler confirman el trombo; el tratamiento consiste en anticoagulación terapéutica inmediata (HBPM seguida de anticoagulante oral durante 3 a 6 meses) para favorecer recanalización y evitar hipertensión portal cavernomatosa.",
                            "La trombocitosis reactiva posesplenectomía es frecuente y esperada (pico entre los días 7 y 20, pudiendo superar 600,000–1,000,000/µL) debido a la pérdida del secuestro esplénico fisiológico. En pacientes sin trastorno mieloproliferativo suele ser benigna y autolimitada; la tromboprofilaxis perioperatoria con HBPM es obligatoria y suele considerarse ácido acetilsalicílico a dosis bajas solo si las plaquetas superan 1,000,000/µL o coexisten factores trombóticos adicionales.",
                            "Las dos complicaciones técnico-quirúrgicas inmediatas principales son la hemorragia posoperatoria (por deslizamiento de grapa hiliar o vaso corto no sellado, que exige reintervención laparoscópica o abierta temprana ante inestabilidad) y la fístula pancreática de la cola (1–5 %). Esta última suele ser de bajo gasto (grado A/bioquímica o grado B) y se resuelve con drenaje controlado, nutrición adecuada y análogos de somatostatina solo en casos seleccionados.",
                        ],
                    },
                    {
                        "titulo": "Preservación esplénica, manejo no operatorio en trauma y esplenectomía parcial",
                        "rotulos": [
                            "Manejo no operatorio (MNO)",
                            "Angioembolización esplénica",
                            "Esplenectomía parcial",
                            "Autotrasplante y seguimiento",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Disfunción inmune ante encapsulados y choque séptico fulminante: sustento biológico para priorizar la preservación esplénica.",
                        ),
                        "puntos": [
                            "Debido al riesgo vitalicio de OPSI, la preservación del tejido esplénico es un objetivo prioritario en el trauma abdominal cerrado. Las guías WSES establecen que el manejo no operatorio (MNO) es el estándar de elección en TODOS los pacientes con trauma esplénico (grados AAST I a V) que permanezcan hemodinámicamente estables y sin signos de peritonitis ni otra lesión abdominal que exija laparotomía, logrando tasas de éxito superiores al 80–90 %.",
                            "La angioembolización esplénica (proximal de la arteria esplénica principal para reducir la presión de perfusión manteniendo circulación colateral por vasos cortos, o distal selectiva en sangrados focales) es un pilar fundamental del MNO en lesiones de alto grado (AAST IV–V), extravasación activa de contraste (blush arterial) o pseudoaneurisma esplénico en TC, elevando notablemente el salvamento esplénico sin necesidad de laparotomía.",
                            "En patología benigna focal seleccionada —como quistes epiteliales grandes sintomáticos, hamartomas, hemangiomas o esferocitosis hereditaria en niños pequeños— la esplenectomía parcial laparoscópica aprovecha la irrigación arterial segmentaria del bazo (ligando selectivamente ramas polares para marcar la línea de isquemia) y permite conservar al menos 25 a 30 % del volumen esplénico, suficiente para mantener la función inmunológica protectora contra OPSI.",
                            "En el paciente traumático inestable que no responde a reanimación o que presenta hemorragia masiva en quirófano, la vida siempre prima sobre el órgano: se ejecuta una esplenectomía abierta rápida (movilizando el bazo hacia la línea media desde el ligamento esplenorrenal) evitando maniobras prolongadas de esplenorrafia en choque o coagulopatía, y asegurando siempre el esquema completo de vacunación OPSI tras la recuperación.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen operativo: Patología quirúrgica esplénica y conducta R2",
                    "columnas": ["Escenario clínico", "Indicación / hallazgo clave", "Procedimiento de elección", "Medida crítica asociada"],
                    "filas": [
                        ["PTI crónica refractaria", ">12 meses refractaria a esteroides/TPO-RA (ASH 2019)", "Esplenectomía laparoscópica lateral derecha", "Vacunas >=14 d antes; buscar bazos accesorios (15–30 %)"],
                        ["Esferocitosis hereditaria", "Anemia hemolítica moderada-grave (>6 años ideal)", "Esplenectomía laparoscópica (+ colecistectomía si litos)", "Vacunación completa contra encapsulados"],
                        ["Quiste no parasitario", "Sintomático o >=5 cm (pseudoquiste o epitelial)", "Fenestración laparoscópica o esplenectomía parcial", "Descartar hidatidosis antes de abrir o puncionar"],
                        ["Trauma esplénico estable", "AAST I–V sin peritonitis; blush/pseudoaneurisma", "Manejo no operatorio + angioembolización si blush/alto grado", "Laparotomía inmediata solo si inestabilidad refractaria"],
                        ["Fiebre/dolor posoperatorio", "Días–semanas tras esplenectomía (esplenomegalia)", "TC fase portal / Doppler para descartar PVST", "Anticoagulación terapéutica 3–6 meses si PVST"],
                    ],
                },
                "banderas_rojas": [
                    "Omitir la vacunación contra neumococo, meningococo (MenACWY/MenB) y Haemophilus influenzae b o no educar al paciente asplénico sobre la urgencia inmediata ante fiebre >=38 °C.",
                    "No realizar búsqueda sistemática de bazos accesorios (hilio, cola pancreática, ligamento esplenocólico y epiplón) durante esplenectomía por PTI o esferocitosis.",
                    "Disparar la engrapadora vascular hiliar sin visualizar claramente la cola del páncreas, provocando fístula pancreática iatrogénica.",
                    "Transfundir plaquetas de forma rutinaria antes de controlar la arteria esplénica en una PTI electiva sin sangrado activo.",
                    "Subestimar un dolor abdominal vago con fiebre o leucocitosis 1 a 3 semanas tras esplenectomía sin descartar trombosis del eje esplenoportal (PVST).",
                ],
                "perlas": [
                    "En cirugía electiva las vacunas contra encapsulados se aplican al menos 14 días antes; en cirugía de urgencia se aplican a los 14 días posoperatorios (o al egreso si hay riesgo de pérdida).",
                    "La posición en decúbito lateral derecho usa la gravedad para retraer estómago y colon, convirtiendo la esplenectomía laparoscópica en un procedimiento limpio y ergonómico.",
                    "Hasta en 15–30 % de los pacientes existen bazos accesorios; el hilio esplénico es su ubicación más frecuente (~75 %) y omitirlos explica recaídas en PTI.",
                    "La aparición de cuerpos de Howell-Jolly en el frotis periférico confirma asplenia funcional; su desaparición tardía en PTI sugiere un bazo accesorio hipertrofiado.",
                    "Conservar al menos 25–30 % de parénquima bien irrigado en una esplenectomía parcial preserva la función inmunológica protectora contra OPSI.",
                    "La trombosis venosa esplenoportal es especialmente frecuente tras esplenectomía por esplenomegalia masiva o trastornos mieloproliferativos y responde bien a anticoagulación temprana.",
                ],
            },
            "guion": {
                "entrada": "Cerramos Cirugía Hepatobiliar y Pancreática R2 con un órgano pequeño pero decisivo: la patología quirúrgica del bazo. Dominarás las indicaciones hematológicas, la técnica laparoscópica lateral derecha, la búsqueda de bazos accesorios, la prevención de OPSI y la trombosis esplenoportal.",
                "puentes": [
                    "Primero revisemos cuándo indicar esplenectomía electiva en PTI, esferocitosis hereditaria y anemias hemolíticas, y cómo preparar las plaquetas.",
                    "Pasemos a la búsqueda obligada de bazos accesorios y al manejo moderno de los quistes y abscesos esplénicos.",
                    "Detallaremos la técnica laparoscópica en decúbito lateral derecho, el control vascular hiliar seguro y la protección de la cola pancreática.",
                    "Abordemos ahora la complicación más temida a largo plazo: la sepsis fulminante OPSI y el calendario exacto de vacunas contra encapsulados.",
                    "Vigilemos las complicaciones tempranas y subagudas: trombosis venosa esplenoportal, trombocitosis reactiva y fístula pancreática.",
                    "Finalizaremos integrando los principios de preservación esplénica, angioembolización en trauma estable y esplenectomía parcial.",
                ],
                "cierre": "Cada vez que indiques o ejecutes una esplenectomía recuerda tus cuatro responsabilidades: buscar bazos accesorios, proteger la cola del páncreas, vacunar a tiempo y educar al paciente para toda la vida contra la OPSI.",
            },
            "tarjetas": [
                card("¿Cuánto tiempo suele diferirse la esplenectomía en la trombocitopenia inmune primaria (PTI) según las guías ASH 2019 y qué tasa de respuesta duradera ofrece?", "Suele diferirse al menos 12 meses para permitir remisión espontánea o respuesta médica; logra respuestas duraderas en 60 a 70 % de los adultos refractarios."),
                card("¿Qué patología biliar concomitante debe investigarse sistemáticamente antes de operar una esferocitosis hereditaria?", "Colelitiasis pigmentaria (presente en 30–50 % por hemólisis crónica) mediante ultrasonido, para realizar colecistectomía simultánea si existe."),
                card("¿Por qué se evita transfundir plaquetas de manera rutinaria ANTES de controlar la arteria esplénica en una esplenectomía por PTI?", "Porque los macrófagos esplénicos destruyen de inmediato las plaquetas transfundidas; la preparación se hace con esteroides o IVIG y las plaquetas solo se transfunden tras ligar la arteria si hay sangrado."),
                card("¿Con qué frecuencia existen bazos accesorios y cuáles son sus localizaciones anatómicas más habituales?", "En 15 a 30 % de los pacientes; predominan en el hilio esplénico (~75 %), cola pancreática/ligamento esplenorrenal, ligamento gastroesplénico, ligamento esplenocólico y epiplón mayor."),
                card("¿Qué hallazgo en el frotis de sangre periférica confirma asplenia funcional y qué sugiere su ausencia tras una esplenectomía por PTI?", "Los cuerpos de Howell-Jolly confirman asplenia; su ausencia o desaparición tardía con recaída de trombocitopenia sugiere un bazo accesorio funcional o esplenosis."),
                card("¿Cuál es la posición quirúrgica de elección para la esplenectomía laparoscópica electiva y por qué facilita la disección?", "Decúbito lateral derecho (45–90°): la gravedad desplaza el estómago, colon y epiplón hacia la derecha, exponiendo naturalmente el hilio y los vasos cortos."),
                card("¿Qué estructura anatómica corre mayor riesgo de lesión al disparar la engrapadora vascular sobre el hilio esplénico?", "La cola del páncreas, situada a menos de 1 cm de la cápsula hiliar en >70 % de los pacientes, provocando fístula pancreática posoperatoria."),
                card("¿Cuáles son los tres patógenos encapsulados principales responsables de la sepsis fulminante posesplenectomía (OPSI)?", "Streptococcus pneumoniae (50–80 % de los casos), Neisseria meningitidis y Haemophilus influenzae tipo b."),
                card("¿Cuál es el momento óptimo para administrar las vacunas contra bacterias encapsuladas en esplenectomía electiva frente a urgencia?", "En cirugía electiva al menos 14 días ANTES de operar; en urgencia a los 14 días DESPUÉS (o antes del egreso si existe alto riesgo de pérdida de seguimiento)."),
                card("¿Qué cuadro clínico debe hacer sospechar trombosis venosa esplenoportal (PVST) posesplenectomía y cómo se trata?", "Dolor abdominal vago, fiebre persistente o leucocitosis días a semanas tras operar (especialmente en esplenomegalia masiva); se confirma por TC fase portal/Doppler y se trata con anticoagulación terapéutica 3–6 meses."),
                card("¿Cuál es el manejo de elección en un paciente con trauma esplénico grado IV hemodinámicamente estable con extravasación activa de contraste (blush) en TC y sin peritonitis?", "Manejo no operatorio (MNO) con angioembolización esplénica transcatéter y vigilancia estrecha en unidad monitorizada (guías WSES)."),
                card("¿Qué porcentaje mínimo de parénquima esplénico bien vascularizado se necesita conservar en una esplenectomía parcial para mantener protección inmune contra OPSI?", "Aproximadamente 25 a 30 % del volumen esplénico total con irrigación polar preservada."),
            ],
            "preguntas": [
                preg(
                    "Una mujer de 29 años con PTI crónica de 18 meses refractaria a corticosteroides y eltrombopag es programada para esplenectomía laparoscópica electiva con plaquetas de 22,000/µL sin hemorragia activa. ¿Cuál es la preparación preoperatoria correcta?",
                    [
                        "Administrar vacunas contra encapsulados >=14 días antes y optimizar plaquetas a >=30,000–50,000/µL con pulso de esteroides o IVIG días previos, evitando transfundir plaquetas antes del control arterial",
                        "Transfundir 12 unidades de concentrado plaquetario la noche anterior y vacunar únicamente hasta el sexto mes posoperatorio",
                        "Realizar esplenectomía abierta urgente sin preparación hematológica",
                        "Administrar ácido acetilsalicílico 300 mg/día desde una semana antes para evitar trombosis",
                    ],
                    0,
                    "En PTI electiva se inmuniza >=14 días antes y se elevan plaquetas con IVIG/esteroides; transfundir plaquetas antes de ligar la arteria esplénica es ineficaz por destrucción inmediata.",
                ),
                preg(
                    "Un niño de 9 años con esferocitosis hereditaria sintomática y múltiples requerimientos transfusionales será sometido a esplenectomía laparoscópica. ¿Qué evaluación preoperatoria adicional es indispensable realizar por su alta prevalencia en esta enfermedad?",
                    [
                        "Colonoscopía total diagnóstica",
                        "Ultrasonido de hipocondrio derecho para descartar colelitiasis pigmentaria y realizar colecistectomía en el mismo acto si está presente",
                        "Arteriografía cerebral selectiva",
                        "Biopsia pulmonar quirúrgica",
                    ],
                    1,
                    "La hemólisis crónica en la esferocitosis hereditaria produce cálculos pigmentarios en 30–50 % de los pacientes; detectarlos permite resolver bazo y vesícula en un solo tiempo.",
                ),
                preg(
                    "Durante una esplenectomía laparoscópica por PTI, ¿en qué momento y en qué ubicación anatómica más frecuente debes buscar activamente bazos accesorios?",
                    [
                        "Al finalizar el cierre de piel, revisando exclusivamente la pelvis menor",
                        "Solo si el paciente presenta recaída años después, porque rara vez ocurren (<1 %)",
                        "Antes de manipular el hilio (campo exangüe), inspeccionando prioritariamente el hilio esplénico (~75 %), cola pancreática, ligamento esplenocólico y epiplón mayor",
                        "Únicamente en el retroperitoneo derecho junto al riñón derecho",
                    ],
                    2,
                    "Los bazos accesorios aparecen en 15–30 % de los pacientes, principalmente en el hilio esplénico (~75 %); buscarlos antes del sangrado evita pasarlos por alto y previene recaídas de PTI.",
                ),
                preg(
                    "En el día 3 tras una esplenectomía laparoscópica por esplenomegalia moderada, un drenaje colocado en la celda esplénica muestra líquido seroturbio con concentración de amilasa de 2,400 U/L (amilasa sérica 65 U/L). ¿Cuál es el mecanismo técnico más probable de esta complicación?",
                    [
                        "Perforación de la segunda porción duodenal por el trócar epigástrico",
                        "Fuga del conducto cístico residual",
                        "Trombosis de la arteria mesentérica inferior",
                        "Lesión iatrogénica de la cola del páncreas durante el control y engrapado del hilio esplénico",
                    ],
                    3,
                    "La cola pancreática yace a <1 cm del hilio esplénico en >70 % de los pacientes; una colocación demasiado medial de la engrapadora vascular causa fístula pancreática posoperatoria.",
                ),
                preg(
                    "Un paciente de 34 años sometido a esplenectomía laparoscópica hace 10 meses consulta en urgencias por fiebre súbita de 38.8 °C, escalofríos intensos y malestar general de 4 horas de evolución. ¿Cuál es la conducta inmediata más segura?",
                    [
                        "Evaluación inmediata con hemocultivos y administración empírica urgente de antibióticos intravenosos de amplio espectro contra encapsulados (ej. ceftriaxona IV +/- vancomicina) sin esperar deterioro",
                        "Prescribir paracetamol en casa y revalorar en consulta externa en 72 horas si persiste fiebre",
                        "Esperar resultados de hemocultivos a las 48 horas antes de iniciar cualquier antimicrobiano",
                        "Administrar una nueva dosis de vacuna antineumocócica como tratamiento agudo",
                    ],
                    0,
                    "En un paciente asplénico, la fiebre con escalofríos puede evolucionar a OPSI letal en horas; exige hemocultivos y antibióticos IV inmediatos contra S. pneumoniae y otros encapsulados.",
                ),
                preg(
                    "Dos semanas después de una esplenectomía por esplenomegalia masiva debida a mielofibrosis, un varón de 58 años consulta por dolor epigástrico sordo, náusea, febrícula de 38.0 °C y leucocitosis de 16,500/µL sin signos de peritonitis. ¿Qué complicación debes descartar prioritariamente con TC contrastada en fase portal?",
                    [
                        "Absceso hepático amebiano",
                        "Trombosis venosa esplenoportal (PVST) posesplenectomía",
                        "Hernia diafragmática congénita de Morgagni",
                        "Úlcera gástrica perforada libre",
                    ],
                    1,
                    "La esplenomegalia masiva y los trastornos mieloproliferativos son los mayores factores de riesgo para PVST posesplenectomía, que debuta días o semanas después con dolor vago y fiebre.",
                ),
                preg(
                    "Un paciente de 31 años sufre un choque automovilístico y llega alerta con PA 124/76 mmHg y FC 86 lpm. La TC contrastada muestra laceración esplénica AAST grado IV con extravasación activa de contraste (blush arterial) limitada al parénquima esplénico, sin aire libre ni otra lesión visceral. ¿Cuál es el manejo recomendado por WSES?",
                    [
                        "Laparotomía exploradora inmediata para esplenectomía total por tratarse de grado IV",
                        "Observación domiciliaria con analgésicos orales",
                        "Manejo no operatorio con angioembolización esplénica transcatéter y vigilancia hemodinámica estrecha",
                        "Esplenectomía laparoscópica de urgencia inmediata",
                    ],
                    2,
                    "En trauma esplénico hemodinámicamente estable sin peritonitis, el MNO combinado con angioembolización ante blush arterial o grados IV–V logra >80–90 % de preservación esplénica.",
                ),
                preg(
                    "Una mujer de 27 años presenta dolor en hipocondrio izquierdo por un quiste esplénico epitelial verdadero de 7.5 cm en el polo inferior, con serología negativa para Echinococcus granulosus. ¿Qué estrategia quirúrgica ofrece alivio definitivo minimizando el riesgo vitalicio de OPSI?",
                    [
                        "Esplenectomía abierta total con pancreatectomía distal",
                        "Aspiración percutánea con aguja fina sin seguimiento",
                        "Observación con albendazol por 6 meses",
                        "Cirugía preservadora de bazo: fenestración laparoscópica amplia o esplenectomía parcial laparoscópica conservando >=25–30 % del bazo",
                    ],
                    3,
                    "Ante quistes no parasitarios sintomáticos o >=5 cm, la fenestración amplia o esplenectomía parcial laparoscópica resuelven los síntomas preservando la inmunidad esplénica.",
                ),
            ],
            "caso": {
                "titulo": "Cirugía Electiva R2: esplenectomía laparoscópica en PTI y vigilancia posoperatoria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras en consulta a una mujer de 33 años con PTI crónica de 20 meses refractaria a esteroides, rituximab y eltrombopag, programada para esplenectomía laparoscópica electiva en 3 semanas. Sus plaquetas actuales son de 21,000/µL sin sangrado mucoso y nunca ha recibido vacunas especiales. ¿Qué plan preoperatorio integras hoy?",
                        "opciones": [
                            {"t": "Administrar hoy las vacunas contra neumococo, MenACWY, MenB y Hib (>=14 días antes de la cirugía) y coordinar con hematología IVIG o pulso de esteroides 3–5 días previos para llevar plaquetas a >=30,000–50,000/µL", "ok": True, "ir": "n2", "fb": "Preparación impecable: aseguras respuesta inmune óptima preoperatoria y hemostasia segura sin transfusiones innecesarias."},
                            {"t": "Programar la cirugía para mañana y vacunar dentro de dos meses en su clínica familiar", "ok": False, "ir": "n1", "fb": "Incorrecto: en cirugía electiva la vacunación debe preceder al menos 14 días a la esplenectomía para lograr inmunidad adecuada."},
                            {"t": "Indicar únicamente transfusión profiláctica de 10 concentrados plaquetarios 24 horas antes sin vacunar", "ok": False, "ir": "n1", "fb": "Las plaquetas transfundidas antes de ligar la arteria esplénica en PTI se destruyen rápidamente y omitir vacunas expone a OPSI."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano colocas a la paciente en decúbito lateral derecho e ingresas con cuatro trócares subcostales izquierdos. Antes de iniciar la disección del hilio esplénico, ¿qué paso intraoperatorio crítico previene la recaída hematológica y qué precaución evita la fístula pancreática?",
                        "opciones": [
                            {"t": "Disparar de inmediato la engrapadora vascular en bloque sobre el hilio sin separar la cola pancreática ni explorar el abdomen", "ok": False, "ir": "n2", "fb": "Doblemente peligroso: alto riesgo de lesión de cola pancreática y omisión de bazos accesorios."},
                            {"t": "Realizar búsqueda sistemática de bazos accesorios en campo exangüe (hilio, cola pancreática, ligamento esplenocólico, epiplón) y visualizar nítidamente el borde de la cola pancreática antes de disparar la engrapadora vascular", "ok": True, "ir": "n3", "fb": "Técnica quirúrgica R2 de excelencia: reduces la recaída hematológica y proteges el páncreas distal."},
                            {"t": "Fragmentar el bazo libremente dentro de la cavidad peritoneal antes de colocarlo en la bolsa extractora", "ok": False, "ir": "n2", "fb": "Grave error: derramar pulpa esplénica provoca esplenosis peritoneal y fracaso definitivo del control de la PTI."},
                        ],
                    },
                    "n3": {
                        "texto": "Al día 12 posoperatorio (ya en casa con plaquetas en 310,000/µL) la paciente regresa con dolor epigástrico persistente, náusea y fiebre de 38.1 °C sin peritonitis ni foco respiratorio. Una TC abdominal contrastada en fase venosa portal demuestra un trombo parcialmente oclusivo en la vena esplénica extendiéndose a la confluencia portal (PVST). ¿Cuál es la conducta indicada?",
                        "opciones": [
                            {"t": "Reintervenir de urgencia por laparotomía para trombectomía venosa abierta", "ok": False, "ir": "n3", "fb": "Innecesario y de alta morbilidad cuando no existe isquemia intestinal; el manejo estándar de la PVST es anticoagulación."},
                            {"t": "Observar sin tratamiento porque los trombos posesplenectomía siempre son irrelevantes", "ok": False, "ir": "n3", "fb": "Peligroso: sin anticoagulación puede progresar a trombosis portal completa, isquemia mesentérica o cavernomatosis portal."},
                            {"t": "Iniciar anticoagulación terapéutica inmediata (HBPM seguida de anticoagulante oral 3–6 meses), vigilar signos de alarma abdominal y reforzar la educación vitalicia sobre fiebre y OPSI", "ok": True, "ir": "fin", "fb": "Conducta completa y basada en evidencia: tratas eficazmente la PVST logrando recanalización y consolidando la prevención de OPSI."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 2 completado con excelencia. Dominaste la preparación vacunal y hematológica, la técnica laparoscópica segura del bazo y el manejo oportuno de la trombosis esplenoportal.",
                    },
                },
            },
            "guias": [
                {"nombre": "EAES — Clinical Practice Guidelines on Laparoscopic Splenectomy (Habermalz B et al., Surg Endosc)", "anio": 2008, "url": "https://pubmed.ncbi.nlm.nih.gov/18293036/"},
                {"nombre": "ASH — 2019 Guidelines for Immune Thrombocytopenia (Neunert C et al., Blood Adv)", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31816040/"},
                {"nombre": "WSES — Splenic Trauma: Classification and Guidelines for Adult and Pediatric Patients (Coccolini F et al., World J Emerg Surg)", "anio": 2017, "url": "https://pubmed.ncbi.nlm.nih.gov/28828034/"},
                {"nombre": "CDC / ACIP — Immunization Recommendations for Adults with Asplenia or Functional Asplenia", "anio": 2024, "url": "https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-medical-condition.html"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(2, build_lessons(), anio="R2")
