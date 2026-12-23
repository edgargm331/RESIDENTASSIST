"""Generador de Cirugía General R4 Bloque 1: Cirugía Oncológica y Reconstructiva de Alta Complejidad.
Produce apps/study/galeria/cx-r4-b1.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,880–2,050 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r4-b1-svg-hipec-citorreduccion",
        "Cirugía citorreductora e HIPEC",
        "PCI 0–39 (13 regiones) · CC-0/1/2/3 · Selección histológica · Perfusión 41–43 °C · Rescate",
        [
            (
                "ESTADIFICACIÓN PCI",
                "Índice peritoneal de 13 regiones (0 a 39)",
                "Regiones 0–8 abdominopélvicas más 9–12 en intestino delgado. Tamaño LS-0 a LS-3; laparoscopía diagnóstica evalúa resecabilidad.",
            ),
            (
                "META CC-0 / CC-1",
                "Citorreducción completa según Sugarbaker",
                "CC-0 sin residuo visible; CC-1 <=2.5 mm; CC-2 hasta 2.5 cm; CC-3 >2.5 cm. Colon y gástrico exigen CC-0 estricta.",
            ),
            (
                "HISTOLOGÍA Y ENSAYOS",
                "Pseudomixoma, mesotelioma, OVHIPEC-1 y PRODIGE 7",
                "Estándar en pseudomixoma y mesotelioma epitelioide. Ovario estadio III: cisplatino (OVHIPEC-1). Colon: matiz pos-PRODIGE 7.",
            ),
            (
                "PERFUSIÓN Y RESCATE",
                "Hipertermia 41–43 °C y vigilancia de toxicidad",
                "Abierta (coliseo) vs cerrada con mitomicina C o cisplatino (+ tiosulfato). Vigilar fístulas, nefrotóxicos y mielosupresión.",
            ),
        ],
        nota="La cirugía citorreductora completa en centro de alto volumen determina la supervivencia a largo plazo.",
    )
    write_clinical_svg(
        "cx-r4-b1-svg-exenteracion-pelvica",
        "Exenteración pélvica y salvamento oncológico",
        "Compartimentos pélvicos · RM y PET-TC · Resección en bloque R0 · Bricker y VRAM/gracilis",
        [
            (
                "MAPA ANATÓMICO",
                "Cinco compartimentos y extensión más allá del TME",
                "Anterior, central, posterior, lateral e infralevador. RM pélvica de alta resolución y PET-TC definen planos fasciales y metástasis.",
            ),
            (
                "SELECCIÓN R0",
                "Límites absolutos y relativos de resecabilidad",
                "Contraindicación absoluta: ciática alta S1 bilateral o ilíacos externos bilaterales irresecables. Meta invariable: margen R0.",
            ),
            (
                "RESECCIÓN EN BLOQUE",
                "Exenteración total, sacrectomía y control vascular",
                "Sacrectomía distal (S3 o inferior) preserva estabilidad y raíces S2; invasión ilíaca externa unilateral puede reconstruirse.",
            ),
            (
                "RECONSTRUCCIÓN",
                "Conducto ileal de Bricker y colgajos perineales",
                "Bricker es la derivación urinaria más segura en pelvis irradiada. VRAM, gracilis o glúteo rellenan el vacío y previenen sepsis.",
            ),
        ],
        nota="Según PelvEx, obtener margen R0 es el principal predictor independiente de supervivencia.",
    )
    write_clinical_svg(
        "cx-r4-b1-svg-hpb-vascular-alpps",
        "Cirugía HPB compleja y resección vascular",
        "Artery-first · ISGPS tipos 1–4 · Resección arterial selectiva · Dos tiempos vs ALPPS y LVD",
        [
            (
                "ARTERY-FIRST",
                "Control arterial temprano antes de transecar",
                "Abordaje posterior, medial o inframesocólico de arteria mesentérica superior para asegurar margen R0 antes del punto de no retorno.",
            ),
            (
                "VENOSA ISGPS 1–4",
                "Reconstrucción portal y mesentérica superior",
                "Tipo 1 rafia lateral; tipo 2 parche; tipo 3 anastomosis término-terminal; tipo 4 injerto autólogo, peritoneal o sintético.",
            ),
            (
                "RESECCIÓN ARTERIAL",
                "Criterios estrictos posneoadyuvancia",
                "Exclusiva en respuesta biológica (CA 19-9) en centro experto: Appleby modificado o arteria hepática; SMA solo excepcional.",
            ),
            (
                "FLR Y ALPPS",
                "Dos tiempos, mini-ALPPS y doble embolización LVD",
                "ALPPS acelera hipertrofia (+40–80 % en 7–14 días, LIGRO). Mini-ALPPS y LVD reducen morbimortalidad frente al ALPPS clásico.",
            ),
        ],
        nota="Evitar prótesis sintéticas ante contaminación; preferir autólogo o peritoneal y vigilar permeabilidad.",
    )
    write_clinical_svg(
        "cx-r4-b1-svg-endocrina-reoperaciones",
        "Cirugía endocrina compleja y reoperaciones",
        "Mapeo y laringoscopía · Abordaje lateral · IONM y algoritmo LOS · 4D-TC, PET-colina y PTH",
        [
            (
                "ESTUDIO PREVIO",
                "USG, biomarcadores, imagen y laringoscopía",
                "Tiroglobulina o calcitonina, USG de compartimentos I–VII, TC/PET según avidez y nasofibrolaringoscopía obligatoria preoperatoria.",
            ),
            (
                "BACK-DOOR LATERAL",
                "Abordaje entre ECM y músculos pretiroideos",
                "Entrar por plano lateral virgen junto a la vaina carotídea evita la cicatriz fibrosa y permite hallar vago y recurrente con seguridad.",
            ),
            (
                "IONM Y LOS",
                "Secuencia V1-R1-R2-V2 y tiroidectomía en dos tiempos",
                "Pérdida de señal tipo 1 (focal) o tipo 2 (global): detener el lado contralateral para evitar parálisis bilateral de cuerdas vocales.",
            ),
            (
                "PARATIROIDES",
                "Localización concordante, Miami y criopreservación",
                "4D-TC, sestamibi SPECT/TC, PET 18F-colina o muestreo venoso. PTH a 10 min >=50 % (Miami); autotrasplante si riesgo de hipocalcemia.",
            ),
        ],
        nota="Ante pérdida de señal confirmada en el primer lado, diferir la resección contralateral salva la vía aérea.",
    )
    write_clinical_svg(
        "cx-r4-b1-svg-cirugia-paliativa",
        "Cirugía paliativa oncológica",
        "Triángulo paliativo · Tracto de salida gástrico · Ictericia · Obstrucción maligna · Paliativos",
        [
            (
                "PROPORCIONALIDAD",
                "ECOG, expectativa de vida y meta sintomática",
                "Alivio del síntoma por encima de la curación: nunca ofrecer una cirugía cuya recuperación supere la sobrevida restante del paciente.",
            ),
            (
                "SALIDA GÁSTRICA",
                "Gastroyeyunostomía, prótesis duodenal y EUS-GE",
                "Stent metálico si vida <2–3 meses o ECOG 2–3; gastroyeyunostomía en >2–3 meses ECOG 0–1; EUS-GE une rapidez y durabilidad.",
            ),
            (
                "VÍA BILIAR Y MBO",
                "Prótesis biliar, manejo médico y gastrostomía PEG",
                "CPRE/SEMS sobre derivación salvo sobrevida >6 meses. En MBO: dexametasona, butilhioscina, octreótida y venting PEG.",
            ),
            (
                "LÍMITE Y CONFLICTO",
                "Cuándo NO operar y paliativos tempranos",
                "No operar carcinomatosis multinivel, ascitis masiva ni ECOG 3–4. Integrar cuidados paliativos tempranos y plan de voluntades.",
            ),
        ],
        nota="La decisión más sabia en cirugía paliativa es saber exactamente cuándo un procedimiento no aporta alivio.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b1-hipec-citorreduccion",
            "numero": 1,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Cirugía citorreductora y quimioterapia intraperitoneal hipertérmica (HIPEC)",
            "subtitulo": "Índice de carcinomatosis peritoneal (PCI), grado de citorreducción CC-0/CC-1, selección histológica basada en ensayos (PRODIGE 7 y OVHIPEC-1), técnica de perfusión hipertérmica y rescate en centro de alto volumen",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "PCI 0–39 de Sugarbaker en 13 regiones, grados CC-0 a CC-3, selección por histología (pseudomixoma, mesotelioma, colon, ovario, gástrico), coliseo vs. cerrada a 41–43 °C y rescate de morbimortalidad",
            "preguntaInicial": "Un paciente de 54 años con buen estado funcional y metástasis peritoneales aisladas de adenocarcinoma de colon sigmoides presenta un índice de carcinomatosis peritoneal estimado en 12 en laparoscopía, sin afección difusa de intestino delgado: ¿cómo decides si ofrecer cirugía citorreductora completa con o sin quimioterapia intraperitoneal hipertérmica a la luz del ensayo PRODIGE 7, qué meta CC buscas y qué riesgos mayores anticipas?",
            "resumen": {
                "intro": "La carcinomatosis peritoneal dejó de considerarse uniformemente terminal desde la sistematización de las peritonectomías por Sugarbaker y la quimioterapia intraperitoneal hipertérmica (HIPEC). En Cirugía General R4, el dominio real consiste en cuantificar la carga tumoral con precisión, seleccionar únicamente a los pacientes cuya biología tumoral y anatomía permiten una resección completa, ejecutar la perfusión térmica con seguridad y gestionar complicaciones graves en centros especializados de alto volumen.",
                "secciones": [
                    {
                        "titulo": "Índice de carcinomatosis peritoneal (PCI) y grados de citorreducción",
                        "rotulos": [
                            "Trece regiones anatómicas",
                            "Escala de tamaño LS-0 a LS-3",
                            "Grados CC-0 a CC-3",
                            "Laparoscopía de estadificación",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b1-svg-hipec-citorreduccion",
                            "Mapa integrador de PCI en 13 regiones, metas CC-0/CC-1, selección histológica según evidencia y protocolos de perfusión hipertérmica y rescate.",
                        ),
                        "puntos": [
                            "El índice de carcinomatosis peritoneal (PCI) descrito por Sugarbaker divide el abdomen y la pelvis en nueve cuadrantes anatómicos numerados del 0 al 8 (central, cuadrante superior derecho, epigastrio, cuadrante superior izquierdo, flanco izquierdo, fosa ilíaca izquierda, pelvis, fosa ilíaca derecha y flanco derecho) y añade cuatro segmentos del intestino delgado: yeyuno proximal (9), yeyuno distal (10), íleon proximal (11) e íleon distal (12).",
                            "En cada una de las trece regiones se asigna una puntuación según el diámetro del nódulo más grande (lesion size): LS-0 indica ausencia de implantes visibles; LS-1 corresponde a lesiones de hasta 0.5 centímetros; LS-2 abarca nódulos mayores de 0.5 hasta 5 centímetros; y LS-3 señala tumores mayores de 5 centímetros o placas confluentes. La suma produce un puntaje de 0 a 39 que cuantifica la carga peritoneal y orienta la resecabilidad.",
                            "Al finalizar la cirugía citorreductora se determina el grado de completitud de citorreducción (CC): CC-0 significa ausencia total de enfermedad macroscópica visible; CC-1 deja nódulos residuales de hasta 2.5 milímetros, límite máximo penetrable por quimioterapia intraperitoneal; CC-2 implica residuo mayor de 2.5 milímetros hasta 2.5 centímetros; y CC-3 supera los 2.5 centímetros. En histologías agresivas como colon o estómago la única meta aceptable es CC-0.",
                            "Como la tomografía y el PET-TC subestiman frecuentemente los implantes miliares sobre la serosa mesentérica, la laparoscopía diagnóstica de estadificación antes de una laparotomía mayor permite calcular el PCI real, tomar biopsias, evaluar la raíz del mesenterio y abortar procedimientos fútiles en presencia de acortamiento mesentérico, afectación biliar del ligamento hepatoduodenal o extensión masiva de intestino delgado que impediría conservar al menos 150 centímetros funcionales.",
                        ],
                    },
                    {
                        "titulo": "Selección por histología: pseudomixoma, mesotelioma, colon, ovario y gástrico",
                        "rotulos": [
                            "Pseudomixoma y mesotelioma",
                            "Colon y ensayo PRODIGE 7",
                            "Ovario y ensayo OVHIPEC-1",
                            "Gástrico altamente selectivo",
                        ],
                        "puntos": [
                            "En el pseudomixoma peritoneal derivado de neoplasias mucinosas apendiculares (de bajo o alto grado) y en el mesotelioma peritoneal maligno difuso —especialmente su variante epitelioide con bajo índice Ki-67—, la cirugía citorreductora asociada a HIPEC constituye el estándar terapéutico internacional. Incluso con PCI elevado superior a 20, el crecimiento poco invasivo permite lograr CC-0 o CC-1 con supervivencias a cinco años notablemente superiores a la quimioterapia sistémica.",
                            "En metástasis peritoneales de cáncer colorrectal, el ensayo aleatorizado PRODIGE 7 demostró que añadir oxaliplatino hipertérmico durante 30 minutos a 43 °C sobre una cirugía citorreductora óptima no mejoró la supervivencia global (mediana de 41.7 frente a 41.2 meses) y aumentó las complicaciones graves tardías a 60 días. Sin embargo, confirmó la extraordinaria eficacia de la cirugía citorreductora aislada y mostró una señal exploratoria de beneficio en el subgrupo con PCI de 11 a 15.",
                            "Por consiguiente, en origen colorrectal hoy se exige una selección multidisciplinaria estricta: buen estado funcional ECOG 0–1, PCI generalmente menor de 16 a 17 sin progresión durante la quimioterapia sistémica, ausencia de metástasis extraabdominales irresecables y posibilidad real de CC-0. En muchos centros, la adición de HIPEC con mitomicina C prolongada durante 90 minutos se discute caso por caso o dentro de protocolos clínicos controlados.",
                            "En cáncer epitelial de ovario estadio III sometido a quimioterapia neoadyuvante y cirugía citorreductora de intervalo, el ensayo OVHIPEC-1 confirmó —incluso en su seguimiento a 10 años— que la HIPEC con cisplatino 100 mg/m² durante 90 minutos incrementa la supervivencia libre de recurrencia y la supervivencia global sin deteriorar la calidad de vida. En cáncer gástrico, en cambio, la indicación sigue siendo altamente selectiva para PCI muy bajo menor de 6 a 7 con excelente respuesta sistémica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 57 años con cáncer epitelial de ovario estadio III recibió tres ciclos de quimioterapia neoadyuvante con respuesta parcial y acude a cirugía citorreductora de intervalo en la que logras una resección completa sin tumor residual. ¿Qué esquema de HIPEC respalda la evidencia fase III de mayor seguimiento?",
                            "respuesta": "HIPEC intraoperatoria con cisplatino a 100 mg/m² durante 90 minutos entre 40 y 42 °C, acompañada de tiosulfato de sodio intravenoso como nefroprotector, según el protocolo del ensayo OVHIPEC-1 que demostró beneficio sostenido en supervivencia global a 10 años.",
                        },
                    },
                    {
                        "titulo": "Contraindicaciones y preparación preoperatoria multidisciplinaria",
                        "rotulos": [
                            "Criterios de irresecabilidad",
                            "Optimización nutricional y física",
                            "Evaluación renal y cardiopulmonar",
                            "Comité y consentimiento amplio",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Decisión multidisciplinaria en neoplasias de superficie peritoneal integrando biología tumoral, terapias sistémicas y criterios de citorreducción completa.",
                        ),
                        "puntos": [
                            "Las contraindicaciones absolutas incluyen mal estado funcional (ECOG mayor o igual a 2 no reversible), enfermedad metastásica extraabdominal no resecable, progresión tumoral activa bajo quimioterapia sistémica moderna en estirpes agresivas, infiltración extensa de la arteria mesentérica superior o de la tríada portal, obstrucción ureteral bilateral fija y afectación difusa de intestino delgado que genere síndrome de intestino corto tras la resección.",
                            "La preparación preoperatoria exige prehabilitación física estructurada durante varias semanas, cese de tabaquismo, cribado nutricional formal con inmunonutrición o soporte enteral/parenteral si existe desnutrición severa, corrección de anemia ferropénica siguiendo principios de manejo de sangre del paciente y reserva anticipada de hemoderivados y cama en unidad de cuidados intensivos para el posoperatorio inmediato.",
                            "Resulta indispensable documentar función renal basal óptima (depuración de creatinina), reserva hepática, ecocardiograma y capacidad pulmonar, pues la sobrecarga hídrica, la hipertermia sistémica y la absorción parcial de fármacos nefrotóxicos como el cisplatino o mielotóxicos como la mitomicina C someten a un estrés fisiológico intenso que pacientes frágiles no logran compensar.",
                            "El consentimiento informado debe detallar sin eufemismos la magnitud del procedimiento: duración habitual de seis a doce horas, posibilidad de esplenectomía (con vacunación previa contra gérmenes encapsulados), múltiples anastomosis digestivas, eventual colostomía o ileostomía temporal, riesgo de fuga o fístula, toxicidad hematológica o renal, estancia prolongada en terapia intensiva y probabilidad de abortar la HIPEC si se halla irresecabilidad intraoperatoria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la exploración quirúrgica de un paciente con adenocarcinoma mucinoso de colon encuentras un PCI de 24 con retracción en coraza del mesenterio yeyunoileal que obligaría a resecar tres metros de intestino delgado. ¿Qué conducta prioriza la seguridad oncológica y funcional?",
                            "respuesta": "Abortar la cirugía citorreductora radical y la HIPEC para evitar un intestino corto devastador con nula probabilidad de CC-0; tomar biopsias representativas para perfil molecular y, solo si hay obstrucción mecánica sintomática, realizar una derivación paliativa o estoma mínimo.",
                        },
                    },
                    {
                        "titulo": "Técnica de peritonectomía sistematizada de Sugarbaker",
                        "rotulos": [
                            "Resecciones en seis cuadrantes",
                            "Cúpulas diafragmáticas y cápsula",
                            "Peritonectomía pélvica en bloque",
                            "Estrategia con las anastomosis",
                        ],
                        "puntos": [
                            "La peritonectomía busca extirpar en bloque únicamente el peritoneo parietal o visceral comprometido utilizando electrocauterio de bola de alto voltaje para generar un plano extraperitoneal limpio y hemostático. Los seis procedimientos clásicos comprenden: omentectomía mayor con esplenectomía si el hilio está invadido, peritonectomía subdiafragmática derecha, peritonectomía subdiafragmática izquierda, omentectomía menor con colecistectomía y depuración de la bolsa omental, peritonectomía pélvica y resecciones viscerales focales.",
                            "La disección del cuadrante superior derecho exige movilizar los ligamentos hepáticos para despegar el peritoneo adherido al diafragma y, en caso de implantes superficiales, electrofulgurar o resecar la cápsula de Glisson respetando las venas suprahepáticas. La apertura incidental de la pleura durante esta maniobra se advierte inmediatamente y se maneja con drenaje pleural controlado o sutura hermética antes de perfundir la cavidad.",
                            "En la pelvis, la disección extraperitoneal avanza desde el espacio de Retzius y los vasos ilíacos externos protegiendo los uréteres —muchas veces con catéteres ureterales previos— hacia el fondo de saco de Douglas. Cuando el recto superior o el útero presentan infiltración confluente se realiza resección anterior en bloque preservando los nervios hipogástricos siempre que no comprometa el margen libre de tumor.",
                            "Respecto al momento reconstructivo, existe consenso en completar las resecciones intestinales antes de la perfusión hipertérmica pero diferir la mayoría de las anastomosis gastrointestinales para después de la HIPEC (o inspeccionar rigurosamente cada sutura al terminar) con el fin de evitar edema térmico sobre la línea anastomótica y exponer los bordes crudos del intestino a quimioterapia citotóxica.",
                        ],
                    },
                    {
                        "titulo": "Modalidades de HIPEC: temperatura, fármacos y abierta frente a cerrada",
                        "rotulos": [
                            "Ventana térmica de 41–43 °C",
                            "Fármacos y sinergia térmica",
                            "Técnica abierta de coliseo",
                            "Técnica cerrada y seguridad",
                        ],
                        "puntos": [
                            "La hipertermia controlada entre 41 y 43 °C (habitualmente 41–42 °C en la cavidad intraperitoneal) ejerce efecto citotóxico directo, altera los mecanismos de reparación del ADN tumoral y multiplica la penetración local de ciertos quimioterápicos hasta aproximadamente 2.5 a 3 milímetros de profundidad. Durante la perfusión es obligatorio monitorizar continuamente la temperatura intraabdominal en entrada y salida y la temperatura central esofágica para prevenir hipertermia maligna o golpe de calor sistémico.",
                            "Los agentes más utilizados son mitomicina C (p. ej., 35 mg/m² en esquema fraccionado durante 90 minutos en pseudomixoma y colon), cisplatino (50 a 100 mg/m² durante 60 a 90 minutos en ovario y mesotelioma, frecuentemente combinado con doxorrubicina en mesotelioma y protegido con tiosulfato sódico intravenoso en pauta OVHIPEC-1) y oxaliplatino (460 mg/m² durante 30 minutos con quimioterapia intravenosa bidireccional, cuyo uso decayó tras PRODIGE 7).",
                            "En la técnica abierta o de coliseo se fijan los bordes de la piel a un separador elevado y se cubre con un plástico ventilado con extractor de vapores, permitiendo que el cirujano agite manualmente las asas intestinales para homogeneizar la temperatura y asegurar contacto del fármaco con cada receso peritoneal. Su principal desventaja es la pérdida calórica hacia el ambiente y el mayor riesgo potencial de exposición laboral a citotóxicos.",
                            "La técnica cerrada sutura temporalmente la piel alrededor de los catéteres de entrada y salida, ofreciendo mayor estabilidad térmica, menor pérdida evaporativa y contención hermética casi total contra aerosoles quimioterápicos; requiere, sin embargo, agitación externa constante del abdomen y acomodo cuidadoso de los drenajes para evitar áreas frías o acumulación focal de droga con perforación intestinal secundaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "A los 35 minutos de iniciar una HIPEC con cisplatino a 42 °C, el anestesiólogo reporta temperatura esofágica de 39.2 °C y descenso progresivo de la uresis horaria por debajo de 0.3 mL/kg/h. ¿Qué medidas inmediatas ejecutas?",
                            "respuesta": "Reducir la temperatura del circuito de perfusión para mantener la central bajo 38.5–39 °C y activar enfriamiento externo, confirmar perfusión renal y volemia con cristaloides balanceados según objetivos hemodinámicos, descartar acodamiento de sonda urinaria o catéteres ureterales y verificar la infusión nefroprotectora de tiosulfato sódico.",
                        },
                    },
                    {
                        "titulo": "Morbimortalidad mayor, toxicidad sistémica y rescate en centro de alto volumen",
                        "rotulos": [
                            "Complicaciones quirúrgicas",
                            "Toxicidad renal y hematológica",
                            "Curva de aprendizaje institucional",
                            "Rescate temprano escalonado",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Rigor en control térmico, esterilidad, manejo de drenajes abdominales y seguridad del personal durante la perfusión hipertérmica y eventual reexploración.",
                        ),
                        "puntos": [
                            "En centros de referencia con alto volumen, la morbilidad mayor grado III–IV de Clavien-Dindo oscila entre 20 y 35 %, con mortalidad posoperatoria inferior a 2–4 %. Las complicaciones quirúrgicas más temidas son la fuga anastomótica, la perforación intestinal tardía, la fístula enterocutánea, la fístula pancreática o biliar tras peritonectomía del cuadrante superior, los abscesos intraabdominales, el íleo paralítico prolongado y la hemorragia posoperatoria.",
                            "La toxicidad médica específica del quimioterápico exige vigilancia diaria de biometría hemática y función renal: la mitomicina C induce neutropenia y trombocitopenia con nadir entre los días 7 y 14 (manejables con factor estimulante de colonias en casos seleccionados y antibióticos tempranos ante fiebre neutropénica), mientras que el cisplatino provoca lesión renal aguda tubular aguda prevenible con hidratación controlada y tiosulfato de sodio intravenoso.",
                            "Dado que la supervivencia global y la tasa de rescate ante complicaciones dependen estrechamente de la curva de aprendizaje, tanto el consenso de Chicago como el grupo internacional PSOGI recomiendan concentrar estos procedimientos en centros con equipos multidisciplinarios estables (cirujanos oncólogos, anestesiólogos, intensivistas, radiólogos intervencionistas, farmacia oncológica y enfermería certificada en manejo de citotóxicos) y mínimo de casos anuales sostenido.",
                            "El éxito del rescate radica en mantener un umbral diagnóstico bajo: taquicardia inexplicable, fiebre, deterioro respiratorio o elevación sostenida de reactantes inflamatorios tras el día tres obligan a realizar tomografía computarizada contrastada precoz. Las colecciones bien delimitadas se drenan por vía percutánea guiada por imagen, mientras que la peritonitis difusa, el neumoperitoneo creciente o el choque séptico refractario exigen reexploración quirúrgica sin demora.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Indicaciones y peso de la HIPEC según origen tumoral",
                    "columnas": ["Histología", "Umbral habitual de PCI", "Meta CC / Fármaco típico", "Evidencia clave"],
                    "filas": [
                        ["Pseudomixoma peritoneal", "Sin límite fijo si resecable", "CC-0 o CC-1 / Mitomicina C", "Estándar internacional PSOGI"],
                        ["Mesotelioma peritoneal", "Epiteloide favorable", "CC-0 o CC-1 / Cisplatino ± doxo", "Estándar en centros expertos"],
                        ["Adenocarcinoma colorrectal", "Ideal <16–17, sin progresión", "CC-0 estricta / MMC o protocolo", "PRODIGE 7 (oxaliplatino negativo)"],
                        ["Ovario estadio III (intervalo)", "Según citorreducción factible", "Sin residuo / Cisplatino 100 mg/m²", "OVHIPEC-1 (beneficio a 10 años)"],
                        ["Adenocarcinoma gástrico", "Muy bajo (<6–7) selectivo", "CC-0 estricta / Cisplatino/MMC", "Solo casos altamente selectos"],
                    ],
                },
                "banderas_rojas": [
                    "Intentar cirugía citorreductora radical en enfermedad colorrectal o gástrica con PCI muy elevado o progresión bajo quimioterapia sistémica donde no es factible lograr CC-0.",
                    "Confiar exclusivamente en la tomografía para descartar implantes miliares de intestino delgado sin realizar laparoscopía diagnóstica de estadificación.",
                    "Administrar cisplatino intraperitoneal a dosis alta sin hidratación adecuada ni esquema nefroprotector de tiosulfato de sodio en pacientes con reserva renal limítrofe.",
                    "Retrasar la tomografía o la reexploración ante taquicardia y sepsis posoperatoria atribuyéndolas a una respuesta inflamatoria esperada por la hipertermia.",
                    "Realizar perfusión hipertérmica abierta sin extracción de vapores ni equipo de protección certificado para el personal de quirófano.",
                ],
                "perlas": [
                    "El PCI suma 13 regiones de 0 a 39; las cuatro regiones de intestino delgado (9 a 12) suelen decidir la resecabilidad funcional.",
                    "En histologías agresivas como colon y estómago la única meta oncológica válida es CC-0; en pseudomixoma y mesotelioma CC-1 aún responde a HIPEC.",
                    "PRODIGE 7 no invalidó la cirugía citorreductora en colon: demostró medianas superiores a 41 meses con cirugía completa y cuestionó el oxaliplatino corto de 30 minutos.",
                    "OVHIPEC-1 confirmó a 10 años el beneficio en supervivencia global de añadir HIPEC con cisplatino en la cirugía de intervalo del ovario estadio III.",
                    "Las anastomosis realizadas tras la perfusión térmica evitan exponer tejidos suturados al edema y a la toxicidad citotóxica directa.",
                    "En centros de alto volumen la mortalidad baja de 2 a 4 % gracias al rescate precoz de fugas, abscesos, toxicidad renal y neutropenia.",
                ],
            },
            "guion": {
                "entrada": "Iniciamos Cirugía General R4 con un pilar de la oncología quirúrgica avanzada: la cirugía citorreductora y la quimioterapia intraperitoneal hipertérmica. Revisaremos el cálculo del PCI, la evidencia real detrás de cada histología, la técnica de Sugarbaker y el rescate de sus complicaciones mayores.",
                "puentes": [
                    "Comencemos por el idioma universal de la superficie peritoneal: las trece regiones del PCI y la diferencia entre citorreducción CC-0 y CC-1.",
                    "Revisemos cómo cambia por completo la indicación entre pseudomixoma, mesotelioma, ovario según OVHIPEC-1 y colon tras el ensayo PRODIGE 7.",
                    "Analicemos qué contraindicaciones obligan a detenerse y cómo prehabilitamos al paciente antes de una operación de hasta doce horas.",
                    "Entremos en quirófano para repasar los seis pasos de la peritonectomía de Sugarbaker y cuándo conviene diferir las anastomosis.",
                    "Comparemos ahora la perfusión abierta tipo coliseo frente a la cerrada, los rangos térmicos de 41 a 43 grados y la nefroprotección con cisplatino.",
                    "Cerremos con la morbimortalidad esperada, el nadir hematológico y la disciplina de rescate temprano que distingue a los centros de alto volumen.",
                ],
                "cierre": "En carcinomatosis peritoneal, operar más no equivale a operar mejor: cuantifica el PCI, selecciona la biología correcta, exige CC-0 en estirpes agresivas y protege al paciente con vigilancia estrecha posoperatoria.",
            },
            "tarjetas": [
                card("¿Cómo se distribuyen las 13 regiones anatómicas del índice de carcinomatosis peritoneal (PCI) de Sugarbaker y cuál es su puntaje total?", "Nueve cuadrantes abdominopélvicos (0 a 8) y cuatro regiones de intestino delgado (9 yeyuno proximal, 10 yeyuno distal, 11 íleon proximal y 12 íleon distal), cada una puntuada de 0 a 3 para un total de 0 a 39."),
                card("En la puntuación del tamaño tumoral (LS) del PCI, ¿qué diámetros separan a LS-1, LS-2 y LS-3?", "LS-0 es ausencia de tumor; LS-1 corresponde a nódulos <=0.5 cm; LS-2 abarca de >0.5 a <=5 cm; y LS-3 son lesiones >5 cm o placas confluentes."),
                card("¿Qué diferencia existe entre una citorreducción CC-0 y una CC-1 según Sugarbaker y en qué tumores basta CC-1?", "CC-0 implica cero residuo visible y CC-1 residuo <=2.5 mm. En cáncer de colon y gástrico se exige CC-0 estricta; en pseudomixoma y mesotelioma CC-1 aún permite penetración eficaz de la HIPEC."),
                card("¿Qué hallazgo principal aportó el ensayo PRODIGE 7 respecto a añadir HIPEC con oxaliplatino en metástasis peritoneales colorrectales?", "Oxaliplatino hipertérmico durante 30 minutos a 43 °C no mejoró la supervivencia global frente a la cirugía citorreductora sola (~41 meses en ambos brazos) y elevó la morbilidad tardía grado >=3, aunque sugirió señal en PCI 11–15."),
                card("¿En qué escenario clínico demostró el ensayo OVHIPEC-1 un beneficio sostenido en supervivencia global a 10 años con HIPEC?", "En cáncer epitelial de ovario estadio III sometido a quimioterapia neoadyuvante y cirugía citorreductora de intervalo, empleando cisplatino 100 mg/m² durante 90 minutos."),
                card("¿Por qué el pseudomixoma peritoneal admite cirugía citorreductora e HIPEC incluso con valores de PCI elevados superiores a 20?", "Por su biología indolente con crecimiento expansivo no infiltrante que suele respetar las asas intestinales móviles y permite lograr citorreducción CC-0 o CC-1 con excelentes tasas de supervivencia."),
                card("¿Qué ventaja ofrece realizar una laparoscopía diagnóstica de estadificación antes de programar una peritonectomía mayor?", "Cuantifica implantes miliares serosos y retracción mesentérica que la tomografía subestima, evitando laparotomías fútiles en pacientes sin posibilidad real de CC-0 o con intestino remanente <150 cm."),
                card("¿Qué diferencia técnica y de seguridad distingue a la HIPEC abierta (coliseo) de la técnica cerrada?", "La técnica abierta permite agitación manual directa con distribución térmica más uniforme pero mayor pérdida de calor y riesgo de aerosolización; la cerrada contiene vapores y estabiliza temperatura con menor exposición laboral."),
                card("¿Qué medicamento nefroprotector intravenoso se coadministra durante la HIPEC con cisplatino 100 mg/m² según el esquema OVHIPEC-1?", "Tiosulfato de sodio intravenoso en bolo e infusión, combinado con hidratación adecuada para neutralizar la toxicidad tubular renal sin anular el efecto peritoneal local."),
                card("¿Cuál es la ventana de temperatura intraperitoneal terapéutica estándar durante la HIPEC y por qué se monitoriza la sonda esofágica?", "Entre 41 y 43 °C (usualmente 41–42 °C en cavidad) para sinergia citotóxica sin lesión térmica excesiva; la sonda esofágica detecta hipertermia sistémica peligrosa y permite enfriar al paciente."),
                card("¿En qué intervalo posoperatorio ocurre típicamente el nadir hematológico tras una HIPEC con mitomicina C?", "Entre los días 7 y 14 del posoperatorio, manifestándose como neutropenia o trombocitopenia que obliga a vigilar biometría hemática y actuar precozmente ante fiebre neutropénica."),
                card("¿Cuál es la longitud mínima aproximada de intestino delgado funcional que debe preservarse al planear una cirugía citorreductora extensa?", "Al menos 150 centímetros de intestino delgado viable (idealmente con preservación ileocecal cuando sea posible) para evitar un síndrome de intestino corto irreversible."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Durante la laparoscopía de estadificación por adenocarcinoma apendicular mucinoso, observas nódulos de 1 cm en pelvis, 3 cm en flanco derecho, placa de 6 cm en omento mayor (epigastrio/central) y un nódulo de 0.3 cm en íleon distal, con el resto de regiones libres. ¿Cuál es el PCI exacto?",
                    [
                        ("PCI de 11 puntos", True, "Exacto: pelvis LS-2 (2) + flanco derecho LS-2 (2) + epigastrio LS-3 (3) + central LS-3 (3) + íleon distal LS-1 (1) = 11 puntos en total."),
                        ("PCI de 8 puntos", False, "Subestima la puntuación al omitir las placas confluentes mayores de 5 cm (LS-3) o el implante miliar ileal."),
                        ("PCI de 16 puntos", False, "Sobrestima el índice al contar regiones anatómicas libres de enfermedad macroscópica."),
                        ("PCI de 22 puntos", False, "No corresponde a la suma de las cinco regiones afectadas con puntuaciones 2, 2, 3, 3 y 1."),
                    ],
                ),
                preg(
                    2,
                    "Un paciente de 58 años con cáncer de colon metastásico solo al peritoneo presenta buen estado general, respuesta parcial a quimioterapia sistémica y PCI de 12 sin invasión mesentérica. Respecto a las implicaciones de PRODIGE 7, ¿cuál enunciado es correcto?",
                    [
                        ("Debe rechazarse toda cirugía peritoneal porque PRODIGE 7 demostró supervivencia nula tras cirugía citorreductora", False, "Al contrario: PRODIGE 7 obtuvo una mediana superior a 41 meses con cirugía citorreductora completa en ambos brazos."),
                        ("La clave demostrada es lograr una cirugía citorreductora CC-0 de alta calidad; añadir oxaliplatino hipertérmico 30 minutos no mejoró la supervivencia global y elevó complicaciones tardías", True, "Correcto: el ensayo confirmó el enorme valor de la cirugía citorreductora CC-0 y cuestionó la eficacia del oxaliplatino corto a 43 °C."),
                        ("El ensayo demostró superioridad indiscutible de la HIPEC con oxaliplatino sobre la cirugía aislada en PCI <10", False, "El subgrupo con PCI bajo no obtuvo beneficio; únicamente PCI 11–15 mostró una señal exploratoria no confirmatoria."),
                        ("En colon basta lograr una citorreducción CC-2 siempre que se añada hipertermia a 45 °C", False, "En colon solo CC-0 es aceptable y superar 43 °C provoca necrosis térmica y choque sistémico."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes hallazgos intraoperatorios constituye una indicación para abortar una cirugía citorreductora radical con HIPEC en adenocarcinoma gástrico?",
                    [
                        ("Un nódulo único de 0.8 cm en el peritoneo pélvico anterior completamente resecable", False, "Un implante aislado y pequeño en pelvis sí podría permitir CC-0 en un protocolo altamente selectivo."),
                        ("Afectación serosa localizada en el epiplón mayor libre del mesocolon transverso", False, "La omentectomía mayor resuelve fácilmente implantes limitados al epiplón."),
                        ("Retracción difusa del mesenterio del intestino delgado e infiltración del ligamento hepatoduodenal que impiden CC-0", True, "Exacto: la invasión extensa del mesenterio o de la tríada portal hace imposible lograr CC-0 sin desastre vascular o intestino corto."),
                        ("Presencia de líquido ascítico citológicamente positivo sin implantes visibles tras respuesta completa a quimioterapia", False, "La citología positiva sin enfermedad macroscópica de alto volumen suele estar en estudio dentro de protocolos selectivos."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente de 55 años con cáncer epitelial de ovario estadio III completó quimioterapia neoadyuvante y se logra una citorreducción de intervalo completa sin residuo visible. Según OVHIPEC-1, ¿qué régimen intraperitoneal se asocia a mayor supervivencia global?",
                    [
                        ("Oxaliplatino 460 mg/m² durante 30 minutos sin nefroprotección", False, "Ese esquema corresponde a colon en PRODIGE 7, no a cáncer de ovario."),
                        ("Irrigación fría con solución salina isotónica por 15 minutos", False, "No tiene efecto citotóxico ni hipertermia terapéutica."),
                        ("Doxorrubicina a dosis única sin hipertermia en el posoperatorio tardío", False, "No reproduce la pauta ni la evidencia fase III de OVHIPEC-1."),
                        ("Cisplatino 100 mg/m² en HIPEC durante 90 minutos con tiosulfato de sodio intravenoso nefroprotector", True, "Correcto: el seguimiento a 10 años de OVHIPEC-1 confirmó mejora significativa en supervivencia libre de recurrencia y global con este esquema."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de las siguientes ventajas describe mejor la técnica cerrada de HIPEC frente a la técnica abierta en coliseo?",
                    [
                        ("Mayor contención de aerosoles citotóxicos con estabilidad térmica y menor riesgo de exposición laboral", True, "Exacto: la pared cerrada reduce drásticamente la fuga de vapores y la pérdida calórica durante la perfusión."),
                        ("Capacidad de inspeccionar visualmente cada asa durante toda la infusión de fármaco", False, "Esa es precisamente una ventaja de la técnica abierta de coliseo."),
                        ("Eliminación absoluta del riesgo de perforación intestinal o fístula posoperatoria", False, "Ambas modalidades conllevan riesgo de morbilidad digestiva si existen áreas térmicas focales o desvascularización."),
                        ("Permite omitir la monitorización de temperatura esofágica e intraabdominal", False, "La vigilancia térmica continua es obligatoria en ambas técnicas."),
                    ],
                ),
                preg(
                    6,
                    "En el día nueve tras una cirugía citorreductora con HIPEC empleando mitomicina C, un paciente presenta fiebre de 38.5 °C, escalofríos y leucocitos de 900/µL con neutrófilos absolutos de 250/µL. ¿Cuál es la conducta inmediata?",
                    [
                        ("Observar 48 horas sin antibióticos porque corresponde solo a fiebre por hipertermia residual", False, "La hipertermia quirúrgica no causa fiebre ni neutropenia grave en el día nueve; esperar pone en riesgo la vida."),
                        ("Suspender toda imagen abdominal e iniciar antibióticos antipseudomónicos de amplio espectro tras hemocultivos, descartando además fuga o absceso", True, "Correcto: el nadir de mitomicina C ocurre entre los días 7 y 14; una neutropenia febril exige antibióticos inmediatos y búsqueda simultánea de foco abdominal."),
                        ("Administrar dosis adicional de mitomicina C oral para completar la consolidación", False, "Agravaría de forma letal la aplasia medular."),
                        ("Dar de alta con paracetamol y repetir biometría hemática en dos semanas", False, "Conducta extremadamente peligrosa ante sepsis neutropénica posoperatoria."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es la razón principal para diferir las anastomosis gastrointestinales hasta después de concluir la fase de perfusión hipertérmica en muchos protocolos de cirugía citorreductora?",
                    [
                        ("Evitar que el edema térmico y la exposición directa a citotóxicos debiliten la línea anastomótica reciente", True, "Exacto: suturar tejidos edematosos tras perfusión o exponer una sutura recién hecha al fármaco caliente aumenta el riesgo de fuga o estenosis."),
                        ("Impedir que los cirujanos manipulen la piel antes de colocar los drenajes", False, "Los drenajes se posicionan fácilmente con el intestino reseccionado antes de anastomosar."),
                        ("Acelerar la recuperación de la motilidad colónica durante la misma tarde", False, "La perfusión térmica igualmente condiciona íleo posoperatorio independientemente de cuándo se sutura."),
                        ("Evitar el uso de tiosulfato de sodio en pacientes con anastomosis colorrectal", False, "El tiosulfato protege el riñón del cisplatino y no está contraindicado por una anastomosis."),
                    ],
                ),
                preg(
                    8,
                    "Un paciente sometido a peritonectomía subdiafragmática derecha y esplenectomía con HIPEC presenta en el día cinco taquicardia de 128 lpm, oliguria y dolor abdominal progresivo. ¿Qué paso diagnóstico es prioritario?",
                    [
                        ("Aumentar únicamente la infusión de opioides y revalorar en tres días", False, "Enmascarar la sepsis retrasa el rescate y dispara la mortalidad."),
                        ("Retirar de inmediato todos los drenajes para evitar contaminación retrógrada", False, "Puede encubrir una fuga activa y provocar una peritonitis difusa no controlada."),
                        ("Realizar exclusivamente una radiografía simple de abdomen en decúbito", False, "Tiene sensibilidad muy baja para detectar abscesos o fugas pos-citorreducción."),
                        ("Obtener tomografía computarizada contrastada urgente para descartar fuga, perforación o colección drenable y escalar a drenaje o reoperación", True, "Exacto: el bajo umbral para tomografía y rescate precoz en centros de alto volumen explica la caída de la mortalidad bajo 2 a 4 %."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Pseudomixoma apendicular frente a colon: selección y rescate pos-HIPEC",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras en comité a un hombre de 49 años con neoplasia mucinosa apendicular de bajo grado y ascitis gelatinosa difusa en las trece regiones (PCI estimado en 21 en tomografía), ECOG 0 y función renal normal. Un colega sugiere descartarlo por «PCI mayor de 20». ¿Cuál es tu postura?",
                        "opciones": [
                            {"t": "Descartar toda cirugía y remitir directamente a quimioterapia paliativa exclusiva", "ok": False, "ir": "n1", "fb": "Error conceptual: la regla de PCI bajo aplica a cáncer gástrico y colorrectal, no al pseudomixoma peritoneal de bajo grado."},
                            {"t": "Programar valoración en centro de alto volumen para laparoscopía/citorreducción completa con HIPEC (mitomicina C o cisplatino) pese a PCI >20 si es factible lograr CC-0 o CC-1", "ok": True, "ir": "n2", "fb": "Criterio R4 exacto: el pseudomixoma peritoneal de bajo grado obtiene supervivencias excelentes tras citorreducción completa incluso con PCI elevado."},
                            {"t": "Ofrecer únicamente paracentesis evacuadora repetida cada tres semanas", "ok": False, "ir": "n1", "fb": "El drenaje paliativo fracasa ante la mucina espesa y priva de un tratamiento potencialmente curativo."},
                        ],
                    },
                    "n2": {
                        "texto": "En quirófano realizas omentectomía mayor, esplenectomía, ambas peritonectomías subdiafragmáticas, colecistectomía y peritonectomía pélvica con resección anterior baja. Quedan solo nódulos puntiformes de 1.5 mm en la serosa del mesocolon. ¿Qué grado CC alcanzas y qué haces antes de confeccionar la anastomosis?",
                        "opciones": [
                            {"t": "CC-1; ejecutar la perfusión hipertérmica (41–42 °C) con controles térmicos y realizar la anastomosis después de la HIPEC", "ok": True, "ir": "n3", "fb": "Impecable: CC-1 es terapéuticamente eficaz en pseudomixoma porque la quimioterapia caliente penetra hasta 2.5 mm, y anastomosar después protege la sutura."},
                            {"t": "CC-3; abortar la HIPEC y cerrar la piel sin drenajes", "ok": False, "ir": "n2", "fb": "Clasificación errónea: 1.5 mm corresponde a CC-1, no a CC-3 (>2.5 cm), y sí amerita perfusión hipertérmica."},
                            {"t": "CC-0; anastomosar con tensión antes de la perfusión y calentar el circuito a 45 °C", "ok": False, "ir": "n2", "fb": "Sobrepasar 43 °C provoca quemadura visceral severa y además existen nódulos residuales de 1.5 mm (CC-1)."},
                        ],
                    },
                    "n3": {
                        "texto": "El paciente evoluciona bien hasta el día cinco, cuando inicia fiebre de 38.4 °C, taquicardia de 118 lpm y salida turbia escasa por el drenaje pélvico. Está hemodinámicamente estable. ¿Qué acción sigue?",
                        "opciones": [
                            {"t": "Mantener conducta expectante con analgésicos sin estudios de imagen", "ok": False, "ir": "n3", "fb": "Demorar el diagnóstico transforma una fuga contenida en choque séptico letal."},
                            {"t": "Reintervenir de urgencia haciendo colectomía total sin imagen previa", "ok": False, "ir": "n3", "fb": "Excesivo en un paciente estable sin caracterizar si se trata de una colección focal drenable por imagen."},
                            {"t": "Realizar tomografía contrastada urgente, iniciar antibióticos de amplio espectro y coordinar drenaje percutáneo dirigido si hay colección contenida (escalando a cirugía ante peritonitis)", "ok": True, "ir": "fin", "fb": "Rescate ejemplar de centro de alto volumen: diagnóstico precoz, control del foco proporcionado y vigilancia estrecha del hemograma por mitomicina C."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Dominaste el tema de cirugía citorreductora e HIPEC: cálculo del PCI en 13 regiones, distinción entre pseudomixoma y colon pos-PRODIGE 7, técnica CC-1 segura y rescate oportuno posoperatorio.",
                    },
                },
            },
            "guias": [
                {"nombre": "Chicago Consensus on Peritoneal Surface Malignancies — Standards and Center Requirements", "anio": 2020, "url": "https://doi.org/10.1245/s10434-020-08325-9"},
                {"nombre": "PRODIGE 7 Trial — Cytoreductive Surgery plus HIPEC vs. Alone in Colorectal Peritoneal Metastases (Lancet Oncology)", "anio": 2021, "url": "https://doi.org/10.1016/S1470-2045(20)30599-4"},
                {"nombre": "OVHIPEC-1 Trial — HIPEC in Stage III Ovarian Cancer, Primary Report (NEJM)", "anio": 2018, "url": "https://doi.org/10.1056/NEJMoa1708618"},
                {"nombre": "OVHIPEC-1 Trial — 10-Year Follow-Up Overall Survival (Lancet Oncology)", "anio": 2023, "url": "https://doi.org/10.1016/S1470-2045(23)00396-0"},
                {"nombre": "PSOGI International Consensus on HIPEC Regimens for Diffuse Malignant Peritoneal Mesothelioma", "anio": 2023, "url": "https://doi.org/10.1245/s10434-023-13973-8"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b1-exenteracion-pelvica-salvamento",
            "numero": 2,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Exenteración pélvica y cirugía de salvamento oncológico",
            "subtitulo": "Cáncer rectal localmente avanzado y recurrente, mapa por compartimentos pélvicos, estadificación con RM de alta resolución y PET-TC, sacrectomía y resección vascular en bloque, conducto ileal de Bricker y colgajos reconstructivos VRAM/gracilis/glúteo",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Cinco compartimentos pélvicos (anterior, central, posterior, lateral, infralevador), límites de resecabilidad R0, sacrectomía distal, conducto ileal de Bricker y colgajos VRAM/gracilis según PelvEx",
            "preguntaInicial": "Un hombre de 58 años presenta recurrencia local presacra y posterior de cáncer de recto a nivel de S3–S4 dos años después de quimiorradioterapia y resección anterior baja; la RM de alta resolución no muestra afección de S1 ni vasos ilíacos externos y el PET-TC descarta metástasis: ¿cómo mapeas los compartimentos comprometidos, qué extensión ósea y reconstructiva planeas y cuál es el factor decisivo para su supervivencia?",
            "resumen": {
                "intro": "La exenteración pélvica representa la frontera máxima de la cirugía de salvamento oncológico en pelvis. Reservada originalmente como procedimiento paliativo extremo, hoy ofrece supervivencias a cinco años de 40 a 60 % en centros especializados cuando se obtiene una resección completa sin tumor microscópico en el borde (R0). Su éxito depende de un mapeo compartimental impecable mediante resonancia magnética, un equipo quirúrgico multidisciplinario y estrategias reconstructivas urinarias y perineales que restauren la anatomía y reduzcan la sepsis.",
                "secciones": [
                    {
                        "titulo": "Indicaciones y mapa anatómico por compartimentos pélvicos",
                        "rotulos": [
                            "Indicaciones rectales y otras",
                            "Compartimentos anterior y central",
                            "Posterior y lateral",
                            "Infralevador y extensión",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b1-svg-exenteracion-pelvica",
                            "Diagrama estratégico de compartimentos pélvicos, selección R0, tipos de exenteración y reconstrucción con conducto ileal de Bricker y colgajos.",
                        ),
                        "puntos": [
                            "Las indicaciones principales son el cáncer rectal localmente avanzado primario (cT4b) adherido o infiltrante a órganos vecinos y el cáncer rectal localmente recurrente tras cirugía previa, además de recurrencias centrales de cáncer cervicouterino, endometrial, vaginal o urológico tras radioterapia definitiva. En todos los escenarios, el consenso internacional PelvEx demuestra que la obtención de un margen patológico R0 es el principal predictor independiente de supervivencia libre de recurrencia y global.",
                            "La planificación quirúrgica moderna «más allá de la escisión total del mesorrecto» divide la pelvis en compartimentos anatómicos funcionales. El compartimento anterior agrupa vejiga, uréteres distales, uretra, próstata y vesículas seminales (o pared vaginal anterior y útero). El compartimento central comprende recto, mesorrecto residual, vagina o útero y estructuras peritoneales centrales del fondo de saco.",
                            "El compartimento posterior abarca el cóccix, la fascia presacra, el sacro y las raíces nerviosas sacras correspondientes. El compartimento lateral representa el desafío técnico más alto: incluye vasos ilíacos internos y externos, tronco lumbosacro, nervio ciático y obturador, músculo piriforme e iliopsoas, y uréter pélvico adherido a la pared lateral ósea donde suelen residir márgenes positivos.",
                            "Por último, el compartimento infralevador engloba los músculos elevadores del ano, el complejo esfinteriano, el periné, la fosa isquioanal y las ramas isquiopubianas. Identificar exactamente cuáles compartimentos invade el tumor —en lugar de etiquetar vagamente una «masa pélvica fija»— permite planear con precisión si bastará una exenteración anterior, posterior, total o extendida con osteotomía sacra o reconstrucción vascular.",
                        ],
                    },
                    {
                        "titulo": "Estadificación preoperatoria: RM de alta resolución, PET-TC y comité",
                        "rotulos": [
                            "RM pélvica de alta resolución",
                            "PET-TC para enfermedad oculta",
                            "Confirmación histológica y clínica",
                            "Prehabilitación y estomas",
                        ],
                        "puntos": [
                            "La resonancia magnética pélvica de alta resolución con secuencias T2 en tres planos perpendiculares al tumor constituye el mapa insustituible para la exenteración. Permite diferenciar fibrosis posradioterapia de tejido tumoral viable (apoyada en difusión), precisar la invasión de la fascia presacra, enumerar el nivel sacro exacto comprometido y delimitar si existe contacto o encasamiento de vasos ilíacos, plexo lumbosacro o musculatura pélvica lateral.",
                            "El PET-TC con fluorodesoxiglucosa corporal total es obligatorio antes de embarcarse en una resección multivisceral de tan alta morbilidad, porque detecta metástasis a distancia ocultas o adenopatías paraaórticas y supraclaviculares en aproximadamente 15 a 25 % de los pacientes con recurrencia local, evitando exenteraciones fútiles. En dudas sobre invasión urológica o vaginal se añaden cistoscopía, vaginoscopía y exploración bajo anestesia.",
                            "Toda recurrencia pélvica exige confirmación histológica mediante biopsia dirigida antes de indicar exenteración, especialmente si existe intervalo libre prolongado o antecedentes de radioterapia previa que pueden producir cambios inflamatorios o un segundo primario. En neoplasias rectales primarias o recurrentes vírgenes de irradiación se valora quimiorradioterapia neoadyuvante total o reirradiación hiperfraccionada en dosis bajas para reducir volumen y esterilizar márgenes.",
                            "La preparación requiere comité multidisciplinario integrado por cirugía colorrectal, urología, ginecología oncológica, cirugía plástica reconstructiva, cirugía vascular, ortopedia de columna y estomaterapia. Es obligatorio evaluar reserva cardiopulmonar y estado nutricional, optimizar hemoglobina, marcar preoperatoriamente ambos sitios de estoma (colostomía y conducto ileal) y brindar apoyo psicológico realista sobre el cambio corporal, la función sexual y la recuperación prolongada.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con recurrencia central de carcinoma cervicouterino tras quimiorradioterapia presenta en la RM infiltración de la pared posterior de la vejiga y recto medio, sin afectación sacra ni lateral. ¿Qué estudio sistémico y qué confirmación local son indispensables antes de programar la exenteración?",
                            "respuesta": "PET-TC corporal total para descartar metástasis extrapélvicas ocultas y biopsia confirmatoria de la recurrencia central (además de cistoscopía y exploración bajo anestesia para delimitar márgenes uretrales y vaginales).",
                        },
                    },
                    {
                        "titulo": "Contraindicaciones absolutas frente a relativas en la era PelvEx",
                        "rotulos": [
                            "Evolución de los límites",
                            "Contraindicaciones absolutas",
                            "Contraindicaciones relativas",
                            "Resección en bloque versus paliativa",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Evaluación multidisciplinaria oncológica de recurrencia local, neoadyuvancia o reirradiación y criterios estrictos de selección para salvamento R0.",
                        ),
                        "puntos": [
                            "Criterios históricos consideraban irresecable toda invasión ósea sacra, afectación lateral o compromiso vascular; hoy, el registro colaborativo PelvEx demuestra que en centros de excelencia la extensión más allá de los planos tradicionales logra tasas de R0 cercanas a 65–75 %. Sin embargo, esta expansión exige distinguir con absoluta honestidad qué lesiones son técnicamente rescatables y cuáles únicamente añaden mutilación sin beneficio oncológico.",
                            "Las contraindicaciones absolutas actuales abarcan: enfermedad metastásica extrapélvica irresecable o progresiva, comorbilidad cardiopulmonar o fragilidad prohibitiva (ECOG mayor o igual a 3), invasión extensa de la pared pélvica lateral con afectación bilateral irreconstruible de los vasos ilíacos externos o femorales, y compromiso proximal del plexo lumbosacro o del nervio ciático alto por encima de la escotadura ciática con infiltración de S1 o edema linfático tumoral severo bilateral.",
                            "Las contraindicaciones relativas —dependientes de la experiencia del centro y la biología tumoral— incluyen la necesidad de sacrectomía alta (por encima de S2–S3), la invasión unilateral de vasos ilíacos externos susceptible de resección y reconstrucción con injerto, las adenopatías paraaórticas aisladas en discusión multidisciplinaria, la infiltración unilateral parcial de la raíz ciática o la presencia de oligometástasis hepáticas o pulmonares controlables con tratamiento curativo secuencial.",
                            "Como regla ética y técnica, la exenteración pélvica de intención puramente paliativa con margen R2 previsible suele ser desproporcionada debido a su morbilidad mayor cercana al 50 %; solo en casos ultraexcepcionales con fístulas cloacales intratables, dolor neuropático insoportable o sepsis tumoral focal y estado funcional conservado podría discutirse un salvamento paliativo tras consenso explícito con el paciente y cuidados paliativos.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la sesión PelvEx revisas dos casos de recurrencia rectal: el caso A invade únicamente el sacro distal a nivel de S4 sin metástasis; el caso B encasa bilateralmente las arterias y venas ilíacas externas e invade el plexo ciático en S1 con múltiples metástasis pulmonares progresivas. ¿Cómo clasificas ambos casos?",
                            "respuesta": "El caso A es un candidato ideal a exenteración posterior con sacrectomía distal (S3–S4) en bloque con intención curativa R0; el caso B presenta contraindicaciones absolutas y debe orientarse a tratamiento sistémico y control paliativo multidisciplinario.",
                        },
                    },
                    {
                        "titulo": "Ejecución técnica en bloque R0: sacrectomía y resección vascular",
                        "rotulos": [
                            "Tipos de exenteración pélvica",
                            "Sacrectomía distal vs alta",
                            "Manejo de vasos ilíacos",
                            "Hemostasia y control presacro",
                        ],
                        "puntos": [
                            "La exenteración puede ser anterior (vejiga y órganos reproductivos preservando el recto), posterior (recto y sacro preservando el aparato urinario), total (vejiga, recto y órganos genitales en bloque) o extendida (añadiendo hueso sacro, pubis, pared lateral o grandes vasos). El principio cardinal consiste en evitar siempre abrir el plano tumoral: las disecciones avanzan desde zonas sanas perimetrales para extraer toda la pieza en bloque con márgenes macroscópicos amplios.",
                            "La sacrectomía distal (osteotomía en S3 o por debajo) es técnicamente directa por abordaje abdominosacro combinado o solo abdominal en S4–S5, conserva la estabilidad mecánica espinopélvica sin requerir instrumentación ortopédica y suele preservar las raíces S2 bilaterales manteniendo marcha normal. En cambio, la sacrectomía alta (por encima de S2) exige osteosíntesis lumbopélvica compleja e induce déficits esfinterianos y motores considerables en miembros inferiores.",
                            "En el compartimento lateral, la resección de los vasos ilíacos internos puede efectuarse unilateral o —en situaciones extremas— bilateralmente asumiendo riesgo de isquemia glútea, necrosis cutánea o disfunción sexual severa. Si el tumor invade unilateralmente los vasos ilíacos externos o comunes, se planifica control vascular proximal y distal antes de la transección y reconstrucción inmediata mediante injerto sintético de PTFE o vena femoral autóloga.",
                            "La hemorragia venosa del plexo presacro constituye una amenaza intraoperatoria inmediata capaz de producir pérdidas masivas en minutos. Su prevención exige disección cortante evitando tracción avulsiva de la fascia de Waldeyer, disponibilidad de tachuelas hemostáticas, agentes tópicos de matriz sellante y protocolos de transfusión masiva; ante sangrado masivo incoercible se aplica empaquetamiento pélvico de control de daños con reoperación planeada a las 24–48 horas.",
                        ],
                    },
                    {
                        "titulo": "Reconstrucción urinaria (Bricker) y reconstrucción perineal con colgajos",
                        "rotulos": [
                            "Conducto ileal de Bricker",
                            "Otras derivaciones urinarias",
                            "Colgajo miocutáneo VRAM",
                            "Gracilis y colgajos glúteos",
                        ],
                        "puntos": [
                            "Tras una exenteración anterior o total en pelvis frecuentemente irradiada, la derivación urinaria más segura y con menor tasa de complicaciones metabólicas o estenosis sigue siendo el conducto ileal no continente de Bricker, confeccionado con un segmento de íleon terminal sano no irradiado de 15 a 20 centímetros alejado al menos 15 centímetros de la válvula ileocecal. La anastomosis ureteroileal (tipo Bricker o Wallace) se protege con catéteres ureterales tipo doble J o mono J exteriorizados.",
                            "Los reservorios urinarios continentes tipo bolsa de Indiana o neovejigas ortotópicas suelen evitarse en pelvis con radioterapia previa, disfunción renal o exenteraciones extensas debido al mayor riesgo de fístula, incontinencia y reoperación. En pacientes frágiles donde conviene evitar cualquier anastomosis intestinal adicional, la ureterostomía cutánea bilateral o transureteroureterostomía constituye una alternativa rápida de rescate aunque propensa a estenosis estomal tardía.",
                            "La exenteración deja un enorme «espacio muerto» pélvico desvascularizado e irradiado que, si se cierra de forma primaria, favorece abscesos, dehiscencia perineal crónica, hernia perineal e íleo adhesivo. El colgajo miocutáneo vertical de recto abdominal (VRAM), irrigado por la arteria epigástrica inferior profunda contralateral, es el estándar de oro reconstructivo porque aporta gran volumen muscular bien vascularizado no irradiado y una paleta cutánea amplia que rellena el vacío.",
                            "Cuando el VRAM no está disponible (resección previa, cicatriz transversa que seccionó los vasos epigástricos o doble estoma bilateral que exige preservar ambos rectos), el colgajo miocutáneo de gracilis —unilateral o bilateral— o los colgajos perforantes glúteos (SGAP o IGAP/IGAM) permiten cerrar defectos perineales complejos con excelentes tasas de integración. La posición de los vasos donadores y del pedículo debe verificarse antes de confeccionar los estomas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la planeación de una exenteración total en una pelvis previamente irradiada se requieren colostomía terminal y conducto de Bricker, además de cubrir un amplio defecto perineal. ¿Qué derivación urinaria y qué precaución sobre la pared abdominal protegen la reconstrucción?",
                            "respuesta": "Conducto ileal de Bricker con íleon sano no irradiado y preservación estricta del músculo recto abdominal donador (y su arteria epigástrica inferior profunda) para el colgajo VRAM; si ambos rectos quedan comprometidos, se planifica colgajo de gracilis o perforante glúteo.",
                        },
                    },
                    {
                        "titulo": "Morbimortalidad posoperatoria, vigilancia y calidad de vida a largo plazo",
                        "rotulos": [
                            "Complicaciones frecuentes PelvEx",
                            "Manejo de sepsis y fugas",
                            "Supervivencia según margen R",
                            "Recuperación de calidad de vida",
                        ],
                        "figura": fig_png(
                            "proc-nb3-suturas-donati",
                            "Cuidado meticuloso de la sutura cutánea sin tensión y protección del cierre perineal o del colgajo reconstructivo frente a dehiscencia e infección pélvica.",
                        ),
                        "puntos": [
                            "Las series multicéntricas de PelvEx registran una morbilidad mayor de 30 a 50 % y una mortalidad intrahospitalaria de 1 a 5 % en centros experimentados. Las complicaciones más prevalentes son las colecciones y abscesos pélvicos profundos, la dehiscencia o necrosis parcial del colgajo perineal, la infección de sitio quirúrgico, el íleo prolongado, la tromboembolia venosa y las complicaciones del conducto ileal (fuga ureteroileal, pielonefritis o estenosis tardía).",
                            "El seguimiento posoperatorio inmediato exige vigilancia clínica horaria de la vitalidad de la paleta cutánea del colgajo (color, llenado capilar, temperatura y Doppler de señal arterial), control estricto de drenajes pélvicos y de creatinina en el líquido del drenaje si se sospecha fuga urinaria, así como tromboprofilaxis farmacológica extendida por 28 días. Ante sepsis pélvica persistente, la tomografía contrastada guía el drenaje percutáneo temprano.",
                            "En el plano oncológico, la diferencia pronóstica es abismal: alcanzar un margen R0 proporciona supervivencias a cinco años de 45 a 60 % en cáncer rectal primario avanzado y de 30 a 45 % en enfermedad localmente recurrente; en cambio, cuando queda enfermedad residual microscópica (R1) o macroscópica (R2), la recaída pélvica y sistémica desploma la supervivencia a cifras menores de 10 a 20 %, reafirmando la importancia de una selección honesta.",
                            "Respecto a la calidad de vida, aunque los primeros tres a seis meses implican adaptación física y emocional intensa a uno o dos estomas permanentes, cambios en la función sexual y rehabilitación motora, los estudios longitudinales de PelvEx confirman que la calidad de vida global de los supervivientes R0 suele retornar o incluso superar el nivel basal preoperatorio entre los seis y doce meses al eliminar el dolor tumoral severo y la sepsis fétida.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estrategia de reconstrucción perineal según escenario en exenteración pélvica",
                    "columnas": ["Colgajo / Opción", "Pedículo vascular", "Ventaja principal", "Limitación principal"],
                    "filas": [
                        ["VRAM", "Epigástrica inferior profunda", "Gran volumen no irradiado; estándar", "Debilidad parietal o límite con 2 estomas"],
                        ["Gracilis (uni/bilateral)", "Circunfleja femoral medial", "Preserva pared abdominal y estomas", "Menor volumen que VRAM en vacíos grandes"],
                        ["Glúteo / SGAP / IGAP", "Arteria glútea superior o inferior", "Útil sin rectos abdominales disponibles", "Mayor riesgo si se ligó ilíaca interna"],
                        ["Cierre primario + epiplón", "Gastroepiploica (si viable)", "Menor tiempo operatorio", "Alta dehiscencia tras pelvis irradiada"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar exenteración pélvica curativa sin PET-TC previo ni biopsia histológica que confirme la recurrencia local y descarte enfermedad extrapélvica.",
                    "Confeccionar ambos estomas (colostomía y Bricker) atravesando los dos rectos abdominales sin avisar al cirujano plástico que planea un colgajo VRAM.",
                    "Cerrar de forma primaria un defecto perineal amplio e irradiado sin rellenar el espacio muerto, disparando sepsis pélvica y fístula perineal crónica.",
                    "Ignorar una elevación de creatinina en el líquido del drenaje pélvico o hidronefrosis nueva posoperatoria tras un conducto ileal de Bricker.",
                    "Realizar tracción brusca sobre la fascia presacra con el riesgo de desgarrar el plexo venoso sacro y desencadenar hemorragia masiva incontrolable.",
                ],
                "perlas": [
                    "Según la colaboración PelvEx, obtener un margen patológico R0 es el principal determinante de supervivencia en toda exenteración pélvica.",
                    "La RM pélvica de alta resolución divide el tumor por compartimentos (anterior, central, posterior, lateral e infralevador) y define si es factible un plano libre.",
                    "La afectación bilateral irreconstruible de los vasos ilíacos externos o del plexo ciático alto en S1 contraindica una exenteración de intención curativa.",
                    "La sacrectomía en S3 o inferior preserva la estabilidad mecánica espinopélvica y suele conservar la marcha y las raíces S2 bilaterales.",
                    "El conducto ileal de Bricker utilizando íleon no irradiado ofrece la derivación urinaria más segura y reproducible tras exenteración total.",
                    "El colgajo VRAM rellena el vacío pélvico con tejido no irradiado; en dos estomas bilaterales o laparotomías previas, el gracilis es el mejor sustituto.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos ahora hacia la cirugía pélvica de máxima complejidad: la exenteración pélvica y el salvamento oncológico. Aprenderás a leer la pelvis por compartimentos, distinguir cuándo una lesión es realmente rescatable con margen R0 y reconstruir el tracto urinario y el periné para minimizar la sepsis.",
                "puentes": [
                    "Empecemos ordenando el mapa anatómico en cinco compartimentos pélvicos y por qué PelvEx coloca al margen R0 en el centro de todo.",
                    "Pasemos a la estadificación obligatoria: el papel insustituible de la resonancia de alta resolución, el PET-TC y la biopsia confirmatoria.",
                    "Revisemos cómo evolucionaron los límites quirúrgicos y qué hallazgos siguen siendo contraindicaciones absolutas en la actualidad.",
                    "Analicemos la ejecución en bloque, desde la sacrectomía distal hasta la reconstrucción de vasos ilíacos externos y el control del plexo presacro.",
                    "Exploremos las opciones reconstructivas clave: el conducto ileal de Bricker y la elección entre colgajos VRAM, gracilis y perforantes glúteos.",
                    "Concluyamos revisando la morbimortalidad real, la detección de fugas urinarias y la recuperación de la calidad de vida a los seis y doce meses.",
                ],
                "cierre": "Una exenteración exitosa comienza meses antes de la incisión: mapea cada compartimento con resonancia, descarta metástasis con PET-TC, exige margen R0 y planifica desde el primer día el conducto urinario y el colgajo perineal.",
            },
            "tarjetas": [
                card("Según la colaboración internacional PelvEx, ¿cuál es el factor pronóstico más importante en toda exenteración pélvica oncológica?", "La obtención de una resección completa con márgenes patológicos libres de tumor (R0), capaz de duplicar o triplicar la supervivencia a cinco años frente a márgenes R1 o R2."),
                card("¿Cuáles son los cinco compartimentos anatómicos pélvicos empleados para planear una exenteración «más allá del TME»?", "Anterior (vejiga/uretra/próstata), central (recto/vagina/útero), posterior (sacro/cóccix/fascia presacra), lateral (vasos ilíacos/plexo/uréter/piriforme) e infralevador (elevadores/esfínter/periné)."),
                card("¿Qué dos estudios de imagen son obligatorios en el estudio preoperatorio de un cáncer rectal localmente recurrente candidato a exenteración?", "Resonancia magnética pélvica de alta resolución (para mapeo fascial, sacro y neurovascular) y PET-TC corporal total (para descartar metástasis ocultas extrapélvicas)."),
                card("¿Qué hallazgos neurovasculares en la pared pélvica representan habitualmente una contraindicación absoluta para exenteración curativa?", "Afectación proximal del plexo lumbosacro o nervio ciático alto a nivel de S1 y encasamiento bilateral irreconstruible de los vasos ilíacos externos o femorales."),
                card("¿Qué ventajas biomecánicas y neurológicas ofrece una sacrectomía distal (S3 o inferior) frente a una sacrectomía alta (S1–S2)?", "Mantiene la estabilidad mecánica espinopélvica sin osteosíntesis y suele preservar las raíces S2 bilaterales, conservando la marcha y menor morbilidad neurológica."),
                card("¿Qué derivación urinaria es el estándar más seguro tras una exenteración total en una pelvis previamente irradiada?", "El conducto ileal no continente de Bricker confeccionado con íleon terminal sano no irradiado (15–20 cm), evitando el mayor riesgo de fístulas de los reservorios continentes."),
                card("¿Qué vaso irriga al colgajo miocutáneo vertical de recto abdominal (VRAM) utilizado para reconstruir el vacío pélvico perineal?", "La arteria epigástrica inferior profunda ipsilateral al músculo cosechado (usualmente el recto contralateral a la colostomía)."),
                card("¿En qué situaciones clínicas se prefiere un colgajo de gracilis o perforante glúteo sobre un colgajo VRAM?", "Cuando existe sección previa de los vasos epigástricos inferiores, cicatrices transversas extensas o confección de dos estomas bilaterales que comprometen ambos músculos rectos abdominales."),
                card("¿Qué prueba bioquímica en el líquido del drenaje pélvico ayuda a confirmar una fuga ureteroileal precoz tras un conducto de Bricker?", "La medición de creatinina en el líquido del drenaje pélvico: un valor significativamente superior al sérico (frecuentemente >2–5 veces o muy elevado) confirma urinoma o fuga."),
                card("¿Qué medida de control de daños se aplica ante una hemorragia venosa masiva incoercible del plexo presacro durante la exenteración?", "Compresión directa seguida de empaquetamiento pélvico estéril con compresas (packing), activación de transfusión masiva, cierre temporal y retiro planeado a las 24–48 horas tras corregir coagulopatía."),
                card("¿Cuál es la tasa típica de morbilidad mayor y mortalidad operatoria reportada por PelvEx en centros especializados?", "Morbilidad mayor alrededor de 30 a 50 % (sepsis pélvica, dehiscencia perineal, complicaciones urológicas) con mortalidad intrahospitalaria de 1 a 5 %."),
                card("¿Cuál es la trayectoria habitual de la calidad de vida en los pacientes que reciben exenteración pélvica R0?", "Presenta un descenso agudo en los primeros 3 a 6 meses posoperatorios, pero suele recuperarse e igualar o superar la basal hacia los 6 a 12 meses tras controlar el dolor y la sepsis tumoral."),
            ],
            "preguntas": [
                preg(
                    1,
                    "En el consenso de la colaboración PelvEx sobre exenteración pélvica por cáncer rectal localmente avanzado o recurrente, ¿qué variable impacta con mayor fuerza la supervivencia a cinco años?",
                    [
                        ("La obtención de un margen patológico libre de tumor (R0)", True, "Exacto: el margen R0 duplica o triplica la supervivencia a cinco años comparado con resecciones R1 o R2."),
                        ("El uso exclusivo de abordaje mínimamente invasivo robótico en todos los casos", False, "La vía de acceso no supera ni sustituye la prioridad absoluta del margen R0 en bloque."),
                        ("Realizar siempre un reservorio urinario ortotópico continente en pelvis irradiada", False, "Los reservorios continentes aumentan fístulas y reoperaciones en pelvis irradiada sin mejorar la supervivencia."),
                        ("Evitar el uso de colgajos musculocutáneos para reducir una hora de quirófano", False, "Omitir el relleno del vacío pélvico eleva sepsis y dehiscencia sin beneficio oncológico."),
                    ],
                ),
                preg(
                    2,
                    "Un hombre de 62 años con recurrencia local de adenocarcinoma rectal muestra en la RM afectación del cóccix y S4 posterior, plano graso perdido con el fondo vesical pero planos laterales libres y sin invasión de vasos ilíacos. PET-TC negativo. ¿Qué compartimentos están involucrados?",
                    [
                        ("Exclusivamente el compartimento infralevador y esfinteriano", False, "No hay descripción de invasión de elevadores o fosa isquioanal, pero sí de vejiga y sacro."),
                        ("Compartimentos anterior, central y posterior, con lateral preservado", True, "Correcto: vejiga (anterior), recto/recurrencia (central) y sacro distal/cóccix (posterior), lo que orienta a exenteración total con sacrectomía distal."),
                        ("Exclusivamente el compartimento lateral con invasión ilíaca externa", False, "La RM documenta precisamente que los planos laterales y los vasos ilíacos están libres."),
                        ("Contraindicación absoluta por invasión de S1 y plexo ciático", False, "La invasión se limita a S4 y cóccix, una sacrectomía distal con excelente perfil biomecánico."),
                    ],
                ),
                preg(
                    3,
                    "¿Cuál de los siguientes hallazgos contraindica de forma absoluta una exenteración pélvica con intención curativa en cáncer rectal recurrente?",
                    [
                        ("Adherencia aislada al fondo del útero o pared posterior vaginal", False, "Se trata mediante resección en bloque R0 de compartimento central o anterior."),
                        ("Infiltración del sacro a nivel de S4 con raíz S2 intacta", False, "La sacrectomía distal S3–S4 es plenamente factible con estabilidad espinopélvica preservada."),
                        ("Invasión tumoral bilateral irreconstruible de los vasos ilíacos externos con infiltración del plexo ciático alto en S1", True, "Exacto: el encasamiento vascular bilateral irreconstruible y el compromiso del nervio ciático proximal en S1 impiden R0 seguro."),
                        ("Cirugía pélvica previa hace dos años con radioterapia de 50.4 Gy", False, "Es precisamente el escenario clásico de recurrencia candidata a salvamento quirúrgico multidisciplinario."),
                    ],
                ),
                preg(
                    4,
                    "Un paciente sometido a exenteración pélvica total con radioterapia pélvica previa requiere reconstrucción urinaria. ¿Qué opción presenta la menor tasa de fugas y complicaciones graves?",
                    [
                        ("Neovejiga ileal ortotópica continente a la uretra distal", False, "En pelvis irradiada y sin piso pélvico íntegro asocia alta tasa de fístulas, incontinencia y fracaso."),
                        ("Sonda de cistostomía suprapúbica definitiva tras resección vesical total", False, "No existe vejiga remanente en una exenteración total."),
                        ("Ligadura definitiva de ambos uréteres sin derivación", False, "Incompatible con la vida al provocar insuficiencia renal aguda anúrica."),
                        ("Conducto ileal de Bricker confeccionado con íleon terminal sano no irradiado", True, "Correcto: el conducto ileal de Bricker fuera del campo irradiado es el estándar de oro más seguro y reproducible."),
                    ],
                ),
                preg(
                    5,
                    "¿Qué precaución técnica preoperatoria resulta vital antes de colocar la colostomía terminal y el conducto ileal de Bricker cuando el cirujano plástico planea un colgajo VRAM?",
                    [
                        ("Preservar intactos el músculo recto abdominal y la arteria epigástrica inferior profunda del lado donador del VRAM", True, "Exacto: atravesar o ligar el pedículo epigástrico inferior profundo destruye la irrigación del colgajo VRAM."),
                        ("Realizar previamente una incisión transversal tipo Pfannenstiel amplia que seccione ambos rectos", False, "Una sección transversa de ambos rectos puede lesionar los pedículos epigástricos inferiores."),
                        ("Confeccionar siempre una laparostomía abierta de tres meses antes de decidir", False, "No tiene indicación y dificulta la reconstrucción inmediata de la pared."),
                        ("Indicar ligadura bilateral profiláctica de ambas arterias ilíacas internas", False, "Incrementaría la isquemia glútea y la pérdida potencial de colgajos glúteos de rescate."),
                    ],
                ),
                preg(
                    6,
                    "En un paciente que requiere exenteración pélvica total pero tiene ambos rectos abdominales dañados por laparotomías y estomas previos, ¿qué alternativa reconstructiva rellena el defecto perineal con mayor seguridad?",
                    [
                        ("Cierre simple de la piel perineal con tensión sin tejido muscular", False, "Asocia altísima tasa de dehiscencia, absceso crónico y hernia perineal en pelvis irradiada."),
                        ("Colgajo miocutáneo de gracilis (unilateral o bilateral)", True, "Correcto: el gracilis irrigado por la circunfleja femoral medial evita usar la pared abdominal y aporta músculo vascularizado no irradiado."),
                        ("Colgajo libre de piel del muslo exclusivamente sin grasa ni músculo", False, "Los injertos cutáneos libres no rellenan el espacio muerto pélvico ni sobreviven sobre lechos irradiados profundos."),
                        ("Dejar el defecto abdominal y perineal completamente abierto con malla sintética no absorbible", False, "Una malla sintética en lecho contaminado e irradiado genera infección crónica y fístula enterocutánea."),
                    ],
                ),
                preg(
                    7,
                    "Al sexto día tras una exenteración total con conducto ileal de Bricker, el drenaje pélvico cambia bruscamente a salida clara abundante (600 mL/24 h) y la creatinina del líquido resulta en 24 mg/dL frente a 1.1 mg/dL en suero. ¿Qué diagnóstico se confirma?",
                    [
                        ("Fuga urinaria o dehiscencia ureteroileal del conducto de Bricker", True, "Exacto: un líquido de drenaje con creatinina muy superior a la sérica confirma urinoma por fuga urinaria y exige estudio con tomografía/urografía y derivación."),
                        ("Quilorrea posoperatoria por lesión del conducto torácico", False, "La quilorrea se confirma con triglicéridos >110 mg/dL en líquido lechoso, no con creatinina elevada."),
                        ("Seroma simple inflamatorio esperado del colgajo", False, "Un seroma posee creatinina equivalente a la del suero plasmático."),
                        ("Fuga biliar tardía procedente del hígado", False, "La fuga biliar eleva bilirrubina en el drenaje, no la creatinina."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál es la expectativa realista respecto a la calidad de vida global que debes transmitir al paciente antes de una exenteración pélvica R0?",
                    [
                        ("Recuperará la vida previa sin cambios físicos ni estomas en menos de dos semanas", False, "Información engañosa que vulnera el consentimiento informado."),
                        ("Su calidad de vida permanecerá permanentemente en coma paliativo incluso con R0", False, "Falso: la mayoría de los pacientes R0 recuperan autonomía y bienestar significativo."),
                        ("No sufrirá ninguna limitación sexual ni necesidad de adaptación a estomas", False, "La exenteración total conlleva estomas permanentes y frecuentemente impacto sexual relevante."),
                        ("Habrá un descenso notable durante los primeros 3 a 6 meses por adaptación a estomas y recuperación, tendiendo a normalizarse o superar la basal hacia los 6 a 12 meses si se logra R0", True, "Correcto: los estudios longitudinales PelvEx respaldan esta curva honesta y realista de adaptación tras el alivio del dolor tumoral."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Recurrencia rectal central y posterior: mapeo y salvamento multidisciplinario",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Recibes a una mujer de 53 años con recurrencia local de cáncer de recto medio tras resección anterior baja y quimiorradioterapia hace dos años. Sufre dolor sacro intenso. La RM muestra invasión de pared vaginal posterior y sacro en S4, sin afección de S1 ni vasos ilíacos. ¿Cuál es el siguiente paso antes de entrar a quirófano?",
                        "opciones": [
                            {"t": "Completar PET-TC corporal, biopsia confirmatoria, cistoscopía/evaluación urológica y discusión en comité multidisciplinario con cirugía plástica y columna", "ok": True, "ir": "n2", "fb": "Planificación de excelencia: confirmas histología, excluyes enfermedad extrapélvica y coordinas a cada especialista antes de la incisión."},
                            {"t": "Entrar mañana mismo por vía perineal para intentar raspar la masa del sacro", "ok": False, "ir": "n1", "fb": "Garantiza un margen R2 catastrófico, hemorragia presacra y recaída temprana."},
                            {"t": "Descartar toda opción curativa solo por existir dolor y afectación de S4", "ok": False, "ir": "n1", "fb": "La infiltración de S4 permite sacrectomía distal segura con alta tasa de R0."},
                        ],
                    },
                    "n2": {
                        "texto": "El PET-TC es negativo para metástasis y la biopsia confirma adenocarcinoma. No invade la vejiga ni los uréteres, por lo que planeas exenteración posterior con vaginectomía posterior y sacrectomía distal en S3–S4 en bloque. ¿Qué estrategia reconstructiva proteges al marcar el sitio de la colostomía?",
                        "opciones": [
                            {"t": "Colocar dos estomas bilaterales seccionando ambos músculos rectos abdominales", "ok": False, "ir": "n2", "fb": "No requiere urostomía y comprometer ambos rectos impediría realizar un colgajo VRAM."},
                            {"t": "Dejar la colostomía terminal en el lado izquierdo preservando intacto el músculo recto abdominal derecho y su pedículo epigástrico inferior profundo para un colgajo VRAM", "ok": True, "ir": "n3", "fb": "Excelente coordinación: el VRAM derecho aportará volumen muscular vascularizado no irradiado para cerrar el amplio defecto vaginoperineal y presacro."},
                            {"t": "Dejar el defecto perineal y sacro completamente abierto sin cobertura ni drenajes", "ok": False, "ir": "n2", "fb": "Aumenta de forma inaceptable la sepsis profunda y la fístula pélvica crónica."},
                        ],
                    },
                    "n3": {
                        "texto": "Durante la disección presacra en bloque ocurre un sangrado venoso torrencial de un plexo sacro fijo a S4. Las suturas simples desgarran el periostio. ¿Qué maniobra inmediata salva la cirugía?",
                        "opciones": [
                            {"t": "Seguir disecando a ciegas con cauterio monopolar esperando que ceda solo", "ok": False, "ir": "n3", "fb": "El cauterio suele ampliar la laceración venosa y empeorar el choque hemorrágico."},
                            {"t": "Ligar inmediatamente la aorta abdominal por encima del tronco celíaco", "ok": False, "ir": "n3", "fb": "Provoca isquemia visceral catastrófica sin controlar el retorno venoso pélvico."},
                            {"t": "Compresión directa con gasas, aviso al anestesiólogo (protocolo de transfusión masiva), tachuelas hemostáticas o sellante tópico y, si persiste, empaquetamiento pélvico de control de daños con retiro en 24–48 horas", "ok": True, "ir": "fin", "fb": "Decisión madura de R4: controlas la amenaza vital preservando la seguridad de la resección R0."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Exenteración pélvica completada con rigor PelvEx: estudio con RM y PET-TC, planificación de VRAM sin dañar epigástrica inferior y control seguro del sangrado presacro.",
                    },
                },
            },
            "guias": [
                {"nombre": "PelvEx Collaborative — Minimum Standards of Pelvic Exenterative Practice (BJS)", "anio": 2022, "url": "https://doi.org/10.1093/bjs/znac317"},
                {"nombre": "PelvEx Collaborative — Surgical and Survival Outcomes Following Pelvic Exenteration (Annals of Surgery)", "anio": 2019, "url": "https://doi.org/10.1097/SLA.0000000000002528"},
                {"nombre": "Beyond TME Collaborative — Consensus Statement on Primary and Locally Recurrent Rectal Cancer (BJS)", "anio": 2013, "url": "https://doi.org/10.1002/bjs.9192"},
                {"nombre": "PelvEx Collaborative — Nonrectal Pelvic Malignancies Outcomes (Annals of Surgery)", "anio": 2019, "url": "https://doi.org/10.1097/SLA.0000000000003533"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b1-hpb-reseccion-vascular-alpps",
            "numero": 3,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Cirugía HPB compleja con resección vascular",
            "subtitulo": "Resección y reconstrucción venosa portal/mesentérica superior (ISGPS 1–4) en cáncer de páncreas, abordaje artery-first, criterios estrictos para resección arterial (Appleby modificado) y hepatectomías en dos tiempos frente a ALPPS/mini-ALPPS y doble embolización LVD",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Abordaje artery-first, tipos de reconstrucción venosa portal ISGPS 1–4, resección arterial selectiva (Appleby), hepatectomía en dos tiempos, ALPPS/mini-ALPPS y doble embolización portal y suprahepática LVD",
            "preguntaInicial": "Un hombre de 63 años con adenocarcinoma de cabeza de páncreas borderline resecable completó cuatro meses de FOLFIRINOX con descenso de CA 19-9 de 480 a 65 U/mL y persistencia de un contacto focal de 2.8 cm sobre la vena porta con arteria mesentérica superior libre: ¿cómo organizas la disección con técnica artery-first, qué tipo de reconstrucción venosa ISGPS planeas y qué haces para prevenir una trombosis portal aguda?",
            "resumen": {
                "intro": "La cirugía hepatopancreatobiliar (HPB) de alta complejidad expandió las fronteras de la resecabilidad curativa gracias a dos avances mayores: la resección y reconstrucción segura del eje venoso portomesentérico en el cáncer de páncreas tras quimioterapia neoadyuvante y las estrategias de modulación del futuro remanente hepático para metástasis colorrectales bilobares extensas. En Cirugía General R4 resulta esencial dominar la clasificación ISGPS, la táctica artery-first y el balance exacto entre hepatectomía en dos tiempos clásica, ALPPS modificado y doble embolización venosa.",
                "secciones": [
                    {
                        "titulo": "Cáncer de páncreas borderline y abordaje artery-first",
                        "rotulos": [
                            "Definición venosa y arterial",
                            "Rol de la neoadyuvancia",
                            "Principio artery-first",
                            "Vías hacia la SMA",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b1-svg-hpb-vascular-alpps",
                            "Esquema operativo de abordaje artery-first, reconstrucción venosa ISGPS 1–4, criterios de resección arterial y estrategias de hipertrofia hepática.",
                        ),
                        "puntos": [
                            "Según los criterios anatómicos ISGPS y NCCN, el adenocarcinoma ductal pancreático es borderline resecable con contacto venoso portomesentérico mayor de 180° (o menor con distorsión u oclusión reconstruible) o contacto arterial de hasta 180° con la arteria mesentérica superior (SMA) o segmento corto de la arteria hepática común sin alcanzar el tronco celíaco ni la bifurcación.",
                            "Hoy los tumores borderline resecables y localmente avanzados reciben quimioterapia neoadyuvante —FOLFIRINOX modificado o gemcitabina con nab-paclitaxel por 4 a 6 meses— para seleccionar biología favorable, esterilizar el margen retroperitoneal y tratar micrometástasis. La tomografía trifásica suele subestimar la respuesta porque la fibrosis posquimioterapia mimetiza tumor residual perivascular.",
                            "El abordaje artery-first evita seccionar el cuello pancreático antes de confirmar la resecabilidad de la arteria mesentérica superior. Esta disección temprana entre cabeza/uncinado y SMA identifica invasión incompatible con R0 antes del punto de no retorno.",
                            "Existen seis vías hacia la SMA adaptadas al tumor: posterior (Kocher ampliada), medial/uncinado, inframesocólica, superior, izquierda y anterior. Además detectan una arteria hepática derecha reemplazada desde la SMA y reducen el sangrado al ligar temprano las ramas pancreatoduodenales inferiores.",
                        ],
                    },
                    {
                        "titulo": "Resección y reconstrucción venosa portal y mesentérica superior (ISGPS 1–4)",
                        "rotulos": [
                            "Tipos 1 y 2: tangencial y parche",
                            "Tipo 3: término-terminal",
                            "Tipo 4: injerto interposición",
                            "Prevención de trombosis",
                        ],
                        "puntos": [
                            "El consenso del grupo internacional de cirugía pancreática (ISGPS 2014) estandarizó cuatro categorías de reconstrucción del eje portomesentérico para unificar la técnica y los resultados. El tipo 1 corresponde a una resección tangencial o en cuña menor de un tercio de la circunferencia reparada mediante venorrafia lateral directa; debe evitarse suturar longitudinalmente si ello genera una estenosis superior a 30–50 % del lumen venoso.",
                            "El tipo 2 consiste en una resección parietal parcial demasiado extensa para cierre directo que se reconstruye con un parche plano, evitando así el estrechamiento. Los materiales preferidos incluyen parche venoso autólogo (vena safena o yugular), parche autólogo de peritoneo parietal o ligamento falciforme con excelente biocompatibilidad y nulo costo, o parches biológicos tipo pericardio bovino.",
                            "El tipo 3 realiza una resección segmentaria cilíndrica seguida de anastomosis primaria término-terminal sin injerto. Cuando la brecha no supera los 2 a 3 centímetros, suele alcanzarse aproximación libre de tensión mediante la maniobra completa de Cattell-Braasch (movilización derecha de colon e intestino delgado junto con la raíz mesentérica) y ligadura selectiva de la vena esplénica si es necesario —previniendo hipertensión portal izquierda mediante reimplante o preservación de la vena gástrica izquierda.",
                            "El tipo 4 reserva los injertos de interposición para defectos largos mayores de 3 a 4 centímetros imposibles de aproximar sin tensión. Como primera elección se emplean injertos autólogos (vena yugular interna, vena renal izquierda o vena femoral superficial) o tubos de peritoneo parietal; las prótesis sintéticas de PTFE anillado se evitan ante riesgo elevado de fuga pancreática o contaminación por mayor peligro de infección y trombosis aguda.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una duodenopancreatectomía posneoadyuvancia extirpas un segmento circunferencial de 4.5 cm de la confluencia portomesentérica; pese a realizar maniobra de Cattell-Braasch, los cabos venosos no alcanzan sin tensión excesiva. ¿Qué tipo ISGPS corresponde y qué injerto priorizas?",
                            "respuesta": "Corresponde a reconstrucción venosa ISGPS tipo 4 (resección segmentaria con injerto de interposición). Priorizas un conducto autólogo (vena yugular interna o vena renal izquierda) o tubo peritoneal de falciforme/peritoneo parietal sobre PTFE sintético, por menor riesgo de trombosis e infección ante eventual fístula pancreática.",
                        },
                    },
                    {
                        "titulo": "Complicaciones vasculares y criterios estrictos de resección arterial",
                        "rotulos": [
                            "Trombosis aguda portomesentérica",
                            "Criterios biológicos arteriales",
                            "Operación de Appleby modificada",
                            "SMA y arteria hepática",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b3-shr-chc-celiaca",
                            "Relaciones vasculares del tronco celíaco, eje portal y anatomía arterial hepática críticas para la resección segura en tumores pancreatobiliares avanzados.",
                        ),
                        "puntos": [
                            "La complicación vascular más letal tras reconstrucción portal es la trombosis aguda del eje portomesentérico, precipitada por torsión axial, acodamiento (kinking), estenosis anastomótica o hipercoagulabilidad. Su prevención incluye alinear los bordes con puntos cardinales, dejar «factor de crecimiento» al anudar sutura de polipropileno, comprobar flujo con Doppler intraoperatorio y, en injertos sintéticos o reconstrucciones complejas, considerar anticoagulación profiláctica o terapéutica temprana vigilando sangrado.",
                            "A diferencia de la resección venosa —cuya morbilidad en centros expertos es comparable a la cirugía estándar—, la resección arterial pancreática conlleva un aumento sustancial de isquemia hepática o intestinal, hemorragia pospancreatectomía y mortalidad. Por ello se exige selección ultraestricta: pacientes jóvenes aptos, respuesta biológica clara tras quimioterapia neoadyuvante (descenso sostenido de CA 19-9 mayor al 50 %, estabilidad o regresión en imagen), ausencia de progresión y equipo HPB/vascular de alto volumen.",
                            "La pancreatectomía distal con resección en bloque del tronco celíaco (operación de Appleby modificada) constituye la resección arterial mejor estandarizada para tumores del cuerpo pancreático que invaden el tronco celíaco respetando la arteria gastroduodenal y la SMA. La perfusión arterial del hígado y el estómago se mantiene retrógradamente desde la SMA a través de la arcada pancreaticoduodenal; siempre se comprueba flujo pulsátil hepático tras pinzar el tronco (y algunos centros emplean embolización preoperatoria opcional para hipertrofiar colaterales).",
                            "La resección con reconstrucción de la arteria hepática común o propia resulta factible mediante anastomosis directa o interposición en casos altamente seleccionados cuando se confirma invasión verdadera tras neoadyuvancia. En cambio, la resección de la arteria mesentérica superior sigue siendo excepcionalísima y desaconsejada fuera de protocolos especializados debido a la elevadísima mortalidad y la diarrea secretora intratable derivada de resecar el plexo nervioso autónomo mesentérico.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un varón de 60 años con cáncer de cuerpo pancreático que encasa el tronco celíaco recibe FOLFIRINOX durante seis meses con normalización del CA 19-9 y sin metástasis. La arteria gastroduodenal y la arteria mesentérica superior están completamente libres. ¿Qué resección arterial resulta viable y qué prueba intraoperatoria es obligatoria antes de seccionar el tronco celíaco?",
                            "respuesta": "Una pancreatectomía distal con resección en bloque del tronco celíaco (operación de Appleby modificada). Es obligatorio pinzar temporalmente el tronco celíaco y comprobar pulso y flujo Doppler arterial adecuado en la arteria hepática propia a través de la arcada gastroduodenal antes de ligarlo definitivamente.",
                        },
                    },
                    {
                        "titulo": "Futuro remanente hepático y hepatectomías en dos tiempos clásicas",
                        "rotulos": [
                            "Umbrales seguros de FLR",
                            "Causa de insuficiencia hepática",
                            "Secuencia de dos tiempos",
                            "Abandono interetapa",
                        ],
                        "puntos": [
                            "En el abordaje curativo de metástasis hepáticas colorrectales bilobares extensas, el límite quirúrgico no lo dicta el número absoluto de lesiones sino la capacidad de dejar un futuro remanente hepático (FLR) bien vascularizado y drenado que evite la insuficiencia hepática poshepatectomía. Los umbrales mínimos aceptados son 20 a 25 % en hígado completamente sano, 30 a 35 % tras quimioterapia prolongada o esteatosis moderada, y al menos 40 % en cirrosis o colestasis severa.",
                            "La hepatectomía en dos tiempos clásica se diseñó cuando el volumen estimado del remanente hepático izquierdo resulta insuficiente para resecar todas las metástasis en un solo acto. En el primer tiempo se «limpia» el lóbulo izquierdo mediante resecciones atípicas o ablaciones locales y se ocluye el flujo portal derecho mediante ligadura quirúrgica o, con mayor frecuencia, embolización portal percutánea guiada por radiología intervencionista.",
                            "Posteriormente se aguarda un intervalo de cuatro a ocho semanas para que la redirección del flujo portal induzca hipertrofia compensadora del futuro remanente hepático, confirmando volumen y cinética de crecimiento mediante volumetría por tomografía antes de proceder al segundo tiempo (hepatectomía derecha o derecha ampliada). La embolización adicional de las ramas portales del segmento 4 potencia el crecimiento de los segmentos 2 y 3 en trisectionectomías derechas.",
                            "La debilidad principal de la hepatectomía en dos tiempos convencional es la tasa de abandono entre etapas, cercana al 25 a 35 %, ocasionada bien por hipertrofia insuficiente del remanente o bien por progresión tumoral rápida en el hígado enfermo durante las semanas de espera. Superar ese cuello de botella motivó el desarrollo de técnicas de aceleración regenerativa como ALPPS y la doble embolización venosa hepática.",
                        ],
                    },
                    {
                        "titulo": "ALPPS clásico, evidencia del ensayo LIGRO y evolución a mini-ALPPS",
                        "rotulos": [
                            "Mecanismo biológico de ALPPS",
                            "Resultados del ensayo LIGRO",
                            "Morbilidad de la versión clásica",
                            "ALPPS modificado y mini-ALPPS",
                        ],
                        "puntos": [
                            "La asociación de partición hepática y ligadura portal para hepatectomía por etapas (ALPPS) combina en un primer tiempo la limpieza del remanente, la ligadura de la vena porta derecha y la transección parenquimatosa entre el hígado sano y el enfermo. Al cortar simultáneamente los cortocircuitos venosos intrahepáticos, ALPPS desencadena una hipertrofia asombrosa de 40 a 80 % en apenas siete a catorce días frente a las cuatro a ocho semanas de la embolización portal aislada.",
                            "El ensayo multicéntrico aleatorizado LIGRO comparó ALPPS frente a la hepatectomía en dos tiempos clásica en pacientes con metástasis colorrectales bilobares y remanente insuficiente. ALPPS elevó significativamente la tasa de resección completada (92 % frente a 57 %) con morbilidad grave y mortalidad a 90 días estadísticamente comparables en manos expertas, además de asociarse en seguimiento ulterior a mayor supervivencia mediana en los pacientes que lograron completarla.",
                            "No obstante, en los registros internacionales iniciales el ALPPS clásico completo acarreó tasas alarmantes de fuga biliar, sepsis y mortalidad de 9 a 15 %, particularmente en pacientes mayores de 60 años, hígados con colestasis o colangiocarcinoma perihiliar (donde sigue desaconsejado salvo contextos excepcionales). Por esa razón, la indicación principal consolidada de ALPPS permanece restringida a metástasis hepáticas colorrectales bien seleccionadas en centros HPB de alto volumen.",
                            "Para disminuir el trauma fisiológico y las fugas biliares del primer tiempo se desarrollaron variantes modificadas: ALPPS parcial (transección parenquimatosa de 50 % sin exponer la placa hiliar), mini-ALPPS (transección mínima con embolización portal percutánea o mesentérica sin movilización extensa) y variantes con ablación o torniquete. Mantienen rápida hipertrofia bajando la mortalidad bajo 3 a 5 %.",
                        ],
                        "ejercicio": {
                            "pregunta": "En un paciente de 58 años con metástasis colorrectales bilobares y futuro remanente de 19 % tras quimioterapia, ¿por qué se prefiere mini-ALPPS o LVD frente al ALPPS clásico completo?",
                            "respuesta": "Porque ambos conservan una hipertrofia acelerada capaz de evitar el abandono interetapa del ensayo clásico, pero disminuyen marcadamente las fugas biliares, la sepsis y la mortalidad asociadas a la transección hiliar agresiva del ALPPS clásico.",
                        },
                    },
                    {
                        "titulo": "Doble embolización venosa (LVD) frente a ALPPS y criterios de decisión",
                        "rotulos": [
                            "Principio de la técnica LVD",
                            "Comparativa LVD frente a ALPPS",
                            "Evaluación funcional del FLR",
                            "Rescate de la insuficiencia",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b5-pancreatitis-anatomia",
                            "Integración anatómica de la cabeza pancreática, eje esplenoportomesentérico y drenaje venoso crítico durante resecciones vasculares y procedimientos en dos tiempos.",
                        ),
                        "puntos": [
                            "La privación venosa hepática (LVD, por sus siglas en inglés), introducida por Guiu, añade en un solo procedimiento percutáneo la embolización simultánea de la vena porta derecha y de una o dos venas suprahepáticas (derecha y ocasionalmente media). Al bloquear tanto la entrada portal como el drenaje venoso del lóbulo enfermo se suprime el drenaje colateral y se obtiene una hipertrofia acelerada de 40 a 60 % en dos a tres semanas con trauma quirúrgico mínimo.",
                            "La elección contemporánea entre embolización portal aislada, LVD y mini-ALPPS se individualiza según anatomía tumoral, necesidad de limpiar el lóbulo izquierdo y urgencia oncológica: si el remanente ya requiere cirugía para limpiar lesiones izquierdas, puede valorarse mini-ALPPS; si está libre de tumor o se limpia previamente por laparoscopía, la LVD suele ofrecer hipertrofia casi equivalente a ALPPS evitando una primera gran incisión y sus fugas biliares.",
                            "Más allá del simple volumen porcentual en la tomografía, muchos centros HPB avanzados añaden pruebas funcionales del remanente antes del segundo tiempo —como la gammagrafía hepatobiliar con mebrofenina marcada o la tasa de depuración de verde de indocianina—, pues en hígados dañados por quimioterapia un volumen aparentemente suficiente puede comportarse con baja reserva funcional y precipitar fallo hepático fatal.",
                            "El reconocimiento temprano de la insuficiencia hepática poshepatectomía (criterios ISGLS y regla 50-50 en el día cinco: bilirrubina >50 µmol/L e índice internacional normalizado con tiempo de protrombina <50 %) exige descartar inmediatamente trombosis portal o biliar con Doppler y colangiorresonancia, drenar cualquier colección séptica, evitar fármacos hepatotóxicos y brindar soporte intensivo nutricional y metabólico para favorecer la regeneración remanente.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Clasificación ISGPS de reconstrucción venosa portal y mesentérica superior",
                    "columnas": ["Tipo ISGPS", "Extensión de resección", "Técnica de reconstrucción", "Material preferente"],
                    "filas": [
                        ["Tipo 1", "Tangencial / cuña pequeña", "Venorrafia lateral primaria", "Sutura continua sin estenosis"],
                        ["Tipo 2", "Tangencial / parietal amplia", "Cierre con parche plano", "Vena autóloga o peritoneo parietal"],
                        ["Tipo 3", "Segmentaria corta (<=2–3 cm)", "Anastomosis término-terminal", "Movilización Cattell-Braasch"],
                        ["Tipo 4", "Segmentaria larga (>3–4 cm)", "Injerto de interposición", "Autólogo/peritoneal antes que PTFE"],
                    ],
                },
                "banderas_rojas": [
                    "Transecar irreversiblemente el cuello pancreático en un tumor borderline antes de confirmar la ausencia de infiltración irresecable de la arteria mesentérica superior mediante táctica artery-first.",
                    "Colocar una prótesis sintética de PTFE en la vena porta cuando existe contaminación biliar extensa o alto riesgo de fístula pancreática posoperatoria.",
                    "Indicar resección de la arteria mesentérica superior o de tronco celíaco en pacientes sin respuesta biológica a quimioterapia neoadyuvante ni descenso de CA 19-9.",
                    "Emplear ALPPS clásico completo de rutina en colangiocarcinoma perihiliar o hígados colestásicos añosos con elevada mortalidad reportada.",
                    "Confiar únicamente en el porcentaje volumétrico de un hígado dañado por quimioterapia sin valorar el umbral más alto (30–35 %) o la función remanente.",
                ],
                "perlas": [
                    "El abordaje artery-first evalúa la arteria mesentérica superior antes del punto de no retorno y evita duodenopancreatectomías R2 fútiles.",
                    "ISGPS 1–4 resume la cirugía venosa portal: rafia (1), parche (2), anastomosis término-terminal (3) e injerto de interposición (4).",
                    "La maniobra de Cattell-Braasch permite aproximar defectos portales cortos sin tensión y logra muchas reconstrucciones tipo 3 sin necesidad de injerto.",
                    "En Appleby modificada, el hígado sobrevive retrógradamente desde la SMA por la arteria gastroduodenal: confirmar siempre flujo Doppler al pinzar el tronco celíaco.",
                    "En el ensayo LIGRO, ALPPS duplicó la finalización de resecciones colorrectales frente a dos tiempos clásicos gracias a su hipertrofia acelerada de 40–80 % en 7–14 días.",
                    "Mini-ALPPS y la doble embolización venosa LVD acercan la potencia hipertrófica del ALPPS reduciendo drásticamente fugas biliares y mortalidad.",
                ],
            },
            "guion": {
                "entrada": "Entramos al núcleo de la cirugía hepatopancreatobiliar de alta complejidad. Veremos cómo resecar y reconstruir con seguridad el eje portomesentérico en el cáncer de páncreas, cuándo se justifica una resección arterial selectiva y cómo decidir entre dos tiempos clásico, ALPPS modificado y doble embolización LVD.",
                "puentes": [
                    "Iniciemos con la estadificación borderline pancreática y por qué el abordaje artery-first transforma la seguridad antes del punto de no retorno.",
                    "Repasemos paso a paso los cuatro tipos de reconstrucción venosa portal de ISGPS y qué injertos resisten mejor una eventual fístula pancreática.",
                    "Revisemos la prevención de la trombosis portal aguda y los criterios biológicos ultraestrictos para la operación de Appleby modificada.",
                    "Cambiemos al hígado: por qué el volumen del futuro remanente manda en las metástasis colorrectales y dónde falla la cirugía clásica en dos tiempos.",
                    "Analicemos los hallazgos del ensayo LIGRO, los riesgos del ALPPS clásico y la transición hacia mini-ALPPS con menor trauma hiliar.",
                    "Cerremos comparando la doble embolización venosa hepática y portal LVD frente a ALPPS y el rescate de la insuficiencia hepática posoperatoria.",
                ],
                "cierre": "En cirugía HPB vascular y hepática por etapas, el respeto por la biología tumoral y la fisiología del remanente define la excelencia: diseña tu plan artery-first, reconstruye venas sin tensión ni estenosis y escoge la vía más segura para hacer crecer el hígado.",
            },
            "tarjetas": [
                card("¿Qué ventaja estratégica ofrece el abordaje «artery-first» durante una duodenopancreatectomía por adenocarcinoma borderline resecable?", "Diseca tempranamente la arteria mesentérica superior antes de transecar el cuello pancreático o la vena porta, confirmando factibilidad R0 antes del punto de no retorno y detectando variantes arteriales."),
                card("¿Qué reconstrucción venosa portomesentérica define a los tipos 1 y 2 de la clasificación ISGPS 2014?", "Tipo 1: resección tangencial o en cuña cerrada con venorrafia lateral primaria. Tipo 2: resección parietal parcial reconstruida con un parche (venoso autólogo, peritoneal o biológico) para evitar estenosis."),
                card("¿Qué reconstrucción venosa portomesentérica corresponde a los tipos 3 y 4 de la clasificación ISGPS 2014?", "Tipo 3: resección segmentaria con anastomosis primaria término-terminal. Tipo 4: resección segmentaria extensa que requiere un injerto de interposición con al menos dos anastomosis."),
                card("¿Qué maniobra anatómica facilita aproximar una resección segmentaria corta de la vena porta para completar una anastomosis ISGPS tipo 3 sin tensión?", "La maniobra de Cattell-Braasch (movilización amplia del colon derecho, duodeno y raíz del mesenterio), permitiendo ganancias de longitud de 2 a 3 centímetros."),
                card("¿Qué injertos de interposición se prefieren en una reconstrucción venosa portal ISGPS tipo 4 ante riesgo de fístula pancreática?", "Conductos autólogos (vena yugular interna, vena renal izquierda o femoral superficial) o tubo de peritoneo parietal/ligamento falciforme antes que prótesis sintéticas de PTFE por menor riesgo séptico y trombótico."),
                card("¿Qué vía colateral mantiene perfundido el hígado tras una operación de Appleby modificada (pancreatectomía distal con resección del tronco celíaco)?", "El flujo retrógrado desde la arteria mesentérica superior a través de la arcada pancreaticoduodenal y la arteria gastroduodenal intacta hacia la arteria hepática propia."),
                card("¿Qué requisitos biológicos mínimos se exigen antes de considerar una resección arterial compleja en cáncer de páncreas?", "Buen estado funcional, quimioterapia neoadyuvante previa con descenso significativo de CA 19-9, estabilidad o regresión en imagen sin metástasis a distancia y ejecución en centro de alto volumen."),
                card("¿Cuáles son los umbrales mínimos recomendados de futuro remanente hepático (FLR) según la calidad del parénquima?", "20–25 % en hígado sano, 30–35 % en hígado expuesto a quimioterapia prolongada o esteatosis moderada, y >=40 % en hígado cirrótico o colestásico."),
                card("¿Cuál fue el resultado clave del ensayo aleatorizado LIGRO al comparar ALPPS con la hepatectomía en dos tiempos clásica en metástasis colorrectales?", "ALPPS aumentó drásticamente la tasa de finalización de la resección (92 % vs. 57 %) gracias a una hipertrofia rápida de 40–80 % en 7–14 días, con morbilidad grave comparable en centros expertos."),
                card("¿En qué estirpe tumoral hepatobiliar desaconseja la evidencia actual emplear ALPPS clásico de rutina por mortalidad prohibitiva?", "En el colangiocarcinoma perihiliar (y en pacientes añosos o colestásicos con alto riesgo séptico), donde la mortalidad del ALPPS clásico superó ampliamente la aceptable."),
                card("¿Cómo difiere la técnica mini-ALPPS respecto al ALPPS clásico en el primer tiempo quirúrgico?", "Mini-ALPPS realiza una partición parenquimatosa parcial mínima sin disección agresiva del hilio ni movilización extensa, combinándola con embolización portal para reducir fugas biliares y mortalidad."),
                card("¿En qué consiste la doble embolización venosa hepática/portal (LVD) y qué ventaja ofrece frente a la embolización portal aislada?", "Combina en un solo acto percutáneo la embolización de la vena porta derecha y de una o dos venas suprahepáticas, generando hipertrofia cercana a ALPPS en 2–3 semanas sin traumatismo quirúrgico en el primer tiempo."),
            ],
            "preguntas": [
                preg(
                    1,
                    "¿Cuál es el objetivo fundamental de emplear una disección «artery-first» antes de transecar el cuello pancreático en un adenocarcinoma de cabeza de páncreas borderline resecable?",
                    [
                        ("Evitar la colocación de cualquier drenaje abdominal tras la anastomosis pancreática", False, "No tiene relación con la decisión sobre drenajes posoperatorios."),
                        ("Sustituir la necesidad de reconstruir la vena porta cuando está ocluida", False, "La técnica evalúa la arteria pero la vena infiltrada igualmente debe resecarse y reconstruirse."),
                        ("Confirmar ausencia de invasión arterial irresecable (SMA) antes del punto de no retorno y detectar arterias hepáticas aberrantes", True, "Exacto: evita embarcarse en una resección irreversible cuando existe invasión de la arteria mesentérica superior incompatible con R0."),
                        ("Permitir resecar de rutina la arteria mesentérica superior sin quimioterapia previa", False, "La resección arterial de SMA rara vez se indica y nunca sin neoadyuvancia ni selección estricta."),
                    ],
                ),
                preg(
                    2,
                    "Durante una duodenopancreatectomía realizas resección en cuña de la pared lateral de la vena mesentérica superior que abarca el 40 % de su circunferencia. Un cierre directo estrecharía el vaso >50 %, por lo que reconstruyes el defecto con un fragmento de peritoneo parietal. ¿Qué tipo ISGPS realizaste?",
                    [
                        ("ISGPS tipo 1 (venorrafia lateral directa)", False, "El tipo 1 es cierre primario directo sin parche ni injerto."),
                        ("ISGPS tipo 2 (resección parcial con reconstrucción mediante parche)", True, "Correcto: el uso de un parche autólogo (peritoneo o vena) para evitar estenosis define la reconstrucción venosa ISGPS tipo 2."),
                        ("ISGPS tipo 3 (resección segmentaria término-terminal)", False, "No se realizó transección circunferencial completa ni anastomosis extremo a extremo."),
                        ("ISGPS tipo 4 (injerto tubular de interposición)", False, "Un parche plano lateral difiere de un conducto cilíndrico de interposición con dos anastomosis."),
                    ],
                ),
                preg(
                    3,
                    "Una paciente requiere resección segmentaria de 4.5 cm de la vena porta durante una cirugía de Whipple en la que el páncreas es blando con conducto fino (alto riesgo de fístula pancreática). ¿Cuál injerto de interposición minimiza el riesgo infeccioso y trombótico?",
                    [
                        ("Prótesis sintética de PTFE de pared gruesa en contacto con el muñón pancreático", False, "Un injerto sintético adyacente a una posible fístula pancreática tiene altísimo riesgo de infección y trombosis catastrófica."),
                        ("Injerto autólogo (vena yugular interna o renal izquierda) o conducto tubular de peritoneo parietal", True, "Exacto: los materiales autólogos ofrecen excelente permeabilidad y resistencia frente a contaminación o secreción pancreática."),
                        ("Malla de polipropileno enrollada en cilindro", False, "Completamente inadecuada y letal como conducto vascular."),
                        ("Liga definitiva de la vena porta sin reconstrucción", False, "Ocasiona infarto venoso intestinal masivo y muerte casi inmediata."),
                    ],
                ),
                preg(
                    4,
                    "En una operación de Appleby modificada (pancreatectomía distal con resección en bloque del tronco celíaco), ¿qué arteria debe mantenerse íntegra y qué comprobación intraoperatoria es obligatoria antes de seccionar el tronco celíaco?",
                    [
                        ("Arteria gastroduodenal íntegra; pinzar el tronco celíaco y comprobar pulso y señal Doppler arterial hepática adecuada", True, "Exacto: el flujo hacia el hígado depende retrógradamente de la SMA vía arcada pancreaticoduodenal y arteria gastroduodenal."),
                        ("Arteria esplénica íntegra; confirmar pulso en la vena cava inferior", False, "La arteria esplénica se reseca junto con el cuerpo y el bazo en la operación de Appleby."),
                        ("Arteria cólica media íntegra; medir únicamente la presión venosa central", False, "No es la colateral hepática del tronco celíaco ni valora perfusión arterial del hígado."),
                        ("Arteria gástrica izquierda íntegra; realizar esplenorrafia parcial", False, "La gástrica izquierda nace del tronco celíaco y suele ligarse junto a este."),
                    ],
                ),
                preg(
                    5,
                    "Un paciente de 55 años con metástasis hepáticas colorrectales bilobares tras seis meses de quimioterapia combinada presenta un futuro remanente hepático estimado del 23 %. ¿Cuál es la conducta apropiada?",
                    [
                        ("Ejecutar una hepatectomía derecha ampliada directa porque todo valor >20 % es seguro", False, "Tras quimioterapia prolongada el umbral seguro sube a 30–35 %; operar con 23 % expone a insuficiencia hepática mortal."),
                        ("Descartar para siempre la cirugía y dar solo cuidados paliativos", False, "Existen estrategias eficaces de modulación para hacer crecer el futuro remanente hepático."),
                        ("Inducir hipertrofia del futuro remanente (embolización portal, LVD o estrategia en dos tiempos/mini-ALPPS) antes de la hepatectomía mayor", True, "Correcto: el daño sinusoidal por quimioterapia exige alcanzar >=30–35 % mediante modulación volumétrica y funcional previa."),
                        ("Realizar esplenectomía total aislada para duplicar de inmediato el tamaño hepático", False, "La esplenectomía no sustituye la embolización o partición para hipertrofiar el futuro remanente."),
                    ],
                ),
                preg(
                    6,
                    "En el ensayo aleatorizado multicéntrico LIGRO para metástasis colorrectales con futuro remanente insuficiente, ¿qué beneficio principal mostró ALPPS frente a la hepatectomía en dos tiempos clásica?",
                    [
                        ("Eliminación completa de la necesidad de tomografía o volumetría previa", False, "La volumetría antes del segundo tiempo sigue siendo esencial en ambos abordajes."),
                        ("Reducción del 100 % de las fugas biliares posoperatorias", False, "El ALPPS clásico no elimina las fugas biliares; mini-ALPPS busca precisamente disminuirlas."),
                        ("Tasa mucho mayor de finalización de la resección (92 % frente a 57 %) por hipertrofia acelerada sin esperar 6 a 8 semanas", True, "Exacto: ALPPS evitó el abandono interetapa por progresión o falta de crecimiento en metástasis colorrectales."),
                        ("Superioridad específica en colangiocarcinoma perihiliar cirrótico", False, "LIGRO incluyó metástasis colorrectales y el ALPPS clásico no se recomienda de rutina en colangiocarcinoma perihiliar."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es la característica distintiva de la técnica de privación venosa hepática (LVD) frente a la embolización portal percutánea clásica?",
                    [
                        ("Oclusión simultánea de la arteria hepática derecha y el colédoco distal", False, "Embolizar la arteria hepática y vía biliar causaría necrosis séptica fulminante del hígado."),
                        ("Embolización percutánea combinada de la vena porta y de una o dos venas suprahepáticas del lóbulo a resecar", True, "Exacto: suprimir el flujo de entrada portal y salida suprahepática evita colaterales y acelera sustancialmente la hipertrofia sin incisión en el tiempo 1."),
                        ("Reemplazo de la quimioterapia sistémica por ablación térmica total del hígado", False, "LVD es una técnica radiológica de hipertrofia, no una ablación sistémica."),
                        ("Transección parenquimatosa quirúrgica total con electrocauterio en dos sesiones", False, "Esa descripción corresponde al ALPPS quirúrgico, no a la LVD percutánea."),
                    ],
                ),
                preg(
                    8,
                    "En el día cinco tras una hepatectomía derecha ampliada, el paciente tiene bilirrubina total de 6.4 mg/dL (>100 µmol/L), tiempo de protrombina de 38 % y ascitis incipiente. ¿Qué estudio vascular y qué concepto clínico aplican de inmediato?",
                    [
                        ("Indicar dieta hiperproteica agresiva y dar de alta sin imagen", False, "Puede precipitar encefalopatía y muerte por fallo hepático no estudiado."),
                        ("Administrar dosis altas de paracetamol endovenoso para controlar molestias", False, "El paracetamol está contraindicado en insuficiencia hepática aguda poshepatectomía."),
                        ("Repetir únicamente marcadores tumorales CA 19-9 en un mes", False, "Irrelevante ante una emergencia funcional aguda."),
                        ("Cumple regla 50-50 de insuficiencia hepática poshepatectomía; solicitar Doppler portal/suprahepático y colangio/TC urgentes para descartar trombosis, colección séptica u obstrucción biliar", True, "Exacto: reconocer criterios ISGLS y excluir causas mecánicas o sépticas corregibles es crucial para el rescate intensivo."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Dos retos HPB: adenocarcinoma borderline y metástasis colorrectales bilobares",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras a una mujer de 61 años con adenocarcinoma de cabeza pancreática borderline resecable que tras 4 meses de FOLFIRINOX redujo CA 19-9 de 620 a 78 U/mL. Persiste contacto focal de 200° en la vena porta derecha con arteria mesentérica superior rodeada solo por tejido fibroso menor de 90°. ¿Qué plan defines?",
                        "opciones": [
                            {"t": "Explorar con táctica artery-first hacia la SMA, biopsia congelada del margen si procede y, confirmada la viabilidad arterial, realizar resección en bloque de la vena porta según tipo ISGPS necesario", "ok": True, "ir": "n2", "fb": "Estrategia impecable R4: aprovechas la excelente respuesta biológica neoadyuvante y proteges la decisión antes del punto de no retorno."},
                            {"t": "Transecar primero el cuello pancreático y revisar la arteria mesentérica superior al final de la cirugía", "ok": False, "ir": "n1", "fb": "Riesgo inaceptable de quedar comprometido a una resección R2 tras seccionar el páncreas."},
                            {"t": "Descartar para siempre la cirugía porque la tomografía no desapareció el contacto venoso", "ok": False, "ir": "n1", "fb": "La tomografía sobreestima fibrosis posneoadyuvancia; el descenso de CA 19-9 respalda exploración curativa."},
                        ],
                    },
                    "n2": {
                        "texto": "La arteria mesentérica superior se despega limpia y el tumor solo infiltra un segmento de 2.5 cm de la vena porta. Ejecutas una maniobra de Cattell-Braasch y los cabos se aproximan sin tensión. ¿Qué reconstrucción completas y qué verificas antes de cerrar?",
                        "opciones": [
                            {"t": "ISGPS tipo 4 con tubo sintético de PTFE muy tenso para comprimir la fuga", "ok": False, "ir": "n2", "fb": "Innecesario si los cabos aproximan sin tensión y riesgoso por infección e hipercoagulabilidad."},
                            {"t": "ISGPS tipo 3 (anastomosis término-terminal con factor de crecimiento evitando torsión axial) y confirmación de flujo con Doppler intraoperatorio", "ok": True, "ir": "n3", "fb": "Técnica de libro de texto: reconstrucción primaria segura sin material protésico y flujo portal verificado."},
                            {"t": "Ligadura simple portal sin anastomosis porque el flujo arterial basta", "ok": False, "ir": "n2", "fb": "Provoca congestión e infarto venoso intestinal mortal."},
                        ],
                    },
                    "n3": {
                        "texto": "La misma semana revisas a un paciente de 52 años con metástasis colorrectales bilobares extensas sin lesiones en los segmentos 2 y 3 (FLR estimado de 18 % tras quimioterapia), excelente estado funcional y necesidad de limpiar una lesión en el segmento 4b. ¿Qué opción moderna maximiza la hipertrofia con menor morbilidad?",
                        "opciones": [
                            {"t": "Hepatectomía derecha ampliada directa sin preparación", "ok": False, "ir": "n3", "fb": "FLR de 18 % tras quimioterapia produce insuficiencia hepática mortal."},
                            {"t": "ALPPS clásico completo con disección hiliar agresiva en un paciente con hígado colestásico", "ok": False, "ir": "n3", "fb": "Aumenta innecesariamente fugas biliares y morbilidad cuando existen alternativas menos invasivas."},
                            {"t": "Evaluar estrategia mini-ALPPS o doble embolización venosa hepática/portal (LVD) junto con limpieza focal y volumetría más prueba funcional previa al segundo tiempo", "ok": True, "ir": "fin", "fb": "Criterio HPB contemporáneo: aceleras el crecimiento del remanente evitando el exceso de trauma del ALPPS clásico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque HPB complejo superado con nivel R4: artery-first, reconstrucción portal ISGPS tipo 3, Doppler intraoperatorio y selección precisa entre mini-ALPPS y LVD.",
                    },
                },
            },
            "guias": [
                {"nombre": "ISGPS — Borderline Resectable Pancreatic Cancer Consensus Statement (Surgery)", "anio": 2014, "url": "https://doi.org/10.1016/j.surg.2014.02.001"},
                {"nombre": "ISGPS — Extended Pancreatectomy in Pancreatic Ductal Adenocarcinoma (Surgery)", "anio": 2014, "url": "https://doi.org/10.1016/j.surg.2014.02.009"},
                {"nombre": "ESMO — Pancreatic Cancer Clinical Practice Guideline (Annals of Oncology)", "anio": 2023, "url": "https://doi.org/10.1016/j.annonc.2023.08.009"},
                {"nombre": "LIGRO Trial — ALPPS vs. Two-Stage Hepatectomy in Colorectal Liver Metastases (Annals of Surgery)", "anio": 2018, "url": "https://doi.org/10.1097/SLA.0000000000002511"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b1-endocrina-reoperaciones-cervicales",
            "numero": 4,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Cirugía endocrina compleja y reoperaciones cervicales",
            "subtitulo": "Reintervención en cáncer de tiroides recurrente o persistente, laringoscopía preoperatoria obligatoria, abordaje lateral «back-door», monitorización nerviosa intraoperatoria (algoritmo LOS), hiperparatiroidismo persistente con 4D-TC/PET-colina, PTH Miami y criopreservación",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Mapeo cervical y laringoscopía obligatoria, abordaje lateral back-door, secuencia IONM V1-R1-R2-V2 y algoritmo LOS con tiroidectomía en dos tiempos, 4D-TC/PET-colina y criterios de Miami",
            "preguntaInicial": "Una mujer de 46 años con antecedente de tiroidectomía total hace tres años por carcinoma papilar presenta tiroglobulina en ascenso y una adenopatía sospechosa de 1.3 cm en el compartimento central derecho confirmada por biopsia; su voz suena normal: ¿qué estudio funcional laríngeo es obligatorio antes de reoperar, cómo evitas la cicatriz fibrosa del lecho previo y qué decides si pierdes la señal del nervio laríngeo recurrente al iniciar la disección?",
            "resumen": {
                "intro": "Las reoperaciones cervicales por cáncer de tiroides recurrente o hiperparatiroidismo persistente multiplican entre tres y cinco veces el riesgo de lesión del nervio laríngeo recurrente e hipoparatiroidismo permanente. La fibrosis borra los planos embriológicos habituales y exige una disciplina quirúrgica rigurosa basada en confirmación diagnóstica y localización precisa, evaluación laríngea preoperatoria obligatoria, abordajes laterales vírgenes, monitorización nerviosa intraoperatoria sistematizada y preservación paratiroidea activa.",
                "secciones": [
                    {
                        "titulo": "Estudio preoperatorio integral en cáncer de tiroides recurrente o persistente",
                        "rotulos": [
                            "Confirmación citológica y lavado",
                            "USG de compartimentos I–VII",
                            "TC/PET según avidez de yodo",
                            "Laringoscopía preoperatoria",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b1-svg-endocrina-reoperaciones",
                            "Flujo decisional en reoperación cervical: mapeo y laringoscopía, abordaje back-door, secuencia IONM/LOS y rescate en hiperparatiroidismo persistente.",
                        ),
                        "puntos": [
                            "Antes de decidir una reintervención por enfermedad persistente (detectada antes de los seis meses) o recurrente (posterior a los seis meses), resulta imprescindible distinguir entre tejido residual indolente milimétrico vigilable y enfermedad estructural clínicamente relevante. Todo ganglio candidato a resección —habitualmente mayor de 8 a 10 milímetros en el compartimento central o mayor de 10 milímetros en compartimentos laterales— requiere confirmación mediante biopsia por aspiración con aguja fina añadiendo medición de tiroglobulina (o calcitonina en medular) en el lavado de la aguja.",
                            "El ultrasonido cervical de alta resolución con mapeo sistemático de los compartimentos I al VII representa el estudio anatómico fundamental: documenta relación con tráquea, esófago, arteria carótida y vena yugular interna. Se complementa con biomarcadores dinámicos: tiroglobulina sérica y anticuerpos antitiroglobulina (con tiempo de duplicación) en carcinoma diferenciado, o calcitonina y antígeno carcinoembrionario en carcinoma medular.",
                            "La tomografía computarizada de cuello y tórax con contraste yodado (recordando que en carcinomas diferenciados no invalida indefinidamente el yodo radiactivo si se planifica adecuadamente) o la resonancia magnética resultan indispensables ante sospecha de extensión mediastinal, invasión traqueoesofágica o adenopatías profundas retrofaríngeas. En tumores desdiferenciados no ávidos de yodo radiactivo, el PET-TC con fluorodesoxiglucosa detecta focos ocultos a distancia que podrían cambiar la conducta.",
                            "La nasofibrolaringoscopía flexible preoperatoria es absolutamente obligatoria en toda reoperación cervical tiroidea o paratiroidea, incluso si el paciente refiere una voz perfectamente normal. Hasta 30 a 50 % de las parálisis unilaterales del nervio laríngeo recurrente cursan de manera asintomática por compensación contralateral; ignorar que solo queda un nervio funcional convierte un accidente intraoperatorio en una parálisis bilateral con asfixia aguda.",
                        ],
                    },
                    {
                        "titulo": "Abordaje lateral «back-door» y manejo de invasión aerodigestiva",
                        "rotulos": [
                            "Plano virgen entre ECM y cinta",
                            "Localización de carótida y vago",
                            "Control del nervio recurrente",
                            "Tráquea y afeitado selectivo",
                        ],
                        "puntos": [
                            "Entrar nuevamente por la línea media anterior obliga a atravesar la cicatriz fibrosa más densa entre los músculos esternohioideos y la tráquea, elevando drásticamente el riesgo de avulsión nerviosa y sangrado. Por ello el estándar en reintervención tiroidea o paratiroidea es el abordaje lateral o posterior («back-door»), disecando el plano fascial virgen comprendido entre el borde anterior del músculo esternocleidomastoideo (ECM) y el borde lateral de los músculos pretiroideos.",
                            "Una vez abierta esa ventana lateral intacta se retrae el músculo ECM y la vaina carotídea hacia fuera y los músculos pretiroideos junto con el remanente tiroideo hacia dentro. Esto permite identificar primero la arteria carótida común, la vena yugular interna y el nervio vago (listo para estimulación de referencia V1), para después descender hacia la fascia prevertebral y abordar el compartimento central y el surco traqueoesofágico desde atrás hacia adelante.",
                            "Para disminuir la morbilidad recurrente no se recomienda hacer «excisión selectiva de un solo ganglio aislado» (berry picking) en el cuello lateral previamente virgen; si se demuestra metástasis lateral se ejecuta disección ganglionar funcional formal por compartimentos (usualmente niveles IIa–Vb) preservando la vena yugular interna, el nervio espinal accesorio y la cadena simpática cervical, evitando además el conducto torácico izquierdo en el nivel IV.",
                            "Cuando el carcinoma recurrente infiltra superficialmente el pericondrio o la capa externa traqueal sin penetrar la mucosa ni la luz, un afeitado tangencial cuidadoso (shave excision) permite resección microscópicamente adecuada con preservación funcional y adyuvancia posterior. Si existe invasión transmural hacia la luz traqueal o esofágica, se requiere resección en ventana o resección traqueal segmentaria con anastomosis término-terminal realizada en equipo conjunto con cirugía torácica u otorrinolaringología.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante la reoperación de una recurrencia paratraqueal derecha descubres mediante broncoscopía previa que el tumor solo adhiere a la cara externa de un anillo traqueal sin invadir la submucosa ni la luz. ¿Qué maniobra oncológica y qué abordaje minimizan el riesgo sobre el nervio laríngeo recurrente?",
                            "respuesta": "Acceder por abordaje lateral posterior («back-door») entre el borde anterior del esternocleidomastoideo y los músculos pretiroideos para identificar temprano el vago y el recurrente en plano virgen, realizando una resección tangencial (afeitado o shave) cuidando preservar la luz traqueal y la integridad nerviosa.",
                        },
                    },
                    {
                        "titulo": "Monitorización nerviosa intraoperatoria (IONM) y algoritmo de pérdida de señal (LOS)",
                        "rotulos": [
                            "Intermitente frente a continua",
                            "Secuencia V1-R1-R2-V2",
                            "LOS tipo 1 y tipo 2",
                            "Tiroidectomía en dos tiempos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-tiroides-eje",
                            "Eje hipotálamo-hipófisis-tiroides, anatomía hormonal y seguimiento con biomarcadores (tiroglobulina y TSH) en el cáncer de tiroides recurrente.",
                        ),
                        "puntos": [
                            "En toda reoperación tiroidea o cervical compleja la monitorización nerviosa intraoperatoria (IONM) mediante tubo endotraqueal electromiográfico ofrece un mapa funcional decisivo. Mientras la monitorización intermitente verifica el nervio mediante sonda bipolar o monopolar al estimularlo puntualmente, la monitorización continua (APS) coloca un electrodo en el nervio vago que envía pulsos periódicos y alerta en tiempo real sobre caídas precoces de amplitud o aumentos de latencia causados por tracción antes de que el daño sea irreversible.",
                            "Para garantizar la validez técnica de la señal, el grupo internacional INMSG exige documentar cuatro pasos estandarizados: V1 (estimulación del nervio vago antes de iniciar la disección), R1 (estimulación del recurrente al localizarlo), R2 (estimulación del recurrente al concluir la resección) y V2 (estimulación vagal final proximal al sitio quirúrgico). Solo una señal V2 conservada garantiza la integridad funcional real de todo el trayecto laríngeo recurrente.",
                            "La pérdida de señal (LOS) se define como una amplitud electromiográfica menor de 100 microvoltios tras estimulación adecuada en un paciente con buena señal inicial V1. Debe seguirse un algoritmo de resolución inmediato: primero descartar fallas técnicas (posición del tubo endotraqueal rotado, desconexión de electrodos, sangre en la interfaz o bloqueo neuromuscular residual con el anestesiólogo) y estimular el nervio vago contralateral (si este responde, la falla es verdadera).",
                            "La LOS verdadera se clasifica en tipo 1 (segmentaria o focal, con punto distal excitable y proximal mudo por pinzamiento, ligadura, tracción focal o calor) y tipo 2 (global en todo el trayecto, frecuentemente por tracción reversible). Según INMSG 2018, ante LOS confirmada en el primer lado debe diferirse el lado contralateral (tiroidectomía en dos tiempos) para prevenir parálisis bilateral.",
                        ],
                        "ejercicio": {
                            "pregunta": "Durante una reoperación tiroidea bilateral pierdes súbitamente la señal del nervio laríngeo recurrente derecho (<100 µV) después de disecar el ligamento de Berry. Compruebas la posición del tubo con el anestesiólogo, no hay relajante neuromuscular y al estimular el vago izquierdo obtienes 950 µV. ¿Qué decisión inmediata exige la guía INMSG?",
                            "respuesta": "Se trata de una pérdida de señal verdadera confirmada en el lado derecho. Debes completar de forma segura la hemitiroidectomía derecha, explorar cuidadosamente si existe clip o sutura compresiva reversible, pero abortar la disección del lado izquierdo para realizar una tiroidectomía en dos tiempos una vez recuperada la movilidad laríngea en laringoscopía.",
                        },
                    },
                    {
                        "titulo": "Hiperparatiroidismo persistente o recurrente: diagnóstico y localización",
                        "rotulos": [
                            "Persistente frente a recurrente",
                            "Reconfirmar bioquímica previa",
                            "4D-TC, sestamibi y PET-colina",
                            "Muestreo venoso selectivo",
                        ],
                        "puntos": [
                            "El hiperparatiroidismo primario se define como persistente cuando la hipercalcemia con hormona paratiroidea (PTH) inapropiadamente normal o elevada persiste o reaparece antes de los seis meses tras la primera cirugía (frecuentemente por adenoma ectópico omitido o enfermedad multiglandular no reconocida), y como recurrente cuando surge después de seis meses de normocalcemia documentada.",
                            "Antes de pensar en localizar una glándula oculta resulta imperativo reconfirmar el diagnóstico bioquímico: descartar causas secundarias (déficit de vitamina D, enfermedad renal crónica o fármacos como litio y tiazidas) y especialmente excluir hipercalcemia hipocalciúrica familiar mediante relación de depuración calcio/creatinina en orina de 24 horas (<0.01 sugiere variante genética no quirúrgica). También se revisan obligatoriamente notas quirúrgicas, reportes de patología y láminas previas.",
                            "Las reoperaciones paratiroideas exigen localizar la lesión con máxima precisión, idealmente logrando concordancia de al menos dos modalidades no invasivas. Además del ultrasonido cervical experto y la gammagrafía con tecnecio-99m sestamibi integrada con SPECT/TC, la tomografía computarizada en cuatro dimensiones (4D-TC) demuestra excelente resolución en cuellos operados y glándulas ectópicas mediastinales o retroesofágicas. En estudios negativos o discordantes, el PET-TC con 18F-colina (o 11C-metionina) ofrece la mayor sensibilidad contemporánea.",
                            "Cuando todas las técnicas de imagen no invasiva fracasan o discrepan de manera irreconciliable en un paciente con indicación quirúrgica inequívoca, el muestreo venoso cervical y mediastinal selectivo para PTH puede lateralizar el gradiente hormonal hacia una región anatómica concreta y guiar la exploración enfocada, aunque su carácter invasivo lo reserva para centros terciarios de radiología intervencionista.",
                        ],
                    },
                    {
                        "titulo": "Táctica intraoperatoria paratiroidea: criterios de Miami y rescate del hipoparatiroidismo",
                        "rotulos": [
                            "Criterios de Miami (PTH-IO)",
                            "Limitación en multiglandular",
                            "Localizaciones ectópicas típicas",
                            "Autotrasplante y criopreservación",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-suprarrenal-calcio",
                            "Regulación del eje calcio-paratohormona y bases metabólicas esenciales para interpretar el descenso de PTH intraoperatoria y prevenir la hipocalcemia grave.",
                        ),
                        "puntos": [
                            "La medición de PTH intraoperatoria (aprovechando su vida media plasmática de apenas tres a cinco minutos) guía la suficiencia de la extirpación en reoperaciones. El criterio de Miami considera curación bioquímica un descenso igual o mayor al 50 % del nivel de PTH a los diez minutos tras extirpar el adenoma en comparación con la muestra basal más alta obtenida preincisión o preexcisión.",
                            "En hiperplasia multiglandular o reoperaciones complejas, un descenso de 50 % aislado puede arrojar falsos positivos; por ello varios centros endocrinos exigen además que el valor descienda al rango normal de referencia (o repetir muestra a los 20 minutos) si existe sospecha de segunda glándula hiperfuncionante o concordancia dudosa en la imagen.",
                            "Conocer la embriología evita fracasos en la búsqueda de adenomas perdidos: las glándulas superiores ectópicas suelen migrar hacia el surco traqueoesofágico, espacio retroesofágico o mediastino posterior; las inferiores ectópicas pueden alojarse en el timo (lengüeta cervical o mediastino anterior), dentro de la vaina carotídea o en ubicación intratiroidea, exigiendo en casos seleccionados exploración tímica o lobectomía dirigida.",
                            "Para prevenir el hipoparatiroidismo permanente, se diseca la cápsula preservando ramas terminales nutricias. Si una paratiroides queda desvascularizada o se extirpa la última glándula conocida, se realiza autotrasplante inmediato previa biopsia congelada (10 a 15 fragmentos de 1 mm en músculo braquiorradial no dominante o ECM) o criopreservación para reimplante diferido.",
                        ],
                        "ejercicio": {
                            "pregunta": "A los diez minutos de extirpar un adenoma ectópico en reoperación, la PTH baja de 210 a 82 pg/mL (descenso de 61 %) y la última glándula paratiroides viable queda isquémica. ¿Qué decides?",
                            "respuesta": "Se cumple el criterio de Miami (>=50 % a los 10 minutos); confirmar tejido paratiroideo en congelación y realizar autotrasplante inmediato en músculo braquiorradial o ECM para prevenir hipoparatiroidismo permanente.",
                        },
                    },
                    {
                        "titulo": "Prevención de parálisis bilateral y manejo de complicaciones cervicales graves",
                        "rotulos": [
                            "Hematoma cervical expansivo",
                            "Parálisis bilateral y vía aérea",
                            "Fuga quilosa cervical izquierda",
                            "Hipocalcemia sintomática aguda",
                        ],
                        "puntos": [
                            "El hematoma cervical expansivo posoperatorio es una urgencia letal en los primeros minutos por compresión traqueal venosa y edema laríngeo supraglótico. Ante estridor, sensación de asfixia, abombamiento tenso del cuello o agitación no debe aguardarse traslado a quirófano: se abren inmediatamente las suturas cutáneas y musculares al pie de la cama para descomprimir la vía aérea antes de intubar y revisar hemostasia.",
                            "Si ocurre parálisis bilateral de cuerdas vocales —evento evitable en la enorme mayoría de los casos respetando la laringoscopía preoperatoria y el algoritmo LOS de INMSG—, se manifiesta tras la extubación como estridor inspiratorio grave con voz paradójicamente conservada (cuerdas en posición paramediana). Exige aseguramiento inmediato de la vía aérea (intubación orotraqueal y eventual traqueostomía o lateralización glótica diferida).",
                            "Tras disección lateral izquierda del nivel IV puede surgir una fístula quilosa por lesión del conducto torácico. Su manejo inicial combina compresión suave, dieta libre de grasas con triglicéridos de cadena media (o ayuno con nutrición parenteral total en alto gasto), octreótido y drenaje cerrado; cuando supera 500 a 1,000 mL/día pese a medidas óptimas, requiere reexploración y ligadura directa del conducto o sellado con colgajo muscular.",
                            "La hipocalcemia posoperatoria aguda por aturdimiento o pérdida paratiroidea (agravada por síndrome de hueso hambriento tras resección de un adenoma voluminoso) se detecta vigilando calcio iónico, PTH temprana y signos de Chvostek o Trousseau. La aparición de parestesias progresivas, espasmo carpopedal o prolongación del intervalo QT obliga a gluconato de calcio intravenoso inmediato junto con calcio oral, calcitriol y corrección paralela de hipomagnesemia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Estudios de localización en hiperparatiroidismo persistente o recurrente",
                    "columnas": ["Modalidad", "Ventaja clave en reoperación", "Limitación principal", "Rol en algoritmo"],
                    "filas": [
                        ["USG cervical + SPECT/TC sestamibi", "Accesibles; anatomía y función", "Menor sensibilidad en fibrosis/pequeños", "Primera línea concordante"],
                        ["4D-TC paratiroidea", "Excelente resolución en ectópicos/cuello operado", "Radiación y contraste yodado", "Primera/segunda línea preferente"],
                        ["PET-TC con 18F-colina", "Sensibilidad >90 % en negativos/discordantes", "Menor disponibilidad y costo", "Rescate no invasivo líder"],
                        ["Muestreo venoso selectivo", "Lateraliza gradiente de PTH en ocultos", "Invasivo, operador-dependiente", "Último recurso preoperatorio"],
                    ],
                },
                "banderas_rojas": [
                    "Reoperar el cuello por cáncer tiroideo o paratiroides sin realizar nasofibrolaringoscopía flexible previa para confirmar la movilidad de ambas cuerdas vocales.",
                    "Continuar la disección del lado contralateral tras confirmar una pérdida de señal verdadera (LOS) en el primer lado, arriesgando parálisis bilateral de cuerdas vocales.",
                    "Avanzar a ciegas por la cicatriz fibrosa de la línea media anterior en lugar de utilizar el abordaje lateral posterior («back-door»).",
                    "Reintervenir un hiperparatiroidismo sin haber descartado hipercalcemia hipocalciúrica familiar ni revisado patología e informes operatorios previos.",
                    "Esperar traslado a quirófano sin abrir inmediatamente la herida al pie de la cama ante un hematoma cervical expansivo con estridor e hipoxia.",
                ],
                "perlas": [
                    "Hasta 30–50 % de las parálisis unilaterales del nervio laríngeo recurrente son asintomáticas: la voz normal no exime nunca de la laringoscopía preoperatoria.",
                    "El abordaje «back-door» entre ECM y músculos pretiroideos alcanza la vaina carotídea y el nervio en tejido virgen evitando la fibrosis medial.",
                    "La secuencia INMSG V1-R1-R2-V2 valida el sistema IONM; ante LOS confirmada en el primer lado, la tiroidectomía en dos tiempos salva la vía aérea.",
                    "En hiperparatiroidismo persistente, la 4D-TC y el PET-TC con 18F-colina rescatan adenomas ectópicos invisibles para ultrasonido y sestamibi.",
                    "El criterio de Miami exige una caída de PTH intraoperatoria >=50 % a los 10 minutos; en sospecha multiglandular conviene verificar normalización.",
                    "Ante la pérdida o isquemia de la última glándula paratiroides conocida, el autotrasplante (o criopreservación) previene el hipoparatiroidismo permanente.",
                ],
            },
            "guion": {
                "entrada": "En cirugía endocrina compleja, la reoperación cervical es el verdadero examen de sangre fría para el cirujano R4. Revisaremos cómo evitar la parálisis bilateral de cuerdas vocales con laringoscopía y algoritmo LOS, cómo entrar por el abordaje back-door y cómo rescatar un hiperparatiroidismo persistente.",
                "puentes": [
                    "Arranquemos con el estudio obligatorio previo en cáncer tiroideo recurrente y por qué la voz normal jamás sustituye a la laringoscopía.",
                    "Veamos en detalle cómo entrar por el plano virgen lateral back-door y cuándo basta un afeitado traqueal superficial.",
                    "Repasemos la monitorización nerviosa continua e intermitente, la secuencia V1-R1-R2-V2 y la conducta ante pérdida de señal confirmada.",
                    "Pasemos al hiperparatiroidismo persistente o recurrente: descartar variantes genéticas y combinar 4D-TC, sestamibi y PET con 18F-colina.",
                    "Analicemos la PTH intraoperatoria con los criterios de Miami, la anatomía ectópica y el autotrasplante o criopreservación paratiroidea.",
                    "Cerremos con las cuatro urgencias posoperatorias cervicales: hematoma expansivo, parálisis bilateral, fuga quilosa e hipocalcemia aguda.",
                ],
                "cierre": "Cada reintervención cervical exitosa se decide en silencio antes del bisturí: documenta las cuerdas vocales, entra por planos laterales vírgenes, respeta el algoritmo LOS y protege siempre al menos una paratiroides viable.",
            },
            "tarjetas": [
                card("¿Por qué la nasofibrolaringoscopía flexible preoperatoria es obligatoria en toda reoperación tiroidea incluso cuando el paciente tiene voz normal?", "Porque entre 30 y 50 % de las parálisis unilaterales del nervio laríngeo recurrente son asintomáticas por compensación contralateral; ignorar un único nervio útil arriesga parálisis bilateral con asfixia."),
                card("¿Qué estructura anatómica delimita el plano virgen de entrada en el abordaje lateral o posterior («back-door») en reoperación cervical?", "El espacio fascial entre el borde anterior del músculo esternocleidomastoideo (ECM) y el borde lateral de los músculos pretiroideos, llegando directamente a la vaina carotídea."),
                card("¿Qué cuatro estimulaciones componen el protocolo estandarizado V1-R1-R2-V2 del grupo INMSG en monitorización nerviosa intraoperatoria?", "V1: nervio vago pre-disección; R1: nervio laríngeo recurrente al identificarlo; R2: recurrente al finalizar la resección; y V2: nervio vago pos-resección proximal al campo quirúrgico."),
                card("¿Qué amplitud electromiográfica define pérdida de señal (LOS) en IONM y cómo se diferencia tipo 1 de tipo 2?", "Amplitud <100 µV tras buena señal inicial V1. Tipo 1 es segmentaria/focal (punto distal excitable y proximal mudo); tipo 2 es global/difusa en todo el trayecto nervioso."),
                card("¿Cuál es la conducta recomendada por la guía INMSG 2018 ante una pérdida de señal verdadera confirmada en el primer lado durante cirugía bilateral?", "Detener la intervención y diferir la lobectomía contralateral (tiroidectomía en dos tiempos) hasta documentar recuperación en laringoscopía, evitando la parálisis bilateral de cuerdas vocales."),
                card("¿Qué diferencia temporal separa un hiperparatiroidismo primario persistente de uno recurrente tras paratiroidectomía?", "Persistente: hipercalcemia con PTH inapropiada que continúa o reaparece antes de los 6 meses; recurrente: reaparición después de al menos 6 meses de normocalcemia documentada."),
                card("¿Qué condición hereditaria benigna debe descartarse bioquímicamente antes de reoperar un hiperparatiroidismo persistente?", "La hipercalcemia hipocalciúrica familiar, mediante el cálculo de la relación de depuración calcio/creatinina en orina de 24 horas (<0.01 sugiere dicha entidad no quirúrgica)."),
                card("¿Qué estudio no invasivo ofrece la mayor sensibilidad contemporánea cuando el ultrasonido y el sestamibi son negativos o discordantes en reoperación paratiroidea?", "El PET-TC con 18F-colina (o 11C-metionina como alternativa), frecuentemente complementado con tomografía en cuatro dimensiones (4D-TC) para detalle anatómico fino."),
                card("¿En qué consiste el criterio de Miami para confirmar curación bioquímica con PTH intraoperatoria en paratiroidectomía?", "Un descenso >=50 % de la PTH plasmática medido a los 10 minutos tras la extirpación del adenoma respecto al valor basal preincisión o preexcisión más alto."),
                card("¿Qué localizaciones ectópicas típicas debe explorar el cirujano cuando no halla una paratiroides superior frente a una inferior?", "Superiores: surco traqueoesofágico, espacio retroesofágico o mediastino posterior. Inferiores: timo cervical/mediastino anterior, vaina carotídea o localización intratiroidea."),
                card("¿Cómo y dónde se realiza el autotrasplante inmediato de una glándula paratiroides viable pero desvascularizada (previa confirmación histológica)?", "Se fragmenta en 10 a 15 pequeños trozos (~1 mm) que se implantan en bolsillos individuales dentro del músculo braquiorradial del antebrazo no dominante o en el esternocleidomastoideo."),
                card("¿Cuál es la conducta vital inmediata al pie de la cama ante un hematoma cervical expansivo posoperatorio con estridor e hipoxia?", "Abrir inmediatamente las suturas cutáneas y musculares profundas para descomprimir la tráquea antes de trasladar al paciente, seguido de intubación asegurada y revisión en quirófano."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una paciente de 48 años con antecedente de lobectomía derecha por carcinoma papilar hace cuatro años requiere completar tiroidectomía izquierda por recidiva ganglionar confirmada. Habla con voz normal y sin disnea. ¿Qué evaluación es obligatoria antes de programarla?",
                    [
                        ("Nasofibrolaringoscopía flexible preoperatoria para documentar movilidad de ambas cuerdas vocales", True, "Exacto: hasta la mitad de las parálisis unilaterales son asintomáticas; confirmar si la cuerda derecha es funcional cambia radicalmente el riesgo y la estrategia."),
                        ("Ninguna evaluación laríngea porque la voz normal excluye lesión del recurrente", False, "Error peligroso: la compensación contralateral enmascara frecuentemente parálisis unilaterales previas."),
                        ("Solo una radiografía simple lateral de cuello en espiración", False, "No evalúa la función motora de las cuerdas vocales."),
                        ("Broncoscopía rígida bajo anestesia general de rutina en todos los casos", False, "Solo se reserva si existe sospecha por imagen de invasión traqueal intraluminal."),
                    ],
                ),
                preg(
                    2,
                    "Al reintervenir un lecho tiroideo derecho fibroso por recurrencia paratraqueal, ¿qué ruta quirúrgica permite alcanzar el nervio vago y el recurrente en un plano anatómico menos cicatricial?",
                    [
                        ("Incisión vertical directa a través de la tráquea cervical anterior", False, "Destruye innecesariamente la vía aérea y no localiza el nervio de manera segura."),
                        ("Abordaje lateral posterior («back-door») entre el borde anterior del esternocleidomastoideo y el borde lateral de los músculos pretiroideos", True, "Correcto: el plano lateral hacia la vaina carotídea suele estar libre de fibrosis, permitiendo identificar vago y recurrente antes de abordar el lecho medial."),
                        ("Entrar únicamente por la línea media separando con electrocauterio monopolar a máxima potencia", False, "Aumenta el riesgo de lesión térmica y avulsión directa del recurrente inmerso en fibrosis."),
                        ("Abordaje submandibular transverso desde el nivel I", False, "No proporciona acceso seguro al surco traqueoesofágico inferior."),
                    ],
                ),
                preg(
                    3,
                    "Durante una reoperación tiroidea bilateral con monitorización nerviosa continua se confirma una pérdida de señal verdadera en el primer lado (amplitud <100 µV, tubo verificado y vago contralateral normal). ¿Qué recomienda la guía INMSG 2018?",
                    [
                        ("Extirpar rápidamente el lado contralateral porque ya no existe forma de evitar la lesión", False, "Exponer el segundo nervio ante un primero lesionado puede causar parálisis bilateral y traqueostomía."),
                        ("Administrar bloqueo neuromuscular profundo para silenciar las alarmas del monitor", False, "Inutilizaría la monitorización nerviosa y agravaría el peligro quirúrgico."),
                        ("Concluir el primer lado y diferir la resección contralateral (tiroidectomía en dos tiempos) tras confirmar recuperación laríngea", True, "Exacto: el staging quirúrgico tras LOS confirmada evita casi por completo la parálisis bilateral de cuerdas vocales."),
                        ("Realizar sutura inmediata de ambas cuerdas vocales para prevenir estridor", False, "Las cuerdas suturadas entre sí provocarían obstrucción respiratoria inmediata."),
                    ],
                ),
                preg(
                    4,
                    "Un paciente refiere calcio sérico de 11.4 mg/dL y PTH de 98 pg/mL cuatro meses después de una paratiroidectomía donde no se halló adenoma. ¿Cómo clasificas el cuadro y qué descarte bioquímico previo es indispensable?",
                    [
                        ("Hiperparatiroidismo recurrente; omitir estudios urinarios y reoperar mañana", False, "Antes de los seis meses se clasifica como persistente y jamás debe reoperarse a ciegas."),
                        ("Enfermedad paratiroidea curada por efecto rebote fisiológico", False, "Hipercalcemia con PTH elevada refleja autonomía persistente, no curación."),
                        ("Hipoparatiroidismo posoperatorio secundario a déficit de magnesio", False, "El hipoparatiroidismo cursa con hipocalcemia y PTH baja, exactamente lo opuesto."),
                        ("Hiperparatiroidismo persistente; revisar notas/patología y descartar hipercalcemia hipocalciúrica familiar con depuración calcio/creatinina en orina de 24 horas", True, "Correcto: el plazo <6 meses define persistencia y la relación <0.01 evita una reoperación innecesaria en variante familiar."),
                    ],
                ),
                preg(
                    5,
                    "En un paciente con hiperparatiroidismo persistente bioquímicamente confirmado, el ultrasonido cervical y el sestamibi con SPECT/TC resultan negativos. ¿Qué par de estudios no invasivos ofrece mayor sensibilidad para localizar un adenoma ectópico oculto?",
                    [
                        ("4D-TC paratiroidea y PET-TC con 18F-colina", True, "Exacto: la combinación de alta resolución anatómica (4D-TC) y gran sensibilidad funcional (PET 18F-colina) lidera el rescate en casos discordantes o negativos."),
                        ("Gammagrafía ósea corporal total y radiografía de manos", False, "Muestran repercusión esquelética tardía pero no localizan el adenoma cervical ni mediastinal."),
                        ("Radiografía simple de tórax y esofagograma con bario", False, "Carecen de sensibilidad útil para localizar adenomas paratiroideos milimétricos."),
                        ("PET-TC con fluorodesoxiglucosa de rutina únicamente", False, "Los adenomas paratiroideos benignos suelen tener muy baja avidez para fluorodesoxiglucosa."),
                    ],
                ),
                preg(
                    6,
                    "Durante una reoperación paratiroidea la PTH basal preexcisión es de 180 pg/mL. A los diez minutos de retirar un nódulo retroesofágico de 1.5 cm, la PTH resulta en 62 pg/mL (descenso de 65 %) dentro del rango normal. Según los criterios de Miami, ¿qué concluyes?",
                    [
                        ("Falla total de la resección; debe realizarse tiroidectomía total de rescate", False, "Una caída de 65 % cumple holgadamente los criterios de éxito bioquímico."),
                        ("Cumple criterio de Miami (descenso >=50 % a los 10 minutos) compatible con resección exitosa del adenoma hiperfuncionante", True, "Correcto: el descenso rápido >=50 % —y más aún hacia rango normal— apoya curación bioquímica y permite finalizar."),
                        ("Obliga a realizar muestreo venoso selectivo intraoperatorio inmediato", False, "Innecesario tras una caída clara y normalización de la PTH."),
                        ("Confirma carcinoma paratiroideo metastásico al pulmón", False, "La caída abrupta descarta carga hormonal residual activa."),
                    ],
                ),
                preg(
                    7,
                    "En una reoperación cervical izquierda con vaciamiento ganglionar del nivel IV, al día dos el drenaje cervical acumula 650 mL/24 h de líquido lechoso que no cede con ayuno inicial ni compresión. ¿Cuál lesión sospechas y cuándo intervienes?",
                    [
                        ("Fístula quilosa por lesión del conducto torácico cervical; si persiste alto gasto (500–1,000 mL/día) pese a dieta/ayuno, nutrición parenteral y octreótido, reexplorar y ligar el conducto", True, "Exacto: el drenaje lechoso de alto volumen en el nivel IV izquierdo traduce lesión del conducto torácico que no debe prolongarse indefinidamente."),
                        ("Hematoma arterial expansivo de la carótida común", False, "El hematoma arterial presenta sangre roja tensa y deterioro agudo de la vía aérea."),
                        ("Absceso retrofaríngeo por perforación traqueal pura", False, "No produce líquido lechoso rico en triglicéridos."),
                        ("Lesión del nervio espinal accesorio con parálisis trapecia", False, "Genera caída del hombro e incapacidad para abducir sobre 90°, no débito lechoso."),
                    ],
                ),
                preg(
                    8,
                    "Dos horas después de una reoperación tiroidea, el paciente presenta cuello tenso violáceo, ansiedad intensa y estridor inspiratorio en la sala de recuperación. ¿Cuál es la primera acción inmediata?",
                    [
                        ("Solicitar una tomografía computarizada cervical contrastada antes de actuar", False, "El paciente se asfixiará durante el traslado o en el tomógrafo."),
                        ("Indicar inhalación de aire frío y observar durante dos horas", False, "Totalmente insuficiente ante compresión traqueal aguda por hematoma."),
                        ("Abrir de inmediato las suturas cutáneas y musculares al pie de la cama para descomprimir el hematoma y asegurar luego la vía aérea y revisión en quirófano", True, "Correcto: descomprimir el cuello al instante salva la vida mientras se coordina intubación y hemostasia formal."),
                        ("Administrar únicamente una dosis intramuscular de furosemida", False, "No resuelve una compresión mecánica extrínseca aguda de la vía aérea."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Recurrencia tiroidea central y parálisis oculta: disciplina IONM",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 51 años operada hace cuatro años de tiroidectomía total fuera de tu centro por carcinoma papilar. Presenta tiroglobulina en aumento y ganglio de 1.2 cm en el nivel VI izquierdo confirmado por biopsia. Dice que su voz es normal. ¿Cuál es tu paso previo obligatorio?",
                        "opciones": [
                            {"t": "Realizar nasofibrolaringoscopía flexible preoperatoria, mapeo ultrasonográfico completo (I–VII) y TC contrastada si sospecha extensión profunda antes de reoperar", "ok": True, "ir": "n2", "fb": "Disciplina ejemplar: descubres en la laringoscopía que la cuerda derecha estaba paralizada asintomáticamente, lo que transforma toda la planificación."},
                            {"t": "Omitir la laringoscopía porque su voz suena clara y pasar directo a quirófano", "ok": False, "ir": "n1", "fb": "Peligro mortal: entrarías sin saber que el nervio izquierdo es el único funcional que mantiene abierta su glotis."},
                            {"t": "Indicar radioterapia externa inmediata sin valorar resección quirúrgica", "ok": False, "ir": "n1", "fb": "La cirugía dirigida en centro experto es el estándar en recurrencia nodal estructural operable."},
                        ],
                    },
                    "n2": {
                        "texto": "La laringoscopía revela parálisis derecha antigua compensada y cuerda izquierda móvil: todo depende ahora del nervio laríngeo recurrente izquierdo. ¿Cómo abordas la recurrencia del nivel VI izquierdo en el lecho cicatricial?",
                        "opciones": [
                            {"t": "Entrar cortando rápido con cauterio monopolar por la cicatriz medial anterior sin monitorización", "ok": False, "ir": "n2", "fb": "Maximiza el riesgo de parálisis bilateral y traqueostomía permanente."},
                            {"t": "Usar IONM continua (APS) con protocolo V1-R1-R2-V2, entrar por abordaje lateral «back-door» entre ECM izquierdo y pretiroideos, evitando calor lateral junto al nervio", "ok": True, "ir": "n3", "fb": "Precisión máxima de R4: accedes en plano virgen, detectas tracción temprana antes del daño y resguardas la vía aérea."},
                            {"t": "Ligar el nervio vago izquierdo antes de empezar para prevenir reflejos", "ok": False, "ir": "n2", "fb": "Ligar el vago causaría parálisis inmediata de la única cuerda vocal útil."},
                        ],
                    },
                    "n3": {
                        "texto": "Concluyes la resección nodal con señal V2 intacta (920 µV). Al retirar un ganglio se expone una glándula paratiroides inferior desprendida y de aspecto isquémico oscuro. ¿Cuál es la conducta protectora ideal?",
                        "opciones": [
                            {"t": "Desecharla en patología definitiva sin intentar preservar su función", "ok": False, "ir": "n3", "fb": "Aumenta el riesgo de hipoparatiroidismo permanente, sobre todo en una reoperación cervical."},
                            {"t": "Confirmar tejido paratiroideo mediante pequeño corte/congelación y realizar autotrasplante inmediato en fragmentos de 1 mm dentro del músculo braquiorradial o esternocleidomastoideo (marcando el sitio)", "ok": True, "ir": "fin", "fb": "Protección completa: evitas hipoparatiroidismo permanente preservando función endocrina comprobada."},
                            {"t": "Dejarla libre en la piel superficial fuera de músculo sin sutura", "ok": False, "ir": "n3", "fb": "No logra revascularización y se necrosa sin recuperar secreción hormonal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Reoperación cervical completada con maestría R4: laringoscopía salvadora, abordaje lateral back-door, IONM continua con V2 preservada y autotrasplante paratiroideo.",
                    },
                },
            },
            "guias": [
                {"nombre": "ATA — Management Guidelines for Adult Patients with Thyroid Nodules and Differentiated Thyroid Cancer (Thyroid)", "anio": 2016, "url": "https://doi.org/10.1089/thy.2015.0020"},
                {"nombre": "AAES — Guidelines for the Definitive Surgical Management of Thyroid Disease in Adults (Annals of Surgery)", "anio": 2020, "url": "https://doi.org/10.1097/SLA.0000000000003580"},
                {"nombre": "INMSG — Guideline 2018 Part I: Staging Bilateral Thyroid Surgery With Monitoring Loss of Signal (Laryngoscope)", "anio": 2018, "url": "https://doi.org/10.1002/lary.27359"},
                {"nombre": "AAES — Guidelines for Definitive Management of Primary Hyperparathyroidism (JAMA Surgery)", "anio": 2016, "url": "https://doi.org/10.1001/jamasurg.2016.2310"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r4-b1-cirugia-paliativa-oncologica",
            "numero": 5,
            "anio": "R4",
            "bloque": 1,
            "titulo": "Cirugía paliativa oncológica",
            "subtitulo": "Principios del triángulo paliativo y proporcionalidad, obstrucción maligna del tracto de salida gástrico (gastroyeyunostomía vs. prótesis duodenal vs. EUS-GE), ictericia obstructiva maligna, manejo médico y descompresión en obstrucción intestinal maligna (MBO), sangrado tumoral y paliativos tempranos",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Triángulo paliativo y ECOG, gastroyeyunostomía vs. prótesis duodenal vs. EUS-GE, drenaje biliar endoscópico/percutáneo/quirúrgico, manejo médico de MBO con octreótida/esteroides/PEG y cuándo NO operar",
            "preguntaInicial": "Una mujer de 66 años con carcinoma de ovario recurrente platino-resistente, carcinomatosis peritoneal extensa, ascitis moderada y estado funcional ECOG 3 ingresa por vómitos biliosos refractarios debidos a obstrucción multinivel sin punto único: ¿cuál es el tratamiento médico de base que alivia el cuadro, por qué no debes llevarla a laparotomía ni usar metoclopramida, y qué dispositivo endoscópico puede devolverle alivio sin sonda nasogástrica?",
            "resumen": {
                "intro": "La cirugía paliativa oncológica no representa un fracaso terapéutico sino una de las expresiones más refinadas del juicio clínico en Cirugía General R4. Su éxito no se mide por la radicalidad de los márgenes ni por los meses de supervivencia sino por la desaparición o atenuación real del síntoma que arruina la dignidad del paciente. Elegir entre derivación quirúrgica, prótesis endoscópica, manejo farmacológico o abstención operatoria exige equilibrio sereno entre biología, expectativa de vida y metas personales.",
                "secciones": [
                    {
                        "titulo": "Principios de proporcionalidad, estado funcional y el triángulo paliativo",
                        "rotulos": [
                            "Alivio frente a curación",
                            "Triángulo paliativo clásico",
                            "ECOG y reserva nutricional",
                            "Tiempo de recuperación útil",
                        ],
                        "figura": fig_svg(
                            "cx-r4-b1-svg-cirugia-paliativa",
                            "Algoritmo integrado de proporcionalidad paliativa, obstrucción del tracto de salida gástrico, ictericia maligna, MBO y límites quirúrgicos.",
                        ),
                        "puntos": [
                            "El objetivo cardinal de toda intervención paliativa es prevenir o aliviar síntomas angustiantes (vómito intratable, ictericia con prurito incapacitante, sangrado tumoral, sepsis obstructiva o dolor) preservando la máxima calidad de vida posible. A diferencia de la cirugía curativa —donde se toleran morbilidades mayores a cambio de erradicar el cáncer—, en paliación cualquier complicación grave invalida inmediatamente la finalidad del acto operatorio.",
                            "La toma de decisiones estructurada se apoya en el denominado triángulo paliativo: evaluar con objetividad el síntoma diana y la eficacia real de la intervención, estimar con honestidad la expectativa de vida y el riesgo quirúrgico, y escuchar profundamente los valores, metas y preferencias del paciente y su familia (por ejemplo, priorizar volver a casa comiendo líquidos sobre permanecer hospitalizado semanas con drenajes).",
                            "Entre los indicadores clínicos más potentes para estratificar riesgo figuran la escala funcional ECOG (0–1 tolera intervenciones mayores si están justificadas; 2 exige cautela y mínima invasión; 3–4 suele contraindicar cirugía mayor), la albúmina sérica (<2.5–3.0 g/dL dispara fuga y sepsis), la pérdida ponderal reciente, la carga tumoral extrapélvica o peritoneal y la presencia de ascitis refractaria o radioterapia abdominal extensa.",
                            "Una regla práctica insustituible es comparar el tiempo estimado de recuperación frente a la sobrevida esperada: jamás debe proponerse una cirugía paliativa cuya estancia y convalecencia igualen o superen el tiempo de vida restante. Ante expectativas menores de dos o tres meses se prefieren casi siempre estrategias endoscópicas, radiología intervencionista o control farmacológico ambulatorio.",
                        ],
                    },
                    {
                        "titulo": "Obstrucción maligna del tracto de salida gástrico (mGOO)",
                        "rotulos": [
                            "Gastroyeyunoanastomosis quirúrgica",
                            "Prótesis duodenal (SEMS)",
                            "Gastroenterostomía EUS-GE",
                            "Comparativa según sobrevida",
                        ],
                        "puntos": [
                            "La obstrucción maligna del tracto de salida gástrico ocurre frecuentemente en cáncer de páncreas irresecable, adenocarcinoma gástrico distal o invasión duodenal extrínseca, provocando vómito posprandial inmediato, desnutrición y deterioro acelerado. Las tres opciones invasivas contemporáneas son la gastroyeyunoanastomosis quirúrgica (preferentemente laparoscópica), la prótesis duodenal metálica autoexpandible colocada por endoscopía (SEMS) y la gastroenterostomía guiada por ultrasonido endoscópico (EUS-GE).",
                            "La gastroyeyunoanastomosis quirúrgica ofrece mayor permeabilidad a largo plazo y menor tasa de reintervención por obstrucción recurrente, siendo tradicionalmente preferida en pacientes con buen estado funcional (ECOG 0–1) y expectativa de vida estimada superior a dos o tres meses —como demostró el ensayo aleatorizado SUSTENT y los metaanálisis posteriores— o cuando ya se descubre irresecabilidad durante una laparotomía exploradora. Su desventaja es mayor estancia inicial y retraso del vaciamiento gástrico temprano.",
                            "La prótesis duodenal metálica autoexpandible (SEMS) permite restablecer la vía oral blanda en 24 a 48 horas con estancia mínima y sedación leve, convirtiéndola en la elección clásica para pacientes frágiles (ECOG 2–3) o con expectativa de vida menor de dos a tres meses. Su principal limitación es el riesgo de disfunción tardía (15–30 %) por crecimiento tumoral intraluminal (ingrowth), impactación alimentaria o migración.",
                            "En centros con endoscopía avanzada, la gastroenterostomía guiada por ultrasonido endoscópico (EUS-GE) mediante prótesis de aposición luminal (LAMS) une lo mejor de ambos mundos: recuperación rápida y mínima invasión similares al stent duodenal, pero evitando atravesar directamente la estenosis tumoral, lo que reduce sustancialmente las reobstrucciones y ofrece durabilidad comparable a la cirugía abierta o laparoscópica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Un hombre de 64 años con cáncer pancreático metastásico al hígado, ECOG 3 y expectativa estimada de seis semanas ingresa con vómito posprandial por estenosis duodenal de 3 cm. ¿Qué opción paliativa priorizas para que pueda beber líquidos en casa lo antes posible?",
                            "respuesta": "Una prótesis duodenal metálica autoexpandible endoscópica (SEMS) —o EUS-GE si hay disponibilidad experta—, descartando la gastroyeyunoanastomosis quirúrgica porque su recuperación intrahospitalaria y morbilidad exceden la corta expectativa y frágil reserva del paciente.",
                        },
                    },
                    {
                        "titulo": "Ictericia obstructiva maligna: endoscopía, percutáneo y derivación quirúrgica",
                        "rotulos": [
                            "Prótesis biliar por CPRE",
                            "Drenaje percutáneo PTBD",
                            "Derivación hepaticoyeyunal",
                            "Doble obstrucción futura",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-transfusion-trali-paliativos",
                            "Integración de soporte paliativo centrado en el síntoma, manejo proporcional y uso racional de intervenciones invasivas o transfusionales en enfermedad avanzada.",
                        ),
                        "puntos": [
                            "En la obstrucción biliar maligna distal irresecable (cabeza de páncreas, colangiocarcinoma distal o ampular), el drenaje biliar paliativo se indica ante prurito intratable, colangitis aguda, ictericia sintomática severa o necesidad de normalizar bilirrubina antes de iniciar quimioterapia sistémica. La colangiopancreatografía retrógrada endoscópica (CPRE) con prótesis metálica autoexpandible (SEMS) de 10 milímetros supera claramente a las prótesis plásticas en permeabilidad cuando la expectativa supera tres a seis meses.",
                            "Cuando la CPRE fracasa por imposibilidad de canular la papila, anatomía alterada previa (gastroyeyunostomía) o estenosis hiliares complejas tipo Bismuth III–IV donde se requiere drenaje segmentario selectivo, el drenaje biliar percutáneo transhepático (PTBD) —con posterior internalización si es factible— o el drenaje guiado por ultrasonido endoscópico representan las rutas de rescate estándar. En colangiocarcinoma hiliar se busca drenar al menos 50 % del volumen hepático viable evitando contaminar segmentos no drenables.",
                            "La derivación biliodigestiva quirúrgica (hepaticoyeyunoanastomosis en Y de Roux sobre el hepático común proximal al tumor) aporta la mayor durabilidad con mínima colangitis recurrente tardía; sin embargo, su mayor morbilidad inicial la reserva hoy para pacientes con excelente estado funcional y larga expectativa (>6 meses) o para casos que resultan irresecables durante una laparotomía ya iniciada.",
                            "Cuando un paciente operado con intento curativo por cáncer pancreático resulta irresecable durante la exploración, muchos cirujanos realizan profilácticamente o de forma selectiva hepaticoyeyunostomía y gastroyeyunostomía (doble derivación) si el tumor está próximo al duodeno y existe expectativa razonable, evitando una segunda operación urgente por obstrucción duodenal o biliar meses después.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente con cáncer de cabeza de páncreas irresecable, múltiples metástasis hepáticas, ECOG 2 y prurito incapacitante sin obstrucción duodenal tiene expectativa estimada de cinco meses. ¿Qué estrategia biliar eliges como primera línea?",
                            "respuesta": "Colangiopancreatografía retrógrada endoscópica (CPRE) con colocación de una prótesis metálica autoexpandible (SEMS) de 10 mm, pues ofrece alivio rápido con baja morbilidad y permeabilidad duradera acorde a cinco meses de expectativa.",
                        },
                    },
                    {
                        "titulo": "Obstrucción intestinal maligna (MBO): pilar farmacológico sin cirugía",
                        "rotulos": [
                            "Sonda temporal y fluidos",
                            "Corticosteroides y anticolinérgicos",
                            "Octreótida en secreciones",
                            "Contraindicación de procinéticos",
                        ],
                        "puntos": [
                            "La obstrucción intestinal maligna (MBO) es frecuente en carcinomatosis peritoneal avanzada de ovario, colon y estómago, presentando habitualmente múltiples niveles de estenosis e infiltración serosa que impiden la propulsión. Su manejo inicial y muchas veces definitivo es farmacológico interdisciplinario (guía MASCC 2022): reposo intestinal temporal, descompresión con sonda nasogástrica únicamente para alivio agudo e hidratación parenteral proporcionada evitando sobrecarga que agrave edema intestinal y ascitis.",
                            "Los corticosteroides sistémicos (habitualmente dexametasona 8 a 16 mg/día intravenosa o subcutánea durante cinco a siete días con descenso progresivo si responde) reducen el edema peritumoral y la inflamación de la pared intestinal, logrando resolución parcial o total en una proporción significativa de episodios. Paralelamente, la analgesia opioide continua (preferiblemente subcutánea o intravenosa) controla el dolor visceral y tumoral.",
                            "Para disminuir secreciones digestivas y espasmo cólico se administran anticolinérgicos (butilhioscina o escopolamina subcutánea cada 6 a 8 horas o en infusión continua) y antieméticos de acción central como haloperidol (0.5 a 2 mg subcutáneos) o antiserotoninérgicos tipo ondansetrón. Cuando persiste vómito voluminoso refractario o secreciones intestinales excesivas, el análogo de somatostatina octreótida (300 a 600 µg/día) reduce dramáticamente el volumen intraluminal y permite retirar la sonda nasogástrica con mayor rapidez.",
                            "Un error farmacológico clásico y peligroso consiste en administrar procinéticos como metoclopramida en presencia de obstrucción mecánica completa o cólico abdominal intenso: al estimular el peristaltismo contra un bloqueo fijo, incrementa severamente el dolor espástico, agrava el vómito y precipita riesgo de perforación intestinal. La metoclopramida solo se tolera con suma cautela en obstrucciones funcionales o suboclusiones parciales sin cólico severo.",
                        ],
                    },
                    {
                        "titulo": "Gastrostomía de descompresión (venting PEG) frente a cirugía: cuándo NO operar",
                        "rotulos": [
                            "Venting PEG y comfort feeding",
                            "Indicaciones selectivas de cirugía",
                            "Criterios claros para NO operar",
                            "Prótesis colónica paliativa",
                        ],
                        "puntos": [
                            "Cuando el cuadro obstructivo multinivel fracasa al tratamiento médico y obliga a mantener una sonda nasogástrica permanente, la gastrostomía percutánea de descompresión (venting PEG, endoscópica o guiada por radiología si hay interposición de asas, previa paracentesis y gastropexia cuando coexiste ascitis) aporta un beneficio monumental en confort: permite retirar la molesta sonda nasal, drena secreciones gástricas en bolsa lateral ocultable y autoriza ingesta de líquidos claros o sorbos de placer (comfort feeding).",
                            "La cirugía paliativa en obstrucción intestinal maligna (derivación enteroentérica, estoma de descarga proximal o lisis muy focal) debe reservarse para un perfil sumamente estrecho: obstrucción mecánica única o bien localizada en tomografía, buen estado funcional ECOG 0–1, ausencia de ascitis masiva, albúmina razonable, expectativa superior a dos meses y ausencia de carcinomatosis extensa en pelvis o asas fijas.",
                            "Saber cuándo NO operar salva al paciente de morir en una cama de terapia intensiva rodeado de fístulas: constituyen contraindicaciones formales la carcinomatosis peritoneal multinivel con asas apelmazadas («congeladas»), la ascitis masiva refractaria, múltiples obstrucciones previas, radioterapia abdominal/pélvica extensa, desnutrición extrema (albúmina muy baja), ECOG 3–4, expectativa menor de cuatro a ocho semanas o el rechazo informado tras diálogo honesto.",
                            "Como excepción focal relevante, la obstrucción aguda del colon izquierdo o recto superior irresecable por tumor primario en paciente no perforado puede paliarse eficazmente mediante prótesis colónica metálica autoexpandible endoscópica, logrando descompresión rápida y evitando una colostomía definitiva; deben evitarse estas prótesis si el paciente recibe bevacizumab activo debido al incremento significativo de perforación tardía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 61 años con cáncer de ovario recurrente, carcinomatosis multinivel, ascitis moderada y ECOG 3 persiste tras seis días de dexametasona, butilhioscina y octreótida con débito de 1,000 mL/día por sonda nasogástrica y pide quitársela para ir a casa. ¿Qué ofreces?",
                            "respuesta": "Evitar laparotomía por su altísima morbilidad sin punto único y colocar una gastrostomía percutánea de descompresión (venting PEG) con control previo de ascitis y gastropexia, permitiendo retirar la sonda nasal y autorizar líquidos de confort en casa.",
                        },
                    },
                    {
                        "titulo": "Sangrado tumoral paliativo e integración temprana de cuidados paliativos",
                        "rotulos": [
                            "Escalera ante sangrado tumoral",
                            "Radioterapia y embolización",
                            "Paliativos tempranos (ASCO)",
                            "Adecuación y comunicación",
                        ],
                        "figura": fig_png(
                            "mi-r4-nb3-b5-paliativos-no-oncologicos",
                            "Principios de adecuación del esfuerzo terapéutico, control sintomático proporcional y planificación anticipada aplicables al final de la vida quirúrgica.",
                        ),
                        "puntos": [
                            "El sangrado tumoral agudo o crónico en neoplasias digestivas, ginecológicas o de cabeza y cuello irresecables se aborda de manera escalonada y proporcionada: suspender antitrombóticos según balance trombótico-hemorrágico, reanimación transfusional restrictiva guiada por síntomas, hemostasia endoscópica (polvos hemostáticos, argón plasma o ligadura) y radioterapia hemostática hipofraccionada en sangrados difusos en capa.",
                            "Cuando falla el control local y el sangrado arterial proviene de un vaso identificable, la embolización transarterial selectiva por radiología intervencionista ofrece altas tasas de éxito con mínima agresión fisiológica; la cirugía paliativa hemostática de salvamento se reserva exclusivamente como último recurso en pacientes con buen estado funcional y sangrado masivo focal cuando las demás modalidades resultaron inviables o fallaron.",
                            "Tanto la sociedad americana de oncología clínica (ASCO, actualización 2024) como las guías europeas recomiendan integrar cuidados paliativos especializados desde el diagnóstico de enfermedad avanzada —y no solo en la agonía— junto con la atención quirúrgica u oncológica activa. Esta integración temprana reduce hospitalizaciones innecesarias, mejora el control de síntomas físicos y psicosociales y disminuye procedimientos agresivos fútiles al final de la vida.",
                            "El cirujano R4 lidera conversaciones claras, compasivas y honestas sobre metas de cuidado, adecuación del esfuerzo terapéutico, órdenes anticipadas de no reanimación o no intubación cuando resulten acordes a la voluntad del enfermo y prevención del ensañamiento terapéutico. Acompañar dignamente cuando la cirugía ya no puede ayudar es tan propio del oficio quirúrgico como realizar una resección compleja.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección paliativa en obstrucción maligna digestiva y biliar",
                    "columnas": ["Escenario", "Corta sobrevida / ECOG 2–3", "Larga sobrevida / ECOG 0–1", "Alternativa emergente / clave"],
                    "filas": [
                        ["Tracto de salida gástrico", "Prótesis duodenal SEMS", "Gastroyeyunostomía quirúrgica", "EUS-GE con prótesis LAMS"],
                        ["Ictericia maligna distal", "CPRE + prótesis plástica/SEMS", "SEMS 10 mm o hepaticoyeyunal", "PTBD / ecoendoscopía si falla CPRE"],
                        ["Obstrucción intestinal MBO", "Octreótida, esteroides, anticolinérgicos", "Derivación/estoma solo si sitio único", "Gastrostomía de descompresión (PEG)"],
                        ["Obstrucción colon izquierdo", "Prótesis colónica endoscópica", "Estoma derivativo o resección paliativa", "Evitar stent con bevacizumab activo"],
                    ],
                },
                "banderas_rojas": [
                    "Indicar metoclopramida o procinéticos en una obstrucción intestinal maligna completa con dolor cólico intenso, arriesgando perforación intestinal.",
                    "Realizar laparotomía exploradora en carcinomatosis multinivel con ascitis masiva, albúmina muy baja y ECOG 3–4 donde no existe punto obstructivo único.",
                    "Proponer una gastroyeyunostomía o derivación biliar quirúrgica abierta cuya convalecencia excederá la expectativa de vida menor de dos meses.",
                    "Colocar una prótesis colónica metálica autoexpandible en pacientes bajo tratamiento activo con bevacizumab por alto riesgo de perforación.",
                    "Retrasar la interconsulta a cuidados paliativos hasta los últimos días de vida privando al paciente de planificación anticipada y alivio integral.",
                ],
                "perlas": [
                    "El triángulo paliativo alinea síntoma diana, pronóstico real/riesgo quirúrgico y metas personales antes de proponer cualquier procedimiento.",
                    "En obstrucción maligna del tracto de salida gástrico, el stent duodenal domina en <2–3 meses, la gastroyeyunostomía en >2–3 meses y EUS-GE reúne rapidez con durabilidad.",
                    "En ictericia obstructiva irresecable, la CPRE con prótesis metálica autoexpandible de 10 mm es primera línea frente a la derivación quirúrgica.",
                    "En MBO la piedra angular es farmacológica: dexametasona, anticolinérgicos, haloperidol y octreótida; jamás dar metoclopramida en obstrucción completa.",
                    "La gastrostomía de descompresión (venting PEG) retira la sonda nasogástrica y devuelve confort permitiendo líquidos para placer en obstrucción irresecable.",
                    "Integrar cuidados paliativos tempranos desde la enfermedad avanzada (ASCO 2024) mejora calidad de vida y evita intervenciones fútiles al final de la vida.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el Bloque 1 de Cirugía General R4 con una competencia que define madurez quirúrgica: la cirugía paliativa oncológica. Aprenderás a aplicar el triángulo paliativo, elegir entre cirugía y endoscopía en obstrucción gástrica y biliar, manejar farmacológicamente la obstrucción intestinal maligna y reconocer con valentía cuándo no operar.",
                "puentes": [
                    "Empecemos por la base ética y técnica: el triángulo paliativo, la escala ECOG y la regla de no superar en recuperación la sobrevida esperada.",
                    "Comparemos ahora las tres armas frente a la obstrucción de salida gástrica: gastroyeyunostomía, prótesis duodenal SEMS y ecoendoscopía EUS-GE.",
                    "Revisemos la ictericia obstructiva maligna: cuándo basta una prótesis metálica por CPRE, cuándo recurrimos a PTBD y cuándo se justifica una hepaticoyeyunostomía.",
                    "Pasemos al reto frecuente de la obstrucción intestinal maligna y por qué los esteroides, anticolinérgicos y octreótida superan a la cirugía en la mayoría de los casos.",
                    "Exploremos el enorme impacto en confort de la gastrostomía de descompresión PEG y las contraindicaciones claras para abstenerse de operar.",
                    "Concluyamos con el control escalonado del sangrado tumoral y el valor demostrado de integrar cuidados paliativos tempranos junto con el equipo quirúrgico.",
                ],
                "cierre": "La excelencia en el último año de residencia no solo se demuestra operando lo más grande, sino protegiendo al paciente de cirugías fútiles y eligiendo siempre la intervención más simple y humana que alivie su síntoma.",
            },
            "tarjetas": [
                card("¿Qué tres ejes integran el «triángulo paliativo» para decidir una cirugía o procedimiento en enfermedad oncológica avanzada?", "El síntoma diana y eficacia esperada para aliviarlo, la expectativa de vida frente al riesgo/recuperación del procedimiento, y los valores o metas personales del paciente y su familia."),
                card("En obstrucción maligna del tracto de salida gástrico, ¿cuándo se prefiere prótesis duodenal SEMS frente a gastroyeyunoanastomosis quirúrgica?", "SEMS si la expectativa es <2–3 meses o ECOG 2–3 (alivio rápido oral en 24–48 h); gastroyeyunostomía si ECOG 0–1 y sobrevida estimada >2–3 meses por mayor durabilidad."),
                card("¿Qué ventaja clínica aporta la gastroenterostomía guiada por ultrasonido endoscópico (EUS-GE) con prótesis LAMS en obstrucción gástrica maligna?", "Combina mínima invasión y rápida tolerancia oral similares al stent duodenal con una tasa de reobstrucción mucho menor, porque evita atravesar directamente el tumor."),
                card("¿Qué prótesis biliar endoscópica por CPRE es de elección en ictericia obstructiva maligna distal cuando la expectativa supera 3 a 6 meses?", "La prótesis metálica autoexpandible (SEMS) de 10 milímetros, por mayor permeabilidad y menor riesgo de colangitis recurrente frente a prótesis plásticas."),
                card("¿Qué porcentaje aproximado de volumen hepático funcional se procura drenar en una obstrucción biliar hiliar maligna paliativa?", "Al menos el 50 % del volumen hepático viable (preferiblemente sin contrastar segmentos que no puedan drenarse posteriormente para evitar colangitis)."),
                card("¿Por qué debe evitarse la metoclopramida u otros procinéticos en una obstrucción intestinal maligna completa con cólico intenso?", "Porque estimula el peristaltismo contra un bloqueo mecánico fijo, intensificando dolor espástico, vómito y el riesgo real de perforación intestinal."),
                card("¿Qué combinación farmacológica conforma el estándar médico inicial (guía MASCC 2022) para aliviar la obstrucción intestinal maligna irresecable?", "Corticosteroides (dexametasona 8–16 mg/día para edema peritumoral), anticolinérgicos (butilhioscina/escopolamina), antieméticos centrales (haloperidol/ondansetrón), analgesia opioide y octreótida si secreciones abundantes."),
                card("¿Qué beneficio principal proporciona la gastrostomía percutánea de descompresión (venting PEG) en obstrucción intestinal maligna multinivel?", "Permite retirar de forma definitiva la sonda nasogástrica, controlar vómitos y autorizar sorbos o líquidos claros de placer (comfort feeding) mejorando radicalmente la calidad de vida."),
                card("¿Qué criterios clínicos suelen contraindicar formalmente una laparotomía paliativa en obstrucción intestinal maligna?", "Carcinomatosis multinivel con asas fijas, ascitis masiva refractaria, desnutrición severa/albúmina muy baja, ECOG 3–4, expectativa <4–8 semanas o múltiples episodios obstructivos previos."),
                card("¿Por qué se evita colocar una prótesis colónica metálica autoexpandible paliativa en un paciente tratado activamente con bevacizumab?", "Porque los agentes antiangiogénicos como el bevacizumab aumentan significativamente el riesgo de perforación intestinal tardía en el sitio radial del stent."),
                card("¿Cuál es la escalera terapéutica proporcional ante un sangrado tumoral digestivo irresecable?", "Suspensión equilibrada de antitrombóticos y transfusión restrictiva, hemostasia endoscópica o radioterapia hemostática, embolización transarterial selectiva y cirugía solo como último recurso."),
                card("¿Qué beneficio ha demostrado la integración temprana de cuidados paliativos especializados según la guía ASCO 2024?", "Mejora calidad de vida y control sintomático, reduce hospitalizaciones e intervenciones agresivas fútiles de fin de vida y facilita la planificación anticipada centrada en el paciente."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Un paciente de 69 años con adenocarcinoma pancreático metastásico presenta ECOG 3, albúmina de 2.2 g/dL, expectativa estimada de seis semanas y vómitos por estenosis duodenal tumoral. ¿Qué intervención respeta mejor el principio de proporcionalidad paliativa?",
                    [
                        ("Gastroyeyunoanastomosis abierta combinada con hepaticoyeyunostomía profiláctica", False, "La recuperación y el riesgo de mortalidad exceden con creces una expectativa de seis semanas en ECOG 3."),
                        ("Prótesis duodenal metálica autoexpandible (SEMS) endoscópica (o EUS-GE si disponible) para alivio rápido y retorno a casa", True, "Exacto: en sobrevida <2–3 meses y fragilidad avanzada, el stent endoscópico restaura líquidos/dieta blanda en 24–48 horas con mínima agresión."),
                        ("Duodenopancreatectomía de Whipple paliativa para reducir carga tumoral", False, "Completamente contraindicada en enfermedad metastásica con ECOG 3."),
                        ("Ayuno absoluto con nutrición parenteral total domiciliaria de por vida sin drenar el estómago", False, "No alivia los vómitos por obstrucción gástrica y añade sepsis asociada a catéter sin beneficio en calidad de vida."),
                    ],
                ),
                preg(
                    2,
                    "En una obstrucción maligna del tracto de salida gástrico en paciente con ECOG 0, buena nutrición y expectativa estimada mayor de seis meses, ¿qué técnica combina rapidez endoscópica con mayor durabilidad frente al stent duodenal convencional?",
                    [
                        ("Sonda nasogástrica permanente con aspiración intermitente domiciliaria", False, "Deteriora drásticamente el confort cuando existen opciones internas duraderas."),
                        ("Dilatación mecánica aislada con balón sin colocar prótesis", False, "La reestenosis tumoral ocurre en cuestión de días."),
                        ("Gastroenterostomía guiada por ultrasonido endoscópico (EUS-GE) con prótesis de aposición luminal (LAMS)", True, "Correcto: EUS-GE elude el paso intratumoral combinando recuperación rápida con menor tasa de reobstrucción tardía."),
                        ("Colocación de gastrostomía de alimentación exclusivamente por encima de la estenosis", False, "Una sonda gástrica por encima del bloqueo solo agravaría el vómito y el reflujo."),
                    ],
                ),
                preg(
                    3,
                    "Una mujer de 62 años con ictericia obstructiva maligna distal irresecable, prurito severo y expectativa de cinco meses es valorada para drenaje biliar paliativo. ¿Qué modalidad y tipo de prótesis son de primera elección?",
                    [
                        ("Hepaticoyeyunostomía abierta urgente de primera línea en todos los casos", False, "Aporta mayor morbilidad inicial y estancia hospitalaria; se reserva para sobrevida larga >6 meses o hallazgo intraoperatorio."),
                        ("CPRE con colocación de prótesis biliar metálica autoexpandible (SEMS) de 10 mm", True, "Exacto: en expectativa >3–6 meses la SEMS ofrece mayor permeabilidad, menor colangitis y mínima invasión."),
                        ("CPRE con prótesis plástica delgada de 5 Fr sin recambio programado", False, "Las prótesis plásticas se ocluyen rápidamente en semanas produciendo colangitis recurrente."),
                        ("Embolización arterial hepática total para secar la bilis", False, "Provocaría necrosis hepática aguda fulminante."),
                    ],
                ),
                preg(
                    4,
                    "En el manejo médico de una obstrucción intestinal maligna completa por carcinomatosis con vómitos biliosos y dolor cólico severo, ¿cuál fármaco está CONTRAINDICADO por empeorar el dolor y el riesgo de perforación?",
                    [
                        ("Metoclopramida (procinético)", True, "Exacto: estimular peristaltismo contra un bloqueo mecánico fijo agrava el cólico y puede perforar el intestino."),
                        ("Dexametasona intravenosa", False, "Al contrario: los esteroides reducen el edema peritumoral y favorecen la resolución sintomática."),
                        ("Butilhioscina o escopolamina subcutánea", False, "Los anticolinérgicos disminuyen el espasmo cólico y las secreciones intestinales."),
                        ("Octreótida subcutánea", False, "Los análogos de somatostatina reducen las secreciones digestivas y facilitan retirar la sonda nasogástrica."),
                    ],
                ),
                preg(
                    5,
                    "Una paciente con carcinomatosis peritoneal extensa, ascitis moderada y obstrucción intestinal multinivel refractaria a manejo médico óptimo solicita no volver a casa con una sonda nasogástrica en la nariz pero desea poder probar sorbos de líquidos. ¿Qué procedimiento cumple su meta?",
                    [
                        ("Colectomía total paliativa con resección en bloque de todo el intestino delgado", False, "Totalmente desproporcionado y letal en carcinomatosis multinivel con ascitis."),
                        ("Gastrostomía percutánea de descompresión (venting PEG) tras control de la ascitis", True, "Correcto: permite retirar la sonda nasogástrica, descomprime el estómago a gravedad y autoriza comfort feeding con enorme ganancia en dignidad."),
                        ("Colocación de una prótesis duodenal única para intentar saltar las asas pélvicas fijas", False, "Inútil cuando la obstrucción es distal y multinivel."),
                        ("Aumentar dosis de laxantes estimulantes osmóticos por vía oral", False, "Solo precipita vómito incontrolable, deshidratación y riesgo de perforación."),
                    ],
                ),
                preg(
                    6,
                    "Un paciente con adenocarcinoma de colon sigmoides irresecable obstruido agudamente (sin perforación) está recibiendo tratamiento activo con quimioterapia más bevacizumab. ¿Qué precaución específica debes considerar?",
                    [
                        ("Evitar la prótesis colónica metálica autoexpandible por el alto riesgo de perforación asociado a bevacizumab", True, "Exacto: los antiangiogénicos elevan marcadamente la perforación intestinal tardía con stents colónicos, favoreciendo un estoma de descarga."),
                        ("Aumentar la dosis de bevacizumab antes de poner el stent", False, "Incrementaría todavía más la fragilidad parietal y el riesgo de perforación."),
                        ("Dejar la obstrucción completa sin descompresión durante un mes", False, "La obstrucción colónica con válvula competente deriva en perforación cecal séptica."),
                        ("Indicar dieta rica en fibra insoluble para desbloquear el tumor", False, "Empeora el impacto fecal proximal y acelera la distensión aguda."),
                    ],
                ),
                preg(
                    7,
                    "Un varón con tumor gástrico irresecable presenta hematemesis recurrente de moderada cuantía y falla a una sesión inicial de endoscopía hemostática con polvo. Está hemodinámicamente estable tras dos paquetes globulares. ¿Cuál escalón terapéutico sigue antes de pensar en cirugía?",
                    [
                        ("Gastrectomía total radical inmediata en bloque con colon y páncreas", False, "Desproporcionado en enfermedad metastásica paliativa cuando existen alternativas menos invasivas."),
                        ("Suspender toda vigilancia transfusional sin ofrecer hemostasia", False, "Abandona un síntoma potencialmente controlable con técnicas paliativas efectivas."),
                        ("Radioterapia hemostática hipofraccionada o embolización transarterial selectiva por radiología intervencionista", True, "Correcto: ambas ofrecen alto control del sangrado tumoral con mínima morbilidad; la cirugía hemostática es el último recurso."),
                        ("Reiniciar anticoagulación plena oral para evitar coágulos en el estómago", False, "Desencadenaría una hemorragia exsanguinante."),
                    ],
                ),
                preg(
                    8,
                    "Según la actualización de la guía ASCO 2024 sobre cuidados paliativos en oncología, ¿cuál es el momento óptimo para integrar un equipo de cuidados paliativos en un paciente con cáncer avanzado?",
                    [
                        ("Únicamente en las últimas 48 horas de vida tras firmar defunción inminente", False, "Demasiado tarde: impide controlar síntomas tempranos y planificar metas de cuidado."),
                        ("Solo si el paciente rechaza explícitamente toda consulta con el cirujano", False, "Los cuidados paliativos coexisten y se integran junto con el equipo quirúrgico y oncológico."),
                        ("Nunca en pacientes sometidos a procedimientos endoscópicos o quirúrgicos paliativos", False, "Precisamente esos pacientes se benefician enormemente del acompañamiento multidisciplinario."),
                        ("De forma temprana desde el diagnóstico de enfermedad avanzada en paralelo al tratamiento activo", True, "Correcto: mejora calidad de vida, alivia síntomas y reduce intervenciones fútiles de fin de vida."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Obstrucción maligna multinivel: alivio sin cirugía fútil",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 63 años con cáncer de ovario recurrente platino-resistente, carcinomatosis peritoneal extensa, ascitis moderada, albúmina de 2.4 g/dL y ECOG 3. Ingresa con vómitos biliosos por obstrucción intestinal maligna multinivel sin punto único en tomografía. ¿Qué plan inicial indicas?",
                        "opciones": [
                            {"t": "Laparotomía exploradora inmediata para intentar resecar toda la carcinomatosis", "ok": False, "ir": "n1", "fb": "Desproporcionado y de altísima mortalidad en ECOG 3, albúmina baja, ascitis y obstrucción multinivel."},
                            {"t": "Sonda nasogástrica temporal descompresiva, hidratación moderada, dexametasona IV, butilhioscina, haloperidol y octreótida, evitando metoclopramida", "ok": True, "ir": "n2", "fb": "Excelente estándar MASCC 2022: atacas edema, espasmo y secreciones respetando la fisiología y la dignidad."},
                            {"t": "Metoclopramida IV dosis alta cada 6 horas y dieta líquida forzada", "ok": False, "ir": "n1", "fb": "Riesgo severo de cólico intratable y perforación intestinal en obstrucción completa."},
                        ],
                    },
                    "n2": {
                        "texto": "Tras cinco días el dolor mejoró notablemente, pero el débito por sonda nasogástrica sigue en 1,100 mL/día y la paciente llora pidiendo quitarse la sonda de la nariz para volver a casa y probar sorbos de té. ¿Qué ofreces?",
                        "opciones": [
                            {"t": "Forzar una laparotomía paliativa de cuatro horas pese a la ascitis y asas fijas", "ok": False, "ir": "n2", "fb": "Altísimo riesgo de fístula enterocutánea y fallecimiento en hospital."},
                            {"t": "Gastrostomía percutánea de descompresión (venting PEG) guiada por endoscopía o radiología (drenando ascitis previa si requiere) para retirar la sonda nasal y autorizar comfort feeding", "ok": True, "ir": "n3", "fb": "Solución paliativa magistral: devuelves confort, permites sorbos de placer y facilitas el egreso al hogar."},
                            {"t": "Retirar la sonda sin ningún soporte ni drenaje y dar de alta con ibuprofeno oral", "ok": False, "ir": "n2", "fb": "Volvería a vomitar de forma incontrolable en pocas horas."},
                        ],
                    },
                    "n3": {
                        "texto": "La gastrostomía funciona de maravilla, la paciente toma sorbos de té sin vómitos y está lista para egresar. ¿Cuál es el cierre integral más valioso desde el liderazgo quirúrgico R4?",
                        "opciones": [
                            {"t": "Dar de alta sin analgesia domiciliaria ni seguimiento por miedo a opioides", "ok": False, "ir": "n3", "fb": "Deja desprotegido el control sintomático en casa."},
                            {"t": "Ocultar el pronóstico a la paciente para evitar conversaciones incómodas", "ok": False, "ir": "n3", "fb": "Impide tomar decisiones acordes a sus valores en la etapa final."},
                            {"t": "Coordinar egreso con cuidados paliativos tempranos domiciliarios (vía subcutánea de rescate), diálogo compasivo sobre metas de cuidado y adecuación terapéutica anticipada", "ok": True, "ir": "fin", "fb": "Cierre humano y basado en evidencia ASCO 2024: excelencia técnica acompañada de profunda compasión clínica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 1 de Cirugía General R4 completado con excelencia. Integraste HIPEC, exenteración pélvica, HPB vascular/ALPPS, reoperación endocrina segura y cirugía paliativa centrada en la persona.",
                    },
                },
            },
            "guias": [
                {"nombre": "MASCC — Guidelines on Management of Malignant Bowel Obstruction in Advanced Cancer (Supportive Care in Cancer)", "anio": 2022, "url": "https://doi.org/10.1007/s00520-022-06889-8"},
                {"nombre": "ESGE — Therapeutic Endoscopic Ultrasound Guideline (Endoscopy)", "anio": 2022, "url": "https://doi.org/10.1055/a-1717-1391"},
                {"nombre": "ESGE — Endoscopic Biliary Stenting Clinical Guideline (Endoscopy)", "anio": 2018, "url": "https://doi.org/10.1055/a-0659-9864"},
                {"nombre": "ASCO — Palliative Care for Patients With Cancer: Guideline Update (JCO)", "anio": 2024, "url": "https://doi.org/10.1200/JCO.24.00542"},
                {"nombre": "ESMO — Care of the Adult Cancer Patient at the End of Life (ESMO Open)", "anio": 2021, "url": "https://doi.org/10.1016/j.esmoop.2021.100225"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(1, build_lessons(), anio="R4")
