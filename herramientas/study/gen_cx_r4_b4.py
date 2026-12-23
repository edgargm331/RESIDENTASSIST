"""Generador de Cirugía General R4 Bloque 4: Manejo de Complicaciones Catastróficas y Cirugía de Rescate.
Produce apps/study/galeria/cx-r4-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r4-b4-svg-rescate-fuga-sepsis",
        "Rescate de la fuga mayor y sepsis refractaria",
        "Fallo al rescate · Control de daños · ABThera · EndoVAC · Hartmann vs. drenaje · Antifúngico",
        [
            (
                "FALLO AL RESCATE",
                "Detección precoz de sepsis persistente o terciaria",
                "Taquicardia, lactato ascendente, proteína C reactiva elevada y falla orgánica definen descontrol de foco; la mortalidad hospitalaria depende del rescate.",
            ),
            (
                "CONTROL DE DAÑOS",
                "Resección rápida sin anastomosis y cierre temporal",
                "En choque séptico: extirpar tejido necrótico, dejar cabos cerrados o exteriorizados, cierre temporal al vacío ABThera y segunda mirada a las 24–48 h.",
            ),
            (
                "ENDOVAC Y ESTOMA",
                "Vacío endoluminal frente a derivación o Hartmann",
                "EndoVAC rescata fugas esofágicas, gástricas y rectales bajas con mucosa viable; la isquemia transmural o peritonitis difusa exige estoma o Hartmann.",
            ),
            (
                "CONTROL INTEGRAL",
                "Antimicrobianos amplios, antifúngico y foco",
                "Iniciar antibiótico de amplio espectro en la primera hora, agregar equinocandina en fuga/choque de alto riesgo y erradicar colecciones en 6–12 h.",
            ),
        ],
        nota="Nunca reanastomosar en choque séptico con vasopresores; primero erradicar el foco y estabilizar.",
    )
    write_clinical_svg(
        "cx-r4-b4-svg-lesiones-iatrogenicas",
        "Lesiones iatrogénicas mayores abdominales",
        "Grandes vasos · Vía biliar · Uréter · Vejiga · Duodeno · Regla de pedir ayuda experta",
        [
            (
                "GRANDES VASOS",
                "Compresión directa y control proximal/distal",
                "Ante lesión de aorta, vena cava o ilíacos: compresión inmediata, conversión a laparotomía, llamar a vascular y nunca aplicar pinzas a ciegas.",
            ),
            (
                "VÍA BILIAR",
                "Drenaje externo y referencia a centro HPB",
                "Si se detecta lesión biliar mayor sin experiencia hepatopancreatobiliar: no disecar ni reparar definitivamente; colocar drenaje aspirativo y referir.",
            ),
            (
                "URÉTER Y VEJIGA",
                "Reparación por tercio y cierre vesical en 2 planos",
                "Uréter limpio: anastomosis espatulada o reimplante con psoas hitch/Boari; térmico tardío: nefrostomía. Vejiga intraperitoneal: sutura en dos planos y Foley.",
            ),
            (
                "DUODENO",
                "Kocher completo, cierre primario o exclusión",
                "Revisar cara posterior tras maniobra de Kocher. Lesión simple: cierre transversal bicapa; defecto complejo: exclusión pilórica, drenaje y colega experto.",
            ),
        ],
        nota="Jamás pinzar a ciegas en retroperitoneo ni intentar reconstrucción biliar compleja sin respaldo HPB.",
    )
    write_clinical_svg(
        "cx-r4-b4-svg-hemorragia-coagulopatia",
        "Hemorragia posoperatoria y coagulopatía",
        "Mecánica vs. consumo · Diamante letal · 1:1:1 · TEG/ROTEM · Reexploración · Embolización",
        [
            (
                "DIAMANTE LETAL",
                "Sangrado mecánico frente a coagulopatía sistémica",
                "Distinguir ligadura suelta o erosión arterial de coagulopatía de consumo. Hipotermia, acidosis, coagulopatía e hipocalcemia forman el diamante letal.",
            ),
            (
                "HEMOSTASIA 1:1:1",
                "Reanimación balanceada, calcio y fibrinógeno",
                "Transfundir 1:1:1, ácido tranexámico temprano selectivo, calcio ionizado >=1.0 mmol/L, temperatura >36 °C y fibrinógeno >=1.5–2.0 g/L guiados por TEG/ROTEM.",
            ),
            (
                "REEXPLORACIÓN",
                "Criterios tempranos de regreso a quirófano",
                "Choque refractario, gasto hemático >100–200 mL/h sostenido, caída rápida de hemoglobina pese a transfusión o síndrome compartimental abdominal.",
            ),
            (
                "RESCATE IR Y UCI",
                "Embolización superselectiva y reversión fármacos",
                "Embolizar arteria gastroduodenal, hepática, esplénica o epigástrica en sangrado arterial tardío. En UCI revertir warfarina, anti-Xa, dabigatrán y heparina.",
            ),
        ],
        nota="Corregir el calcio ionizado desde las primeras unidades y no diferir la reexploración en choque activo.",
    )
    write_clinical_svg(
        "cx-r4-b4-svg-abdomen-catastrofico",
        "Abdomen catastrófico y reconstrucción tardía",
        "Björck 3–4 · Falla tipo 2/3 · Rehabilitación intestinal · Fistuloclisis · Ventana >6–12 meses",
        [
            (
                "ABDOMEN CONGELADO",
                "Björck grado 3–4 y falla intestinal tipo 2/3",
                "La fijación visceral progresiva y la fístula enteroatmosférica desencadenan falla intestinal aguda prolongada (tipo 2) o crónica (tipo 3).",
            ),
            (
                "REHABILITACIÓN",
                "Nutrición mixta, quimoclisis y cuidado cutáneo",
                "Aplicar ruta multidisciplinaria: control séptico, soporte nutricional mixto o parenteral domiciliario, reinfusión de quimo y aislamiento estomal sin vacío directo.",
            ),
            (
                "VENTANA SEGURA",
                "Esperar >6–12 meses sin sepsis ni inflamación",
                "Reconstruir solo con abdomen móvil al pellizco, ausencia de infección oculta, estado nutricional recuperado y proteína C reactiva normalizada.",
            ),
            (
                "RECONSTRUCCIÓN",
                "Longitud remanente, anastomosis única y pared",
                "Medir intestino remanente (riesgo de intestino corto), realizar enterólisis completa, anastomosis única segura y cierre sin malla sintética expuesta.",
            ),
        ],
        nota="Operar un abdomen congelado antes de 6–12 meses dispara enterotomías inadvertidas y nuevas fístulas.",
    )
    write_clinical_svg(
        "cx-r4-b4-svg-segunda-victima",
        "Síndrome de la segunda víctima en cirugía",
        "Wu 2000 · Scott 2009 · Tres víctimas · RISE/forYOU · Revelación honesta · Cultura justa",
        [
            (
                "TRES VÍCTIMAS",
                "Paciente, profesional involucrado e institución",
                "Primera víctima: paciente y familia; segunda: personal de salud traumatizado por el evento adverso; tercera: el hospital y su reputación operativa.",
            ),
            (
                "6 ETAPAS (SCOTT)",
                "Caos, intrusión, integridad, inquisición y cierre",
                "Desde caos inicial y reflexiones intrusivas hasta restauración, inquisición, primeros auxilios y desenlace: abandonar, sobrevivir o prosperar.",
            ),
            (
                "PRIMEROS AUXILIOS",
                "Soporte confidencial entre pares: RISE y forYOU",
                "Intervención rápida por colegas capacitados reduce agotamiento, insomnio, abuso de sustancias, despersonalización y riesgo de suicidio médico.",
            ),
            (
                "CULTURA JUSTA",
                "Revelación honesta y análisis causa raíz no punitivo",
                "Comunicar con transparencia a la familia sin culpabilizar, separar error humano de imprudencia temeraria y brindar respaldo jurídico institucional.",
            ),
        ],
        nota="La cultura justa distingue error humano del sistema de la negligencia temeraria y protege la seguridad.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b4-rescate-fuga-sepsis-refractaria",
            "numero": 1,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Rescate de la fuga anastomótica mayor y sepsis abdominal refractaria",
            "subtitulo": "Fallo al rescate, cirugía de control de daños en peritonitis grave, cierre temporal al vacío, EndoVAC, exteriorización o Hartmann y terapia antimicrobiana y antifúngica selectiva",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo de fallo al rescate, sepsis abdominal terciaria, control de daños con ABThera, terapia EndoVAC, criterios de Hartmann vs. drenaje y cobertura antifúngica",
            "preguntaInicial": "Un hombre de 68 años en el quinto día tras hemicolectomía izquierda por cáncer presenta choque séptico con norepinefrina en ascenso, lactato de 5.4 mmol/L y líquido fecaloideo por el drenaje: ¿cómo defines fallo al rescate, qué haces exactamente en la reintervención de control de daños, cuándo eliges EndoVAC frente a Hartmann y qué antimicrobianos y antifúngicos indicas?",
            "resumen": {
                "intro": "La fuga anastomótica mayor con sepsis abdominal refractaria constituye la causa más temida de muerte evitable tras cirugía digestiva compleja. En cuarto año de residencia el énfasis deja de centrarse únicamente en prevenir complicaciones y se desplaza hacia rescatar con rapidez y criterio fisiológico al paciente que ya colapsó. Comprender el fallo al rescate, dominar la laparotomía de control de daños en sepsis grave, seleccionar correctamente terapia endoluminal al vacío frente a exteriorización y erradicar el foco con soporte antimicrobiano dirigido marcan la diferencia entre sobrevivir o morir.",
                "secciones": [
                    {
                        "titulo": "Fallo al rescate y reconocimiento precoz de sepsis abdominal refractaria",
                        "rotulos": [
                            "Definición de fallo al rescate",
                            "Señales clínicas tempranas",
                            "Peritonitis terciaria persistente",
                            "Metas iniciales de reanimación",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b4-svg-rescate-fuga-sepsis",
                            "Algoritmo integrado de fallo al rescate, control de daños en sepsis abdominal grave, EndoVAC, derivación fecal y cobertura antimicrobiana y antifúngica.",
                        ),
                        "puntos": [
                            "El concepto de fallo al rescate, demostrado por Ghaferi, Birkmeyer y Dimick, establece que la mortalidad posoperatoria varía radicalmente entre hospitales no tanto por la tasa de complicaciones mayores sino por la capacidad institucional de detectarlas y controlarlas antes del daño orgánico irreversible. En fugas anastomóticas mayores, cada hora de retraso en controlar el foco eleva exponencialmente la mortalidad hospitalaria.",
                            "Las banderas clínicas precoces aparecen con frecuencia antes de la fiebre franca o la peritonitis difusa: taquicardia sostenida superior a 100 latidos por minuto, fibrilación auricular de nueva aparición, taquipnea, oliguria, confusión aguda, íleo prolongado, requerimiento inesperado de vasopresores y elevación progresiva de proteína C reactiva o lactato entre los días tres y siete posoperatorios.",
                            "La sepsis abdominal persistente o terciaria describe la infección peritoneal que no cede tras más de una intervención adecuada de control de foco y tratamiento antimicrobiano apropiado durante al menos 48 horas. Predominan microorganismos oportunistas multirresistentes, enterococos, bacilos gramnegativos productores de betalactamasas y especies de Candida, asociados a disfunción inmunitaria profunda y falla multiorgánica progresiva.",
                            "Ante sospecha alta en un paciente inestable no debe aguardarse a una tomografía si el riesgo de traslado es excesivo; el equipo inicia reanimación balanceada con cristaloides, vasopresores tempranos, cultivos de sangre y líquido peritoneal, lactato seriado y optimización de vía aérea mientras moviliza el quirófano. En pacientes estables la tomografía con contraste intravenoso, oral o rectal hidrosoluble define colección, gas extraluminal y extensión.",
                        ],
                    },
                    {
                        "titulo": "Cirugía de control de daños en sepsis abdominal grave",
                        "rotulos": [
                            "Indicaciones fisiológicas claras",
                            "Erradicación rápida de foco",
                            "Cierre temporal ABThera/vacío",
                            "Segunda mirada 24–48 h",
                        ],
                        "puntos": [
                            "La cirugía de control de daños en sepsis abdominal está reservada para pacientes fisiológicamente agotados con choque séptico refractario, lactato persistente mayor a 4 mmol/L, acidosis metabólica severa (pH menor a 7.20), hipotermia, coagulopatía clínica, necesidad alta de vasopresores o edema visceral masivo que impida el cierre fascial sin desencadenar hipertensión intraabdominal ni síndrome compartimental.",
                            "La fase inicial dura idealmente menos de 60 a 90 minutos y persigue exclusivamente detener la contaminación continua y el sangrado. Se reseca el segmento isquémico o la anastomosis dehiscente, se engrapan los cabos intestinales a ciegas sin confeccionar nueva anastomosis ni perder tiempo madurando un estoma definitivo, se realiza lavado abundante con solución tibia y se retiran cuerpos extraños y colecciones.",
                            "Posteriormente se instala un cierre temporal del abdomen mediante terapia de presión negativa comercial tipo ABThera (lámina fenestrada visceral que cubre asas hasta las correderas parietocólicas, esponja macroreticulada y presión negativa continua de -100 a -125 mmHg). Este sistema evacua líquido rico en citocinas, mantiene la fascia separada bajo mínima retracción y facilita reexploraciones rápidas evitando adherencias precoces.",
                            "Entre las intervenciones se traslada al paciente a la unidad de cuidados intensivos para restaurar perfusión, temperatura, coagulación, equilibrio ácido-base y estado hidroelectrolítico. La segunda mirada planificada ocurre entre 24 y 48 horas después: si persiste isquemia dudosa o colección, se redesbrida y mantiene abdomen abierto; si la fisiología ya normalizó, se confecciona estoma derivativo o reconstrucción selectiva y se inicia cierre fascial dinámico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una laparotomía urgente por dehiscencia fecaloidea de anastomosis colorrectal, el paciente mantiene presión arterial media de 58 mmHg con dosis altas de norepinefrina, pH de 7.16, temperatura de 34.8 °C y asas severamente edematosas. ¿Por qué no debes confeccionar una nueva anastomosis ni prolongar la cirugía madurando un estoma complejo?",
                            "respuesta": "Porque el agotamiento fisiológico dispara la tasa de necrosis del estoma y nueva dehiscencia letal; lo correcto es resecar la anastomosis fallida, dejar cabos cerrados en discontinuidad, lavar ampliamente, colocar cierre temporal al vacío ABThera y regresar en 24–48 horas tras reanimación en cuidados intensivos.",
                        },
                    },
                    {
                        "titulo": "Terapia de drenaje endoluminal al vacío (EndoVAC)",
                        "rotulos": [
                            "Mecanismo y presión negativa",
                            "Fugas esofágicas y gástricas",
                            "Fugas rectales bajas viables",
                            "Recambios y límites absolutos",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-sepsis-dom-abcdef",
                            "Integración del paquete de atención temprana en sepsis abdominal grave, soporte hemodinámico con vasopresores, control de foco y vigilancia de disfunción orgánica múltiple.",
                        ),
                        "puntos": [
                            "La terapia de drenaje endoluminal al vacío (EndoVAC) adapta una esponja de poliuretano de poro abierto fijada al extremo distal de una sonda nasogástrica o transanal, conectada a succión negativa regulada entre -100 y -125 mmHg. A diferencia de un stent pasivo, evacua de manera continua secreciones sépticas, reduce edema local, incrementa perfusión capilar y estimula tejido de granulación hasta lograr el cierre.",
                            "En fugas esofágicas y de unión esofagogástrica o posgastrectomía en manga, EndoVAC se coloca en posición intracavitaria cuando existe cavidad séptica accesible o intraluminal en defectos pequeños sin seno profundo. Los ensayos y registros multicéntricos reportan tasas de cierre superiores al 80 % cuando la intervención inicia tempranamente, reduciendo la necesidad de reoperaciones torácicas de alta mortalidad.",
                            "En fugas anastomóticas rectales bajas extraperitoneales sin peritonitis difusa, el dispositivo endoesponja colocado por vía transanal colapsa la cavidad presacra contaminada, disminuye la fibrosis pélvica crónica y eleva significativamente la posibilidad de preservar la continuidad intestinal ulterior. Suele combinarse con ileostomía en asa derivativa si el paciente carece de ella y presenta inflamación pélvica relevante.",
                            "El éxito exige recambios endoscópicos programados cada tres a cinco días para evitar que el tejido de granulación atrape la esponja y recortar su tamaño conforme la cavidad se oblitera. Sus contraindicaciones absolutas incluyen necrosis transmural del conducto, isquemia franca de la mucosa, fístula a vasos mayores o cavidad libre con peritonitis difusa y choque séptico no controlado.",
                        ],
                    },
                    {
                        "titulo": "Exteriorización, procedimiento de Hartmann y drenaje dirigido",
                        "rotulos": [
                            "Drenaje percutáneo dirigido",
                            "Resección y Hartmann clásico",
                            "Estoma derivativo y lavado",
                            "Selección por sitio anatómico",
                        ],
                        "puntos": [
                            "El drenaje percutáneo guiado por tomografía o ultrasonido es la primera opción en colecciones bien delimitadas, uniloculares o mayores de 3 a 4 cm en un paciente hemodinámicamente estable sin peritonitis generalizada ni isquemia intestinal. Combinado con antibióticos, ayuno temporal o nutrición enteral distal y vigilancia estricta, resuelve gran proporción de fugas contenidas evitando la morbilidad de una relaparotomía.",
                            "El procedimiento de Hartmann (resección del segmento enfermo o anastomosis fallida, cierre seguro del muñón rectal distal y colostomía terminal proximal) sigue siendo la operación de rescate más confiable en fugas colorrectales izquierdas mayores con peritonitis fecaloidea, tejido edematoso o sepsis severa, ya que elimina por completo el riesgo inmediato de nueva fuga pélvica y acorta el tiempo quirúrgico.",
                            "En fugas pequeñas a moderadas con viabilidad preservada, sin contaminación fecal masiva ni inestabilidad grave, o en reconstrucciones pélvicas muy bajas donde desmontar destruiría el reservorio, puede optarse por refuerzo selectivo, drenaje pélvico amplio y exteriorización proximal mediante ileostomía o colostomía en asa derivativa. Esta decisión exige buen juicio anatómico para no perpetuar el foco.",
                            "Las fugas ileocólicas o de intestino delgado proximal rara vez admiten reparación primaria en peritonitis avanzada; si existe choque o inflamación severa debe exteriorizarse una ileostomía terminal con fístula mucosa adyacente o dos estomas en cañón de escopeta, garantizando fácil manejo y rápida restitución electiva una vez superado el estado catabólico y resuelto el edema peritoneal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente estable de 60 años en el día seis tras resección anterior baja presenta absceso presacro contenido de 5 cm con defecto anastomótico del 20 % y mucosa rosada, sin aire libre ni peritonitis anterior. ¿Cuál estrategia combina control de foco con la mayor probabilidad de conservar el recto?",
                            "respuesta": "Antibióticos de amplio espectro, soporte nutricional, ileostomía en asa derivativa si no cuenta con ella, y drenaje activo de la cavidad mediante esponja endoluminal EndoVAC transanal (o drenaje percutáneo guiado por tomografía si la cavidad no fuera accesible por vía endoscópica).",
                        },
                    },
                    {
                        "titulo": "Antibióticos de amplio espectro y cobertura antifúngica selectiva",
                        "rotulos": [
                            "Esquema empírico primera hora",
                            "Cobertura enterococo y MRSA",
                            "Indicaciones de equinocandina",
                            "Desescalamiento guiado por cultivo",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-sepsis-endotelio",
                            "Disfunción endotelial, glucocálix lesionado, fuga capilar y respuesta inflamatoria sistémica que acompañan a la sepsis abdominal refractaria por fuga anastomótica mayor.",
                        ),
                        "puntos": [
                            "En choque séptico por fuga anastomótica debe administrarse antimicrobiano intravenoso de amplio espectro dentro de la primera hora tras el reconocimiento, ajustando la dosis por peso, función renal y aumento del volumen de distribución. Las pautas recomiendan carbapenémico antipseudomónico (meropenem o imipenem), piperacilina-tazobactam o cefalosporina de cuarta generación asociada a metronidazol según epidemiología local y exposición previa.",
                            "A diferencia de la peritonitis comunitaria leve, la sepsis posoperatoria nosocomial obliga a considerar patógenos multirresistentes, Pseudomonas aeruginosa y especies de Enterococcus. Si existen factores de riesgo de Staphylococcus aureus resistente a meticilina, colonización previa conocida o sepsis refractaria con accesos intravasculares prolongados, se añade vancomicina o linezolid hasta recibir resultados definitivos de cultivos intraoperatorios.",
                            "La cobertura antifúngica empírica con una equinocandina (anidulafungina, caspofungina o micafungina) está indicada de forma selectiva en pacientes críticamente enfermos con fuga anastomótica o perforación digestiva alta recurrente, choque séptico refractario, antibioticoterapia amplia previa, nutrición parenteral prolongada, pancreatitis necrotizante o colonización multifocal por Candida. No se recomienda profilaxis antifúngica indiscriminada en infecciones leves.",
                            "La obtención de líquido peritoneal profundo (no hisopados superficiales) durante drenaje o relaparotomía permite desescalar antibióticos entre 48 y 72 horas según antibiograma y evolución clínica. Una vez alcanzado un control de foco completo y adecuado, la duración típica de la antibioticoterapia antibacteriana es de cuatro a cinco días (hasta siete días en inmunocomprometidos o bacteriemia concomitante), evitando prolongaciones tóxicas.",
                        ],
                    },
                    {
                        "titulo": "Erradicación definitiva del foco, vigilancia en UCI y nutrición de rescate",
                        "rotulos": [
                            "Ventana óptima 6–12 horas",
                            "Detección de focos residuales",
                            "Soporte nutricional temprano",
                            "Prevención de secuelas tardías",
                        ],
                        "puntos": [
                            "Las guías internacionales de control de foco destacan que toda intervención física destinada a evacuar abscesos, resecar tejido desvitalizado o derivar contenido entérico debe ejecutarse lo antes posible, idealmente en menos de seis a doce horas tras el diagnóstico de sepsis asociada a fuga anastomótica; ninguna combinación antibiótica sustituye a un foco drenado o resecado de manera incompleta.",
                            "Si a las 48 a 72 horas de una intervención no disminuye la proteína C reactiva, reaparecen requerimientos vasopresores o persiste acidosis láctica, debe presumirse foco residual, colección interasa oculta, isquemia mesentérica progresiva o nueva fuga. La tomografía de control o la reexploración temprana dirigida son preferibles a escalar ciegamente antibióticos de reserva durante días consecutivos.",
                            "En paralelo al control séptico es esencial preservar la barrera mucosa y frenar el hipercatabolismo: se mantiene soporte nutricional temprano preferentemente enteral (por sonda nasoyeyunal distal al defecto si existe continuidad segura) o parenteral complementario cuando la fuga impide usar el tubo digestivo o produce gasto elevado, vigilando glucemia, fosfato, magnesio y potasio ante riesgo de realimentación.",
                            "El seguimiento estructurado en cuidados intensivos incluye prevención de neumonía asociada a ventilación, profilaxis antitrombótica y de úlcera por estrés, retiro diario de catéteres innecesarios, fisioterapia temprana y evaluación multidisciplinaria con nutrición, infectología y cirugía. Documentar con claridad la anatomía restante prepara una eventual reconstrucción segura meses después, cerrando así el ciclo de rescate.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente en choque séptico por segunda fuga gastroduodenal lleva seis días con meropenem y recibe nutrición parenteral, pero hoy requiere incremento de norepinefrina y hemocultivos muestran levaduras en proceso de tipificación. ¿Qué antifúngico empírico eliges y por qué?",
                            "respuesta": "Una equinocandina intravenosa (anidulafungina, caspofungina o micafungina) como primera línea en paciente críticamente enfermo e inestable, por su actividad fungicida frente a la mayoría de especies de Candida (incluidas no albicans) y excelente perfil de seguridad renal y hepática.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estrategia de rescate según escenario de fuga anastomótica y estabilidad fisiológica",
                    "columnas": ["Escenario clínico", "Estabilidad / Foco", "Conducta de rescate preferida", "Soporte adicional clave"],
                    "filas": [
                        ["Fuga contenida pequeña (<3–4 cm)", "Estable, sin peritonitis difusa", "Manejo conservador o drenaje percutáneo guiado por TC", "Antibióticos dirigidos y nutrición sin oral"],
                        ["Fuga esofágica/gástrica/rectal baja viable", "Estable o moderado, cavidad accesible", "Terapia endoluminal al vacío (EndoVAC) cada 3–5 días", "Derivación si es rectal baja y apoyo nutricional"],
                        ["Fuga colorrectal mayor con peritonitis", "Estable relativo, contaminación fecal", "Resección y procedimiento de Hartmann (o estoma derivativo)", "Lavado, drenaje y cultivo peritoneal profundo"],
                        ["Dehiscencia con choque séptico refractario", "Inestable, lactato >4, acidosis, vasopresores", "Control de daños: resección sin anastomosis + ABThera", "Segunda mirada 24–48 h y equinocandina selectiva"],
                    ],
                },
                "banderas_rojas": [
                    "Atribuir taquicardia persistente o fibrilación auricular de nueva aparición en el día 4–6 a dolor o ansiedad sin descartar fuga anastomótica.",
                    "Intentar confeccionar una anastomosis primaria nueva en peritonitis fecaloidea con choque séptico y requerimiento alto de vasopresores.",
                    "Colocar EndoVAC sobre una mucosa francamente necrótica o una fuga con peritonitis libre generalizada sin control quirúrgico previo.",
                    "Prolongar o escalar antibióticos durante días ante deterioro clínico sin repetir imagen ni revisar la adecuación del control de foco.",
                    "Omitir cobertura antifúngica con equinocandina en fuga digestiva recurrente en choque séptico y exposición previa a antibióticos amplios.",
                ],
                "perlas": [
                    "La mortalidad hospitalaria en cirugía mayor depende más de evitar el fallo al rescate mediante reconocimiento precoz que de la incidencia aislada de complicaciones.",
                    "En sepsis abdominal grave con inestabilidad fisiológica, controlar el foco en menos de 90 minutos y dejar cierre temporal ABThera supera a cualquier reparación definitiva.",
                    "EndoVAC transforma colecciones esofágicas, gástricas y rectales bajas en cavidades granuladas cuando la mucosa conserva viabilidad y el foco libre está controlado.",
                    "El procedimiento de Hartmann sigue siendo el salvavidas más seguro en fugas colorrectales izquierdas mayores con peritonitis fecaloidea o edema mural severo.",
                    "Cultivos peritoneales profundos y desescalamiento a los 4–5 días tras control completo del foco frenan la emergencia de peritonitis terciaria multirresistente.",
                    "Reservar equinocandinas empíricas para fugas recurrentes, choque séptico refractario o alto riesgo de Candida optimiza supervivencia sin fomentar resistencia fúngica.",
                ],
            },
            "guion": {
                "entrada": "Bienvenidos al bloque cuatro de Cirugía General R4: manejo de complicaciones catastróficas y cirugía de rescate. En este primer tema aprenderás a revertir el fallo al rescate ante una fuga anastomótica mayor y sepsis abdominal refractaria, desde el control de daños hasta EndoVAC y terapia antifúngica selectiva.",
                "puentes": [
                    "Comencemos definiendo qué es el fallo al rescate y cómo detectar la sepsis abdominal persistente antes del colapso orgánico.",
                    "Entremos ahora al quirófano para aplicar cirugía de control de daños con cierre temporal ABThera y segunda mirada programada.",
                    "Revisemos cuándo y cómo la terapia de vacío endoluminal EndoVAC rescata fugas esofágicas, gástricas y rectales bajas.",
                    "Comparemos con frialdad el drenaje percutáneo dirigido, la exteriorización en estoma y el clásico procedimiento de Hartmann.",
                    "Ajustemos la cobertura antimicrobiana de amplio espectro y los criterios precisos para agregar una equinocandina empírica.",
                    "Cerremos con la erradicación definitiva del foco en ventana crítica, el monitoreo en cuidados intensivos y el soporte nutricional.",
                ],
                "cierre": "Recuerda la regla de oro del cirujano rescatista: ante fisiología quebrada no improvises suturas héroicas; controla el foco en minutos, estabiliza en cuidados intensivos y elige el rescate anatómico más seguro.",
            },
            "tarjetas": [
                card("¿Qué describe el concepto de «fallo al rescate» en cirugía mayor según Ghaferi y colaboradores?", "La incapacidad institucional para reconocer precozmente y tratar con eficacia una complicación grave antes de que progrese a muerte; explica gran parte de la variación de mortalidad entre hospitales."),
                card("¿Cuál es la definición operativa de sepsis abdominal terciaria o persistente?", "Infección peritoneal que persiste o recurre más de 48 horas después de un control quirúrgico inicial aparentemente adecuado y antibioticoterapia empírica, dominada por flora resistente y Candida."),
                card("¿Qué umbrales fisiológicos justifican aplicar cirugía de control de daños en lugar de una reparación definitiva durante sepsis abdominal grave?", "Choque séptico refractario con vasopresores altos, lactato >4 mmol/L, pH <7.20, hipotermia, coagulopatía activa o edema visceral que impide cerrar sin hipertensión intraabdominal."),
                card("¿Qué elementos componen el cierre temporal al vacío ABThera y en qué plazo se realiza la segunda mirada?", "Lámina fenestrada protectora sobre asas, esponja macroreticulada y succión continua de -100 a -125 mmHg; la segunda mirada planificada se efectúa en 24 a 48 horas tras reanimar al paciente."),
                card("¿Por qué el vacío endoluminal (EndoVAC) supera al stent pasivo en fugas con cavidad séptica perianastomótica?", "Porque aspira continuamente secreciones contaminadas, disminuye edema local, favorece perfusión capilar y estimula granulación activa hasta obliterar la cavidad séptica."),
                card("¿Cada cuántos días debe recambiarse la esponja del sistema EndoVAC y cuál es su principal contraindicación anatómica?", "Debe recambiarse cada 3 a 5 días para evitar adherencia por tejido de granulación; está contraindicado ante necrosis transmural del conducto, fístula vascular mayor o peritonitis difusa libre."),
                card("¿Cuándo es preferible el drenaje percutáneo guiado por tomografía sobre la relaparotomía en una fuga anastomótica?", "En el paciente hemodinámicamente estable sin peritonitis difusa ni isquemia intestinal que presenta una colección bien delimitada y accesible mayor de 3 a 4 cm."),
                card("¿Qué ventaja crítica ofrece el procedimiento de Hartmann en una fuga colorrectal izquierda mayor con peritonitis fecaloidea?", "Elimina de inmediato el segmento comprometido y suprime el riesgo de nueva dehiscencia pélvica con menor tiempo operatorio, priorizando la supervivencia sobre la continuidad inmediata."),
                card("¿Qué conducta reconstructiva resulta más segura ante una fuga ileocólica catastrófica con sepsis severa y choque?", "Resecar el segmento dehiscente y exteriorizar una ileostomía terminal con fístula mucosa adyacente (o estoma en cañón de escopeta), posponiendo la reconexión para una etapa electiva."),
                card("¿En qué perfil de fuga anastomótica está indicada la cobertura antifúngica empírica con equinocandina?", "En choque séptico refractario, fuga digestiva alta o perforación recurrente, exposición previa a antibióticos de amplio espectro, nutrición parenteral prolongada o colonización multifocal por Candida."),
                card("¿Cuál es la ventana temporal objetivo para erradicar o drenar el foco en una sepsis abdominal grave por fuga anastomótica?", "Idealmente dentro de las primeras 6 a 12 horas tras el diagnóstico, junto con administración antimicrobiana de amplio espectro durante la primera hora de reconocimiento."),
                card("¿Cuánto dura habitualmente la antibioticoterapia antibacteriana tras un control quirúrgico completo y adecuado del foco peritoneal?", "Alrededor de 4 a 5 días en pacientes inmunocompetentes (hasta 7 días si existe inmunosupresión o bacteriemia concomitante), desescalando siempre según cultivo peritoneal profundo."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En el día cuatro posoperatorio de una resección anterior de colon, un varón de 66 años desarrolla fibrilación auricular de nueva aparición, taquicardia de 118 lpm, oliguria y proteína C reactiva que sube de 110 a 280 mg/L sin dolor peritoneal difuso aún. ¿Cuál es la interpretación y conducta prioritaria?",
                    [
                        ("Sospechar activamente fuga anastomótica oculta, iniciar estudio rápido con tomografía contrastada hidrosoluble, cultivos y antibióticos empíricos sin esperar peritonitis franca", True, "Exacto: los signos sistémicos y la elevación sostenida de proteína C reactiva preceden al abdomen en tabla; detectar temprano evita el fallo al rescate."),
                        ("Administrar amiodarona oral aislada y vigilar 48 horas por probable deshidratación simple", False, "Tratar solo la arritmia enmascara la sepsis abdominal y dispara la mortalidad por retraso diagnóstico."),
                        ("Retirar catéter urinario y drenaje abdominal para disminuir molestias", False, "Retirar dispositivos de vigilancia impide cuantificar el gasto y detectar contenido entérico o purulento."),
                        ("Indicar dieta blanda hiperproteica para estimular el tránsito intestinal", False, "Alimentar por boca ante sospecha de fuga agrava la contaminación peritoneal y el choque séptico."),
                    ],
                ),
                preg(
                    2,
                    "Durante la relaparotomía por dehiscencia fecaloidea de una anastomosis sigmoidea, el paciente presenta lactato de 6.1 mmol/L, pH de 7.14, temperatura de 34.5 °C y requerimiento alto de norepinefrina. ¿Cuál decisión quirúrgica corresponde a control de daños?",
                    [
                        ("Realizar nueva anastomosis colorrectal manual en dos planos protegida con omentoplastia", False, "Una nueva anastomosis en choque séptico y acidosis severa fracasa de forma casi universal."),
                        ("Resecar el segmento dehiscente, cerrar ambos cabos con grapadora sin reconstruir, lavar abundantemente, colocar cierre temporal al vacío ABThera y reexplorar en 24–48 horas", True, "Correcto: prioriza detener el foco en menos de 90 minutos, evita necrosis del estoma o dehiscencia y permite reanimar en cuidados intensivos."),
                        ("Cerrar únicamente la piel con puntos de contención dejando las asas con la fuga dentro", False, "No controla el foco séptico y condena al paciente a síndrome compartimental y muerte."),
                        ("Practicar lavados laparoscópicos simples sin resecar ni derivar el defecto fecaloideo", False, "El lavado aislado no detiene la salida continua de materia fecal en una dehiscencia mayor."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes pacientes es el candidato idóneo para terapia de drenaje endoluminal al vacío (EndoVAC) en lugar de reoperación resectiva inmediata?",
                    [
                        ("Paciente inestable con necrosis circunferencial negra de los 6 cm proximales del tubo gástrico tras esofagectomía", False, "La necrosis transmural del conducto contraindica EndoVAC y exige resección urgente con esofagostoma cervical."),
                        ("Paciente con peritonitis fecaloidea difusa en cuatro cuadrantes por dehiscencia completa de anastomosis sigmoidea", False, "La peritonitis libre difusa requiere control quirúrgico abdominal inmediato, no solo esponja endoluminal."),
                        ("Paciente estable con dehiscencia esofagogástrica del 25 %, mucosa rosada viable y cavidad mediastinal contenida de 4 cm", True, "Exacto: con conducto viable, foco contenido y estabilidad clínica, EndoVAC drena activamente y logra cierres superiores al 80 %."),
                        ("Paciente con erosión activa de la arteria ilíaca externa hacia una cavidad pélvica posanastomótica", False, "La fístula vascular mayor contraindica la succión endoluminal por riesgo de exanguinación fulminante."),
                    ],
                ),
                preg(
                    4,
                    "Un paciente de 71 años hemodinámicamente estable en el día ocho pos-hemicolectomía derecha tiene absceso pericólico unilocular bien delimitado de 5.5 cm junto a una fuga pequeña, sin gas libre ni signos de peritonitis difusa. ¿Qué conducta inicial es la más apropiada?",
                    [
                        ("Laparotomía exploradora inmediata con resección extensa y abdomen abierto profiláctico", False, "Excesivamente invasivo cuando la colección está bien contenida y el paciente permanece estable."),
                        ("Colocación únicamente de esponja rectal transanal para drenar el cuadrante superior derecho", False, "La vía transanal no alcanza anatómicamente una colección pericólica derecha."),
                        ("Observación ambulatoria con ciprofloxacino oral durante 21 días", False, "Un absceso de 5.5 cm asociado a fuga exige drenaje físico oportuno además de antimicrobianos."),
                        ("Drenaje percutáneo guiado por tomografía, cultivo del aspirado, antibióticos dirigidos y soporte nutricional sin vía oral", True, "Exacto: el drenaje percutáneo con antibióticos controla eficazmente colecciones contenidas evitando la morbilidad de una relaparotomía."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál enunciado diferencia correctamente el concepto de peritonitis terciaria respecto a la peritonitis secundaria inicial?",
                    [
                        ("La peritonitis terciaria ocurre siempre sin perforación previa ni cirugía abdominal reciente", False, "Suele desarrollarse precisamente después de una peritonitis secundaria grave y múltiples intervenciones."),
                        ("La peritonitis terciaria se debe exclusivamente a bacterias anaerobias sensibles a penicilina simple", False, "Predominan patógenos oportunistas multirresistentes, enterococos y especies de Candida."),
                        ("La peritonitis terciaria se trata únicamente con analgésicos y cierre fascial inmediato", False, "Requiere vigilancia exhaustiva de foco residual, soporte orgánico y antimicrobianos dirigidos."),
                        ("La peritonitis terciaria persiste o recurre más de 48 horas tras un control inicial adecuado, asociada a disfunción inmunitaria y flora oportunista multirresistente", True, "Correcto: define el estado refractario de sepsis abdominal persistente con altísima mortalidad."),
                    ],
                ),
                preg(
                    6,
                    "En una mujer de 64 años con choque séptico por segunda fuga gastroduodenal, exposición previa a piperacilina-tazobactam y nutrición parenteral de diez días, ¿qué estrategia antifúngica empírica respaldan las guías?",
                    [
                        ("Agregar una equinocandina intravenosa (anidulafungina, caspofungina o micafungina) de forma temprana", True, "Exacto: el choque séptico con fuga digestiva alta recurrente y antibióticos previos justifica cobertura antifúngica con equinocandina."),
                        ("Administrar fluconazol oral en dosis profiláctica baja aunque la paciente esté inestable", False, "La vía oral es inadecuada en choque séptico y las equinocandinas superan al fluconazol como empirismo en críticos."),
                        ("Omitir antifúngicos hasta recibir dos hemocultivos positivos tras siete días de incubación", False, "Esperar confirmación tardía en paciente séptico de alto riesgo incrementa sustancialmente la mortalidad."),
                        ("Iniciar anfotericina B desoxicolato intratecal combinada con corticosteroides a dosis altas", False, "La vía intratecal y los esteroides altos carecen de indicación en peritonitis candidiásica."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es la frecuencia adecuada para recambiar la esponja de un sistema EndoVAC en una fuga rectal baja o esofágica?",
                    [
                        ("Cada 24 horas durante dos semanas aunque se traumatice la mucosa cada día", False, "Los recambios diarios innecesarios incrementan costos, estrés y riesgo anestésico sin mejorar el cierre."),
                        ("Cada 3 a 5 días bajo visión endoscópica, ajustando el tamaño al colapso progresivo de la cavidad", True, "Correcto: este intervalo equilibra estímulo de granulación con prevención de adherencia firme que impediría retirar la esponja."),
                        ("Dejar la misma esponja durante 30 días continuos sin inspección", False, "La granulación infiltra la esponja en pocos días y genera sangrado o perforación al intentar extraerla."),
                        ("Retirarla definitivamente a las 6 horas de su inserción inicial", False, "Seis horas no bastan para limpiar la cavidad séptica ni estimular cierre tisular."),
                    ],
                ),
                preg(
                    8,
                    "Tras una laparotomía de control de daños con cierre temporal ABThera por fuga colónica mayor y lavado completo en segunda mirada, se confiere un control adecuado del foco en paciente inmunocompetente. ¿Cuánto tiempo suele continuarse el antibiótico antibacteriano guiado por cultivo?",
                    [
                        ("Al menos 28 días continuos de carbapenémico intravenoso de amplio espectro", False, "Prolongar un mes fomenta resistencia antimicrobiana, infección por Clostridioides y toxicidad."),
                        ("Una dosis única preoperatoria aunque haya existido peritonitis fecaloidea difusa", False, "Una sola dosis profiláctica es insuficiente cuando existió contaminación peritoneal establecida."),
                        ("Entre 4 y 5 días desde el control adecuado del foco, desescalando según antibiograma", True, "Exacto: tras un control quirúrgico efectivo, cursos cortos de 4–5 días igualan en eficacia a esquemas prolongados con menor resistencia."),
                        ("Hasta que desaparezca por completo el estoma intestinal", False, "El estoma no constituye indicación para mantener antibióticos sistémicos."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Rescate de fuga anastomótica colorrectal con choque séptico",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Un varón de 67 años en el quinto día tras hemicolectomía izquierda desarrolla hipotensión 82/46 mmHg, taquicardia 128 lpm, lactato 5.2 mmol/L y salida fecaloidea turbia por drenaje abdominal. ¿Cuál es tu prioridad inmediata en la primera hora?",
                        "opciones": [
                            {"t": "Esperar 24 horas con dieta líquida y analgesia antes de decidir imagen", "ok": False, "ir": "n1", "fb": "Error fatal: es la definición clásica de fallo al rescate en choque séptico por fuga mayor."},
                            {"t": "Reanimación inicial con líquidos, vasopresores, hemocultivos, antibiótico amplio espectro + equinocandina selectiva por alto riesgo y activar quirófano urgente sin demorar por estudios innecesarios", "ok": True, "ir": "n2", "fb": "Excelente liderazgo R4: optimizas perfusión y antimicrobianos mientras aseguras control de foco dentro de la ventana crítica."},
                            {"t": "Retirar el drenaje y dar fluconazol oral", "ok": False, "ir": "n1", "fb": "Peligroso: retira la ventana diagnóstica y no controla la sepsis peritoneal."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano encuentras dehiscencia del 60 % de la anastomosis con peritonitis fecaloidea. El anestesiólogo informa pH de 7.15, temperatura de 34.7 °C y norepinefrina alta. ¿Qué operación ejecutas?",
                        "opciones": [
                            {"t": "Control de daños: resecar el segmento dehiscente, dejar cabos cerrados en discontinuidad, lavado tibio, cierre temporal ABThera y traslado a UCI para segunda mirada en 24–48 h", "ok": True, "ir": "n3", "fb": "Decisión de libro: detienes la contaminación en menos de 90 minutos sin exponer al paciente a una anastomosis condenada o un estoma necrótico."},
                            {"t": "Nueva anastomosis colorrectal manual reforzada con parche de epiplón", "ok": False, "ir": "n2", "fb": "Contraindicado en choque séptico, acidosis e hipotermia."},
                            {"t": "Suturar directamente el borde fecaloideo con cierre primario a tensión de la fascia", "ok": False, "ir": "n2", "fb": "Provocaría dehiscencia inmediata y síndrome compartimental abdominal."},
                        ],
                    },
                    "n3": {
                        "texto": "Tras 36 horas de reanimación en UCI, el lactato baja a 1.6 mmol/L, pH 7.36 y ya no requiere vasopresores. En la segunda mirada el abdomen está más limpio pero la pelvis sigue inflamada y edematosa. ¿Cuál es el mejor cierre?",
                        "opciones": [
                            {"t": "Reanastomosar colon con recto inflamado y cerrar sin drenajes", "ok": False, "ir": "n3", "fb": "Riesgo altísimo de segunda fuga pélvica catastrófica."},
                            {"t": "Mantener abdomen abierto indefinidamente sin plan de derivación", "ok": False, "ir": "n3", "fb": "Aumenta el riesgo de abdomen congelado y fístula enteroatmosférica."},
                            {"t": "Realizar procedimiento de Hartmann (colostomía terminal proximal, cierre seguro del muñón distal), drenaje pélvico y cierre fascial progresivo seguro", "ok": True, "ir": "fin", "fb": "Excelente juicio reconstructivo R4: resuelves definitivamente la fuente séptica y garantizas la supervivencia para futura reconexión electiva."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Rescate completado con rigor R4. Integraste detección precoz contra el fallo al rescate, cirugía de control de daños con ABThera, terapia antimicrobiana/antifúngica selectiva y Hartmann seguro en segunda mirada.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES/SIS-E/GAIS — Source Control in Emergency General Surgery", "anio": 2023, "url": "https://doi.org/10.1186/s13017-023-00505-5"},
                {"nombre": "Surviving Sepsis Campaign — International Guidelines for Sepsis and Septic Shock", "anio": 2021, "url": "https://doi.org/10.1007/s00134-021-06506-y"},
                {"nombre": "WSES — Management of Intra-Abdominal Infections Guidelines", "anio": 2017, "url": "https://doi.org/10.1186/s13017-017-0138-7"},
                {"nombre": "WSES — Open Abdomen in Trauma and Non-Trauma Patients Guidelines", "anio": 2018, "url": "https://doi.org/10.1186/s13017-018-0167-4"},
                {"nombre": "Ghaferi, Birkmeyer & Dimick — Hospital Mortality and Failure to Rescue (NEJM)", "anio": 2009, "url": "https://doi.org/10.1056/NEJMsa0903048"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b4-lesiones-iatrogenicas-mayores",
            "numero": 2,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Lesiones iatrogénicas mayores en cirugía abdominal",
            "subtitulo": "Control inmediato de aorta, vena cava e ilíacos, vía biliar con referencia HPB, uréter térmico frente a transección limpia, vejiga y duodeno con respaldo colegiado",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo intraoperatorio de rescate ante lesiones de grandes vasos, vía biliar, uréter, vejiga y duodeno en cirugía electiva o de urgencia",
            "preguntaInicial": "Durante la inserción del primer trocar laparoscópico aparece sangre arterial pulsátil seguida de hipotensión súbita en la paciente: ¿qué secuencia exacta de maniobras realizas en los primeros dos minutos y qué principios aplicas cuando ocurre una lesión mayor de vía biliar, uréter, vejiga o duodeno?",
            "resumen": {
                "intro": "Ningún cirujano que opere casos complejos está exento de enfrentar una lesión iatrogénica mayor; lo que define la seguridad y la maestría en cuarto año no es la falsa invulnerabilidad, sino la respuesta serena, sistemática y humilde durante los primeros minutos críticos. Activar ayuda experta sin orgullo defensivo, controlar la hemorragia sin pinzamientos a ciegas, abstenerse de reparar definitivamente la vía biliar sin respaldo hepatopancreatobiliar y reparar con precisión uréter, vejiga o duodeno salvan vidas y previenen secuelas devastadoras.",
                "secciones": [
                    {
                        "titulo": "Lesión intraoperatoria de grandes vasos: aorta, vena cava e ilíacos",
                        "rotulos": [
                            "Sospecha en entrada laparoscópica",
                            "Compresión y cero pinzas ciegas",
                            "Control proximal y distal",
                            "Ayuda vascular y reparación",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b4-svg-lesiones-iatrogenicas",
                            "Mapa decisorio inmediato para rescate de lesiones iatrogénicas mayores de grandes vasos, vía biliar, uréter, vejiga y duodeno.",
                        ),
                        "puntos": [
                            "Las lesiones vasculares mayores durante entrada laparoscópica con aguja de Veress o trocar primario afectan principalmente la aorta distal, los vasos ilíacos comunes o la vena cava inferior, con incidencia menor al 0.1 % pero altísima letalidad si no se reconocen de inmediato. Ante aspiración de sangre arterial, caída brusca de capnografía o hipotensión súbita, suspender neumoperitoneo y avisar al equipo anestésico.",
                            "Si se sospecha punción por Veress o trocar aún colocado, mantener momentáneamente el dispositivo como guía mientras se prepara laparotomía media amplia para no perder el punto exacto ni convertir un hematoma contenido en exanguinación libre. La maniobra salvadora universal es compresión digital o con torunda firme directa contra el plano vertebral mientras llegan paquetes globulares y se activa protocolo de transfusión masiva.",
                            "Jamás deben colocarse pinzas hemostáticas ni grapas a ciegas en un charco de sangre retroperitoneal: esa reacción de pánico desgarra paredes venosas frágiles (especialmente ilíaca o cava posterior), convierte una perforación puntual en laceración catastrófica y lesiona uréteres o ramas mesentéricas. Una vez controlada la compresión y solicitada cirugía vascular, se obtiene exposición amplia y control proximal y distal con pinzas vasculares atraumáticas.",
                            "Para lesiones de vena cava inferior infrarrenal o vasos ilíacos, la maniobra de Cattell-Braasch (rotación visceral medial derecha) expone con claridad cava, aorta infrarrenal y bifurcación. Los defectos arteriales puntuales o lineales se reparan con polipropileno vascular fino evitando estenosis; los venosos requieren venorrafia lateral o parche si el estrechamiento supera el 50 %, reservando ligadura infrarrenal solo en rescate extremo.",
                        ],
                    },
                    {
                        "titulo": "Lesión mayor de la vía biliar: regla de drenar y referir",
                        "rotulos": [
                            "Reconocimiento sin seguir disecando",
                            "No reparar sin equipo HPB",
                            "Colangiografía y drenaje externo",
                            "Traslado seguro y cronograma",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b1-diseccion-aortica",
                            "Principios hemodinámicos, control proximal y distal y toma de decisiones urgentes frente a lesiones agudas de grandes vasos retroperitoneales.",
                        ),
                        "puntos": [
                            "Cuando durante una colecistectomía laparoscópica o cirugía supramesocólica se observa bilis inesperada, doble luz ductal, clip en estructura tubular central o anatomía anómala, debe detenerse inmediatamente la disección para evitar extender la lesión hacia el hilio hepático o dañar la arteria hepática derecha. Continuar intentando identificar planos con energía térmica agrava dramáticamente la clasificación de Strasberg y la isquemia ductal.",
                            "La recomendación cardinal de las guías internacionales (WSES y consensos hepatopancreatobiliares) es categórica: si el equipo no cuenta con experiencia probada en cirugía hepatopancreatobiliar compleja, NO debe intentarse una hepaticoyeyunostomía en Y de Roux ni sutura primaria a tensión sobre un colédoco fino no dilatado. Las reparaciones realizadas por equipos sin entrenamiento específico multiplican el riesgo de estenosis crónica y cirrosis biliar.",
                            "La conducta inmediata segura consiste en controlar cualquier sangrado sin usar clips profundos en el pedículo, documentar los hallazgos con fotografías o video, realizar colangiografía cautelosa solo si es técnicamente inocua sin agrandar el defecto, colocar uno o dos drenajes aspirativos cerrados junto al lecho hiliar para formar una fístula controlada y transferir tempranamente al paciente a un centro hepatopancreatobiliar de referencia.",
                            "Una reparación definitiva exitosa en manos expertas evalúa previamente la integridad arterial mediante angiotomografía trifásica y el mapa biliar con colangiorresonancia. Si no hay sepsis ni peritonitis biliar severa, los centros especializados pueden reparar precozmente en las primeras 48 a 72 horas; ante contaminación, lesión vascular o diagnóstico tardío, se prefiere drenaje, nutrición y hepaticoyeyunostomía electiva seis a ocho semanas después.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colecistectomía difícil en un hospital general sin cirujano hepatopancreatobiliar disponible, notas una transección completa del colédoco con salida libre de bilis a nivel de la confluencia (Strasberg E2). ¿Cuál es la conducta correcta?",
                            "respuesta": "Detener inmediatamente la disección y la energía térmica, controlar sangrado superficial sin pinzar el pedículo a ciegas, no intentar anastomosis ni sutura definitiva, documentar los hallazgos con imágenes, colocar drenajes aspirativos cerrados subhepáticos y coordinar traslado temprano a un centro hepatopancreatobiliar especializado.",
                        },
                    },
                    {
                        "titulo": "Lesiones iatrogénicas del uréter: energía térmica frente a corte limpio",
                        "rotulos": [
                            "Anatomía de riesgo pélvico",
                            "Mecanismo térmico vs. transección",
                            "Reparación según tercio ureteral",
                            "Reconocimiento tardío y drenaje",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-via-biliar-ictericia",
                            "Evaluación anatómica del árbol biliar, identificación de obstrucción o fuga ductal y criterios de referencia oportuna a un centro hepatopancreatobiliar.",
                        ),
                        "puntos": [
                            "Las lesiones ureterales ocurren con mayor frecuencia en colectomías sigmoides difíciles, resecciones rectales bajas, cirugía ginecológica oncológica y reoperaciones retroperitoneales. Los puntos clásicos de vulnerabilidad son el cruce de los vasos ilíacos comunes, la relación con la arteria uterina o vasos mesentéricos inferiores y la entrada vesical posterior. Reconocerlas en el acto reduce drásticamente la nefrectomía y la sepsis urinaria.",
                            "Distinguir el mecanismo determina el pronóstico y la técnica: una transección limpia con bisturí o tijera conserva irrigación en los bordes si se desbrida mínimamente, mientras que la lesión térmica por electrobisturí o energía ultrasónica produce necrosis transmural tardía que suele manifestarse entre el quinto y decimocuarto día con fuga urinaria o fístula. En lesiones térmicas se debe resecar el segmento desvitalizado hasta sangrado franco.",
                            "En el reconocimiento inmediato con paciente estable, el tercio proximal o medio se repara con ureteroureterostomía espatulada sin tensión con sutura absorbible fina sobre catéter doble J. En el tercio distal (a menos de 4 a 5 cm del trígono vesical), el estándar es la ureteroneocistostomía con fijación al músculo psoas (psoas hitch) para eliminar tensión; defectos distales más largos requieren un colgajo vesical tubulizado de Boari.",
                            "Si la lesión se diagnostica tardíamente con urinoma, fiebre, íleo o hidronefrosis en un paciente con inflamación pélvica severa o sepsis, la reparación inmediata falla con frecuencia. Debe priorizarse drenaje percutáneo del urinoma, descompresión renal con nefrostomía percutánea (o intento endoscópico de colocación de catéter doble J si hay continuidad parcial) y reconstrucción definitiva diferida tras seis a doce semanas sin inflamación.",
                        ],
                    },
                    {
                        "titulo": "Manejo de la lesión vesical intraperitoneal y extraperitoneal",
                        "rotulos": [
                            "Intraperitoneal: cierre bicapa",
                            "Extraperitoneal: sonda Foley",
                            "Excepciones a manejo conservador",
                            "Prueba hídrica y vigilancia",
                        ],
                        "puntos": [
                            "Las perforaciones vesicales iatrogénicas aparecen sobre todo en liberaciones pélvicas, hernioplastias inguinales complejas, cirugía colorrectal o ginecológica con adherencias previas. Ante sospecha intraoperatoria se instila solución salina estéril teñida con azul de metileno o índigo carmín a través de la sonda Foley para localizar con precisión el defecto y descartar compromiso cercano del trígono u orificios ureterales.",
                            "Toda lesión vesical intraperitoneal —sin importar su tamaño— exige reparación quirúrgica formal para evitar uroperitoneo, acidosis metabólica hiperclorémica con reabsorción de urea y peritonitis química. Se cierra en dos planos continuos o interrumpidos con sutura absorbible sintética (nunca no absorbible por riesgo de litiasis vesical), seguido de prueba hermética de llenado, drenaje pélvico selectivo y sonda Foley por siete a catorce días.",
                            "Las lesiones extraperitoneales simples reconocidas de forma aislada suelen manejarse de manera no operatoria mediante descompresión vesical continua con sonda Foley gruesa durante siete a catorce días. Sin embargo, si se detectan abiertas durante la cirugía pélvica o existe lesión rectal concomitante, afectación del cuello vesical, hueso expuesto o colocación de prótesis/material ortopédico vecino, deben cerrarse primariamente en el acto.",
                            "Antes de retirar la sonda urinaria tras una reparación vesical compleja o manejo conservador de lesión extensa se recomienda cistografía retrógrada o cistotomografía para confirmar hermeticidad total y ausencia de extravasación. En todo defecto cercano al trígono resulta obligatorio comprobar bilateralmente el flujo claro de orina desde ambos meatos ureterales antes de completar la sutura para evitar una ligadura inadvertida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una resección anterior baja por cáncer de recto se produce una laceración de 3 cm en la cúpula vesical intraperitoneal lejos del trígono. ¿Cuál es la conducta intraoperatoria correcta?",
                            "respuesta": "Comprobar integridad de ambos orificios ureterales si hubiera duda, cerrar el defecto en dos planos con sutura absorbible sintética (nunca irreabsorbible), verificar hermeticidad con instilación retrógrada, dejar drenaje pélvico selectivo y mantener sonda Foley continua 7 a 14 días previo a cistografía de control.",
                        },
                    },
                    {
                        "titulo": "Lesión iatrogénica del duodeno: maniobra de Kocher y exclusión pilórica",
                        "rotulos": [
                            "Exposición con maniobra de Kocher",
                            "Cierre primario bicapa transversal",
                            "Exclusión pilórica y drenaje",
                            "Preservar ámpula de Vater",
                        ],
                        "puntos": [
                            "El duodeno retroperitoneal es particularmente peligroso durante nefrectomía derecha, hemicolectomía derecha difícil, reoperaciones biliares o disección de grandes vasos, porque una pequeña perforación térmica inadvertida desencadena fístula duodenal de alto gasto con mortalidad elevada por sepsis y digestión enzimática. Toda sospecha exige una maniobra de Kocher amplia y movilización de la flexura hepática para inspeccionar meticulosamente todas sus paredes.",
                            "Las laceraciones limpias y pequeñas que afectan menos del 50 % de la circunferencia sin compromiso de la ámpula de Vater ni desvitalización vascular se reparan primariamente de forma transversal (para evitar estenosis luminal) en dos planos libres de tensión, reforzadas con un parche vascularizado de epiplón mayor y protegidas con drenaje cerrado adyacente y sonda nasogástrica o descompresión controlada.",
                            "En defectos complejos mayores del 50 % de la circunferencia, hematomas extensos, retraso diagnóstico mayor de 24 horas o edema duodenal severo con riesgo alto de dehiscencia, puede añadirse protección funcional mediante exclusión pilórica (cierre temporal del píloro por gastrotomía con sutura absorbible más gastroyeyunoanastomosis) o drenaje en triple tubo con yeyunostomía distal para alimentación segura.",
                            "Es fundamental confirmar que la lesión no destruya el complejo biliopancreático ni la papila de Vater antes de suturar; cuando exista duda debe evaluarse el flujo biliar o solicitar apoyo inmediato de un colega hepatopancreatobiliar. La duodenopancreatectomía de rescate constituye un recurso excepcional reservado para desvascularización masiva o destrucción completa de la cabeza pancreática y ampolla en manos altamente especializadas.",
                        ],
                    },
                    {
                        "titulo": "La regla de oro: pedir ayuda temprana y comunicación transparente",
                        "rotulos": [
                            "Regla de llamar al colega experto",
                            "Documentación objetiva en quirófano",
                            "Prevención en campos hostiles",
                            "Seguridad del equipo y paciente",
                        ],
                        "puntos": [
                            "En toda lesión iatrogénica mayor aplica una regla cultural innegociable: llamar temprano a un colega sénior o subespecialista (cirujano vascular, hepatopancreatobiliar o urólogo) antes de intentar maniobras improvisadas que empeoren el daño. Un segundo par de ojos frescos libre de visión en túnel reduce errores técnicos, frena el estrés fisiológico del cirujano primario y mejora objetivamente el desenlace del paciente.",
                            "Cuando ocurre una complicación intraoperatoria grave es crucial documentar de forma precisa, objetiva y sin adjetivos defensivos lo observado, el mecanismo probable, las estructuras preservadas, el tipo de sutura o drenajes colocados y el plan posoperatorio. Un registro claro facilita la toma de decisiones en el centro receptor y protege éticamente al paciente ante cualquier reintervención ulterior.",
                            "La mejor cirugía de rescate sigue siendo evitar la visión en túnel en campos hostiles: convertir tempranamente de laparoscopía a cirugía abierta ante sangrado incontrolable o anatomía irreconocible, obtener la visión crítica de seguridad de Strasberg antes de cortar estructuras biliares, considerar catéteres ureterales iluminados en pelvis irradiada y preferir acceso abierto de Hasson cuando existen múltiples cicatrices previas.",
                            "Al terminar la intervención el equipo debe verificar estabilidad en cuidados intensivos, informar con absoluta honestidad y empatía a la familia sobre el evento adverso y las medidas de rescate implementadas, y activar la revisión constructiva del caso junto con el soporte emocional para los miembros afectados. La madurez quirúrgica de cuarto año se demuestra tanto con las manos como con el carácter.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una colectomía derecha laparoscópica difícil por tumor adherido al retroperitoneo, provocas una lesión térmica de 1.5 cm en la segunda porción del duodeno junto a la papila con sangrado en capa. ¿Qué dos principios técnicos y humanos priorizas de inmediato?",
                            "respuesta": "Convertir para exposición segura mediante maniobra de Kocher amplia evitando disecciones ciegas, y llamar de inmediato a un colega sénior o hepatopancreatobiliar para evaluar integridad de la ampolla de Vater y decidir entre reparación transversal protegida o exclusión pilórica con drenaje y nutrición distal.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Conducta de rescate inmediata ante las cinco lesiones iatrogénicas mayores",
                    "columnas": ["Estructura lesionada", "Acción salvadora inmediata", "Error crítico que debe evitarse", "Reparación o referencia óptima"],
                    "filas": [
                        ["Aorta / cava / ilíacos", "Compresión directa firme + conversión + ayuda vascular", "Pinzar o grapar a ciegas en retroperitoneo", "Control proximal/distal y sutura o parche vascular"],
                        ["Vía biliar mayor", "Detener disección/calor + drenaje aspirativo cerrado", "Intentar hepaticoyeyunostomía sin pericia HPB", "Transferencia temprana a centro hepatopancreatobiliar"],
                        ["Uréter", "Diferenciar corte limpio vs. térmico; evaluar tercio", "Suturar borde quemado o reparar con sepsis tardía", "Anastomosis/psoas hitch/Boari o nefrostomía tardía"],
                        ["Vejiga", "Prueba con azul de metileno + revisar trígono", "Dejar lesión intraperitoneal sin cierre formal", "Cierre 2 planos absorbibles (IP) o Foley 7–14 d (EP)"],
                        ["Duodeno", "Kocher amplio + descartar lesión ampular", "Cierre longitudinal a tensión o ignorar cara posterior", "Cierre transversal bicapa ± exclusión pilórica y colega"],
                    ],
                },
                "banderas_rojas": [
                    "Aplicar pinzas hemostáticas o clips a ciegas sobre un sangrado retroperitoneal masivo de vena cava o vasos ilíacos.",
                    "Intentar una hepaticoyeyunostomía de rescate sobre un colédoco fino sin entrenamiento ni equipo hepatopancreatobiliar especializado.",
                    "Suturar directamente un uréter lesionado con energía térmica sin resecar el tejido quemado desvitalizado.",
                    "Emplear sutura no absorbible dentro de la vejiga o manejar de forma expectante una rotura vesical intraperitoneal.",
                    "Omitir la maniobra de Kocher para inspeccionar la pared posterior del duodeno cuando existe lesión térmica retroperitoneal derecha.",
                ],
                "perlas": [
                    "En hemorragia de grandes vasos, la compresión directa compra vida y tiempo mientras llegan sangre, control proximal/distal y cirugía vascular.",
                    "Ante una lesión mayor de la vía biliar sin experiencia hepatopancreatobiliar: drenar, documentar y referir supera ampliamente cualquier reparación improvisada.",
                    "El tercio distal del uréter suele requerir reimplante vesical con fijación al psoas (psoas hitch) o colgajo de Boari; las lesiones tardías sépticas inician con nefrostomía.",
                    "Toda perforación vesical intraperitoneal se cierra en dos planos con sutura absorbible; la extraperitoneal aislada simple suele resolverse con sonda Foley continua.",
                    "El duodeno retroperitoneal perdona poco: exige Kocher amplio, cierre transversal sin tensión y exclusión pilórica selectiva cuando el defecto es complejo.",
                    "Llamar a un colega experto no es señal de debilidad, sino la herramienta más potente para romper la visión en túnel y salvar al paciente.",
                ],
            },
            "guion": {
                "entrada": "Una complicación intraoperatoria mayor pone a prueba el temple de cualquier cirujano. En este segundo tema repasaremos el rescate exacto ante lesiones de grandes vasos, vía biliar, uréter, vejiga y duodeno, guiados por la serenidad técnica y la regla de pedir ayuda experta.",
                "puentes": [
                    "Arranquemos con los segundos más críticos en quirófano: el control de una lesión de aorta, vena cava o vasos ilíacos.",
                    "Revisemos por qué en una lesión mayor de la vía biliar debemos resistir el impulso de reparar sin respaldo hepatopancreatobiliar.",
                    "Pasemos al uréter y cómo cambian el tratamiento el mecanismo térmico, el tercio anatómico y el diagnóstico tardío.",
                    "Contrastemos la reparación bicapa de la lesión vesical intraperitoneal con el manejo con sonda en la extraperitoneal.",
                    "Analicemos la exploración con maniobra de Kocher, el cierre transversal y la exclusión pilórica en lesiones duodenales complejas.",
                    "Cerremos con la regla cultural más protectora de la cirugía: llamar temprano a un colega sénior y documentar con transparencia.",
                ],
                "cierre": "Cuando ocurre una lesión mayor, detén el impulso de arreglarlo todo solo: comprime sin pinzar a ciegas, drena la vía biliar antes de dañar el hilio, repara cada órgano según su anatomía y pide ayuda experta a tiempo.",
            },
            "tarjetas": [
                card("¿Cuál es la primera maniobra salvadora universal ante una hemorragia retroperitoneal masiva por lesión de aorta, vena cava o ilíacos?", "Compresión digital o con torunda firme directa contra el plano vertebral, suspensión del neumoperitoneo/conversión amplia, activación de transfusión masiva y llamada urgente a cirugía vascular; jamás pinzar a ciegas."),
                card("¿Por qué está proscrito aplicar pinzas hemostáticas o grapas a ciegas en un sangrado retroperitoneal venoso?", "Porque desgarra las paredes frágiles de la vena cava o ilíacas, agranda exponencialmente la laceración venosa y puede atrapar los uréteres o arterias adyacentes."),
                card("¿Qué maniobra anatómica expone de manera rápida y segura la vena cava inferior infrarrenal, la aorta distal y los vasos ilíacos derechos?", "La maniobra de Cattell-Braasch (rotación visceral medial derecha del colon ascendente y raíz del mesenterio)."),
                card("Según las guías WSES, ¿qué conducta debe seguir un cirujano sin experiencia hepatopancreatobiliar ante una transección mayor del colédoco?", "Detener la disección y la energía térmica, controlar sangrado superficial, no intentar reparación definitiva, documentar con imágenes, colocar drenajes aspirativos cerrados y referir temprano a un centro especializado."),
                card("¿Por qué las lesiones ureterales por energía térmica exigen resección adicional respecto a una transección limpia con tijera?", "Porque la quemadura lateral produce necrosis transmural tardía que sobrepasa el borde macroscópico inicial y deriva en fuga o fístula días después si no se reseca hasta tejido bien perfundido."),
                card("¿Qué técnica reconstructiva se elige para una transección limpia del tercio medio frente al tercio distal del uréter?", "En el tercio medio/proximal: ureteroureterostomía espatulada sobre catéter doble J. En el tercio distal: reimplante vesical (ureteroneocistostomía) con psoas hitch o colgajo de Boari si hay brecha larga."),
                card("¿Cuál es la estrategia inicial más segura ante una lesión ureteral reconocida tardíamente con urinoma y sepsis pélvica?", "Drenaje percutáneo del urinoma, descompresión urinaria mediante nefrostomía percutánea (o stent si es factible) y reparación definitiva diferida a las 6–12 semanas tras ceder la inflamación."),
                card("¿Cómo difiere el manejo de una lesión vesical intraperitoneal frente a una extraperitoneal simple aislada?", "La intraperitoneal requiere siempre cierre quirúrgico en dos planos con sutura absorbible y sonda Foley 7–14 días; la extraperitoneal aislada suele curar con sonda Foley continua 7–14 días sin cirugía."),
                card("¿Qué excepción obliga a reparar quirúrgicamente una perforación vesical extraperitoneal?", "Cuando se detecta abierta durante cirugía pélvica o coexiste con lesión rectal, compromiso del cuello vesical, fragmentos óseos, hueso expuesto o colocación cercana de material protésico."),
                card("¿Por qué está contraindicado usar sutura no absorbible para cerrar la mucosa o espesor total de la vejiga?", "Porque la exposición prolongada de material no absorbible a la orina favorece la precipitación de sales minerales y la formación de cálculos vesicales crónicos."),
                card("¿Qué maniobra resulta indispensable para evaluar toda lesión iatrogénica sospechada de la segunda o tercera porción del duodeno?", "Una maniobra de Kocher amplia y movilización de la flexura hepática para inspeccionar por completo tanto la cara anterior como la posterior y descartar compromiso de la ámpula de Vater."),
                card("¿Cuándo se añade exclusión pilórica con gastroyeyunoanastomosis a la reparación de una lesión duodenal?", "En defectos complejos mayores al 50 % de la circunferencia, retraso diagnóstico >24 horas, tejido severamente edematoso o alto riesgo de dehiscencia con fístula de alto gasto."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Al introducir la aguja de Veress en una mujer delgada de 29 años aparece sangre roja brillante pulsátil y la presión arterial cae súbitamente a 68/38 mmHg. ¿Cuál es la acción inmediata más correcta?",
                    [
                        ("Completar la insuflación de dióxido de carbono a 20 mmHg para taponar la aorta", False, "Insuflar gas dentro de un vaso lacerado provoca embolia gaseosa venosa o arterial mortal."),
                        ("Retirar rápidamente la aguja, colocar cuatro trocares más y explorar con cámara antes de avisar", False, "Perder tiempo laparoscópico y retirar el punto de referencia desencadena exanguinación fulminante."),
                        ("Avisar a anestesia, dejar momentáneamente la referencia, convertir de inmediato a laparotomía media amplia, aplicar compresión directa contra columna y llamar a cirugía vascular con transfusión masiva", True, "Exacto: detener la hemorragia por compresión directa y lograr exposición controlada proximal y distal salva la vida."),
                        ("Colocar clips laparoscópicos a ciegas en el retroperitoneo azulado", False, "Pinzar o clipear a ciegas agrava la lesión vascular y daña cava y uréteres."),
                    ],
                ),
                preg(
                    2,
                    "Durante una colecistectomía laparoscópica difícil seccionas una estructura ductal de 7 mm con salida de bilis proximal en el hilio. El hospital no cuenta con cirujano hepatopancreatobiliar. ¿Qué conducta recomienda la evidencia internacional?",
                    [
                        ("Intentar hepaticoyeyunostomía en Y de Roux sin experiencia previa para resolverla en el mismo acto", False, "Las reparaciones por equipos no especializados presentan tasas altísimas de estenosis crónica y reintervención."),
                        ("Detener toda disección y energía térmica en el hilio, colocar drenajes aspirativos cerrados, documentar hallazgos y transferir tempranamente a un centro hepatopancreatobiliar", True, "Correcto: la estrategia «drenar y referir» evita extender la lesión biliar o arterial y maximiza el éxito de la reconstrucción definitiva."),
                        ("Aplicar clips metálicos en todos los extremos ductales visibles para impedir la salida de bilis", False, "Clipear el colédoco principal causa colestasis, necrosis isquémica y dificulta la reparación ulterior."),
                        ("Ampliar la disección retroduodenal buscando el páncreas para realizar derivación duodenobiliar improvisada", False, "Aumenta el riesgo de lesión vascular y pancreática sin ofrecer reparación duradera."),
                    ],
                ),
                preg(
                    3,
                    "En una colectomía sigmoidea difícil se realiza una transección limpia de 1 cm en el uréter izquierdo a 3 cm de su entrada vesical en una paciente hemodinámicamente estable. ¿Cuál es la reparación urológica de elección?",
                    [
                        ("Ligadura simple del cabo proximal y nefrectomía diferida", False, "Inaceptable en una paciente estable con lesión distal fácilmente reparable."),
                        ("Cierre simple de la piel del abdomen y vigilancia con ultrasonido en tres meses", False, "Conduce a urinoma infectado, sepsis urinaria y pérdida funcional renal."),
                        ("Interposición obligatoria de segmento gástrico vascularizado", False, "Es un procedimiento extraordinario reservado para pérdidas ureterales totales, innecesario a 3 cm del trígono."),
                        ("Ureteroneocistostomía (reimplante vesical) sin tensión asociada a fijación al psoas (psoas hitch) sobre catéter doble J", True, "Exacto: en lesiones del tercio distal (<4–5 cm de la vejiga), el reimplante con psoas hitch preserva mejor irrigación y reduce estenosis."),
                    ],
                ),
                preg(
                    4,
                    "A los diez días de una histerectomía oncológica con energía ultrasónica, una paciente presenta fiebre, dolor lumbar, leucocitosis y colección retroperitoneal de 8 cm con creatinina muy elevada en el aspirado (urinoma). ¿Qué estrategia inicial es preferible?",
                    [
                        ("Nefrostomía percutánea derivativa, drenaje del urinoma, antibióticos y reconstrucción ureteral diferida tras 6 a 12 semanas", True, "Correcto: ante reconocimiento tardío térmico con sepsis e inflamación intensa, la derivación urinaria y reparación diferida previenen fallas."),
                        ("Laparotomía inmediata para anastomosis término-terminal directa en el lecho séptico", False, "Suturar tejido edematoso, quemado e infectado fracasa en la mayoría de los casos."),
                        ("Administrar diurético de asa a dosis altas sin drenar la colección", False, "Aumenta la presión urinaria y agrava la extravasación del urinoma."),
                        ("Colocar esponja de vacío directamente dentro del uréter lesionado", False, "EndoVAC carece de indicación en vía urinaria ureteral."),
                    ],
                ),
                preg(
                    5,
                    "Durante una liberación pélvica abierta se produce una rotura de 2.5 cm en la cara intraperitoneal de la vejiga. ¿Qué sutura y plan posoperatorio son correctos?",
                    [
                        ("Dejar abierta la lesión con antibióticos orales y retirar la sonda Foley en 24 horas", False, "Toda rotura intraperitoneal exige cierre quirúrgico para evitar uroperitoneo y peritonitis química."),
                        ("Cierre en un plano con polipropileno no absorbible y cistoscopía anual", False, "El material no absorbible dentro de la luz vesical predispone a litiasis e infecciones."),
                        ("Cierre hermético en dos planos con sutura absorbible sintética, prueba de llenado, drenaje pélvico y sonda Foley continua 7 a 14 días", True, "Exacto: el cierre bicapa absorbible y la descompresión continua aseguran cicatrización sin litiasis ni fuga."),
                        ("Exteriorizar la vejiga a la piel como cistostomía permanente obligatoria", False, "Una lesión limpia de 2.5 cm en cúpula se repara primariamente sin necesidad de derivación permanente."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál lesión vesical puede tratarse habitualmente solo con sonda Foley continua de 7 a 14 días sin reparación quirúrgica abierta?",
                    [
                        ("Lesión extraperitoneal simple aislada sin daño rectal, óseo ni de cuello vesical", True, "Exacto: la descompresión continua con drenaje vesical adecuado logra curación en la inmensa mayoría de lesiones extraperitoneales no complicadas."),
                        ("Lesión intraperitoneal de 4 cm con extravasación hacia cavidad peritoneal libre", False, "Toda lesión intraperitoneal requiere cierre quirúrgico en dos planos."),
                        ("Lesión extraperitoneal asociada a perforación rectal abierta y fractura pélvica expuesta", False, "Las lesiones concurrentes del recto u óseas obligan a reparación primaria y derivación."),
                        ("Sección completa del cuello vesical con incapacidad para colocar la sonda", False, "La disrupción del cuello vesical requiere reconstrucción quirúrgica para prevenir incontinencia y sepsis."),
                    ],
                ),
                preg(
                    7,
                    "En una hemicolectomía derecha por tumor infiltrante se advierte una laceración limpia de 1.5 cm en la cara anterior de la segunda porción duodenal sin afectación ampular. ¿Qué principio técnico previene la estenosis?",
                    [
                        ("Suturar longitudinalmente a tensión para estrechar el duodeno", False, "El cierre longitudinal estrecha la luz y predispone a obstrucción y dehiscencia."),
                        ("Realizar maniobra de Kocher para descartar lesión posterior y suturar de manera transversal en dos planos sin tensión con parche de epiplón", True, "Correcto: el cierre transversal preserva la luz duodenal y Kocher asegura que no pase inadvertido un defecto posterior."),
                        ("Practicar duodenopancreatectomía cefálica de rutina ante cualquier corte de 1.5 cm", False, "Desproporcionado cuando no hay daño ampular ni desvascularización masiva."),
                        ("Colocar una grapa cutánea sobre la serosa y cerrar la pared sin drenaje", False, "Inseguro: produce fístula duodenal catastrófica no controlada."),
                    ],
                ),
                preg(
                    8,
                    "Ante una lesión iatrogénica compleja cuya reparación excede tu experiencia habitual, ¿cuál es la regla humana y técnica que mejor protege al paciente?",
                    [
                        ("Prolongar la cirugía cinco horas intentando resolverlo solo para evitar incomodar a un colega", False, "El orgullo defensivo y la visión en túnel empeoran el sangrado, la lesión tisular y la mortalidad."),
                        ("Omitir el hallazgo en la nota operatoria hasta ver si aparece fiebre en piso", False, "Falta grave ética y clínica que retrasa el rescate y vulnera la seguridad del paciente."),
                        ("Finalizar sin drenajes ni notificación a la familia ni al equipo de cuidados intensivos", False, "Impide detectar fugas precoces y rompe la obligación de transparencia y continuidad del cuidado."),
                        ("Llamar temprano a un colega sénior o subespecialista, estabilizar sin improvisar reparaciones irreversibles y documentar objetivamente el evento", True, "Exacto: sumar un segundo par de ojos expertos rompe la visión en túnel y maximiza el pronóstico del paciente."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Lesión vascular e incidentes mayores en cirugía abdominal difícil",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Durante una laparoscopía diagnóstica en paciente delgada, al colocar el primer trocar ves sangre oscura abundante en el campo y el anestesiólogo reporta caída rápida de la presión arterial a 70/40 mmHg. ¿Cuál es tu reacción inmediata?",
                        "opciones": [
                            {"t": "Subir el neumoperitoneo a 20 mmHg y seguir metiendo pinzas para coagular", "ok": False, "ir": "n1", "fb": "Aumenta el riesgo de embolia gaseosa y agrava la laceración retroperitoneal."},
                            {"t": "Suspender neumoperitoneo, convertir de inmediato a laparotomía media, comprimir firmemente el retroperitoneo contra la columna, pedir sangre y activar a cirugía vascular sin pinzar a ciegas", "ok": True, "ir": "n2", "fb": "Actuación de jefe de residentes: ganas tiempo vital con compresión directa mientras aseguras control proximal/distal y apoyo vascular."},
                            {"t": "Retirar el trocar y cerrar la piel esperando que ceda solo", "ok": False, "ir": "n1", "fb": "El hematoma retroperitoneal oculto lleva rápidamente a exanguinación mortal."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras reparar con éxito la vena ilíaca común junto al cirujano vascular, en una segunda guardia apoyas una colecistectomía difícil donde el residente seccionó el colédoco principal en el hilio (no hay equipo HPB en el hospital). ¿Qué indicas?",
                        "opciones": [
                            {"t": "Intentar una hepaticoyeyunostomía improvisada para ahorrar el traslado", "ok": False, "ir": "n2", "fb": "Sin pericia HPB se multiplican las estenosis tardías y la morbilidad vitalicia."},
                            {"t": "Detener la disección hiliar, asegurar hemostasia inocua, documentar con imágenes, colocar drenajes aspirativos cerrados y coordinar traslado temprano a centro HPB", "ok": True, "ir": "n3", "fb": "Decisión ejemplar: proteges el hilio hepático y preparas una reconstrucción óptima en manos expertas."},
                            {"t": "Clipear el conducto proximal para que deje de salir bilis", "ok": False, "ir": "n2", "fb": "Genera colestasis severa, necrosis proximal y destruye tejido sano para la futura anastomosis."},
                        ],
                    },
                    "n3": {
                        "texto": "En la misma semana revisas una laparotomía pélvica compleja con laceración vesical intraperitoneal de 3 cm y una perforación térmica puntual sospechada en el duodeno derecho. ¿Cuál plan técnico es correcto?",
                        "opciones": [
                            {"t": "Dejar vejiga con Foley sola y observar el duodeno sin movilizarlo", "ok": False, "ir": "n3", "fb": "Omite el cierre obligatorio de vejiga intraperitoneal y arriesga fístula duodenal letal posterior."},
                            {"t": "Cerrar vejiga en un plano con nylon no absorbible y engrapar el duodeno longitudinalmente", "ok": False, "ir": "n3", "fb": "Induce litiasis vesical y estenosis duodenal a tensión."},
                            {"t": "Cerrar vejiga en dos planos absorbibles con Foley 7–14 días, realizar maniobra de Kocher amplia, reparar el duodeno transversalmente con parche omental/exclusión según gravedad y apoyar con colega sénior", "ok": True, "ir": "fin", "fb": "Integración impecable: dominas la técnica anatómica precisa y sabes cuándo convocar apoyo multidisciplinario."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Tema completado con excelencia R4. Aplicaste compresión sin pinzar a ciegas en grandes vasos, drenaje y referencia HPB en vía biliar, manejo preciso de vía urinaria y duodeno, y la regla de pedir ayuda temprana.",
                    },
                },
            },
            "guias": [
                {"nombre": "WSES — Detection and Management of Bile Duct Injury During Cholecystectomy", "anio": 2021, "url": "https://doi.org/10.1186/s13017-021-00369-w"},
                {"nombre": "WSES — Iatrogenic Urinary Tract Injuries (IUTIs) in Digestive Surgery", "anio": 2023, "url": "https://doi.org/10.1186/s13017-023-00513-8"},
                {"nombre": "WSES-AAST — Duodeno-Pancreatic and Extrahepatic Biliary Tree Trauma Guidelines", "anio": 2019, "url": "https://doi.org/10.1186/s13017-019-0278-6"},
                {"nombre": "ESVS — Clinical Practice Guidelines on the Management of Vascular Trauma", "anio": 2025, "url": "https://doi.org/10.1016/j.ejvs.2024.12.018"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b4-hemorragia-masiva-coagulopatia",
            "numero": 3,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Hemorragia posoperatoria masiva y coagulopatía refractaria",
            "subtitulo": "Sangrado mecánico frente a coagulopatía, diamante letal, reanimación hemostática 1:1:1 guiada por TEG/ROTEM, criterios de reexploración, embolización superselectiva y reversión en UCI",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Esquema del diamante letal, diferenciación de hemorragia quirúrgica vs. coagulopatía, reanimación 1:1:1, criterios de reexploración, embolización superselectiva y reversión de anticoagulantes",
            "preguntaInicial": "A las cuatro horas de una pancreatoduodenectomía el paciente presenta hipotensión, taquicardia, drenaje con 280 mL/h de sangre roja brillante y fibrinógeno en descenso con calcio ionizado de 0.82 mmol/L: ¿cómo distingues sangrado mecánico de coagulopatía, qué paquete hemostático aplicas de inmediato y cómo decides entre reexploración urgente o radiología intervencionista?",
            "resumen": {
                "intro": "La hemorragia posoperatoria masiva combina una emergencia mecánica con una espiral fisiológica devastadora donde el sangrado consume factores, el citrato transfusional reduce el calcio y la hipotermia paraliza las enzimas de la coagulación. Distinguir con frialdad una ligadura suelta o erosión arterial de una coagulopatía médica, ejecutar reanimación hemostática balanceada guiada por pruebas viscoelásticas, reexplorar antes de que sea demasiado tarde e integrar a radiología intervencionista y cuidados intensivos determinan directamente la supervivencia en los eventos hemorrágicos más críticos.",
                "secciones": [
                    {
                        "titulo": "Hemorragia quirúrgica mecánica frente a coagulopatía médica y diamante letal",
                        "rotulos": [
                            "Pistas de sangrado mecánico",
                            "Coagulopatía de consumo/dilución",
                            "Del triángulo al diamante letal",
                            "Sangrado temprano vs. tardío",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b4-svg-hemorragia-coagulopatia",
                            "Algoritmo hemostático integrado: diamante letal, proporción 1:1:1, metas de calcio y fibrinógeno, reexploración temprana, embolización e intensivos.",
                        ),
                        "puntos": [
                            "Diferenciar sangrado quirúrgico mecánico de coagulopatía médica es la primera decisión crucial. El sangrado mecánico suele ser localizado, pulsátil o abundante desde un drenaje específico, de inicio brusco, con inestabilidad desproporcionada y sin hemorragia difusa en sitios de venopunción ni mucosas. En cambio, la coagulopatía produce rezumamiento generalizado en heridas, bordes cutáneos, líneas centrales y mucosa oral.",
                            "Ambos procesos con frecuencia coexisten: una arteria gástrica izquierda o epigástrica mal ligada puede desencadenar choque, transfusiones repetidas, dilución de plaquetas y consumo masivo que terminan generando coagulopatía secundaria. Por ello nunca debe atribuirse todo el sangrado exclusivamente a parámetros de laboratorio alterados si el gasto por drenaje o la expansión abdominal continúan subiendo.",
                            "La clásica tríada letal (hipotermia, acidosis y coagulopatía) evolucionó al concepto de diamante letal al incorporar la hipocalcemia aguda (descrita por Ditzel y colaboradores). El citrato empleado como anticoagulante en los concentrados eritrocitarios y plasmas quela calcio ionizado; por debajo de 0.9 a 1.0 mmol/L caen la contractilidad miocárdica, el tono vascular y la activación de factores vitamina K dependientes.",
                            "La cronología también orienta la causa, como destaca la definición de hemorragia pospancreatectomía (ISGPS): el sangrado temprano en las primeras 24 horas suele obedecer a falla técnica de hemostasia o grapa arterial suelta; el sangrado tardío después del día uno —a menudo precedido por un «sangrado centinela» leve— refleja frecuentemente erosión séptica o pseudoaneurisma por fuga pancreática o biliar adyacente.",
                        ],
                    },
                    {
                        "titulo": "Reanimación hemostática balanceada 1:1:1 y pruebas viscoelásticas",
                        "rotulos": [
                            "Proporción 1:1:1 (PROPPR)",
                            "Calcio ionizado y normotermia",
                            "Ácido tranexámico selectivo",
                            "Fibrinógeno y TEG/ROTEM",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Cascada hemostática, interacción plaqueta-fibrina, consumo de fibrinógeno y mecanismos de coagulopatía refractaria durante hemorragia masiva posoperatoria.",
                        ),
                        "puntos": [
                            "Ante hemorragia masiva activa se abandona la reposición cristalina excesiva —que diluye factores y rompe el coágulo inicial por hipertensión— y se activa protocolo de transfusión masiva con proporción balanceada 1:1:1 (concentrado eritrocitario, plasma fresco congelado y plaquetas), estrategia respaldada por el ensayo PROPPR para lograr hemostasia anatómica más temprana y reducir muerte por exanguinación.",
                            "Las metas fisiológicas deben perseguirse desde el primer paquete: mantener temperatura central superior a 36 °C con calentadores de líquidos y mantas convectivas, corregir la acidosis mejorando perfusión y administrar calcio intravenoso (cloruro de calcio por vía central o gluconato de calcio) de manera precoz para sostener calcio ionizado mayor o igual a 1.0–1.1 mmol/L antes de esperar síntomas de tetania o arritmia.",
                            "El ácido tranexámico intravenoso (1 g en 10 minutos seguido de 1 g en infusión de 8 horas) reduce mortalidad por sangrado cuando se administra de forma selectiva en las primeras tres horas del inicio hemorrágico en trauma o hemorragia mayor sin contraindicaciones trombóticas agudas. No debe indicarse tardíamente ni de forma indiscriminada en pacientes con coagulación intravascular diseminada protrombótica.",
                            "La reposición guiada por tromboelastografía o tromboelastometría rotacional (TEG/ROTEM) permite terapia dirigida de precisión superior a los tiempos convencionales: prolongación de fase de inicio indica déficit de factores (plasma o complejo protrombínico), baja amplitud máxima refleja disfunción o déficit de plaquetas o fibrinógeno, e hiperfibrinólisis exige antifibrinolítico. Mantener fibrinógeno mayor o igual a 1.5 a 2.0 g/L con crioprecipitado o concentrado es prioritario.",
                        ],
                    },
                    {
                        "titulo": "Criterios de reexploración quirúrgica temprana y control hemostático",
                        "rotulos": [
                            "Gasto sostenido >100–200 mL/h",
                            "Choque e inestabilidad refractaria",
                            "Hematoma expansivo y presión",
                            "Empaquetamiento en control daños",
                        ],
                        "puntos": [
                            "Las decisiones que más cuestan vidas ocurren por dudar demasiado en regresar al quirófano. Son criterios claros de reexploración quirúrgica temprana: choque hemorrágico refractario pese a transfusión balanceada, gasto sanguíneo fresco sostenido por drenaje superior a 100–200 mL/h durante dos a cuatro horas consecutivas (o débito agudo mayor a 500–1,000 mL) y caída rápida de hemoglobina pese a reposición continua.",
                            "La ausencia de sangre por el drenaje nunca descarta hemorragia intraabdominal masiva, pues los coágulos obstruyen rápidamente tubos de silicona. Un abdomen tenso y distendido en aumento, oliguria súbita, presiones pico elevadas en el ventilador y presión intraabdominal mayor a 20 mmHg indican hemoperitoneo a tensión y síndrome compartimental abdominal que exige descompresión y evacuación quirúrgica inmediata.",
                            "Al reexplorar, la sistemática comienza evacuando rápidamente coágulos y aplicando empaquetamiento por cuatro cuadrantes para reponer volumen en calma con anestesia. Luego se retiran compresas de forma ordenada desde el área menos sospechosa hasta localizar la fuente arterial o venosa: muñón vascular abierto, línea de grapado, lecho esplénico, hepático o epigástrico tras trocar laparoscópico.",
                            "Cuando tras controlar el foco arterial principal persiste rezumamiento difuso en capa por coagulopatía refractaria y agotamiento fisiológico, resulta superior aplicar empaquetamiento hemostático firme con compresas radioopacas, agentes hemostáticos tópicos (matriz de trombina o celulosa oxidada), cierre temporal al vacío y traslado inmediato a cuidados intensivos, planeando retiro seguro en 24 a 48 horas tras corregir el diamante letal.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tres horas después de una gastrectomía laparoscópica, el drenaje evacua 220 mL/h de sangre roja brillante durante dos horas seguidas, la presión arterial cae a 88/52 mmHg con taquicardia de 126 lpm y la hemoglobina desciende 3.2 g/dL pese a dos concentrados eritrocitarios. ¿Cuál es la decisión prioritaria?",
                            "respuesta": "Regresar de inmediato a quirófano para reexploración quirúrgica temprana con activación simultánea de transfusión balanceada 1:1:1, calcio intravenoso y calentamiento activo, pues los datos confirman hemorragia mecánica activa incompatible con observación en piso.",
                        },
                    },
                    {
                        "titulo": "Radiología intervencionista de rescate: embolización superselectiva",
                        "rotulos": [
                            "Pseudoaneurisma y sangrado tardío",
                            "Arterias diana frecuentes",
                            "Coils, esponja o stent cubierto",
                            "Requisitos de seguridad hemodinámica",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b1-choque-hemodinamica",
                            "Evaluación hemodinámica de la precarga, perfusión tisular, lactato seriado y metas vasopresoras durante choque hemorrágico posoperatorio en cuidados intensivos.",
                        ),
                        "puntos": [
                            "La radiología intervencionista desempeña un papel insustituible en el sangrado arterial posoperatorio localizado, particularmente en hemorragias tardías (después de 24 a 48 horas), campos quirúrgicos hostiles con fuga pancreática o biliar previa y pacientes que responden transitoriamente a la reanimación permitiendo traslado seguro. La angiotomografía multifásica previa localiza extravasación activa o pseudoaneurisma orientando la cateterización.",
                            "Las arterias diana clásicas en cirugía abdominal incluyen la arteria gastroduodenal (típica tras pancreatoduodenectomía o úlcera duodenal sangrante), la arteria hepática común o propia y sus ramas, la arteria esplénica tras cirugía gástrica o pancreática distal, las arterias epigástricas inferiores (frecuentes en hematomas de pared por trocares) y las ramas mesentéricas o glúteas pélvicas.",
                            "La embolización superselectiva utiliza microespirales metálicas (coils), tapones vasculares o esponja de gelatina distal y proximal al sitio afectado («técnica de sándwich») para impedir recanalización colateral. En la arteria hepática común o tronco celíaco proximal, siempre que la anatomía lo permita, un stent recubierto excluye el pseudoaneurisma preservando flujo arterial al hígado y minimizando riesgo de necrosis biliar o hepática.",
                            "Su éxito exige recordar dos límites estrictos: primero, un paciente exanguinado que no responde transitoriamente a reanimación jamás debe demorarse en la sala de angiografía si no cuenta con quirófano híbrido; segundo, tras embolización esplénica o hepática debe vigilarse estrictamente la aparición de abscesos, isquemia vesicular, falla hepática aguda o resangrado centinela que obligue a intervención combinada.",
                        ],
                    },
                    {
                        "titulo": "Manejo coordinado en UCI y reversión de anticoagulantes y antiagregantes",
                        "rotulos": [
                            "Warfarina y antagonistas K",
                            "Reversión específica de DOAC",
                            "Heparinas y antiagregantes",
                            "Metas de euvolemia y reevaluación",
                        ],
                        "puntos": [
                            "En el paciente anticoagulado con hemorragia posoperatoria mayor, el manejo conjunto con cuidados intensivos exige suspender de inmediato el fármaco y ejecutar reversión dirigida según agente. Para antagonistas de vitamina K (warfarina o acenocumarol), la primera elección es concentrado de complejo protrombínico de cuatro factores (4F-PCC) más vitamina K intravenosa lenta (5 a 10 mg), superando en rapidez y volumen al plasma fresco congelado.",
                            "Para anticoagulantes orales directos (DOAC): ante dabigatrán se administra idarucizumab (5 g intravenosos en dos dosis inmediatas); ante inhibidores del factor Xa (apixabán, rivaroxabán o edoxabán) se indica andexanet alfa cuando está disponible o concentrado de complejo protrombínico de cuatro factores (a dosis fijas o ajustadas por peso) como rescate eficaz, apoyando además con carbón activado si la ingesta ocurrió en las últimas dos horas.",
                            "La heparina no fraccionada se revierte rápidamente con sulfato de protamina (1 mg por cada 100 UI de heparina circulante estimada, sin superar 50 mg en infusión lenta para evitar hipotensión), mientras que las heparinas de bajo peso molecular solo se neutralizan parcialmente. En sangrado grave bajo doble antiagregación plaquetaria se suspenden los agentes y se valora transfusión plaquetaria o desmopresina selectiva según riesgo de trombosis de stent coronario.",
                            "Una vez detenida la hemorragia, las metas en cuidados intensivos incluyen evitar sobretransfusión (manteniendo hemoglobina objetivo de 7 a 9 g/dL sin sangrado activo), vigilar lactato, diuresis horaria y presión intraabdominal, suspender oportunamente agentes procoagulantes y reanudar tromboprofilaxis mecánica inmediata —y farmacológica escalonada— en cuanto la estabilidad hemostática quede demostrada durante al menos 24 horas.",
                        ],
                        "ejercicio": {
                            "pregunta": "En el día diez tras una pancreatoduodenectomía con fístula pancreática grado B, el paciente expulsa un sangrado leve rojo por drenaje («sangrado centinela») seguido tres horas después de hipotensión transitoria que remite con un litro balanceado. ¿Qué estudio y terapéutica intervencionista son prioritarios?",
                            "respuesta": "Angiotomografía multifásica urgente para identificar pseudoaneurisma (usualmente de la arteria gastroduodenal o hepática) seguida de angiografía con embolización superselectiva o colocación de stent recubierto en arteria hepática preservando el flujo al hígado, manteniendo el quirófano en alerta por posible fracaso.",
                        },
                    },
                    {
                        "titulo": "Prevención de recaídas, coagulopatía refractaria y comunicación de riesgo",
                        "rotulos": [
                            "Rescate en consumo refractario",
                            "Vigilancia de sangrado centinela",
                            "Estrategia en pared y trocares",
                            "Coordinación banco de sangre",
                        ],
                        "puntos": [
                            "Si la hemorragia persiste pese a proporción 1:1:1, normotermia, calcio normalizado, fibrinógeno superior a 2 g/L y descarte quirúrgico de fuente mecánica, debe investigarse coagulopatía refractaria por sepsis grave, insuficiencia hepática fulminante, hipotermia profunda oculta, acidosis láctica severa o hiperfibrinólisis persistente. El uso empírico de factor VII recombinante activado queda reservado como último recurso desesperado por su alto riesgo tromboembólico arterial.",
                            "En cirugía hepatopancreatobiliar o esofágica nunca debe minimizarse un «sangrado centinela» pequeño en drenajes después del quinto día: representa la grieta previa a la rotura mortal de un pseudoaneurisma corroído por enzimas digestivas. Reconocerlo y llevar al paciente a angiotomografía mientras permanece estable reduce drásticamente la letalidad frente a la reoperación de emergencia en choque exanguinante.",
                            "Los hematomas gigantes de la pared abdominal por lesión de la arteria epigástrica inferior tras trocares laterales son causas evitables de choque hipovolémico. Su identificación oportuna por tomografía permite embolización selectiva rápida si hay inestabilidad controlada o exploración local con ligadura proximal y distal bajo visión directa, recordando siempre inspeccionar los sitios de trocar antes de terminar cualquier laparoscopía.",
                            "La eficacia del rescate hemorrágico depende de la coordinación ensayada con banco de sangre, anestesiología, radiología intervencionista y cuidados intensivos mediante un protocolo de código hemorragia único. Medir tiempos desde activación hasta primera unidad, temperatura central, niveles de calcio y relación real transfundida permite corregir fallas sistémicas en auditorías de morbilidad y mortalidad.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un paciente anticoagulado con warfarina (INR 4.8) desarrolla hemoperitoneo masivo posoperatorio con choque que requiere laparotomía inmediata. ¿Por qué prefieres concentrado de complejo protrombínico de cuatro factores más vitamina K sobre plasma fresco congelado solo?",
                            "respuesta": "Porque el concentrado de complejo protrombínico de cuatro factores normaliza el INR en minutos con un volumen mínimo evitando sobrecarga circulatoria y retraso de descongelación, mientras la vitamina K intravenosa asegura la síntesis sostenida de factores evitando efecto rebote.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Metas de reanimación hemostática y reversión farmacológica en hemorragia masiva",
                    "columnas": ["Parámetro o fármaco", "Meta o intervención de primera línea", "Fundamento fisiológico / advertencia", "Seguimiento prioritario"],
                    "filas": [
                        ["Proporción transfusional", "1:1:1 (GR : plasma : plaquetas)", "Evita dilución y mejora hemostasia (PROPPR)", "Evaluar cada paquete y pasar a TEG/ROTEM"],
                        ["Calcio ionizado / Temperatura", ">=1.0–1.1 mmol/L y >36.0 °C", "Combate quelación por citrato del diamante letal", "Medir gasometría seriada cada 30–60 min"],
                        ["Fibrinógeno / Plaquetas", ">=1.5–2.0 g/L y >=50–100 × 10⁹/L", "Sustrato esencial de coágulo estable", "Crioprecipitado o concentrado de fibrinógeno"],
                        ["Warfarina (INR elevado)", "4F-PCC + vitamina K 5–10 mg IV", "Reversión inmediata con bajo volumen", "Controlar INR post-infusión y vigilar rebote"],
                        ["Dabigatrán / inhibidor Xa", "Idarucizumab / andexanet o 4F-PCC", "Neutralización dirigida sin retrasar foco", "Coordinar UCI y suspender antiagregación aguda"],
                    ],
                },
                "banderas_rojas": [
                    "Perfundir litros de cristaloides fríos en hemorragia activa, agravando dilución, hipotermia y rompimiento del coágulo inicial.",
                    "Olvidar medir y reponer calcio ionizado durante transfusión masiva, perpetuando hipotensión y coagulopatía del diamante letal.",
                    "Descartar hemoperitoneo masivo porque el drenaje está seco sin considerar obstrucción por coágulos ni síndrome compartimental.",
                    "Trasladar a un paciente en choque refractario sin respuesta a una sala de radiología intervencionista sin quirófano híbrido.",
                    "Ignorar un «sangrado centinela» tardío tras pancreatoduodenectomía en presencia de fístula pancreática o biliar.",
                ],
                "perlas": [
                    "El diamante letal suma hipocalcemia a la tríada clásica: sin calcio ionizado >=1.0 mmol/L ni temperatura >36 °C ninguna sutura ni plasma bastarán.",
                    "Un drenaje seco no excluye hemoperitoneo a tensión: evalúa distensión abdominal, oliguria, presiones pico del ventilador y caída de hemoglobina.",
                    "Regresar temprano a quirófano ante gasto >100–200 mL/h sostenido o choque refractario salva muchas más vidas que esperar correcciones de laboratorio.",
                    "En hemorragia arterial tardía con estabilidad relativa o pseudoaneurisma peripancreático, la embolización superselectiva supera a la reexploración en campo hostil.",
                    "TEG o ROTEM permiten sustituir con precisión plasma, plaquetas, fibrinógeno o antifibrinolítico, reduciendo transfusión innecesaria y sobrecarga.",
                    "La reversión moderna de warfarina emplea 4F-PCC más vitamina K IV; en dabigatrán usa idarucizumab y en inhibidores Xa andexanet alfa o 4F-PCC.",
                ],
            },
            "guion": {
                "entrada": "Pocas emergencias disparan la adrenalina de un quirófano como una hemorragia posoperatoria masiva. En este tercer tema integraremos la fisiología del diamante letal, la reanimación balanceada 1:1:1 guiada por TEG o ROTEM, la decisión rápida de reexplorar y el rescate con embolización e intensivos.",
                "puentes": [
                    "Empecemos diferenciando un sangrado mecánico de una coagulopatía médica y por qué hoy hablamos de diamante letal.",
                    "Revisemos la reanimación hemostática balanceada 1:1:1, calcio ionizado, normotermia y fibrinógeno dirigido.",
                    "Fijemos los criterios objetivos para regresar de inmediato a quirófano antes de que se obstruya el drenaje o estalle el compartimento.",
                    "Exploremos cuándo la radiología intervencionista con embolización superselectiva o stent cubierto vence al bisturí.",
                    "Recorramos con precisión la reversión moderna de warfarina, dabigatrán, inhibidores del factor Xa y heparinas en cuidados intensivos.",
                    "Cerremos con el sangrado centinela tardío, los hematomas de trocar y el trabajo coreografiado con el banco de sangre.",
                ],
                "cierre": "Recuerda: controla primero la fuente mecánica, protege temperatura y calcio desde la primera bolsa, usa pruebas viscoelásticas para dar exacto lo que falta y nunca subestimes un sangrado centinela tardío.",
            },
            "tarjetas": [
                card("¿Qué cuatro elementos conforman el «diamante letal» descrito en la hemorragia masiva moderna (Ditzel 2020)?", "Hipotermia, acidosis metabólica, coagulopatía e hipocalcemia aguda inducida tanto por trauma/choque como por quelación de citrato transfusional."),
                card("¿Cuál es la causa más común de hipocalcemia aguda durante la reanimación con transfusión masiva?", "El citrato usado como anticoagulante en eritrocitos y plasma quela rápidamente el calcio ionizado, reduciendo contractilidad cardíaca, tono vascular y cascada de coagulación."),
                card("¿Qué proporción transfusional evalúa y respalda el ensayo PROPPR en hemorragia masiva activa?", "Proporción balanceada 1:1:1 de concentrado eritrocitario, plasma fresco congelado y plaquetas para lograr hemostasia anatómica más temprana y reducir muerte por exanguinación."),
                card("¿Qué meta mínima de fibrinógeno y temperatura central debe perseguirse durante coagulopatía por hemorragia masiva?", "Fibrinógeno >=1.5 a 2.0 g/L (con crioprecipitado o concentrado) y temperatura central >36.0 °C, junto con calcio ionizado >=1.0–1.1 mmol/L."),
                card("¿En qué ventana temporal máxima aporta mayor beneficio el ácido tranexámico en hemorragia mayor aguda?", "Dentro de las primeras 3 horas del inicio del sangrado (1 g IV en 10 min seguido de 1 g en 8 h), seleccionando pacientes sin evento trombótico agudo prohibitivo."),
                card("¿Qué ventaja clínica ofrecen TEG y ROTEM sobre el tiempo de protrombina y TTP aislados durante sangrado crítico?", "Evalúan viscoelásticamente toda la formación y estabilidad del coágulo en minutos, guiando con precisión si falta factor, plaqueta, fibrinógeno o antifibrinolítico."),
                card("¿Qué hallazgos obligan a reexploración quirúrgica temprana tras cirugía abdominal mayor?", "Choque hemorrágico refractario, gasto hemático sostenido >100–200 mL/h por drenaje, caída rápida de hemoglobina pese a transfusión o signos de síndrome compartimental abdominal."),
                card("¿Por qué un drenaje abdominal seco o con mínimo débito no excluye un hemoperitoneo posoperatorio grave?", "Porque los coágulos sanguíneos obstruyen fácilmente la luz de drenajes siliconados; debe vigilarse distensión tensa, oliguria, presiones ventilatorias y caída de hemoglobina."),
                card("¿Qué significa un «sangrado centinela» tardío tras pancreatoduodenectomía según la definición ISGPS?", "Una hemorragia leve inicial por drenaje o sonda días después de cirugía que suele preceder a la rotura catastrófica de un pseudoaneurisma erosionado por fuga pancreática o biliar."),
                card("¿Qué arteria se afecta con mayor frecuencia en pseudoaneurismas tras pancreatoduodenectomía y cómo se rescata?", "La arteria gastroduodenal (y hepática); en pacientes estables o respondedores transitorios se prefiere embolización superselectiva o stent recubierto hepático por radiología intervencionista."),
                card("¿Cuál es la reversión de primera línea para hemorragia mayor asociada a warfarina frente a dabigatrán?", "Warfarina: concentrado de complejo protrombínico de cuatro factores (4F-PCC) más vitamina K IV; dabigatrán: anticuerpo monoclonal específico idarucizumab (5 g IV)."),
                card("¿Cómo se revierte una hemorragia grave asociada a inhibidores orales del factor Xa o a heparina no fraccionada?", "Inhibidores Xa (apixabán/rivaroxabán): andexanet alfa o 4F-PCC; heparina no fraccionada: sulfato de protamina (1 mg por cada 100 UI circulantes estimadas, máximo 50 mg lentos)."),
            ],
            "preguntas": [
                preg(
                    1,
                    "¿Cuál conjunto de datos clínicos sugiere con mayor fuerza coagulopatía médica sistémica en vez de un vaso arterial aislado mal ligado?",
                    [
                        ("Rezumamiento difuso simultáneo en heridas, todos los sitios de venopunción, bordes cutáneos y mucosas orales con fibrinógeno bajo", True, "Exacto: el sangrado microvascular en múltiples sitios ajenos al foco quirúrgico apunta a coagulopatía de consumo o dilución."),
                        ("Salida súbita de 350 mL/h de sangre roja pulsátil por un solo drenaje con incisión seca", False, "Ese patrón local y rápido es característico de sangrado mecánico arterial."),
                        ("Hematoma expansivo pulsátil único en el sitio del trocar epigástrico lateral", False, "Suele deberse a lesión mecánica de la arteria epigástrica inferior."),
                        ("Caída brusca de presión arterial a la hora de cerrar sin sangrado externo ni en líneas", False, "Sugiere hemoperitoneo interno mecánico (o embolia/choque cardiogénico), no rezumamiento coagulopático."),
                    ],
                ),
                preg(
                    2,
                    "Durante la transfusión de seis unidades de eritrocitos y plasma en una hemorragia masiva, la gasometría reporta pH 7.22, temperatura 35.1 °C y calcio ionizado 0.78 mmol/L. ¿Qué acción fisiológica faltante es prioritaria?",
                    [
                        ("Administrar cuatro litros adicionales de solución salina fría", False, "Diluye factores, induce acidosis hiperclorémica y profundiza la hipotermia."),
                        ("Aumentar bicarbonato sin calentar ni reponer calcio", False, "El bicarbonato no sustituye la perfusión ni corrige la quelación por citrato."),
                        ("Administrar calcio intravenoso para elevar calcio ionizado >=1.0 mmol/L y activar calentamiento agresivo para superar 36 °C", True, "Correcto: rompe directamente el diamante letal restaurando contractilidad miocárdica y actividad enzimática hemostática."),
                        ("Aplicar heparina no fraccionada en infusión continua para evitar coágulos", False, "Agravaría de manera letal el sangrado activo."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál umbral de fibrinógeno recomiendan alcanzar las guías europeas recientes durante una hemorragia posoperatoria mayor activa?",
                    [
                        ("Mayor o igual a 0.4 g/L usando solo cristaloides balanceados", False, "Un nivel <0.5 g/L equivale a incapacidad grave para formar fibrina estable."),
                        ("Mayor o igual a 1.5 a 2.0 g/L mediante crioprecipitado o concentrado de fibrinógeno", True, "Exacto: el fibrinógeno es el primer factor en agotarse y mantenerlo >=1.5–2.0 g/L estabiliza la firmeza del coágulo."),
                        ("Por encima de 8.0 g/L mediante plasma fresco exclusivo", False, "Suprafisiológico e inalcanzable sin sobrecarga hídrica masiva."),
                        ("No es necesario medirlo si el paciente tiene hemoglobina >10 g/dL", False, "La hemoglobina aislada no refleja la reserva de fibrinógeno ni la competencia hemostática."),
                    ],
                ),
                preg(
                    4,
                    "Un paciente de 55 años operado hace cuatro horas de esplenectomía presenta drenaje con 180 mL/h de sangre fresca por tres horas consecutivas, taquicardia de 128 lpm y distensión progresiva pese a transfusión balanceada 1:1:1. ¿Cuál es la mejor conducta?",
                    [
                        ("Continuar observando en cama durante otras 12 horas si las plaquetas subieron a 100 × 10⁹/L", False, "Un laboratorio aceptable en un sangrado mecánico sostenido no justifica demorar la hemostasia física."),
                        ("Pinzar definitivamente el drenaje abdominal para taponar el lecho esplénico", False, "Pinzar el drenaje no detiene la arteria y acelera el síndrome compartimental abdominal."),
                        ("Solicitar colonoscopía urgente para descartar hemorragia diverticular", False, "Irrelevante ante sangrado intraperitoneal pos-esplenectomía."),
                        ("Reexploración quirúrgica temprana para evacuación de coágulos y ligadura hemostática definitiva del lecho", True, "Exacto: el gasto sostenido >100–200 mL/h e inestabilidad progresiva exigen regreso inmediato a quirófano."),
                    ],
                ),
                preg(
                    5,
                    "En el día nueve tras una pancreatoduodenectomía con fístula pancreática conocida, aparece sangrado centinela de 60 mL por el drenaje y posterior taquicardia con presión estable tras reanimación. ¿Qué estrategia de rescate es de primera elección?",
                    [
                        ("Dar de alta al paciente indicando hierro oral", False, "Un sangrado centinela tardío precede a hemorragia arterial fatal."),
                        ("Endoscopía de colon con ligadura hemorroidal", False, "No estudia el árbol celíaco ni la arteria gastroduodenal."),
                        ("Administrar únicamente ácido tranexámico oral por cinco días sin imagen vascular", False, "No excluye ni sella un pseudoaneurisma erosionado por enzimas pancreáticas."),
                        ("Angiotomografía multifásica urgente seguida de embolización superselectiva o stent cubierto en radiología intervencionista", True, "Correcto: en pseudoaneurismas tardíos en campo pancreático hostil, el control endovascular supera en seguridad a la relaparotomía inicial."),
                    ],
                ),
                preg(
                    6,
                    "En un paciente con hemoperitoneo posoperatorio masivo bajo tratamiento con warfarina (INR 5.2), ¿cuál esquema revierte más rápido y con menor sobrecarga de volumen?",
                    [
                        ("Vitamina K oral aislada y repetir INR en 48 horas", False, "Demasiado lento para una hemorragia mayor aguda."),
                        ("Concentrado de complejo protrombínico de cuatro factores (4F-PCC) más vitamina K intravenosa lenta", True, "Exacto: el 4F-PCC normaliza rápidamente los factores dependientes de vitamina K y la vitamina K evita el efecto rebote."),
                        ("Sulfato de protamina 50 mg intravenoso inmediato", False, "La protamina neutraliza heparina no fraccionada, no antagonistas de vitamina K."),
                        ("Seis litros de solución Ringer lactato tibia sin hemoderivados", False, "Diluye aún más los factores residuales sin corregir el INR."),
                    ],
                ),
                preg(
                    7,
                    "Un paciente en hemorragia digestiva alta posoperatoria severa toma dabigatrán por fibrilación auricular. ¿Qué antídoto específico debe indicarse si está disponible?",
                    [
                        ("Idarucizumab 5 g intravenoso", True, "Exacto: idarucizumab es el fragmento de anticuerpo específico que revierte de forma inmediata y sostenida el dabigatrán."),
                        ("Sulfato de protamina en bolo rápido", False, "Ineficaz frente a inhibidores directos de trombina orales."),
                        ("Vitamina K intramuscular", False, "No actúa sobre el mecanismo de dabigatrán."),
                        ("Enoxaparina terapéutica para desplazar el fármaco", False, "Duplicaría el efecto anticoagulante agravando la muerte por sangrado."),
                    ],
                ),
                preg(
                    8,
                    "Un paciente que recibió empaquetamiento hemostático hepático y abdominal por sangrado difuso refractivo ingresa a UCI con coagulopatía en mejoría. ¿En qué plazo habitual se planifica el desempaquetamiento quirúrgico?",
                    [
                        ("A los 10 a 14 días para que las gasas se adhieran firmemente", False, "Más de 72 horas dispara dramáticamente la tasa de abscesos perihepáticos y sepsis."),
                        ("A las 2 horas aunque el paciente siga hipotérmico y coagulopático", False, "Retirar compresas sin corregir el diamante letal provoca resangrado masivo inmediato."),
                        ("Entre las 24 y 48 horas una vez corregidos hipotermia, acidosis, calcio ionizado y coagulopatía", True, "Correcto: equilibra estabilidad del coágulo con prevención de infecciones por cuerpo extraño intraabdominal."),
                        ("Nunca deben retirarse compresas radioopacas de la cavidad peritoneal", False, "Deben retirarse siempre de forma programada para evitar sepsis catastrófica."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Choque hemorrágico temprano vs. coagulopatía refractaria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Cuatro horas después de una hepatectomía segmentaria en un paciente con dabigatrán suspendido tardíamente, el drenaje evacua 260 mL/h de sangre roja brillante, la presión cae a 80/48 mmHg y el calcio ionizado está en 0.79 mmol/L con temperatura de 35.2 °C. ¿Cuál es tu primera orden conjunta?",
                        "opciones": [
                            {"t": "Administrar cristaloides fríos y repetir biometría en cuatro horas", "ok": False, "ir": "n1", "fb": "Acelera la dilución, la hipotermia y la exanguinación."},
                            {"t": "Activar transfusión balanceada 1:1:1, administrar calcio IV, manta térmica, idarucizumab específico por dabigatrán y preparar regreso inmediato a quirófano", "ok": True, "ir": "n2", "fb": "Ejecución brillante: atacas simultáneamente el diamante letal, el anticoagulante y la causa mecánica."},
                            {"t": "Dar vitamina K oral y mandar a tomografía sin acompañante", "ok": False, "ir": "n1", "fb": "Vitamina K no revierte dabigatrán y trasladar un choque inestable sin control es fatal."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano ligas dos ramas arteriolares activas, pero tras transfundir el primer paquete el ROTEM muestra baja amplitud máxima por déficit de fibrinógeno (0.9 g/L) con rezumamiento difuso en superficie cruenta hepática. ¿Qué decides?",
                        "opciones": [
                            {"t": "Cerrar la fascia definitivamente sin compresas ni fibrinógeno", "ok": False, "ir": "n2", "fb": "Garantiza resangrado e hipertensión intraabdominal en UCI."},
                            {"t": "Administrar crioprecipitado/concentrado de fibrinógeno para meta >=1.5–2.0 g/L, hemostáticos tópicos, empaquetamiento hepático ordenado y cierre temporal al vacío para optimizar en UCI", "ok": True, "ir": "n3", "fb": "Criterio experto R4: tratas exactamente el defecto viscoelástico y frenas la espiral de coagulopatía antes de reexplorar."},
                            {"t": "Resecar el resto del hígado para eliminar la superficie sangrante", "ok": False, "ir": "n2", "fb": "Produce insuficiencia hepática fulminante y muerte inmediata."},
                        ],
                    },
                    "n3": {
                        "texto": "Una semana después el mismo hospital recibe a otro paciente en día 10 pos-pancreatoduodenectomía con fístula pancreática y un «sangrado centinela» de 70 mL que cede temporalmente tras reanimación. ¿Qué camino eliges?",
                        "opciones": [
                            {"t": "Reoperación laparoscópica inmediata a ciegas sin estudio vascular", "ok": False, "ir": "n3", "fb": "En campo pancreático hostil y estable, la reoperación a ciegas conlleva altísima mortalidad."},
                            {"t": "Alta domiciliaria con antibióticos orales", "ok": False, "ir": "n3", "fb": "Ignora el riesgo inminente de rotura de un pseudoaneurisma mortal."},
                            {"t": "Angiotomografía multifásica urgente y embolización superselectiva (o stent recubierto hepático) por radiología intervencionista manteniendo quirófano en reserva", "ok": True, "ir": "fin", "fb": "Manejo de primer nivel: aprovechas la ventana estable para sellar el pseudoaneurisma con mínima morbilidad."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste el rescate de la hemorragia masiva: diamante letal, proporción 1:1:1 guiada por TEG/ROTEM, reexploración oportuna, reversión dirigida de anticoagulantes y radiología intervencionista.",
                    },
                },
            },
            "guias": [
                {"nombre": "European Guideline on Management of Major Bleeding and Coagulopathy (Rossaint et al.)", "anio": 2023, "url": "https://doi.org/10.1186/s13054-023-04327-7"},
                {"nombre": "PROPPR Randomized Clinical Trial — 1:1:1 vs. 1:1:2 Transfusion (JAMA)", "anio": 2015, "url": "https://doi.org/10.1001/jama.2015.12"},
                {"nombre": "Ditzel et al. — Hypocalcemia and the Lethal Diamond in Trauma", "anio": 2020, "url": "https://doi.org/10.1097/TA.0000000000002570"},
                {"nombre": "ISGPS — Postpancreatectomy Hemorrhage Consensus Definition", "anio": 2007, "url": "https://doi.org/10.1016/j.surg.2007.02.001"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b4-abdomen-catastrofico-reconstruccion",
            "numero": 4,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Abdomen catastrófico y reconstrucción tardía de la continuidad intestinal",
            "subtitulo": "Fisiopatología del abdomen congelado (Björck 3–4), falla intestinal tipo 2/3, rehabilitación multidisciplinaria con fistuloclisis, ventana >6–12 meses, longitud remanente y reconstrucción segura",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Progresión Björck 3–4, rehabilitación intestinal multidisciplinaria, quimoclisis, protección cutánea, ventana reconstructiva >6–12 meses y cierre de pared sin malla expuesta",
            "preguntaInicial": "Un paciente de 52 años con antecedente de sepsis abdominal grave y abdomen abierto prolongado lleva cuatro semanas con un bloque visceral fijo (Björck grado 4) y una fístula enteroatmosférica de 1,400 mL/día: ¿cómo lo clasificas metabólicamente, qué pilares multidisciplinarios aplicas antes de tocar un bisturí y qué condiciones exactas deben cumplirse para reconstruirlo meses después?",
            "resumen": {
                "intro": "El abdomen catastrófico representa el desafío reconstructivo más exigente de la cirugía general porque obliga al cirujano a dominar la paciencia estratégica. Tras un abdomen abierto prolongado, las asas se fusionan en una coraza inflamatoria densa y la aparición de una fístula enteroatmosférica hunde al paciente en desnutrición, sepsis y falla intestinal prolongada. Quien opera antes de tiempo destruye el intestino remanente; quien conduce un programa ordenado de rehabilitación intestinal y espera la ventana madura reconstruye con éxito la continuidad y la pared abdominal.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología del abdomen congelado (Björck 3–4) y falla intestinal tipo 2/3",
                        "rotulos": [
                            "Clasificación Björck enmendada",
                            "Génesis de fístula enteroatmosférica",
                            "Falla intestinal tipo 2 frente a 3",
                            "Inflamación peritoneal obliterante",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b4-svg-abdomen-catastrofico",
                            "Ruta integral desde el abdomen congelado Björck 3–4 hasta la rehabilitación intestinal y la reconstrucción segura tras 6–12 meses.",
                        ),
                        "puntos": [
                            "La clasificación enmendada de Björck (2016) describe la progresión de la fijación visceral del abdomen abierto: el grado 1 carece de fijación (A limpio, B contaminado, C con fuga entérica); el grado 2 desarrolla adherencias iniciales; el grado 3 representa un abdomen en proceso de fijación visceral (3A limpio, 3B contaminado); y el grado 4 define el abdomen congelado con asas firmemente adheridas e inmovilizadas o fístula enteroatmosférica.",
                            "La fístula enteroatmosférica se diferencia de la enterocutánea clásica en que no posee trayecto fibroso ni cobertura cutánea ni tisular que la contenga: la mucosa intestinal expuesta drena directamente sobre el tejido de granulación abierto o la cavidad peritoneal. El contacto crónico de bilis y enzimas pancreáticas, la desecación, el roce mecánico y la aplicación directa de esponjas de vacío sobre asas sin protección precipitan esta catástrofe.",
                            "En paralelo se establece la falla intestinal funcional: la falla tipo 2 es aguda y prolongada (más de 28 días), metabólicamente inestable, típica de complicaciones quirúrgicas mayores con sepsis, fístulas o pérdidas elevadas que requieren soporte parenteral hospitalario complejo y equipo multidisciplinario. Si el paciente se estabiliza metabólicamente pero continúa dependiendo de soporte parenteral domiciliario durante meses o años, transita hacia la falla intestinal tipo 3 o crónica.",
                            "A nivel histológico, entre las semanas tres y seis posteriores a sepsis abdominal repetida, la neovascularización densa y la fibrosis colágena obliteran todos los planos anatómicos interasas («obliterative peritonitis»). Intentar una enterólisis forzada en este estadio provoca invariablemente desgarros seromusculares, enterotomías múltiples, nuevas fístulas más proximales y pérdida irrecuperable de longitud intestinal.",
                        ],
                    },
                    {
                        "titulo": "Programa multidisciplinario de rehabilitación intestinal y manejo de pérdidas",
                        "rotulos": [
                            "Enfoque secuencial estructurado",
                            "Soporte nutricional mixto y domiciliario",
                            "Control de gasto e hidroelectrolitos",
                            "Reinfusión distal: fistuloclisis",
                        ],
                        "puntos": [
                            "El estándar internacional para rescatar estos pacientes sigue una secuencia ordenada: primero erradicar toda sepsis oculta y drenar colecciones; segundo optimizar nutrición e hidratación; tercero proteger piel y mapear anatomía mediante estudios contrastados; y solo al final planear el tiempo quirúrgico reconstructivo. Un equipo con cirugía, nutrición clínica, enfermería de estomas, farmacia, infectología y psicología reduce la mortalidad drásticamente.",
                            "El soporte nutricional requiere estrategia individualizada y mixta. Cuando el gasto fistuloso es muy alto o la longitud proximal es insuficiente, se instaura nutrición parenteral domiciliaria a través de catéter venoso central tunelizado con estricta prevención de infecciones de línea y hepatopatía colestásica (evitando sobrealimentación lipídica y favoreciendo lípidos mixtos). En paralelo se mantiene nutrición enteral trófica mínima siempre que no dispare pérdidas ingobernables.",
                            "Las fístulas proximales con gasto superior a 500–1,000 mL diarios generan depleción grave de sodio, potasio, magnesio, bicarbonato y zinc. El manejo farmacológico combina inhibidores de bomba de protones a dosis altas, loperamida (y tintura de opio u otros antimotilidad en casos seleccionados), restricción de líquidos orales hipotónicos (favoreciendo soluciones de rehidratación oral isoosmolares) y análogo de somatostatina (octreótido) de forma selectiva.",
                            "La fistuloclisis o quimoclisis representa una herramienta de enorme valor cuando la fístula enteroatmosférica tiene un cabo distal accesible y permeable de al menos 75 a 100 cm sin obstrucción distal: se reinfunde el efluente proximal recolectado (o fórmulas semielementales) dentro de la rama distal mediante sonda protegida. Esta técnica restaura absorción enteral, corrige desequilibrios electrolíticos, protege el hígado y permite destetar parcial o totalmente la nutrición parenteral.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón con fístula yeyuno-atmosférica de 1,600 mL/día bebe dos litros diarios de agua simple para calmar la sed, pero el gasto sube a 2,400 mL/día y el magnesio y sodio séricos caen rápidamente. ¿Cómo explicas este fenómeno y qué indicas?",
                            "respuesta": "Los líquidos orales hipotónicos arrastran sodio hacia la luz yeyunal hipersecretora y disparan las pérdidas de agua y electrolitos; debe limitarse el agua libre oral, sustituir por solución oral isoosmolar rica en sodio, añadir inhibidor de bomba de protones y loperamida, reponer magnesio/sodio parenteral y evaluar fistuloclisis si existe intestino distal permeable.",
                        },
                    },
                    {
                        "titulo": "Cuidado de la piel, apósitos y aislamiento de la fístula enteroatmosférica",
                        "rotulos": [
                            "Conversión a «estoma flotante»",
                            "Cero vacío directo sobre mucosa",
                            "Cicatrización e injerto cutáneo",
                            "Protección de la moral y autonomía",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-nutricion-realimentacion-bariatrica",
                            "Planificación de soporte nutricional enteral y parenteral, prevención de síndrome de realimentación y monitoreo estricto de micronutrientes en rehabilitación intestinal prolongada.",
                        ),
                        "puntos": [
                            "Uno de los mayores retos cotidianos es aislar la salida digestiva ácida e incontrolable del tejido de granulación circundante. Mediante un equipo especializado en terapia enterostomal se emplean anillos moldeables, conos o dispositivos de aislamiento («estoma flotante» o fistula crown) que separan físicamente la luz intestinal de la herida abierta, transformando una fístula difusa en un estoma manejable con bolsa colectora.",
                            "La terapia de presión negativa alrededor de una fístula enteroatmosférica exige máxima destreza técnica: jamás debe aplicarse esponja de vacío directamente sobre la pared intestinal expuesta ni sobre el orificio fistuloso, porque la succión local desgarra la mucosa y amplía exponencialmente el defecto. En su lugar, la esponja fenestrada circunda el anillo aislante sellando el lecho granulante para acelerar su cierre sin aspirar contenido entérico.",
                            "Conforme la granulación cubre por completo las asas expuestas (generalmente recubiertas por membrana protectora o malla absorbible temprana), se realiza injerto cutáneo de espesor parcial sobre el lecho intestinal sano («planned ventral hernia»). Esta maniobra transforma la herida húmeda dolorosa en una superficie cerrada y seca que permite al paciente egresar con nutrición parenteral domiciliaria, recuperar movilidad y ganar peso en casa.",
                            "El impacto psicológico de portar un abdomen abierto o una fístula odorífera durante meses resulta devastador y genera depresión, aislamiento social y pérdida de adherencia terapéutica. Integrar acompañamiento psicológico, rehabilitación física muscular diaria y capacitación del paciente y su familia en los cuidados de la bolsa y la línea central convierte la larga espera en una fase activa de recuperación funcional.",
                        ],
                    },
                    {
                        "titulo": "Criterio clínico y ventana segura para la reconstrucción tardía",
                        "rotulos": [
                            "Regla de los 6 a 12 meses",
                            "Ausencia absoluta de sepsis",
                            "Estado nutricional e inflamatorio",
                            "El signo físico del «pellizco»",
                        ],
                        "puntos": [
                            "La reconstrucción definitiva de un abdomen congelado o una fístula enteroatmosférica no debe apresurarse jamás: las grandes series demuestran tasas mucho menores de nueva fístula y mortalidad cuando se espera entre 6 y 12 meses (incluso más tras peritonitis extensa o múltiples laparotomías) desde la última intervención o desde la estabilización cutánea completa, permitiendo la reabsorción de las adherencias vasculares firmes.",
                            "Antes de fijar fecha quirúrgica debe descartarse de forma absoluta cualquier foco séptico oculto, absceso interasa residual, infección activa del catéter venoso central o trombosis venosa extensa mediante tomografía contrastada y cultivos dirigidos. Operar en presencia de sepsis latente multiplica el catabolismo, deteriora la cicatrización anastomótica y reproduce el desastre abdominal inicial.",
                            "Los marcadores objetivos de preparación incluyen tendencia ascendente y normalizada de albúmina y prealbúmina, proteína C reactiva persistentemente baja, recuperación del peso seco o estabilidad ponderal positiva, adecuada capacidad funcional cardiopulmonar y optimización glucémica y antitrombótica. Suspender tabaco durante meses previos resulta indispensable para perfundir la anastomosis y la reconstrucción fascial.",
                            "En la exploración física del abdomen injertado existe un signo práctico de incalculable valor: la prueba del pellizco (pinch test). Cuando es posible levantar con los dedos el injerto cutáneo y separarlo suavemente del plano visceral subyacente, significa que la neovascularización inflamatoria ha madurado en planos de deslizamiento laxos y seguros, indicando que el momento quirúrgico óptimo ha llegado.",
                        ],
                        "ejercicio": {
                            "pregunta": "A los cuatro meses del último lavado peritoneal, un paciente con fístula enteroatmosférica injertada solicita desesperadamente que lo operes ya. Presenta proteína C reactiva de 45 mg/L, albúmina de 2.4 g/dL y el injerto cutáneo luce rígido e imposible de pellizcar. ¿Qué decides?",
                            "respuesta": "Posponer la reconstrucción definitiva explicando con empatía que la inflamación activa, la desnutrición severa y el signo del pellizco negativo predicen enterotomías múltiples y recurrencia de fístula; debe continuarse la rehabilitación intestinal y reevaluar entre los 6 y 12 meses con marcadores normalizados.",
                        },
                    },
                    {
                        "titulo": "Evaluación de longitud intestinal remanente y riesgo de intestino corto",
                        "rotulos": [
                            "Mapa anatómico contrastado previo",
                            "Umbrales de intestino corto",
                            "Valor de la válvula ileocecal",
                            "Preservación máxima de asas",
                        ],
                        "puntos": [
                            "Nunca debe entrarse a reconstruir un abdomen catastrófico sin un mapa completo previo: estudios baritados o con contraste hidrosoluble por vía oral, fistulografía proximal y distal, enema contrastado o colonoscopía y enterografía por tomografía permiten determinar longitud funcional proximal, existencia de estenosis u obstrucción distal, número de trayectos y presencia de segmentos excluidos.",
                            "Conocer el riesgo de síndrome de intestino corto orienta cada milímetro de disección. En general, los pacientes conservan autonomía enteral más allá de los primeros años cuando preservan más de 100 cm de intestino delgado en una yeyunostomía terminal sin colon, más de 60 cm con colon parcialmente en continuidad o más de 35 a 50 cm cuando se mantienen tanto la válvula ileocecal como el colon íntegro.",
                            "La válvula ileocecal y el colon en continuidad actúan como auténticos salvavidas metabólicos: retrasan el tránsito, fermentan carbohidratos en ácidos grasos de cadena corta aportando energía adicional y permiten una absorción hídrica vital. Por ello, incluso si se requiere una hemicolectomía parcial, preservar cada segmento colónico viable y sano transforma radicalmente la probabilidad de independizar al paciente de la nutrición parenteral.",
                            "Durante la enterólisis definitiva está prohibido resecar en bloque largos segmentos intestinales sanos adheridos solo por ahorrar tiempo. Si existen múltiples perforaciones seromusculares pequeñas, conviene repararlas con suturas serosas meticulosas o resecciones mínimas segmentarias antes que precipitar un intestino corto crónico irreversible dependiente de nutrición parenteral de por vida o trasplante intestinal.",
                        ],
                    },
                    {
                        "titulo": "Técnica reconstructiva integrada: enterólisis, anastomosis y pared",
                        "rotulos": [
                            "Acceso desde plano virgen lateral",
                            "Enterólisis completa meticulosa",
                            "Anastomosis única fuera del defecto",
                            "Cobertura sin malla sintética expuesta",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Rigurosidad de asepsia, aislamiento de estomas y disciplina de campo estéril durante la enterólisis prolongada y reconstrucción definitiva de la pared abdominal.",
                        ),
                        "puntos": [
                            "El abordaje quirúrgico inicia idealmente desde un borde superior, inferior o lateral virgen lejos del centro rígido del injerto para ingresar al peritoneo libre sin lesionar las asas subyacentes. Se debe prever una jornada operatoria prolongada (cuatro a ocho horas), reserva de sangre, cirugía plástica disponible cuando sea necesario y control térmico y hemodinámico estricto durante todo el procedimiento.",
                            "Una vez dentro se efectúa enterólisis completa y paciente desde el ángulo de Treitz hasta el recto con bisturí frío o tijera fina evitando energía térmica cerca de la serosa para prevenir perforaciones térmicas tardías. Es indispensable revisar todo el trayecto intestinal al final en búsqueda de desgarros serosos inadvertidos, ya que una sola fuga no detectada reinicia el ciclo del abdomen catastrófico.",
                            "Tras liberar por completo las adherencias se aísla y reseca el segmento fistuloso enfermo intentando confeccionar idealmente una única anastomosis término-terminal o latero-lateral sana, amplia, bien vascularizada y libre de tensión, preferentemente lejos de la línea media de sutura fascial y protegida por epiplón si aún existe. Deben evitarse múltiples anastomosis simultáneas o segmentos ciegos estenóticos.",
                            "La reconstrucción de la pared abdominal prioriza el cierre fascial autólogo mediante técnicas de separación de componentes anterior o posterior cuando el defecto y la contaminación lo permiten. En campos contaminados o limpios-contaminados con enterólisis y resección intestinal, nunca debe dejarse una malla sintética permanente expuesta directamente a las asas intestinales por riesgo catastrófico de infección, erosión y fístula recurrente; de requerirse refuerzo se emplean mallas biológicas o biosintéticas absorbibles protegidas por cobertura cutánea firme.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras una enterólisis de seis horas y una anastomosis ileocólica sana en un campo limpio-contaminado, logras aproximar los bordes fasciales pero queda tensión moderada en la línea media. ¿Qué estrategia de refuerzo de pared es segura y cuál está absolutamente contraindicada?",
                            "respuesta": "Es seguro realizar separación de componentes para lograr cierre fascial autólogo sin tensión (eventualmente reforzado en plano retromuscular protegido o con malla biosintética absorbible/biológica según riesgo); está absolutamente contraindicado colocar una malla sintética permanente expuesta directamente sobre las asas intestinales.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Fases de manejo del abdomen catastrófico y reconstrucción tardía",
                    "columnas": ["Fase", "Objetivo clínico central", "Herramienta o criterio clave", "Error fatal a evitar"],
                    "filas": [
                        ["Aguda (Björck 3–4)", "Evitar sepsis y frenar nuevas fístulas", "Drenaje, estoma flotante y cero vacío directo", "Intentar enterólisis forzada temprana"],
                        ["Rehabilitación (meses 1–6)", "Estabilizar falla intestinal tipo 2/3", "Nutrición mixta/domiciliaria, fistuloclisis e injerto", "Administrar litros de agua oral hipotónica"],
                        ["Evaluación preoperatoria", "Confirmar ventana segura y mapa anatómico", ">6–12 meses, cero sepsis, pellizco positivo", "Operar con albúmina baja y proteína C reactiva alta"],
                        ["Reconstrucción definitiva", "Continuidad y cierre abdominal seguro", "Enterólisis fría, anastomosis única, separación", "Dejar malla sintética permanente sobre asas"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar una enterólisis agresiva en un abdomen congelado Björck grado 4 antes de los 6 a 12 meses de estabilización.",
                    "Aplicar esponja de terapia de vacío directamente sobre asas expuestas o el orificio de una fístula enteroatmosférica.",
                    "Permitir que un paciente con fístula proximal de alto gasto beba grandes volúmenes de agua hipotónica agravando la deshidratación.",
                    "Omitir el mapeo radiológico distal antes de reconstruir y anastomosar hacia una estenosis u obstrucción no reconocida.",
                    "Colocar malla sintética permanente en contacto directo con las asas intestinales en una reconstrucción limpia-contaminada.",
                ],
                "perlas": [
                    "El abdomen congelado (Björck grado 4) exige paciencia táctica: intentar desarmar adherencias vasculares tempranas destruye el intestino remanente.",
                    "En fístula enteroatmosférica, el dispositivo de «estoma flotante» aísla el efluente y protege el lecho sin aplicar nunca vacío directo sobre la mucosa.",
                    "La fistuloclisis reinfunde quimo en un asa distal permeable (>=75–100 cm), rescata electrolitos y facilita el destete de la nutrición parenteral.",
                    "Esperar de 6 a 12 meses hasta lograr proteína C reactiva normal, recuperación nutricional y prueba del pellizco positiva reduce drásticamente las refístulas.",
                    "Cada centímetro de intestino sano, junto con la válvula ileocecal y el colon en continuidad, aleja al paciente del síndrome de intestino corto crónico.",
                    "Ingresa desde un plano virgen, haz enterólisis fría completa, busca una sola anastomosis protegida y cierra la pared sin malla sintética expuesta.",
                ],
            },
            "guion": {
                "entrada": "El abdomen catastrófico es la prueba suprema de paciencia y criterio en cirugía general. En este cuarto tema recorreremos el abdomen congelado según Björck, la rehabilitación intestinal multidisciplinaria con fistuloclisis y la estrategia reconstructiva tardía tras seis a doce meses.",
                "puentes": [
                    "Comencemos por la fisiopatología de la fijación visceral Björck 3 y 4 y la transición entre falla intestinal tipo 2 y tipo 3.",
                    "Revisemos cómo un equipo multidisciplinario estabiliza pérdidas, optimiza la nutrición mixta y emplea la fistuloclisis.",
                    "Veamos los secretos de la enfermería de estomas, el estoma flotante y el injerto cutáneo para transformar la fístula.",
                    "Definamos la ventana segura de 6 a 12 meses y la sencillez clínica del signo del pellizco.",
                    "Midamos la longitud intestinal remanente y el valor metabólico de preservar la válvula ileocecal y el colon.",
                    "Cerremos entrando a quirófano: acceso virgen, enterólisis fría, anastomosis única y cobertura de pared sin malla expuesta.",
                ],
                "cierre": "Ante un abdomen catastrófico, la victoria no la gana el cirujano que entra más rápido, sino el equipo que controla sepsis, nutre, espera la maduración exacta y reconstruye en una sola oportunidad impecable.",
            },
            "tarjetas": [
                card("¿Qué caracteriza a un abdomen abierto Björck grado 3 frente a grado 4 en la clasificación enmendada de 2016?", "Grado 3: abdomen en fijación visceral en desarrollo (3A limpio, 3B contaminado); grado 4: abdomen congelado con asas firmemente adheridas e inmovilizadas o presencia de fístula enteroatmosférica."),
                card("¿Cuál es la diferencia anatómica esencial entre una fístula enterocutánea clásica y una fístula enteroatmosférica?", "La enteroatmosférica carece de trayecto fibroso y cobertura cutánea o de partes blandas; drena directamente sobre el tejido de granulación expuesto del abdomen abierto."),
                card("¿Qué distingue a la falla intestinal tipo 2 de la falla intestinal tipo 3 según los consensos europeos ESPEN?", "Tipo 2: aguda prolongada (>28 días), metabólicamente inestable y ligada a complicaciones sépticas hospitalarias; tipo 3: crónica, estable, que requiere nutrición parenteral domiciliaria por meses o años."),
                card("¿Por qué está contraindicado aplicar terapia de presión negativa directamente sobre la pared intestinal o el orificio fistuloso?", "Porque la succión directa sobre mucosa expuesta provoca microisquemia, desgarro parietal y amplía progresivamente el tamaño y gasto de la fístula enteroatmosférica."),
                card("¿En qué consiste el principio de «estoma flotante» en el manejo de una fístula enteroatmosférica?", "Un anillo o cono aislante rodea el orificio mucoso y se conecta a una bolsa colectora para separar físicamente el efluente corrosivo del lecho granulante circundante."),
                card("¿Qué condiciones anatómicas permiten implementar fistuloclisis (reinfusión de quimo) con éxito?", "Fístula de alto gasto con un cabo intestinal distal accesible, permeable y sano (idealmente >=75–100 cm) sin obstrucción, estenosis ni perforación distal."),
                card("¿Por qué un paciente con fístula yeyunal proximal de alto gasto no debe beber grandes volúmenes de agua simple?", "Porque el agua libre hipotónica induce secreción neta de sodio hacia la luz yeyunal, aumentando paradójicamente el gasto de la fístula y la depleción hidroelectrolítica."),
                card("¿Cuál es la ventana temporal recomendada para reconstruir electivamente un abdomen congelado con fístula enteroatmosférica?", "Esperar al menos 6 a 12 meses desde la última cirugía o estabilización cutánea, con ausencia absoluta de sepsis, recuperación nutricional y normalización de la proteína C reactiva."),
                card("¿Qué indica una prueba del «pellizco» (pinch test) positiva sobre el injerto cutáneo antes de una reconstrucción tardía?", "Indica que el injerto puede levantarse suavemente separándolo de las asas subyacentes, señal clínica de que las adherencias inflamatorias maduraron en planos laxos más seguros para enterólisis."),
                card("¿Qué longitudes mínimas orientativas de intestino delgado evitan generalmente la dependencia permanente de nutrición parenteral?", "Aproximadamente >100 cm con yeyunostomía terminal sin colon, >60 cm con colon parcialmente en continuidad y >35–50 cm preservando tanto válvula ileocecal como colon íntegro."),
                card("¿Desde qué plano anatómico debe iniciarse el ingreso abdominal al reconstruir un abdomen catastrófico?", "Desde un margen superior, inferior o lateral virgen alejado del injerto rígido central, realizando luego enterólisis completa con tijera fría desde el ángulo de Treitz hasta el recto."),
                card("¿Por qué nunca debe dejarse malla sintética permanente expuesta directamente a las asas durante la reconstrucción de un abdomen catastrófico?", "Porque en campo limpio-contaminado con enterólisis y anastomosis provoca riesgo catastrófico de infección crónica de malla, erosión parietal y nueva fístula enterocutánea."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Según la clasificación enmendada de Björck (2016) para abdomen abierto, un paciente con asas firmemente fusionadas e inmóviles y una fístula entérica abierta drenando sobre granulación corresponde a:",
                    [
                        ("Björck grado 1A", False, "Grado 1A corresponde a abdomen abierto limpio sin fijación visceral."),
                        ("Björck grado 2B", False, "Grado 2 refiere adherencias iniciales aún separables sin congelamiento ni fístula franca."),
                        ("Björck grado 4", True, "Exacto: el grado 4 define el abdomen congelado con asas adheridas fijas y/o fístula enteroatmosférica."),
                        ("Björck grado 1C", False, "Grado 1C presenta fuga entérica pero todavía sin adherencias ni fijación visceral."),
                    ],
                ),
                preg(
                    2,
                    "Un paciente lleva cinco semanas hospitalizado tras sepsis abdominal grave con fístula de alto gasto, fiebre intermitente y requerimiento continuo de nutrición parenteral por inestabilidad metabólica. ¿Cómo se clasifica su falla intestinal?",
                    [
                        ("Falla intestinal tipo 1 (autolimitada)", False, "Tipo 1 es aguda y breve, como el íleo posoperatorio que resuelve en pocos días."),
                        ("Falla intestinal tipo 3 (crónica estable)", False, "Tipo 3 describe pacientes metabólicamente estables en soporte parenteral domiciliario a largo plazo."),
                        ("No cumple criterio de falla intestinal mientras reciba líquidos intravenosos", False, "La necesidad prolongada de soporte parenteral para mantener estabilidad define la falla intestinal tipo 2."),
                        ("Falla intestinal tipo 2 (aguda prolongada)", True, "Exacto: supera los 28 días, permanece metabólicamente inestable y demanda manejo multidisciplinario hospitalario complejo."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de las siguientes medidas empeora gravemente una fístula enteroatmosférica en el lecho de un abdomen abierto?",
                    [
                        ("Aislar el orificio mucoso con un anillo protector de tipo «estoma flotante»", False, "Esta maniobra es la piedra angular para proteger el tejido de granulación y cuantificar pérdidas."),
                        ("Colocar esponja de terapia de vacío directamente sobre el orificio fistuloso y las asas sin barrera protectora", True, "Correcto: la presión negativa directa lesiona la pared expuesta y agranda el defecto enteroatmosférico."),
                        ("Realizar injerto cutáneo de espesor parcial una vez cubiertas las asas por granulación sana", False, "Convierte la herida húmeda en una hernia ventral planificada seca y manejable."),
                        ("Administrar inhibidor de bomba de protones e hidratación parenteral balanceada", False, "Reduce secreción ácida y corrige pérdidas hidroelectrolíticas."),
                    ],
                ),
                preg(
                    4,
                    "Un paciente con fístula yeyuno-atmosférica estable posee un cabo distal permeable de 110 cm sin obstrucción demostrada por fistulografía. ¿Qué intervención nutricional optimiza su rehabilitación?",
                    [
                        ("Fistuloclisis (reinfusión continua del quimo o fórmula hacia el asa distal)", True, "Exacto: recupera superficie absortiva, normaliza electrolitos y disminuye la dependencia y hepatotoxicidad de la nutrición parenteral."),
                        ("Ligadura ciega del cabo distal con sutura no absorbible", False, "Descarta intestino valioso e impide restablecer la continuidad fisiológica."),
                        ("Ingesta libre de tres litros de agua simple al día", False, "Empeora el gasto yeyunal y agrava hiponatremia e hipomagnesemia."),
                        ("Suspender toda forma de nutrición durante seis semanas para «descansar» la fístula", False, "Provoca desnutrición catabólica letal y sepsis nosocomial."),
                    ],
                ),
                preg(
                    5,
                    "¿Qué dato clínico en la exploración física del abdomen injertado sugiere que ya existe maduración adecuada para planear la reconstrucción definitiva?",
                    [
                        ("Prueba del pellizco (pinch test) positiva: el injerto se separa suavemente de las asas subyacentes", True, "Exacto: refleja reabsorción de las adherencias vasculares tempranas y aparición de planos seguros de disección."),
                        ("Piel indurada, caliente y adherida firmemente en bloque como una tabla", False, "Sugiere inflamación densa persistente con altísimo riesgo de enterotomías."),
                        ("Fiebre vespertina persistente de 38.5 °C con proteína C reactiva elevada", False, "Contraindica cualquier reconstrucción electiva por sepsis oculta."),
                        ("Haberse operado hace apenas cuatro semanas", False, "Cuatro semanas corresponde al pico de peritonitis obliterante."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál longitud intestinal residual con preservación completa de la válvula ileocecal y del colon suele permitir independencia progresiva de la nutrición parenteral en adultos?",
                    [
                        ("10 cm de duodeno sin yeyuno ni íleon", False, "Insuficiente para autonomía enteral; requiere soporte parenteral permanente."),
                        ("15 cm de yeyuno con yeyunostomía terminal sin colon", False, "Genera síndrome de intestino corto extremo con dependencia vitalicia de soporte parenteral."),
                        ("Resección total de yeyuno, íleon y colon", False, "Incompatible con absorción enteral suficiente."),
                        ("Más de 35 a 50 cm de intestino delgado en continuidad con válvula ileocecal y colon íntegro", True, "Correcto: el colon fermenta energía adicional y frena tránsito junto con la válvula ileocecal, reduciendo el umbral mínimo requerido."),
                    ],
                ),
                preg(
                    7,
                    "Al ingresar a una reconstrucción definitiva tras 9 meses de espera, ¿cuál estrategia técnica minimiza las enterotomías inadvertidas y el riesgo de nueva fístula?",
                    [
                        ("Incisión rápida con electrobisturí a alta potencia justo sobre el centro del injerto", False, "Causa laceraciones inmediatas y quemaduras térmicas tardías en asas pegadas."),
                        ("Entrar por un plano virgen lateral o superior, hacer enterólisis con tijera fría de Treitz a recto, revisar toda la serosa y buscar idealmente una sola anastomosis sana", True, "Exacto: maximiza la seguridad tisular, preserva longitud y reduce puntos potenciales de nueva fuga."),
                        ("Resecar en bloque todas las asas adheridas aunque estén sanas", False, "Induce síndrome de intestino corto iatrogénico irreversible."),
                        ("Realizar cuatro anastomosis distintas dejando una estenosis distal sin revisar", False, "Múltiples anastomosis y obstrucción distal garantizan dehiscencia recurrente."),
                    ],
                ),
                preg(
                    8,
                    "Tras completar una enterólisis de cinco horas con resección intestinal y anastomosis única (campo limpio-contaminado), ¿qué principio rige el cierre de la pared abdominal?",
                    [
                        ("Colocar una malla de polipropileno macroporosa desnuda directamente encima de las asas sin epiplón", False, "Genera erosión intestinal, infección crónica y recurrencia de fístula enterocutánea."),
                        ("Dejar la piel abierta indefinidamente sin aproximación muscular", False, "Expone nuevamente el abdomen a complicaciones de herida abierta."),
                        ("Priorizar cierre fascial autólogo mediante separación de componentes y evitar dejar malla sintética permanente expuesta directamente al intestino", True, "Exacto: el cierre autólogo (o refuerzo biológico/biosintético protegido cuando sea indispensable) evita el desastre de la malla infectada erosionando el asa."),
                        ("Cerrar únicamente con puntos de seda superficiales sin revisar la fascia", False, "Provoca evisceración posoperatoria precoz."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Del abdomen congelado Björck 4 a la reconstrucción exitosa",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes en consulta de rehabilitación intestinal a un hombre de 49 años con abdomen abierto de seis semanas, asas fusionadas (Björck grado 4) y fístula yeyuno-atmosférica de 1,500 mL/día. Está séptico por colección interasa y desnutrido. ¿Cuál es tu primer paso?",
                        "opciones": [
                            {"t": "Llevarlo mañana a enterólisis total y cierre definitivo con malla sintética", "ok": False, "ir": "n1", "fb": "Catastrófico: en fase de peritonitis obliterante y sepsis producirías enterotomías múltiples e intestino corto."},
                            {"t": "Drenar la sepsis oculta, aislar la fístula con estoma flotante sin vacío directo sobre mucosa, iniciar soporte nutricional parenteral, controlar pérdidas e injertar el lecho cuando granule", "ok": True, "ir": "n2", "fb": "Excelente planificación R4: aplicas la secuencia correcta para transformar una catástrofe aguda en condición estable."},
                            {"t": "Permitir dieta libre con agua simple y aplicar esponja de vacío directamente dentro del orificio", "ok": False, "ir": "n1", "fb": "Aumenta el gasto fistuloso y desgarra aún más la pared intestinal."},
                        ],
                    },
                    "n2": {
                        "texto": "Tres meses después está en casa con nutrición parenteral domiciliaria, herida seca con injerto y fistulografía que muestra 95 cm de asa distal permeable sin estenosis. ¿Qué medida potencia su rehabilitación?",
                        "opciones": [
                            {"t": "Iniciar programa multidisciplinario de fistuloclisis/quimoclisis hacia el cabo distal para recuperar absorción y proteger el hígado", "ok": True, "ir": "n3", "fb": "Decisión de centro de referencia: reduces colestasis, corriges electrolitos y llegas mucho mejor nutrido al quirófano."},
                            {"t": "Reintervenir de inmediato porque ya tiene tres meses sin fiebre aunque el injerto esté duro", "ok": False, "ir": "n2", "fb": "Demasiado temprano; conviene completar 6–12 meses hasta lograr signo del pellizco positivo."},
                            {"t": "Suspender abruptamente toda nutrición para acelerar el cierre espontáneo", "ok": False, "ir": "n2", "fb": "Una fístula enteroatmosférica mucocutánea no cierra sola y la desnutrición mata al paciente."},
                        ],
                    },
                    "n3": {
                        "texto": "A los 10 meses el paciente ganó 8 kg, la proteína C reactiva está normal, no hay focos sépticos y la prueba del pellizco es francamente positiva. ¿Qué estrategia reconstructiva ejecutas?",
                        "opciones": [
                            {"t": "Ingresar por el centro del injerto con electrobisturí alto y cubrir con malla sintética expuesta", "ok": False, "ir": "n3", "fb": "Riesgo enorme de enterotomía y fístula recurrente por malla infectada."},
                            {"t": "Mantener el estoma flotante de por vida pese a excelente preparación y anatomía favorable", "ok": False, "ir": "n3", "fb": "Niega innecesariamente al paciente la recuperación de su autonomía digestiva."},
                            {"t": "Entrar por plano virgen, realizar enterólisis fría completa preservando longitud y válvula ileocecal, efectuar anastomosis única sana y cerrar la pared mediante separación de componentes sin malla sintética expuesta", "ok": True, "ir": "fin", "fb": "Culminación magistral: devuelves la continuidad digestiva y una pared íntegra con mínima morbilidad."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Has dominado la reconstrucción del abdomen catastrófico: paciencia estratégica Björck 3–4, rehabilitación intestinal con fistuloclisis, ventana segura de 6–12 meses y cirugía reconstructiva impecable.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESPEN — Guideline on Chronic Intestinal Failure in Adults (Update 2023)", "anio": 2023, "url": "https://doi.org/10.1016/j.clnu.2023.07.019"},
                {"nombre": "ASPEN-FELANPE — Nutrition Support of Adult Patients With Enterocutaneous Fistula", "anio": 2017, "url": "https://doi.org/10.1177/0148607116680792"},
                {"nombre": "WSES — Open Abdomen in Trauma and Non-Trauma Patients Guidelines", "anio": 2018, "url": "https://doi.org/10.1186/s13017-018-0167-4"},
                {"nombre": "Björck et al. — Amended Classification of the Open Abdomen", "anio": 2016, "url": "https://doi.org/10.1177/1457496916631853"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b4-sindrome-segunda-victima",
            "numero": 5,
            "anio": "R4",
            "bloque": 4,
            "titulo": "Manejo humano y técnico del síndrome de la segunda víctima",
            "subtitulo": "Epidemiología y tres víctimas (Wu 2000), seis etapas de Scott (2009), impacto en seguridad y agotamiento, programas RISE/forYOU, revelación abierta, cultura justa y respaldo legal",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Modelo de las tres víctimas, 6 etapas emocionales de Scott (2009), arquitectura de apoyo entre pares RISE/forYOU, revelación honesta sin culpa y análisis causa raíz en cultura justa",
            "preguntaInicial": "Tras un evento adverso intraoperatorio fatal pese a una intención íntegra, tu compañero residente no duerme, revive la escena obsesivamente y considera abandonar la cirugía: ¿cómo diferencias a las tres víctimas, en qué etapa de Scott se encuentra, cómo activas primeros auxilios emocionales RISE o forYOU y cómo conduces la revelación familiar y el análisis causa raíz no punitivo?",
            "resumen": {
                "intro": "Cuando ocurre una complicación catastrófica o un error médico inesperado, la cultura quirúrgica tradicional suele limitarse a revisar la técnica y silenciar el sufrimiento humano del equipo. Sin embargo, el daño emocional en el profesional involucrado compromete su salud mental, su familia y la seguridad de los pacientes que atenderá en las guardias siguientes. Comprender el síndrome de la segunda víctima, intervenir entre pares desde la primera hora, practicar revelación honesta sin culpabilizar y construir una cultura justa fortalecen por igual la humanidad y la excelencia técnica del cirujano.",
                "secciones": [
                    {
                        "titulo": "Definición, epidemiología y modelo de las tres víctimas",
                        "rotulos": [
                            "Origen del término (Wu 2000)",
                            "Primera, segunda y tercera víctima",
                            "Consenso europeo ERNST (2022)",
                            "Prevalencia en cirugía mayor",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b4-svg-segunda-victima",
                            "Modelo integral de atención al síndrome de la segunda víctima: tres víctimas, seis etapas de Scott, apoyo RISE/forYOU, revelación abierta y cultura justa.",
                        ),
                        "puntos": [
                            "En el año 2000, el médico Albert Wu acuñó el término «segunda víctima» en un editorial histórico para visibilizar que, ante un error médico o evento adverso inesperado, el profesional involucrado también sufre un trauma emocional agudo que frecuentemente queda oculto tras el silencio y la exigencia de perfección. Lejos de eximir de responsabilidad, reconocerlo permite prevenir deterioro clínico y nuevas fallas evitables.",
                            "La literatura contemporánea distingue tres víctimas interconectadas: la primera víctima es el paciente lesionado y su familia, quienes siempre ocupan el centro prioritario del cuidado y la verdad; la segunda víctima es cualquier trabajador de salud directa o indirectamente involucrado que resulta afectado psicológica, física o profesionalmente; y la tercera víctima es la institución hospitalaria, cuya credibilidad, clima laboral y sustentabilidad operativa también resultan dañados.",
                            "El consorcio internacional ERNST (Vanhaecht y colaboradores, 2022) estableció una definición consensuada aplicable a todas las disciplinas: toda persona que trabaja en atención sanitaria involucrada directa o indirectamente en un evento adverso no previsto, error involuntario o daño al paciente que resulta afectada negativamente por dicho suceso. Esta definición incluye enfermeras, anestesiólogos, internos, instrumentistas y cirujanos.",
                            "Las encuestas hospitalarias revelan que hasta el 50 % de los médicos —y una proporción aún mayor en especialidades quirúrgicas y cuidados críticos— experimentan al menos un episodio significativo de síndrome de segunda víctima durante su carrera. Los residentes en formación son particularmente vulnerables debido a su alta exposición clínica, menor autonomía, fatiga acumulada, miedo al juicio jerárquico y escasez de redes institucionales de contención.",
                        ],
                    },
                    {
                        "titulo": "Las seis etapas de recuperación emocional según Scott (2009)",
                        "rotulos": [
                            "Etapas 1–2: caos e intrusión",
                            "Etapa 3: restaurar integridad",
                            "Etapa 4: soportar la inquisición",
                            "Etapas 5–6: apoyo y desenlace",
                        ],
                        "puntos": [
                            "Susan Scott y colaboradores describieron en 2009 la historia natural de recuperación emocional de la segunda víctima en seis etapas predecibles. La etapa 1 (caos y respuesta al accidente) irrumpe de forma aguda con confusión, incredulidad, palpitaciones, bloqueos mentales y necesidad simultánea de seguir atendiendo al paciente. La etapa 2 (reflexiones intrusivas) consiste en revivir mentalmente la escena una y otra vez con dudas lacerantes y culpa.",
                            "En la etapa 3 (restaurar la integridad personal), el profesional se pregunta cómo reaccionarán sus colegas, jefes y pacientes, buscando consuelo en alguien de confianza y temiendo perder su identidad profesional o ser etiquetado permanentemente como incompetente. La falta de apoyo empático en este momento impulsa el aislamiento social, la vergüenza tóxica y la desconfianza hacia el entorno hospitalario.",
                            "La etapa 4 (soportar la inquisición) coincide con reportes formales, sesiones de morbimortalidad, auditorías administrativas o eventuales reclamos legales. Si estas instancias adoptan un tono acusatorio en lugar de analítico, intensifican el miedo, la hipervigilancia y la medicina defensiva. Paralelamente, en la etapa 5 (obtención de primeros auxilios emocionales), el afectado busca apoyo confidencial —idealmente de pares capacitados— que valide sus emociones sin juzgar.",
                            "Finalmente, la etapa 6 (seguir adelante) conduce a tres trayectorias posibles: abandonar (dejar la especialidad, el hospital o la medicina por daño psicológico persistente), sobrevivir (continuar trabajando en piloto automático con ansiedad crónica y tristeza residual) o prosperar (integrar el aprendizaje del evento, recuperar sentido vocacional e impulsar mejoras sistémicas para proteger a futuros pacientes).",
                        ],
                        "ejercicio": {
                            "pregunta": "Tres días después de una lesión vascular fatal en quirófano, una residente repite mentalmente el corte cada noche sin poder dormir y teme entrar a pase de visita por creer que todos la señalan como incapaz. ¿En qué etapas de Scott se encuentra y qué desenlace deseamos prevenir?",
                            "respuesta": "Transita entre la etapa 2 (reflexiones intrusivas) y la etapa 3 (restaurar la integridad personal); intervenir ahora con apoyo entre pares previene que evolucione hacia sobrevivir con trauma crónico o abandonar la profesión.",
                        },
                    },
                    {
                        "titulo": "Impacto en seguridad del paciente, agotamiento y prevención del suicidio médico",
                        "rotulos": [
                            "Círculo vicioso con seguridad",
                            "Síntomas físicos y conductuales",
                            "Riesgo de agotamiento y suicidio",
                            "Señales de alarma psiquiátrica",
                        ],
                        "puntos": [
                            "Un profesional emocionalmente desbordado tras un evento adverso sufre deterioro transitorio en memoria de trabajo, atención sostenida y toma de decisiones complejas, lo que eleva paradójicamente el riesgo de cometer un segundo error durante la misma guardia o los días siguientes. Cuidar a la segunda víctima no constituye complacencia sentimental, sino una intervención directa de seguridad para los siguientes pacientes.",
                            "Las manifestaciones agudas abarcan insomnio, pesadillas, náusea, hipertensión, fatiga intensa, hipervigilancia en quirófano, evitación de casos complejos, irritabilidad con familiares o equipo y consumo problemático de alcohol, sedantes u otras sustancias. Sin contención oportuna, estos síntomas pueden cronificarse hacia trastorno de estrés postraumático, depresión mayor o despersonalización severa en pocas semanas.",
                            "Diversos estudios vinculan el trauma no resuelto de la segunda víctima con agotamiento profesional grave, abandono prematuro de residencias quirúrgicas y un riesgo trágicamente elevado de ideación y conducta suicida en médicos, cuya tasa supera históricamente la de la población general. El estigma del «cirujano invulnerable» impide pedir ayuda psiquiátrica por temor infundado a perder la licencia o el respeto jerárquico.",
                            "Todo jefe de residentes y docente debe reconocer banderas de alarma urgentes: expresiones de desesperanza o inutilidad total, aislamiento súbito, despedidas sutiles, cambios drásticos en desempeño o ausencias injustificadas. En esos casos no basta una charla breve de pasillo; corresponde garantizar descanso inmediato, retirar temporalmente tareas de alto riesgo si comprometen seguridad y conectar confidencialmente con salud mental especializada.",
                        ],
                    },
                    {
                        "titulo": "Primeros auxilios emocionales entre pares: programas RISE y forYOU",
                        "rotulos": [
                            "Modelo forYOU en tres niveles",
                            "Programa RISE de Johns Hopkins",
                            "Escucha empática sin juzgar",
                            "Pausa operativa y relevo seguro",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b4-seguridad-acr-amfe",
                            "Integración de cultura de seguridad, análisis causa raíz no punitivo y sistemas de aprendizaje organizacional para prevenir recurrencia de eventos adversos graves.",
                        ),
                        "puntos": [
                            "Los programas institucionales más exitosos del mundo demuestran que el apoyo más aceptado y efectivo proviene inicialmente de colegas capacitados que comprenden la realidad clínica. El modelo forYOU de la Universidad de Missouri (liderado por Susan Scott) organiza el respaldo en tres niveles escalonados: nivel 1 (consuelo inmediato en la propia unidad), nivel 2 (pares entrenados que brindan soporte y acompañan en auditorías) y nivel 3 (derivación expedita a salud mental o asesoría especializada).",
                            "El programa RISE (Resilience in Stressful Events) implementado en el Hospital Johns Hopkins por Edrees y colaboradores opera mediante guardias telefónicas confidenciales las 24 horas atendidas por pares voluntarios entrenados en primeros auxilios psicológicos. Sus resultados evidencian alta satisfacción, mejora percibida de resiliencia clínica, reducción del ausentismo y un retorno positivo para la cultura institucional de seguridad.",
                            "La escucha de primeros auxilios emocionales evita frases invalidantes como «tienes que endurecerte», «así es la cirugía» o «a mí me pasó algo peor». En su lugar valida el impacto humano, recuerda con discreción el carácter confidencial de la charla, escucha sin interrogar como fiscal ni interrumpir, normaliza las respuestas agudas de estrés y ofrece acompañamiento práctico para las siguientes 24 a 72 horas.",
                            "En el aspecto operativo inmediato tras una catástrofe en quirófano, el líder quirúrgico o jefe de servicio debe valorar si el profesional involucrado está en condiciones seguras de continuar operando el siguiente caso. Ofrecer un relevo temporal digno —presentándolo como estándar de cuidado y nunca como castigo— protege simultáneamente la salud emocional del cirujano y la seguridad del siguiente paciente en sala.",
                        ],
                    },
                    {
                        "titulo": "Comunicación honesta con la familia: revelación abierta sin culpar",
                        "rotulos": [
                            "Imperativo ético y confianza",
                            "Preparación previa del encuentro",
                            "Estructura de revelación abierta",
                            "Lo que debe evitarse al informar",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-bioetica-futilidad-dilemas",
                            "Principios bioéticos de honestidad, no maleficencia, beneficencia, justicia y comunicación compasiva con familias ante complicaciones catastróficas.",
                        ),
                        "puntos": [
                            "La revelación abierta y oportuna (open disclosure) tras un evento adverso o complicación grave constituye un deber bioético innegociable y el pilar para preservar la confianza de la primera víctima. Las familias suelen tolerar la incertidumbre humana mucho mejor que la evasión, las medias verdades o el silencio repentino; de hecho, numerosos litigios nacen precisamente del enojo por sentirse engañados o abandonados.",
                            "Antes de conversar con la familia conviene preparar brevemente al equipo en un espacio privado: unificar los hechos objetivos conocidos sin especular sobre causas no confirmadas, definir quién liderará la entrevista (preferentemente el médico tratante sénior junto con apoyo institucional si procede), garantizar un lugar tranquilo, asientos suficientes y tiempo real sin interrupciones de localizadores ni teléfonos.",
                            "La comunicación sigue una estructura clara y humana: describir con lenguaje sencillo lo ocurrido y el estado clínico actual, expresar empatía sincera y pesar por el daño o sufrimiento vivido, explicar qué medidas inmediatas se toman para cuidar al paciente, comprometerse a investigar a fondo qué falló y mantener citas de seguimiento concretas. Cuando existe error confirmado, una disculpa honesta y transparente humaniza la relación.",
                            "Debe evitarse terminantemente usar jerga críptica para ocultar el hecho, ponerse a la defensiva, prometer certezas que no existen, culpabilizar frente a la familia a enfermería, anestesia o residentes («fue culpa del interno»), ni alterar o maquillar el expediente clínico. La honestidad clínica serena acompañada de presencia continua dignifica tanto a la familia como al equipo quirúrgico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la entrevista con la familia de un paciente que sufrió una perforación duodenal inadvertida, un compañero sugiere decir simplemente «son complicaciones impredecibles del destino» y culpar en privado a la falta de tiempo de enfermería. ¿Por qué ambas actitudes son erróneas?",
                            "respuesta": "Ocultar la naturaleza real del evento destruye la confianza ética y suele precipitar demandas; culpar a un colega destruye la cohesión del equipo e impide corregir fallas del sistema. Corresponde explicar los hechos con sencillez, expresar pesar sincero, detallar el rescate y comprometerse a revisar el proceso.",
                        },
                    },
                    {
                        "titulo": "Análisis causa raíz no punitivo (cultura justa) y respaldo legal institucional",
                        "rotulos": [
                            "Enfoque de sistemas (Reason 2000)",
                            "Cultura justa: tres conductas",
                            "Sesiones de morbimortalidad sanas",
                            "Respaldo jurídico y administrativo",
                        ],
                        "puntos": [
                            "James Reason (2000) transformó la seguridad clínica al diferenciar el enfoque centrado en la persona —que busca culpables individuales mediante vergüenza y castigo— del enfoque sistémico, que asume que los humanos erramos y diseña barreras, listas de verificación y redundancias para atrapar errores antes del daño. El análisis causa raíz pregunta cómo y por qué fallaron las defensas institucionales, nunca «a quién castigar».",
                            "La cultura justa no significa impunidad total, sino equidad analítica clara al distinguir tres categorías conductuales: el error humano involuntario (desliz o equivocación en quien actuó de buena fe, que requiere consuelo y rediseño de procesos), la conducta de riesgo (tomar atajos normalizados por presión de tiempo, que exige asesoría y corrección sistémica) y la conducta temeraria consciente (violar deliberadamente normas sabiendo el daño grave, que amerita rendición de cuentas).",
                            "En las sesiones de morbimortalidad quirúrgica, el residente mayor debe modelar un lenguaje riguroso pero respetuoso: exponer hechos verificables, revisar factores latentes como fatiga, traspasos incompletos, equipamiento o falta de supervisión, y extraer acciones concretas medibles. Prohibir la humillación pública garantiza que los equipos reporten incidentes precoces y aprendan colectivamente en lugar de ocultar fallas peligrosas.",
                            "Finalmente, el acompañamiento institucional exige respaldo jurídico responsable y oportuno: notificar sin demora al área de gestión de riesgos y seguros, orientar al cirujano sobre documentación objetiva y preservación íntegra del expediente, evitar declaraciones impulsivas no verificadas y mantener apoyo psicológico mientras dure cualquier proceso legal, pues el estrés del litigio prolongado reactiva severamente la herida emocional de la segunda víctima.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la sesión de morbimortalidad por una retención inadvertida de compresa tras cirugía de emergencia nocturna, un asistente pide sancionar públicamente al residente de guardia. Bajo cultura justa, ¿cómo orientas el análisis?",
                            "respuesta": "Diferenciando error humano involuntario o conducta de riesgo sistémica de violación temeraria; revisas fallas de barrera (conteo, fatiga, iluminación, cambio de turno), rediseñas la lista de verificación y aseguras apoyo psicológico y jurídico responsable sin humillación pública.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Modelo de respuesta integral tras un evento adverso quirúrgico grave",
                    "columnas": ["Pilar de respuesta", "Acción prioritaria", "Responsable principal", "Meta protectora"],
                    "filas": [
                        ["Primera víctima (paciente/familia)", "Cuidado clínico urgente y revelación abierta honesta", "Cirujano tratante + equipo sénior", "Seguridad clínica, verdad y confianza ética"],
                        ["Segunda víctima (profesional)", "Primeros auxilios emocionales (RISE / forYOU)", "Pares capacitados + jefe de servicio", "Validar impacto, prevenir culpa tóxica y suicidio"],
                        ["Operación y guardia inmediata", "Evaluar relevo digno temporal de casos críticos", "Jefe de guardia / dirección médica", "Evitar segundo error por deterioro cognitivo"],
                        ["Análisis causa raíz", "Revisión sistémica no punitiva (cultura justa)", "Comité calidad + morbimortalidad", "Detectar barreras fallidas sin humillación"],
                        ["Respaldo jurídico institucional", "Gestión de riesgos y acompañamiento en proceso", "Área legal + dirección clínica", "Documentación íntegra y soporte ante litigio"],
                    ],
                },
                "banderas_rojas": [
                    "Minimizar el sufrimiento emocional del equipo con frases como «si te afecta no sirves para cirujano» o «aquí nadie llora».",
                    "Permitir que un cirujano visiblemente conmocionado tras una catástrofe opere inmediatamente otro caso complejo sin evaluar relevo.",
                    "Ocultar hechos objetivos a la familia, usar excusas evasivas o culpar públicamente a enfermería, anestesia o residentes.",
                    "Convertir la sesión de morbimortalidad en un juicio público humillante que fomenta el ocultamiento futuro de complicaciones.",
                    "Ignorar señales de desesperanza, insomnio severo, abuso de sustancias o ideación suicida en un residente involucrado en un evento grave.",
                ],
                "perlas": [
                    "Toda complicación grave deja tres víctimas: el paciente y su familia (primera), el personal afectado (segunda) y la institución (tercera).",
                    "Las seis etapas de Scott (caos, intrusión, integridad, inquisición, primeros auxilios y desenlace) explican por qué intervenir pronto orienta hacia prosperar.",
                    "La escucha empática confidencial entre pares (modelos RISE y forYOU) reduce agotamiento, despersonalización y errores en cascada en la siguiente guardia.",
                    "La revelación abierta y compasiva con la familia es un deber bioético que preserva la confianza y disminuye conflictos nacidos del ocultamiento.",
                    "La cultura justa de Reason distingue error humano involuntario, conducta de riesgo y conducta temeraria, evitando tanto la impunidad como la cacería de brujas.",
                    "Cuidar al cirujano herido y respaldarlo éticamente en lo legal no debilita la exigencia quirúrgica: salva futuros pacientes y forma mejores líderes.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque cuatro mirando al ser humano que sostiene el bisturí. En este último tema abordaremos el síndrome de la segunda víctima, las seis etapas de recuperación emocional, los programas de apoyo entre pares, la revelación honesta a la familia y la construcción de una verdadera cultura justa.",
                "puentes": [
                    "Empecemos definiendo el origen del concepto en Wu, la ampliación europea ERNST y quiénes son las tres víctimas.",
                    "Recorramos las seis etapas emocionales descritas por Susan Scott y los tres desenlaces posibles: abandonar, sobrevivir o prosperar.",
                    "Analicemos cómo el dolor no atendido deteriora la seguridad de los siguientes pacientes y eleva el riesgo de agotamiento y suicidio médico.",
                    "Conozcamos la arquitectura práctica de primeros auxilios entre pares con los programas RISE y forYOU.",
                    "Revisemos cómo conducir con serenidad y transparencia una conversación de revelación abierta con la familia sin culpar a colegas.",
                    "Cerremos integrando el análisis causa raíz no punitivo en cultura justa y el respaldo jurídico responsable de la institución.",
                ],
                "cierre": "Cuando un colega sufra una catástrofe quirúrgica, no le des silencio ni reproche: valida su dolor, protege al siguiente paciente, habla con la verdad a la familia y convierte la herida en mejora sistémica.",
            },
            "tarjetas": [
                card("¿Quién acuñó el término «segunda víctima» en medicina y en qué publicación histórica (año)?", "Albert W. Wu en el año 2000 en la revista BMJ («Medical error: the second victim»), señalando que el clínico involucrado en un error también sufre trauma emocional agudo y necesita ayuda."),
                card("¿Quiénes constituyen la primera, segunda y tercera víctima ante un evento adverso grave?", "Primera: el paciente y su familia; segunda: los profesionales de salud afectados directa o indirectamente; tercera: la institución hospitalaria y su clima organizacional y credibilidad."),
                card("¿Qué aportó la definición consensuada del consorcio europeo ERNST (Vanhaecht et al., 2022)?", "Amplió y estandarizó que cualquier trabajador sanitario directa o indirectamente involucrado en un evento adverso imprevisto, error involuntario o daño puede resultar victimizado y negativamente afectado."),
                card("¿Cuáles son las primeras tres etapas de recuperación emocional descritas por Susan Scott (2009)?", "1) Caos y respuesta al accidente; 2) Reflexiones intrusivas; 3) Restauración de la integridad personal (temor al juicio de colegas y pérdida de confianza)."),
                card("¿Cuáles son las últimas tres etapas de Scott (2009) y las tres trayectorias finales posibles?", "4) Soportar la inquisición; 5) Obtención de primeros auxilios emocionales; 6) Seguir adelante, que puede derivar en abandonar la profesión, sobrevivir con secuela o prosperar."),
                card("¿Por qué el síndrome de la segunda víctima representa también un riesgo directo para la seguridad de los siguientes pacientes?", "Porque el estrés agudo deteriora temporalmente memoria de trabajo, concentración y juicio técnico, elevando el riesgo de errores en cascada en la misma guardia o días posteriores."),
                card("¿Qué tres niveles conforman el modelo institucional de apoyo forYOU de la Universidad de Missouri?", "Nivel 1: consuelo y apoyo local inmediato en la unidad; nivel 2: pares capacitados dedicados a soporte emocional y acompañamiento; nivel 3: derivación expedita a profesionales de salud mental o consejería."),
                card("¿Qué caracteriza al programa RISE (Resilience in Stressful Events) del Hospital Johns Hopkins?", "Servicio confidencial disponible 24/7 donde pares entrenados brindan primeros auxilios emocionales rápidos tras eventos estresantes o adversos, fortaleciendo resiliencia y seguridad."),
                card("¿Cuáles son los elementos centrales de una revelación abierta (open disclosure) adecuada a la familia?", "Descripción clara y veraz de los hechos, expresión sincera de pesar y empatía, plan inmediato de cuidado y rescate, compromiso de investigación y seguimiento continuo sin culpar colegas ni ocultar información."),
                card("¿Qué distingue al enfoque sistémico frente al enfoque personal del error según James Reason (2000)?", "El enfoque personal busca culpables individuales y castigo; el sistémico reconoce la falibilidad humana y diseña barreras, listas y redundancias institucionales para atrapar errores antes del daño."),
                card("¿Qué tres categorías conductuales separa la «cultura justa» al evaluar un incidente adverso?", "Error humano involuntario (consuelo y rediseño), conducta de riesgo por atajos normalizados (entrenamiento y corrección de proceso) y conducta temeraria consciente (rendición de cuentas proporcional)."),
                card("¿Qué papel desempeña el respaldo legal institucional responsable en un evento adverso grave?", "Activar gestión de riesgos oportunamente, orientar sobre documentación objetiva e íntegra del expediente, evitar declaraciones impulsivas y sostener el cuidado emocional durante eventuales procesos legales."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Según la clasificación clásica de impacto ante un evento adverso quirúrgico severo, ¿a quién corresponde el término «tercera víctima»?",
                    [
                        ("Al paciente que sufrió la complicación quirúrgica directa", False, "El paciente y su familia son siempre la primera víctima."),
                        ("Al cirujano o enfermera traumatizados por participar en el evento", False, "El personal involucrado representa la segunda víctima."),
                        ("A la institución hospitalaria afectada en su credibilidad, cultura, retención de talento y sustentabilidad", True, "Exacto: el evento también daña la confianza pública, el clima laboral y los recursos organizacionales."),
                        ("Al fabricante de las suturas aunque no existiera defecto técnico", False, "No forma parte de la tríada clásica de víctimas clínicas."),
                    ],
                ),
                preg(
                    2,
                    "Una residente de cuarto año involucrada en una muerte intraoperatoria inesperada acude a la sesión de morbimortalidad temblando y anticipando un juicio acusatorio. Según Scott (2009), ¿en qué etapa se halla?",
                    [
                        ("Etapa 6: prosperar", False, "Prosperar ocurre al final tras integrar el aprendizaje y recuperar propósito."),
                        ("Etapa 4: soportar la inquisición", True, "Exacto: la investigación formal o revisión institucional reactiva angustia intensa si carece de cultura justa."),
                        ("Etapa 1: caos inicial del primer minuto", False, "La etapa 1 acontece inmediatamente al descubrir el evento en el acto."),
                        ("Etapa de negación legal permanente", False, "No corresponde a las seis etapas descritas por Scott."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de las siguientes frases ejemplifica primeros auxilios emocionales apropiados entre pares tras una complicación grave?",
                    [
                        ("«Esto fue tu culpa por operar lento; aprende a aguantarte en silencio»", False, "Aumenta culpa tóxica, aislamiento y riesgo de depresión o suicidio."),
                        ("«No se lo digas a nadie ni pidas relevo aunque no puedas concentrarte»", False, "Pone en peligro la vida del siguiente paciente y cronifica el trauma."),
                        ("«Mejor abandona la cirugía antes de que vuelvas a equivocarte»", False, "Emite un veredicto cruel que empuja injustamente al desenlace de abandonar."),
                        ("«Estoy aquí para escucharte de forma confidencial sin juzgarte; lo que sientes es una respuesta humana comprensible y te acompañaremos en los próximos pasos»", True, "Correcto: valida la emoción, ofrece confidencialidad y rompe el aislamiento de forma segura."),
                    ],
                ),
                preg(
                    4,
                    "¿Qué objetivo cumple ofrecer un relevo temporal digno al cirujano visiblemente conmocionado justo después de un evento catastrófico?",
                    [
                        ("Castigarlo públicamente quitándole casos electivos por seis meses", False, "El relevo temporal protector nunca debe emplearse como castigo humillante."),
                        ("Ocultar el incidente para evitar que otros servicios se enteren", False, "Contraviene la transparencia y la cultura de seguridad."),
                        ("Proteger simultáneamente la estabilidad emocional del profesional y la seguridad del siguiente paciente evitando errores en cascada", True, "Exacto: reconoce el impacto cognitivo agudo y actúa preventivamente en favor de ambos."),
                        ("Confirmar culpabilidad legal antes de iniciar el análisis causa raíz", False, "El relevo es una medida humana y clínica, no un dictamen jurídico."),
                    ],
                ),
                preg(
                    5,
                    "Al conducir una revelación abierta (open disclosure) con la familia tras una lesión intestinal inadvertida, ¿cuál conducta resulta éticamente correcta?",
                    [
                        ("Explicar los hechos objetivos con lenguaje sencillo, expresar pesar sincero, detallar el rescate clínico y mantener seguimiento cercano sin culpar a colegas", True, "Exacto: fortalece la confianza ética, dignifica a la familia y previene conflictos nacidos de la evasión."),
                        ("Inventar una causa anatómica falsa para evitar que hagan preguntas", False, "Falta grave a la bioética médica y a la integridad documental."),
                        ("Culpabilizar abiertamente al residente más joven frente a los familiares", False, "Destruye al equipo e ignora las causas sistémicas reales."),
                        ("Evitar ver a la familia durante toda la hospitalización hasta que llegue el alta", False, "El abandono comunicativo es una de las mayores fuentes de sufrimiento y litigio."),
                    ],
                ),
                preg(
                    6,
                    "Bajo los principios de cultura justa derivados del trabajo de James Reason (2000), ¿cómo debe abordarse un error humano involuntario cometido por un profesional que actuó de buena fe siguiendo las normas?",
                    [
                        ("Consuelo y apoyo emocional junto con revisión sistémica para rediseñar barreras y prevenir que el error se repita", True, "Correcto: reserva la rendición de cuentas punitiva para conductas temerarias conscientes, no para fallos humanos honestos."),
                        ("Expulsión inmediata y exposición pública del nombre en cartelera hospitalaria", False, "Promueve el silencio, ocultamiento de riesgos y pérdida de talento."),
                        ("Ignorar completamente el evento sin investigar ni documentar nada", False, "Impide aprender y deja abiertas las mismas trampas del sistema."),
                        ("Aplicar la misma sanción penal que ante una violación dolosa deliberada", False, "Confunde error humano honesto con imprudencia temeraria, destruyendo la justicia organizacional."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál característica define con mayor precisión al programa RISE (Resilience in Stressful Events) implementado en Johns Hopkins?",
                    [
                        ("Un comité disciplinario que impone multas salariales tras cada complicación", False, "RISE es estrictamente de soporte, no punitivo ni disciplinario."),
                        ("Un servicio confidencial 24/7 de primeros auxilios emocionales brindado por pares capacitados para personal afectado por eventos estresantes", True, "Exacto: demostrado por Edrees et al. (2016) como modelo reproducible y costo-efectivo de apoyo."),
                        ("Un programa de terapia farmacológica obligatoria previa a obtener la cédula", False, "Incorrecto: el soporte es voluntario, confidencial y no farmacológico en primera línea."),
                        ("Un bufete externo encargado únicamente de demandar a proveedores médicos", False, "No tiene relación con la naturaleza clínica de RISE."),
                    ],
                ),
                preg(
                    8,
                    "Un colega cirujano que atravesó un reclamo médico expresa desesperanza absoluta, regala objetos personales del casillero y afirma que el servicio «estaría mejor sin él». ¿Qué acción es prioritaria?",
                    [
                        ("Decirle que duerma una siesta y no comentarlo con nadie para no incomodar", False, "Subestima señales de riesgo suicida inminente."),
                        ("Asignarle doble guardia nocturna para distraer su mente del reclamo", False, "Aumenta agotamiento, acceso a estrés agudo y riesgo fatal."),
                        ("Esperar a la próxima sesión mensual de morbimortalidad para preguntarle cómo sigue", False, "La espera pasiva puede resultar fatal."),
                        ("Acompañarlo de inmediato sin dejarlo solo, validar su crisis, proteger su seguridad retirándolo de guardias de riesgo y activar atención confidencial urgente de salud mental", True, "Correcto: son banderas rojas de riesgo suicida que exigen intervención humana inmediata y especializada."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Liderazgo humano y cultura justa tras evento adverso fatal",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Como jefe de residentes, una compañera te cuenta llorando que durante una guardia nocturna difícil un paciente falleció tras una complicación grave por confusión en el traspaso. Ella no puede parar de revivir la escena y le toca entrar a otra cirugía compleja en 30 minutos. ¿Cuál es tu primera acción?",
                        "opciones": [
                            {"t": "Decirle que «los cirujanos de verdad no lloran» y mandarla sola a la siguiente operación", "ok": False, "ir": "n1", "fb": "Aumenta el trauma emocional y expone al siguiente paciente a un segundo error en cascada."},
                            {"t": "Brindar escucha empática confidencial de primeros auxilios (tipo RISE/forYOU), gestionar un relevo temporal digno para la siguiente cirugía y acompañarla en las siguientes horas", "ok": True, "ir": "n2", "fb": "Liderazgo clínico ejemplar: proteges a la segunda víctima y cuidas activamente la seguridad del próximo paciente."},
                            {"t": "Publicar su nombre en el grupo de mensajería para advertir a todos", "ok": False, "ir": "n1", "fb": "Humillación tóxica que viola confidencialidad y destruye la cultura justa."},
                        ],
                    },
                    "n2": {
                        "texto": "Llega la familia solicitando explicaciones y el equipo se prepara para la conversación. ¿Cómo orientas el encuentro de revelación abierta junto al médico tratante sénior?",
                        "opciones": [
                            {"t": "Evitar hablar con la familia y sugerir que lean el expediente cuando salgan", "ok": False, "ir": "n2", "fb": "El abandono comunicativo rompe la ética médica y multiplica el conflicto legal."},
                            {"t": "Preparar los hechos verificables, conversar en lugar privado con empatía sincera, explicar con claridad lo ocurrido y los pasos de investigación sin culpar colegas ni ocultar información", "ok": True, "ir": "n3", "fb": "Conducta ética impecable: honras a la primera víctima con verdad y respeto humano."},
                            {"t": "Culpar públicamente al residente de primer año por el traspaso fallido", "ok": False, "ir": "n2", "fb": "Rompe la confianza del equipo e ignora fallas estructurales de entrega de guardia."},
                        ],
                    },
                    "n3": {
                        "texto": "Dos semanas después conduces la sesión de morbimortalidad y gestionas el respaldo con dirección y área legal. ¿Qué enfoque guía el cierre del caso?",
                        "opciones": [
                            {"t": "Realizar análisis causa raíz sistémico bajo cultura justa para rediseñar el protocolo de entrega de guardia, mantener confidencialidad y asegurar apoyo jurídico y psicológico continuo a los involucrados", "ok": True, "ir": "fin", "fb": "Excelencia total R4: transformas un evento doloroso en aprendizaje estructural seguro para el hospital y recuperación digna hacia prosperar."},
                            {"t": "Exigir sanción ejemplar individual sin revisar el sistema de traspasos del servicio", "ok": False, "ir": "n3", "fb": "Mantiene intacta la falla sistémica para el próximo residente en guardia."},
                            {"t": "Borrar notas del expediente y prohibir volver a mencionar el caso", "ok": False, "ir": "n3", "fb": "Ilegal, antiético y peligroso para la seguridad futura del paciente."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Has completado el Bloque 4 de Cirugía General R4. Integraste la máxima pericia de rescate técnico —fuga séptica, lesiones mayores, hemorragia masiva y abdomen catastrófico— con la madurez humana del liderazgo en cultura justa.",
                    },
                },
            },
            "guias": [
                {"nombre": "Wu — Medical Error: The Second Victim (BMJ)", "anio": 2000, "url": "https://doi.org/10.1136/bmj.320.7237.726"},
                {"nombre": "Scott et al. — Natural History of Recovery for the Second Victim", "anio": 2009, "url": "https://doi.org/10.1136/qshc.2009.032870"},
                {"nombre": "Edrees et al. — Implementing the RISE Second Victim Programme (Johns Hopkins)", "anio": 2016, "url": "https://doi.org/10.1136/bmjopen-2016-011708"},
                {"nombre": "Vanhaecht et al. / ERNST — Consensus Definition of Second Victim", "anio": 2022, "url": "https://doi.org/10.3390/ijerph192416869"},
                {"nombre": "Reason — Human Error: Models and Management (BMJ)", "anio": 2000, "url": "https://doi.org/10.1136/bmj.320.7237.768"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(4, build_lessons(), anio="R4")
