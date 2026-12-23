"""Generador de Cirugía General R3 Bloque 5: Cirugía Endocrina, Oncología Cutánea y Sarcomas (Nivel R3).
Produce apps/study/galeria/cx-r3-b5.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en cx.json (1,850–2,100 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cx_helpers import card, fig_png, fig_svg, preg, save_cx_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "cx-r3-b5-svg-tiroides-cervical",
        "Cáncer avanzado de tiroides y disección cervical",
        "Histologías (papilar, folicular, medular, anaplásico) · ATA 2015 · Niveles II–VI · Complicaciones",
        [
            (
                "Biología y Perfil",
                "Diagnóstico molecular, marcadores y vía aérea",
                "BRAF V600E/RET/RAS en diferenciado; calcitonina y CEA en medular (descartar feocromocitoma); laringoscopía preoperatoria obligatoria en cáncer invasor o reintervención.",
            ),
            (
                "Resección Tiroidea",
                "Lobectomía vs. tiroidectomía total (ATA 2015)",
                "Lobectomía en tumores 1–4 cm intratiroideos sin ganglios ni radiación previa. Tiroidectomía total en >4 cm, extensión extratiroidea, bilateralidad, cN1 o medular.",
            ),
            (
                "Niveles Cervicales",
                "Vaciamiento central (VI) y lateral funcional (II–V)",
                "Central nivel VI terapéutico en cN1a (y profiláctico en medular). Lateral modificado II–V preserva nervio espinal accesorio, yugular interna y esternocleidomastoideo.",
            ),
            (
                "Seguridad Posop",
                "Hematoma, NLR, hipocalcemia y conducto torácico",
                "Hematoma sofocante: abrir suturas a la cabecera ANTES de reintubar. Vigilar calcio/PTH por hipoparatiroidismo y fuga quilosa izquierda tras disección de nivel IV.",
            ),
        ],
        nota="En el carcinoma anaplásico de tiroides evalúa BRAF V600E urgente y no demores el aseguramiento seguro de la vía aérea ni el inicio de terapia sistémica dirigida.",
    )
    write_clinical_svg(
        "cx-r3-b5-svg-suprarrenal-men",
        "Glándulas suprarrenales, MEN y tumores neuroendocrinos",
        "ESE/ENSAT 2023 · Bloqueo alfa previo · Adrenalectomía abierta vs. mínimamente invasiva · MEN 1/2",
        [
            (
                "Incidentaloma >1 cm",
                "Estudio funcional y caracterización por TC",
                "Descartar Cushing leve (cortisol posdexametasona 1 mg), feocromocitoma (metanefrinas) e hiperaldosteronismo. TC simple <=10 UH sugiere adenoma benigno.",
            ),
            (
                "Feocromocitoma",
                "Bloqueo alfa obligatorio antes del betabloqueo",
                "Iniciar alfabloqueador 7–14 días (fenoxibenzamina o doxazosina) más hidratación/sal; betabloqueador solo DESPUÉS para evitar crisis hipertensiva sin oposición.",
            ),
            (
                "Vía Quirúrgica",
                "Laparoscópica/retroperitoneoscópica vs. abierta",
                "Mínima invasión en lesiones benignas o feocromocitoma <6 cm. Carcinoma adrenocortical (>4–6 cm sospechoso): NO biopsiar; resección abierta en bloque sin ruptura.",
            ),
            (
                "MEN 1/2 y TNE",
                "Prioridad quirúrgica y crisis carcinoide",
                "MEN 1: paratiroides, páncreas, hipófisis. MEN 2A/2B: operar feocromocitoma PRIMERO antes que tiroides. TNE metastásico: profilaxis con octreótida IV perioperatoria.",
            ),
        ],
        nota="Nunca realices biopsia percutánea de una masa suprarrenal sin descartar bioquímicamente feocromocitoma; en carcinoma adrenocortical primario la biopsia está contraindicada.",
    )
    write_clinical_svg(
        "cx-r3-b5-svg-mama-oncoplastia",
        "Cáncer de mama avanzado y oncoplastia básica",
        "Neoadyuvancia · Respuesta patológica completa · Axila pos-QTNA · Oncoplastia nivel I y II",
        [
            (
                "Neoadyuvancia",
                "Estadio III, inflamatorio y biología tumoral",
                "Obligatoria en localmente avanzado e inflamatorio. Permite bajada de estadio y adaptar adyuvancia si no hay respuesta patológica completa (T-DM1 en HER2+, capecitabina en TN).",
            ),
            (
                "Manejo Axilar",
                "Disección axilar dirigida vs. linfadenectomía I–II",
                "De cN1 que convierte a ycN0: ganglio centinela dual + retiro del ganglio marcado con clip (>=3 ganglios, FN <10 %). Enfermedad residual o inflamatorio: niveles I–II.",
            ),
            (
                "Oncoplastia",
                "Nivel I (<20 % volumen) y Nivel II (20–50 %)",
                "Nivel I: remodelación glandular simple sin desplazamiento de complejo areola-pezón. Nivel II: patrones de mamoplastia terapéutica, pedículos y simetrización contralateral.",
            ),
            (
                "Morbilidad",
                "Linfedema, seroma, necrosis y nervio torácico largo",
                "Preservar nervio torácico largo (evitar escápula alada) y toracodorsal. Prevenir linfedema con ejercicio temprano, compresión, cuidado cutáneo y vigilancia longitudinal.",
            ),
        ],
        nota="En el carcinoma inflamatorio de mama la cirugía conservadora y el ganglio centinela están contraindicados: exige neoadyuvancia, mastectomía radical modificada y radioterapia.",
    )
    write_clinical_svg(
        "cx-r3-b5-svg-melanoma-epidermoide",
        "Melanoma cutáneo y carcinoma epidermoide avanzado",
        "Biopsia escisional · Márgenes por Breslow · Centinela · MSLT-II · Epidermoide alto riesgo",
        [
            (
                "Márgenes Breslow",
                "Biopsia escisional inicial y ampliación definitiva",
                "In situ: 0.5–1 cm. <=1.0 mm: 1 cm. 1.01–2.0 mm: 1–2 cm. >2.0 mm: 2 cm. La biopsia por rasurado impide estadificar el Breslow y debe evitarse.",
            ),
            (
                "Ganglio Centinela",
                "Indicaciones ASCO/SSO y NCCN en estadio cN0",
                "Ofrecer en melanoma >=0.8 mm (T1b–T4) o <0.8 mm con ulceración; discutir en alto riesgo por mitosis/edad. No rutinario en T1a sin factores adversos ni en epidermoide.",
            ),
            (
                "MSLT-II y Adyuvancia",
                "Vigilancia ecográfica vs. linfadenectomía terapéutica",
                "Centinela positivo microscópico ya NO obliga vaciamiento inmediato: vigilancia ecográfica + inmunoterapia anti-PD-1 o BRAF/MEK. Vaciamiento solo en cN+ macroscópico.",
            ),
            (
                "Epidermoide",
                "Alto riesgo, invasión perineural y terapia sistémica",
                "Oreja, labio, >2 cm, profundidad >6 mm o invasión perineural: márgenes amplios/Mohs, estudio ganglionar, radioterapia adyuvante o anti-PD-1 (cemiplimab) si es irresecable.",
            ),
        ],
        nota="En melanoma con ganglio centinela positivo microscópico, MSLT-II demostró igual supervivencia con vigilancia ecográfica y 74 % menos linfedema que el vaciamiento inmediato.",
    )
    write_clinical_svg(
        "cx-r3-b5-svg-sarcomas-retroperitoneo",
        "Sarcomas de retroperitoneo y extremidades",
        "TC/RM preoperatoria · Biopsia core · Resección multivisceral R0 · Preservación de extremidad · TARPSWG",
        [
            (
                "Imagen y Biopsia",
                "TC toracoabdominal, RM y aguja gruesa planificada",
                "Retroperitoneo: TC con contraste de tórax-abdomen-pelvis. Extremidades: RM contrastada. Biopsia core guiada por el trayecto de la futura incisión; prohibida enucleación.",
            ),
            (
                "Subtipos Clave",
                "Comportamiento según histología (TARPSWG)",
                "Liposarcoma bien diferenciado/desdiferenciado (riesgo local alto), leiomiosarcoma (metástasis hematógena, origen vascular) y sarcoma pleomórfico indiferenciado.",
            ),
            (
                "Cirugía En Bloque",
                "Compartimental retroperitoneal y extremidades",
                "Retroperitoneo: resección multivisceral R0 (riñón, colon, psoas si colindan) preservando órganos vitales no invadidos. Extremidad: cirugía preservadora + radioterapia.",
            ),
            (
                "Comité y Recaída",
                "Referencia a centro experto y recurrencia local",
                "Discusión obligatoria en comité multidisciplinario antes de operar. En recaída local considerar intervalo libre, multifocalidad, subtipo y radioterapia/quimioterapia.",
            ),
        ],
        nota="La primera cirugía es la mejor oportunidad de curación en sarcomas: enuclear una masa «parecida a un lipoma» condena al paciente a márgenes positivos y recurrencia.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b5-cancer-tiroides-diseccion-cervical",
            "numero": 1,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Cáncer avanzado de tiroides y disección cervical",
            "subtitulo": "Subtipos histológicos y perfil molecular, extensión tiroidea ATA 2015, vaciamiento cervical central y lateral funcional y manejo de complicaciones críticas",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Niveles ganglionares cervicales II–VI, preservación de estructuras en disección lateral modificada, nervio laríngeo recurrente y manejo del hematoma sofocante",
            "preguntaInicial": "Un paciente de 58 años presenta un nódulo tiroideo de 4.5 cm con extensión extratiroidea aparente, disfonía reciente y adenopatías laterocervicales izquierdas sospechosas en niveles III y IV: ¿cómo completas el abordaje preoperatorio, qué alcance quirúrgico ejecutas y cómo previenes o resuelves el hematoma cervical, la lesión del nervio laríngeo recurrente y la fuga quilosa?",
            "resumen": {
                "intro": "El cáncer de tiroides abarca un espectro biológico que va desde neoplasias diferenciadas de excelente pronóstico hasta entidades letales como el carcinoma anaplásico de tiroides. Para el residente de tercer año, dominar la estadificación preoperatoria, la elección racional de tiroidectomía total frente a lobectomía, el vaciamiento ganglionar cervical sistemático y el rescate inmediato de complicaciones posoperatorias define la seguridad oncológica y funcional del paciente.",
                "secciones": [
                    {
                        "titulo": "Histología, perfil molecular y vía aérea",
                        "rotulos": [
                            "Diferenciados",
                            "Medular",
                            "Anaplásico",
                            "Laringoscopía",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b5-svg-tiroides-cervical",
                            "Abordaje integrado del cáncer avanzado de tiroides: histología, niveles cervicales y complicaciones críticas.",
                        ),
                        "puntos": [
                            "El carcinoma papilar representa 80–85 % de los casos, se disemina por vía linfática y se asocia con mutación BRAF V600E (45–60 %) o fusiones RET/PTC, vinculadas a mayor agresividad y avidez reducida por yodo radiactivo. El carcinoma folicular se propaga por vía hematógena (pulmón y hueso) y suele exhibir mutaciones RAS o reordenamiento PAX8-PPARG, exigiendo confirmar invasión capsular o vascular en la pieza definitiva.",
                            "El carcinoma medular deriva de las células C parafoliculares, secreta calcitonina y antígeno carcinoembrionario (CEA) y puede ser esporádico o hereditario por mutación germinal en RET (MEN 2A y 2B). Antes de cualquier resección por carcinoma medular es obligatorio descartar bioquímicamente un feocromocitoma concomitante y realizar tamizaje de hiperparatiroidismo primario para evitar una crisis catecolaminérgica letal en el transoperatorio.",
                            "El carcinoma anaplásico de tiroides es una neoplasia indiferenciada de crecimiento explosivo con invasión rápida de tráquea, esófago y grandes vasos. Ante su sospecha clínica se requiere biopsia con aguja gruesa urgente, determinación inmediata de BRAF V600E (la combinación dabrafenib más trametinib transforma la supervivencia), evaluación de resecabilidad y definición temprana de la vía aérea en conjunto con un equipo multidisciplinario.",
                            "Toda neoplasia tiroidea localmente avanzada, con disfonía, adenopatías laterales o antecedente de cirugía cervical requiere laringoscopía preoperatoria para documentar la movilidad de las cuerdas vocales. Además, el ultrasonido cervical de alta resolución con mapeo de niveles I–VI (y tomografía contrastada con atención a tráquea, esófago y mediastino si hay sospecha de invasión) planifica la extensión real de la resección.",
                        ],
                    },
                    {
                        "titulo": "Tiroidectomía total frente a lobectomía",
                        "rotulos": [
                            "Lobectomía",
                            "Total",
                            "Extratiroidea",
                            "Nervio recurrente",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-tiroides-eje",
                            "Correlación anatómica y funcional del eje tiroideo para sustentar la extensión quirúrgica y el seguimiento posoperatorio con TSH y tiroglobulina.",
                        ),
                        "puntos": [
                            "Según las guías ATA 2015, la lobectomía tiroidea con istmectomía es suficiente en carcinomas diferenciados de 1 a 4 cm estrictamente intratiroideos, unifocales, sin invasión vascular amplia, sin metástasis ganglionares clínicas ni a distancia y sin antecedente de radiación cervical o historia familiar agresiva. Reduce el riesgo de hipoparatiroidismo permanente y preserva función tiroidea en cerca de dos tercios de los pacientes.",
                            "La tiroidectomía total está indicada en tumores mayores de 4 cm, extensión extratiroidea macroscópica, compromiso bilateral, enfermedad ganglionar clínica (cN1) o metástasis a distancia, así como cuando el comité planea terapia adyuvante con yodo radiactivo o seguimiento estrecho con tiroglobulina. En el carcinoma medular, la tiroidectomía total es siempre el estándar por su frecuente multifocalidad y la ausencia de captación de yodo.",
                            "Cuando el tumor infiltra músculos pretiroideos (esternotiroideo o esternohioideo), estos se resecan en bloque con el lóbulo afectado sin penalidad funcional significativa. Si existe invasión focal superficial de la tráquea o del cartílago cricoides sin penetración intraluminal, el rasurado traqueal (shaving) logra control local aceptable cuando el tumor residual es microscópico; la invasión transmural requiere resección en ventana o traqueal segmentaria con anastomosis término-terminal.",
                            "Ante invasión del nervio laríngeo recurrente (NLR), la conducta depende de su función preoperatoria. Si la cuerda vocal aún es móvil y el nervio no está englobado circunferencialmente, se intenta disección preservadora dejando residuo microscópico mínimo tratable con yodo radiactivo. Si la parálisis preoperatoria está documentada y el nervio está totalmente rodeado por tumor, se sacrifica el NLR para conseguir resección R0.",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer de 52 años con papilar de 3.2 cm derecho, invasión del esternotiroideo y parálisis vocal derecha preoperatoria. ¿Qué extensión realizas?",
                            "respuesta": "Tiroidectomía total con músculo esternotiroideo en bloque y sacrificio del NLR derecho solo si está invadido, protegiendo el NLR izquierdo y paratiroides.",
                        },
                    },
                    {
                        "titulo": "Vaciamiento cervical central (nivel VI)",
                        "rotulos": [
                            "Límites VI",
                            "Terapéutico",
                            "Profiláctico",
                            "Paratiroides",
                        ],
                        "puntos": [
                            "El compartimento central (nivel VI) abarca los ganglios prelaríngeos (Delfiano), pretraqueales y paratraqueales bilaterales. Sus límites anatómicos precisos son el hueso hioides en sentido superior, la escotadura esternal en sentido inferior y las arterias carótidas comunes en ambos lados; esta delimitación debe respetarse sistemáticamente para lograr una limpieza oncológica completa sin dejar tejido residual paratraqueal oculto.",
                            "La disección central terapéutica está indicada de manera absoluta en todo paciente con metástasis ganglionares centrales identificables por ultrasonido, punción o inspección intraoperatoria (cN1a) y cuando existen metástasis laterales confirmadas (cN1b), dada la altísima coexistencia de enfermedad en el nivel VI. Debe efectuarse de forma compartimental formal, evitando siempre el muestreo aislado o la simple resección de ganglios sueltos.",
                            "La disección central profiláctica en carcinoma papilar cN0 sigue siendo selectiva: ATA 2015 la considera razonable en tumores avanzados T3 o T4, afectación lateral cN1b o cuando la información histológica modificará la decisión de yodo radiactivo. En contraste, en el carcinoma medular de tiroides la disección central profiláctica es obligatoria desde el inicio por la alta frecuencia de micrometástasis tempranas.",
                            "La morbilidad principal del vaciamiento central es el hipoparatiroidismo posoperatorio y la lesión del NLR. Durante la disección paratraqueal inferior es fundamental identificar la irrigación de las paratiroides superiores (más constantes cerca del cruce con el NLR), preservar sus pedículos vasculares y realizar autotrasplante inmediato en el músculo esternocleidomastoideo si alguna glándula se desvasculariza o se extrae inadvertidamente.",
                        ],
                    },
                    {
                        "titulo": "Vaciamiento lateral funcional (niveles II–V)",
                        "rotulos": [
                            "Indicación cN1b",
                            "Niveles IIa–Vb",
                            "Estructuras sanas",
                            "En medular",
                        ],
                        "puntos": [
                            "En carcinoma diferenciado de tiroides, la disección lateral cervical se realiza únicamente con intención terapéutica cuando se confirma enfermedad ganglionar metastásica (cN1b) mediante punción con aguja fina, citología y medición de tiroglobulina en el lavado de la aguja. No existe indicación de vaciamiento lateral profiláctico rutinario en el carcinoma papilar o folicular sin evidencia clínica o ecográfica de compromiso lateral.",
                            "El estándar oncológico es la disección radical modificada selectiva que incluye sistemáticamente los niveles IIa, III, IV y Vb (ampliando a IIb o Va si existen ganglios sospechosos), respetando el nivel I por su excepcional afectación en tiroides. Esta extensión se aborda mediante incisión cervical transversa prolongada en palo de hockey o escalonada para obtener exposición óptima desde la base del cráneo hasta la clavícula.",
                            "Se denomina disección funcional o modificada porque preserva las tres estructuras clásicas no linfáticas del cuello: el nervio espinal accesorio (XI par, evita caída y disfunción dolorosa del hombro), la vena yugular interna (crucial si el vaciamiento es bilateral) y el músculo esternocleidomastoideo. Asimismo, deben identificarse y protegerse cuidadosamente el nervio frénico sobre el escaleno anterior, el plexo braquial, el nervio vago y el hipogloso.",
                            "En el carcinoma medular de tiroides, la estrategia lateral se guía por el ultrasonido y la calcitonina basal preoperatoria: ante calcitonina superior a 20 pg/mL algunos protocolos consideran disección lateral ipsilateral, y con valores mayores a 200 pg/mL aumenta sustancialmente el riesgo de metástasis bilaterales. Si se documenta compromiso en el lado contralateral, la disección bilateral debe planificarse cuidadosamente protegiendo al menos una vena yugular.",
                        ],
                    },
                    {
                        "titulo": "Hematoma sofocante y parálisis del NLR",
                        "rotulos": [
                            "Hematoma agudo",
                            "Abrir en cama",
                            "Lesión unilateral",
                            "Lesión bilateral",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Riguroso control técnico y hemostático en campo cervical estéril para minimizar hematoma sofocante y contaminación en reexploraciones urgentes.",
                        ),
                        "puntos": [
                            "El hematoma cervical posoperatorio con compromiso de vía aérea ocurre en 0.5–1.5 % de las tiroidectomías, habitualmente en las primeras 6 a 24 horas. La causa primaria de asfixia no es la compresión mecánica directa de los anillos traqueales rígidos, sino la congestión venosa supraglótica y el edema laríngeo severo desencadenados por presión venosa aumentada dentro del compartimento pretiroideo cerrado.",
                            "Ante estridor, disnea, agitación, sensación de opresión cervical o cuello tenso y edematoso, se impone abrir DE INMEDIATO la herida quirúrgica a la cabecera del paciente retirando las suturas cutáneas y las de la fascia o músculos pretiroideos para evacuar coágulos antes de intentar la intubación. Solo después de descomprimir el cuello se traslada al paciente a quirófano para reexploración hemostática formal y lavado estéril.",
                            "La lesión unilateral del NLR produce disfonía, voz débil y riesgo variable de microaspiración por parálisis en posición paramediana o intermedia; cuando es neuropraxia por tracción o calor cercano, hasta 80–90 % recuperan en semanas a meses con rehabilitación foniátrica. El monitoreo intraoperatorio nervioso facilita la confirmación de integridad anatómica y alerta sobre pérdida de señal antes de disecar el segundo lado (tiroidectomía en dos tiempos).",
                            "La parálisis bilateral del NLR es una urgencia respiratoria extrema porque ambas cuerdas vocales permanecen en aducción casi media provocando estridor agudo e imposibilidad para ventilar inmediatamente tras la extubación. El tratamiento inicial consiste en reintubación endotraqueal segura y administración de esteroides; si la parálisis persiste tras varios días de evaluación endoscópica, puede requerir traqueostomía temporal o posterior cordotomía láser.",
                        ],
                        "ejercicio": {
                            "pregunta": "Cuatro horas postiroidectomía total, una paciente presenta estridor, cuello duro y tensión incisional. ¿Cuál es la primera maniobra?",
                            "respuesta": "Abrir de inmediato suturas cutáneas y pretiroideas en cabecera para evacuar el hematoma antes de intubar y llevar a quirófano.",
                        },
                    },
                    {
                        "titulo": "Hipoparatiroidismo y conducto torácico",
                        "rotulos": [
                            "Hipocalcemia",
                            "Reposición",
                            "Fuga quilosa",
                            "Conducto torácico",
                        ],
                        "puntos": [
                            "La hipocalcemia sintomática tras tiroidectomía total y vaciamiento central deriva de isquemia, manipulación o resección inadvertida de las glándulas paratiroides. La medición de hormona paratiroidea (PTH) intacta a las 1–4 horas posoperatorias predice con alta sensibilidad el riesgo: valores inferiores a 10–15 pg/mL o caída mayor a 65–70 % obligan a suplementación profiláctica inmediata con calcio oral y calcitriol.",
                            "Clínicamente se manifiesta con parestesias peribucales y acrales, signos de Chvostek y Trousseau, espasmo carpopedal, laringoespasmo y prolongación del intervalo QT con riesgo de arritmias. La hipocalcemia sintomática grave o con calcio ionizado muy bajo exige gluconato de calcio intravenoso (1–2 g en 10–20 min con monitoreo electrocardiográfico), seguido de infusión y corrección concomitante de hipomagnesemia refractaria.",
                            "La lesión del conducto torácico ocurre en 1–3 % de las disecciones laterales izquierdas al explorar el nivel IV detrás del ángulo yugulosubclavio de Pirogoff (el lado derecho alberga el conducto linfático derecho, de presentación menos frecuente). Durante la cirugía conviene realizar una maniobra de Valsalva controlada con Trendelenburg ligero antes de cerrar para detectar fuga linfática transparente o lechosa y ligarla con clips o sutura fina no absorbible.",
                            "En el posoperatorio, la aparición de débito lechoso rico en triglicéridos (>110 mg/dL) o de gran volumen al reiniciar la vía oral confirma una fístula quilosa. El débito bajo (<500 mL/día) suele ceder con dieta libre de grasas con triglicéridos de cadena media, compresión local y análogos de somatostatina (octreótida); los débitos altos sostenidos (>500–1,000 mL/día) o refractarios requieren reexploración quirúrgica temprana para ligadura directa y refuerzo tisular, o embolización linfática percutánea por radiología intervencionista. En la vigilancia oncológica posterior del carcinoma diferenciado se ajustan las metas de supresión de TSH y se miden tiroglobulina y anticuerpos antitiroglobulina seriados.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa de neoplasias tiroideas para el cirujano R3",
                    "columnas": ["Subtipo", "Perfil molecular y marcador", "Abordaje quirúrgico estándar"],
                    "filas": [
                        ["Papilar", "BRAF V600E, RET/PTC; tiroglobulina posoperatoria", "Lobectomía (1–4 cm bajo riesgo) o total; nivel VI/II–V solo si cN+ o T3–T4"],
                        ["Folicular", "RAS, PAX8-PPARG; diseminación hematógena pulmonar/ósea", "Lobectomía inicial si citología indeterminada; totalizar si invasión vascular amplia o multifocalidad"],
                        ["Medular", "RET germinal/somático; calcitonina y CEA", "Descartar feocromocitoma previo; tiroidectomía total + nivel VI profiláctico siempre"],
                        ["Anaplásico", "BRAF V600E urgente, TP53, TERT", "Biopsia core urgente, asegurar vía aérea y terapia dirigida o paliativa multidisciplinaria"],
                    ],
                },
                "banderas_rojas": [
                    "Operar un carcinoma medular de tiroides sin descartar bioquímicamente feocromocitoma previo (riesgo de crisis hipertensiva letal transoperatoria).",
                    "Intentar reintubar un hematoma cervical sofocante sin abrir primero las suturas cutáneas y pretiroideas en la cabecera.",
                    "Ejecutar disección lateral cervical sin punción confirmatoria ni tiroglobulina en lavado de aguja en carcinoma diferenciado.",
                    "Sacrificar un nervio laríngeo recurrente con cuerda vocal móvil cuando solo hay adherencia superficial resecable en rasurado.",
                    "Ignorar un débito cervical lechoso de alto gasto tras vaciamiento izquierdo de nivel IV sin medir triglicéridos ni restringir grasas.",
                ],
                "perlas": [
                    "La laringoscopía preoperatoria es obligatoria en cáncer tiroideo invasor, disfonía, adenopatías laterales o cuello previamente operado.",
                    "En la disección cervical lateral funcional (niveles II–V) se preservan el nervio espinal accesorio, la yugular interna y el esternocleidomastoideo.",
                    "Una PTH intacta posoperatoria <10–15 pg/mL predice alto riesgo de hipocalcemia y justifica iniciar calcio oral y calcitriol profiláctico inmediato.",
                    "El carcinoma medular exige tiroidectomía total más disección central nivel VI profiláctica desde la primera intervención quirúrgica.",
                    "La maniobra de Valsalva al concluir una disección izquierda de nivel IV ayuda a identificar y ligar lesiones del conducto torácico.",
                    "En el carcinoma anaplásico de tiroides, detectar BRAF V600E de manera urgente abre la puerta a terapia neoadyuvante con dabrafenib y trametinib.",
                ],
            },
            "guion": {
                "entrada": "Arrancamos el bloque cinco de Cirugía General R3 con un escenario de alto impacto técnico y anatómico: el cáncer avanzado de tiroides y la disección cervical sistemática, desde la biología molecular hasta el rescate inmediato de sus complicaciones posoperatorias.",
                "puentes": [
                    "Primero integremos los cuatro subtipos histológicos, sus mutaciones clave y el valor de la laringoscopía preoperatoria antes de entrar al quirófano.",
                    "Ahora comparemos cuándo basta una lobectomía y cuándo corresponde una tiroidectomía total según los criterios de la asociación tiroidea de dos mil quince.",
                    "Entremos al compartimento central, nivel seis, revisando sus límites exactos, indicaciones terapéuticas frente a profilácticas y protección de las paratiroides.",
                    "Avancemos al cuello lateral para trazar la disección funcional modificada de niveles dos a cinco y las tres estructuras que debemos preservar.",
                    "Revisemos las dos emergencias respiratorias inmediatas en sala de recuperación: el hematoma cervical sofocante y la parálisis del nervio laríngeo recurrente.",
                    "Cerraremos con el manejo preciso del hipoparatiroidismo posoperatorio y la fuga quilosa por lesión del conducto torácico izquierdo.",
                ],
                "cierre": "En cirugía tiroidea avanzada, planificar con ultrasonido, laringoscopía y perfil molecular evita improvisar; si surge un hematoma sofocante, recuerda siempre descomprimir primero la herida en la cama del paciente antes de intentar cualquier intubación.",
            },
            "tarjetas": [
                card("¿Qué mutación somática es característica del carcinoma papilar agresivo y del carcinoma anaplásico de tiroides con diana terapéutica urgente?", "BRAF V600E; en el carcinoma anaplásico de tiroides su detección urgente permite iniciar terapia combinada con dabrafenib y trametinib."),
                card("¿Qué dos estudios bioquímicos son obligatorios ANTES de llevar a quirófano a un paciente con carcinoma medular de tiroides?", "Calcitonina y antígeno carcinoembrionario (CEA) para estadificación, y metanefrinas fraccionadas para descartar feocromocitoma asociado a MEN 2."),
                card("¿Cuáles son los límites anatómicos exactos del vaciamiento ganglionar cervical central (nivel VI)?", "Superior: hueso hioides; inferior: escotadura esternal; laterales: ambas arterias carótidas comunes."),
                card("¿Qué tres estructuras no linfáticas preserva la disección cervical radical modificada (funcional) de los niveles II–V?", "El nervio espinal accesorio (XI par), la vena yugular interna y el músculo esternocleidomastoideo."),
                card("Según ATA 2015, ¿cuándo es aceptable una lobectomía tiroidea en carcinoma diferenciado de tiroides?", "En tumores de 1 a 4 cm estrictamente intratiroideos, unifocales, cN0, sin radiación previa ni metástasis a distancia."),
                card("¿En qué subtipo histológico tiroideo es obligatoria la disección central (nivel VI) profiláctica desde la primera cirugía?", "En el carcinoma medular de tiroides, por su alta tasa de metástasis ganglionares centrales ocultas y falta de avidez por yodo radiactivo."),
                card("¿Cuál es la causa fisiopatológica principal de asfixia en un hematoma cervical sofocante postiroidectomía?", "La congestión venosa supraglótica y el edema laríngeo severo secundarios a hipertensión compartimental en el cuello cerrado."),
                card("¿Qué maniobra inicial es obligatoria ante estridor agudo por hematoma cervical tenso en sala de recuperación?", "Abrir de inmediato las suturas cutáneas y de la fascia/músculos pretiroideos a la cabecera para evacuar coágulos ANTES de reintubar."),
                card("¿Qué actitud se toma ante un nervio laríngeo recurrente englobado por tumor cuando la parálisis ipsilateral ya estaba documentada preoperatoriamente?", "Sacrificar el nervio laríngeo recurrente comprometido para lograr una resección R0, protegiendo estrictamente el nervio contralateral."),
                card("¿Qué umbral de PTH intacta a las 1–4 horas posoperatorias predice alto riesgo de hipocalcemia tras tiroidectomía total?", "PTH intacta inferior a 10–15 pg/mL (o caída >65–70 % respecto al basal), lo que indica iniciar calcio oral y calcitriol profiláctico."),
                card("¿Qué prueba bioquímica en el drenaje cervical confirma una lesión posoperatoria del conducto torácico tras vaciamiento izquierdo de nivel IV?", "Líquido de aspecto lechoso con concentración de triglicéridos superior a 110 mg/dL (o presencia de quilomicrones)."),
                card("¿Cuál es la conducta ante un débito quiloso cervical alto (>500–1,000 mL/día) que no responde a dieta baja en grasas ni octreótida?", "Reexploración quirúrgica temprana para ligadura directa del conducto torácico (con refuerzo muscular/tisular) o embolización linfática."),
            ],
            "preguntas": [
                preg(1, "Un hombre de 49 años con nódulo tiroideo de 2.8 cm y punción compatible con carcinoma medular de tiroides tiene calcitonina basal de 340 pg/mL y antecedente familiar de muerte súbita hipertensiva. ¿Qué estudio resulta indispensable ANTES de programar la tiroidectomía?", [
                    ("Gammagrama tiroideo con yodo 131 en dosis ablativa", False, "El carcinoma medular no capta yodo radiactivo y no omite el riesgo anestésico catecolaminérgico."),
                    ("Metanefrinas fraccionadas libres en plasma o en orina de 24 horas para descartar feocromocitoma", True, "Todo carcinoma medular debe evaluarse para MEN 2; un feocromocitoma oculto provoca crisis hipertensiva letal durante la inducción o cirugía tiroidea."),
                    ("Supresión agresiva de TSH con levotiroxina durante 8 semanas", False, "Las células C parafoliculares no responden al estímulo de TSH ni sustituyen la exclusión de feocromocitoma."),
                    ("Radioterapia cervical externa neoadyuvante", False, "La radioterapia no es el tratamiento primario ni descarta enfermedad suprarrenal concomitante."),
                ]),
                preg(2, "Una mujer de 37 años acude con carcinoma papilar de tiroides de 2.1 cm confinado al lóbulo derecho, unifocal, sin invasión extratiroidea, sin radiación previa y mapeo ecográfico cervical completamente negativo (cN0). ¿Cuál es el manejo quirúrgico recomendado por ATA 2015?", [
                    ("Tiroidectomía total con vaciamiento central y lateral bilateral profiláctico", False, "El vaciamiento lateral profiláctico carece de indicación y multiplica morbilidad sin mejorar supervivencia."),
                    ("Vigilancia activa exclusiva con ultrasonido cada dos años", False, "La vigilancia activa se reserva habitualmente para microcarcinomas <=1 cm estrictamente seleccionados, no para 2.1 cm."),
                    ("Lobectomía tiroidea derecha con istmectomía", True, "En tumores diferenciados de 1–4 cm intratiroideos de bajo riesgo sin ganglios ni radiación previa, la lobectomía ofrece igual supervivencia con menor morbilidad."),
                    ("Enucleación simple del nódulo preservando cápsula posterior y parénquima derecho", False, "La enucleación está contraindicada en cáncer tiroideo por riesgo de márgenes positivos y recurrencia local."),
                ]),
                preg(3, "Un paciente de 62 años es intervenido por carcinoma papilar T4a con adenopatías laterocervicales derechas positivas en los niveles III y IV confirmadas por tiroglobulina en lavado de aguja. Además de tiroidectomía total y vaciamiento central nivel VI, ¿qué disección lateral está indicada?", [
                    ("Exéresis aislada («picking») de los dos ganglios palpables en niveles III y IV", False, "El muestreo aislado dispara la tasa de recurrencia regional y dificulta reintervenciones."),
                    ("Disección radical clásica sacrificando nervio espinal accesorio, yugular interna y esternocleidomastoideo", False, "La disección radical clásica genera severa morbilidad del hombro y no aporta ventaja oncológica sobre la funcional."),
                    ("Disección lateral únicamente del nivel IV preservando niveles II y III", False, "Omitir niveles IIa, III y Vb deja enfermedad nodal oculta frecuente en carcinoma papilar cN1b."),
                    ("Disección lateral funcional modificada que abarque niveles IIa, III, IV y Vb preservando XI par, vena yugular interna y esternocleidomastoideo", True, "La disección compartimental selectiva funcional controla el drenaje linfático real con preservación funcional del hombro y cuello."),
                ]),
                preg(4, "Cinco horas después de una tiroidectomía total difícil, una mujer de 55 años presenta agitación intensa, voz apagada, estridor inspiratorio progresivo y un cuello tenso con herida abombada. ¿Cuál es la primera intervención correcta?", [
                    ("Abrir inmediatamente las suturas cutáneas y musculares en la cabecera del paciente para evacuar el hematoma antes de intubar", True, "Descomprimir el compartimento revierte el edema venoso laríngeo y facilita una vía aérea segura antes de trasladar a quirófano."),
                    ("Administrar hidrocortisona intravenosa y observar 45 minutos en cama", False, "Retrasar la descompresión en presencia de estridor por hematoma evoluciona rápidamente a paro hipóxico."),
                    ("Solicitar tomografía cervical urgente con contraste antes de tocar los puntos", False, "Salir del área de cuidados para una tomografía en compromiso agudo de vía aérea es letal."),
                    ("Realizar compresión firme manual sobre la herida con vendaje elástico", False, "Aumentar la presión externa empeora el edema supraglótico y precipita la asfixia."),
                ]),
                preg(5, "Durante una tiroidectomía total con vaciamiento central por carcinoma papilar avanzado, observas una paratiroides inferior izquierda violácea e isquémica sin posibilidad de recuperar pedículo vascular. ¿Qué conducta técnica es correcta?", [
                    ("Desecharla en patología y programar calcio intravenoso permanente", False, "Perder tejido paratiroideo viable innecesariamente aumenta el riesgo de hipoparatiroidismo definitivo."),
                    ("Fragmentarla y autotrasplantarla en un bolsillo muscular del esternocleidomastoideo tras confirmar tejido paratiroideo", True, "El autotrasplante inmediato de una glándula desvascularizada recupera función endocrina en semanas y previene hipoparatiroidismo permanente."),
                    ("Colocarla libremente sobre la tráquea sin vascularización ni bolsillo", False, "Sin contacto vascular adecuado en lecho muscular el injerto se necrosa."),
                    ("Fijarla con clip metálico sobre el nervio laríngeo recurrente", False, "Lesionaría térmicamente o por compresión el nervio laríngeo recurrente."),
                ]),
                preg(6, "A las 48 horas de una disección lateral cervical izquierda que incluyó nivel IV, al reiniciar dieta blanda el drenaje cervical cambia a líquido lechoso de 850 mL/24 h con triglicéridos de 640 mg/dL. ¿Cuál es la causa anatómica y manejo escalonado?", [
                    ("Absceso cervicomediastínico por perforación esofágica; drenaje externo y observación", False, "El aspecto lechoso y los triglicéridos >110 mg/dL definen fuga quilosa, no perforación esofágica."),
                    ("Hematoma en lisis; suspender heparina profiláctica y retirar el drenaje", False, "Retirar el drenaje ante fuga quilosa de alto débito provoca quiloma a tensión y necrosis de colgajos."),
                    ("Lesión del conducto torácico; iniciar dieta sin grasas con triglicéridos de cadena media, octreótida y considerar reexploración temprana si persiste gasto alto", True, "El conducto torácico desemboca en el ángulo yugulosubclavio izquierdo y las fístulas >500–1,000 mL/día suelen requerir reparación si no bajan con terapia médica."),
                    ("Fístula salival por lesión de parótida; administrar antibióticos antiestafilocócicos", False, "La parótida no se relaciona con el nivel IV y el líquido no es rico en triglicéridos."),
                ]),
                preg(7, "Un paciente de 71 años presenta masa cervical pétrea de crecimiento súbito en 3 semanas con invasión traqueal y estridor leve; la biopsia con aguja gruesa reporta carcinoma anaplásico de tiroides. ¿Cuál determinación molecular debe solicitarse de urgencia?", [
                    ("Tiroglobulina sérica posestímulo con TSH recombinante", False, "El carcinoma anaplásico pierde diferenciación y no expresa tiroglobulina útil."),
                    ("Estado de mutación BRAF V600E", True, "En el carcinoma anaplásico de tiroides con BRAF V600E, la terapia dirigida dabrafenib más trametinib logra respuestas rápidas incluso en enfermedad irresecable."),
                    ("Receptores de estrógeno y progesterona", False, "Esos marcadores corresponden a cáncer de mama, no a neoplasias anaplásicas de tiroides."),
                    ("Calcitonina estimulada con pentagastrina", False, "La calcitonina es marcador del carcinoma medular derivado de células C."),
                ]),
                preg(8, "En el primer día posoperatorio de una tiroidectomía total con vaciamiento central, una paciente refiere parestesias peribucales intensas, espasmo carpopedal y calcio sérico ionizado de 0.78 mmol/L. ¿Cuál es el tratamiento inmediato?", [
                    ("Alta con dieta rica en lácteos y revisión en 7 días", False, "La hipocalcemia sintomática severa puede provocar laringoespasmo y arritmias ventriculares letales."),
                    ("Administración de furosemida intravenosa para eliminar fósforo", False, "Los diuréticos de asa incrementan la excreción renal de calcio y empeoran la crisis."),
                    ("Gluconato de calcio intravenoso lento bajo monitoreo cardíaco, revisar magnesio y escalar calcio oral más calcitriol", True, "La tetania hipocalcémica requiere reposición intravenosa inmediata, vigilancia del intervalo QT y corrección de hipomagnesemia asociada."),
                    ("Calcitonina subcutánea para fijar calcio sérico", False, "La calcitonina reduce el calcio sérico y está estrictamente contraindicada en hipocalcemia."),
                ]),
            ],
            "caso": {
                "titulo": "Carcinoma papilar invasor con enfermedad cervical lateral",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Valoras a un hombre de 57 años con masa tiroidea izquierda de 4.4 cm, adenopatías pétreas en niveles III y IV izquierdos y voz ronca progresiva. El ultrasonido sospecha invasión posterior izquierda. ¿Qué pasos preoperatorios son indispensables antes de programar la resección?",
                        "opciones": [
                            {"t": "Llevarlo de inmediato a lobectomía izquierda sin estudios vocales ni mapeo", "ok": False, "ir": "n1", "fb": "Error de seguridad: omitir laringoscopía y mapeo ganglionar expone a parálisis bilateral inadvertida y cirugía incompleta."},
                            {"t": "Realizar laringoscopía preoperatoria, mapeo ecográfico I–VI con punción/tiroglobulina de ganglios sospechosos y TC contrastada para evaluar vía aérea y esófago", "ok": True, "ir": "n2", "fb": "Excelente planeación R3: documentas función cordal basal, confirmas cN1b y defines si existe invasión laringotraqueal."},
                            {"t": "Indicar yodo radiactivo ablativo primero para encoger el tumor antes de operar", "ok": False, "ir": "n1", "fb": "El yodo radiactivo no funciona con tejido tiroideo sano ni reemplaza la resección quirúrgica primaria."},
                        ],
                    },
                    "n2": {
                        "texto": "La laringoscopía confirma parálisis de cuerda vocal izquierda, la punción de nivel IV resulta positiva para carcinoma papilar y la TC descarta invasión intraluminal traqueal pero muestra contacto estrecho en músculo esternotiroideo. ¿Qué operación realizas?",
                        "opciones": [
                            {"t": "Tiroidectomía total con resección en bloque del esternotiroideo, vaciamiento central nivel VI y disección lateral funcional izquierda niveles IIa–Vb preservando XI par, yugular interna y esternocleidomastoideo", "ok": True, "ir": "n3", "fb": "Estrategia oncológica óptima: resección compartimental completa preservando el NLR derecho y estructuras no linfáticas del cuello."},
                            {"t": "Lobectomía izquierda con resección aislada del ganglio palpable del nivel IV", "ok": False, "ir": "n2", "fb": "Insuficiente en un tumor >4 cm cN1b con parálisis ipsilateral y alto riesgo de enfermedad residual."},
                            {"t": "Disección cervical radical clásica sacrificando yugular interna y nervio espinal accesorio", "ok": False, "ir": "n2", "fb": "Innecesariamente mórbido; no existe evidencia de invasión directa de esas estructuras."},
                        ],
                    },
                    "n3": {
                        "texto": "Antes de cerrar el cuello tras la disección izquierda del nivel IV, aplicas presión positiva sostenida (maniobra de Valsalva) y notas un fino goteo lechoso detrás del ángulo yugulosubclavio. ¿Cuál es la conducta inmediata?",
                        "opciones": [
                            {"t": "Ignorarlo porque la mayoría se resuelven solos al retirar el drenaje", "ok": False, "ir": "n3", "fb": "Una lesión franca identificada en el transoperatorio debe repararse de inmediato para evitar fístula de alto débito."},
                            {"t": "Ligar directamente el conducto lesionado con sutura fina no absorbible o clips y confirmar ausencia de fuga con nueva Valsalva, dejando drenaje aspirativo", "ok": True, "ir": "fin", "fb": "Manejo técnico impecable: reparaste la fuga en el momento de mayor éxito antes de que genere quiloma o desnutrición."},
                            {"t": "Cauterizar ampliamente con monopolar a ciegas en el ángulo venoso", "ok": False, "ir": "n3", "fb": "El monopolar no sella el conducto linfático y pone en riesgo la vena yugular, subclavia y nervio frénico."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste laringoscopía preoperatoria, vaciamiento central y lateral funcional y reparación inmediata del conducto torácico.",
                    },
                },
            },
            "guias": [
                {"nombre": "ATA — Adult Patients with Thyroid Nodules and Differentiated Thyroid Cancer", "anio": 2015, "url": "https://doi.org/10.1089/thy.2015.0020"},
                {"nombre": "ATA — Revised Guidelines for the Management of Medullary Thyroid Carcinoma", "anio": 2015, "url": "https://doi.org/10.1089/thy.2014.0335"},
                {"nombre": "ATA — Management of Patients with Anaplastic Thyroid Cancer", "anio": 2021, "url": "https://doi.org/10.1089/thy.2020.0944"},
                {"nombre": "AAES — Guidelines for the Definitive Surgical Management of Thyroid Disease in Adults", "anio": 2020, "url": "https://doi.org/10.1097/SLA.0000000000003580"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Thyroid Carcinoma", "anio": 2024, "url": "https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1466"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b5-suprarrenal-men-neuroendocrinos",
            "numero": 2,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Cirugía de glándulas suprarrenales y tumores neuroendocrinos",
            "subtitulo": "Incidentaloma suprarrenal, bloqueo alfa en feocromocitoma, vías laparoscópica y retroperitoneoscópica, carcinoma adrenocortical, síndromes MEN 1/2 y crisis carcinoide",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo del incidentaloma suprarrenal, preparación alfa/beta en feocromocitoma, resección abierta de carcinoma adrenocortical y prioridad quirúrgica en MEN 2",
            "preguntaInicial": "Una mujer de 48 años con antecedente de nódulo tiroideo medular sospechoso acude por incidentaloma suprarrenal derecho de 4.8 cm con 28 unidades Hounsfield en tomografía simple: ¿cómo descartas funcionalidad y malignidad, qué bloqueo farmacológico exiges antes de operar, qué abordaje eliges y en qué orden resuelves un síndrome MEN 2?",
            "resumen": {
                "intro": "La patología quirúrgica suprarrenal y neuroendocrina exige unir precisión bioquímica, rigor hemodinámico y decisión anatómica antes de realizar la primera incisión. Un error preoperatorio —como biopsiar un carcinoma adrenocortical o entrar a quirófano sin bloqueo alfa en un feocromocitoma— acarrea consecuencias devastadoras. Este tema consolida el manejo moderno del incidentaloma, los tumores funcionantes, el cáncer adrenocortical, los síndromes MEN y los tumores neuroendocrinos gastrointestinales.",
                "secciones": [
                    {
                        "titulo": "Incidentaloma suprarrenal: función e imagen",
                        "rotulos": [
                            "Cortisol leve",
                            "Feocromocitoma",
                            "Adenoma <=10 UH",
                            "Indeterminadas",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b5-svg-suprarrenal-men",
                            "Protocolo integral para incidentaloma suprarrenal, feocromocitoma, carcinoma adrenocortical, síndromes MEN y tumores neuroendocrinos.",
                        ),
                        "puntos": [
                            "Todo incidentaloma suprarrenal mayor o igual a 1 cm descubierto en un estudio solicitado por otro motivo requiere simultáneamente dos evaluaciones: descartar hipersecreción hormonal y estimar riesgo de malignidad según las guías ESE/ENSAT 2023. Para descartar secreción autónoma leve de cortisol (la alteración funcional más común) se solicita prueba de supresión nocturna con 1 mg de dexametasona; un cortisol sérico matutino mayor a 1.8 mcg/dL orienta a secreción autónoma, valorando comorbilidades cardiometabólicas como diabetes o hipertensión al decidir cirugía.",
                            "En todo incidentaloma homogéneo mayor a 10 UH o ante hipertensión, cefalea, palpitaciones o diaforesis se descarta feocromocitoma mediante metanefrinas fraccionadas libres plasmáticas o urinarias de 24 horas (sensibilidad cercana a 99 %). Si coexiste hipertensión arterial o hipokalemia inexplicada se determina la relación aldosterona/actividad de renina plasmática para identificar hiperaldosteronismo primario antes de plantear resección quirúrgica.",
                            "La caracterización radiológica inicia con tomografía simple sin contraste: una masa homogénea menor de 4 cm con densidad menor o igual a 10 unidades Hounsfield (UH) es un adenoma benigno rico en lípidos y no requiere más estudios de imagen según ESE/ENSAT 2023. Por el contrario, una atenuación superior a 10 UH, bordes irregulares, calcificaciones, necrosis o crecimiento rápido obligan a evaluación más profunda.",
                            "En masas indeterminadas (>10 UH), la tomografía trifásica evalúa el lavado de contraste: un lavado absoluto mayor o igual a 60 % o relativo mayor o igual a 40 % sugiere adenoma pobre en lípidos, aunque tiene menor precisión en tumores malignos con necrosis o feocromocitomas (que suelen realzar intensamente y lavar mal). La resonancia magnética con desplazamiento químico o la tomografía por emisión de positrones con FDG complementan casos seleccionados.",
                        ],
                    },
                    {
                        "titulo": "Feocromocitoma y bloqueo alfa obligatorio",
                        "rotulos": [
                            "Alfa primero",
                            "Volumen y sal",
                            "Betabloqueo",
                            "Vena central",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-suprarrenal-calcio",
                            "Eje hormonal suprarrenal y regulación fisiológica que fundamentan el bloqueo adrenérgico escalonado y el tamizaje de exceso hormonal.",
                        ),
                        "puntos": [
                            "El feocromocitoma produce cantidades excesivas de catecolaminas y hasta 30–40 % albergan mutaciones germinales (RET, VHL, NF1, SDHx), por lo que todo paciente diagnosticado debe recibir asesoría genética. La preparación farmacológica preoperatoria es estrictamente obligatoria durante 7 a 14 días mediante bloqueo alfa adrenérgico (fenoxibenzamina no selectiva o doxazosina selectiva alfa-1) para controlar la vasoconstricción y prevenir crisis hipertensivas graves en la inducción anestésica.",
                            "Las metas incluyen presión arterial menor de 130/80 mmHg sentado y superior a 90 mmHg sistólica de pie, frecuencia cardiaca adecuada y ausencia de hipotensión ortostática grave. Simultáneamente se administra dieta alta en sodio (3–5 g/día) y abundantes líquidos desde el día 2–3 de bloqueo para revertir la contracción crónica del volumen plasmático inducida por catecolaminas y evitar colapso posoperatorio.",
                            "El betabloqueador (propranolol, metoprolol o atenolol) se agrega únicamente DESPUÉS de lograr un bloqueo alfa efectivo y solo si persiste taquicardia reflejo o arritmia supraventricular. Administrar un betabloqueador antes del bloqueo alfa provoca estimulación alfa adrenérgica sin oposición, causando vasoconstricción arterial masiva, edema agudo pulmonar cardiogénico, infarto de miocardio o crisis hipertensiva mortal en quirófano.",
                            "Durante la adrenalectomía, la manipulación suave del tumor evitando compresión directa es decisiva, con meta técnica de ligar la vena suprarrenal central de forma temprana para interrumpir el paso brusco de catecolaminas a la circulación. Al retirar la glándula puede sobrevenir hipotensión súbita refractaria por vasodilatación abrupta e hipoglucemia reactiva por cese de la inhibición insulínica, exigiendo líquidos intravenosos, vasopresores y monitoreo glucémico estrecho.",
                        ],
                        "ejercicio": {
                            "pregunta": "Feocromocitoma izquierdo con PA 172/104 y FC 112 lpm. Proponen iniciar propranolol solo hoy. ¿Por qué lo detienes?",
                            "respuesta": "El betabloqueo aislado deja alfa sin oposición, causando vasoconstricción extrema, crisis hipertensiva y edema pulmonar. Bloquea alfa primero 7–14 días con sal y líquidos.",
                        },
                    },
                    {
                        "titulo": "Transperitoneal frente a retroperitoneoscópica",
                        "rotulos": [
                            "Transperitoneal",
                            "Retroperitoneoscópica",
                            "Anatomía venosa",
                            "Conversión",
                        ],
                        "puntos": [
                            "La adrenalectomía mínimamente invasiva es el estándar de oro para adenomas funcionantes (aldosteronoma, síndrome de Cushing), incidentalomas sospechosos pequeños sin invasión y feocromocitomas generalmente menores de 6 cm en manos experimentadas. Las dos vías principales son la laparoscopía transperitoneal lateral y la retroperitoneoscopía posterior, ambas con bajo dolor, estancia corta y recuperación funcional acelerada.",
                            "El abordaje transperitoneal lateral ofrece un espacio de trabajo amplio, puntos anatómicos familiares para el cirujano general, mejor acceso a masas grandes (5–8 cm) o tumores con cirugía previa posterior y facilidad para explorar órganos adyacentes. En el lado derecho requiere movilizar el lóbulo hepático derecho y el duodeno; en el izquierdo implica seccionar el ligamento esplenorrenal y rotar medialmente el complejo esplenopancreático.",
                            "La retroperitoneoscopía posterior evita entrar en la cavidad peritoneal, por lo que resulta ideal en pacientes con múltiples laparotomías previas, obesidad central seleccionada o adrenalectomía bilateral (no exige reposicionar al paciente). Su desventaja principal es un espacio de trabajo más reducido que limita la manipulación segura de tumores mayores de 6 cm o con sospecha de invasión vascular.",
                            "La seguridad técnica exige reconocer el drenaje venoso asimétrico: la vena suprarrenal derecha es muy corta y desemboca directamente en la cara posterolateral de la vena cava inferior (alto riesgo de desgarro y hemorragia masiva), mientras que la vena suprarrenal izquierda es más larga y drena en la vena renal izquierda tras unirse a la vena frénica inferior. Ante adherencias malignas o invasión venosa se convierte a vía abierta sin dudar.",
                        ],
                    },
                    {
                        "titulo": "Carcinoma adrenocortical: cirugía abierta",
                        "rotulos": [
                            "Sospecha clínica",
                            "No biopsiar",
                            "Bloque R0",
                            "Mitotano",
                        ],
                        "puntos": [
                            "El carcinoma adrenocortical es una neoplasia agresiva rara cuya incidencia aumenta exponencialmente en masas suprarrenales mayores de 4 a 6 cm, especialmente si exhiben >20 UH sin contraste, lavado deficiente, necrosis central, invasión local o producción hormonal mixta (cortisol y andrógenos, virilización rápida o ginecomastia). Los estadios ENSAT clasifican la enfermedad según tamaño, invasión de órganos vecinos, trombo en cava y metástasis.",
                            "La biopsia percutánea de una masa suprarrenal sospechosa de carcinoma adrenocortical primario está estrictamente contraindicada: posee baja sensibilidad diagnóstica para distinguir adenoma de carcinoma y produce riesgo inaceptable de siembra tumoral en el trayecto de la aguja, ruptura capsular y empeoramiento del pronóstico. La única indicación aceptada de biopsia suprarrenal es confirmar una metástasis extraadrenal que cambie conducta sistémica, siempre habiendo descartado feocromocitoma previamente.",
                            "El único tratamiento potencialmente curativo es la resección quirúrgica abierta en bloque R0 sin violar la cápsula tumoral ni fragmentar la pieza. En tumores invasores puede requerirse nefrectomía ipsilateral, resección parcial de diafragma, bazo, cola pancreática o trombectomía de la vena cava inferior con circulación extracorpórea en centros especializados; debe añadirse linfadenectomía locorregional en tumores de alto riesgo y evitar la cirugía laparoscópica si hay sospecha de invasión.",
                            "En el posoperatorio, dado que la hipersecreción tumoral de cortisol suprime el eje hipotálamo-hipófisis-suprarrenal contralateral, es obligatorio administrar hidrocortisona de reemplazo por estrés para prevenir insuficiencia suprarrenal aguda. Según el índice mitótico Ki-67 (>10 %), estadio ENSAT III–IV o resección R1, el equipo multidisciplinario indica mitotano adyuvante (terapia adrenolítica que exige reemplazo glucocorticoideo suprafisiológico) y valora radioterapia del lecho con seguimiento tomográfico trimestral.",
                        ],
                    },
                    {
                        "titulo": "Síndromes MEN 1 y MEN 2A/2B",
                        "rotulos": [
                            "MEN 1",
                            "MEN 2A/2B",
                            "Feocromocitoma",
                            "Profiláctica RET",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Integración de los ejes hipófisis-paratiroides-suprarrenal esencial para priorizar decisiones quirúrgicas en los síndromes MEN 1 y MEN 2.",
                        ),
                        "puntos": [
                            "El síndrome MEN 1 (herencia autosómica dominante por mutación en MEN1/menina) agrupa tumores de paratiroides (hiperparatiroidismo primario en >90 %, multiglandular asimétrico), páncreas neuroendocrino (gastrinoma con síndrome de Zollinger-Ellison, insulinoma, tumores no funcionantes) e hipófisis anterior (prolactinoma). El hiperparatiroidismo se trata mediante paratiroidectomía subtotal (3.5 glándulas) o total con autotrasplante más timectomía cervical por riesgo de carcinoide tímico.",
                            "Los síndromes MEN 2A y 2B resultan de mutaciones activadoras en el protooncogén RET. MEN 2A combina carcinoma medular de tiroides (penetrancia cercana al 100 %), feocromocitoma (50 %, con frecuencia bilateral) e hiperparatiroidismo primario (20–30 %). MEN 2B añade carcinoma medular muy agresivo de inicio infantil, feocromocitoma, neuromas mucosos en labios y lengua, ganglioneuromatosis intestinal y hábito marfanoide, sin hiperparatiroidismo.",
                            "Una regla de oro innegociable en MEN 2 es el orden operatorio: cuando coexisten feocromocitoma y carcinoma medular de tiroides (o hiperparatiroidismo), SIEMPRE se opera el feocromocitoma PRIMERO tras bloqueo alfa completo. En enfermedad bilateral se privilegia la adrenalectomía con preservación cortical en centros expertos para reducir el riesgo de insuficiencia suprarrenal dependiente de esteroides de por vida.",
                            "En portadores asintomáticos de mutaciones germinales RET identificados por tamizaje familiar, las guías ATA estratifican la edad de la tiroidectomía profiláctica según el riesgo mutacional específico (por ejemplo, codón M918T en MEN 2B exige cirugía durante el primer año de vida; codón C634 en MEN 2A suele operarse alrededor de los 5 años o antes si la calcitonina se eleva).",
                        ],
                        "ejercicio": {
                            "pregunta": "Mujer con MEN 2A presenta carcinoma medular bilateral y feocromocitoma derecho de 3.4 cm. ¿Qué secuencia quirúrgica ejecutas?",
                            "respuesta": "Primero bloqueo alfa 7–14 días con hidratación y adrenalectomía derecha; después, estable, tiroidectomía total con vaciamiento central nivel VI.",
                        },
                    },
                    {
                        "titulo": "Tumores neuroendocrinos y crisis carcinoide",
                        "rotulos": [
                            "Grado Ki-67",
                            "Sitio primario",
                            "Carcinoide",
                            "Octreótida IV",
                        ],
                        "puntos": [
                            "Los tumores neuroendocrinos (TNE) gastroenteropancreáticos se clasifican según la OMS en grados G1 (Ki-67 <3 %), G2 (3–20 %) y G3 (>20 %) diferenciados, frente al carcinoma neuroendocrino pobremente diferenciado de alto grado. La estadificación combina tomografía multifásica arterial/portal, cromogranina A (selectiva) y tomografía por emisión de positrones con DOTATATE marcado con galio-68 para detectar lesiones ocultas.",
                            "En los tumores neuroendocrinos de intestino delgado (íleon terminal, con frecuencia multifocales y acompañados de reacción desmoplásica mesentérica que puede causar isquemia u obstrucción), el tratamiento curativo exige resección segmentaria con linfadenectomía mesentérica amplia y palpación manual completa del intestino delgado. En el apéndice, tumores <=1 cm sin factores adversos bastan con apendicectomía, mientras que los >=2 cm requieren hemicolectomía derecha oncológica con vaciamiento ganglionar regional completo.",
                            "El síndrome carcinoide ocurre habitualmente cuando un tumor de intestino medio metastatiza al hígado y libera serotonina, histamina y bradicinina directamente a la circulación sistémica eludiendo el metabolismo hepático de primer paso. Cursa con rubor facial episódico, diarrea secretora, broncoespasmo y cardiopatía carcinoide con afectación valvular tricuspídea y pulmonar (evaluar con ecocardiograma preoperatorio).",
                            "La crisis carcinoide es una emergencia intraoperatoria provocada por estrés anestésico o manipulación tumoral que desencadena hipotensión refractaria, broncoespasmo severo, taquiarritmias o hipertensión extrema. Se previene administrando octreótida intravenosa en infusión profiláctica antes de la inducción (50–100 mcg/h) y se trata con bolos de octreótida IV (100–500 mcg) más líquidos y vasopresores, evitando catecolaminas puras que pueden empeorar la descarga humoral.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Síndromes quirúrgicos endocrinos y reglas de decisión preoperatoria",
                    "columnas": ["Entidad", "Estudio diagnóstico clave", "Regla quirúrgica crítica"],
                    "filas": [
                        ["Incidentaloma <=10 UH (<4 cm)", "TC simple + supresión 1 mg dexametasona", "Benigno rico en lípidos; operar solo si es funcionante"],
                        ["Feocromocitoma", "Metanefrinas fraccionadas plasma/orina", "Bloqueo alfa 7–14 d + sal/líquidos ANTES de betabloqueo"],
                        ["Carcinoma adrenocortical", "TC trifásica/FDG-PET; sospecha >4–6 cm", "PROHIBIDO biopsiar; cirugía abierta en bloque R0 sin ruptura"],
                        ["MEN 2A / 2B", "Mutación RET, calcitonina y metanefrinas", "Operar SIEMPRE el feocromocitoma antes que la tiroides"],
                        ["TNE con síndrome carcinoide", "DOTATATE-Ga68, ecocardiograma, 5-HIAA", "Profilaxis y rescate de crisis con octreótida IV"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar betabloqueador en un feocromocitoma antes de instaurar bloqueo alfa adrenérgico y expansión de volumen plasmático.",
                    "Realizar biopsia percutánea en una masa suprarrenal de 7 cm sospechosa de carcinoma adrenocortical primario.",
                    "Operar el carcinoma medular de tiroides en un síndrome MEN 2 antes de resecar el feocromocitoma coexistente.",
                    "Intentar resección laparoscópica en un carcinoma adrenocortical con sospecha de invasión capsular o trombo en vena cava.",
                    "Entrar a quirófano con un tumor neuroendocrino metastásico con síndrome carcinoide sin octreótida intravenosa ni ecocardiograma previo.",
                ],
                "perlas": [
                    "Un incidentaloma suprarrenal homogéneo <4 cm y <=10 UH en TC simple se considera adenoma benigno; aun así descarta hipersecreción hormonal.",
                    "La prueba de supresión nocturna con 1 mg de dexametasona (>1.8 mcg/dL) detecta secreción autónoma leve de cortisol en incidentalomas.",
                    "La vena suprarrenal derecha es corta y drena directamente en la vena cava inferior; la izquierda drena en la vena renal izquierda.",
                    "En cirugía de cortisol o carcinoma adrenocortical administra hidrocortisona perioperatoria para evitar insuficiencia suprarrenal aguda por supresión contralateral.",
                    "En tumores neuroendocrinos de apéndice >=2 cm está indicada hemicolectomía derecha oncológica; si son <=1 cm sin alto riesgo basta apendicectomía.",
                    "Ante crisis carcinoide intraoperatoria usa bolos e infusión de octreótida IV y evita catecolaminas adrenérgicas excesivas como primera línea.",
                ],
            },
            "guion": {
                "entrada": "En este segundo tema de Cirugía General R3 abordamos la cirugía suprarrenal y los tumores neuroendocrinos, una disciplina donde la fisiología manda sobre el bisturí y cada paso de preparación preoperatoria puede evitar una catástrofe intraoperatoria.",
                "puentes": [
                    "Empecemos por el incidentaloma suprarrenal mayor de un centímetro: cómo estudiar la función hormonal y leer la atenuación en unidades Hounsfield.",
                    "Pasemos al feocromocitoma y a la regla estricta de iniciar bloqueo alfa con expansión de volumen antes de considerar un betabloqueador.",
                    "Comparemos ahora la adrenalectomía laparoscópica transperitoneal frente a la retroperitoneoscópica posterior y la anatomía de ambas venas suprarrenales.",
                    "Entremos al carcinoma adrenocortical para recordar por qué la biopsia está prohibida y cuándo la cirugía abierta en bloque resulta obligatoria.",
                    "Revisemos los síndromes de neoplasia endocrina múltiple uno y dos, subrayando que en el tipo dos siempre se opera primero el feocromocitoma.",
                    "Cerraremos con los tumores neuroendocrinos gastrointestinales, el síndrome carcinoide y el uso de octreótida intravenosa en la crisis carcinoide.",
                ],
                "cierre": "Cuando tengas una masa suprarrenal o un tumor neuroendocrino en la consulta, recuerda tres reflejos de oro: estudia hormonas antes de opinar, nunca biopsies un carcinoma adrenocortical y bloquea con alfa o protege con octreótida antes de entrar a quirófano.",
            },
            "tarjetas": [
                card("¿Qué estudio bioquímico inicial recomienda ESE/ENSAT 2023 para descartar secreción autónoma leve de cortisol en un incidentaloma suprarrenal?", "La prueba de supresión nocturna con 1 mg de dexametasona; un cortisol sérico matutino >1.8 mcg/dL sugiere hipercortisolismo leve."),
                card("¿Qué hallazgo en la tomografía abdominal sin contraste caracteriza a un adenoma suprarrenal benigno rico en lípidos?", "Una lesión homogénea menor de 4 cm con atenuación menor o igual a 10 unidades Hounsfield (UH)."),
                card("¿Cuál es la secuencia farmacológica obligatoria antes de operar un feocromocitoma para prevenir vasoconstricción sin oposición?", "Primero bloqueo alfa adrenérgico (7–14 días) con dieta rica en sodio e hidratación; el betabloqueador se añade solo después si persiste taquicardia."),
                card("¿Qué complicación hemodinámica y metabólica inmediata ocurre con frecuencia tras ligar la vena suprarrenal central en un feocromocitoma?", "Hipotensión refractaria por caída abrupta de catecolaminas (vasodilatación súbita) e hipoglucemia reactiva por cese de supresión insulínica."),
                card("¿Cuál es la principal diferencia anatómica entre la vena suprarrenal derecha y la izquierda durante una adrenalectomía?", "La derecha es corta y drena directo en la vena cava inferior (alto riesgo de desgarro); la izquierda es más larga y drena en la vena renal izquierda."),
                card("¿Cuándo se prefiere el abordaje retroperitoneoscópico posterior sobre el laparoscópico transperitoneal lateral?", "En múltiples cirugías abdominales previas o adrenalectomía bilateral (evita reposicionar), siempre que el tumor sea menor de ~6 cm sin invasión local."),
                card("¿Cuál es la única indicación aceptada de biopsia percutánea en una masa suprarrenal?", "Confirmar una metástasis extraadrenal que modifique el tratamiento sistémico, SIEMPRE habiendo descartado bioquímicamente feocromocitoma; en carcinoma adrenocortical primario está prohibida."),
                card("¿Qué estándar quirúrgico aplica al carcinoma adrenocortical primario sospechoso (ej. >6 cm, >20 UH, invasión local)?", "Resección abierta en bloque R0 sin ruptura capsular (con órganos adyacentes si están infiltrados), linfadenectomía locorregional y reemplazo con hidrocortisona."),
                card("¿Qué tres componentes endocrinos definen al síndrome MEN 1 y qué gen mutado lo origina?", "Paratiroides (hiperparatiroidismo multiglandular), páncreas neuroendocrino e hipófisis anterior; causado por mutación germinal en el gen supresor MEN1."),
                card("En un paciente con síndrome MEN 2A que presenta simultáneamente carcinoma medular de tiroides y feocromocitoma, ¿qué se opera PRIMERO?", "Siempre se bloquea y reseca primero el feocromocitoma para evitar una crisis catecolaminérgica letal durante la cirugía tiroidea."),
                card("¿Cuál es la indicación quirúrgica estándar para un tumor neuroendocrino apendicular >=2 cm en comparación con uno <=1 cm sin factores de alto riesgo?", "Tumores <=1 cm sin alto riesgo bastan con apendicectomía simple; los >=2 cm requieren hemicolectomía derecha oncológica con vaciamiento ganglionar."),
                card("¿Qué fármaco debe administrarse en infusión profiláctica y bolos de rescate ante riesgo de crisis carcinoide intraoperatoria?", "Octreótida intravenosa (análoga de somatostatina), evitando catecolaminas puras como primera opción porque pueden amplificar la liberación hormonal."),
            ],
            "preguntas": [
                preg(1, "Una mujer de 54 años acude con un incidentaloma suprarrenal izquierdo de 2.6 cm hallado en tomografía simple por cólico renal. La masa es homogénea y mide 6 unidades Hounsfield (UH). Está normotensa y asintomática. Según ESE/ENSAT 2023, ¿cuál es el siguiente paso?", [
                    ("Indicar adrenalectomía laparoscópica inmediata por riesgo alto de carcinoma", False, "Una lesión <4 cm, homogénea y <=10 UH tiene riesgo mínimo de malignidad."),
                    ("Realizar biopsia guiada por tomografía para confirmar histología", False, "La biopsia de un adenoma típico es innecesaria y riesgosa."),
                    ("Realizar estudio de hipersecreción hormonal (al menos cortisol posdexametasona 1 mg) y evitar más imágenes si resulta no funcionante", True, "Aunque la imagen sugiere adenoma benigno rico en lípidos, todo incidentaloma >=1 cm exige descartar secreción hormonal oculta."),
                    ("Repetir tomografía contrastada cada 3 meses durante 5 años", False, "Las guías ESE/ENSAT 2023 eliminaron el seguimiento repetido en adenomas <=10 UH benignos no funcionantes."),
                ]),
                preg(2, "Un varón de 38 años con paroxismos de cefalea, diaforesis y taquicardia tiene metanefrinas libres plasmáticas cuatro veces arriba del límite normal y masa suprarrenal derecha de 4.2 cm. ¿Qué esquema farmacológico preoperatorio es correcto?", [
                    ("Propranolol oral durante 5 días seguido de adrenalectomía", False, "El betabloqueo sin bloqueo alfa previo causa crisis hipertensiva y edema agudo pulmonar por agonismo alfa sin oposición."),
                    ("Doxazosina o fenoxibenzamina durante 7–14 días más dieta rica en sal y líquidos; añadir betabloqueador únicamente después si persiste taquicardia", True, "El bloqueo alfa previo y la expansión de volumen son el estándar obligatorio para prevenir colapso o crisis intraoperatoria."),
                    ("Dexametasona oral y restricción estricta de sodio para evitar edema", False, "La restricción de sodio agrava la hipovolemia crónica y empeora el choque posresección."),
                    ("Octreótida intravenosa exclusiva 24 horas antes de la inducción", False, "La octreótida controla tumores neuroendocrinos carcinoides, no el exceso catecolaminérgico del feocromocitoma."),
                ]),
                preg(3, "Una mujer de 46 años con masa suprarrenal derecha heterogénea de 8.5 cm, 34 UH sin contraste, necrosis central y virilización reciente tiene metanefrinas normales. Un colega sugiere biopsia percutánea con aguja gruesa para confirmar antes de operar. ¿Qué respondes?", [
                    ("Aceptar la biopsia porque distingue con 100 % de exactitud adenoma de carcinoma", False, "La biopsia tiene alta tasa de error para carcinoma adrenocortical y puede diseminar el tumor."),
                    ("Indicar adrenalectomía retroperitoneoscópica posterior con morcelación de la pieza", False, "La morcelación y la mínima invasión en tumores invasores >6–8 cm rompen la cápsula y empeoran drásticamente la supervivencia."),
                    ("Rechazar la biopsia por riesgo de siembra tumoral y programar resección abierta en bloque R0 sin ruptura capsular con reemplazo de hidrocortisona", True, "En sospecha de carcinoma adrenocortical primario la biopsia está contraindicada y el abordaje abierto en bloque ofrece la única oportunidad curativa."),
                    ("Administrar radioterapia externa exclusiva sin cirugía", False, "La resección quirúrgica completa es el pilar curativo del carcinoma adrenocortical localizado."),
                ]),
                preg(4, "Un paciente de 31 años con mutación RET positiva (MEN 2A) es diagnosticado en un mismo estudio con carcinoma medular tiroideo bilateral y feocromocitoma suprarrenal izquierdo. ¿Cuál es la conducta quirúrgica correcta?", [
                    ("Resecar primero la tiroides con vaciamiento central porque el carcinoma medular es más agresivo", False, "Operar la tiroides sobre un feocromocitoma no bloqueado desencadena crisis hipertensiva mortal en quirófano."),
                    ("Realizar biopsia tiroidea y adrenal simultáneas bajo sedación profunda", False, "El feocromocitoma no requiere biopsia y manipularlo sin bloqueo es peligroso."),
                    ("Administrar quimioterapia con cisplatino para encoger ambos tumores", False, "Ambos tumores requieren manejo quirúrgico escalonado, no quimioterapia neoadyuvante."),
                    ("Preparar con bloqueo alfa adrenérgico, resecar PRIMERO el feocromocitoma y en un segundo tiempo efectuar tiroidectomía total con vaciamiento central", True, "Es regla absoluta en MEN 2 priorizar la seguridad hemodinámica resolviendo primero el feocromocitoma."),
                ]),
                preg(5, "Durante una adrenalectomía laparoscópica derecha se produce hemorragia venosa profusa detrás de la glándula justo antes de completar la disección medial. ¿Qué estructura anatómica explica con mayor probabilidad este sangrado?", [
                    ("La vena suprarrenal derecha corta en su entrada directa a la vena cava inferior", True, "A diferencia del lado izquierdo, la vena suprarrenal derecha es muy corta y se inserta directamente en la cava inferior, favoreciendo desgarros graves."),
                    ("La vena mesentérica inferior junto al ligamento de Treitz", False, "Esa vena se encuentra en el compartimento inframesocólico izquierdo, lejos de la suprarrenal derecha."),
                    ("La vena esplénica posterior a la cola del páncreas", False, "Es una relación anatómica de la glándula suprarrenal izquierda."),
                    ("La vena ácigos en el mediastino posterior superior", False, "Se ubica craneal al diafragma y no es el drenaje habitual de la suprarrenal derecha."),
                ]),
                preg(6, "Un paciente de 49 años con antecedente de dos laparotomías medianas amplias por trauma intestinal requiere adrenalectomía bilateral por enfermedad de Cushing refractaria con glándulas de 3 cm cada una. ¿Qué vía minimiza adherencias y evita reposicionar al paciente?", [
                    ("Laparotomía subcostal bilateral tipo Chevron", False, "Tiene mucho mayor dolor, íleo y morbilidad parietal que el abordaje mínimamente invasivo."),
                    ("Adrenalectomía retroperitoneoscópica posterior bilateral", True, "Al acceder directamente por el retroperitoneo en decúbito prono se evitan las adherencias intraperitoneales y no requiere recolocar al paciente."),
                    ("Toracotomía posterolateral izquierda con frenotomía", False, "No permite acceso bilateral ni es la vía de elección en hiperplasia pequeña."),
                    ("Laparoscopía transperitoneal anterior por trocar umbilical único", False, "Las adherencias extensas dificultan la exposición y obligan a reposicionar para el lado contralateral."),
                ]),
                preg(7, "Durante la resección de metástasis hepáticas de un tumor neuroendocrino ileal en un paciente con rubor facial y diarrea crónica, la presión arterial cae súbitamente a 60/35 mmHg acompañada de sibilancias graves. ¿Cuál es el tratamiento de primera línea?", [
                    ("Bolo de octreótida intravenosa (100–500 mcg) más reposición de líquidos e infusión continua de octreótida", True, "Se trata de una crisis carcinoide; la octreótida bloquea la liberación masiva de serotonina y mediadores vasoactivos."),
                    ("Infusión de adrenalina en dosis altas de forma aislada", False, "Las catecolaminas puras pueden potenciar la descarga humoral del tumor y agravar la crisis."),
                    ("Bolo de labetalol intravenoso para relajar los bronquios", False, "Los betabloqueadores no selectivos empeoran el broncoespasmo y la hipotensión."),
                    ("Suspender la cirugía permanentemente y dar de alta con loperamida", False, "Exige manejo anestésico y farmacológico inmediato de la emergencia antes de cualquier decisión ulterior."),
                ]),
                preg(8, "Tras una apendicectomía por apendicitis aguda en una mujer de 26 años, patología reporta un tumor neuroendocrino bien diferenciado G1 de 2.4 cm localizado en la base apendicular con invasión mesoapendicular. ¿Qué intervención posterior corresponde?", [
                    ("Vigilancia clínica exclusiva sin más estudios", False, "Tumores >=2 cm o con compromiso de base/mesoapéndice conllevan riesgo significativo de metástasis ganglionares."),
                    ("Quimioterapia adyuvante con temozolomida por 12 meses", False, "El tratamiento primario de un TNE apendicular >=2 cm localizado es quirúrgico, no quimioterapia."),
                    ("Hemicolectomía derecha oncológica con linfadenectomía regional", True, "Los tumores neuroendocrinos apendiculares >=2 cm o en base/mesoapéndice requieren resección colónica oncológica para erradicar ganglios locorregionales."),
                    ("Resección gástrica en cuña por asociación obligada con gastrinoma", False, "Los TNE apendiculares no se asocian de rutina con gastrinoma gástrico."),
                ]),
            ],
            "caso": {
                "titulo": "Incidentaloma complejo y sospecha de MEN 2A en consulta R3",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 41 años con hipertensión arterial difícil de controlar y nódulo tiroideo sospechoso. En una TC abdominal simple detectan una masa suprarrenal izquierda de 4.5 cm y 26 UH. ¿Cuál es el estudio prioritario antes de cualquier procedimiento invasivo?",
                        "opciones": [
                            {"t": "Biopsia percutánea suprarrenal guiada por TC y punción tiroidea inmediata", "ok": False, "ir": "n1", "fb": "Alto riesgo: biopsiar un feocromocitoma no diagnosticado puede desencadenar hemorragia masiva y crisis catecolaminérgica letal."},
                            {"t": "Solicitar metanefrinas fraccionadas libres, prueba de dexametasona 1 mg, aldosterona/renina y calcitonina sérica", "ok": True, "ir": "n2", "fb": "Abordaje impecable: antes de intervenir evalúas función suprarrenal completa y sospecha clínica de síndrome MEN 2A."},
                            {"t": "Iniciar propranolol oral y programar adrenalectomía la próxima semana", "ok": False, "ir": "n1", "fb": "Peligroso iniciar betabloqueo sin confirmar ni bloquear primero un posible feocromocitoma."},
                        ],
                    },
                    "n2": {
                        "texto": "Las metanefrinas libres plasmáticas resultan 6 veces elevadas y la calcitonina es de 280 pg/mL. La punción tiroidea confirma carcinoma medular y la prueba genética está en proceso. ¿Cómo planificas el tratamiento?",
                        "opciones": [
                            {"t": "Tiroidectomía total primero para controlar el carcinoma medular antes de que metastatice", "ok": False, "ir": "n2", "fb": "Regla violada: operar la tiroides con un feocromocitoma activo expone a crisis hipertensiva y paro en quirófano."},
                            {"t": "Bloqueo alfa adrenérgico por 7–14 días con dieta alta en sodio y líquidos; luego adrenalectomía laparoscópica izquierda y, ya recuperada, tiroidectomía total con nivel VI", "ok": True, "ir": "n3", "fb": "Secuencia exacta según guías: preparas y resuelves el feocromocitoma primero antes de abordar el cuello."},
                            {"t": "Adrenalectomía y tiroidectomía simultáneas sin bloqueo farmacológico para ahorrar anestesia", "ok": False, "ir": "n2", "fb": "Operar sin bloqueo alfa previo es inaceptablemente peligroso."},
                        ],
                    },
                    "n3": {
                        "texto": "Durante la adrenalectomía laparoscópica izquierda, al ligar la vena suprarrenal en su unión con la vena renal izquierda, la presión arterial cae súbitamente de 135/80 a 74/42 mmHg pese a mínima pérdida sanguínea. ¿Qué causa probable manejas primero?",
                        "opciones": [
                            {"t": "Reanimación con cristaloides balanceados, norepinefrina titulada y vigilancia estrecha de glucemia capilar por caída brusca de catecolaminas", "ok": True, "ir": "fin", "fb": "Exacto: el colapso vasodilatador posligadura venosa e hipoglucemia reactiva son esperables y se tratan con volumen y vasopresores."},
                            {"t": "Administrar un bolo rápido de nitroprusiato y betabloqueador", "ok": False, "ir": "n3", "fb": "Agravaría el choque distributivo abrupto tras desconectar el tumor."},
                            {"t": "Sospechar perforación gástrica y realizar gastrectomía parcial", "ok": False, "ir": "n3", "fb": "Sin hallazgo traumático ni sangrado, la causa inmediata más frecuente es la caída aguda de catecolaminas circulantes."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con excelencia. Aplicaste la evaluación bioquímica obligatoria, el orden quirúrgico en MEN 2 y el manejo hemodinámico posligadura del feocromocitoma.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESE / ENSAT — Clinical Practice Guidelines on the Management of Adrenal Incidentalomas", "anio": 2023, "url": "https://doi.org/10.1093/ejendo/lvad066"},
                {"nombre": "ESE / ENSAT — Management of Adrenocortical Carcinoma in Adults", "anio": 2018, "url": "https://doi.org/10.1530/EJE-18-0608"},
                {"nombre": "Endocrine Society — Pheochromocytoma and Paraganglioma Clinical Practice Guideline", "anio": 2014, "url": "https://doi.org/10.1210/jc.2014-1498"},
                {"nombre": "AAES — Guidelines for Adrenalectomy", "anio": 2022, "url": "https://doi.org/10.1001/jamasurg.2022.3330"},
                {"nombre": "NCCN — Neuroendocrine and Adrenal Tumors", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b5-mama-avanzado-oncoplastia",
            "numero": 3,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Cáncer de mama avanzado y oncoplastia básica",
            "subtitulo": "Estadio III y cáncer inflamatorio, respuesta patológica completa y adyuvancia adaptada, manejo axilar posneoadyuvancia, oncoplastia nivel I y II y prevención del linfedema",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo de neoadyuvancia según subtipo, disección axilar dirigida con ganglio marcado, patrones de oncoplastia nivel I y II y preservación del nervio torácico largo",
            "preguntaInicial": "Una mujer de 46 años presenta carcinoma ductal infiltrante triple negativo de 4.8 cm con adenopatía axilar ipsilateral confirmada por biopsia y marcada con clip (cT2N1): ¿por qué inicias terapia neoadyuvante, cómo manejas la axila si logra conversión clínica a ycN0, qué opciones de oncoplastia básica aplican y cómo previenes secuelas como linfedema y escápula alada?",
            "resumen": {
                "intro": "El tratamiento contemporáneo del cáncer de mama localmente avanzado ha abandonado la secuencia rígida de operar primero para todos los casos. Hoy la cirugía dialoga estrechamente con la biología tumoral, la quimioterapia neoadyuvante y la reconstrucción inmediata. El cirujano R3 debe saber cuándo indicar neoadyuvancia, cómo desescalar la axila con seguridad, aplicar patrones oncoplásticos nivel I y II y proteger al paciente de secuelas funcionales evitables.",
                "secciones": [
                    {
                        "titulo": "Estadio III, inflamatorio y neoadyuvancia",
                        "rotulos": [
                            "Estadio III",
                            "Inflamatorio",
                            "Neoadyuvancia",
                            "Pos-RPC",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b5-svg-mama-oncoplastia",
                            "Integración del tratamiento multimodal en cáncer de mama localmente avanzado, manejo axilar posneoadyuvancia y oncoplastia básica.",
                        ),
                        "puntos": [
                            "El cáncer de mama localmente avanzado agrupa tumores en estadio III (T3–T4 o enfermedad ganglionar N2–N3 sin metástasis a distancia). Antes de iniciar tratamiento se exige estadificación sistémica (tomografía de tórax, abdomen y pelvis más gammagrama óseo o tomografía por emisión de positrones según riesgo), biopsia con aguja gruesa para receptores hormonales, HER2 y Ki-67, y colocación obligatoria de clips metálicos tanto en el lecho tumoral como en el ganglio axilar biopsiado.",
                            "El carcinoma inflamatorio de mama (T4d) representa una urgencia oncológica diagnóstica definida clínicamente por eritema y edema difuso («piel de naranja») que compromete al menos un tercio de la mama con inicio rápido menor a 6 meses. Su manejo exige siempre terapia trimodal: quimioterapia neoadyuvante obligatoria, mastectomía radical modificada (conservación mamaria y ganglio centinela contraindicados) y radioterapia locorregional posoperatoria; jamás se opera de entrada.",
                            "La quimioterapia neoadyuvante persigue cuatro objetivos mayores: volver resecable un tumor inoperable, permitir bajada de estadio mamario para cirugía conservadora, lograr bajada de estadio axilar evitando linfadenectomías innecesarias y obtener información pronóstica in vivo mediante la respuesta patológica completa (ausencia de tumor invasor en mama y ganglios, ypT0/is ypN0). Los subtipos HER2 positivo y triple negativo alcanzan tasas altas de respuesta completa que correlacionan directamente con mejor supervivencia.",
                            "La persistencia de enfermedad residual invasora tras neoadyuvancia modifica radicalmente la adyuvancia posoperatoria y mejora la supervivencia global. En pacientes HER2 positivas sin respuesta completa se cambia a trastuzumab emtansina (T-DM1) adyuvante por 14 ciclos (estudio KATHERINE), mientras que en triple negativas residuales se añade capecitabina adyuvante (estudio CREATE-X) o pembrolizumab cuando se empleó inmunoterapia desde la fase neoadyuvante (KEYNOTE-522). En tumores luminales de alto riesgo se optimiza hormonoterapia y abemaciclib o ribociclib según estadio clínico.",
                        ],
                    },
                    {
                        "titulo": "Indicaciones de neoadyuvancia y márgenes",
                        "rotulos": [
                            "Selección",
                            "Márgenes",
                            "Localizar clip",
                            "Mastectomía",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Terapias blanco dirigidas a subtipos moleculares (HER2, inmunoterapia en triple negativo) que fundamentan el cambio de adyuvancia según respuesta patológica.",
                        ),
                        "puntos": [
                            "Además del estadio III y el carcinoma inflamatorio, la neoadyuvancia es estándar en tumores triple negativos o HER2 positivos mayores de 2 cm o con ganglios positivos (cT2 o cN+) aunque sean inicialmente operables, porque la respuesta guía el escalamiento adyuvante. En tumores luminales altamente sensibles a receptores hormonales con baja proliferación, la neoadyuvancia endocrina en posmenopáusicas seleccionadas permite reducir tamaño tumoral con menor toxicidad.",
                            "Para planificar cirugía conservadora tras quimioterapia neoadyuvante es esencial correlacionar la respuesta mediante resonancia magnética pre y postratamiento, ya que algunos tumores reducen de manera concéntrica mientras otros dejan focos dispersos («patrón en queso suizo»). El principio moderno de márgenes en carcinoma invasor se mantiene como «tinta no toca tumor», pero exige confirmación radiológica e histológica rigurosa de que se extirpó la zona marcada previamente con el clip.",
                            "Antes de resecar la pieza mamaria se marca el lecho del clip preoperatoriamente con arpón, semilla magnética o radiactiva; la radiografía intraoperatoria del espécimen verifica su inclusión y la presencia de microcalcificaciones sospechosas residuales. Las microcalcificaciones malignas residuales extensas deben resecarse en su totalidad porque pueden albergar carcinoma ductal in situ persistente aunque el componente invasor haya remitido.",
                            "La mastectomía sigue siendo obligatoria tras neoadyuvancia en el carcinoma inflamatorio (T4d), enfermedad multicéntrica no abarcarble en un cuadrante estético, microcalcificaciones malignas difusas, márgenes persistentemente positivos tras reexcisión o imposibilidad de recibir radioterapia posoperatoria. En pacientes seleccionadas sin compromiso dérmico ni del complejo areola-pezón puede valorarse mastectomía ahorradora de piel o pezón con reconstrucción inmediata.",
                        ],
                    },
                    {
                        "titulo": "Axila posneoadyuvancia: dirigida vs. I–II",
                        "rotulos": [
                            "cN1 a ycN0",
                            "Dual y clip",
                            ">=3 ganglios",
                            "Niveles I–II",
                        ],
                        "puntos": [
                            "En pacientes que debutan con metástasis axilar confirmada (cN1) y tras quimioterapia neoadyuvante normalizan clínica y ecográficamente los ganglios (ycN0), la disección axilar completa rutinaria dejó de ser obligatoria. El reto histórico del ganglio centinela simple tras neoadyuvancia radicaba en una tasa de falsos negativos elevada (>12–14 %) por fibrosis o alteración del flujo linfático tumoral.",
                            "Los ensayos ACOSOG Z1071 y SENTINA demostraron que dicha tasa de falsos negativos desciende por debajo del 10 % al cumplir tres condiciones técnicas: emplear técnica de doble trazador (colorante azul más radiocoloide o fluorescencia con verde de indocianina), identificar y retirar al menos 3 ganglios centinela, y verificar por inmunohistoquímica cualquier foco sospechoso para no pasar por alto micrometástasis.",
                            "La disección axilar dirigida (TAD) perfeccionó aún más este enfoque combinando el ganglio centinela con trazador dual más el retiro específico del ganglio previamente biopsiado y marcado con clip (localizado con semilla, carbón o arpón preoperatorio), reduciendo los falsos negativos hasta ~2–4 %. En pacientes cN0 iniciales que continúan ycN0 tras neoadyuvancia basta el ganglio centinela estándar.",
                            "Cuando existe enfermedad axilar residual macroscópica o incluso micrometastásica en el ganglio centinela/marcado posneoadyuvancia (ypN+), o en pacientes que permanecen clínicamente positivas (ycN+) o con carcinoma inflamatorio (T4d), corresponde la linfadenectomía axilar de niveles I y II (extendiéndose a nivel III solo si hay ganglios macroscópicos mediales al pectoral menor) seguida de radioterapia ganglionar regional.",
                        ],
                        "ejercicio": {
                            "pregunta": "Paciente cT2N1 HER2+ (clip axilar) convierte a ycN0. Recuperas 1 ganglio centinela negativo sin hallar el marcado. ¿Qué haces?",
                            "respuesta": "Completar linfadenectomía axilar niveles I–II: un solo centinela sin el ganglio marcado supera el umbral aceptable de falsos negativos (>10 %).",
                        },
                    },
                    {
                        "titulo": "Oncoplastia básica: niveles I y II",
                        "rotulos": [
                            "Principios",
                            "Nivel I",
                            "Nivel II",
                            "Clips para RT",
                        ],
                        "puntos": [
                            "La cirugía oncoplástica fusiona los principios de resección oncológica amplia (márgenes libres sin comprometer control local) con técnicas de cirugía plástica que evitan deformidades graves posradioterapia como retracciones, asimetrías o hundimientos. Permite resecar tumores más grandes con mayor seguridad de margen que la tumorectomía convencional, manteniendo tasas idénticas de supervivencia global frente a la mastectomía.",
                            "La oncoplastia de nivel I se aplica cuando el volumen resecado es inferior al 20 % del volumen mamario total y no exige escisión amplia de piel ni reposicionamiento complejo de areola. Consiste en incisiones estéticas (periareolar, inframamaria o sobre líneas de Langer), despegamiento glandular dermocutáneo selectivo, avance y aproximación en dos planos de pilares glandulares para cerrar por completo el espacio muerto y evitar seroma retráctil.",
                            "La oncoplastia de nivel II abarca resecciones del 20 al 50 % del volumen mamario con remodelación significativa y desplazamiento del complejo areola-pezón. Incluye técnicas accesibles para el cirujano R3 entrenado como la mamoplastia terapéutica (patrón de Wise en T invertida o patrón vertical en mamas medianas/grandes), técnica de raqueta, round block (donut) periareolar para tumores superiores o batwing, frecuentemente acompañadas de simetrización contralateral inmediata o diferida.",
                            "En toda cirugía oncoplástica es imprescindible colocar 4 a 6 clips metálicos de titanio delimitando las paredes del lecho tumoral antes de rotar los colgajos glandulares. Como los tejidos se reubican, estos clips orientan con exactitud al radiooncólogo para administrar el refuerzo de dosis (boost) en el sitio original de la neoplasia sin irradiar erróneamente tejido sano reacomodado.",
                        ],
                    },
                    {
                        "titulo": "Complicaciones y nervios axilares",
                        "rotulos": [
                            "Seroma",
                            "Necrosis",
                            "Torácico largo",
                            "Toracodorsal",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-inmunoterapia-iraes-crs",
                            "Vigilancia multidisciplinaria de toxicidades por inmunoterapia neoadyuvante (triple negativo) que impactan la cicatrización y seguridad perioperatoria.",
                        ),
                        "puntos": [
                            "El seroma es la complicación más frecuente tras mastectomía o linfadenectomía axilar (15–40 %); su prevención incluye hemostasia meticulosa, evitar disección excesiva del plano subcutáneo, uso selectivo de drenajes cerrados a succión y fijación de colgajos (quilting). Si se acumula tras retirar el drenaje y causa tensión, se aspira bajo estricta asepsia; los seromas refractarios infectados exigen antibióticos dirigidos y cultivo.",
                            "La necrosis isquémica de los bordes del colgajo cutáneo o del complejo areola-pezón aumenta en pacientes fumadoras, diabéticas, obesas o con radioterapia previa y tras disección excesivamente superficial que lesiona el plexo dérmico subyacente. El manejo depende de la profundidad: la epidermólisis superficial cura con manejo tópico local y vigilancia, mientras que la necrosis franca de espesor total requiere desbridamiento precoz para evitar infección o pérdida de prótesis.",
                            "Durante el vaciamiento axilar de niveles I–II, la lesión del nervio torácico largo (nervio de Bell, que corre verticalmente sobre la pared torácica lateral inervando el músculo serrato anterior) produce escápula alada: el borde medial escapular sobresale al empujar una pared o elevar el brazo. Identificarlo pegado al músculo serrato dentro de su fascia y disecar paralelo a su trayecto previene esta grave secuela funcional.",
                            "El nervio toracodorsal acompaña a los vasos subescapulares hacia el músculo dorsal ancho; su sección debilita la aducción y rotación interna del hombro y frustra un eventual colgajo pediculado de dorsal ancho para reconstrucción. En contraste, el nervio intercostobraquial cruza transversalmente el nivel II y puede preservarse si está libre de tumor para reducir parestesias en cara medial del brazo, sacrificándose si compromete márgenes.",
                        ],
                        "ejercicio": {
                            "pregunta": "Tras linfadenectomía derecha una paciente presenta protrusión medial escapular al empujar la pared. ¿Qué nervio se lesionó?",
                            "respuesta": "El nervio torácico largo (de Bell), que inerva el músculo serrato anterior y estabiliza la escápula.",
                        },
                    },
                    {
                        "titulo": "Linfedema y equipo multidisciplinario",
                        "rotulos": [
                            "Incidencia",
                            "Prevención",
                            "Descongestiva",
                            "Comité",
                        ],
                        "puntos": [
                            "El linfedema relacionado con cáncer de mama surge por interrupción del drenaje linfático axilar y afecta aproximadamente a 5–7 % tras ganglio centinela frente a 20–30 % tras linfadenectomía axilar completa, duplicándose cuando se suma radioterapia ganglionar regional u obesidad. Desescalar la axila mediante disección axilar dirigida y evitar radioterapia innecesaria constituye la medida preventiva primaria más potente.",
                            "El cuidado preventivo posoperatorio incluye educación temprana sobre higiene cutánea y manejo inmediato de heridas para evitar celulitis, movilización progresiva guiada del hombro (sin reposo prolongado que provoque hombro congelado), control ponderal y vigilancia periódica mediante perímetros seriados del brazo o bioimpedanciometría. La detección subclínica permite iniciar compresión leve y ejercicios evitando la fibrosis crónica irreversible y mejorando la calidad de vida funcional a largo plazo en sobrevivientes.",
                            "Una vez instaurado el linfedema clínico, el estándar es la terapia descongestiva compleja: drenaje linfático manual, vendajes multicapa compresivos, mangas de compresión a medida, cuidado riguroso de la piel y ejercicio terapéutico. Cuando existen casos refractarios tempranos en centros especializados puede considerarse microcirugía linfovenosa (anastomosis linfaticovenosa o transferencia ganglionar vascularizada).",
                            "El éxito en cáncer avanzado de mama depende de un comité multidisciplinario que reúna cirugía oncológica/oncoplástica, oncología médica, radiooncología, imagenología mamaria, patología, rehabilitación, genética (BRCA1/2) y psicooncología. Al operar pacientes expuestas a inmunoterapia neoadyuvante (pembrolizumab en triple negativo) el cirujano debe descartar además insuficiencia suprarrenal o tiroiditis autoinmune antes de la anestesia.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Guía rápida: cirugía mamaria avanzada, axila y oncoplastia básica",
                    "columnas": ["Escenario", "Estrategia preferida", "Clave de seguridad"],
                    "filas": [
                        ["Carcinoma inflamatorio (T4d)", "Neoadyuvancia + mastectomía radical modificada + RT", "Contraindicados conservación y ganglio centinela"],
                        ["cN1 que convierte a ycN0", "Disección axilar dirigida (dual + clip)", "Extraer >=3 ganglios para falsos negativos <10 %"],
                        ["Resección <20 % volumen", "Oncoplastia nivel I (cierre glandular)", "Colocar 4–6 clips para orientar el boost de RT"],
                        ["Resección 20–50 % volumen", "Oncoplastia nivel II (mamoplastia terapéutica)", "Valorar simetrización contralateral"],
                        ["Residual HER2+ o TN pos-QTNA", "T-DM1 (HER2+) o capecitabina (TN)", "Asegura impacto en supervivencia global"],
                    ],
                },
                "banderas_rojas": [
                    "Operar de entrada un carcinoma inflamatorio de mama (T4d) o intentar cirugía conservadora y ganglio centinela en lugar de neoadyuvancia.",
                    "Aceptar un solo ganglio centinela negativo sin recuperar el ganglio marcado con clip en una paciente cN1 posneoadyuvancia.",
                    "Omitir la colocación de clips metálicos en el lecho tumoral antes de rotar colgajos glandulares en oncoplastia.",
                    "Desconocer el trayecto vertical del nervio torácico largo sobre el serrato anterior provocando escápula alada.",
                    "Ingresar a quirófano a una paciente triple negativa tras pembrolizumab neoadyuvante sin descartar hipotiroidismo o insuficiencia suprarrenal inmunitaria.",
                ],
                "perlas": [
                    "Siempre coloca clips metálicos tanto en el tumor mamario como en el ganglio axilar positivo ANTES de iniciar quimioterapia neoadyuvante.",
                    "En HER2+ sin respuesta patológica completa tras neoadyuvancia indica T-DM1 adyuvante; en triple negativo residual añade capecitabina.",
                    "La disección axilar dirigida (trazador dual + ganglio marcado, >=3 ganglios) baja los falsos negativos a cerca del 2–4 % en cN1 que convierte a ycN0.",
                    "La oncoplastia nivel I remodela defectos <20 %; la nivel II (20–50 %) usa patrones de mamoplastia y reposiciona el complejo areola-pezón.",
                    "El riesgo de linfedema tras linfadenectomía axilar (20–30 %) se duplica si se asocia radioterapia ganglionar regional.",
                    "El nervio toracodorsal irriga e inerva el dorsal ancho: preservarlo resguarda tanto la función del hombro como una futura reconstrucción.",
                ],
            },
            "guion": {
                "entrada": "En el tercer tema revisamos el cáncer de mama localmente avanzado y la oncoplastia básica: un terreno donde la secuencia terapéutica, el manejo fino de la axila y la reconstrucción inmediata trabajan juntos para curar más y mutilar menos.",
                "puentes": [
                    "Iniciemos con el estadio tres, el carcinoma inflamatorio y el valor pronóstico de la respuesta patológica completa para adaptar la adyuvancia.",
                    "Veamos ahora las indicaciones biológicas de quimioterapia neoadyuvante y cómo asegurar márgenes limpios buscando el clip en el lecho tumoral.",
                    "Pasemos al manejo axilar posneoadyuvancia comparando la disección axilar dirigida con la linfadenectomía clásica de niveles uno y dos.",
                    "Entremos al quirófano reconstructivo para distinguir la oncoplastia nivel uno y nivel dos, el cierre glandular y el marcaje para radioterapia.",
                    "Repasemos las complicaciones locales más frecuentes y la anatomía de los nervios torácico largo y toracodorsal para evitar la escápula alada.",
                    "Cerraremos con la prevención real del linfedema y la coordinación con oncología médica en pacientes que recibieron inmunoterapia.",
                ],
                "cierre": "El cirujano moderno de mama no se limita a quitar un tumor: marca antes de la quimioterapia, desescala la axila con evidencia, remodela la forma cuidando el lecho para el radiooncólogo y protege los nervios que sostienen la calidad de vida.",
            },
            "tarjetas": [
                card("¿Qué tríada terapéutica es obligatoria en el carcinoma inflamatorio de mama (T4d) y qué procedimientos están contraindicados?", "Quimioterapia neoadyuvante obligatoria, mastectomía radical modificada y radioterapia posoperatoria; cirugía conservadora y ganglio centinela están contraindicados."),
                card("¿Qué cambio terapéutico adyuvante se indica en cáncer de mama HER2 positivo sin respuesta patológica completa tras neoadyuvancia?", "Cambiar a trastuzumab emtansina (T-DM1) adyuvante por 14 ciclos (ensayo KATHERINE), lo que reduce significativamente el riesgo de recaída."),
                card("¿Qué adyuvancia oral adicional mejora supervivencia en cáncer de mama triple negativo con enfermedad invasora residual tras neoadyuvancia?", "Capecitabina adyuvante (ensayo CREATE-X), o continuación de pembrolizumab cuando se utilizó en esquema neoadyuvante."),
                card("¿Qué tres requisitos técnicos bajan los falsos negativos del ganglio centinela posneoadyuvancia por debajo de 10 % en pacientes cN1 -> ycN0?", "Doble trazador (azul + radiocoloide o fluorescencia), extirpar al menos 3 ganglios y recuperar el ganglio previamente marcado con clip (TAD)."),
                card("¿Cuál es la tasa aproximada de falsos negativos de la disección axilar dirigida (TAD) bien ejecutada?", "Alrededor de 2–4 %, notablemente inferior al >12–14 % del ganglio centinela simple aislado tras neoadyuvancia."),
                card("¿Qué porcentaje de volumen mamario define la oncoplastia básica nivel I frente a la nivel II?", "Nivel I corresponde a resecciones <20 % del volumen (remodelación glandular simple); nivel II abarca 20–50 % (patrones de mamoplastia terapéutica y reposicionamiento de areola-pezón)."),
                card("¿Por qué es indispensable colocar 4 a 6 clips metálicos en las paredes del lecho tumoral antes de cerrar en cirugía oncoplástica?", "Porque la rotación de colgajos desplaza los tejidos y los clips orientan exactamente al radiooncólogo para dirigir el refuerzo (boost) de radioterapia."),
                card("¿Qué nervio axilar se lesiona cuando una paciente desarrolla escápula alada tras linfadenectomía niveles I–II?", "El nervio torácico largo (nervio de Bell), que desciende sobre la pared lateral torácica e inerva el músculo serrato anterior."),
                card("¿Qué consecuencia funcional y reconstructiva conlleva seccionar el nervio toracodorsal durante un vaciamiento axilar?", "Debilidad de aducción y rotación interna del hombro y pérdida del pedículo nervioso para un eventual colgajo reconstructivo de dorsal ancho."),
                card("¿En qué situación axilar posneoadyuvancia se indica linfadenectomía axilar completa niveles I–II sin omitirla?", "En persistencia de enfermedad ganglionar (ypN+ residual), pacientes que siguen cN+ clínicas, T4d o cuando no se localiza el ganglio marcado ni se recuperan >=3 ganglios."),
                card("¿Qué incidencia aproximada de linfedema conlleva la linfadenectomía axilar completa frente al ganglio centinela aislado?", "Aproximadamente 20–30 % tras linfadenectomía (duplicándose si se añade radioterapia regional) frente a 5–7 % tras ganglio centinela."),
                card("¿Qué dos endocrinopatías inmunitarias debes descartar antes de operar a una paciente triple negativa que recibió pembrolizumab neoadyuvante?", "Tiroiditis/hipotiroidismo e insuficiencia suprarrenal (hipofisitis o adrenalitis inmunitaria), además de neumonitis relevante para anestesia."),
            ],
            "preguntas": [
                preg(1, "Una mujer de 43 años acude con eritema caliente, edema difuso («piel de naranja») que ocupa la mitad de la mama izquierda de 2 meses de evolución y biopsia confirmando carcinoma ductal invasor G3. Sin metástasis a distancia en TC/PET, ¿cuál es la secuencia correcta?", [
                    ("Mastectomía parcial con ganglio centinela inmediata seguida de radioterapia", False, "Tanto la conservación mamaria como el ganglio centinela están contraindicados en el carcinoma inflamatorio (T4d)."),
                    ("Quimioterapia neoadyuvante inmediata seguida de mastectomía radical modificada y radioterapia locorregional", True, "El cáncer inflamatorio de mama (T4d) requiere siempre enfoque trimodal iniciando con terapia sistémica neoadyuvante."),
                    ("Mastectomía bilateral profiláctica de urgencia antes de cualquier quimioterapia", False, "Operar de entrada un carcinoma inflamatorio produce altas tasas de recaída cutánea y peor supervivencia."),
                    ("Biopsia escisional amplia del área eritematosa seguida de tamoxifeno solo", False, "Es un abordaje inadecuado e ineficaz para una neoplasia T4d agresiva."),
                ]),
                preg(2, "Una paciente con cáncer de mama HER2 positivo cT2N1 completó quimioterapia neoadyuvante con doble bloqueo anti-HER2. La patología quirúrgica reporta un foco residual invasor de 1.1 cm en la mama y un ganglio negativo (ypT1c ypN0). ¿Qué tratamiento adyuvante mejora su supervivencia?", [
                    ("Suspender todo tratamiento dirigido anti-HER2 porque los ganglios resultaron limpios", False, "La enfermedad residual invasora mamaria demuestra alto riesgo de recaída pese a respuesta ganglionar."),
                    ("Administrar únicamente radioterapia sin terapia sistémica adicional", False, "La radioterapia controla localmente pero no sustituye el escalamiento sistémico demostrado en KATHERINE."),
                    ("Cambiar el esquema adyuvante a trastuzumab emtansina (T-DM1) por 14 ciclos", True, "Según el estudio KATHERINE, cambiar a T-DM1 ante enfermedad residual HER2+ tras neoadyuvancia reduce a la mitad la recaída invasora."),
                    ("Cambiar a capecitabina oral exclusiva sin fármaco anti-HER2", False, "Capecitabina adyuvante (CREATE-X) aplica principalmente al subtipo triple negativo residual, no reemplaza terapia anti-HER2."),
                ]),
                preg(3, "Una mujer de 50 años con carcinoma ductal cT2N1 (adenopatía biopsiada y marcada con clip metálico) logra remisión clínica y ecográfica axilar completa (ycN0) tras neoadyuvancia. ¿Cuál estrategia axilar minimiza falsos negativos y evita linfadenectomía innecesaria?", [
                    ("Disección axilar dirigida: doble trazador (azul + radiocoloide) recuperando >=3 ganglios centinela más el ganglio marcado con clip", True, "La disección axilar dirigida reduce los falsos negativos hasta ~2–4 %, permitiendo desescalar con seguridad si resulta ypN0."),
                    ("Ganglio centinela simple con un solo colorante sin buscar el ganglio con clip", False, "El trazador único sin ganglio marcado mantiene tasas de falsos negativos demasiado altas (>12–14 %)."),
                    ("Omitir por completo toda exploración quirúrgica de la axila en pacientes inicialmente cN1", False, "Aun con ecografía normal, se requiere confirmación patológica de respuesta axilar completa."),
                    ("Extirpar únicamente los ganglios de nivel III mediales al pectoral menor", False, "Ignora los niveles I y II donde se ubica el drenaje primario axilar."),
                ]),
                preg(4, "Al planear cirugía conservadora en una paciente con mama grande y carcinoma de 3.8 cm en cuadrante inferoexterno (~30 % del volumen mamario), decides emplear un patrón de Wise (T invertida) desplazando el complejo areola-pezón y simetrización contralateral. ¿Cómo se clasifica esta técnica y qué detalle técnico es esencial antes del cierre?", [
                    ("Oncoplastia nivel I; no colocar clips para no confundir mamografías futuras", False, "El 30 % del volumen y el desplazamiento de areola superan el nivel I, y omitir clips perjudica la radioterapia."),
                    ("Reconstrucción aloplástica con implante retropectoral directo", False, "Se trata de cirugía conservadora con remodelación glandular autóloga, no colocación de implante."),
                    ("Mastectomía ahorradora de pezón con drenaje linfático profiláctico", False, "No es una mastectomía total sino una resección segmentaria con patrón de mamoplastia."),
                    ("Oncoplastia nivel II; colocar 4–6 clips de titanio en las paredes del lecho tumoral para guiar el refuerzo de radioterapia", True, "Los defectos de 20–50 % corresponden al nivel II y los clips guían el boost tras la movilización tisular."),
                ]),
                preg(5, "Durante la disección axilar del nivel I–II en una mastectomía radical modificada identificas un nervio que corre verticalmente adosado a la fascia del músculo serrato anterior sobre la pared lateral del tórax. ¿Qué secuela evita su preservación?", [
                    ("Escápula alada por parálisis del músculo serrato anterior (lesión del nervio torácico largo)", True, "El nervio torácico largo de Bell discurre sobre el serrato anterior y su sección provoca protrusión escapular medial al empujar."),
                    ("Pérdida de la sensibilidad del pezón ipsilateral por lesión del cuarto intercostal", False, "Esa rama transita más anterior y no origina escápula alada."),
                    ("Imposibilidad de flexionar el codo por lesión del nervio musculocutáneo", False, "El nervio musculocutáneo pertenece al compartimento anterior del brazo, fuera del campo habitual."),
                    ("Pérdida de extensión de la muñeca por sección del nervio radial", False, "El nervio radial desciende posterior a la arteria axilar y el húmero, lejos de la pared medial."),
                ]),
                preg(6, "Una mujer de 58 años operada de mastectomía con linfadenectomía axilar derecha seguida de radioterapia regional acude 8 meses después con aumento progresivo de diámetro del brazo derecho sin signos de infección. ¿Cuál es la intervención inicial estándar?", [
                    ("Antibióticos intravenosos prolongados y reposo estricto del brazo en cabestrillo", False, "Sin eritema ni fiebre los antibióticos no tratan el linfedema y el reposo empeora la estasis linfática."),
                    ("Diuréticos de asa en dosis altas durante 6 semanas", False, "Los diuréticos son ineficaces en el linfedema rico en proteínas y causan alteraciones hidroelectrolíticas."),
                    ("Terapia descongestiva compleja (drenaje linfático manual, vendaje multicapa, manga de compresión, cuidado cutáneo y ejercicio)", True, "La terapia descongestiva compleja es el estándar terapéutico de primera línea para controlar volumen y frenar fibrosis."),
                    ("Ligadura quirúrgica de la vena axilar derecha", False, "Agrava catastróficamente el edema venoso y linfático de la extremidad."),
                ]),
                preg(7, "En una paciente con cáncer de mama triple negativo de 3.2 cm (cT2N0) que completó quimioterapia neoadyuvante combinada con pembrolizumab y acude a programación quirúrgica con fatiga extrema, hipotensión ortostática e hiponatremia, ¿qué complicación debes descartar antes de inducir anestesia?", [
                    ("Recaída peritoneal aguda oculta", False, "No explica de forma clásica hipotensión ortostática con hiponatremia pos-inmunoterapia."),
                    ("Insuficiencia suprarrenal autoinmune secundaria a inhibidor de punto de control (anti-PD-1)", True, "La inmunoterapia puede causar hipofisitis o adrenalitis con insuficiencia suprarrenal que precipita choque refractario bajo estrés quirúrgico."),
                    ("Hiperparatiroidismo primario descompensado", False, "El hiperparatiroidismo cursa con hipercalcemia, no con hiponatremia ni hipotensión ortostática pos-anti-PD-1."),
                    ("Trombosis aguda del seno cavernoso por clip metálico", False, "Los clips de titanio son inertes y compatibles con resonancia y no provocan trombosis intracraneal."),
                ]),
                preg(8, "Tres días después de una mastectomía ahorradora de piel con reconstrucción inmediata, notas un área de 3 x 2 cm de color negro y acartonada en el borde medial del colgajo cutáneo inferior sin fluctuación ni fiebre. ¿Cuál es el manejo apropiado?", [
                    ("Retirar todos los puntos inmediatamente en cama y dejar el tórax abierto", False, "Ante necrosis seca focal limitada no se desmantela toda la herida ni se contamina el plano reconstructivo."),
                    ("Administrar quimioterapia adyuvante acelerada para regenerar el colgajo", False, "La quimioterapia retrasa la cicatrización y empeora la necrosis cutánea."),
                    ("Dejar en observación sin evaluar profundidad porque siempre es un hematoma superficial", False, "Una escara negra y seca indica necrosis de espesor total que requiere vigilancia estrecha y desbridamiento oportuno."),
                    ("Evaluar profundidad del compromiso; si es necrosis seca de espesor total bien delimitada, planificar desbridamiento precoz y cierre para evitar infección", True, "Manejar oportunamente la necrosis franca evita dehiscencia mayor, infección local y exposición de implante."),
                ]),
            ],
            "caso": {
                "titulo": "De cT2N1 triple negativo a cirugía conservadora oncoplástica",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una mujer de 44 años con carcinoma ductal triple negativo de 4.2 cm en cuadrante superoexterno derecho y ganglio axilar nivel I positivo confirmado por punción (cT2N1). Antes de iniciar quimioterapia neoadyuvante con pembrolizumab, ¿qué acción es indispensable?",
                        "opciones": [
                            {"t": "Operar el ganglio primero con linfadenectomía completa y dejar el tumor mamario para después", "ok": False, "ir": "n1", "fb": "Contraindicado: elimina la oportunidad de valorar respuesta axilar completa y aumenta innecesariamente la tasa de linfedema."},
                            {"t": "Colocar clip metálico tanto en el tumor mamario como en el ganglio axilar biopsiado y completar estadificación basal", "ok": True, "ir": "n2", "fb": "Excelente manejo: garantizas localizar el lecho mamario y el ganglio inicialmente positivo tras la respuesta clínica."},
                            {"t": "Iniciar directamente la quimioterapia sin marcaje porque el tumor se palpa con facilidad", "ok": False, "ir": "n1", "fb": "Grave error: si alcanza respuesta radiológica completa, perderás la ubicación exacta del tumor y del ganglio positivo."},
                        ],
                    },
                    "n2": {
                        "texto": "Concluida la neoadyuvancia, la resonancia muestra reducción de la masa a 1.1 cm y normalización completa de la axila (ycN0). La paciente desea conservar la mama y posee volumen mamario mediano/grande. ¿Qué plan quirúrgico propones?",
                        "opciones": [
                            {"t": "Mastectomía radical modificada obligatoria porque inicialmente era N1", "ok": False, "ir": "n2", "fb": "Desactualizado: la conversión a ycN0 permite desescalar la axila y la reducción tumoral habilita cirugía oncoplástica segura."},
                            {"t": "Cirugía conservadora oncoplástica (con marcaje preoperatorio del clip y colocación de 4–6 clips en el lecho) más disección axilar dirigida (doble trazador + retiro del ganglio con clip, >=3 ganglios)", "ok": True, "ir": "n3", "fb": "Plan ejemplar: combinas seguridad oncológica mamaria/axilar con preservación estética y bajo riesgo de linfedema."},
                            {"t": "Tumorectomía simple sin explorar la axila porque la ecografía luce normal", "ok": False, "ir": "n2", "fb": "En pacientes inicialmente cN1 nunca se omite la estadificación quirúrgica axilar tras neoadyuvancia."},
                        ],
                    },
                    "n3": {
                        "texto": "La patología reporta márgenes libres, ausencia de tumor invasor residual en mama y 0/4 ganglios positivos incluyendo el ganglio marcado con clip (respuesta patológica completa, ypT0 ypN0). ¿Qué indicación sigue en el comité?",
                        "opciones": [
                            {"t": "Omitir la radioterapia mamaria completa y suspender controles oncológicos", "ok": False, "ir": "n3", "fb": "La radioterapia a la mama restante sigue siendo indispensable tras cirugía conservadora incluso con respuesta patológica completa."},
                            {"t": "Radioterapia a la mama restante con refuerzo guiado por clips, completar adyuvancia según protocolo con pembrolizumab (sin requerir capecitabina) e iniciar prevención/rehabilitación de hombro y linfedema", "ok": True, "ir": "fin", "fb": "Decisión multidisciplinaria completa y basada en evidencia moderna."},
                            {"t": "Realizar linfadenectomía axilar diferida para asegurar que no queden micrometástasis", "ok": False, "ir": "n3", "fb": "Innecesario y mórbido con 4 ganglios negativos incluyendo el marcado con clip."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Integraste marcaje preneoadyuvancia, cirugía oncoplástica con clips, disección axilar dirigida y adyuvancia adaptada por respuesta.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESMO — Early Breast Cancer: Clinical Practice Guideline", "anio": 2024, "url": "https://doi.org/10.1016/j.annonc.2023.11.016"},
                {"nombre": "ASCO — Neoadjuvant Chemotherapy, Endocrine Therapy, and Targeted Therapy for Breast Cancer", "anio": 2021, "url": "https://doi.org/10.1200/JCO.20.03399"},
                {"nombre": "ASCO — Sentinel Lymph Node Biopsy in Early-Stage Breast Cancer: Guideline Update", "anio": 2025, "url": "https://doi.org/10.1200/JCO-25-00099"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Breast Cancer", "anio": 2024, "url": "https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1419"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b5-melanoma-epidermoide-avanzado",
            "numero": 4,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Melanoma cutáneo y carcinoma epidermoide avanzado",
            "subtitulo": "Biopsia escisional y Breslow, márgenes de escisión local amplia, ganglio centinela ASCO/SSO, paradigma MSLT-II, inmunoterapia adyuvante y epidermoide de alto riesgo",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Márgenes quirúrgicos según profundidad de Breslow, indicaciones de biopsia de ganglio centinela, vigilancia ecográfica MSLT-II y factores de alto riesgo en carcinoma epidermoide",
            "preguntaInicial": "Un varón de 61 años acude con una lesión pigmentada ulcerada en espalda cuya biopsia escisional reporta melanoma nodular de 2.4 mm de Breslow sin adenopatías palpables (cN0), mientras en cama vecina valoras un carcinoma epidermoide de 3.2 cm en labio inferior con invasión perineural: ¿qué márgenes y estadificación nodal indicas en cada uno y cómo cambió MSLT-II la conducta ante un centinela positivo?",
            "resumen": {
                "intro": "La oncología cutánea moderna experimentó una revolución conceptual en la última década: las disecciones ganglionares inmediatas han cedido paso a la estratificación de precisión, la vigilancia ecográfica y la inmunoterapia sistémica altamente eficaz. El residente R3 debe dominar la biopsia escisional correcta, aplicar márgenes quirúrgicos exactos según el espesor de Breslow, indicar con rigor el ganglio centinela y reconocer los rasgos agresivos del carcinoma epidermoide avanzado.",
                "secciones": [
                    {
                        "titulo": "Biopsia escisional y espesor de Breslow",
                        "rotulos": [
                            "Escisional",
                            "Evitar rasurado",
                            "Patología",
                            "Orientación",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b5-svg-melanoma-epidermoide",
                            "Estratificación por Breslow, indicaciones de ganglio centinela, paradigma MSLT-II y manejo del carcinoma epidermoide de alto riesgo.",
                        ),
                        "puntos": [
                            "Ante toda lesión cutánea sospechosa de melanoma (regla ABCDE o signo del patito feo), el procedimiento diagnóstico estándar es la biopsia escisional elíptica de espesor total con un margen clínico estrecho de 1 a 3 mm incluyendo tejido celular subcutáneo superficial. No se deben realizar márgenes amplios en el primer tiempo porque alteran irreversiblemente el drenaje linfático y frustran la ulterior biopsia de ganglio centinela.",
                            "La biopsia por rasurado superficial está contraindicada en sospecha de melanoma porque puede transeccionar la base del tumor, impidiendo medir con exactitud el espesor de Breslow (factor pronóstico más potente) y subestadificando lesiones potencialmente letales. Solo en lesiones muy grandes en rostro, palmas, plantas o lecho ungueal donde cerrar una escisión completa desfigure se admite biopsia incisional en sacabocados (punch) en la zona más gruesa o pigmentada.",
                            "El reporte histopatológico indispensable para estadificar bajo AJCC 8.ª edición debe precisar: espesor tumoral de Breslow en milímetros (al decimal más cercano), presencia o ausencia de ulceración microscópica, índice mitótico (mitosis/mm²), estado de márgenes profundos y periféricos, microsatelitosis, invasión linfovascular o neurotropismo y regresión. Si el melanoma resulta estadio IIB–IV o irresecable se determina además el estado mutacional de BRAF V600.",
                            "La orientación anatómica de la biopsia inicial tiene importancia quirúrgica directa: en las extremidades el eje mayor de la elipse debe trazarse longitudinalmente (paralelo al eje largo del miembro y al drenaje linfático) y no transversalmente. Esto facilita una posterior escisión local amplia con cierre primario sin tensión y minimiza la interrupción linfática hacia las cuencas axilar o inguinal.",
                        ],
                    },
                    {
                        "titulo": "Márgenes según profundidad de Breslow",
                        "rotulos": [
                            "In situ/<=1 mm",
                            "1.01–2.0 mm",
                            ">2.0 mm",
                            "Plano profundo",
                        ],
                        "figura": fig_png(
                            "asepsia-nb3-campo-esteril",
                            "Planificación de incisiones longitudinales y márgenes concéntricos estériles para cierre sin tensión sin distorsionar el mapeo linfático.",
                        ),
                        "puntos": [
                            "Una vez confirmado el espesor de Breslow definitivo, la escisión local amplia erradica la enfermedad subclínica satélite alrededor de la cicatriz. Para el melanoma in situ el margen clínico recomendado es de 0.5 a 1.0 cm (en léntigo maligno facial suele preferirse cirugía micrográfica o márgenes controlados para preservar estética). Para melanomas invasores delgados menores o iguales a 1.0 mm (T1) el margen definitivo es exactamente 1.0 cm.",
                            "En melanomas de espesor intermedio de 1.01 a 2.0 mm (T2), las guías internacionales (NCCN, ESMO, ASCO) permiten un margen de 1.0 a 2.0 cm dependiendo de la localización anatómica y la viabilidad de cierre primario. En zonas con reserva tisular amplia como el tronco suele emplearse 2.0 cm, mientras que en rostro, orejas o regiones acrales se acepta 1.0 cm evitando mutilación innecesaria.",
                            "Para todos los melanomas mayores de 2.0 mm de espesor de Breslow (tanto 2.01–4.0 mm T3 como >4.0 mm T4), el margen quirúrgico máximo demostrado con beneficio en control local es de 2.0 cm. Ensayos aleatorizados clásicos confirmaron que márgenes de 3 a 5 cm no aumentan la supervivencia global ni reducen la recurrencia regional respecto a 2.0 cm, pero multiplican la necesidad de injertos y dehiscencia de heridas.",
                            "La escisión debe extenderse en profundidad hasta la fascia muscular subyacente sin necesidad de resecar la propia fascia cuando está íntegra y macroscópicamente libre. En sitios críticos donde un defecto de 2 cm impide el cierre primario se recurre a colgajos locales de avance o rotación o injertos de espesor parcial; en melanoma subungueal invasor suele requerirse amputación distal funcional a nivel de articulación interfalángica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Cicatriz en muslo por melanoma de 3.1 mm ulcerado (T3b). ¿Qué margen lateral y plano aplicas?",
                            "respuesta": "Margen radial de 2.0 cm hasta la fascia muscular profunda (sin resecarla si está sana), junto con el ganglio centinela simultáneo.",
                        },
                    },
                    {
                        "titulo": "Indicaciones de ganglio centinela",
                        "rotulos": [
                            ">=0.8 mm o T1b",
                            "Omitir en T1a",
                            "Simultáneo",
                            "Límite cN+",
                        ],
                        "puntos": [
                            "La biopsia de ganglio centinela constituye el factor pronóstico más poderoso en melanoma localizado clínicamente negativo (cN0) porque identifica micrometástasis ocultas y define qué pacientes pasan a estadio III candidatos a terapia sistémica adyuvante. De acuerdo con ASCO/SSO y NCCN, se ofrece sistemáticamente a pacientes con tumores >=0.8 mm de Breslow (T1b–T4) o menores de 0.8 mm que presenten ulceración microscópica.",
                            "En melanomas T1a muy delgados (<0.8 mm sin ulceración), el riesgo de positividad del ganglio centinela es inferior al 5 %, por lo que NO se recomienda realizarlo de manera rutinaria. Solo puede discutirse de forma individualizada si coexisten rasgos adversos como edad joven, alto índice mitótico (>=2 mitosis/mm²), invasión linfovascular o biopsia inicial con margen profundo positivo que impida conocer el Breslow real.",
                            "La biopsia de ganglio centinela debe ejecutarse SIEMPRE de manera simultánea con la escisión local amplia (y nunca después de un cierre amplio con colgajos rotacionales que destruyen las rutas linfáticas). Emplea linfocintigrafía preoperatoria con radiocoloide (Tc-99m) indispensable en cabeza, cuello y tronco por su drenaje ambiguo o bilateral, combinada con colorante azul vital y sonda gamma intraoperatoria.",
                            "En pacientes con adenopatías clínicas o ecográficas sospechosas confirmadas por punción con aguja fina (enfermedad macroscópica cN+), el ganglio centinela está contraindicado porque la carga tumoral bloquea los canales linfáticos; corresponde directamente estadificación sistémica (PET-TC o TC y resonancia cerebral) seguida de evaluación para inmunoterapia neoadyuvante y disección ganglionar terapéutica.",
                        ],
                    },
                    {
                        "titulo": "MSLT-II, DeCOG y vaciamiento terapéutico",
                        "rotulos": [
                            "Sin vaciamiento",
                            "MSLT-II",
                            "Adyuvancia III",
                            "Terapéutico cN+",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-inmunoterapia-iraes-crs",
                            "Integración de inmunoterapia anti-PD-1 adyuvante o neoadyuvante en melanoma estadio III y vigilancia temprana de eventos adversos inmunitarios.",
                        ),
                        "puntos": [
                            "Durante décadas, el hallazgo de un ganglio centinela positivo microscópico obligaba automáticamente a realizar linfadenectomía completa inmediata del área nodal (axilar, inguinal o cervical). Los ensayos aleatorizados de fase III MSLT-II (2017) y DeCOG-SLT revolucionaron por completo esta conducta al demostrar que la disección inmediata no mejora la supervivencia específica por melanoma ni la supervivencia global comparada con la observación activa.",
                            "En MSLT-II (n=1,934 pacientes), la supervivencia específica por melanoma a 3 años fue idéntica en ambos grupos (86 % frente a 86 %), aunque la disección aumentó discretamente el control regional local; sin embargo, la incidencia de linfedema crónico fue casi cuatro veces superior tras la linfadenectomía inmediata (24.1 % frente a 6.3 %). Por tanto, la vigilancia ecográfica nodal seriada cada 3–6 meses reemplazó al vaciamiento rutinario.",
                            "El propósito actual de identificar un centinela positivo es reclasificar a estadio III y ofrecer terapia sistémica adyuvante altamente eficaz durante un año: inhibidores de PD-1 (nivolumab o pembrolizumab) independientemente del estado BRAF, o terapia dirigida dual BRAF/MEK (dabrafenib más trametinib) cuando el tumor porta mutación BRAF V600E/K. Solo en raros casos con imposibilidad de seguimiento ecográfico o carga extracapsular muy extensa se valora vaciamiento inmediato.",
                            "Por el contrario, ante enfermedad nodal clínica macroscópica al diagnóstico o recaída nodal detectada durante la vigilancia ecográfica, SÍ está indicada la linfadenectomía terapéutica formal (axilar niveles I–III, inguinal/ilioinguinal o cervical funcional). En estadio III macroscópico resecable, la inmunoterapia neoadyuvante previa a la cirugía (ej. pembrolizumab o ipilimumab más nivolumab) demostró recientemente superior supervivencia libre de eventos sobre la adyuvancia sola.",
                        ],
                        "ejercicio": {
                            "pregunta": "Melanoma dorsal de 1.8 mm con centinela axilar positivo (0.6 mm, sin extensión extracapsular). ¿Qué manejo axilar indicas?",
                            "respuesta": "Omitir vaciamiento inmediato (MSLT-II), vigilancia ecográfica cada 3–6 meses y terapia adyuvante anti-PD-1 o BRAF/MEK si mutado.",
                        },
                    },
                    {
                        "titulo": "Epidermoide cutáneo de alto riesgo",
                        "rotulos": [
                            "Alto riesgo",
                            "Perineural",
                            "Márgenes/Mohs",
                            "Sin centinela",
                        ],
                        "puntos": [
                            "Aunque la mayoría de los carcinomas epidermoides cutáneos (cSCC) se curan con resección simple, un subgrupo de alto riesgo comporta amenaza sustancial de recurrencia local, invasión profunda y metástasis ganglionares. Los criterios clave (NCCN / EADO 2023) incluyen diámetro >=2 cm, localización en oreja, labio, sien o área periorbitaria, espesor >6 mm o invasión más allá del tejido celular subcutáneo, mala diferenciación e inmunosupresión (trasplante renal, leucemia).",
                            "La invasión perineural macroscópica o de nervios >=0.1 mm de calibre (especialmente ramas del trigémino V1–V3 o nervio facial VII en cara y cuello) confiere muy alto riesgo de recurrencia por diseminación retrógrada hacia la base del cráneo. Síntomas como parestesias, hormigueo, dolor neuropático o paresia facial exigen resonancia magnética contrastada enfocada a los trayectos nerviosos craneales.",
                            "En lesiones de bajo riesgo bastan márgenes clínicos de 4 a 6 mm con cierre primario. En carcinoma epidermoide cutáneo de alto riesgo se requieren márgenes quirúrgicos más amplios (6 a 10 mm o más según espesor) o, idealmente en áreas cosméticamente críticas como labio, nariz, párpados y pabellón auricular, cirugía micrográfica de Mohs para verificar el 100 % de los márgenes periféricos y profundos.",
                            "A diferencia del melanoma, las guías europeas EADO 2023 y NCCN NO recomiendan biopsia de ganglio centinela de forma rutinaria en el carcinoma epidermoide cutáneo porque carece de beneficio demostrado en supervivencia. En tumores de alto riesgo se emplea ultrasonido nodal cervical/regional y tomografía o tomografía por emisión de positrones para detectar enfermedad ganglionar antes de planificar la cirugía definitiva.",
                        ],
                    },
                    {
                        "titulo": "Epidermoide avanzado y terapia sistémica",
                        "rotulos": [
                            "Parótida/cuello",
                            "Radioterapia",
                            "Cemiplimab",
                            "Prevención",
                        ],
                        "puntos": [
                            "Cuando un carcinoma epidermoide de cabeza y cuello presenta metástasis ganglionar clínica (habitualmente en la glándula parótida por drenaje del cuero cabelludo anterior, sien y pabellón auricular, o en niveles cervicales I–V), el tratamiento estándar es parotidectomía superficial o total (preservando el nervio facial si no está invadido) junto con disección cervical funcional terapéutica del lado afectado.",
                            "La radioterapia externa adyuvante está indicada tras resección de tumores de alto riesgo con márgenes positivos no resecables, invasión perineural extensa o de nervios >=0.1 mm, extensión extranodal, compromiso ganglionar múltiple o recurrencia local. Asimismo, es la alternativa curativa principal para pacientes frágiles no candidatos a cirugía o lesiones extensas donde una resección causaría mutilación severa.",
                            "En carcinoma epidermoide cutáneo localmente avanzado irresecable o metastásico —y en escenarios neoadyuvantes seleccionados—, los inhibidores de PD-1 (cemiplimab y pembrolizumab) han desplazado a la quimioterapia clásica con platino y al cetuximab por su alta tasa de respuestas duraderas y mejor tolerancia en adultos mayores. El equipo multidisciplinario integra ahora neoadyuvancia con cemiplimab en tumores grandes de cabeza y cuello para disminuir cirugías desfigurantes.",
                            "Todo paciente con antecedente de melanoma o carcinoma epidermoide de alto riesgo requiere educación estricta sobre fotoprotección y autoexploración cutánea y ganglionar mensual, junto con seguimiento clínico periódico (cada 3–6 meses los primeros años). Los pacientes trasplantados con inmunosupresión crónica deben reducir o cambiar esquemas (inhibidores mTOR) en conjunto con nefrología para frenar nuevas neoplasias cutáneas múltiples.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación rápida: melanoma cutáneo vs. carcinoma epidermoide de alto riesgo",
                    "columnas": ["Dimensión", "Melanoma cutáneo", "Carcinoma epidermoide cutáneo (alto riesgo)"],
                    "filas": [
                        ["Biopsia / estadificación", "Escisional 1–3 mm; medir Breslow y ulceración", "Biopsia confirmatoria; evaluar >6 mm, PNI, labio/oreja"],
                        ["Márgenes quirúrgicos", "In situ 0.5–1; <=1 mm: 1; 1.01–2: 1–2; >2 mm: 2 cm", "Bajo riesgo 4–6 mm; alto riesgo 6–10 mm o Mohs"],
                        ["Ganglio centinela", "Sí en >=0.8 mm (T1b–T4) o <0.8 mm ulcerado", "NO recomendado de rutina (EADO 2023)"],
                        ["Ganglio microscópico (+)", "Vigilancia ecográfica (MSLT-II) + adyuvancia", "Vaciamiento terapéutico si cN+ confirmado"],
                        ["Sistémica avanzada", "Anti-PD-1 o BRAF/MEK (si BRAF mutado)", "Anti-PD-1 (cemiplimab/pembrolizumab)"],
                    ],
                },
                "banderas_rojas": [
                    "Realizar biopsia por rasurado superficial ante sospecha de melanoma (impide medir el verdadero espesor de Breslow).",
                    "Cerrar una escisión local amplia con colgajo grande antes de efectuar el ganglio centinela, destruyendo el drenaje linfático.",
                    "Ejecutar linfadenectomía inmediata rutinaria por ganglio centinela positivo microscópico ignorando la evidencia de MSLT-II y DeCOG-SLT.",
                    "Ignorar parestesias, dolor neuropático o parálisis facial en un epidermoide cutáneo facial (invasión perineural retrógrada).",
                    "Ampliar el margen de melanoma >2 mm a 4–5 cm creyendo que mejora supervivencia global (solo multiplica injertos y morbilidad).",
                ],
                "perlas": [
                    "Regla rápida de márgenes en melanoma: in situ 0.5–1 cm, <=1 mm: 1 cm, 1.01–2 mm: 1–2 cm, y >2 mm: 2 cm máximo hasta fascia.",
                    "El eje mayor de una biopsia escisional en extremidad debe orientarse longitudinalmente (paralelo al miembro y drenaje linfático).",
                    "Ofrece ganglio centinela en melanoma >=0.8 mm o <0.8 mm con ulceración; omítelo en T1a sin factores adversos y en epidermoide rutinario.",
                    "MSLT-II demostró igual supervivencia con vigilancia ecográfica (6.3 % linfedema) frente a vaciamiento inmediato (24.1 % linfedema).",
                    "El carcinoma epidermoide de cuero cabelludo anterior, sien y oreja suele metastatizar primero a la glándula parótida antes que al cuello.",
                    "En carcinoma epidermoide cutáneo irresecable o metastásico, cemiplimab o pembrolizumab (anti-PD-1) superan a la quimioterapia clásica.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al cuarto tema de Cirugía General R3: melanoma cutáneo y carcinoma epidermoide avanzado, dos neoplasias donde el margen exacto, el uso inteligente del ganglio centinela y la inmunoterapia han reescrito los estándares quirúrgicos.",
                "puentes": [
                    "Comencemos por la biopsia escisional de espesor total y por qué el rasurado arruina la medición del espesor de Breslow.",
                    "Memorizaremos ahora los márgenes quirúrgicos exactos según Breslow desde el melanoma in situ hasta las lesiones mayores de dos milímetros.",
                    "Revisemos las indicaciones de biopsia de ganglio centinela según las guías de oncología y por qué debe hacerse simultáneamente con la escisión amplia.",
                    "Analicemos el cambio de paradigma del ensayo eme ese ele te dos frente al ganglio centinela positivo microscópico y cuándo sí hacemos vaciamiento terapéutico.",
                    "Entremos después al carcinoma epidermoide cutáneo de alto riesgo, sus márgenes, la cirugía de Mohs y la temida invasión perineural.",
                    "Cerraremos con las metástasis parotídeas y cervicales, la radioterapia adyuvante y el papel actual de cemiplimab en enfermedad avanzada.",
                ],
                "cierre": "Cuando operes lesiones cutáneas malignas recuerda que el primer corte decide el futuro del estadiaje: biopsia escisional estrecha, margen exacto por Breslow, vigilancia ecográfica con base en la evidencia y terapia sistémica temprana cuando corresponda.",
            },
            "tarjetas": [
                card("¿Cuál es la técnica de biopsia diagnóstica estándar ante sospecha de melanoma y por qué debe evitarse el rasurado?", "Biopsia escisional de espesor total con margen estrecho de 1–3 mm; el rasurado puede transeccionar la base e impedir medir el Breslow real."),
                card("¿Cómo debe orientarse el eje mayor de una biopsia escisional cutánea en una extremidad?", "Longitudinalmente, paralelo al eje largo del miembro y al drenaje linfático, facilitando escisión amplia y cierre primario sin dañar rutas al centinela."),
                card("¿Cuáles son los márgenes clínicos de escisión local amplia en melanoma según el espesor de Breslow?", "In situ: 0.5–1 cm; <=1.0 mm: 1 cm; 1.01–2.0 mm: 1–2 cm; >2.0 mm: 2 cm (hasta la fascia muscular, sin resecarla si está intacta)."),
                card("¿A partir de qué espesor de Breslow se recomienda ofrecer biopsia de ganglio centinela en melanoma cN0?", "En melanomas >=0.8 mm (T1b–T4) o <0.8 mm con ulceración microscópica; no es rutinaria en T1a sin factores adversos."),
                card("¿Por qué está contraindicado realizar márgenes amplios o colgajos grandes ANTES del ganglio centinela?", "Porque distorsionan e interrumpen las vías linfáticas dérmicas, haciendo inexacto o imposible mapear el verdadero ganglio centinela."),
                card("¿Qué demostró el ensayo fase III MSLT-II respecto a la linfadenectomía inmediata tras centinela positivo microscópico?", "Igual supervivencia específica por melanoma frente a vigilancia ecográfica seriada (86 % vs. 86 % a 3 años), pero casi cuatro veces más linfedema (24.1 % vs. 6.3 %)."),
                card("¿Qué terapias adyuvantes sistémicas se indican durante 1 año en melanoma estadio III tras ganglio centinela positivo?", "Inhibidores de PD-1 (nivolumab o pembrolizumab) o terapia dirigida dual BRAF/MEK (dabrafenib + trametinib) si existe mutación BRAF V600."),
                card("¿En qué situación ganglionar del melanoma sigue siendo obligatoria una linfadenectomía terapéutica completa?", "En enfermedad ganglionar clínica macroscópica (cN+) o ante recaída nodal confirmada durante la vigilancia ecográfica (además de valorar inmunoterapia neoadyuvante)."),
                card("¿Qué rasgos principales definen un carcinoma epidermoide cutáneo de alto riesgo según NCCN y EADO 2023?", "Diámetro >=2 cm, oreja/labio/sien, espesor >6 mm, invasión más allá del subcutáneo, mala diferenciación, inmunosupresión o invasión perineural."),
                card("¿Qué estudio de imagen es obligatorio ante carcinoma epidermoide facial con parestesias o paresia del nervio facial?", "Resonancia magnética contrastada dirigida al trayecto de los nervios craneales (V/VII) para evaluar invasión perineural retrógrada hacia base de cráneo."),
                card("¿Está indicada la biopsia de ganglio centinela de rutina en el carcinoma epidermoide cutáneo de alto riesgo?", "No; las guías EADO 2023 y NCCN no la recomiendan de manera rutinaria por falta de beneficio demostrado en supervivencia."),
                card("¿Qué inmunoterapia sistémica es primera línea en carcinoma epidermoide cutáneo localmente avanzado irresecable o metastásico?", "Inhibidores de PD-1 (cemiplimab o pembrolizumab), superiores en eficacia y tolerabilidad frente a quimioterapia clásica con platino."),
            ],
            "preguntas": [
                preg(1, "Un hombre de 52 años consulta por una lesión pigmentada asimétrica de 1.2 cm en la pantorrilla izquierda con sospecha clínica de melanoma. ¿Qué procedimiento diagnóstico inicial debes realizar?", [
                    ("Biopsia escisional de espesor total con margen estrecho de 1–3 mm orientada longitudinalmente sobre el eje de la pierna", True, "Permite medir el Breslow completo, respeta el drenaje linfático y facilita el cierre ulterior si requiere escisión local amplia."),
                    ("Biopsia por rasurado superficial para dejar cicatriz estética mínima", False, "Riesgo grave de transeccionar el melanoma en profundidad y subestadificar el espesor de Breslow."),
                    ("Escisión local amplia con margen de 2.5 cm y rotación de colgajo en primer tiempo", False, "Los márgenes amplios y colgajos previos alteran las rutas linfáticas antes del ganglio centinela."),
                    ("Crioterapia directa con nitrógeno líquido sin estudio histológico", False, "Destruye el tejido impidiendo diagnóstico y estadificación de una neoplasia potencialmente mortal."),
                ]),
                preg(2, "Una mujer de 46 años cuenta con diagnóstico de melanoma extensivo superficial en hombro derecho con Breslow de 0.6 mm, sin ulceración, 0 mitosis/mm² y márgenes profundos negativos (T1a). ¿Qué manejo corresponde?", [
                    ("Escisión local amplia de 2 cm más linfadenectomía axilar profiláctica", False, "Excesivo y mórbido; no mejora supervivencia en T1a."),
                    ("Escisión local amplia con margen de 1.0 cm sin biopsia de ganglio centinela rutinaria", True, "En melanomas <=1.0 mm corresponde margen de 1 cm y en T1a (<0.8 mm sin ulceración) el riesgo nodal <5 % evita centinela rutinario."),
                    ("Escisión local amplia de 0.5 cm e inmunoterapia adyuvante con nivolumab por un año", False, "Margen insuficiente para invasor (0.5 cm aplica a in situ) y no hay indicación de adyuvancia en estadio IA."),
                    ("Observación clínica exclusiva sin ampliar el margen de la biopsia estrecha", False, "Todo melanoma invasor requiere escisión definitiva con margen de 1 cm alrededor de la cicatriz."),
                ]),
                preg(3, "Un paciente de 63 años presenta melanoma nodular ulcerado en región escapular izquierda con Breslow de 3.4 mm (T3b) y axilas clínicamente negativas. ¿Qué tratamiento quirúrgico simultáneo es estándar?", [
                    ("Escisión local amplia con margen de 4.0 cm más resección muscular profunda y vaciamiento axilar inmediato", False, "Márgenes >2 cm no mejoran supervivencia global y el vaciamiento axilar sin confirmación previa está contraindicado."),
                    ("Radioterapia exclusiva en la espalda sin tocar la piel ni la axila", False, "La cirugía es el estándar curativo del melanoma localizado."),
                    ("Escisión local amplia con margen de 2.0 cm hasta fascia muscular más biopsia de ganglio centinela con linfocintigrafía", True, "Para >2 mm el margen máximo útil es 2 cm y la linfocintigrafía es clave en el tronco por drenaje impredecible o bilateral."),
                    ("Resección de márgenes de 1.0 cm sin centinela por ser mayor de 3 mm", False, "El margen de 1 cm resulta insuficiente en >2 mm y el centinela es obligatorio en T3b cN0."),
                ]),
                preg(4, "Una mujer de 57 años sometida a escisión amplia y biopsia de ganglio centinela por melanoma de 2.2 mm tiene 1 de 2 ganglios centinela inguinales positivo con micrometástasis subcapsular de 0.8 mm, sin enfermedad macroscópica en PET-TC. Según MSLT-II, ¿qué indicas?", [
                    ("Linfadenectomía ilioinguinal radical inmediata obligatoria para mejorar supervivencia global", False, "MSLT-II demostró que la disección inmediata no mejora la supervivencia y cuadruplica la tasa de linfedema."),
                    ("Ningún seguimiento adicional porque la carga micrometastásica es irrelevante", False, "Requiere vigilancia ecográfica estricta y valoración oncológica de adyuvancia sistémica."),
                    ("Vigilancia ecográfica nodal seriada cada 3–6 meses más referencia para inmunoterapia adyuvante anti-PD-1 (o BRAF/MEK si mutado)", True, "Combina control regional seguro con menor linfedema y beneficio sistémico demostrado en estadio III."),
                    ("Radioterapia inguinal inmediata de dosis alta como única medida sin seguimiento", False, "No sustituye la vigilancia ecográfica ni la inmunoterapia sistémica estándar."),
                ]),
                preg(5, "Un varón de 68 años presenta una adenopatía inguinal derecha dura de 3.2 cm confirmada por punción como metástasis de melanoma con BRAF nativo y sin enfermedad a distancia en PET-TC. ¿Cuál conducta contemporánea es la mejor?", [
                    ("Observación ecográfica cada 6 meses sin cirugía ni fármacos", False, "La observación de MSLT-II aplica solo a enfermedad microscópica del centinela, jamás a ganglios macroscópicos clínicos."),
                    ("Biopsia de ganglio centinela para ver si existen otros ganglios", False, "El ganglio centinela es inválido cuando ya existe metástasis clínica macroscópica confirmada."),
                    ("Quimioterapia exclusiva con dacarbazina sin contemplar cirugía", False, "La dacarbazina tiene eficacia pobre y quedó relegada por inmunoterapia."),
                    ("Inmunoterapia neoadyuvante seguida de linfadenectomía inguinal terapéutica formal (y discusión multidisciplinaria)", True, "En melanoma estadio III macroscópico resecable, la linfadenectomía terapéutica es estándar y la inmunoterapia neoadyuvante mejora la supervivencia libre de eventos."),
                ]),
                preg(6, "Un agricultor de 74 años acude con lesión ulcerada hiperqueratósica de 2.8 cm en el pabellón auricular derecho (carcinoma epidermoide moderadamente diferenciado) y hormigueo doloroso en la mejilla ipsilateral. ¿Qué dato te alarma y qué estudio agregas?", [
                    ("Sospecha de invasión perineural; solicitar resonancia magnética contrastada enfocada a trayectos de nervios craneales", True, "Las parestesias faciales en un epidermoide de alto riesgo sugieren extensión perineural retrógrada con riesgo de invasión a base de cráneo."),
                    ("Infección micótica concomitante; aplicar antimicótico tópico 4 semanas antes de estudiar", False, "Demorar un carcinoma epidermoide con datos neurológicos permite progresión intracraneal irreparable."),
                    ("Quiste epidérmico sobreinfectado; realizar incisión y drenaje en consultorio", False, "Es un diagnóstico erróneo ante una neoplasia confirmada con síntomas neuropáticos."),
                    ("Sospecha de melanoma oculto; realizar biopsia por rasurado de la mejilla", False, "No resuelve la evaluación de invasión neural profunda."),
                ]),
                preg(7, "Un paciente de 70 años trasplantado renal tiene un carcinoma epidermoide cutáneo de 2.5 cm en la sien izquierda, invasor de 8 mm, ya confirmado como invasor pero sin ganglios palpables. ¿Qué afirmación sobre el ganglio centinela es correcta según EADO 2023?", [
                    ("Es obligatorio en todo epidermoide >2 mm idéntico al protocolo de melanoma", False, "No se extrapola la indicación del melanoma al carcinoma epidermoide cutáneo."),
                    ("No se recomienda de manera rutinaria; priorizar márgenes amplios o Mohs, ecografía nodal/TC y ajuste de inmunosupresión con nefrología", True, "Las guías EADO 2023/NCCN desaconsejan centinela rutinario en cSCC y enfatizan estadificación por imagen, márgenes completos y manejo del riesgo."),
                    ("Está indicado realizar parotidectomía y vaciamiento bilateral profiláctico de entrada", False, "Un vaciamiento profiláctico sin enfermedad clínica en parótida añade parálisis facial potencial sin beneficio probado."),
                    ("Debe diferirse toda resección quirúrgica hasta suspender totalmente la inmunosupresión renal", False, "Suspender bruscamente la inmunosupresión causa rechazo del injerto; debe ajustarse coordinadamente."),
                ]),
                preg(8, "Un adulto mayor de 81 años con carcinoma epidermoide cutáneo irresecable en cuero cabelludo y metástasis pulmonares pequeñas mantiene buen estado funcional. ¿Qué tratamiento sistémico es primera línea actual?", [
                    ("Esquema de quimioterapia con cisplatino y fluorouracilo de dosis plena", False, "Mayor toxicidad y menor durabilidad de respuesta frente a los inhibidores de punto de control."),
                    ("Interferón alfa subcutáneo en dosis altas", False, "Sin papel terapéutico actual en carcinoma epidermoide cutáneo avanzado."),
                    ("Inhibidor de PD-1 (cemiplimab o pembrolizumab)", True, "La inmunoterapia anti-PD-1 ofrece altas tasas de respuestas duraderas y mejor tolerancia en adultos mayores con cSCC avanzado."),
                    ("Dabrafenib más trametinib empíricamente", False, "Esquema dirigido a mutación BRAF V600 en melanoma, no en carcinoma epidermoide."),
                ]),
            ],
            "caso": {
                "titulo": "Melanoma dorsal intermedio y aplicación práctica de MSLT-II",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 59 años con lesión pigmentada nodular de 1.5 cm en la región dorsal superior. En consultorio deseas establecer el diagnóstico definitivo sin comprometer la estadificación ulterior. ¿Cuál es la mejor opción?",
                        "opciones": [
                            {"t": "Biopsia por rasurado rápido para comodidad del paciente", "ok": False, "ir": "n1", "fb": "Error crítico: el rasurado puede cortar la base tumoral y arruinar la medición de Breslow."},
                            {"t": "Biopsia escisional elíptica de espesor total con margen estrecho de 1–3 mm incluyendo grasa subcutánea superficial", "ok": True, "ir": "n2", "fb": "Exacto: obtienes el Breslow real y ulceración sin distorsionar las rutas linfáticas."},
                            {"t": "Escisión amplia inmediata de 3 cm y cierre con colgajo de rotación", "ok": False, "ir": "n1", "fb": "Los márgenes amplios y el colgajo previo impiden mapear con exactitud el ganglio centinela."},
                        ],
                    },
                    "n2": {
                        "texto": "Patología informa melanoma nodular ulcerado con espesor de Breslow de 1.9 mm (T2b) y márgenes estrechos negativos. Las axilas son clínicamente negativas. ¿Cómo ejecutas el segundo tiempo quirúrgico?",
                        "opciones": [
                            {"t": "Escisión local amplia de 1–2 cm hasta fascia más biopsia de ganglio centinela simultánea guiada por linfocintigrafía preoperatoria", "ok": True, "ir": "n3", "fb": "Decisión óptima: en el tronco la linfocintigrafía detecta drenaje bilateral o aberrante y T2b exige ganglio centinela."},
                            {"t": "Escisión de 0.5 cm únicamente porque los bordes de la biopsia ya estaban limpios", "ok": False, "ir": "n2", "fb": "Insuficiente: 0.5 cm solo se usa en melanoma in situ; para 1.9 mm se requiere 1–2 cm."},
                            {"t": "Linfadenectomía axilar bilateral inmediata preventiva", "ok": False, "ir": "n2", "fb": "Excesivo y sin fundamento en enfermedad clínicamente negativa."},
                        ],
                    },
                    "n3": {
                        "texto": "La linfocintigrafía marcó un ganglio centinela en axila derecha que resulta positivo microscópicamente (foco de 0.7 mm sin extensión extracapsular). La tomografía por emisión de positrones es negativa para metástasis a distancia. ¿Cuál conducta eliges?",
                        "opciones": [
                            {"t": "Completar de inmediato linfadenectomía axilar niveles I–III", "ok": False, "ir": "n3", "fb": "Desactualizado: MSLT-II mostró que no mejora supervivencia y casi cuadruplica la tasa de linfedema."},
                            {"t": "Instaurar vigilancia ecográfica axilar cada 3–6 meses y referir a oncología médica para inmunoterapia adyuvante anti-PD-1 o BRAF/MEK según mutación", "ok": True, "ir": "fin", "fb": "Manejo contemporáneo exacto: reduces morbilidad axilar sin sacrificar supervivencia y ofreces adyuvancia eficaz."},
                            {"t": "Dar de alta definitiva sin vigilancia ni adyuvancia porque solo era un foco pequeño", "ok": False, "ir": "n3", "fb": "Incorrecto: el estadio III requiere tanto vigilancia nodal estrecha como evaluación de terapia sistémica adyuvante."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Caso completado con éxito. Aplicaste biopsia escisional correcta, márgenes según Breslow, linfocintigrafía y paradigma MSLT-II con adyuvancia sistémica.",
                    },
                },
            },
            "guias": [
                {"nombre": "ESMO — Cutaneous Melanoma: Clinical Practice Guideline", "anio": 2025, "url": "https://doi.org/10.1016/j.annonc.2024.11.006"},
                {"nombre": "ASCO / SSO — Sentinel Lymph Node Biopsy and Management of Regional Lymph Nodes in Melanoma", "anio": 2018, "url": "https://doi.org/10.1200/JCO.2017.75.7724"},
                {"nombre": "MSLT-II — Completion Dissection or Observation for Sentinel-Node Metastasis in Melanoma (NEJM)", "anio": 2017, "url": "https://doi.org/10.1056/NEJMoa1613210"},
                {"nombre": "EADO / EDF / EORTC — European Consensus Guideline for Invasive Cutaneous Squamous Cell Carcinoma (Part 2)", "anio": 2023, "url": "https://doi.org/10.1016/j.ejca.2023.113252"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Melanoma: Cutaneous", "anio": 2024, "url": "https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1436"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "cx-r3-b5-sarcomas-retroperitoneo-extremidades",
            "numero": 5,
            "anio": "R3",
            "bloque": 5,
            "titulo": "Sarcomas de retroperitoneo y extremidades",
            "subtitulo": "Imagen con TC y RM, biopsia core guiada en el trayecto incisional, subtipos TARPSWG, resección multivisceral compartimental R0, cirugía preservadora de extremidad y recurrencia local",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Biopsia con aguja gruesa alineada a la futura incisión, resección multivisceral compartimental R0 en retroperitoneo, cirugía preservadora con radioterapia y comité de sarcomas",
            "preguntaInicial": "Un hombre de 64 años consulta por masa abdominal derecha asintomática de 17 cm que desplaza el riñón y el colon ascendente, mientras un segundo paciente de 51 años acude por tumoración profunda subfascial de 8 cm en muslo anterior: ¿qué estudios de imagen y biopsia indicas sin contaminar el trayecto, qué resección compartimental en bloque o preservadora ejecutas y cómo influye el subtipo histológico?",
            "resumen": {
                "intro": "Los sarcomas de tejidos blandos son neoplasias raras y biológicamente heterogéneas que penalizan severamente la improvisación quirúrgica: la primera operación en un centro experto ofrece casi siempre la única oportunidad de curación. Para el residente de tercer año es vital reconocer las banderas rojas de una masa sospechosa, planificar imagen y biopsia con aguja gruesa sin sembrar el campo, ejecutar resección compartimental R0 en retroperitoneo y preservar la extremidad con radioterapia coordinada.",
                "secciones": [
                    {
                        "titulo": "Sospecha clínica e imagen en sarcomas",
                        "rotulos": [
                            "Regla 5 cm",
                            "TC retroperitoneal",
                            "RM extremidad",
                            "TC de tórax",
                        ],
                        "figura": fig_svg(
                            "cx-r3-b5-svg-sarcomas-retroperitoneo",
                            "Diagnóstico por imagen, biopsia core planificada, resección compartimental R0 y enfoque multidisciplinario TARPSWG en sarcomas.",
                        ),
                        "puntos": [
                            "Toda masa de tejidos blandos mayor de 5 cm, ubicada profunda respecto a la fascia muscular, de crecimiento progresivo o recurrente tras una exéresis previa es un sarcoma hasta demostrar lo contrario. Los sarcomas retroperitoneales suelen crecer silenciosamente hasta superar 10–15 cm manifestándose con saciedad temprana, plenitud abdominal, dolor lumbar o desplazamiento visceral sin obstrucción franca.",
                            "El estudio de imagen estándar para evaluar un sarcoma retroperitoneal es la tomografía computarizada con contraste intravenoso y oral de tórax, abdomen y pelvis. Define la densidad grasa frente a componente sólido nodular, la relación íntima con grandes vasos (aorta, cava inferior, vasos mesentéricos e ilíacos), la invasión de psoas, riñón o colon y la función renal contralateral imprescindible antes de plantear una nefrectomía en bloque.",
                            "En los sarcomas de extremidades y pared torácica o abdominal, la resonancia magnética contrastada constituye el estudio de oro gracias a su resolución de tejidos blandos. Permite precisar exactamente el compartimento anatómico afectado, la proximidad a paquetes neurovasculares mayores (nervio ciático, vasos femorales o humerales), la invasión cortical ósea y el edema peritumoral reactivo que suele alojar células malignas microscópicas.",
                            "Dado que los sarcomas de tejidos blandos diseminan predominantemente por vía hematógena hacia los pulmones (las metástasis ganglionares son raras, <5 %, excepto en subtipos específicos como epitelioide, sinovial, angiosarcoma o rabdomiosarcoma), todo paciente requiere tomografía de tórax de estadificación inicial. En liposarcoma mixoide de extremidad conviene añadir resonancia de columna o tomografía abdominal por su propensión a metástasis óseas y retroperitoneales.",
                        ],
                    },
                    {
                        "titulo": "Biopsia core guiada y errores fatales",
                        "rotulos": [
                            "Core múltiple",
                            "Trayecto incisional",
                            "No enuclear",
                            "Excepciones",
                        ],
                        "figura": fig_png(
                            "r3-onc-nb3-biopsia",
                            "Principio técnico de biopsia con aguja gruesa (core) coaxial alineada al futuro trayecto quirúrgico para diagnosticar subtipo sin sembrar compartimentos.",
                        ),
                        "puntos": [
                            "La biopsia con aguja gruesa (core, 14–16 G) guiada por tomografía o ecografía con múltiples cilindros dirigidos al componente sólido más agresivo (evitando necrosis central) constituye el estándar absoluto para diagnosticar subtipo histológico, grado tumoral (FNCLCC 1–3) y realizar estudios moleculares (por ejemplo MDM2 en liposarcoma). La punción con aguja fina carece de arquitectura suficiente y resulta inaceptable como diagnóstico primario.",
                            "El trayecto de la aguja de biopsia debe planificarse conjuntamente con el cirujano oncológico para alinearse sobre la futura incisión quirúrgica definitiva, utilizando técnica coaxial para realizar una sola punción cutánea y evitar contaminar compartimentos no afectados, planos neurovasculares o la cavidad peritoneal. En retroperitoneo se prefiere siempre un acceso retroperitoneal posterior evitando cruzar el peritoneo anterior.",
                            "Están estrictamente prohibidas las biopsias escisionales desordenadas («operar primero a ver qué es»), las incisiones transversas en extremidades que comprometen varios compartimentos y la enucleación o descapsulación («shelling out») de una supuesta tumoración benigna o lipoma gigante. Estas prácticas diseminan células tumorales, obligan a reexcisiones extensas con pérdida funcional y disparan la recurrencia local.",
                            "En masas retroperitoneales con aspecto inequívoco de liposarcoma bien diferenciado o en casos de lipoma superficial típico pequeño (<5 cm subcutáneo), el comité experto evalúa si procede biopsia selectiva; sin embargo, ante cualquier duda diagnóstica frente a linfoma, tumor germinal extragonadal o metástasis (que requieren tratamiento médico, no cirugía), la biopsia core resulta indispensable antes de abrir el abdomen.",
                        ],
                        "ejercicio": {
                            "pregunta": "Masa subfascial de 11 cm en muslo posterior. Proponen escisión transversa ambulatoria. ¿Por qué la detienes?",
                            "respuesta": "Contamina compartimentos y dificulta salvar la extremidad; requiere biopsia core coaxial longitudinal alineada a la futura incisión definitiva.",
                        },
                    },
                    {
                        "titulo": "Subtipos histológicos clave (TARPSWG)",
                        "rotulos": [
                            "Liposarcoma",
                            "Leiomiosarcoma",
                            "Pleomórfico",
                            "Impacto quirúrgico",
                        ],
                        "puntos": [
                            "El liposarcoma bien diferenciado (WDLPS) y su variante desdiferenciada (DDLPS) constituyen la estirpe más frecuente del retroperitoneo (hasta 50–60 %), caracterizados citogenéticamente por amplificación de MDM2 y CDK4 en el cromosoma 12q13-15. Suelen recurrir localmente con alta frecuencia pero el componente bien diferenciado rara vez produce metástasis; en contraste, el DDLPS de alto grado agrega potencial metastásico pulmonar significativo.",
                            "El leiomiosarcoma ocupa el segundo lugar en retroperitoneo, deriva del músculo liso y con frecuencia nace directamente de la vena cava inferior o las venas renales y gonadales. A diferencia del liposarcoma, sus bordes son más circunscritos y su amenaza principal no es la infiltración difusa de la grasa vecina sino la metástasis hematógena temprana (pulmón e hígado), lo que reduce el beneficio de resecciones viscerales ampliadas no invadidas.",
                            "En las extremidades predominan el sarcoma pleomórfico indiferenciado, el liposarcoma (mixoide y pleomórfico), el sarcoma sinovial (translocación t(X;18) SS18-SSX, frecuente en adultos jóvenes cerca de articulaciones), el leiomiosarcoma y el tumor maligno de la vaina nerviosa periférica. La agresividad depende fundamentalmente del grado histológico FNCLCC (diferenciación, mitosis y necrosis).",
                            "El consenso TARPSWG 2021 subraya que la cirugía debe adaptarse a la histología y biología: un liposarcoma bien diferenciado exige extirpar toda la grasa retroperitoneal ipsilateral para lograr margen limpio compartimental, mientras que un leiomiosarcoma originado en vena cava enfoca el esfuerzo técnico en el margen vascular y la reconstrucción venosa segura sin sacrificar órganos sanos adyacentes sin infiltración.",
                        ],
                    },
                    {
                        "titulo": "Resección multivisceral compartimental R0",
                        "rotulos": [
                            "Meta R0",
                            "Órganos escudo",
                            "Estructuras vitales",
                            "Cava y STRASS",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b5-oncologia-terapias-blanco",
                            "Terapias sistémicas y selección por subtipo molecular (p. ej. inhibidores de tirosina cinasa en subtipos seleccionados) dentro del comité de sarcomas.",
                        ),
                        "puntos": [
                            "La supervivencia en sarcoma retroperitoneal depende directamente de obtener una resección macroscópicamente completa (R0 o R1 mínimo) en bloque intacto en la primera intervención, evitando toda ruptura tumoral o fragmentación. A diferencia de los carcinomas viscerales, los márgenes microscópicos amplios suelen ser imposibles frente a aorta o columna, por lo que la estrategia compartimental reseca la capa de órgano sano contiguo como escudo anatómico.",
                            "Según TARPSWG, en el liposarcoma retroperitoneal se resecan con frecuencia en bloque los órganos adyacentes envueltos o inseparables del tumor: riñón ipsilateral (tras confirmar función normal contralateral), colon derecho o izquierdo según lado y fascia del músculo psoas (evitando lesionar el nervio femoral que emerge entre sus vientres), y en casos izquierdos seleccionados bazo y cola pancreática.",
                            "La resección extendida debe equilibrarse con morbilidad funcional: no se sacrifican rutinariamente estructuras vitales no invadidas como duodeno/cabeza pancreática (duodenopancreatectomía), aorta, raíz mesentérica o nervios motores mayores (nervio femoral o ciático) si existe un plano disecable limpio. En leiomiosarcoma bien encapsulado basta resecar el órgano de origen o francamente invadido.",
                            "Ante invasión de la vena cava inferior infrarrenal por leiomiosarcoma, la reconstrucción se individualiza según circulación colateral: en oclusión crónica bien compensada puede ligarse sin injerto, mientras que si permanece permeable o compromete el retorno renal suele repararse con parche o interposición protésica de PTFE. La radioterapia preoperatoria no es rutinaria en todo sarcoma retroperitoneal (ensayo STRASS negativo globalmente), valorándose selectivamente en liposarcoma de bajo/intermedio grado con alto riesgo de recaída local.",
                        ],
                        "ejercicio": {
                            "pregunta": "Liposarcoma retroperitoneal de 18 cm adherido al riñón derecho y colon ascendente con riñón izquierdo sano y duodeno libre. ¿Qué resecas?",
                            "respuesta": "Resección compartimental en bloque R0 (tumor + riñón derecho + hemicolon derecho + fascia de psoas), preservando el duodeno sano no invadido.",
                        },
                    },
                    {
                        "titulo": "Preservación de extremidad y radioterapia",
                        "rotulos": [
                            "Salvamento >90 %",
                            "Barreras",
                            "Preop vs. posop",
                            "Amputación",
                        ],
                        "puntos": [
                            "Desde los ensayos clásicos de Rosenberg, la cirugía preservadora de extremidad combinada con radioterapia ofrece igual supervivencia global que la amputación radical, logrando preservar el miembro funcional en más del 90 % de los pacientes. El principio técnico consiste en una resección amplia en bloque incluyendo la cicatriz y trayecto completo de la biopsia core previa, rodeando el tumor con tejido sano o una barrera fascial intacta (fascia, periostio o epineuro).",
                            "No existe una cifra rígida de margen en centímetros si existe una barrera anatómica densa no invadida (por ejemplo, una fascia íntegra o adventicia vascular equivalen a varios centímetros de grasa). Cuando el tumor contacta un vaso principal o nervio mayor se practica disección subadventicial o epineural, reservando la resección vascular con bypass o injerto solo para invasión circunferencial franca.",
                            "Según las guías ASTRO/SSO 2021, la radioterapia preoperatoria (50 Gy) se prefiere cada vez más sobre la posoperatoria (60–66 Gy) porque utiliza campos más pequeños y dosis menores, reduciendo significativamente las secuelas crónicas irreversibles (fibrosis grave, rigidez articular y linfedema crónico). Su principal contrapartida es el mayor riesgo de complicaciones agudas de cicatrización de herida (~35 % frente a ~17 % en posoperatoria), especialmente en extremidad inferior, mitigado mediante reconstrucción con colgajos vascularizados.",
                            "La amputación primaria queda restringida a escenarios excepcionales (<5–10 %) donde una resección R0 obligaría a sacrificar simultáneamente el eje vascular mayor, los nervios motores principales y un segmento óseo irreconstruible resultando en una extremidad dolorosa y afuncional, o ante sepsis tumoral incontrolable. La rehabilitación motora temprana preserva la autonomía del paciente tras la cirugía.",
                        ],
                    },
                    {
                        "titulo": "Recurrencia local y comité de sarcomas",
                        "rotulos": [
                            "Vigilancia",
                            "Recaída local",
                            "Quimioterapia",
                            "Centro experto",
                        ],
                        "puntos": [
                            "La vigilancia tras resección curativa se adapta al riesgo histológico: en tumores de alto grado o retroperitoneales se indica exploración física y tomografía de tórax (más tomografía abdominal/pélvica en retroperitoneo o RM local en extremidad de difícil palpación) cada 3–6 meses durante los primeros 2–3 años, cada 6 meses hasta el quinto año y posteriormente anual hasta completar 10 años, dado el riesgo de recurrencias tardías en liposarcoma.",
                            "Ante una recurrencia local retroperitoneal (frecuente causa de mortalidad en liposarcoma), NO se opera automáticamente a todo paciente: el consenso TARPSWG exige valorar en comité la histología, el intervalo libre de enfermedad, el ritmo de crecimiento (tasa de crecimiento tumoral), la unifocalidad frente a multifocalidad y la comorbilidad. Los intervalos largos con enfermedad unifocal lenta se benefician más de una nueva resección curativa; la progresión multifocal rápida sugiere priorizar terapia sistémica.",
                            "En sarcomas de tejidos blandos de alto grado sensibles (como sinovial, liposarcoma mixoide o pleomórfico de gran tamaño >5 cm), la quimioterapia neoadyuvante o adyuvante basada en antraciclina (doxorrubicina) e ifosfamida —o trabectedina/pazopanib en líneas ulteriores según subtipo— puede discutirse individualmente en comité. En metástasis pulmonares aisladas y limitadas con tumor primario controlado, la metastasectomía pulmonar ofrece supervivencia prolongada en casos seleccionados.",
                            "Los estudios poblacionales demuestran consistentemente mayor tasa de resecciones R0 y mejor supervivencia global cuando los pacientes con sarcoma se evalúan y operan en centros de alto volumen con comité multidisciplinario (cirugía oncológica de sarcomas, oncología médica, radiooncología, radiología, patología experta en partes blandas y cirugía plástica/vascular). Remitir al paciente ANTES de la primera biopsia inadecuada o exéresis accidental reduce significativamente las recurrencias locales, la morbilidad reconstructiva y las amputaciones evitables, marcando una diferencia vital en el pronóstico a largo plazo.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Comparación operativa: sarcoma retroperitoneal vs. sarcoma de extremidad",
                    "columnas": ["Dimensión", "Sarcoma retroperitoneal", "Sarcoma de extremidad"],
                    "filas": [
                        ["Imagen inicial", "TC contrastada tórax, abdomen y pelvis", "RM contrastada del segmento más TC de tórax"],
                        ["Biopsia diagnóstica", "Core 14–16 G posterior extraperitoneal coaxial", "Core coaxial longitudinal alineada a la incisión"],
                        ["Subtipos más comunes", "Liposarcoma bien/desdiferenciado y leiomiosarcoma", "Pleomórfico indiferenciado, liposarcoma y sinovial"],
                        ["Cirugía estándar", "Resección multivisceral compartimental en bloque R0", "Preservadora de extremidad respetando barreras fasciales"],
                        ["Radioterapia", "Selectiva (no rutinaria; ensayo STRASS negativo)", "Preoperatoria preferida (50 Gy, menor fibrosis; vigilar herida)"],
                    ],
                },
                "banderas_rojas": [
                    "Enuclear («shelling out») una masa profunda >5 cm creyendo que es un lipoma gigante sin biopsia core ni imagen previa.",
                    "Ejecutar una biopsia core por vía transperitoneal anterior o con incisión transversa en extremidad contaminando planos sanos.",
                    "Confiar en una punción con aguja fina (PAAF) para clasificar subtipo y grado histológico de un sarcoma de partes blandas.",
                    "Reintervenir de forma automática una recaída retroperitoneal multifocal rápida sin valorar intervalo libre ni comité de sarcomas.",
                    "Resecar un riñón ipsilateral en bloque sin verificar previamente la existencia y función normal del riñón contralateral.",
                ],
                "perlas": [
                    "Toda masa >5 cm, profunda a la fascia o de crecimiento progresivo es un sarcoma hasta demostrar lo contrario con RM/TC y biopsia core.",
                    "El trayecto de la biopsia core debe alinearse exactamente con la futura incisión definitiva para extirparlo en bloque durante la cirugía.",
                    "En liposarcoma retroperitoneal se resecan órganos contiguos adheridos como escudo compartimental; en leiomiosarcoma de cava prioriza margen vascular.",
                    "En extremidad, una fascia íntegra o periostio sano constituye una barrera oncológica equivalente a varios centímetros de margen en grasa.",
                    "La radioterapia preoperatoria (50 Gy) reduce fibrosis y linfedema tardíos frente a la posoperatoria (60–66 Gy), pero aumenta complicaciones de herida.",
                    "La primera cirugía en un centro experto con comité multidisciplinario (TARPSWG/NCCN) representa la mejor oportunidad de curación en sarcomas.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque cinco de Cirugía General R3 con los sarcomas de retroperitoneo y extremidades: un campo donde respetar los principios de imagen, biopsia y primera cirugía R0 en un centro experto cambia por completo la supervivencia del paciente.",
                "puentes": [
                    "Revisemos primero las señales de sospecha clínica y por qué la tomografía domina el retroperitoneo mientras la resonancia guía las extremidades.",
                    "Hablemos ahora de la biopsia con aguja gruesa guiada por imagen, la alineación del trayecto incisional y el error fatal de enuclear una masa.",
                    "Distingamos el comportamiento biológico del liposarcoma, el leiomiosarcoma y el sarcoma pleomórfico siguiendo el enfoque actual del grupo de consenso internacional.",
                    "Entremos al retroperitoneo para planificar la resección multivisceral compartimental en bloque preservando estructuras vitales no invadidas.",
                    "Pasemos a la cirugía preservadora de extremidad comparando ventajas y complicaciones de la radioterapia preoperatoria frente a la posoperatoria.",
                    "Concluiremos con el criterio moderno ante recurrencia local, la quimioterapia selectiva y la importancia del comité multidisciplinario de sarcomas.",
                ],
                "cierre": "Si te encuentras en consulta con un supuesto lipoma profundo mayor de cinco centímetros o una gran masa retroperitoneal, detente antes de cortar: pide imagen, planea la biopsia gruesa con el cirujano oncólogo y discute el caso en un comité de sarcomas.",
            },
            "tarjetas": [
                card("¿Qué características clínicas obligan a sospechar un sarcoma de tejidos blandos en lugar de una lesión benigna?", "Masa mayor de 5 cm, ubicación profunda respecto a la fascia muscular, crecimiento progresivo o recurrencia tras exéresis previa."),
                card("¿Qué estudios de imagen son el estándar diagnóstico inicial en sarcoma retroperitoneal frente a sarcoma de extremidad?", "Retroperitoneo: TC contrastada de tórax, abdomen y pelvis. Extremidad: RM contrastada del segmento más TC de tórax."),
                card("¿Por qué la biopsia con aguja gruesa (core) es obligatoria frente a la punción con aguja fina (PAAF) en sarcomas?", "Porque obtiene cilindros tisulares que preservan arquitectura para determinar subtipo histológico, grado FNCLCC (1–3) y marcadores moleculares como MDM2."),
                card("¿Qué principio espacial rige la colocación de la aguja de biopsia core en extremidades y retroperitoneo?", "Coaxial y alineada sobre la futura incisión quirúrgica definitiva (longitudinal en extremidad; posterior extraperitoneal en retroperitoneo) para evitar siembra."),
                card("¿Qué alteración genética caracteriza al liposarcoma bien diferenciado y desdiferenciado del retroperitoneo?", "Amplificación de MDM2 y CDK4 en el cromosoma 12q13-15, con predominio de recurrencia local en el subtipo bien diferenciado."),
                card("¿Cómo difiere la prioridad quirúrgica entre liposarcoma retroperitoneal y leiomiosarcoma de vena cava según TARPSWG?", "El liposarcoma requiere resección compartimental en bloque de órganos contiguos; el leiomiosarcoma prioriza margen vascular y control del riesgo hematógeno."),
                card("¿Qué requisito preoperatorio es obligatorio antes de planificar una nefrectomía ipsilateral en bloque por sarcoma retroperitoneal?", "Confirmar la presencia anatómica y función adecuada del riñón contralateral en la tomografía contrastada y laboratorios."),
                card("¿Qué demostró el ensayo fase III STRASS respecto a la radioterapia preoperatoria rutinaria en sarcoma retroperitoneal?", "No mostró beneficio global de supervivencia libre de recaída abdominal en todos los subtipos; su uso se individualiza principalmente en liposarcoma seleccionado."),
                card("¿Cuál es la tasa actual de preservación de extremidad en sarcomas y qué barrera anatómica equivale a un margen amplio?", "Más del 90 % preservan la extremidad con igual supervivencia que amputar; una fascia íntegra, periostio o adventicia no invadida actúan como barrera eficaz."),
                card("¿Qué ventaja tardía y qué complicación aguda diferencian la radioterapia preoperatoria (50 Gy) de la posoperatoria (60–66 Gy) en extremidades?", "La preoperatoria produce menos fibrosis crónica, rigidez y linfedema por dosis/campo menores, pero duplica el riesgo de problemas agudos de herida (~35 % vs. ~17 %)."),
                card("¿Qué criterios evalúa TARPSWG en comité antes de reoperar una recurrencia local de sarcoma retroperitoneal?", "Subtipo histológico, intervalo libre de enfermedad, ritmo de crecimiento, unifocalidad frente a multifocalidad y estado funcional del paciente."),
                card("¿En qué órgano ocurren con mayor frecuencia las metástasis a distancia de los sarcomas de tejidos blandos y qué subtipos afectan ganglios?", "Pulmón por vía hematógena; las metástasis ganglionares son raras (<5 %) excepto en subtipos como epitelioide, sinovial, angiosarcoma y rabdomiosarcoma."),
            ],
            "preguntas": [
                preg(1, "Un hombre de 56 años presenta masa indolora de 9 cm profunda al cuádriceps en el muslo anterior izquierdo de 4 meses de crecimiento. ¿Cuál es el par diagnóstico inicial correcto?", [
                    ("Resonancia magnética contrastada del muslo más tomografía de tórax, seguida de biopsia core coaxial longitudinal", True, "La RM delimita compartimento y haces neurovasculares, la TC descarta metástasis pulmonares y la biopsia core alineada diagnostica sin contaminar."),
                    ("Ultrasonido simple y enucleación quirúrgica ambulatoria para biopsia escisional", False, "La enucleación de un sarcoma sospechoso siembra células malignas en todo el muslo y reduce el salvamento de extremidad."),
                    ("Tomografía simple de abdomen y punción con aguja fina (PAAF) sin imagen local", False, "No estudia la relación neurovascular del muslo y la PAAF es insuficiente para subtipo y grado."),
                    ("Radiografía simple y vigilancia clínica en 6 meses si no duele", False, "La ausencia de dolor no descarta malignidad; toda masa profunda >5 cm exige estudio inmediato."),
                ]),
                preg(2, "Durante la evaluación de una masa retroperitoneal de 16 cm heterogénea por tomografía, el radiólogo intervencionista solicita definir la vía de biopsia core. ¿Qué acceso evitas y cuál solicitas?", [
                    ("Solicitar acceso anterior transperitoneal para atravesar el colon hacia la lesión", False, "Contamina la cavidad peritoneal y el intestino con células tumorales."),
                    ("Solicitar biopsia escisional por laparotomía mediana solo para tomar muestra", False, "Abre planos y disemina el tumor antes de planear una resección compartimental definitiva."),
                    ("Evitar vía transperitoneal anterior; solicitar biopsia core coaxial por vía posterior retroperitoneal para no contaminar el peritoneo", True, "La ruta posterior extraperitoneal previene siembra peritoneal y facilita extirpar el trayecto durante la resección definitiva."),
                    ("Omitir biopsia y dar radioterapia empírica urgente antes de cualquier diagnóstico", False, "Nunca se irradia una masa retroperitoneal sin descartar linfoma o tumor germinal por histología."),
                ]),
                preg(3, "Una mujer de 63 años presenta un liposarcoma retroperitoneal bien diferenciado/desdiferenciado de 19 cm en fosa lumbar derecha que envuelve íntimamente la cápsula renal derecha, el colon ascendente y la fascia del psoas; el riñón izquierdo funciona normal y el duodeno se separa con plano claro. ¿Cuál es el principio quirúrgico TARPSWG?", [
                    ("Enuclear el tumor dejando la grasa retroperitoneal y separando la cápsula renal para evitar nefrectomía", False, "La enucleación de un liposarcoma retroperitoneal dispara la recurrencia local y compromete la supervivencia."),
                    ("Resección multivisceral compartimental en bloque R0 (tumor + riñón derecho + colon derecho + fascia del psoas) preservando el duodeno sano no invadido", True, "Los órganos contiguos actúan como margen en bloque mientras se preservan estructuras vitales disecables sin invasión."),
                    ("Duodenopancreatectomía cefálica más resección de vena cava rutinaria aunque exista plano limpio", False, "Resecar órganos vitales no invadidos eleva gravemente la mortalidad sin beneficio oncológico."),
                    ("Resección por fragmentación laparoscópica en múltiples bolsas para disminuir herida", False, "Fragmentar un sarcoma retroperitoneal siembra irreversiblemente toda la cavidad abdominal."),
                ]),
                preg(4, "¿Cuál es el principal mecanismo de diseminación y falla clínica que distingue habitualmente al leiomiosarcoma retroperitoneal de vena cava respecto al liposarcoma bien diferenciado?", [
                    ("El liposarcoma bien diferenciado produce casi siempre metástasis ganglionares cervicales", False, "El liposarcoma retroperitoneal rara vez da metástasis ganglionares."),
                    ("El leiomiosarcoma nunca afecta vasos sanguíneos mayores", False, "Precisamente nace con frecuencia de la pared de la vena cava inferior o venas renales."),
                    ("Ambos tumores se curan de manera rutinaria con antibióticos y drenaje percutáneo", False, "Son neoplasias malignas sólidas que requieren tratamiento quirúrgico especializado."),
                    ("El leiomiosarcoma conlleva mayor riesgo de metástasis hematógena temprana (pulmón/hígado), mientras el liposarcoma bien diferenciado falla principalmente por recurrencia local", True, "Esta diferencia biológica orienta a enfatizar margen vascular en leiomiosarcoma y resección compartimental grasa en liposarcoma."),
                ]),
                preg(5, "Un adulto de 47 años con sarcoma pleomórfico de alto grado de 10 cm en cara anterolateral del muslo recibe radioterapia preoperatoria de 50 Gy antes de la cirugía preservadora. Comparado con radioterapia posoperatoria de 60–66 Gy, ¿qué balance riesgo-beneficio debes explicarle?", [
                    ("Cero riesgo de infección de herida pero mayor linfedema irreversible tardío", False, "Es exactamente lo opuesto: la preoperatoria duplica complicaciones agudas de herida pero reduce secuelas tardías."),
                    ("Menor fibrosis crónica, rigidez articular y linfedema a largo plazo, a cambio de mayor riesgo agudo de dehiscencia o complicación de herida posoperatoria", True, "Según ASTRO/SSO 2021, el campo y dosis más pequeños previenen daño crónico grave y la herida suele protegerse con colgajos."),
                    ("Supervivencia global 30 % inferior comparada con amputación de cadera", False, "La preservación con radioterapia ofrece supervivencia equivalente a la amputación."),
                    ("Imposibilidad absoluta de utilizar colgajos musculares o de perforantes durante la cirugía", False, "Al contrario, los colgajos vascularizados reducen las complicaciones de herida tras radioterapia preoperatoria."),
                ]),
                preg(6, "Durante la resección preservadora de un sarcoma sinovial en el compartimento posterior del muslo, el tumor queda íntimamente adosado a la fascia muscular profunda sana y al epineuro del nervio ciático sin invadirlo. ¿Qué conducta técnica es correcta?", [
                    ("Amputar inmediatamente a nivel de desarticulación de cadera como única medida R0", False, "Es innecesariamente mutilante cuando la fascia o epineuro proveen plano limpio."),
                    ("Realizar resección subfascial/epineural preservando el nervio ciático íntegro y añadir radioterapia adyuvante/neoadyuvante", True, "El epineuro y la fascia actúan como barreras oncológicas eficaces cuando el tumor no los infiltra circunferencialmente."),
                    ("Fragmentar el tumor alrededor del nervio dejando residuos visibles para quemar con cauterio", False, "La fragmentación y el residuo macroscópico R2 multiplican la recurrencia local."),
                    ("Omitir por completo la radioterapia por haber preservado el nervio", False, "Los sarcomas profundos de alto grado requieren radioterapia para garantizar el control local en cirugía preservadora."),
                ]),
                preg(7, "Dos años y medio después de resecar un liposarcoma desdiferenciado retroperitoneal, una tomografía de seguimiento muestra tres nódulos separados de rápido crecimiento en mesenterio, raíz vascular e hipocondrio izquierdo. Según el consenso TARPSWG, ¿cuál es el enfoque más racional?", [
                    ("Llevar inmediatamente a laparotomía exploradora para resecar los tres focos sin comité", False, "La recurrencia multifocal rápida conlleva pésimo beneficio quirúrgico inmediato y altísima morbilidad."),
                    ("Omitir biopsia y seguimiento suponiendo que se trata de grasa cicatricial benigna", False, "Tres nódulos de rápido crecimiento en un DDLPS sugieren recaída multifocal agresiva."),
                    ("Discutir en comité de sarcomas y priorizar terapia sistémica (quimioterapia basada en antraciclina/ifosfamida o ensayo) reservando cirugía solo para selección estricta o paliación", True, "Intervalo corto, multifocalidad y progresión rápida favorecen control sistémico antes de una nueva cirugía mórbida."),
                    ("Realizar nefrectomía contralateral preventiva", False, "Condenaría al paciente a insuficiencia renal terminal sin tratar los focos tumorales."),
                ]),
                preg(8, "Una mujer de 39 años consulta por un nódulo pulmonar único de 1.8 cm detectado 3 años después de resecar un sarcoma sinovial de pierna con control local íntegro y sin otras metástasis en TC ni RM. ¿Cuál es la conducta apropiada en el comité?", [
                    ("Indicar quimioterapia paliativa de por vida y rechazar valoración por cirugía torácica", False, "La oligometástasis pulmonar aislada y tardía puede beneficiarse de resección curativa."),
                    ("Evaluar metastasectomía pulmonar (con o sin quimioterapia perioperatoria) tras confirmar control local y ausencia de enfermedad extrapulmonar", True, "En sarcomas con metástasis pulmonares limitadas, resecables e intervalo libre prolongado, la metastasectomía ofrece supervivencia prolongada."),
                    ("Realizar biopsia ganglionar inguinal bilateral", False, "Aunque el sinovial puede ocasionalmente dar ganglios, el manejo de la lesión pulmonar aislada es prioritario."),
                    ("Indicar radiación cerebral profiláctica", False, "Los sarcomas raramente provocan metástasis cerebrales y no existe indicación de radiación profiláctica."),
                ]),
            ],
            "caso": {
                "titulo": "Masa retroperitoneal gigante: disciplina desde la biopsia hasta R0",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Varón de 62 años con distensión abdominal progresiva de 8 meses. La TC contrastada de tórax, abdomen y pelvis muestra una masa retroperitoneal izquierda de 18 cm de densidad grasa con un nódulo sólido hipercaptante de 5 cm que desplaza el colon descendente y abraza el riñón izquierdo (riñón derecho sano), sin metástasis pulmonares. ¿Qué paso sigue?",
                        "opciones": [
                            {"t": "Entrar mañana a quirófano sin biopsia y enuclear la masa por laparotomía mediana", "ok": False, "ir": "n1", "fb": "Error estratégico: no descartaste linfoma ni tumor germinal ni caracterizaste grado/subtipo, y enuclear favorece recaída."},
                            {"t": "Presentar en comité de sarcomas y realizar biopsia con aguja gruesa (core) coaxial por vía retroperitoneal posterior dirigida al nódulo sólido", "ok": True, "ir": "n2", "fb": "Manejo experto TARPSWG: obtienes histología, grado y MDM2 desde el foco más agresivo sin sembrar el peritoneo."},
                            {"t": "Realizar colonoscopía con biopsia y punción transperitoneal con aguja fina", "ok": False, "ir": "n1", "fb": "La PAAF no da arquitectura suficiente y la ruta transperitoneal anterior puede contaminar la cavidad."},
                        ],
                    },
                    "n2": {
                        "texto": "La biopsia core confirma liposarcoma desdiferenciado grado 2 (MDM2 amplificado). El comité decide cirugía primaria en bloque. En quirófano observas que el tumor abarca la grasa perirrenal izquierda, la cápsula del riñón izquierdo y el mesocolon descendente, pero la aorta y el páncreas muestran planos disecables libres. ¿Qué resecas?",
                        "opciones": [
                            {"t": "Resección multivisceral compartimental en bloque R0: masa + riñón izquierdo + hemicolon izquierdo (y fascia de psoas si adhiere), preservando aorta y páncreas", "ok": True, "ir": "n3", "fb": "Técnica óptima TARPSWG: maximizas control local resecando órganos adheridos como escudo sin sacrificar estructuras vitales sanas."},
                            {"t": "Resección intracapsular fragmentando el tumor para conservar el riñón izquierdo", "ok": False, "ir": "n2", "fb": "Romper y fragmentar el sarcoma condena a siembra abdominal y recurrencia precoz."},
                            {"t": "Pancreatectomía total y reemplazo aórtico profiláctico", "ok": False, "ir": "n2", "fb": "Extremadamente mórbido e innecesario al existir planos libres."},
                        ],
                    },
                    "n3": {
                        "texto": "La pieza se extrajo íntegra con márgenes macroscópicos R0 y el paciente se recupera sin complicaciones. ¿Cómo estructuras el seguimiento posoperatorio?",
                        "opciones": [
                            {"t": "Alta definitiva a primer nivel sin tomografías porque salió R0", "ok": False, "ir": "n3", "fb": "Los liposarcomas retroperitoneales tienen alta tasa de recurrencia local incluso tras resección R0 y exigen vigilancia prolongada."},
                            {"t": "Vigilancia clínica y TC contrastada de tórax, abdomen y pelvis cada 3–6 meses los primeros 2–3 años, luego cada 6 meses hasta el año 5 y anual hasta 10 años", "ok": True, "ir": "fin", "fb": "Seguimiento exacto según guías: permite detectar tempranamente recurrencia local o metástasis pulmonar tratables."},
                            {"t": "Radiografía simple abdominal cada dos años", "ok": False, "ir": "n3", "fb": "Sensibilidad nula para detectar recaída retroperitoneal o nódulos pulmonares tempranos."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Bloque 5 de Cirugía General R3 completado con excelencia. Dominaste la cirugía endocrina, oncología cutánea y manejo multidisciplinario de sarcomas.",
                    },
                },
            },
            "guias": [
                {"nombre": "TARPSWG — Updated Consensus Approach for Primary Retroperitoneal Sarcoma in Adults", "anio": 2021, "url": "https://doi.org/10.1245/s10434-021-09654-z"},
                {"nombre": "ESMO–EURACAN–GENTURIS — Soft Tissue and Visceral Sarcomas: Clinical Practice Guidelines", "anio": 2021, "url": "https://doi.org/10.1016/j.annonc.2021.07.006"},
                {"nombre": "ASTRO / SSO — Radiation Therapy for Soft Tissue Sarcoma in Adults", "anio": 2021, "url": "https://doi.org/10.1016/j.prro.2021.04.005"},
                {"nombre": "NCCN — Clinical Practice Guidelines in Oncology: Soft Tissue Sarcoma", "anio": 2024, "url": "https://www.nccn.org/guidelines/category_1"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_cx_block(5, build_lessons(), anio="R3")
