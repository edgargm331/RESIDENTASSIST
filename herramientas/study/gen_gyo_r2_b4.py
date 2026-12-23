"""Generador de Ginecología y Obstetricia R2 Bloque 4: Endocrinología Reproductiva y Climaterio (Nivel R2).
Produce apps/study/galeria/gyo-r2-b4.json, 5 láminas SVG clínicas dedicadas,
5 pósteres SVG y registra el lote en gyo.json (1,880–2,060 palabras/tema).
"""
from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gyo_helpers import card, fig_png, fig_svg, preg, save_gyo_block, write_clinical_svg


def build_svgs() -> None:
    write_clinical_svg(
        "gyo-r2-b4-svg-amenorrea-compartimentos",
        "Amenorrea primaria y secundaria por compartimentos",
        "Exclusión de embarazo · Compartimentos I a IV · Perfil FSH, PRL y TSH · Manejo hormonal",
        [
            (
                "C. I · SALIDA",
                "Tracto de salida y útero (anatómico)",
                "Agenesia mülleriana (Rokitansky), insensibilidad a andrógenos, tabique o himen imperforado y Asherman; imagen y cariotipo definen causa.",
            ),
            (
                "C. II · OVARIO",
                "Falla ovárica (hipergonadotrópica)",
                "FSH elevada y estradiol bajo antes de 40 años. Turner (45,X), disgenesia Swyer (46,XY), premutación FMR1 e IOP; sustituir hasta ~50 años.",
            ),
            (
                "C.III HIPÓFISIS",
                "Hiperprolactinemia y lesión selar",
                "Descartar embarazo, hipotiroidismo y fármacos antes de RM hipofisaria; cabergolina es primera línea en micro y macroprolactinoma.",
            ),
            (
                "C.IV HIPOTÁLAMO",
                "Hipogonadotropismo funcional o genético",
                "Estrés, ejercicio excesivo o déficit energético reducen pulsos de GnRH; Kallmann suma anosmia. Priorizar nutrición y estradiol transdérmico.",
            ),
        ],
        nota="Toda amenorrea primaria o secundaria exige descartar embarazo con hCG beta antes de iniciar el algoritmo hormonal.",
    )
    write_clinical_svg(
        "gyo-r2-b4-svg-sop-rotterdam",
        "Síndrome de ovario poliquístico: Rotterdam 2023",
        "Criterios en adultas vs adolescentes · Exclusiones obligatorias · Riesgo metabólico · Manejo",
        [
            (
                "ROTTERDAM 2023",
                "Dos de tres criterios (tras excluir imitadores)",
                "Oligo/anovulación, hiperandrogenismo clínico o bioquímico y ovario poliquístico (>=20 folículos o >=10 mL) o AMH alta solo en adultas.",
            ),
            (
                "EXCLUSIONES",
                "Diagnósticos diferenciales obligatorios",
                "Descartar embarazo, tiroidopatía, hiperprolactinemia, HSC no clásica (17-OHP basal), Cushing, acromegalia o tumor virilizante ovárico.",
            ),
            (
                "METABÓLICO",
                "Resistencia a insulina y riesgo endometrial",
                "Curva oral de glucosa de 75 g, lípidos, presión arterial, IMC, tamizaje de apnea y ánimo; proteger endometrio si pasan >90 días sin sangrar.",
            ),
            (
                "MANEJO INTEGRAL",
                "Estilo de vida y terapia según meta",
                "Sin deseo gestacional: hábitos, AOC, metformina y antiandrógenos con anticoncepción. Con deseo gestacional: letrozol como primera línea.",
            ),
        ],
        nota="En adolescentes (<8 años posmenarquia) no uses ultrasonido ni AMH para diagnosticar SOP; exige ambos criterios clínicos.",
    )
    write_clinical_svg(
        "gyo-r2-b4-svg-pareja-infertil",
        "Estudio básico de la pareja infértil",
        "Tiempos de inicio ASRM · Ovulación y reserva · Permeabilidad tubárica · Semen OMS 2021",
        [
            (
                "TIEMPOS ASRM",
                "Cuándo iniciar el estudio simultáneo",
                "<35 años: 12 meses. 35–39 años: 6 meses. >=40 años o factor conocido (oligomenorrea, endometriosis, EPI o varicocele): evaluación inmediata.",
            ),
            (
                "OVULACIÓN / AMH",
                "Factor ovulatorio y reserva ovárica",
                "Ciclos regulares sugieren ovulación; progesterona lútea >3 ng/mL confirma. AMH y AFC predicen respuesta ovárica, no fertilidad espontánea.",
            ),
            (
                "TÚBERO-UTERINO",
                "Histerosalpingografía y ultrasonido",
                "HSG en días 6–10 del ciclo valora cavidad y permeabilidad tubárica tras descartar embarazo e infección activa; hidrosálpinx reduce éxito FIV.",
            ),
            (
                "FACTOR MASCULINO",
                "Espermatobioscopía OMS 6.ª edición (2021)",
                "Abstinencia 2–7 d. Límites p5: vol >=1.4 mL, conc >=16 M/mL, total >=39 M, mot. prog. >=30 %, total >=42 %, morfología >=4 %. Repetir si altera.",
            ),
        ],
        nota="Evalúa siempre a ambos integrantes de manera simultánea con pruebas mínimamente invasivas y consejo preconcepcional.",
    )
    write_clinical_svg(
        "gyo-r2-b4-svg-climaterio-thm",
        "Climaterio, menopausia y ventana de THM",
        "STRAW+10 · Síndrome vasomotor y SGM · Beneficio-riesgo de THM · Osteoporosis y no hormonales",
        [
            (
                "DIAGNÓSTICO",
                "Menopausia clínica y estadios STRAW+10",
                "12 meses consecutivos de amenorrea sin causa patológica (media ~49–51 años). Diagnóstico clínico; no exige FSH en mayores de 45 años típicas.",
            ),
            (
                "SVM Y SGM",
                "Síndrome vasomotor y genitourinario",
                "Bochornos por hiperactividad neuronal KNDy. La atrofia urogenital es progresiva; hidratantes y estrógeno vaginal local son pilar terapéutico.",
            ),
            (
                "VENTANA DE THM",
                "Inicio <60 años o <10 años posmenopausia",
                "Balance beneficio-riesgo favorable. Útero intacto exige progestágeno; preferir estradiol transdérmico ante obesidad, HTA o riesgo trombótico.",
            ),
            (
                "HUESO Y NO THM",
                "Osteoporosis y alternativas sin hormonas",
                "DEXA >=65 años o antes con riesgo; osteoporosis si T-score <=-2.5. Si THM contraindicada: ISRS/IRSN, gabapentina, fezolinetant y hábitos.",
            ),
        ],
        nota="No prescribas estrógenos sistémicos sin progestágeno en útero intacto ni uses hormonales bioidénticos compuestos no regulados.",
    )
    write_clinical_svg(
        "gyo-r2-b4-svg-gineco-infantojuvenil",
        "Ginecología infanto-juvenil esencial",
        "Pubertad Tanner · Vulvovaginitis prepúber · Dismenorrea adolescente · SMA y coagulopatías",
        [
            (
                "PUBERTAD",
                "Tanner normal, precoz (<8) y retrasada (>13)",
                "Telarquia, pubarquia, estirón y menarquia (~2–2.5 años tras telarquia). Precoz central usa análogo GnRH; retrasada pide FSH, edad ósea y cariotipo.",
            ),
            (
                "VULVOVAGINITIS",
                "Niña prepúber: hipoestrogénica e higiene",
                "70–80 % es inespecífica por mucosa delgada y pH alcalino. Sangrado, flujo fétido o refractario exigen descartar cuerpo extraño o violencia sexual.",
            ),
            (
                "DISMENORREA",
                "Primaria (prostaglandinas) vs secundaria",
                "Primera línea: AINE y terapia hormonal. Sin respuesta tras 3–6 meses, sospechar endometriosis (lesiones rojas/claras) u obstrucción mülleriana.",
            ),
            (
                "SANGRADO SMA",
                "Inmadurez del eje y coagulopatía oculta",
                "20 % con SMA (33 % hospitalizadas) tienen coagulopatía (ej. von Willebrand). Pedir hCG, BH y ferritina; priorizar manejo médico conservador.",
            ),
        ],
        nota="En toda adolescente trata el ciclo menstrual como signo vital (ACOG 651) y asegura entrevista confidencial respetuosa.",
    )


def build_lessons() -> list[dict]:
    return [
        # ==================== TEMA 1 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b4-amenorrea-primaria-secundaria",
            "numero": 1,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Amenorrea primaria y secundaria",
            "subtitulo": "Algoritmo diagnóstico por compartimentos I–IV según ASRM 2024, síndrome de Rokitansky frente a Morris, síndrome de Turner y Swyer, insuficiencia ovárica prematura (ESHRE/ASRM/IMS 2024), hiperprolactinemia y amenorrea hipotalámica funcional",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo por compartimentos I–IV, diagnóstico diferencial uterino y gonadal (Rokitansky, Morris, Turner, Swyer, IOP), hiperprolactinemia y eje hipotalámico-tiroideo",
            "preguntaInicial": "Acude una joven de 16 años sin menarquia, con desarrollo mamario Tanner IV, vello púbico y axilar escaso, talla de 1.72 metros y ausencia ecográfica de útero con ovarios no visibles en localización habitual: ¿qué dos entidades encabezan tu diagnóstico diferencial, qué estudios bioquímicos y genéticos las distinguen y qué implicación quirúrgica urgente define el manejo definitivo?",
            "resumen": {
                "intro": "La amenorrea no es un diagnóstico en sí mismo, sino la manifestación cardinal de una interrupción en cualquiera de los cuatro compartimentos del eje reproductivo femenino: tracto de salida uterovaginal, ovario, hipófisis o hipotálamo. El residente de segundo año debe abandonar listas memorísticas desordenadas y aplicar un algoritmo fisiológico riguroso que descarte primero embarazo, ubique anatómica o bioquímicamente la falla y prevenga secuelas graves como osteoporosis precoz, neoplasia gonadal en pacientes con cromosoma Y o daño quiasmático por tumores hipofisarios.",
                "secciones": [
                    {
                        "titulo": "Definiciones operativas y exclusión obligatoria de embarazo",
                        "rotulos": [
                            "Criterios de amenorrea primaria",
                            "Criterios de amenorrea secundaria",
                            "Exclusión universal de gestación",
                            "Evaluación clínica e historia dirigida",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b4-svg-amenorrea-compartimentos",
                            "Clasificación fisiopatológica de la amenorrea en cuatro compartimentos anatómicos y funcionales con pruebas diagnósticas y prioridades terapéuticas.",
                        ),
                        "puntos": [
                            "Según ASRM 2024, la amenorrea primaria se estudia sin menarquia a los 15 años con caracteres sexuales normales, a los 13 sin telarquia, o más de tres años tras la telarquia. Evaluar oportunamente evita diagnósticos tardíos de anomalías obstructivas, hiperandrogenismo congénito o disgenesia gonadal con riesgo tumoral o pérdida ósea precoz.",
                            "La amenorrea secundaria se define como la ausencia de sangrado menstrual durante tres meses consecutivos en ciclos previamente regulares o seis meses en ciclos irregulares. No obstante, ante hiperandrogenismo clínico, galactorrea, cefalea, síntomas tiroideos o pérdida rápida de peso se inicia el estudio sin aguardar plazos arbitrarios.",
                            "La primera regla innegociable en toda paciente en edad reproductiva con amenorrea primaria o secundaria es descartar embarazo con hCG beta sérica o urinaria antes de solicitar perfil hormonal, resonancia o pruebas farmacológicas, evitando así fármacos teratogénicos, intervenciones innecesarias o ansiedad diagnóstica evitable.",
                            "La historia clínica dirigida indaga edad de telarquia y adrenarquia, dolor pélvico cíclico, cirugías uterinas previas, galactorrea, cefalea, alteraciones visuales, cambios bruscos de peso, ejercicio intenso, estrés crónico, fármacos antagonistas dopaminérgicos y antecedentes familiares de menopausia temprana. La exploración documenta talla, peso, índice de masa corporal, estadio de Tanner, estigmas de Turner y permeabilidad vaginal y uterina.",
                        ],
                    },
                    {
                        "titulo": "Compartimento I: tracto de salida, síndrome de Rokitansky y Asherman",
                        "rotulos": [
                            "Agenesia mülleriana (Rokitansky)",
                            "Insensibilidad completa a andrógenos",
                            "Obstrucciones bajas y dolor cíclico",
                            "Síndrome de Asherman adquirido",
                        ],
                        "puntos": [
                            "El síndrome de Mayer-Rokitansky-Küster-Hauser es la segunda causa más frecuente de amenorrea primaria tras la disgenesia gonadal. Corresponde a agenesia uterovaginal congénita 46,XX con ovarios funcionales, testosterona en rango femenino y desarrollo mamario y vello púbico y axilar normales. Cerca de 30 por ciento asocia anomalías renales (agenesia unilateral o riñón pélvico) y defectos vertebrales, exigiendo ultrasonido renal y evaluación esquelética dirigida.",
                            "El síndrome de insensibilidad completa a andrógenos (Morris) imita fenotípicamente a Rokitansky con mamas normales (por aromatización periférica de testosterona a estradiol), vagina corta ciega y ausencia uterina (por secreción fetal de AMH). Sin embargo, el cariotipo es 46,XY, la testosterona sérica está en rango masculino y el vello púbico y axilar es escaso o ausente; las gónadas exigen gonadectomía tras completar la pubertad por riesgo de malignización.",
                            "El himen imperforado, el tabique vaginal transverso y la agenesia cervical cursan con útero y ovarios intactos pero obstrucción al flujo de salida. Clínicamente manifiestan amenorrea primaria acompañada de dolor pélvico cíclico progresivo, masa hipogástrica o abombamiento azulado en el introito por hematocolpos o hematómetra. El diagnóstico temprano con ultrasonido y exploración evita endometriosis secundaria grave por menstruación retrógrada y permite drenaje o reconstrucción quirúrgica oportuna.",
                            "En la amenorrea secundaria de origen uterino destaca el síndrome de Asherman: adherencias intrauterinas cicatriciales usualmente secundarias a legrado uterino instrumentado, aspiración en útero gestante, miomectomía o endometritis tuberculosa o puerperal grave. Se confirma mediante histerosonografía o histeroscopía diagnóstica de consultorio —el estándar de oro— y se trata mediante lisis histeroscópica de adherencias seguida de soporte estrogénico cíclico y barrera intracavitaria para prevenir reestenosis.",
                        ],
                    },
                    {
                        "titulo": "Compartimento II: síndrome de Turner, Swyer e insuficiencia ovárica prematura",
                        "rotulos": [
                            "Síndrome de Turner (45,X y mosaicismos)",
                            "Disgenesia gonadal pura (Swyer 46,XY)",
                            "Diagnóstico actualizado de IOP 2024",
                            "Etiología y reemplazo estrogénico fisiológico",
                        ],
                        "puntos": [
                            "El síndrome de Turner (45,X o mosaicismo) es la causa cromosómica más frecuente de amenorrea primaria hipergonadotrópica. Cursa con talla baja, cuello alado, tórax en escudo, cúbito valgo, linfedema neonatal y gónadas en estría. El consenso internacional Gravholt 2024 exige búsqueda dirigida de coartación y válvula aórtica bicúspide, dilatación de raíz aórtica, anomalías renales, hipotiroidismo autoinmune, enfermedad celíaca, hipoacusia y detección de secuencias del cromosoma Y mediante técnicas moleculares, pues su presencia obliga a gonadectomía profiláctica.",
                            "La disgenesia gonadal pura 46,XY o síndrome de Swyer presenta fenotipo femenino infantil con talla normal o alta, amenorrea primaria hipergonadotrópica y útero conservado porque las gónadas en estría no produjeron hormona antimülleriana ni testosterona en la vida fetal. Al conllevar un riesgo elevado de gonadoblastoma y disgerminoma desde edades tempranas, requiere gonadectomía bilateral laparoscópica apenas se confirma el diagnóstico, seguida de inducción puberal estrogénica y progestágeno para proteger el útero.",
                            "La insuficiencia ovárica prematura (IOP) afecta a 3.5–3.7 por ciento antes de los 40 años. La guía ESHRE, ASRM, CREWHiRL e IMS 2024 permite diagnosticarla con una única FSH mayor a 25 UI/L y cuatro o más meses de oligo/amenorrea ante cuadro típico, repitiendo a las cuatro semanas solo en valores límite.",
                            "Confirmada la IOP se solicitan cariotipo, premutación FMR1 (X frágil), anticuerpos anti-21-hidroxilasa y anti-TPO, y densitometría basal. Se mantiene estradiol transdérmico más progesterona micronizada hasta los 50–51 años. Como 5 a 10 por ciento ovula espontáneamente, requiere anticoncepción si no busca embarazo.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 32 años consulta por cinco meses de amenorrea y bochornos; trae FSH sérica única de 48 UI/L, hCG negativa, prolactina y TSH normales. ¿Cómo interpretas el caso según la guía ESHRE/ASRM/IMS 2024 y qué estudios etiológicos solicitas?",
                            "respuesta": "Cumple diagnóstico de insuficiencia ovárica prematura al combinar edad <40 años, >=4 meses de amenorrea, clínica típica y FSH >25 UI/L. Solicita cariotipo, premutación FMR1, anticuerpos anti-21-hidroxilasa y anti-TPO, densitometría ósea e inicia terapia hormonal fisiológica.",
                        },
                    },
                    {
                        "titulo": "Compartimento III: hiperprolactinemia, prolactinoma y patología selar",
                        "rotulos": [
                            "Confirmación analítica y causas secundarias",
                            "Imagen hipofisaria y riesgo quiasmático",
                            "Agonistas dopaminérgicos de elección",
                            "Síndrome de Sheehan y lesiones selares",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Integración del eje hipotálamo-hipófisis y valoración de patología selar, hiperprolactinemia e insuficiencia adrenal autoinmune asociada a amenorrea.",
                        ),
                        "puntos": [
                            "La hiperprolactinemia inhibe la pulsatilidad hipotalámica de hormona liberadora de gonadotropinas (GnRH), generando hipogonadismo hipogonadotrópico con oligomenorrea o amenorrea y, en ocasiones, galactorrea. Antes de ordenar estudios de imagen debe repetirse una muestra matutina en ayuno y reposo, excluyendo embarazo, hipotiroidismo primario (la tirotropina elevada y la TRH estimulan prolactina), insuficiencia renal crónica, estímulo torácico, macroprolactinemia y fármacos como antipsicóticos, metoclopramida, verapamilo o inhibidores de recaptura de serotonina.",
                            "Si la hiperprolactinemia persiste sin fármacos ni causas metabólicas, se pide resonancia hipofisaria contrastada para diferenciar microadenoma (<10 mm) de macroadenoma (>=10 mm). Todo macroadenoma exige campimetría visual por riesgo quiasmático y evaluación de los ejes corticotropo, tirotropo y somatotropo.",
                            "La cabergolina (agonista D2 selectivo) es primera línea por mayor normalización de prolactina, reducción tumoral y mejor tolerancia que bromocriptina. Ante deseo gestacional se individualiza el ajuste según tamaño tumoral; la cirugía transesfenoidal se reserva para resistencia, intolerancia o déficit visual progresivo.",
                            "Entre las causas destructivas hipofisarias en obstetricia sobresale el síndrome de Sheehan, originado por necrosis isquémica hipofisaria tras hemorragia obstétrica masiva con hipotensión sostenida. Su presentación clásica combina agalactia en el puerperio inmediato seguida de amenorrea secundaria persistente, hipotiroidismo central, insuficiencia suprarrenal potencialmente mortal y pérdida de vello axilar y púbico, requiriendo reemplazo secuencial iniciando siempre con hidrocortisona antes que levotiroxina.",
                        ],
                    },
                    {
                        "titulo": "Compartimento IV: amenorrea hipotalámica funcional y disfunción tiroidea",
                        "rotulos": [
                            "Amenorrea hipotalámica funcional (AHF)",
                            "Síndrome de Kallmann y causas orgánicas",
                            "Disfunción tiroidea e impacto reproductivo",
                            "Restauración energética y salud ósea",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-tiroides-eje",
                            "Relevancia de la tirotropina (TSH) y hormonas tiroideas en el estudio inicial de la amenorrea primaria y secundaria por su vínculo con prolactina y ovulación.",
                        ),
                        "puntos": [
                            "La amenorrea hipotalámica funcional constituye un diagnóstico de exclusión secundario a déficit energético relativo, pérdida rápida de peso, trastornos de la conducta alimentaria, ejercicio de alto rendimiento o estrés crónico. Cursa con supresión de pulsos de GnRH, hormonas FSH y luteinizante (LH) bajas o inapropiadamente normales, estradiol bajo, prolactina normal y resonancia cerebral normal; su riesgo silencioso principal es la osteopenia y osteoporosis irreversible en plena adolescencia o juventud.",
                            "Entre las causas genéticas hipotalámicas resalta el síndrome de Kallmann, caracterizado por hipogonadismo hipogonadotrópico congénito asociado a anosmia o hiposmia por migración embrionaria defectuosa de neuronas productoras de GnRH y del bulbo olfatorio. La exploración olfatoria dirigida, el antecedente familiar y la resonancia magnética de bulbos olfatorios orientan el diagnóstico y permiten diferenciarlo de un retraso constitucional de la pubertad o de lesiones expansivas supraselares como el craneofaringioma.",
                            "Tanto el hipotiroidismo como el hipertiroidismo alteran la secreción pulsátil de gonadotropinas, la síntesis de globulina fijadora de hormonas sexuales (SHBG) y la retroalimentación estrogénica. En particular, el hipotiroidismo primario franco puede inducir hiperprolactinemia secundaria e hiperplasia hipofisaria reversible con levotiroxina que nunca debe confundirse con un tumor quirúrgico; por ello, la medición basal de TSH forma parte obligatoria de todo protocolo inicial de amenorrea.",
                            "El pilar terapéutico en la amenorrea hipotalámica funcional consiste en restaurar el balance energético positivo, moderar el volumen de entrenamiento, atender el componente psicológico y alcanzar peso corporal saludable. Si tras seis a doce meses persiste hipoestrogenismo, se prefiere estradiol transdérmico con progestágeno cíclico (no anticonceptivos orales combinados, pues estos inducen sangrado ficticio sin corregir de forma óptima la densidad mineral ósea ni permiten evaluar recuperación espontánea).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una corredora de fondo de 21 años con IMC de 17.5 kg/m² lleva ocho meses sin menstruar. Tiene hCG, TSH y prolactina normales, FSH de 3.2 UI/L, LH de 1.8 UI/L y estradiol de 18 pg/mL. ¿Por qué NO debes prescribir anticonceptivos orales combinados como tratamiento óseo principal?",
                            "respuesta": "Padece amenorrea hipotalámica funcional. Los anticonceptivos orales suprimen el factor de crecimiento similar a insulina (IGF-1), no protegen de forma óptima la masa ósea y enmascaran la recuperación menstrual. Prioriza nutrición, ajuste del ejercicio y, si persiste, estradiol transdérmico con progestágeno cíclico.",
                        },
                    },
                    {
                        "titulo": "Algoritmo bioquímico escalonado y manejo hormonal a largo plazo",
                        "rotulos": [
                            "Panel hormonal inicial obligatorio",
                            "Papel actual de pruebas de reto hormonal",
                            "Interpretación integrada del eje",
                            "Objetivos de manejo y referencia oportuna",
                        ],
                        "puntos": [
                            "En toda paciente no embarazada con amenorrea secundaria o primaria con desarrollo puberal, el panel inicial eficiente incluye TSH, prolactina y FSH sérica (con estradiol simultáneo y LH según contexto clínico). Con tres pruebas accesibles más ultrasonido pélvico se clasifica la mayoría de los casos en hipogonadismo hipergonadotrópico (FSH alta), hiperprolactinemia, tiroidopatía, anovulación crónica eugonadotrópica (como SOP) o hipogonadismo hipogonadotrópico (FSH y estradiol bajos o normales-bajos).",
                            "Las pruebas clásicas de reto con progestágeno (medroxiprogesterona) y secuencial de estrógeno más progestágeno ayudan a inferir estado estrogénico e integridad endometrial, pero ASRM 2024 advierte sus tasas considerables de falsos positivos y falsos negativos. Un sangrado por deprivación no excluye síndrome de ovario poliquístico ni hiperprolactinemia leve, y la ausencia de sangrado con progestágeno ocurre tanto en hipoestrogenismo severo como en síndrome de Asherman; por ello nunca reemplazan al perfil hormonal directo.",
                            "La integración clínica evita errores graves de clasificación: una FSH discretamente normal no descarta falla hipotalámica ni hipofisaria cuando el estradiol está francamente suprimido (<20–30 pg/mL). Asimismo, en amenorrea primaria sin útero el cariotipo y la testosterona total sérica discriminan inmediatamente Rokitansky (46,XX, testosterona femenina) de Morris (46,XY, testosterona masculina), mientras que en amenorrea primaria con útero y FSH alta el cariotipo separa Turner (45,X) de Swyer (46,XY).",
                            "Más allá de restaurar el sangrado, los objetivos del residente incluyen proteger la densidad mineral ósea con estrógeno adecuado en estados hipoestrogénicos, prevenir hiperplasia endometrial en anovulación crónica (como SOP), preservar o planificar fertilidad futura (incluida ovodonación en IOP o disgenesia con útero intacto), vigilar salud cardiovascular y salud mental, y referir oportunamente a endocrinología reproductiva, genética, cardiología o neurocirugía según el compartimento afectado.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 29 años presenta amenorrea secundaria tras legrado uterino por aborto diferido hace siete meses. TSH, prolactina, FSH y estradiol son normales, y no sangra tras ciclo secuencial de estrógenos conjugados más progestágeno. ¿Cuál es el diagnóstico y el estándar de oro diagnóstico-terapéutico?",
                            "respuesta": "Síndrome de Asherman (compartimento I). La ausencia de sangrado tras estímulo estrógeno-progestágeno con eje hormonal normal indica daño endometrial; el estándar de oro es la histeroscopía diagnóstica y operatoria para lisis de adherencias.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Diagnóstico diferencial clave en amenorrea primaria sin útero o con FSH elevada",
                    "columnas": ["Entidad", "Cariotipo / Hormonas", "Útero y vello", "Prioridad clínica"],
                    "filas": [
                        ["Rokitansky (MRKH)", "46,XX; T femenina; FSH normal", "Sin útero; vello normal", "Ultrasonido renal/óseo; neovagina cuando desee"],
                        ["Morris (CAIS)", "46,XY; T masculina; FSH N/↑", "Sin útero; vello escaso", "Gonadectomía pospuberal + estrógenos"],
                        ["Turner", "45,X / mosaicismo; FSH ↑↑", "Útero presente; infantil", "Eco/RM aórtica, descartar Y, GH/THM"],
                        ["Swyer", "46,XY; T femenina; FSH ↑↑", "Útero presente; infantil", "Gonadectomía inmediata al diagnóstico"],
                        ["IOP espontánea", "46,XX; FSH >25 UI/L (<40 a)", "Útero presente", "FMR1, anti-21-OH, THM hasta ~50 años"],
                    ],
                },
                "banderas_rojas": [
                    "Iniciar estudio hormonal, resonancia magnética o terapia de reto sin haber descartado embarazo primero mediante hCG beta.",
                    "Retrasar la gonadectomía bilateral en una paciente con síndrome de Swyer (46,XY) o mosaicismo de Turner con material del cromosoma Y.",
                    "Tratar como tumor hipofisario primario una hiperprolactinemia secundaria a hipotiroidismo grave o a fármacos dopaminérgicos sin evaluarlos.",
                    "Dejar sin reemplazo estrogénico fisiológico a una mujer con insuficiencia ovárica prematura o amenorrea hipotalámica persistente por riesgo de osteoporosis precoz.",
                    "Pasar por alto defectos campimétricos visuales, cefalea progresiva o insuficiencia suprarrenal oculta en macroadenomas selares o síndrome de Sheehan.",
                ],
                "perlas": [
                    "Toda amenorrea primaria o secundaria empieza con una prueba de embarazo negativa; sin este paso ningún algoritmo es seguro.",
                    "Rokitansky (46,XX) y Morris (46,XY) comparten ausencia uterina y mamas normales, pero el vello púbico y la testosterona sérica los separan de inmediato.",
                    "Según ESHRE/ASRM/IMS 2024, una sola FSH >25 UI/L con cuatro o más meses de amenorrea antes de los 40 años confirma IOP si el cuadro es claro.",
                    "Cabergolina supera a bromocriptina como primera línea en prolactinoma por mayor normalización de prolactina y mejor perfil de tolerancia.",
                    "En amenorrea hipotalámica funcional el eje responde a recuperación energética y estradiol transdérmico, no a anticonceptivos orales combinados.",
                    "La ausencia de sangrado tras prueba secuencial de estrógeno más progestágeno con eje hormonal intacto sugiere adherencias uterinas tipo Asherman.",
                ],
            },
            "guion": {
                "entrada": "Comenzamos el bloque cuatro de Ginecología y Obstetricia R2 con Endocrinología Reproductiva. Dominar la amenorrea por compartimentos te permitirá llegar a diagnósticos precisos desde la primera consulta sin solicitar baterías caóticas ni omitir riesgos graves.",
                "puentes": [
                    "Fijemos primero los umbrales de amenorrea primaria y secundaria según ASRM 2024 y la regla absoluta de descartar embarazo antes de avanzar.",
                    "Revisemos el compartimento uno para diferenciar Rokitansky de Morris, detectar obstrucciones bajas y reconocer el síndrome de Asherman.",
                    "Pasemos al compartimento ovárico: síndrome de Turner, Swyer y los criterios actualizados 2024 de insuficiencia ovárica prematura.",
                    "Subamos a la hipófisis para estudiar hiperprolactinemia, macroprolactinomas, cabergolina y síndrome de Sheehan.",
                    "Abordemos ahora el hipotálamo funcional, el síndrome de Kallmann y el papel obligatorio de la tiroides en toda amenorrea.",
                    "Cerremos integrando el panel bioquímico escalonado y las metas de protección ósea y hormonal a largo plazo.",
                ],
                "cierre": "Cuando ordenas la amenorrea por compartimentos, cada hallazgo físico y bioquímico encaja en su sitio: descarta embarazo, protege hueso, busca el cromosoma Y cuando corresponda y trata la causa de raíz.",
            },
            "tarjetas": [
                card("¿A qué edad y con qué características puberales se inicia estudio de amenorrea primaria según ASRM 2024?", "A los 15 años sin menarquia con caracteres sexuales secundarios normales, a los 13 años sin desarrollo puberal (telarquia) o más de 3 años tras la telarquia."),
                card("¿Qué duración define amenorrea secundaria en ciclos previamente regulares frente a irregulares?", "Tres meses o más consecutivos sin menstruación en ciclos previamente regulares, o seis meses o más en mujeres con ciclos previamente irregulares."),
                card("¿Qué rasgo clínico y bioquímico diferencia al síndrome de Rokitansky del síndrome de insensibilidad completa a andrógenos?", "Rokitansky es 46,XX con vello púbico y axilar normal y testosterona femenina; Morris es 46,XY con vello escaso o ausente y testosterona en rango masculino."),
                card("¿Qué porcentaje aproximado de pacientes con agenesia mülleriana (Rokitansky) asocia malformaciones renales?", "Aproximadamente 30 por ciento presenta anomalías renales (agenesia unilateral o riñón pélvico), además de posibles defectos esqueléticos vertebrales."),
                card("¿Por qué el síndrome de Swyer (46,XY) exige gonadectomía bilateral al momento del diagnóstico?", "Por el elevado riesgo de transformación neoplásica (gonadoblastoma y disgerminoma) en las gónadas en estría portadoras de cromosoma Y, aunque el útero esté presente."),
                card("¿Qué actualización introdujo la guía ESHRE/ASRM/IMS 2024 sobre la confirmación bioquímica de la IOP?", "Permite confirmar insuficiencia ovárica prematura (<40 años) con una sola FSH elevada (>25 UI/L) si hay >=4 meses de oligo/amenorrea y cuadro clínico típico."),
                card("¿Qué estudios genéticos y autoinmunes se solicitan tras diagnosticar IOP espontánea?", "Cariotipo (descartar Turner o cromosoma Y), premutación del gen FMR1 (X frágil), anticuerpos anti-21-hidroxilasa y antitiroperoxidasa, además de densitometría ósea."),
                card("¿Hasta qué edad aproximada debe mantenerse la terapia hormonal fisiológica en una mujer con IOP?", "Al menos hasta la edad promedio de la menopausia natural (alrededor de los 50 a 51 años) para proteger hueso, corazón y calidad de vida."),
                card("¿Cuál es el fármaco de primera línea en hiperprolactinemia tumoral y por qué se prefiere sobre bromocriptina?", "La cabergolina (agonista D2 selectivo), porque logra mayor normalización de prolactina, mayor reducción tumoral y menos efectos adversos gastrointestinales."),
                card("¿Qué antecedente obstétrico y tríada clínica clásica orientan hacia síndrome de Sheehan?", "Hemorragia obstétrica masiva con choque, seguida de imposibilidad para lactar (agalactia), amenorrea secundaria persistente y déficit de otros ejes hipofisarios."),
                card("¿Qué hallazgo neurológico acompañante distingue clásicamente al síndrome de Kallmann de la amenorrea hipotalámica funcional?", "Anosmia o hiposmia por migración embrionaria alterada de las neuronas productoras de GnRH y del bulbo olfatorio en el síndrome de Kallmann."),
                card("¿Qué estrategia hormonal se prefiere si la amenorrea hipotalámica funcional persiste pese a cambios nutricionales y por qué se evitan AOC para hueso?", "Estradiol transdérmico con progestágeno cíclico; los anticonceptivos orales suprimen IGF-1, no optimizan la densidad ósea y enmascaran el retorno espontáneo del ciclo."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una joven de 16 años consulta por ausencia de menarquia. Presenta talla de 1.71 m, mamas Tanner IV, vello púbico y axilar prácticamente ausente, vagina corta en fondo ciego y ausencia uterina por ultrasonido. ¿Qué hallazgo confirma el diagnóstico más probable?",
                    [
                        ("Cariotipo 46,XX con testosterona sérica femenina y malformación renal unilateral", False, "Ese perfil corresponde a síndrome de Rokitansky, que cursa con vello púbico y axilar normal."),
                        ("Cariotipo 46,XY con testosterona sérica en rango masculino (insensibilidad completa a andrógenos)", True, "Exacto: las mamas se desarrollan por aromatización de testosterona a estradiol, la ausencia uterina responde a hormona antimülleriana y la falta de vello refleja resistencia androgénica."),
                        ("Cariotipo 45,X con FSH muy elevada y útero infantil conservado", False, "Ese cuadro define síndrome de Turner, que además cursa con talla baja y útero presente."),
                        ("FSH elevada con ausencia de telarquia por síndrome de Swyer", False, "El síndrome de Swyer conserva útero y carece de desarrollo mamario espontáneo."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 17 años sin menarquia mide 1.44 m, tiene cuello alado, tórax en escudo, mamas Tanner I y FSH de 62 UI/L con útero pequeño presente. Además de estudiar aorta, riñones y tiroides, ¿qué determinación genética adicional es indispensable?",
                    [
                        ("Descartar únicamente mutación BRCA1 para planear seguimiento mamario", False, "No guarda relación con la disgenesia gonadal hipergonadotrópica en Turner."),
                        ("Confirmar ausencia de material del cromosoma Y mediante búsqueda molecular (SRY/FISH) para prevenir gonadoblastoma", True, "Correcto: el consenso Gravholt 2024 indica descartar secuencias del cromosoma Y porque su presencia en mosaicismo eleva el riesgo tumoral gonadal y obliga a gonadectomía."),
                        ("Solicitar únicamente resonancia de hipófisis por sospecha de prolactinoma infantil", False, "La FSH francamente elevada sitúa el problema en el compartimento II (ovario), no en la hipófisis."),
                        ("Medir exclusivamente progesterona en fase lútea para confirmar anovulación", False, "Resulta irrelevante en una adolescente sin telarquia ni menarquia con falla ovárica primaria."),
                    ],
                ),
                preg(
                    3,
                    "Acude una mujer de 34 años con cinco meses de amenorrea secundaria, bochornos y sequedad vaginal. La hCG beta es negativa, TSH y prolactina son normales, y trae una FSH única de 42 UI/L con estradiol de 19 pg/mL. Según ESHRE/ASRM/IMS 2024, ¿cuál afirmación es correcta?",
                    [
                        ("Debe negarse el diagnóstico hasta cumplir dos años de amenorrea después de los 45 años", False, "La IOP ocurre antes de los 40 años y se confirma con cuatro o más meses de oligo/amenorrea."),
                        ("No requiere terapia hormonal porque antes de los 40 años los estrógenos están contraindicados", False, "Todo lo contrario: en IOP la terapia hormonal fisiológica es indicación estándar al menos hasta los 50–51 años."),
                        ("Tiene insuficiencia ovárica prematura confirmable con esa FSH única; debe iniciarse reemplazo hormonal y aconsejar anticoncepción si no desea embarazo", True, "Exacto: en 2024 se permite confirmar con una FSH >25 UI/L ante clínica clara, y entre 5 y 10 % ovulan espontáneamente de forma impredecible."),
                        ("Debe suspenderse cualquier seguimiento óseo porque los ovarios se recuperarán en un mes", False, "El riesgo de pérdida ósea y cardiovascular acelerada es elevado sin terapia sustitutiva."),
                    ],
                ),
                preg(
                    4,
                    "Una paciente de 27 años consulta por amenorrea de seis meses y galactorrea bilateral. Está tomando risperidona desde hace un año y trae prolactina matutina de 78 ng/mL con hCG negativa. ¿Cuál es el paso diagnóstico prioritario?",
                    [
                        ("Indicar cirugía transesfenoidal urgente antes de cualquier otro estudio", False, "La cirugía no es primera línea ni está indicada sin causa orgánica confirmada y déficit visual."),
                        ("Prescribir estradiol oral a dosis altas sin investigar la causa de la hiperprolactinemia", False, "No corrige la hiperprolactinemia ni descarta hipotiroidismo o tumor selar."),
                        ("Repetir muestra en reposo, medir TSH para descartar hipotiroidismo y coordinar con psiquiatría ajuste farmacológico antes de atribuirlo solo a prolactinoma", True, "Correcto: antipsicóticos bloqueadores D2 e hipotiroidismo primario son causas frecuentes de hiperprolactinemia secundaria que deben aclararse antes de intervenir."),
                        ("Solicitar inmediatamente histeroscopía para descartar síndrome de Asherman", False, "La galactorrea e hiperprolactinemia orientan claramente al compartimento III, no al útero."),
                    ],
                ),
                preg(
                    5,
                    "Una adolescente de 15 años acude por amenorrea primaria y dolor pélvico cíclico intenso cada cuatro semanas que se ha agravado durante el último año. Tiene desarrollo mamario y vello púbico Tanner IV; al examen externo se observa abombamiento violáceo tenso en el introito vaginal. ¿Cuál es el diagnóstico?",
                    [
                        ("Agenesia mülleriana completa (Rokitansky)", False, "En Rokitansky no existe útero ni hematocolpos ni dolor cíclico obstructivo."),
                        ("Insensibilidad completa a andrógenos", False, "No presenta útero ni menstruación retrógrada ni abombamiento violáceo por hematocolpos."),
                        ("Amenorrea hipotalámica funcional por ejercicio", False, "Cursa con hipoestrogenismo y sin obstrucción ni hematocolpos palpable."),
                        ("Himen imperforado con hematocolpos (obstrucción de compartimento I)", True, "Exacto: caracteres sexuales normales, dolor cíclico mensual y masa azulada en introito son la presentación clásica del himen imperforado."),
                    ],
                ),
                preg(
                    6,
                    "En una mujer con amenorrea secundaria de un año secundaria a dieta restrictiva y entrenamiento de maratón, los laboratorios muestran hCG, TSH y prolactina normales, FSH de 3.0 UI/L, LH de 1.6 UI/L y estradiol de 17 pg/mL. ¿Qué estrategia protege mejor su salud ósea si no recupera ciclos con nutrición tras 9 meses?",
                    [
                        ("Estradiol transdérmico continuo asociado a progestágeno cíclico mientras continúa rehabilitación energética", True, "Correcto: el estradiol transdérmico evita el primer paso hepático, no suprime IGF-1 y ofrece mejor protección de densidad mineral ósea que los anticonceptivos orales."),
                        ("Anticonceptivos orales combinados de 50 mcg exclusivamente como reemplazo óseo definitivo", False, "Las dosis altas de estrógeno oral no optimizan la masa ósea y enmascaran la recuperación espontánea del eje."),
                        ("Análogo de GnRH de depósito mensual para inducir menopausia médica", False, "Agravaría catastróficamente el hipoestrogenismo y la pérdida mineral ósea."),
                        ("Cabergolina empírica pese a prolactina normal", False, "Carece de indicación con prolactina normal y eje hipotalámico funcional."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente de 31 años tuvo hemorragia obstétrica grave hace diez meses durante una cesárea complicada con choque hipovolémico. Refiere incapacidad absoluta para lactar, amenorrea persistente, intolerancia al frío y fatiga extrema. ¿Cuál es el error terapéutico más peligroso en su manejo inicial?",
                    [
                        ("Evaluar cortisol matutino, ACTH, TSH, T4 libre, prolactina y resonancia selar", False, "Ese abordaje integral diagnostica panhipopituitarismo por síndrome de Sheehan."),
                        ("Iniciar levotiroxina antes de evaluar y reponer la deficiencia de cortisol (insuficiencia suprarrenal)", True, "Correcto: reponer hormona tiroidea en insuficiencia suprarrenal no tratada puede precipitar una crisis adrenal aguda potencialmente letal; siempre se inicia hidrocortisona primero."),
                        ("Indicar reemplazo hormonal estrógeno-progestágeno una vez estabilizados cortisol y tiroides", False, "La terapia hormonal posterior protege hueso y bienestar en edad reproductiva."),
                        ("Brindar asesoramiento endocrinológico continuo a largo plazo", False, "Indispensable en pacientes con panhipopituitarismo."),
                    ],
                ),
                preg(
                    8,
                    "Según la actualización ASRM 2024 sobre evaluación de la amenorrea, ¿cuál es una limitación importante de las pruebas de reto con progestágeno aislado?",
                    [
                        ("Sustituyen con 100 % de exactitud al cariotipo y a la prolactina sérica", False, "Nunca sustituyen al perfil bioquímico ni genético directo."),
                        ("Están absolutamente contraindicadas incluso si la prueba de embarazo es negativa", False, "No están absolutamente contraindicadas, sino que su interpretación tiene limitaciones."),
                        ("Presentan falsos positivos y negativos frecuentes y no excluyen entidades endocrinas como hiperprolactinemia leve o SOP", True, "Exacto: por ello se prefiere la evaluación bioquímica directa (TSH, PRL, FSH y estradiol) complementada con ultrasonido."),
                        ("Permiten diagnosticar con certeza un macroadenoma hipofisario sin resonancia magnética", False, "No evalúan anatomía selar ni riesgo quiasmático."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Amenorrea secundaria e hipoestrogenismo en mujer joven",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude una mujer de 30 años por ausencia de menstruación de seis meses, bochornos nocturnos leves y antecedente de ciclos previos regulares. Niega cirugías uterinas, fármacos dopaminérgicos y ejercicio extremo. ¿Qué estudio debes ordenar primero en el consultorio antes de cualquier terapia?",
                        "opciones": [
                            {"t": "Prescribir cabergolina empírica para estimular el retorno menstrual", "ok": False, "ir": "n1", "fb": "Nunca se inicia agonista dopaminérgico sin confirmar embarazo negativo ni documentar hiperprolactinemia."},
                            {"t": "Prueba de embarazo (hCG beta) seguida de TSH, prolactina, FSH y estradiol basales", "ok": True, "ir": "n2", "fb": "Excelente inicio: descartas gestación y clasificas el compartimento afectado con el panel mínimo eficiente."},
                            {"t": "Solicitar histeroscopía quirúrgica inmediata para descartar adherencias intrauterinas", "ok": False, "ir": "n1", "fb": "No hay antecedente de instrumentación uterina y primero debes descartar embarazo y estudiar el eje hormonal."},
                        ],
                    },
                    "n2": {
                        "texto": "Los resultados reportan hCG beta negativa, TSH 1.9 mUI/L, prolactina 12 ng/mL, FSH 54 UI/L y estradiol 16 pg/mL. El ultrasonido pélvico muestra útero normal de 6.2 cm con endometrio lineal de 2 mm y ovarios pequeños sin folículos antrales. ¿Cuál es el diagnóstico y qué estudios complementarios corresponden?",
                        "opciones": [
                            {"t": "Amenorrea hipotalámica funcional; indicar dieta hipercalórica únicamente", "ok": False, "ir": "n2", "fb": "La FSH de 54 UI/L descarta hipogonadotropismo hipotalámico y sitúa la falla en el compartimento ovárico."},
                            {"t": "Insuficiencia ovárica prematura (IOP); solicitar cariotipo, premutación FMR1, anti-21-hidroxilasa, anti-TPO y densitometría ósea", "ok": True, "ir": "n3", "fb": "Exacto: aplicaste la guía ESHRE/ASRM/IMS 2024 y completas el tamizaje genético, autoinmune y óseo obligatorio."},
                            {"t": "Síndrome de ovario poliquístico; iniciar metformina y dieta baja en carbohidratos", "ok": False, "ir": "n2", "fb": "Los ovarios pequeños sin folículos y la FSH posmenopáusica contradicen por completo el diagnóstico de SOP."},
                        ],
                    },
                    "n3": {
                        "texto": "La paciente pregunta si debe tomar hormonas durante muchos años y si ya puede dejar de cuidarse para no embarazarse. ¿Cuál es el plan integral correcto?",
                        "opciones": [
                            {"t": "Indicar que nunca necesitará estrógenos ni anticoncepción porque su esterilidad es absoluta", "ok": False, "ir": "n3", "fb": "Error doble: queda desprotegida frente a osteoporosis y hasta 5–10 % de mujeres con IOP ovulan de manera intermitente."},
                            {"t": "Iniciar terapia hormonal fisiológica (estradiol transdérmico más progesterona micronizada) al menos hasta ~50 años, consejería sobre riesgo cardiovascular/óseo y anticoncepción si no desea gestación", "ok": True, "ir": "fin", "fb": "Dominaste el tema: integraste diagnóstico actualizado, tamizaje etiológico, protección sistémica y consejería reproductiva empática."},
                            {"t": "Indicar histerectomía profiláctica para evitar cáncer endometrial futuro", "ok": False, "ir": "n3", "fb": "No existe indicación alguna de cirugía en una IOP espontánea con útero normal."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje clínico de la amenorrea primaria y secundaria: algoritmo por compartimentos, diagnósticos diferenciales uterinos y gonadales, hiperprolactinemia, eje tiroideo-hipotalámico e insuficiencia ovárica prematura.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASRM Practice Committee — Current Evaluation of Amenorrhea", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/38456861/"},
                {"nombre": "ESHRE / ASRM / CREWHiRL / IMS — Premature Ovarian Insufficiency Guideline", "anio": 2024, "url": "https://pubmed.ncbi.nlm.nih.gov/39660328/"},
                {"nombre": "International Turner Syndrome Consensus Group (Gravholt et al.) — Clinical Practice Guidelines", "anio": 2024, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11759048/"},
                {"nombre": "Endocrine Society — Diagnosis and Treatment of Hyperprolactinemia", "anio": 2011, "url": "https://www.endocrine.org/clinical-practice-guidelines"},
                {"nombre": "StatPearls — Primary Amenorrhea", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK554469/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 2 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b4-sindrome-ovario-poliquistico",
            "numero": 2,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Síndrome de ovario poliquístico (SOP)",
            "subtitulo": "Fisiopatología neuroendocrina y metabólica, criterios de Rotterdam actualizados por la guía internacional Monash/ESHRE/ASRM 2023, papel de la AMH y particularidades en adolescentes, exclusión de imitadores, tamizaje cardiometabólico y manejo reproductivo con letrozol",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Eje LH/GnRH e hiperinsulinemia, criterios de Rotterdam 2023 (adultas vs adolescentes), exclusión de HSC no clásica y tumores, riesgo metabólico y manejo con AOC, metformina y letrozol",
            "preguntaInicial": "Atiendes a una mujer de 24 años con ciclos menstruales cada 60 a 90 días, acné inflamatorio persistente e hirsutismo en mentón y línea alba; trae un ultrasonido pélvico antiguo reportado como normal y pregunta si eso descarta síndrome de ovario poliquístico: ¿necesita morfología poliquística para confirmar el diagnóstico, qué imitadores debes descartar antes de concluir y qué tamizaje metabólico es obligatorio hoy?",
            "resumen": {
                "intro": "El síndrome de ovario poliquístico (SOP) es la endocrinopatía reproductiva más prevalente en mujeres en edad fértil, afectando entre 8 y 13 por ciento de la población. Reducirlo a «quistes en los ovarios» constituye un error conceptual grave que retrasa diagnósticos y deja sin vigilancia riesgos metabólicos, cardiovasculares, endometriales y psicológicos. La guía internacional basada en evidencia Monash/ESHRE/ASRM 2023 ofrece criterios diferenciados para adultas y adolescentes, integra la hormona antimülleriana y consolida al letrozol como primera línea en fertilidad.",
                "secciones": [
                    {
                        "titulo": "Fisiopatología neuroendocrina, hiperandrogenismo y resistencia a la insulina",
                        "rotulos": [
                            "Pulsatilidad acelerada de GnRH y LH",
                            "Hiperinsulinemia y supresión de SHBG",
                            "Arresto folicular y exceso de AMH",
                            "Retroalimentación en tejido adiposo",
                        ],
                        "puntos": [
                            "El SOP responde a una interacción poligénica y ambiental marcada por pulsos acelerados de GnRH y elevación relativa de hormona luteinizante (LH) sobre hormona foliculoestimulante (FSH). El exceso de LH sobreestimula las células de la teca ovárica para sintetizar andrógenos, mientras el déficit relativo de FSH frena la aromatización granulosa adecuada hacia estradiol y bloquea la selección del folículo dominante.",
                            "Entre 50 y 70 por ciento de las pacientes presentan resistencia intrínseca a la insulina, incluso en mujeres delgadas, amplificada por la adiposidad visceral. La hiperinsulinemia compensatoria actúa sinérgicamente con la LH estimulando la esteroidogénesis androgénica ovárica y suprarrenal, y al mismo tiempo suprime la síntesis hepática de SHBG, elevando directamente la fracción libre y biológicamente activa de testosterona circulante.",
                            "El acúmulo de múltiples folículos antrales pequeños (de 2 a 9 milímetros) incrementa la producción de hormona antimülleriana (AMH) por las células de la granulosa. Esta AMH elevada reduce adicionalmente la sensibilidad folicular a la FSH y perpetúa la anovulación crónica, explicando por qué el ovario luce multifolicular —nunca con quistes verdaderos neoplásicos— y por qué los ciclos se prolongan.",
                            "El tejido adiposo visceral aromatiza andrógenos hacia estrona de manera continua y acíclica, generando estimulación estrogénica persistente sobre el endometrio sin oposición de progesterona ovulatoria. Este microambiente explica el riesgo incrementado de sangrado uterino anormal, hiperplasia endometrial y carcinoma endometrial tipo endometrioide en pacientes sin protección progestágena periódica, además de inflamación sistémica crónica de bajo grado.",
                        ],
                    },
                    {
                        "titulo": "Criterios de Rotterdam actualizados (guía internacional 2023) y fenotipos",
                        "rotulos": [
                            "Regla diagnóstica de dos de tres criterios",
                            "Morfología poliquística y nueva función de AMH",
                            "Hiperandrogenismo clínico y bioquímico",
                            "Cuatro fenotipos y gradiente metabólico",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b4-svg-sop-rotterdam",
                            "Algoritmo actualizado Rotterdam 2023 para síndrome de ovario poliquístico: criterios diagnósticos, exclusiones obligatorias, vigilancia metabólica y manejo integral.",
                        ),
                        "puntos": [
                            "En mujeres adultas, el diagnóstico requiere cumplir al menos dos de los tres criterios de Rotterdam tras haber excluido diagnósticos diferenciales: disfunción ovulatoria (oligoamenorrea o ciclos menores de 21 días o mayores de 35 días), hiperandrogenismo clínico o bioquímico, y morfología ovárica poliquística por imagen. Por tanto, un ultrasonido ovárico completamente normal jamás descarta el síndrome si coexisten ciclos irregulares e hiperandrogenismo.",
                            "Con transductores transvaginales de alta frecuencia (8 MHz o más), la morfología ovárica poliquística se define por 20 o más folículos antrales de 2 a 9 milímetros en al menos un ovario o un volumen ovárico igual o mayor a 10 mililitros sin cuerpo lúteo ni quiste dominante. Como actualización mayor en 2023, la hormona antimülleriana sérica elevada puede emplearse como alternativa al ultrasonido exclusivamente en mujeres adultas, nunca como prueba aislada.",
                            "El hiperandrogenismo clínico se evalúa principalmente con la escala modificada de Ferriman-Gallwey para hirsutismo (con umbrales ajustados por ancestría entre 4 y 6 puntos), acné severo persistente o alopecia de patrón femenino. Si no hay signos clínicos claros, el hiperandrogenismo bioquímico se documenta con testosterona total elevada, testosterona libre calculada o índice de andrógenos libres (evitando pruebas poco confiables de testosterona libre directa y suspendiendo hormonales tres meses antes).",
                            "La combinación de criterios origina cuatro fenotipos: A (clásico completo: disfunción ovulatoria, hiperandrogenismo y morfología poliquística), B (disfunción ovulatoria e hiperandrogenismo sin morfología poliquística), C (ovulatorio: hiperandrogenismo y morfología poliquística) y D (no hiperandrogénico: disfunción ovulatoria y morfología poliquística). Los fenotipos A y B concentran la mayor carga de resistencia a la insulina, síndrome metabólico y riesgo cardiovascular a mediano plazo.",
                        ],
                    },
                    {
                        "titulo": "Evaluación bioquímica, exclusión de imitadores y diagnóstico en adolescentes",
                        "rotulos": [
                            "Imitadores obligatorios y 17-OHP basal",
                            "Señales de alarma de tumor virilizante",
                            "Reglas diagnósticas en adolescentes",
                            "Seguimiento de adolescentes en riesgo",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Diferenciación obligatoria entre SOP e imitadores endocrinos hipofisarios o suprarrenales (hiperprolactinemia, Cushing e hiperplasia suprarrenal congénita no clásica).",
                        ),
                        "puntos": [
                            "El diagnóstico de SOP es siempre de exclusión. Antes de asignarlo deben descartarse embarazo, disfunción tiroidea (TSH), hiperprolactinemia e hiperplasia suprarrenal congénita no clásica por deficiencia de 21-hidroxilasa mediante 17-hidroxiprogesterona (17-OHP) sérica matutina en fase folicular temprana. Valores basales mayores a 2 ng/mL (o 200 ng/dL) ameritan prueba dinámica de estimulación con ACTH para confirmar o descartar esta entidad hereditaria.",
                            "Ante virilización de inicio rápido o progresivo —voz grave, clitoromegalia, alopecia frontal severa, incremento abrupto de masa muscular— o cifras de testosterona total superiores a 150–200 ng/dL o sulfato de dehidroepiandrosterona (DHEA-S) mayor a 700 mcg/dL, debe sospecharse una neoplasia secretora de andrógenos ovárica o suprarrenal. Del mismo modo, estrías violáceas, miopatía proximal o cara en luna llena obligan a estudiar síndrome de Cushing.",
                            "En adolescentes (dentro de los primeros ocho años posteriores a la menarquia), la guía 2023 prohíbe usar morfología ovárica poliquística por ultrasonido y niveles de AMH para el diagnóstico, porque los ovarios multifoliculares son fisiológicos en esta etapa. Se exige simultáneamente irregularidad menstrual persistente adaptada al tiempo posmenarquia (ciclos mayores a 90 días después del primer año, o fuera de 21–45 días entre años 1 y 3) más hiperandrogenismo clínico o bioquímico.",
                            "Aquellas adolescentes que presentan únicamente irregularidad menstrual o únicamente hiperandrogenismo no reciben el diagnóstico definitivo de SOP todavía; se clasifican como pacientes «en riesgo» y se reevalúan periódicamente conforme madura el eje reproductivo hasta completar ocho años tras la menarquia. Esta conducta prudente evita sobrediagnósticos y medicación innecesaria, pero mantiene consejería oportuna en alimentación saludable, actividad física y vigilancia metabólica.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una joven de 16 años (dos años posmenarquia) consulta por ciclos irregulares de 50 días sin acné severo ni hirsutismo. Un médico externo le realizó ultrasonido pélvico y reportó 18 folículos bilaterales diagnosticándole SOP. ¿Es correcto ese diagnóstico según la guía 2023?",
                            "respuesta": "No. En adolescentes menores de ocho años posmenarquia el ultrasonido ovárico y la AMH no se usan para diagnosticar SOP por sobrelapamiento fisiológico; requiere irregularidad menstrual persistente más hiperandrogenismo. Debe catalogarse en vigilancia sin sobrediagnóstico.",
                        },
                    },
                    {
                        "titulo": "Riesgo cardiometabólico, endometrial y tamizaje integral",
                        "rotulos": [
                            "Tamizaje glucémico con curva oral de 75 g",
                            "Perfil lipídico, tensión y sueño",
                            "Protección frente a hiperplasia endometrial",
                            "Salud mental y calidad de vida",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-dm2-organos",
                            "Impacto multisistémico de la resistencia a la insulina y la disglucemia en SOP: tamizaje con curva oral de glucosa, perfil lipídico y daño metabólico.",
                        ),
                        "puntos": [
                            "Las pacientes con SOP presentan un riesgo multiplicado por tres a cuatro de desarrollar intolerancia a la glucosa, diabetes mellitus tipo 2 y diabetes gestacional. La guía internacional 2023 recomienda realizar curva de tolerancia oral a la glucosa de 75 gramos (basal y dos horas) al momento del diagnóstico y repetirla cada uno a tres años según factores de riesgo, pues resulta más sensible que la glucosa en ayuno aislada o la hemoglobina glucosilada.",
                            "El tamizaje cardiometabólico integral comprende medición de presión arterial anual, índice de masa corporal, circunferencia de cintura y perfil lipídico en ayuno completo para detectar dislipidemia aterogénica (triglicéridos elevados y colesterol HDL bajo). También se recomienda interrogar ronquido o somnolencia diurna por alta prevalencia de apnea obstructiva del sueño y vigilar hígado graso metabólico mediante enzimas hepáticas o índices de riesgo según perfil clínico.",
                            "La anovulación crónica expone el endometrio a estrógeno sin oposición cíclica de progesterona, elevando entre dos y seis veces el riesgo relativo de hiperplasia y carcinoma endometrial. Nunca debe permitirse que una mujer con SOP pase más de tres meses consecutivos sin sangrado inducido o protección progestágena continua (anticonceptivos combinados, progestágenos cíclicos o dispositivo intrauterino liberador de levonorgestrel). Ante engrosamiento persistente o sangrado anómalo prolongado se indica biopsia endometrial.",
                            "Con frecuencia subestimada, el SOP duplica la prevalencia de depresión, ansiedad, insatisfacción corporal y trastornos de la conducta alimentaria respecto a controles de la misma edad. Incorporar tamizaje sistemático breve en consulta, emplear un lenguaje libre de estigma centrado en la salud y ofrecer apoyo psicológico o nutricional especializado mejora drásticamente la adherencia terapéutica y la calidad de vida global de la paciente.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 28 años con SOP e IMC de 31 kg/m² trae glucosa en ayuno normal de 94 mg/dL y pregunta si ya puede omitir cualquier otra prueba para descartar diabetes. ¿Cuál es tu recomendación?",
                            "respuesta": "Solicitar curva de tolerancia oral a la glucosa de 75 gramos (basal y a las 2 horas), ya que la glucosa en ayuno omite frecuentemente la intolerancia a la glucosa posprandial temprana en mujeres con SOP.",
                        },
                    },
                    {
                        "titulo": "Manejo no reproductivo: estilo de vida, anticonceptivos, metformina y antiandrógenos",
                        "rotulos": [
                            "Intervención en estilo de vida como base",
                            "Anticonceptivos orales combinados de primera línea",
                            "Metformina en perfil metabólico",
                            "Antiandrógenos y teratogenicidad",
                        ],
                        "puntos": [
                            "La modificación del estilo de vida —plan alimentario hipocalórico sostenible, 150 minutos semanales de ejercicio aeróbico moderado más entrenamiento de fuerza y cuidado del sueño— constituye la base de todo manejo. En mujeres con exceso ponderal, bajar apenas de 5 a 10 por ciento del peso corporal mejora la sensibilidad a la insulina, reduce andrógenos circulantes y restaura ciclos ovulatorios espontáneos con frecuencia.",
                            "En mujeres sin deseo inmediato de embarazo, los anticonceptivos orales combinados constituyen la primera línea farmacológica para regular ciclos, proteger el endometrio y tratar hirsutismo o acné al elevar SHBG y frenar LH ovárica. La guía 2023 sugiere emplear la dosis efectiva más baja de etinilestradiol (20 a 30 microgramos) verificando criterios médicos de elegibilidad de la OMS y reservando ciproterona 35 microgramos solo para casos refractarios.",
                            "La metformina (titulada gradualmente hasta 1,500–2,000 miligramos diarios junto con alimentos) mejora la sensibilidad insulínica, el peso y la tolerancia glucémica en mujeres con IMC igual o mayor a 25 kg/m² o alto riesgo cardiometabólico. Puede indicarse sola o asociada a anticonceptivos combinados cuando los hábitos resultan insuficientes; las presentaciones de liberación prolongada mejoran notablemente la tolerancia gastrointestinal.",
                            "Cuando el hirsutismo o la alopecia persisten tras al menos seis meses de anticonceptivos orales combinados, puede agregarse espironolactona (50 a 200 mg/día), advirtiendo que la respuesta pilosa visible requiere medio año por el ciclo folicular. Es absolutamente obligatorio asegurar anticoncepción efectiva simultánea durante todo el uso de antiandrógenos por el riesgo teratogénico de feminización genital en un feto masculino.",
                        ],
                    },
                    {
                        "titulo": "Manejo reproductivo, inducción de ovulación y bienestar psicológico",
                        "rotulos": [
                            "Letrozol como primera línea ovulatoria",
                            "Segunda y tercera línea terapéutica",
                            "Riesgos obstétricos del SOP",
                            "Educación compartida y seguimiento",
                        ],
                        "puntos": [
                            "En mujeres con SOP e infertilidad anovulatoria (sin otros factores tubáricos o masculinos graves), la guía internacional 2023 reafirma al letrozol —inhibidor reversible de la aromatasa administrado habitualmente de 2.5 a 7.5 miligramos diarios durante cinco días desde el día 3 al 5 del ciclo— como tratamiento farmacológico de primera línea. Comparado con el citrato de clomifeno, logra mayores tasas de ovulación y recién nacidos vivos con menor incidencia de embarazo múltiple.",
                            "El citrato de clomifeno solo o combinado con metformina constituye alternativa válida de segunda línea cuando el letrozol no está disponible o falla. Otras opciones escalonadas comprenden gonadotropinas en dosis bajas bajo monitoreo ecográfico estricto (para prevenir síndrome de hiperestimulación ovárica y gestación múltiple) y la perforación ovárica laparoscópica en casos seleccionados. La fertilización in vitro se reserva para fracaso de líneas previas o cofactores severos asociados.",
                            "Incluso tras concebir, el embarazo en mujeres con SOP requiere vigilancia obstétrica más estrecha por el incremento basal en el riesgo de aborto temprano, diabetes gestacional, trastornos hipertensivos del embarazo (incluida preeclampsia), parto pretérmino y restricción o alteración del crecimiento fetal. La optimización preconcepcional de peso, presión arterial, glucemia y ácido fólico reduce complicaciones y mejora los desenlaces perinatales de madre y recién nacido.",
                            "Finalmente, el acompañamiento educativo claro desmonta mitos frecuentes: tener SOP no equivale a infertilidad inevitable ni justifica retirar anticoncepción de forma accidental, ni implica someterse a resecciones ováricas en cuña obsoletas. Planificar controles semestrales o anuales adaptados a cada etapa vital —adolescencia, búsqueda gestacional o perimenopausia— convierte una condición crónica compleja en una oportunidad de prevención médica temprana y decisiones compartidas.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 29 años con SOP, permeabilidad tubárica normal y espermatobioscopía normal desea embarazarse tras 14 meses de intentos infructuosos. ¿Qué inductor de ovulación eliges de primera línea y por qué supera al clomifeno?",
                            "respuesta": "Letrozol oral (inhibidor de aromatasa). Según la guía internacional 2023 consigue mayores tasas de ovulación y recién nacido vivo frente al clomifeno, evita efecto antiestrogénico sobre endometrio y moco cervical, y reduce el riesgo de embarazo múltiple.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Criterios diagnósticos de SOP 2023: adultas frente a adolescentes",
                    "columnas": ["Parámetro", "Adultas (>=8 años posmenarquia)", "Adolescentes (<8 años posmenarquia)"],
                    "filas": [
                        ["Requisito global", "2 de 3 criterios (tras exclusiones)", "Irregularidad + hiperandrogenismo (ambos)"],
                        ["Irregularidad menstrual", "<21 o >35 d, o <8 ciclos/año", "Adaptada a años posmenarquia (>90 d tras año 1)"],
                        ["Ultrasonido ovárico (PCOM)", ">=20 folículos o volumen >=10 mL", "NO recomendado (falsos positivos fisiológicos)"],
                        ["Hormona antimülleriana (AMH)", "Alternativa a USG (no prueba aislada)", "NO recomendada para diagnóstico"],
                        ["Conducta ante 1 solo criterio", "No cumple SOP (evaluar seguimiento)", "Catalogar «en riesgo» y reevaluar luego"],
                    ],
                },
                "banderas_rojas": [
                    "Diagnosticar SOP por ultrasonido pélvico o AMH aislada en una adolescente menor de ocho años posmenarquia.",
                    "Omitir la medición de 17-OHP basal matutina, TSH o prolactina antes de asignar el diagnóstico de SOP.",
                    "Pasar por alto virilización rápida, clitoromegalia, testosterona total >150–200 ng/dL o DHEA-S >700 mcg/dL que sugieren tumor secretor de andrógenos.",
                    "Prescribir antiandrógenos como espironolactona sin anticoncepción efectiva concomitante por riesgo de feminización fetal masculina.",
                    "Permitir periodos prolongados (>90 días) sin sangrado ni protección progestágena en anovulación crónica, elevando el riesgo de hiperplasia o cáncer endometrial.",
                ],
                "perlas": [
                    "Un ultrasonido ovárico normal no descarta SOP si la mujer presenta ciclos anovulatorios e hiperandrogenismo tras excluir imitadores.",
                    "En 2023 la AMH puede sustituir al ultrasonido para definir morfología poliquística solo en adultas, jamás en adolescentes ni como prueba única.",
                    "La curva de tolerancia oral a la glucosa de 75 g detecta mejor la disglucemia temprana del SOP que la glucosa en ayuno aislada.",
                    "Una pérdida sostenible del 5 al 10 por ciento del peso corporal suele bastar para mejorar insulina y restablecer ovulaciones espontáneas.",
                    "En mujeres sin deseo de embarazo, usa la dosis efectiva más baja de etinilestradiol y evita ciproterona 35 mcg como primera opción rutinaria.",
                    "El letrozol supera al clomifeno como primera línea de inducción ovulatoria al elevar nacidos vivos y reducir gestación gemelar.",
                ],
            },
            "guion": {
                "entrada": "Seguimos en Endocrinología Reproductiva con el síndrome de ovario poliquístico, la endocrinopatía más común en consulta ginecológica. Aplicaremos la guía internacional 2023 para diagnosticar con precisión, cuidar el metabolismo y tratar según los objetivos de cada paciente.",
                "puentes": [
                    "Empecemos por la fisiopatología que une los pulsos rápidos de GnRH, la hiperinsulinemia, la caída de SHBG y el arresto folicular.",
                    "Revisemos los criterios de Rotterdam actualizados en 2023, la nueva utilidad de la AMH en adultas y los cuatro fenotipos clínicos.",
                    "Ahora diferenciemos los imitadores obligatorios —especialmente HSC no clásica y tumores— y por qué las adolescentes siguen reglas más estrictas.",
                    "Pasemos al riesgo invisible: curva oral de glucosa, lípidos, sueño, ánimo y protección endometrial obligatoria.",
                    "Revisemos las opciones no reproductivas: estilo de vida, anticonceptivos de baja dosis, metformina y antiandrógenos con anticoncepción.",
                    "Cerremos con el manejo de fertilidad encabezado por letrozol y el seguimiento obstétrico preventivo.",
                ],
                "cierre": "El SOP va mucho más allá de la imagen ovárica: excluye imitadores, protege endometrio y metabolismo, evita sobrediagnóstico en adolescentes y alinea tu tratamiento con las metas de la mujer que tienes enfrente.",
            },
            "tarjetas": [
                card("¿Qué tres criterios integran Rotterdam y cuántos se exigen en mujeres adultas para diagnosticar SOP tras exclusiones?", "Dos de tres: 1) oligo o anovulación, 2) hiperandrogenismo clínico o bioquímico, y 3) morfología ovárica poliquística (o AMH elevada como alternativa en adultas)."),
                card("¿Qué umbral ecográfico define morfología ovárica poliquística con transductor transvaginal de alta frecuencia (>=8 MHz)?", "Veinte o más folículos antrales de 2 a 9 milímetros en al menos un ovario o un volumen ovárico igual o mayor a 10 mililitros sin cuerpo lúteo ni quiste dominante."),
                card("¿En qué población se permite usar la AMH como alternativa al ultrasonido según la guía internacional SOP 2023?", "Exclusivamente en mujeres adultas para documentar morfología poliquística (nunca como prueba diagnóstica única y nunca en adolescentes)."),
                card("¿Por qué el ultrasonido ovárico no se recomienda para diagnosticar SOP en adolescentes (<8 años posmenarquia)?", "Porque la apariencia ovárica multifolicular es un hallazgo fisiológico común durante la maduración puberal y genera alto riesgo de sobrediagnóstico."),
                card("¿Qué hormona sérica matutina en fase folicular excluye hiperplasia suprarrenal congénita no clásica al estudiar SOP?", "La 17-hidroxiprogesterona (17-OHP) basal; un valor mayor a 2 ng/mL (200 ng/dL) obliga a realizar prueba de estimulación con ACTH."),
                card("¿Qué cifras de andrógenos obligan a descartar un tumor secretor ovárico o suprarrenal antes de diagnosticar SOP?", "Testosterona total mayor a 150–200 ng/dL o DHEA-S mayor a 700 mcg/dL, especialmente si se acompañan de virilización rápida o clitoromegalia."),
                card("¿Qué prueba metabólica de elección recomienda la guía 2023 para tamizar intolerancia a la glucosa y diabetes en SOP?", "Curva de tolerancia oral a la glucosa de 75 gramos (basal y dos horas) al diagnóstico y periódicamente cada uno a tres años según riesgo."),
                card("¿Cómo explica fisiopatológicamente la hiperinsulinemia el agravamiento del hiperandrogenismo en SOP?", "La insulina actúa junto a la LH estimulando la síntesis tecal de andrógenos y suprime la síntesis hepática de SHBG, aumentando la testosterona libre activa."),
                card("¿Qué precaución teratogénica obligatoria acompaña la prescripción de espironolactona en mujeres con SOP?", "Requiere anticoncepción efectiva concomitante durante todo el tratamiento porque el bloqueo androgénico puede feminizar genitales externos de un feto masculino."),
                card("¿Cuál es el riesgo endometrial asociado a la anovulación crónica del SOP sin progesterona periódica?", "Hiperplasia y carcinoma endometrial tipo endometrioide por estimulación estrogénica crónica (estrona y estradiol) sin oposición de progesterona."),
                card("¿Por qué la guía internacional 2023 prefiere letrozol sobre citrato de clomifeno como primera línea de inducción ovulatoria?", "Porque logra mayores tasas de ovulación y recién nacidos vivos, reduce el embarazo múltiple y carece del efecto antiestrogénico sobre endometrio y moco cervical."),
                card("¿Cuál es el intervalo máximo aproximado sin menstruación tolerable antes de proteger el endometrio en SOP?", "No más de tres meses (90 días) consecutivos sin sangrado inducido o protección progestágena continua mediante AOC, progestágeno cíclico o DIU-LNG."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 25 años presenta ciclos cada 75 días desde los 17 años e hirsutismo con escala modificada de Ferriman-Gallwey de 11. Su ultrasonido transvaginal es normal (9 folículos por ovario y volumen de 7 mL). Tras excluir embarazo, TSH, PRL y 17-OHP anormales, ¿cuál es la conclusión correcta?",
                    [
                        ("Se descarta SOP porque la morfología ovárica poliquística es obligatoria", False, "Rotterdam exige dos de tres criterios; el ultrasonido normal no descarta el diagnóstico."),
                        ("Cumple diagnóstico de SOP (fenotipo B: disfunción ovulatoria más hiperandrogenismo clínico)", True, "Exacto: presenta dos criterios confirmados tras exclusiones, y el fenotipo B incluso conlleva riesgo metabólico elevado."),
                        ("Debe diagnosticarse insuficiencia ovárica prematura inmediatamente", False, "El hirsutismo significativo y la ausencia de falla ovárica orientan hacia hiperandrogenismo anovulatorio, no IOP."),
                        ("No requiere ningún tamizaje metabólico porque su volumen ovárico es normal", False, "Los fenotipos A y B concentran la mayor resistencia a la insulina independientemente de la imagen ovárica."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 30 años acude por hirsutismo de rápida progresión en seis meses, enronquecimiento de la voz y clitoromegalia incipiente. Sus laboratorios reportan testosterona total de 240 ng/dL y DHEA-S de 180 mcg/dL. ¿Cuál es la conducta correcta?",
                    [
                        ("Iniciar anticonceptivos orales combinados por SOP sin estudios adicionales", False, "La virilización rápida y testosterona >200 ng/dL son banderas rojas de neoplasia, jamás SOP típico."),
                        ("Descartar tumor ovárico secretor de andrógenos mediante imagen pélvica dirigida de alta resolución", True, "Correcto: testosterona muy elevada con DHEA-S normal orienta hacia origen ovárico neoplásico (ej. tumor de células de Sertoli-Leydig o hipertecosis severa)."),
                        ("Prescribir letrozol para regular la ovulación y aliviar el tono de voz", False, "Está totalmente contraindicado ante sospecha de tumor productor de andrógenos."),
                        ("Asegurar que es una variante fisiológica por estrés laboral reciente", False, "La clitoromegalia y la voz grave nunca son cambios funcionales por estrés."),
                    ],
                ),
                preg(
                    3,
                    "Según la guía internacional Monash/ESHRE/ASRM 2023, ¿qué papel tiene la hormona antimülleriana (AMH) en el diagnóstico de SOP?",
                    [
                        ("Sirve como única prueba confirmatoria tanto en adolescentes como en adultas", False, "No sustituye al diagnóstico clínico ni se aplica en adolescentes."),
                        ("Se utiliza exclusivamente para descartar hiperplasia suprarrenal congénita", False, "Para HSC no clásica se solicita 17-hidroxiprogesterona basal, no AMH."),
                        ("Puede reemplazar al ultrasonido para evaluar morfología poliquística únicamente en mujeres adultas, nunca en adolescentes", True, "Exacto: refleja el exceso de folículos antrales en adultas cuando se requiere el tercer criterio, pero tiene falsos positivos en adolescentes."),
                        ("Queda prohibida en cualquier mujer mayor de 18 años por carecer de evidencia", False, "En 2023 se aprobó precisamente como alternativa válida al ultrasonido en adultas."),
                    ],
                ),
                preg(
                    4,
                    "En una mujer de 27 años con SOP confirmado, IMC de 33 kg/m² y búsqueda gestacional activa tras un año sin éxito, ¿cuál esquema farmacológico de primera línea ofrece mejores tasas de nacido vivo?",
                    [
                        ("Letrozol oral en fase folicular temprana tras consejería y optimización de estilo de vida", True, "Correcto: es primera línea internacional por mayor tasa de ovulación, nacido vivo y menor embarazo múltiple frente a clomifeno."),
                        ("Espironolactona 100 mg diarios para mejorar la implantación embrionaria", False, "La espironolactona es teratogénica y bloquea andrógenos sin inducir ovulación."),
                        ("Resección ovárica en cuña bilateral por laparotomía abierta", False, "Procedimiento obsoleto con alto riesgo de adherencias y pérdida de reserva ovárica."),
                        ("Ciproterona con etinilestradiol de 35 mcg durante seis meses simultáneo a intentos de embarazo", False, "Es un anticonceptivo combinado antiandrogénico incompatible con la búsqueda gestacional."),
                    ],
                ),
                preg(
                    5,
                    "Una adolescente de 15 años (un año posmenarquia) consulta por ciclos irregulares cada 40 a 50 días sin hirsutismo, sin acné severo y con testosterona normal. ¿Cuál es la conducta más acertada?",
                    [
                        ("Realizar ultrasonido transvaginal y AMH para confirmar SOP definitivo", False, "En el primer año posmenarquia la irregularidad es fisiológica y ni USG ni AMH aplican para diagnosticar SOP."),
                        ("Explicar que puede existir inmadurez fisiológica del eje, fomentar hábitos saludables y reevaluar evolución sin etiquetar SOP definitivo", True, "Exacto: previene sobrediagnóstico innecesario manteniendo vigilancia clínica apropiada."),
                        ("Indicar metformina 2,000 mg diarios y espironolactona de inmediato", False, "Carece de indicación terapéutica sin diagnóstico ni criterio de hiperandrogenismo o disglucemia."),
                        ("Solicitar biopsia endometrial inmediata por riesgo agudo de cáncer", False, "No está indicada en una adolescente a un año de la menarquia con sangrados cada 40–50 días."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál prueba de tamizaje glucémico recomienda la guía 2023 como estándar más sensible en mujeres con SOP?",
                    [
                        ("Glucosa capilar aleatoria al salir de la consulta", False, "Carece de sensibilidad y no reemplaza pruebas estandarizadas."),
                        ("Índice de insulina basal en ayuno aislado (HOMA-IR) obligatorio en todas", False, "La guía no exige insulinemia ni HOMA-IR de rutina para el manejo clínico."),
                        ("Curva de tolerancia oral a la glucosa de 75 gramos (basal y 2 horas)", True, "Correcto: detecta intolerancia a la glucosa y diabetes tipo 2 temprana que suelen pasar inadvertidas con glucosa en ayuno aislada."),
                        ("Únicamente examen general de orina en busca de glucosuria", False, "Solo resulta positivo con hiperglucemias muy altas (>180 mg/dL)."),
                    ],
                ),
                preg(
                    7,
                    "Una paciente con SOP sin deseo de embarazo recibe anticonceptivos orales combinados durante ocho meses; sus ciclos están regulares pero refiere poca mejoría en hirsutismo facial. Deseas añadir espironolactona. ¿Qué requisito resulta indispensable?",
                    [
                        ("Suspender los anticonceptivos combinados para evitar sinergia farmacológica", False, "No deben suspenderse; al contrario, garantizan la anticoncepción indispensable durante el uso de espironolactona."),
                        ("Mantener anticoncepción efectiva concomitante, advertir que la respuesta pilosa tarda seis meses y vigilar potasio según riesgo", True, "Correcto: la espironolactona puede feminizar fetos masculinos si ocurre embarazo no planeado y el folículo piloso requiere medio año para reflejar cambios."),
                        ("Garantizar reducción completa del vello en las primeras dos semanas", False, "Un plazo biológicamente imposible dado el ciclo de crecimiento del vello terminal."),
                        ("Sustituir la espironolactona por letrozol en dosis diarias continuas", False, "El letrozol induce ovulación y no trata hirsutismo."),
                    ],
                ),
                preg(
                    8,
                    "Una mujer de 34 años con SOP solo tiene dos menstruaciones espontáneas al año y rechaza anticonceptivos hormonales combinados por migraña con aura. ¿Cuál es la prioridad clínica y una alternativa segura?",
                    [
                        ("Permitir amenorrea indefinida mientras no le moleste no menstruar", False, "El estrógeno sin oposición eleva fuertemente el riesgo de hiperplasia y carcinoma endometrial."),
                        ("Prescribir anticonceptivos combinados de 35 mcg porque la migraña con aura no es contraindicación", False, "La migraña con aura es categoría 4 de la OMS para estrógenos combinados por riesgo de evento vascular cerebral."),
                        ("Brindar protección endometrial libre de estrógenos con dispositivo intrauterino liberador de levonorgestrel o progestágenos cíclicos periódicos", True, "Exacto: previenes hiperplasia endometrial respetando la contraindicación absoluta de estrógenos combinados por migraña con aura."),
                        ("Realizar ooforectomía bilateral profiláctica para evitar sangrados irregulares", False, "Intervención radical injustificada en una mujer joven con enfermedad benigna."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "SOP en mujer joven: exclusiones, riesgo metabólico y fertilidad",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acude una mujer de 26 años con ciclos cada 55 a 80 días desde la adolescencia, acné noduloquístico e hirsutismo en mentón y abdomen (mFG 10). IMC de 29 kg/m². ¿Cuál paso diagnóstico es indispensable antes de confirmar SOP?",
                        "opciones": [
                            {"t": "Asignar SOP de inmediato solo por el IMC y el acné sin análisis de laboratorio", "ok": False, "ir": "n1", "fb": "El SOP siempre exige descartar imitadores endocrinos antes de establecerse."},
                            {"t": "Descartar embarazo, medir TSH, prolactina y 17-hidroxiprogesterona basal matutina para excluir imitadores antes de confirmar Rotterdam", "ok": True, "ir": "n2", "fb": "Correcto: cumples dos criterios clínicos y excluyes embarazo, tiroidopatía, hiperprolactinemia e HSC no clásica."},
                            {"t": "Indicar ultrasonido pélvico como único requisito y si sale normal descartar SOP", "ok": False, "ir": "n1", "fb": "Error conceptual: con oligoanovulación e hiperandrogenismo ya cumple Rotterdam aunque el ultrasonido sea normal."},
                        ],
                    },
                    "n2": {
                        "texto": "Los estudios descartan embarazo e imitadores endocrinos (TSH, prolactina y 17-OHP normales). Se confirma SOP. La paciente aún no busca embarazo en los próximos dos años. ¿Qué evaluación adicional y manejo inicial eliges?",
                        "opciones": [
                            {"t": "Curva oral de glucosa de 75 g, perfil lipídico, presión arterial, tamizaje emocional; estilo de vida (meta 5–10 % peso) y AOC de baja dosis verificando criterios OMS", "ok": True, "ir": "n3", "fb": "Enfoque integral ejemplar: proteges metabolismo, endometrio y salud mental mientras tratas ciclos e hirsutismo."},
                            {"t": "Prescribir únicamente espironolactona sin método anticonceptivo ni estudios metabólicos", "ok": False, "ir": "n2", "fb": "Peligro teratogénico y omisión grave del tamizaje cardiometabólico y protección endometrial."},
                            {"t": "Iniciar letrozol mensual para regular sus sangrados aunque no desee embarazo", "ok": False, "ir": "n2", "fb": "El letrozol induce ovulación y riesgo de embarazo no deseado; no es anticonceptivo ni protector endometrial de rutina."},
                        ],
                    },
                    "n3": {
                        "texto": "Tres años después regresa tras haber bajado 7 % de peso y con curva metabólica controlada. Ahora desea embarazarse y lleva ocho meses intentando sin éxito (esposo con espermatobioscopía normal). ¿Cuál es el siguiente paso?",
                        "opciones": [
                            {"t": "Referir directo a fertilización in vitro saltándose inducción oral", "ok": False, "ir": "n3", "fb": "No hay indicación de FIV primaria con permeabilidad conservada y factor masculino normal."},
                            {"t": "Indicar citrato de clomifeno como opción obligatoria prohibiendo el uso de letrozol", "ok": False, "ir": "n3", "fb": "La evidencia actual favorece precisamente al letrozol sobre el clomifeno como primera línea."},
                            {"t": "Iniciar ácido fólico preconcepcional e inducción ovulatoria de primera línea con letrozol, vigilando riesgo obstétrico futuro", "ok": True, "ir": "fin", "fb": "Dominaste el tema: acompañaste el cambio de meta clínica desde prevención metabólica hasta fertilidad basada en evidencia."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje integral del síndrome de ovario poliquístico según Monash/ESHRE/ASRM 2023: criterios actualizados, exclusiones, vigilancia metabólica y endometrial, terapia hormonal y letrozol.",
                    },
                },
            },
            "guias": [
                {"nombre": "Monash / ESHRE / ASRM — International Evidence-based Guideline for PCOS", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37580314/"},
                {"nombre": "Monash Centre for Health Research and Implementation — PCOS Guideline Hub", "anio": 2023, "url": "https://www.monash.edu/medicine/mchri/pcos"},
                {"nombre": "ESHRE Clinical Guidelines Portal", "anio": 2024, "url": "https://www.eshre.eu/guidelines"},
                {"nombre": "StatPearls — Polycystic Ovary Syndrome", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK459251/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 3 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b4-estudio-pareja-infertil",
            "numero": 3,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Estudio básico de la pareja infértil",
            "subtitulo": "Cuándo iniciar la evaluación simultánea según ASRM, factor ovulatorio y reserva ovárica (AMH y AFC), valoración uterotubárica con histerosalpingografía, espermatobioscopía bajo la 6.ª edición de la OMS (2021), pruebas innecesarias e inducción básica de ovulación",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Algoritmo simultáneo ASRM, progesterona lútea y AMH/AFC, histerosalpingografía folicular, criterios OMS 2021 de espermatobioscopía e inducción básica de ovulación",
            "preguntaInicial": "Acude una pareja donde ella tiene 36 años con ciclos regulares de 28 días y él 38 años sano; llevan siete meses de relaciones regulares sin anticoncepción y traen una AMH de 0.7 ng/mL solicitada por iniciativa propia con angustia de «esterilidad absoluta»: ¿inicias ya el estudio diagnóstico, qué significa realmente esa AMH para su probabilidad natural de embarazo y qué tres estudios básicos solicitas primero?",
            "resumen": {
                "intro": "La infertilidad afecta aproximadamente a una de cada seis parejas en edad reproductiva y distribuye sus causas en proporciones similares entre factor femenino, masculino y mixto o inexplicado. En segundo año de Ginecología y Obstetricia debes diseñar un protocolo simultáneo, escalonado y costo-efectivo que evite retrasos críticos en mujeres mayores de 35 años, interprete correctamente la reserva ovárica sin sembrar falsas sentencias de esterilidad y destierre pruebas obsoletas que consumen tiempo valioso sin mejorar las tasas de recién nacido vivo.",
                "secciones": [
                    {
                        "titulo": "Definición, epidemiología y cuándo iniciar el estudio simultáneo",
                        "rotulos": [
                            "Umbrales temporales según edad materna",
                            "Indicación de estudio inmediato",
                            "Principio de evaluación simultánea",
                            "Historia reproductiva orientada",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b1-diagnostico",
                            "Razonamiento diagnóstico estructurado, jerarquía de pruebas iniciales y reducción de estudios innecesarios en la evaluación simultánea de la pareja infértil.",
                        ),
                        "puntos": [
                            "Según ASRM, la infertilidad se define como la incapacidad de lograr un embarazo clínico tras 12 meses de relaciones sexuales regulares sin protección en mujeres menores de 35 años. Cuando la edad materna oscila entre 35 y 39 años, el descenso acelerado de la cantidad y calidad ovocitaria obliga a iniciar la evaluación tras solo seis meses de intentos infructuosos; a partir de los 40 años se recomienda valoración y manejo inmediatos sin esperar.",
                            "Independientemente de la edad y el tiempo transcurrido, el estudio debe comenzar de inmediato si existe un factor de riesgo evidente: oligomenorrea o amenorrea, antecedente de enfermedad pélvica inflamatoria, embarazo ectópico previo, endometriosis conocida o sospechada, cirugía pélvica mayor, radiación o quimioterapia previa, sospecha de anomalía uterina o tubárica, o antecedente masculino de criptorquidia, orquitis, trauma testicular, quimioterapia o vasectomía.",
                            "El enfoque contemporáneo exige evaluar de forma simultánea y no secuencial a ambos integrantes desde la primera consulta. Retrasar la espermatobioscopía hasta completar pruebas femeninas invasivas somete innecesariamente a la mujer a riesgos, costos y retrasos cuando hasta 30 a 40 por ciento de las parejas involucran un factor masculino aislado o contributivo.",
                            "La anamnesis dirigida precisa duración de la búsqueda, paridad previa, frecuencia y sincronía coital (ideal cada 48 horas en la ventana fértil), dispareunia o dismenorrea progresiva, galactorrea, consumo de tabaco, alcohol o esteroides anabólicos y fármacos que eleven prolactina o dañen espermatogénesis. En la exploración física se revisan índice de masa corporal, signos de hiperandrogenismo o tiroidopatía, nódulos tiroideos, sensibilidad anexial y movilidad uterina.",
                        ],
                    },
                    {
                        "titulo": "Evaluación del factor ovulatorio y pruebas de reserva ovárica (AMH y AFC)",
                        "rotulos": [
                            "Confirmación clínica y bioquímica de ovulación",
                            "Hormona antimülleriana (AMH)",
                            "Recuento de folículos antrales (AFC) y FSH basal",
                            "Qué predice y qué NO predice la reserva",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b4-svg-pareja-infertil",
                            "Esquema operativo del estudio básico de la pareja infértil: tiempos ASRM, ovulación y reserva ovárica, evaluación uterotubárica y criterios OMS 2021.",
                        ),
                        "puntos": [
                            "Los trastornos ovulatorios explican hasta 40 por ciento de la infertilidad femenina. Una historia de ciclos regulares y predecibles (entre 21 y 35 días) acompañados de síntomas moliminales predice ovulación en más de 95 por ciento de los casos. Cuando existe duda clínica, la progesterona sérica en fase lútea media (siete días antes de la menstruación esperada, día 21 en ciclo de 28 días) mayor a 3 ng/mL o los kits urinarios de pico de LH confirman la ovulación.",
                            "La hormona antimülleriana (AMH) es secretada por las células de la granulosa de los folículos preantrales y antrales pequeños y refleja la reserva cuantitativa residual. Su ventaja práctica reside en su mínima variabilidad intraciclo, permitiendo solicitarla cualquier día del mes sin depender del sangrado; valores menores a 1.0–1.1 ng/mL sugieren reserva disminuida y valores muy altos se asocian con respuesta vigorosa o SOP.",
                            "El recuento de folículos antrales (AFC) se efectúa mediante ultrasonido transvaginal entre los días 2 y 5 del ciclo sumando los folículos de 2 a 9 milímetros de ambos ovarios; un total inferior a 5–7 sugiere reserva ovárica disminuida. De apoyo adicional, la FSH basal en días 2 a 3 superior a 10–15 UI/L orienta igual siempre que el estradiol simultáneo permanezca por debajo de 80 pg/mL, evitando falsas normalizaciones.",
                            "La enseñanza central de ASRM 2021 establece que AMH, AFC y FSH basal predicen la respuesta ovárica cuantitativa ante estimulación controlada en reproducción asistida y estiman el horizonte fértil, pero NO predicen con exactitud la probabilidad de embarazo espontáneo en mujeres jóvenes con ciclos regulares. Tampoco sustituyen nunca la edad materna, que continúa siendo el determinante biológico principal de calidad cromosómica ovocitaria.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer sana de 31 años con ciclos exactos de 28 días acude angustiada porque en un chequeo particular le midieron AMH de 0.8 ng/mL y le aseguraron que «no podrá embarazarse de forma natural». ¿Cómo la asesoras?",
                            "respuesta": "Aclaras que la AMH predice respuesta a estimulación ovárica y cantidad folicular, no esterilidad natural ni calidad ovocitaria. A los 31 años con ciclos ovulatorios conserva posibilidad real de embarazo espontáneo; conviene evitar retrasos innecesarios y estudiar ambos factores si lleva tiempo intentando.",
                        },
                    },
                    {
                        "titulo": "Evaluación uterina y tubárica: ultrasonido, HSG e histerosonografía",
                        "rotulos": [
                            "Ultrasonido transvaginal basal",
                            "Técnica y momento de la histerosalpingografía",
                            "Hidrosálpinx y malformaciones intracavitarias",
                            "Alternativas ecográficas y quirúrgicas",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-pocus-cabecera",
                            "Valoración transvaginal basal de cavidad uterina, miomas FIGO, reserva folicular antral y sospecha de hidrosálpinx antes de pruebas de permeabilidad.",
                        ),
                        "puntos": [
                            "El ultrasonido pélvico transvaginal es la prueba anatómica inicial por su disponibilidad, ausencia de radiación e información detallada: detecta miomas submucosos o intramurales distorsionantes (FIGO 0–2), pólipos endometriales, adenomiosis, endometriomas anexiales, morfología poliquística, recuento de folículos antrales y sospecha de hidrosálpinx. Cuando el estudio basal sugiere patología focal intracavitaria, la histerosonografía con solución salina (SHG) o la histeroscopía de consultorio definen el tamaño e indicación quirúrgica exacta.",
                            "La histerosalpingografía (HSG) sigue siendo el estudio básico estándar para evaluar permeabilidad tubárica y contorno de la cavidad uterina. Debe realizarse estrictamente en fase folicular temprana tras finalizar el sangrado y antes de la ovulación (habitualmente días 6 a 10 del ciclo) con prueba de embarazo negativa si existe duda y descartando infección pélvica activa. Si hay antecedente de enfermedad pélvica inflamatoria o se detectan trompas dilatadas, se indica profilaxis antibiótica (ej. doxiciclina).",
                            "La HSG identifica defectos de llenado intracavitarios (pólipos, miomas, tabiques o sinequias), obstrucción tubárica proximal (que hasta en ocasiones se debe a espasmo cornual transitorio) y obstrucción distal o hidrosálpinx. El hidrosálpinx visible es clínicamente crítico porque su líquido tóxico refluye hacia la cavidad uterina y reduce aproximadamente a la mitad las tasas de implantación y embarazo en fertilización in vitro; su salpingectomía previa mejora significativamente el pronóstico.",
                            "Como alternativa libre de radiación ionizante y contraste yodado, la histerosalpingosonografía con contraste (HyCoSy o HyFoSy) ofrece rendimiento comparable en manos entrenadas para demostrar permeabilidad tubárica. La laparoscopía con cromotubación ya no se solicita de rutina durante la evaluación inicial; se reserva para pacientes con alta sospecha de endometriosis dolorosa, adherencias pélvicas graves o patología tubárica confirmada que requiera resolución quirúrgica directa.",
                        ],
                    },
                    {
                        "titulo": "Factor masculino: espermatobioscopía bajo criterios OMS 6.ª edición (2021)",
                        "rotulos": [
                            "Preparación y recolección estandarizada",
                            "Límites inferiores de referencia OMS 2021",
                            "Interpretación clínica como continuo",
                            "Seguimiento y estudio del varón alterado",
                        ],
                        "puntos": [
                            "La espermatobioscopía es la piedra angular del factor masculino y debe indicarse al inicio del estudio. Requiere abstinencia eyaculatoria de dos a siete días (evitar menos de 48 horas o más de una semana), recolección completa por masturbación en frasco estéril de boca ancha sin lubricantes espermicidas y entrega al laboratorio idealmente en menos de una hora manteniéndola a temperatura corporal (entre 20 y 37 grados Celsius).",
                            "La sexta edición del manual de la Organización Mundial de la Salud (2021) estableció límites inferiores de referencia correspondientes al percentil 5 de varones fértiles: volumen seminal mayor o igual a 1.4 mL, concentración espermática mayor o igual a 16 millones/mL, total por eyaculado mayor o igual a 39 millones, motilidad total mayor o igual a 42 por ciento, progresiva mayor o igual a 30 por ciento, morfología estricta normal mayor o igual a 4 por ciento y vitalidad mayor o igual a 54 por ciento.",
                            "Estos valores representan un espectro continuo de probabilidad reproductiva, nunca una frontera absoluta entre fertilidad y esterilidad: cinco por ciento de los varones fértiles presentan al menos un parámetro por debajo del percentil 5. Como la espermatogénesis dura aproximadamente 74 días y es muy sensible a fiebre aguda, fármacos o calor escrotal, una sola muestra alterada jamás confirma infertilidad definitiva.",
                            "Ante cualquier anormalidad se repite la espermatobioscopía tras dos a tres meses respetando abstinencia adecuada (o antes si existe azoospermia). Cuando la concentración desciende por debajo de 5 millones/mL o hay azoospermia, corresponde referir a urología o andrología para exploración testicular dirigida, FSH, LH, testosterona total, cariotipo y estudio de microdeleciones del cromosoma Y.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llega una espermatobioscopía obtenida tras cinco días de abstinencia con volumen de 1.8 mL, concentración de 20 millones/mL, motilidad progresiva de 34 %, total de 46 % y morfología de 5 %. El paciente tuvo fiebre hace dos semanas pero dice sentirse preocupado porque recordó valores antiguos de 2010. ¿Es normal según OMS 2021?",
                            "respuesta": "Sí, todos los parámetros cumplen o superan los límites inferiores del percentil 5 de la sexta edición OMS 2021 (vol >=1.4 mL, conc >=16 M/mL, mot. prog. >=30 %, total >=42 %, morf. >=4 %). Tranquilízalo y considera solo repetir si hubo hallazgo dudoso en otra muestra.",
                        },
                    },
                    {
                        "titulo": "Pruebas no recomendadas de rutina y causas inexplicadas o cervicales",
                        "rotulos": [
                            "Pruebas obsoletas que deben evitarse",
                            "Cuándo sí pedir prolactina, TSH o genética",
                            "Infertilidad de causa inexplicada",
                            "Infección cervical y tamizaje preconcepcional",
                        ],
                        "puntos": [
                            "La Opinión de Comité de ASRM 2021 desaconseja expresamente solicitar en el estudio básico rutinario: prueba poscoital (Sims-Huhner), biopsia endometrial para diagnosticar defecto de fase lútea, laparoscopía diagnóstica sin síntomas sugestivos, pruebas avanzadas de fragmentación de ADN espermático, paneles rutinarios de trombofilias o inmunología reproductiva y cariotipo en parejas sin antecedentes de pérdida gestacional recurrente ni oligozoospermia severa.",
                            "Asimismo, la determinación rutinaria de prolactina no se justifica en mujeres con ciclos menstruales perfectamente regulares y sin galactorrea. En cambio, la evaluación de función tiroidea (TSH) resulta prudente ante síntomas tiroideos, irregularidad menstrual o riesgo autoinmune; el estudio genético sí se reserva para antecedentes familiares hereditarios, fallo ovárico precoz, aborto recurrente o factor masculino severo (<5 millones/mL o azoospermia).",
                            "Tras demostrar ovulación regular, cavidad uterina normal, permeabilidad tubárica bilateral y espermatobioscopía normal, cerca de 15 a 25 por ciento de las parejas reciben diagnóstico de infertilidad de causa inexplicada. En esta situación suele relacionarse con edad materna, disfunción gamética sutil o endometriosis mínima no visible por ultrasonido, y se aborda escalonadamente con manejo expectante breve en mujeres jóvenes o ciclos de inseminación intrauterina con estimulación leve según edad y tiempo.",
                            "Al mismo tiempo, toda primera consulta de fertilidad debe aprovecharse como consulta preconcepcional integral: prescripción de ácido fólico (400 microgramos diarios, o dosis alta ante factores de riesgo), actualización de vacunación (rubéola, varicela, influenza, tétanos-difteria-tosferina), tamizaje de infecciones de transmisión sexual y citología cervical vigente, control óptimo de diabetes o hipertensión, cese absoluto de tabaco y alcohol y ajuste de medicamentos potencialmente teratogénicos.",
                        ],
                    },
                    {
                        "titulo": "Inducción de ovulación básica, asesoramiento preconcepcional y cuándo referir",
                        "rotulos": [
                            "Clasificación OMS de anovulación",
                            "Inducción oral segura y monitoreo",
                            "Criterios de prevención de riesgo",
                            "Indicaciones de referencia a subespecialidad",
                        ],
                        "puntos": [
                            "Según la clasificación clásica de anovulación de la OMS: grupo I (hipogonadotropismo hipotalámico-hipofisario) se trata con corrección energética o gonadotropinas combinadas LH y FSH; grupo II (normogonadotrópico, predominantemente SOP) responde a inductores orales; y grupo III (hipergonadotrópico o insuficiencia ovárica) no responde a inducción, siendo la ovodonación la opción reproductiva eficaz.",
                            "En el grupo II, el letrozol oral (2.5 a 7.5 mg diarios por cinco días entre los días 3 y 5 del ciclo) es actualmente primera línea sobre el citrato de clomifeno (50 a 150 mg diarios por cinco días). Antes de inducir ovulación es indispensable descartar embarazo y disponer de permeabilidad tubárica probable y espermatobioscopía aceptable para evitar estimulación inútil.",
                            "El monitoreo ecográfico folicular busca confirmar respuesta monofolicular y cancelar el ciclo cuando emergen más de dos o tres folículos maduros, previniendo embarazo múltiple de alto orden y síndrome de hiperestimulación ovárica. Conviene no prolongar más de tres a seis ciclos ovulatorios sin éxito antes de replantear estrategia diagnóstica y nivel de atención.",
                            "Deben referirse oportunamente a Biología de la Reproducción Humana parejas con bloqueo tubárico bilateral o hidrosálpinx, factor masculino severo o azoospermia, edad materna igual o mayor a 38–40 años, reserva ovárica francamente disminuida, endometriosis moderada a severa, pérdida gestacional recurrente o fracaso tras tres a seis ciclos bien conducidos de inducción oral.",
                        ],
                        "ejercicio": {
                            "pregunta": "Llegas a tu consulta de R2 con una mujer de 27 años con SOP y deseas iniciar letrozol de inmediato antes de saber si su pareja tiene espermatobioscopía. ¿Qué riesgo clínico cometes?",
                            "respuesta": "Exponer a la mujer a estimulación ovulatoria, monitoreo y retraso de meses de forma inútil si existe azoospermia u oligozoospermia severa no diagnosticada. Siempre completa primero el estudio básico simultáneo (al menos espermatobioscopía y valoración uterotubárica según contexto).",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Límites inferiores de referencia (p5) en espermatobioscopía — OMS 6.ª edición (2021)",
                    "columnas": ["Parámetro seminal", "Límite inferior p5 (OMS 2021)", "Conducta si se altera"],
                    "filas": [
                        ["Volumen eyaculado", ">= 1.4 mL", "Revisar recolección completa; descartar obstrucción/eyaculación retrógrada"],
                        ["Concentración espermática", ">= 16 millones/mL", "Repetir en 2–3 meses; <5 M/mL referir a urología/genética"],
                        ["Número total por eyaculado", ">= 39 millones", "Evaluar abstinencia (2–7 d) e historia de fiebre o fármacos"],
                        ["Motilidad total / progresiva", ">= 42 % / >= 30 %", "Repetir; descartar varicocele, infección o calor escrotal"],
                        ["Morfología normal (estricta)", ">= 4 %", "Interpretar junto a concentración y motilidad, no aislada"],
                    ],
                },
                "banderas_rojas": [
                    "Diferir el estudio de infertilidad 12 meses en una mujer de 35–39 años o >=40 años, o con oligomenorrea o antecedente de EPI conocida.",
                    "Iniciar inducción de ovulación o tratamientos femeninos invasivos sin disponer previamente de una espermatobioscopía de la pareja masculina.",
                    "Interpretar una AMH baja aislada en una mujer joven con ciclos regulares como sentencia de «esterilidad absoluta».",
                    "Realizar histerosalpingografía en fase lútea o sin descartar embarazo e infección pélvica activa previa.",
                    "Solicitar de rutina prueba poscoital, biopsia de fase lútea, laparoscopía sin indicación o paneles inmunológicos/trombofílicos en la evaluación inicial.",
                ],
                "perlas": [
                    "Evalúa siempre a ambos miembros en paralelo: <35 años espera 12 meses; 35–39 años 6 meses; >=40 años o riesgo evidente, inicio inmediato.",
                    "Los ciclos regulares de 21–35 días ya predicen ovulación >95 %; la progesterona lútea media >3 ng/mL basta para confirmarla en caso de duda.",
                    "AMH y AFC predicen respuesta a estimulación ovárica y reserva cuantitativa, nunca la calidad ovocitaria ni la probabilidad exacta de embarazo natural.",
                    "La HSG debe realizarse en fase folicular temprana (días 6–10) y siempre documentando ausencia de embarazo e infección pélvica activa.",
                    "En OMS 2021 (6.ª ed.), recuerda 1.4 mL, 16 M/mL, 39 M totales, 42 % motilidad total, 30 % progresiva y 4 % morfología normal.",
                    "Un solo espermograma alterado no define infertilidad masculina; repite tras 2–3 meses respetando abstinencia de 2 a 7 días.",
                ],
            },
            "guion": {
                "entrada": "Avanzamos al tema tres: el estudio básico de la pareja infértil. En R2 aprenderás a evaluar a ambos integrantes desde el primer día, aplicar los criterios OMS 2021 e interpretar reserva ovárica e histerosalpingografía sin caer en pruebas obsoletas.",
                "puentes": [
                    "Iniciemos con los tiempos exactos ASRM para abrir estudio y por qué nunca debes diferir la valoración masculina.",
                    "Pasemos al factor ovulatorio y a la gran trampa clínica: qué predice y qué no predice una hormona antimülleriana baja.",
                    "Ahora revisemos el compartimento uterotubárico con ultrasonido basal, histerosalpingografía oportuna e impacto del hidrosálpinx.",
                    "Veamos los nuevos límites de referencia de la espermatobioscopía en la sexta edición de la OMS de 2021.",
                    "Identifiquemos las pruebas obsoletas que ASRM recomienda eliminar del protocolo básico y la consulta preconcepcional obligatoria.",
                    "Cerremos con la inducción oral segura de ovulación y los criterios claros para referir oportunamente a reproducción asistida.",
                ],
                "cierre": "El éxito en fertilidad nace de método y respeto por el tiempo biológico: estudia en paralelo, confirma ovulación y permeabilidad con mínimo riesgo, lee bien OMS 2021 y refiere sin demora cuando el caso lo amerita.",
            },
            "tarjetas": [
                card("¿Tras cuántos meses de relaciones regulares sin protección se inicia estudio de infertilidad en mujeres <35, de 35–39 y >=40 años?", "Menores de 35 años: 12 meses; 35 a 39 años: 6 meses; 40 años o más (o con factor de riesgo conocido a cualquier edad): evaluación inmediata."),
                card("¿Qué cifra mínima de progesterona sérica en fase lútea media confirma ovulación cuando existen dudas clínicas?", "Un nivel mayor a 3 ng/mL tomado aproximadamente siete días antes de la menstruación esperada confirma que ocurrió ovulación."),
                card("¿Cuál es la ventaja práctica principal de la AMH sobre la FSH basal para evaluar reserva ovárica?", "Presenta escasa variabilidad intraciclo, por lo que puede medirse en cualquier día del ciclo menstrual sin depender de los días 2 a 3."),
                card("¿Qué predice realmente una AMH o AFC baja y qué error conceptual frecuente debe evitarse ante la paciente?", "Predice menor respuesta ovárica cuantitativa ante estimulación controlada; no predice incapacidad de embarazo natural ni sustituye a la edad como predictor de calidad ovocitaria."),
                card("¿En qué fase del ciclo y bajo qué dos descartes obligatorios se programa una histerosalpingografía (HSG)?", "En fase folicular temprana (días 6 a 10 del ciclo), descartando obligatoriamente embarazo actual e infección pélvica activa previa."),
                card("¿Qué efecto clínico ejerce un hidrosálpinx no tratado sobre las tasas de éxito de la fertilización in vitro?", "Reduce aproximadamente a la mitad las tasas de implantación y embarazo clínico por reflujo de líquido tóxico endometrial; suele indicarse salpingectomía previa."),
                card("¿Cuál es el periodo recomendado de abstinencia eyaculatoria antes de recolectar una espermatobioscopía diagnóstica?", "De dos a siete días de abstinencia eyaculatoria, entregando la muestra completa idealmente en menos de una hora a temperatura corporal."),
                card("¿Cuáles son los límites inferiores p5 de volumen, concentración y total espermático en la 6.ª edición OMS (2021)?", "Volumen >=1.4 mL, concentración >=16 millones/mL y número total >=39 millones por eyaculado."),
                card("¿Cuáles son los límites inferiores p5 de motilidad total, motilidad progresiva y morfología normal en OMS 2021?", "Motilidad total >=42 por ciento, motilidad progresiva >=30 por ciento y morfología estricta normal >=4 por ciento."),
                card("¿Cuánto tiempo se espera habitualmente para repetir una espermatobioscopía alterada y por qué?", "Alrededor de dos a tres meses, porque el ciclo completo de espermatogénesis dura ~74 días y factores agudos transitorios (como fiebre) pueden alterarla."),
                card("¿Qué tres pruebas clásicas desaconseja ASRM 2021 realizar de rutina en la evaluación básica de infertilidad?", "Prueba poscoital (Sims-Huhner), biopsia endometrial para defecto de fase lútea y laparoscopía diagnóstica en ausencia de indicación específica (también paneles inmunológicos/trombofílicos)."),
                card("¿Qué conducta adicional se exige ante una concentración espermática <5 millones/mL o azoospermia?", "Referencia a urología o andrología con perfil hormonal (FSH, LH, testosterona), exploración testicular, cariotipo y búsqueda de microdeleciones del cromosoma Y."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 37 años con ciclos regulares y su pareja de 39 años llevan siete meses intentando embarazo sin protección. Niegan antecedentes patológicos previos. ¿Cuál es la decisión correcta?",
                    [
                        ("Indicarles regresar hasta cumplir 12 meses exactos por ausencia de factores previos", False, "Entre los 35 y 39 años el umbral ASRM se acorta a seis meses por descenso acelerado de fertilidad."),
                        ("Iniciar ahora mismo el estudio diagnóstico simultáneo de ambos integrantes (ovulación/reserva, anatomía uterotubárica y espermatobioscopía)", True, "Exacto: ya superan el límite de seis meses para mayores de 35 años y nunca se pospone el estudio masculino."),
                        ("Indicar únicamente vitaminas prenatales y prueba poscoital durante otro año", False, "La prueba poscoital está en desuso y esperar un año más compromete seriamente el pronóstico reproductivo."),
                        ("Programar laparoscopía diagnóstica inmediata sin estudios previos", False, "Se debe comenzar con pruebas mínimamente invasivas antes de considerar cirugía."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer sana de 30 años con ciclos regulares de 28 días pregunta el significado de su AFC total de 6 folículos y AMH de 0.9 ng/mL tras seis meses de búsqueda. ¿Cuál afirmación es científicamente correcta?",
                    [
                        ("Confirma esterilidad natural definitiva y la única vía posible es ovodonación inmediata", False, "AMH y AFC bajos no descartan embarazo espontáneo ni indican fracaso reproductivo absoluto en una mujer de 30 años."),
                        ("Indica reserva ovárica disminuida (menor respuesta esperada a estimulación), pero no descarta fertilidad espontánea ni define por sí sola calidad ovocitaria", True, "Correcto: esa distinción evita pánico innecesario y guía un asesoramiento honesto sin retrasar el estudio si corresponde."),
                        ("Demuestra síndrome de ovario poliquístico oculto", False, "El SOP cursa típicamente con AMH y AFC elevados, no disminuidos."),
                        ("Equivale a menopausia confirmada aunque menstrúe cada mes", False, "La menopausia exige 12 meses consecutivos de amenorrea."),
                    ],
                ),
                preg(
                    3,
                    "Debes programar una histerosalpingografía (HSG) en una paciente con ciclos regulares de 28 días y antecedente de enfermedad pélvica inflamatoria hace tres años. ¿Qué indicación es la correcta?",
                    [
                        ("Realizarla el día 22 del ciclo sin profilaxis antibiótica para evaluar fase lútea", False, "Realizarla en fase lútea arriesga irradiar o desplazar un embarazo incipiente."),
                        ("Realizarla entre los días 6 y 10 del ciclo, descartando embarazo e infección activa, y considerar profilaxis antibiótica por antecedente de EPI", True, "Exacto: en fase folicular temprana evitas embarazo temprano y la profilaxis con doxiciclina previene reactivación infecciosa en trompas susceptibles."),
                        ("Omitir prueba de embarazo siempre que reporte uso de lubricante acuoso", False, "Nunca se realiza HSG sin certeza razonable de ausencia de embarazo."),
                        ("Sustituirla obligatoriamente por prueba poscoital en consultorio", False, "La prueba poscoital no evalúa permeabilidad tubárica ni cavidad uterina."),
                    ],
                ),
                preg(
                    4,
                    "De acuerdo con la sexta edición del manual de la OMS (2021), ¿qué conjunto de resultados corresponde a parámetros dentro de referencia (percentil 5 o superior)?",
                    [
                        ("Volumen 1.1 mL, concentración 10 M/mL, motilidad progresiva 20 %, morfología 2 %", False, "Todos los parámetros están por debajo del percentil 5 OMS 2021."),
                        ("Volumen 1.5 mL, concentración 18 M/mL, motilidad progresiva 31 %, total 44 %, morfología 4 %", True, "Correcto: cumple o rebasa volumen >=1.4 mL, concentración >=16 M/mL, motilidad progresiva >=30 %, total >=42 % y morfología >=4 %."),
                        ("Volumen 0.8 mL, concentración 15 M/mL, motilidad progresiva 25 %, morfología 3 %", False, "Ninguno alcanza los límites inferiores de referencia de la 6.ª edición."),
                        ("Volumen 1.6 mL, concentración 12 M/mL, motilidad total 35 %, morfología 1 %", False, "Concentración, motilidad total y morfología están alteradas."),
                    ],
                ),
                preg(
                    5,
                    "Un hombre sano entrega su primera espermatobioscopía con concentración de 9 millones/mL y motilidad progresiva de 22 %. Refiere haber tenido gastroenteritis con fiebre de 39 °C hace tres semanas. ¿Cuál es el siguiente paso?",
                    [
                        ("Diagnosticar esterilidad masculina irreversible y ordenar adopción inmediata", False, "Una sola muestra alterada tras fiebre aguda jamás establece infertilidad definitiva."),
                        ("Repetir la espermatobioscopía en dos a tres meses con abstinencia de 2 a 7 días debido a que la espermatogénesis dura ~74 días", True, "Exacto: los cuadros febriles transitorios alteran concentración y motilidad; repetir tras un ciclo espermatogénico confirma si el defecto persiste."),
                        ("Iniciar testosterona exógena inyectable para elevar el conteo espermático", False, "La testosterona exógena suprime FSH/LH y provoca azoospermia iatrogénica grave."),
                        ("Solicitar inmediatamente biopsia testicular bilateral abierta", False, "Injustificado sin repetir muestra ni perfil hormonal completo."),
                    ],
                ),
                preg(
                    6,
                    "¿Cuál de las siguientes pruebas SÍ está recomendada como parte del estudio básico inicial de una mujer infértil con ciclos irregulares y sospecha de anovulación?",
                    [
                        ("Biopsia endometrial en fase lútea para evaluar defecto lúteo histológico", False, "ASRM 2021 la desaconseja por falta de reproducibilidad y escasa utilidad clínica."),
                        ("Prueba poscoital de moco cervical tras coito programado", False, "Prueba obsoleta que no predice tasas de embarazo."),
                        ("Evaluación hormonal ovulatoria/endocrina dirigida (TSH, PRL, FSH/LH según clínica) y valoración ultrasonográfica pélvica", True, "Correcto: en irregularidad menstrual sí se justifica el perfil endocrino dirigido para tipificar el grupo de anovulación OMS."),
                        ("Panel completo de trombofilias hereditarias y anticuerpos antifosfolípido", False, "No recomendado de rutina en infertilidad primaria sin aborto recurrente o trombosis."),
                    ],
                ),
                preg(
                    7,
                    "En una mujer infértil de 29 años con hidrosálpinx unilateral visible en ultrasonido y confirmado en histerosalpingografía previa a fertilización in vitro, ¿cuál es la recomendación basada en evidencia?",
                    [
                        ("Dejar intacto el hidrosálpinx porque no modifica las tasas de implantación", False, "El líquido inflamatorio refluye a cavidad uterina y reduce cerca de 50 % el éxito de FIV."),
                        ("Considerar salpingectomía laparoscópica u oclusión proximal previa a la transferencia embrionaria", True, "Exacto: eliminar la comunicación del líquido tubárico hacia la cavidad uterina mejora significativamente las tasas de embarazo y nacido vivo."),
                        ("Tratar exclusivamente con letrozol oral en dosis altas", False, "El letrozol no resuelve el daño tubárico anatómico ni el reflujo embriotóxico."),
                        ("Realizar únicamente seguimiento con kits urinarios de LH durante dos años", False, "Retrasa sin beneficio real ante un factor tubárico demostrado."),
                    ],
                ),
                preg(
                    8,
                    "Una pareja acude con factor femenino ovulatorio (SOP), permeabilidad tubárica confirmada y factor masculino normal. Tras dos ciclos de letrozol con monitoreo ecográfico ves tres folículos dominantes de 19 mm y un endometrio de 9 mm. ¿Qué conducta priorizas por seguridad?",
                    [
                        ("Fomentar relaciones frecuentes intensivas para asegurar el mayor número posible de embriones", False, "Aumenta de forma riesgosa la gestación múltiple de alto orden y sus complicaciones materno-fetales."),
                        ("Cancelar el ciclo (evitar relaciones o disparo ovulatorio) y reducir la dosis en el siguiente intento para buscar respuesta monofolicular", True, "Correcto: con tres o más folículos maduros el riesgo de embarazo múltiple de alto orden exige prudencia y cancelación del intento."),
                        ("Duplicar la dosis de letrozol esa misma tarde", False, "Empeoraría la hiperrespuesta y carece de lógica en fase preovulatoria."),
                        ("Cambiar de inmediato a gonadotropinas en dosis altas", False, "Incrementaría aún más el número de folículos y el riesgo de síndrome de hiperestimulación."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Estudio simultáneo de pareja de 36 años con infertilidad primaria",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Acuden a tu consulta una mujer de 36 años (ciclos de 28 días, sana) y su pareja de 38 años tras siete meses de relaciones sin anticoncepción. Traen únicamente una prueba casera de LH positiva hace dos meses. ¿Qué decides en esta primera visita?",
                        "opciones": [
                            {"t": "Citarlos en cinco meses más hasta completar el año completo", "ok": False, "ir": "n1", "fb": "A los 36 años se inicia evaluación tras seis meses; retrasar cinco meses más merma innecesariamente el pronóstico."},
                            {"t": "Iniciar estudio básico simultáneo ahora: ultrasonido transvaginal, AMH, HSG en fase folicular temprana y espermatobioscopía OMS 2021, más ácido fólico preconcepcional", "ok": True, "ir": "n2", "fb": "Excelente criterio: respetas el tiempo biológico y evalúas ambos factores en paralelo con pruebas mínimamente invasivas."},
                            {"t": "Iniciar letrozol empírico hoy sin estudios anatómicos ni seminales", "ok": False, "ir": "n1", "fb": "Nunca se induce ovulación a ciegas en una mujer con ciclos regulares ni sin descartar factor masculino o tubárico."},
                        ],
                    },
                    "n2": {
                        "texto": "El ultrasonido muestra útero normal y AFC de 10; AMH de 1.4 ng/mL. La HSG del día 8 reporta cavidad normal y paso libre de contraste bilateral. Sin embargo, la espermatobioscopía (abstinencia 4 días) reporta volumen 1.6 mL, concentración 11 M/mL, motilidad progresiva 21 % y morfología 3 %. ¿Qué haces?",
                        "opciones": [
                            {"t": "Interpretar el espermograma como normal según la 6.ª edición OMS 2021", "ok": False, "ir": "n2", "fb": "Concentración (<16 M/mL), motilidad progresiva (<30 %) y morfología (<4 %) están por debajo del p5 OMS 2021."},
                            {"t": "Indicar repetir espermatobioscopía tras 2–3 meses (descartando fiebre reciente/calor/fármacos) y referir a evaluación urológica masculina", "ok": True, "ir": "n3", "fb": "Razonamiento riguroso: confirmas la persistencia tras un ciclo espermatogénico e investigas causas tratables como varicocele."},
                            {"t": "Programar laparoscopía femenina para buscar la causa de infertilidad", "ok": False, "ir": "n2", "fb": "La HSG y ultrasonido femeninos son normales y ya detectaste una alteración seminal clara que estudiar."},
                        ],
                    },
                    "n3": {
                        "texto": "La segunda muestra persiste alterada (oligoastenoteratozoospermia moderada) y el urólogo documenta varicocele izquierdo grado II. Con edad materna de 36 años, ¿qué paso garantiza mejor orientación reproductiva?",
                        "opciones": [
                            {"t": "Esperar tres años tras cualquier intervención sin seguimiento reproductivo", "ok": False, "ir": "n3", "fb": "A los 36 años esperar años sin plan activo desperdicia la ventana fértil ovárica."},
                            {"t": "Dar de alta explicando que la única opción es ovodonación", "ok": False, "ir": "n3", "fb": "La reserva ovárica femenina es normal (AMH 1.4, AFC 10); el problema principal es masculino."},
                            {"t": "Referencia oportuna a Biología de la Reproducción Humana coordinada con urología para valorar varicocelectomía vs inseminación intrauterina o FIV/ICSI según respuesta y tiempo", "ok": True, "ir": "fin", "fb": "Dominaste el tema: equilibraste la edad materna, la evidencia OMS 2021 y el trabajo multidisciplinario centrado en la pareja."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el estudio básico de la pareja infértil: criterios temporales ASRM, evaluación de ovulación y reserva (AMH/AFC), histerosalpingografía, espermatobioscopía OMS 2021 y referencia oportuna.",
                    },
                },
            },
            "guias": [
                {"nombre": "ASRM Practice Committee — Fertility Evaluation of Infertile Women", "anio": 2021, "url": "https://pubmed.ncbi.nlm.nih.gov/34607703/"},
                {"nombre": "WHO Laboratory Manual for the Examination and Processing of Human Semen, 6th ed.", "anio": 2021, "url": "https://www.who.int/publications/i/item/9789240030787"},
                {"nombre": "StatPearls — Female Infertility", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK557768/"},
                {"nombre": "ESHRE Clinical Guidelines Portal", "anio": 2024, "url": "https://www.eshre.eu/guidelines"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 4 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b4-climaterio-menopausia-thm",
            "numero": 4,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Climaterio y menopausia",
            "subtitulo": "Estadificación STRAW+10, fisiopatología KNDy del síndrome vasomotor y alternativas no hormonales (Menopause Society 2023), síndrome genitourinario de la menopausia, terapia hormonal bajo la ventana de oportunidad (Menopause Society 2022), prevención y manejo de osteoporosis y tamizaje posmenopáusico",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Estadios STRAW+10, vía KNDy y opciones no hormonales, estrógeno local en SGM, ventana de oportunidad de THM transdérmica vs oral y salud ósea/tamizaje posmenopáusico",
            "preguntaInicial": "Consulta una mujer de 52 años con 14 meses de amenorrea, bochornos intensos que interrumpen su sueño cada noche, sequedad vaginal y dispareunia; conserva útero, tiene obesidad grado I (IMC 31 kg/m²) e hipertensión controlada sin antecedentes oncológicos ni trombóticos: ¿requieres medir FSH para diagnosticar menopausia, qué esquema y vía de terapia hormonal ofrece el mejor perfil de seguridad y qué ocurre si decide evitar hormonas?",
            "resumen": {
                "intro": "El climaterio abarca la transición biológica desde la etapa reproductiva hacia la senectud e incluye la perimenopausia, la menopausia y la posmenopausia. Dado el aumento en la esperanza de vida, la mujer mexicana pasará más de un tercio de su existencia después del cese menstrual. El residente de Ginecología y Obstetricia R2 debe superar tanto la prescripción indiscriminada como el miedo injustificado a las hormonas, aplicando la hipótesis de la ventana de oportunidad (The Menopause Society 2022) y el arsenal no hormonal moderno (2023) para individualizar cada decisión.",
                "secciones": [
                    {
                        "titulo": "Climaterio, transición menopáusica y clasificación STRAW+10",
                        "rotulos": [
                            "Definición clínica y edad esperada",
                            "Etapas clave del sistema STRAW+10",
                            "Cambios endocrinos de la transición",
                            "Cuándo no pedir y cuándo sí pedir FSH",
                        ],
                        "puntos": [
                            "La menopausia natural se confirma de forma retrospectiva tras 12 meses consecutivos de amenorrea sin causa fisiológica o patológica (edad promedio internacional entre 49 y 51 años; alrededor de 48 a 50 años en México). Cuando ocurre entre los 40 y 44 años se denomina menopausia temprana, y antes de los 40 años corresponde a insuficiencia ovárica prematura con vigilancia hormonal y ósea prolongada.",
                            "El sistema STRAW+10 estandariza la transición reproductiva tomando como eje la última menstruación (estadio 0). La transición temprana (-2) presenta diferencias de siete días o más entre ciclos consecutivos; la transición tardía (-1) cursa con amenorrea igual o mayor a 60 días y bochornos más notorios. Tras el año de amenorrea continúan posmenopausia temprana (+1, seis a ocho años) y tardía (+2).",
                            "Desde el punto de vista endocrino, la disminución folicular abate primero inhibina B y hormona antimülleriana, elevando tempranamente la FSH mientras los estrógenos fluctúan de manera errática y ocasionan mastalgia o sangrados abundantes transitorios. Solo en etapas finales desciende en forma sostenida el estradiol y predomina la estrona periférica derivada de aromatización adiposa.",
                            "En mujeres mayores de 45 años con síntomas vasomotores característicos y 12 meses de amenorrea, el diagnóstico es estrictamente clínico: no se recomienda medir FSH ni estradiol de rutina por su escaso valor predictivo ante fluctuaciones hormonales. La FSH sí aporta utilidad clínica antes de los 45 años o en mujeres histerectomizadas con ovarios conservados.",
                        ],
                    },
                    {
                        "titulo": "Síndrome vasomotor: fisiopatología KNDy, impacto y manejo no hormonal",
                        "rotulos": [
                            "Eje hipotalámico KNDy y zona termoneutral",
                            "Impacto sistémico y sueño",
                            "Fármacos no hormonales de primera línea",
                            "Qué evitar por falta de evidencia o seguridad",
                        ],
                        "puntos": [
                            "Los bochornos y sudoraciones nocturnas afectan a cerca de 75 a 80 por ciento de las mujeres y persisten en promedio siete años o más. Hoy sabemos que la caída estrogénica provoca hipertrofia e hiperactividad de las neuronas hipotalámicas KNDy (coexpresoras de kisspeptina, neurocinina B y dinorfina), estrechando la zona termoneutral del centro termorregulador; ante mínimas variaciones térmicas se dispara vasodilatación cutánea súbita, diaforesis y escalofrío posterior.",
                            "El síndrome vasomotor moderado a severo no es una simple molestia pasajera: fragmenta la arquitectura del sueño, agrava irritabilidad, fatiga cognitiva, síntomas depresivos y ausentismo laboral, y en estudios observacionales se asocia a mayor riesgo cardiovascular subclínico. Preguntar activamente sobre la intensidad y el impacto en la calidad de vida guía la indicación terapéutica tanto hormonal como no hormonal.",
                            "Según el posicionamiento de The Menopause Society 2023 para mujeres con contraindicaciones a hormonas o preferencia personal, las alternativas no hormonales con mayor evidencia comprenden: terapia cognitivo-conductual, hipnosis clínica, pérdida de peso cuando hay obesidad, inhibidores selectivos de recaptura de serotonina o noradrenalina (paroxetina 7.5 mg, venlafaxina, desvenlafaxina, escitalopram), gabapentina nocturna y fezolinetant, antagonista oral del receptor NK3 que bloquea directamente la vía KNDy (vigilando transaminasas hepáticas basales y periódicas).",
                            "En sobrevivientes de cáncer de mama que reciben tamoxifeno debe evitarse paroxetina o fluoxetina porque inhiben potentemente el citocromo CYP2D6 y reducen la conversión a endoxifeno activo; en ese escenario venlafaxina o gabapentina resultan opciones seguras. Asimismo, deben desaconsejarse las preparaciones «bioidénticas» compuestas de farmacia magistral, hierbas no estandarizadas o terapias hormonales en pellets subcutáneos por falta de regulación, pureza incierta y ausencia de datos robustos de seguridad endometrial y cardiovascular.",
                        ],
                    },
                    {
                        "titulo": "Síndrome genitourinario de la menopausia (SGM)",
                        "rotulos": [
                            "Presentación crónica y progresiva",
                            "Lubricantes e hidratantes de base",
                            "Estrógeno vaginal local de baja dosis",
                            "Alternativas locales y vigilancia de sangrado",
                        ],
                        "puntos": [
                            "El síndrome genitourinario de la menopausia engloba síntomas y signos derivados del hipoestrogenismo crónico en vulva, vagina, uretra y vejiga: resequedad, ardor, prurito, dispareunia superficial o profunda, sangrado poscoital leve, disuria, urgencia miccional e infecciones urinarias recurrentes por pérdida de glucógeno, lactobacilos y acidez vaginal. A diferencia de los bochornos, que suelen atenuarse con los años, el SGM es crónico y progresivo si no se trata.",
                            "La primera línea no hormonal incluye hidratantes vaginales de uso regular (varias veces por semana para restaurar trofismo hídrico) y lubricantes acuosos o de silicona al momento de la actividad sexual. También se fomenta mantener actividad sexual o dilatación suave cuando la paciente lo desee para conservar elasticidad tisular, evitando jabones perfumados, duchas vaginales y protectores diarios irritantes.",
                            "Cuando las medidas locales no hormonales resultan insuficientes, el estrógeno vaginal en baja dosis (crema, tableta, óvulo o anillo de estradiol o estriol) constituye el tratamiento más efectivo y seguro. Su absorción sistémica es mínima y permanece dentro del rango posmenopáusico basal, por lo cual no requiere progestágeno adicional para protección endometrial y puede indicarse incluso en mujeres mayores de 60 años o con contraindicaciones relativas a terapia sistémica.",
                            "Otras opciones locales incluyen dehidroepiandrosterona vaginal (prasterona) y ospemifeno oral para dispareunia moderada a severa. Si aparece sangrado vaginal inesperado durante el uso de cualquier estrógeno local o sistémico, debe descartarse de inmediato patología endometrial con ultrasonido transvaginal y biopsia si corresponde. En sobrevivientes de cáncer de mama hormonodependiente se inicia siempre con medidas no hormonales y se individualiza estrógeno local junto con oncología.",
                        ],
                    },
                    {
                        "titulo": "Terapia hormonal de la menopausia (THM): ventana de oportunidad y contraindicaciones",
                        "rotulos": [
                            "Ventana de oportunidad (<60 a o <10 a)",
                            "Protección endometrial y elección de vía",
                            "Contraindicaciones absolutas de THM",
                            "Duración individualizada y matiz WHI",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b4-svg-climaterio-thm",
                            "Guía visual de climaterio y menopausia: criterios clínicos STRAW+10, síndromes vasomotor y genitourinario, ventana de oportunidad de THM y prevención ósea.",
                        ),
                        "puntos": [
                            "The Menopause Society (2022) reafirma que la terapia hormonal de la menopausia es el tratamiento más eficaz para el síndrome vasomotor y el SGM, además de prevenir pérdida ósea y fracturas. Su relación beneficio-riesgo es óptima en mujeres sanas menores de 60 años o dentro de los primeros 10 años desde la menopausia —la denominada ventana de oportunidad—.",
                            "En mujeres con útero intacto, el estrógeno sistémico exige obligatoriamente un progestágeno (preferentemente progesterona micronizada oral o vaginal, medroxiprogesterona, DIU-LNG o estrógenos conjugados más bazedoxifeno) para prevenir hiperplasia endometrial; tras histerectomía se indica estrógeno solo. La vía transdérmica (parche o gel) evita el primer paso hepático, disminuyendo riesgo trombótico, cerebrovascular y biliar, prefiriéndose en obesidad, hipertensión, diabetes o dislipidemia.",
                            "Son contraindicaciones absolutas de la THM sistémica el sangrado vaginal inexplicado, antecedente o sospecha de cáncer hormonodependiente (mama o endometrio), cardiopatía coronaria, evento vascular cerebral, tromboembolia venosa activa o previa, trombofilia de alto riesgo, hepatopatía activa grave y embarazo. Nunca debe indicarse únicamente para prevención primaria de demencia o cardiopatía isquémica.",
                            "El reanálisis por edad del estudio Women’s Health Initiative (WHI) mostró riesgos absolutos bajos entre los 50 y 59 años: el estrógeno solo no elevó el cáncer mamario y la combinación con progestina sintética mostró un incremento discreto tras tres a cinco años. No existe una edad fija de suspensión; se reevalúa anualmente mediante decisión compartida.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una paciente de 53 años con menopausia hace 2 años, útero intacto, IMC 32 kg/m² y triglicéridos de 260 mg/dL presenta bochornos severos incapacitantes sin antecedentes trombóticos ni cáncer. ¿Qué régimen y vía de THM indicas?",
                            "respuesta": "Estradiol transdérmico en baja dosis (parche o gel, que evita el primer paso hepático y no eleva triglicéridos ni riesgo trombótico como la vía oral) combinado obligatoriamente con progesterona micronizada por conservar útero intacto.",
                        },
                    },
                    {
                        "titulo": "Salud ósea, prevención de osteoporosis y manejo farmacológico",
                        "rotulos": [
                            "Fisiopatología de la pérdida ósea posmenopáusica",
                            "Tamizaje con DEXA y criterios diagnósticos",
                            "Calcio, vitamina D y ejercicio de carga",
                            "Fármacos antirresortivos y anabólicos",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b4-suprarrenal-calcio",
                            "Homeostasis del calcio, vitamina D y remodelado óseo posmenopáusico para prevenir y tratar la osteoporosis y sus fracturas por fragilidad.",
                        ),
                        "puntos": [
                            "La deficiencia estrogénica desregula el eje RANK/RANKL/osteoprotegerina, acelerando la resorción osteoclástica sobre la formación ósea. Durante los primeros cinco a siete años posteriores a la menopausia, la mujer puede perder entre 2 y 5 por ciento de su masa ósea trabecular y cortical cada año, disparando el riesgo futuro de fracturas vertebrales silenciosas, de radio distal y de cadera con elevada morbimortalidad.",
                            "La densitometría ósea dual (DEXA) de columna lumbar y cadera se indica de rutina en toda mujer de 65 años o más, y antes de los 65 años si existen factores de riesgo (fractura previa por fragilidad, bajo peso <57 kg o IMC <20, menopausia temprana o IOP, tabaquismo, uso crónico de glucocorticoides, artritis reumatoide, antecedente parental de fractura de cadera o riesgo elevado calculado en FRAX). Un T-score >= -1.0 es normal; de -1.0 a -2.5 osteopenia; y <= -2.5 (o fractura por fragilidad) osteoporosis.",
                            "La prevención universal exige ingesta total de calcio de 1,000 a 1,200 miligramos diarios (preferentemente por dieta, suplementando solo la diferencia para no elevar litiasis renal), vitamina D de 800 a 1,000 UI diarias (ajustando según niveles séricos), ejercicio regular de carga y fortalecimiento muscular para equilibrio y postura, prevención de caídas domiciliarias, cese del tabaquismo y moderación estricta del alcohol.",
                            "Cuando existe osteoporosis o riesgo alto de fractura en FRAX, los bisfosfonatos (alendronato, risedronato o ácido zoledrónico) son primera línea terapéutica, reevaluando vacaciones farmacológicas tras tres a cinco años. Denosumab es potente pero nunca debe suspenderse bruscamente sin transición a bisfosfonato por riesgo de fracturas vertebrales de rebote; raloxifeno protege vértebras y mama pero empeora bochornos y riesgo trombótico; y en riesgo muy alto se consideran agentes anabólicos (teriparatida, abaloparatida o romosozumab).",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 66 años trae DEXA con T-score de -2.8 en cuello femoral y antecedente de fractura de muñeca tras caída desde su propia altura. ¿Cuál es el diagnóstico y una precaución crítica si se elige denosumab?",
                            "respuesta": "Osteoporosis establecida con alto riesgo de fractura (T-score <=-2.5 y fractura por fragilidad). Si se prescribe denosumab, jamás debe suspenderse de forma abrupta sin terapia antirresortiva de relevo por el alto riesgo de fracturas vertebrales múltiples de rebote.",
                        },
                    },
                    {
                        "titulo": "Tamizaje preventivo integral y seguimiento individualizado en la posmenopausia",
                        "rotulos": [
                            "Tamizaje oncológico vigente",
                            "Prevención cardiovascular y metabólica",
                            "Vacunación del adulto y salud mental",
                            "Control periódico y signos de alarma",
                        ],
                        "figura": fig_png(
                            "mi-r3-nb3-b6-preventiva-vacunas-determinantes",
                            "Integración del cuidado preventivo en la mujer posmenopáusica: vacunación, tamizaje cardiometabólico y oncológico y determinantes del envejecimiento saludable.",
                        ),
                        "puntos": [
                            "El seguimiento posmenopáusico aprovecha cada visita ginecológica para articular medicina preventiva integral. Incluye mastografía periódica según edad y riesgo familiar (bienal desde los 40 años en la mayoría de programas nacionales o anual según indicación médica), tamizaje de cáncer cervicouterino (suspendible después de los 65 años solo con tamizajes previos adecuados y negativos sin alto riesgo) y tamizaje oportuno de cáncer colorrectal desde los 45 a 50 años.",
                            "Dado que la enfermedad cardiovascular representa la principal causa de muerte en la mujer posmenopáusica, debe vigilarse de manera sistemática presión arterial, perfil lipídico completo, glucosa o hemoglobina glucosilada, circunferencia abdominal, sueño y función tiroidea ante síntomas compatibles. Las intervenciones dietéticas tipo mediterráneo y la actividad física regular aportan beneficios superiores a cualquier suplemento comercial.",
                            "La actualización de inmunizaciones en la mujer mayor comprende influenza anual, vacuna recombinante contra herpes zóster, esquema antineumocócico, refuerzo de tétanos-difteria-tosferina y vacunación actualizada frente a COVID-19 según lineamientos vigentes. No debe omitirse la indagación empática sobre función sexual, incontinencia urinaria, soporte social, memoria, ansiedad y depresión.",
                            "Finalmente, educa a toda paciente posmenopáusica sobre dos signos de alarma innegociables: cualquier sangrado vaginal después de 12 meses de amenorrea exige valoración endometrial inmediata (ultrasonido transvaginal y biopsia si grosor mayor a 4 mm o sospecha clínica), y cualquier masa mamaria nueva, secreción hemática o retracción cutánea requiere estudio diagnóstico acelerado independientemente de la fecha de su última mastografía.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una mujer de 64 años en THM combinada bien tolerada refiere un episodio de manchado vaginal oscuro de tres días sin dolor. Su última mastografía es normal. ¿Cuál es la prioridad inmediata?",
                            "respuesta": "Evaluar de inmediato el endometrio mediante ultrasonido transvaginal y biopsia endometrial (si el grosor supera 4 mm, no es valorable o el sangrado persiste) para descartar hiperplasia o cáncer endometrial antes de modificar o continuar la THM.",
                        },
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Selección práctica de tratamiento para síntomas menopáusicos",
                    "columnas": ["Perfil clínico", "Opción preferida", "Precaución / Regla clave"],
                    "filas": [
                        ["SVM severo, <60 a o <10 a, útero intacto", "Estradiol + progestágeno (ej. progesterona micronizada)", "Progestágeno obligatorio para evitar hiperplasia endometrial"],
                        ["SVM severo, histerectomizada", "Estrógeno solo (oral o transdérmico)", "No requiere progestágeno salvo antecedente de endometriosis severa"],
                        ["Obesidad, HTA, TG altos o riesgo TEV", "Estradiol transdérmico (parche/gel)", "Evita primer paso hepático y reduce riesgo trombótico/biliar"],
                        ["SGM aislado (resequedad, dispareunia)", "Hidratantes + estrógeno vaginal baja dosis", "Sin progestágeno adicional; mínimo paso sistémico"],
                        ["Contraindicación a THM o cáncer de mama", "ISRS/IRSN, gabapentina, fezolinetant, TCC", "Evitar paroxetina/fluoxetina con tamoxifeno (CYP2D6)"],
                    ],
                },
                "banderas_rojas": [
                    "Prescribir estrógeno sistémico sin progestágeno a una mujer con útero intacto elevando drásticamente el riesgo de carcinoma endometrial.",
                    "Iniciar THM sistémica en sangrado vaginal posmenopáusico no estudiado o en antecedente de cáncer de mama, endometrio o tromboembolia venosa.",
                    "Combinar paroxetina o fluoxetina con tamoxifeno en sobrevivientes de cáncer de mama reduciendo la eficacia antineoplásica por inhibición CYP2D6.",
                    "Suspender denosumab abruptamente sin transición a bisfosfonato provocando fracturas vertebrales múltiples de rebote.",
                    "Indicar terapias hormonales bioidénticas compuestas no reguladas o pellets subcutáneos careciendo de evidencia de seguridad y dosificación controlada.",
                ],
                "perlas": [
                    "En mujeres mayores de 45 años con bochornos y 12 meses de amenorrea, el diagnóstico de menopausia es clínico: no solicites FSH de rutina.",
                    "La ventana de oportunidad de la THM (<60 años o <10 años desde la menopausia) ofrece la relación beneficio-riesgo más favorable.",
                    "La vía transdérmica de estradiol evita el primer paso hepático, por lo cual se prefiere ante obesidad, hipertensión, triglicéridos altos o riesgo de TEV.",
                    "A diferencia de los bochornos, el síndrome genitourinario de la menopausia es progresivo y responde excelentemente a estrógeno vaginal local sin progestágeno.",
                    "Fezolinetant (antagonista oral NK3) actúa directamente sobre las neuronas KNDy hipotalámicas, pero requiere vigilancia de transaminasas hepáticas.",
                    "La THM no tiene una fecha fija de suspensión a los 60 o 65 años: su continuidad se reevalúa anualmente mediante decisión compartida.",
                ],
            },
            "guion": {
                "entrada": "Llegamos al tema cuatro: climaterio y menopausia. Superaremos mitos frecuentes para manejar con evidencia tanto la terapia hormonal en su ventana de oportunidad como las alternativas no hormonales modernas y la salud ósea.",
                "puentes": [
                    "Iniciemos con STRAW+10 y la regla de oro de diagnosticar clínicamente la menopausia después de los 45 años sin pedir FSH.",
                    "Entremos al síndrome vasomotor: neuronas KNDy hipotalámicas y opciones no hormonales aprobadas por The Menopause Society 2023.",
                    "Revisemos el síndrome genitourinario de la menopausia, una condición progresiva que suele subdiagnosticarse pero responde muy bien a terapia local.",
                    "Analicemos la terapia hormonal sistémica: ventana de oportunidad, útero intacto frente a histerectomizada, vía transdérmica y contraindicaciones.",
                    "Pasemos a la pérdida ósea posmenopáusica, los criterios de DEXA y el manejo seguro con bisfosfonatos, denosumab o anabólicos.",
                    "Cerremos integrando mastografía, prevención cardiovascular, vacunas y signos de alarma en el seguimiento integral.",
                ],
                "cierre": "Atender el climaterio con rigor transforma la segunda mitad de la vida femenina: alivia síntomas reales, individualiza la vía hormonal, protege el hueso y detecta a tiempo cualquier sangrado anormal.",
            },
            "tarjetas": [
                card("¿Cómo se define clínicamente la menopausia natural y cuál es el rango de edad esperado?", "Cese permanente de la menstruación confirmado retrospectivamente tras 12 meses consecutivos de amenorrea sin causa patológica (media internacional 49–51 años; ~48–50 en México)."),
                card("En una mujer mayor de 45 años con bochornos típicos y 12 meses de amenorrea, ¿se requiere medir FSH para confirmar menopausia?", "No; el diagnóstico es clínico. Las fluctuaciones hormonales de la transición hacen innecesaria la FSH rutinaria en este grupo etario."),
                card("¿Qué grupo neuronal hipotalámico explica fisiopatológicamente la aparición del síndrome vasomotor posmenopáusico?", "Las neuronas KNDy (kisspeptina, neurocinina B y dinorfina), que al perder inhibición estrogénica estrechan la zona termoneutral hipotalámica."),
                card("¿Qué fármaco oral no hormonal aprobado para bochornos bloquea directamente el receptor de neurocinina 3 (NK3) y qué laboratorio exige vigilar?", "Fezolinetant; requiere vigilancia basal y periódica de enzimas hepáticas (transaminasas) por riesgo de elevación hepatocelular."),
                card("¿Qué antidepresivos para bochornos deben evitarse en mujeres tratadas con tamoxifeno y por qué mecanismo?", "Paroxetina y fluoxetina, porque inhiben potentemente CYP2D6 e impiden la conversión de tamoxifeno a su metabolito activo endoxifeno (se prefiere venlafaxina o gabapentina)."),
                card("¿Qué diferencia evolutiva separa al síndrome genitourinario de la menopausia (SGM) de los bochornos?", "Los bochornos suelen disminuir con los años, mientras que el SGM es crónico y progresivo si no recibe hidratantes o estrógeno vaginal local."),
                card("¿Requiere progestágeno sistémico adicional una mujer con útero intacto tratada únicamente con estrógeno vaginal en baja dosis?", "No; su absorción sistémica es mínima y mantiene niveles posmenopáusicos basales, aunque todo sangrado vaginal inesperado obliga a descartar patología endometrial."),
                card("¿Qué rangos de edad y tiempo definen la «ventana de oportunidad» de la terapia hormonal según The Menopause Society 2022?", "Inicio en mujeres sanas menores de 60 años y/o dentro de los primeros 10 años desde el inicio de la menopausia."),
                card("¿Qué ventajas ofrece el estradiol transdérmico (parche o gel) frente al estradiol oral en mujeres con obesidad o triglicéridos elevados?", "Evita el primer paso hepático, disminuyendo el riesgo de tromboembolia venosa, evento vascular cerebral, litiasis biliar e hipertrigliceridemia."),
                card("¿A partir de qué edad se indica densitometría ósea (DEXA) de rutina en mujeres posmenopáusicas y qué T-score define osteoporosis?", "De rutina desde los 65 años (o antes si existen factores de riesgo); osteoporosis se define por T-score igual o menor a -2.5 (o fractura por fragilidad)."),
                card("¿Qué precaución crítica debe respetarse al suspender denosumab en osteoporosis posmenopáusica?", "Nunca debe interrumpirse bruscamente sin transición a un antirresortivo como bisfosfonato, debido al alto riesgo de fracturas vertebrales múltiples de rebote."),
                card("¿Existe una edad obligatoria fija (60 o 65 años) para suspender la terapia hormonal de la menopausia?", "No; The Menopause Society 2022 indica que no debe retirarse rutinariamente por edad, sino reevaluar beneficios y riesgos anualmente de forma compartida."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una mujer de 51 años acude por amenorrea de 13 meses, bochornos diarios moderados y sudoración nocturna. No tiene antecedentes patológicos relevantes. Solicita un «perfil hormonal completo» para confirmar su menopausia. ¿Cuál es la respuesta adecuada?",
                    [
                        ("Es obligatorio pedir FSH, LH, estradiol y progesterona antes de confirmar", False, "En mayores de 45 años con clínica clásica y 12 meses de amenorrea las pruebas hormonales no son necesarias."),
                        ("El diagnóstico es clínico por 12 meses de amenorrea y síntomas típicos; no se requiere FSH de rutina en mayores de 45 años", True, "Exacto: evita gasto y confusión por fluctuaciones transitorias del eje."),
                        ("No puede diagnosticarse menopausia hasta cumplir tres años sin sangrar", False, "El umbral universal confirmado es de 12 meses consecutivos de amenorrea."),
                        ("Debe descartarse primero prolactinoma con resonancia magnética en todas las mujeres de 51 años", False, "No hay indicación de neuroimagen en menopausia fisiológica típica."),
                    ],
                ),
                preg(
                    2,
                    "Una mujer de 54 años con menopausia hace tres años conserva su útero, presenta bochornos incapacitantes, obesidad grado I (IMC 31), hipertensión bien controlada y dislipidemia con triglicéridos de 290 mg/dL. Sin contraindicaciones absolutas, ¿qué esquema eliges?",
                    [
                        ("Estradiol oral de dosis alta sin progestágeno para controlar mejor el peso", False, "Doble error: la vía oral empeora triglicéridos/trombosis y estrógeno sin progestágeno causa cáncer endometrial."),
                        ("Estradiol transdérmico en baja dosis combinado con progesterona micronizada", True, "Correcto: la vía transdérmica evita el primer paso hepático (preferida en obesidad, HTA y triglicéridos altos) y la progesterona protege el endometrio."),
                        ("Únicamente crema vaginal de estradiol porque corrige bochornos severos sistémicos", False, "El estrógeno local no alcanza niveles suficientes para tratar síndrome vasomotor severo."),
                        ("Pellets subcutáneos bioidénticos compuestos de farmacia sin vigilancia", False, "Desaconsejados por The Menopause Society por falta de regulación, pureza incierta y seguridad no comprobada."),
                    ],
                ),
                preg(
                    3,
                    "Acude una sobreviviente de cáncer de mama de 55 años que toma tamoxifeno adyuvante y sufre bochornos intensos. ¿Cuál opción farmacológica no hormonal debes evitar específicamente?",
                    [
                        ("Venlafaxina en dosis bajas", False, "La venlafaxina tiene mínima inhibición CYP2D6 y es segura junto con tamoxifeno."),
                        ("Gabapentina nocturna", False, "Útil especialmente para sudoraciones nocturnas y sin interacción con tamoxifeno."),
                        ("Paroxetina o fluoxetina por inhibición potente de CYP2D6 que reduce la eficacia del tamoxifeno", True, "Exacto: impiden convertir tamoxifeno en endoxifeno activo, elevando potencialmente el riesgo de recurrencia oncológica."),
                        ("Terapia cognitivo-conductual estructurada", False, "Es una intervención conductual nivel I sin ninguna interacción farmacológica."),
                    ],
                ),
                preg(
                    4,
                    "Una mujer de 67 años histerectomizada consulta por resequedad vaginal severa, ardor y dispareunia progresiva que no cedieron con hidratantes. Niega bochornos y antecedente de cáncer. ¿Qué indicación es la más segura y eficaz?",
                    [
                        ("Iniciar terapia hormonal sistémica oral de dosis alta para mejorar exclusivamente la vagina", False, "A los 67 años fuera de ventana de oportunidad no se recomienda THM sistémica solo para síntomas vaginales locales."),
                        ("Estrógeno vaginal local en baja dosis (crema, tableta o anillo) con seguimiento habitual", True, "Correcto: ofrece eficacia máxima sobre el SGM con absorción sistémica mínima incluso después de los 60 años."),
                        ("Recomendar duchas vaginales antisépticas diarias con agua jabonosa", False, "Empeoran la resequedad, irritación y pérdida de microbiota protectora."),
                        ("Prescribir progestágeno oral continuo aunque carezca de útero", False, "Innecesario tanto por vía local como tras histerectomía sin indicación especial."),
                    ],
                ),
                preg(
                    5,
                    "¿Cuál de las siguientes situaciones constituye una contraindicación absoluta para iniciar terapia hormonal sistémica de la menopausia?",
                    [
                        ("Antecedente de histerectomía por miomatosis uterina benigna", False, "No contraindica THM; simplemente permite usar estrógeno solo sin progestágeno."),
                        ("Síndrome genitourinario leve asociado a osteopenia en mujer de 53 años", False, "Al contrario, ambas situaciones se benefician de valoración hormonal adecuada."),
                        ("Antecedente de trombosis venosa profunda o sangrado vaginal posmenopáusico aún sin estudio", True, "Exacto: tanto el antecedente tromboembólico venoso como el sangrado inexplicado contraindican absolutamente iniciar THM sistémica."),
                        ("Menopausia ocurrida a los 49 años con dos años de evolución", False, "Se encuentra plenamente dentro de la ventana de oportunidad favorable."),
                    ],
                ),
                preg(
                    6,
                    "Una mujer de 56 años inicia fezolinetant para bochornos moderados a severos porque rechaza hormonas. ¿Qué vigilancia de laboratorio resulta obligatoria al usar este antagonista oral del receptor NK3?",
                    [
                        ("Cuantificación mensual obligatoria de CA-125 y alfafetoproteína", False, "No tienen relación con el perfil de seguridad de fezolinetant."),
                        ("Pruebas de función hepática (transaminasas) basales y de seguimiento periódico", True, "Correcto: puede ocasionar elevación de transaminasas hepáticas, por lo cual se contraindica en hepatopatía grave y exige monitorización."),
                        ("Determinación semanal de TSH y calcio iónico", False, "No es un efecto adverso característico de los antagonistas NK3."),
                        ("Biopsia endometrial cada tres meses por hiperplasia esperada", False, "Al no ser estrogénico, no estimula el endometrio."),
                    ],
                ),
                preg(
                    7,
                    "¿Qué paciente menor de 65 años requiere densitometría ósea (DEXA) anticipada por riesgo elevado de osteoporosis?",
                    [
                        ("Mujer sana de 54 años con IMC 26, no fumadora, activa y sin fracturas ni fármacos", False, "Sin factores de riesgo puede esperar tamizaje universal a los 65 años."),
                        ("Mujer de 58 años con fractura previa por fragilidad, uso crónico de prednisona o antecedente de menopausia temprana", True, "Exacto: fractura por fragilidad, esteroides crónicos o hipoestrogenismo prematuro justifican evaluación densitométrica antes de los 65 años."),
                        ("Toda mujer con bochornos leves que camina una hora diaria", False, "Los bochornos aislados sin otros factores no obligan a DEXA universal inmediata antes de los 65."),
                        ("Mujer de 42 años con ciclos regulares sin antecedentes patológicos", False, "Carece de indicación de tamizaje óseo rutinario."),
                    ],
                ),
                preg(
                    8,
                    "Una paciente de 70 años recibe denosumab desde hace tres años por osteoporosis vertebral y pregunta si puede dejar de aplicárselo abruptamente porque ya se siente bien. ¿Qué le adviertes?",
                    [
                        ("Puede suspenderlo de inmediato sin ningún otro fármaco porque el efecto dura diez años", False, "A diferencia de los bisfosfonatos, denosumab no se fija en la matriz ósea y su efecto es rápidamente reversible."),
                        ("Nunca debe suspenderse sin transición a otro antirresortivo (como bisfosfonato) por alto riesgo de fracturas vertebrales múltiples de rebote", True, "Correcto: la suspensión brusca dispara un rebote osteoclástico acelerado con pérdida ósea rápida y fracturas vertebrales en cadena."),
                        ("Debe sustituirlo únicamente por lubricante vaginal y caminata", False, "Insuficiente para frenar el rebote resortivo pos-denosumab."),
                        ("Es necesario iniciar tamoxifeno oral a dosis altas para prevenir fracturas", False, "Tamoxifeno no es terapia de relevo estándar pos-denosumab."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Climaterio sintomático, ventana de oportunidad y salud integral",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Consulta una mujer de 52 años con 14 meses de amenorrea, bochornos severos (8 al día), insomnio y dispareunia por resequedad vaginal. Conserva útero, IMC 30 kg/m², PA 122/78, niega tabaquismo, trombosis y cáncer familiar. ¿Cuál es el diagnóstico y conducta inicial?",
                        "opciones": [
                            {"t": "Solicitar FSH y estradiol tres meses seguidos antes de iniciar cualquier alivio", "ok": False, "ir": "n1", "fb": "A los 52 años con 14 meses de amenorrea y síntomas clásicos el diagnóstico es clínico y retrasas alivio innecesariamente."},
                            {"t": "Diagnosticar clínicamente menopausia (dentro de ventana de oportunidad <60 años y <10 años), confirmar tamizaje mamario/cervical vigente y ofrecer decisiones compartidas sobre THM o alternativas no hormonales", "ok": True, "ir": "n2", "fb": "Excelente inicio: aplicas criterios clínicos STRAW+10, evalúas seguridad preventiva y respetas autonomía."},
                            {"t": "Prescribir estrógenos conjugados orales solos de dosis alta para mejorar rápido el sueño", "ok": False, "ir": "n1", "fb": "Error crítico: nunca se indica estrógeno sistémico sin progestágeno en una mujer con útero intacto."},
                        ],
                    },
                    "n2": {
                        "texto": "La paciente elige terapia hormonal tras revisar riesgos y beneficios. Su mastografía reciente es BI-RADS 1 y tiene triglicéridos de 220 mg/dL. ¿Cuál prescripción ofrece mejor perfil de seguridad?",
                        "opciones": [
                            {"t": "Estradiol transdérmico (parche o gel) en baja dosis más progesterona micronizada oral o vaginal", "ok": True, "ir": "n3", "fb": "Selección óptima: evitas primer paso hepático (mejor para IMC 30 y TG 220) y proteges el endometrio con progesterona micronizada."},
                            {"t": "Estradiol oral más placebo cíclico durante un año", "ok": False, "ir": "n2", "fb": "El placebo no protege el endometrio ni evita hiperplasia."},
                            {"t": "Implante subcutáneo de testosterona y estradiol de farmacia magistral", "ok": False, "ir": "n2", "fb": "Los compuestos bioidénticos no regulados ni los pellets carecen de respaldo de seguridad."},
                        ],
                    },
                    "n3": {
                        "texto": "Al año refiere desaparición de bochornos y mejoría clara del sueño, aunque persiste discreta sequedad vaginal residual. Además pregunta cuándo deberá suspender obligatoriamente el tratamiento. ¿Cuál es tu respuesta integral?",
                        "opciones": [
                            {"t": "Indicar suspensión obligatoria el día exacto en que cumpla 60 años aunque regresen síntomas severos", "ok": False, "ir": "n3", "fb": "The Menopause Society 2022 desaconseja fijar una edad automática de suspensión sin reevaluación individual."},
                            {"t": "Mantener THM con reevaluación anual individualizada, añadir hidratante o estrógeno vaginal local si persiste SGM y vigilar calcio, vitamina D, ejercicio de carga y signos de alarma (sangrado anormal)", "ok": True, "ir": "fin", "fb": "Dominaste el tema: combinaste terapia sistémica segura, manejo focal del SGM y prevención integral posmenopáusica."},
                            {"t": "Aumentar al triple el estradiol sistémico solo para hidratar la mucosa vaginal", "ok": False, "ir": "n3", "fb": "Si solo resta SGM residual, se añade tratamiento local de baja dosis sin escalar innecesariamente hormonas sistémicas."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste el abordaje de climaterio y menopausia: diagnóstico clínico, síndrome vasomotor KNDy, SGM, ventana de oportunidad de THM, salud ósea y prevención integral.",
                    },
                },
            },
            "guias": [
                {"nombre": "The Menopause Society (NAMS) — The 2022 Hormone Therapy Position Statement", "anio": 2022, "url": "https://pubmed.ncbi.nlm.nih.gov/35797481/"},
                {"nombre": "The Menopause Society (NAMS) — The 2023 Nonhormone Therapy Position Statement", "anio": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37259154/"},
                {"nombre": "Endocrine Society — Pharmacological Management of Osteoporosis in Postmenopausal Women", "anio": 2020, "url": "https://www.endocrine.org/clinical-practice-guidelines"},
                {"nombre": "StatPearls — Menopause", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK507826/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
        # ==================== TEMA 5 ====================
        {
            "esquema": 1,
            "slug": "gyo-r2-b4-ginecologia-infanto-juvenil",
            "numero": 5,
            "anio": "R2",
            "bloque": 4,
            "titulo": "Ginecología infanto-juvenil",
            "subtitulo": "Pubertad normal (Tanner), precoz (<8 años) y retrasada (>13 años), vulvovaginitis prepúber y sinequias labiales, ciclo menstrual como signo vital (ACOG CO 651), dismenorrea primaria frente a endometriosis adolescente (ACOG CO 760) y sangrado menstrual abundante con tamizaje de coagulopatías (ACOG CO 785)",
            "minutos": 18,
            "repasoClase": [1, 2, 4, 6, 8],
            "ilustracion": "Secuencia Tanner y pubertad precoz/retrasada, vulvovaginitis hipoestrogénica y alertas de violencia sexual, dismenorrea primaria vs secundaria y SMA adolescente con tamizaje hemostático",
            "preguntaInicial": "Atiendes en urgencias a una adolescente de 13 años (menarquia hace ocho meses) con sangrado menstrual profuso de nueve días, cambio de toalla nocturna cada 45 minutos, palidez y hemoglobina de 8.4 g/dL: ¿cuáles son las dos principales causas de sangrado menstrual abundante en esta edad, qué estudios clave ordenas antes de administrar estrógenos en dosis altas y cuál intervención quirúrgica debes evitar como primera opción?",
            "resumen": {
                "intro": "La ginecología infanto-juvenil exige adaptar el interrogatorio, la exploración física y la fisiología diagnóstica a un organismo en maduración constante. Una niña prepúber no es una adulta en miniatura: su mucosa hipoestrogénica favorece vulvovaginitis inespecíficas y sinequias, mientras que una adolescente presenta variaciones fisiológicas del eje hipotálamo-hipófisis-ovario que pueden coexistir con coagulopatías hereditarias o endometriosis progresiva. Aplicar las guías ACOG 651, 760 y 785 protege la salud futura, la fertilidad y la integridad biopsicosocial de niñas y adolescentes.",
                "secciones": [
                    {
                        "titulo": "Anatomía hipoestrogénica prepúber y secuencia normal de la pubertad (Tanner)",
                        "rotulos": [
                            "Ambiente vaginal prepúber",
                            "Secuencia fisiológica de la pubertad",
                            "Exploración externa adaptada sin trauma",
                            "Confidencialidad y marco de respeto",
                        ],
                        "figura": fig_svg(
                            "gyo-r2-b4-svg-gineco-infantojuvenil",
                            "Mapa clínico de ginecología infanto-juvenil: pubertad normal y alterada, vulvovaginitis prepúber, dismenorrea adolescente y sangrado menstrual abundante.",
                        ),
                        "puntos": [
                            "Durante la etapa prepúber, la ausencia casi completa de estrógenos circulantes determina una anatomía vulnerable: labios menores delgados y planos, epitelio vaginal estratificado muy fino sin glucógeno, escasez de lactobacilos, pH neutro o alcalino (6.5 a 7.5), himen fino en anillo o creciente y proximidad anatómica entre ano y vulva sin vello ni almohadilla adiposa labial protectora. Estos rasgos explican la alta frecuencia de irritación local y adherencias benignas.",
                            "La pubertad normal femenina sigue una secuencia predecible graduada por Tanner: primero aparece la telarquia (botón mamario, usualmente entre 8 y 13 años), seguida de pubarquia (adrenarquia), estirón máximo de crecimiento (Tanner II–III) y finalmente la menarquia, que sobreviene en promedio entre dos y dos años y medio tras la telarquia (edad media 12 a 12.5 años). La variabilidad es normal siempre que no cruce los límites cronológicos extremos.",
                            "La exploración ginecológica en niñas prepúberes jamás emplea espéculo de adulto ni separación forzada: se realiza siempre con acompañante, explicando cada paso con lenguaje sencillo, en posición de rana (decúbito supino con plantas unidas) o genupectoral con tracción labial suave lateral e inferior para inspeccionar introito y vagina distal. Si se sospecha cuerpo extraño alto o lesión inaccesible se recurre a vaginoscopía bajo sedación o anestesia.",
                            "En la adolescencia se reserva siempre un espacio privado confidencial sin los padres durante parte de la entrevista (abarcando escuela, hábitos, estado emocional, violencia, sexualidad y prevención de embarazo e infecciones de transmisión sexual según la edad y normativa aplicable), respetando la autonomía progresiva y aclarando los límites legales ante riesgo vital o sospecha de maltrato o abuso sexual.",
                        ],
                    },
                    {
                        "titulo": "Pubertad precoz y pubertad retrasada: diferenciación central frente a periférica",
                        "rotulos": [
                            "Pubertad precoz central (GnRH-dependiente)",
                            "Pubertad precoz periférica y variantes benignas",
                            "Criterios de pubertad retrasada",
                            "Tratamiento oportuno y preservación de talla",
                        ],
                        "figura": fig_png(
                            "mi-r2-nb3-b7-hipofisis-suprarrenal",
                            "Evaluación del eje hipotálamo-hipófisis y origen suprarrenal u ovárico ante sospecha de pubertad precoz central o periférica y pubertad retrasada.",
                        ),
                        "puntos": [
                            "La pubertad precoz se define como el desarrollo de caracteres sexuales secundarios antes de los ocho años en niñas (telarquia Tanner >=2). Entre 80 y 90 por ciento corresponde a pubertad precoz central (dependiente de GnRH, casi siempre idiopática), con secuencia fisiológica acelerada, edad ósea avanzada y LH basal o estimulada elevada. Exige resonancia magnética cerebral, especialmente antes de los seis años o ante signos neurológicos.",
                            "La pubertad precoz periférica (independiente de GnRH) cursa con gonadotropinas suprimidas frente a estrógenos o andrógenos altos: quistes foliculares autónomos, tumores de granulosa, síndrome de McCune-Albright (manchas café con leche y displasia fibrosa), hormonas exógenas, hiperplasia suprarrenal congénita e hipotiroidismo primario grave (Van Wyk-Grumbach). Conviene diferenciarla siempre de variantes benignas como telarquia y adrenarquia prematuras aisladas.",
                            "La pubertad retrasada se estudia ante ausencia de telarquia a los 13 años, ausencia de menarquia a los 15 años o más de cuatro años transcurridos entre telarquia y menarquia. Comprende retraso constitucional benigno, hipogonadismo hipergonadotrópico (Turner o IOP) e hipogonadotrópico (desnutrición, ejercicio extremo o Kallmann). El estudio inicial incluye edad ósea, FSH, LH, estradiol, TSH y cariotipo si FSH se eleva.",
                            "La pubertad precoz central se trata con análogos de GnRH de depósito para frenar la maduración epifisaria prematura, proteger el potencial de talla adulta y reducir impacto psicosocial. La pubertad periférica aborda la causa específica (inhibidores de aromatasa, levotiroxina o resección tumoral), mientras que en el hipogonadismo permanente se induce pubertad gradualmente con dosis bajas crecientes de estradiol.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una niña de 6 años y 4 meses presenta telarquia bilateral Tanner II de rápida evolución y estirón acelerado en el último año, con edad ósea de 8 años y medio y LH basal de 1.8 UI/L. ¿Cuál estudio de imagen resulta obligatorio y qué fármaco detiene la progresión?",
                            "respuesta": "Resonancia magnética cerebral y selar para descartar lesión del sistema nervioso central (hamartoma o tumor) ante pubertad precoz central (<6–7 años). El tratamiento de elección es un análogo de GnRH de depósito para frenar la maduración ósea.",
                        },
                    },
                    {
                        "titulo": "Vulvovaginitis infantil, sinequias labiales y señales de alarma",
                        "rotulos": [
                            "Vulvovaginitis inespecífica de primera causa",
                            "Agentes específicos en niñas",
                            "Sinequias labiales benignas",
                            "Banderas rojas de cuerpo extraño y abuso",
                        ],
                        "puntos": [
                            "Entre 70 y 80 por ciento de las vulvovaginitis en niñas prepúberes son inespecíficas por mucosa hipoestrogénica sumada a irritantes locales como baños de espuma, jabones perfumados, ropa interior sintética ajustada, humedad prolongada o mala técnica de limpieza anal. El tratamiento consiste en higiene suave, baños de asiento tibios, algodón y ungüento barrera, evitando antibióticos empíricos innecesarios.",
                            "Ante flujo persistente purulento o eritema perineal intenso y bien delimitado se solicitan cultivos dirigidos para estreptococo betahemolítico del grupo A, Shigella o patógenos respiratorios. El prurito nocturno marcado obliga a descartar oxiuros (Enterobius vermicularis) mediante cinta adhesiva perianal; la candidiasis verdadera es infrecuente sin antibióticos recientes, pañal o diabetes mellitus.",
                            "Las sinequias labiales representan la fusión benigna de labios menores en ambiente hipoestrogénico. Si son asintomáticas y no obstruyen el chorro urinario basta vigilancia y vaselina, pues suelen resolverse en la pubertad. Si generan disuria o infecciones urinarias se aplica capa fina de estrógeno tópico (o betametasona) por dos a seis semanas; jamás se separan manualmente de forma brusca.",
                            "El sangrado vaginal prepúber, el flujo fétido refractario a higiene (el papel higiénico retenido es el cuerpo extraño más frecuente), el trauma genital incongruente o cualquier infección de transmisión sexual constituyen banderas rojas absolutas. Obligan a evaluar cuerpo extraño mediante exploración adaptada o vaginoscopía y activar de inmediato el protocolo legal de protección contra violencia sexual (NOM-046).",
                        ],
                    },
                    {
                        "titulo": "El ciclo menstrual como signo vital y dismenorrea en la adolescente",
                        "rotulos": [
                            "Parámetros normales posmenarquia (ACOG 651)",
                            "Dismenorrea primaria y manejo empírico",
                            "Cuándo sospechar endometriosis adolescente",
                            "Anomalías obstructivas e importancia temprana",
                        ],
                        "puntos": [
                            "La Opinión de Comité 651 del ACOG propone utilizar el ciclo menstrual como un signo vital más en cada consulta pediátrica y adolescente, registrando siempre la fecha de última menstruación y el patrón de sangrado. Durante los primeros dos años posteriores a la menarquia son habituales ciclos de 21 a 45 días debido a anovulación por inmadurez del eje, con duración máxima de siete días; sangrados más frecuentes, intervalos >90 días o flujo desbordante ameritan evaluación temprana.",
                            "La dismenorrea primaria es la molestia menstrual más frecuente en adolescentes y resulta del exceso de prostaglandinas endometriales (especialmente F2 alfa) que provocan hipercontractilidad miometrial e isquemia transitoria en ausencia de patología pélvica. Ante historia típica se inicia tratamiento empírico inmediato sin laparoscopía ni pruebas invasivas: antiinflamatorios no esteroideos (ibuprofeno, naproxeno o ácido mefenámico) iniciados uno a dos días antes o al inicio del sangrado, y/o hormonales combinados o solo progestágeno.",
                            "Según ACOG 760, si el dolor incapacitante provoca ausentismo escolar o no mejora tras tres a seis meses de adherencia adecuada a antiinflamatorios y terapia hormonal, debe sospecharse firmemente una causa secundaria —encabezada por la endometriosis— incluso con ultrasonido pélvico completamente normal. A diferencia de los implantes negros «en quemadura de pólvora» típicos de la adulta, en adolescentes predominan lesiones claras, vesiculares o rojas sutiles fácilmente omitidas por ojos inexpertos.",
                            "Otras causas críticas de dismenorrea secundaria progresiva desde la menarquia comprenden las malformaciones müllerianas obstructivas, como el síndrome OHVIRA (útero didelfo, hemivagina obstruida y agenesia renal ipsilateral) o un cuerno uterino rudimentario con endometrio funcional. La resonancia magnética pélvica define con precisión la anatomía para corregir la obstrucción quirúrgicamente, aliviar el dolor y prevenir endometriosis infiltrante secundaria y deterioro de la fertilidad futura.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una estudiante de 15 años falta dos días al mes a la preparatoria por cólicos menstruales severos. Toma naproxeno y anticonceptivos orales combinados de forma correcta desde hace cinco meses sin alivio suficiente; su ultrasonido pélvico es normal. ¿Cuál es el diagnóstico prioritario a investigar?",
                            "respuesta": "Endometriosis adolescente (principal causa de dismenorrea secundaria refractaria a tres a seis meses de manejo médico de primera línea). Un ultrasonido normal no la descarta y las lesiones suelen ser claras, rojas o vesiculares.",
                        },
                    },
                    {
                        "titulo": "Sangrado menstrual abundante en adolescentes y tamizaje de coagulopatías",
                        "rotulos": [
                            "Prevalencia oculta de trastornos hemostáticos",
                            "Tamizaje estructurado y laboratorios clave",
                            "Manejo médico agudo y de mantenimiento",
                            "Evitar cirugía invasiva innecesaria",
                        ],
                        "figura": fig_png(
                            "mi-r1-nb3-b6-hematopoyesis-hemostasia",
                            "Evaluación sistemática de la hemostasia primaria (enfermedad de von Willebrand y plaquetas) ante sangrado menstrual abundante en la adolescente.",
                        ),
                        "puntos": [
                            "Aunque la anovulación por inmadurez del eje hipotálamo-hipófisis-ovario constituye la causa principal de sangrado menstrual abundante (SMA) en adolescentes, las coagulopatías hereditarias ocupan el segundo lugar: según ACOG 785, aproximadamente 20 por ciento de las pacientes en consulta y hasta 33 por ciento de las hospitalizadas padecen un trastorno hemostático, encabezado por la enfermedad de von Willebrand.",
                            "Sangrado mayor a siete días, saturación de toalla o tampón cada hora por dos horas consecutivas, coágulos grandes, hemorragia desde la menarquia o anemia exigen historia dirigida de sangrado, prueba de embarazo, biometría hemática y ferritina. Conviene extraer tiempos y panel de von Willebrand antes de administrar estrógenos en dosis altas para evitar falsos negativos por elevación aguda.",
                            "En el episodio agudo se prioriza estabilidad hemodinámica e hidratación o transfusión si aplica, iniciando manejo médico escalonado: anticonceptivos orales combinados monofásicos en pauta decreciente, estrógenos conjugados intravenosos en hospitalizadas, progestágenos orales en dosis altas (si hay contraindicación a estrógenos) o ácido tranexámico, junto con reposición oral o intravenosa de hierro.",
                            "El legrado uterino instrumentado, la ablación endometrial y cualquier cirugía invasiva se reservan exclusivamente para sangrado refractario con riesgo vital tras fracaso del tratamiento médico óptimo, protegiendo el útero joven frente a síndrome de Asherman. Al ceder el episodio agudo, el mantenimiento con hormonales o DIU-LNG evita recurrencias en coordinación con hematología.",
                        ],
                        "ejercicio": {
                            "pregunta": "Una adolescente de 14 años acude estable con hemoglobina de 9.2 g/dL, ferritina de 6 ng/mL, menarquia abundante y antecedente de epistaxis frecuentes. Vas a iniciar esquema oral de estrógeno-progestina. ¿Qué precaución diagnóstica tomas hoy mismo?",
                            "respuesta": "Tomar hoy la muestra para biometría, tiempos de coagulación y panel completo de enfermedad de von Willebrand antes de dar la primera dosis de estrógenos, pues el estrógeno agudo eleva falsamente factor VIII y vWF produciendo falsos negativos (sin retrasar reanimación si estuviera inestable).",
                        },
                    },
                    {
                        "titulo": "Abordaje clínico confidencial, exploración física adaptada y prevención",
                        "rotulos": [
                            "Comunicación y entorno seguro",
                            "Vacunación contra VPH y salud preventiva",
                            "Anticoncepción adolescente segura",
                            "Coordinación multidisciplinaria",
                        ],
                        "puntos": [
                            "El éxito en ginecología infanto-juvenil depende de construir confianza duradera. El residente debe evitar juicios morales, validar síntomas reales de dolor o vergüenza, explicar siempre con anticipación cada paso del examen físico y respetar el derecho a consentimiento o asentimiento informado. Un primer contacto respetuoso define si una joven volverá a consultar oportunamente durante el resto de su vida reproductiva.",
                            "Las visitas adolescentes representan una ventana inmejorable para prevención primaria: impulsar la vacunación contra el virus del papiloma humano (VPH) conforme al esquema nacional recomendado antes del inicio de la vida sexual, reforzar nutrición rica en calcio y hierro, prevenir tabaquismo y trastornos de la conducta alimentaria e indagar signos de ansiedad, depresión o violencia en el noviazgo.",
                            "Para las adolescentes sexualmente activas o con indicación médica (dismenorrea, SMA, endometriosis o SOP), los métodos anticonceptivos reversibles de acción prolongada (implante subdérmico y dispositivos intrauterinos hormonales o de cobre) constituyen opciones de primera línea seguras, altamente efectivas y recomendadas por sociedades internacionales sin afectar negativamente la fertilidad futura; el uso consistente de condón se promueve siempre para prevenir infecciones de transmisión sexual.",
                            "Por último, reconocer cuándo involucrar a otras especialidades marca la diferencia en calidad asistencial: endocrinología pediátrica en trastornos complejos de pubertad o talla, hematología ante coagulopatías confirmadas, genética ante anomalías cromosómicas o müllerianas sindrómicas, psicología o psiquiatría en trastornos alimentarios o duelo y trabajo social y medicina legal ante cualquier indicio de violencia familiar o sexual.",
                        ],
                    },
                ],
                "tabla_rapida": {
                    "titulo": "Resumen de referencia clínica en ginecología infanto-juvenil",
                    "columnas": ["Entidad", "Umbral / Dato pivote", "Primera línea de acción"],
                    "filas": [
                        ["Pubertad precoz", "Telarquia <8 años (central 80–90 %)", "Edad ósea, LH/FSH; RM cerebral si central + análogo GnRH"],
                        ["Pubertad retrasada", "Sin telarquia a 13 a o sin menarquia a 15 a", "Edad ósea, FSH/LH, E2, TSH; cariotipo si FSH alta"],
                        ["Vulvovaginitis prepúber", "70–80 % inespecífica (pH alcalino)", "Higiene, algodón, baños tibios; descartar abuso/CE si sangrado"],
                        ["Dismenorrea adolescente", "Si no mejora en 3–6 m (ACOG 760)", "AINE + hormonales; sospechar endometriosis/OHVIRA"],
                        ["SMA adolescente", "~20 % coagulopatía (ACOG 785)", "hCG, BH, ferritina, panel vWF pre-estrógeno; manejo médico"],
                    ],
                },
                "banderas_rojas": [
                    "Sangrado vaginal prepúber, flujo fétido persistente o infección de transmisión sexual en niña menor sin descartar cuerpo extraño ni activar protocolo contra violencia sexual (NOM-046).",
                    "Realizar separación manual forzada en consultorio de sinequias labiales benignas o introducir espéculo de adulto en niñas prepúberes.",
                    "Iniciar estrógenos en dosis altas en una adolescente estable con sangrado abundante sin intentar tomar primero el panel de enfermedad de von Willebrand.",
                    "Recurrir a legrado uterino instrumentado como tratamiento de primera línea en sangrado menstrual abundante adolescente sin agotar manejo médico.",
                    "Desestimar dismenorrea severa refractaria a tres a seis meses de AINE y hormonales como «cólicos normales de la edad» omitiendo endometriosis u obstrucción mülleriana.",
                ],
                "perlas": [
                    "Considera el ciclo menstrual como un signo vital (ACOG 651): en los primeros dos años posmenarquia lo normal oscila entre 21 y 45 días y <=7 días de flujo.",
                    "La pubertad precoz (<8 años) es central en 80–90 % de las niñas y se frena con análogos de GnRH para proteger la talla final adulta.",
                    "Las sinequias labiales asintomáticas en niñas solo requieren vaselina y vigilancia; si obstruyen orina se indica estrógeno tópico fino, nunca tracción brusca.",
                    "En la endometriosis adolescente predominan lesiones claras, rojas o vesiculares, distintas de los clásicos implantes negros de la adulta.",
                    "Una de cada cinco adolescentes con SMA (y una de cada tres hospitalizadas) presenta una coagulopatía oculta, encabezada por enfermedad de von Willebrand.",
                    "La exploración genital pediátrica se realiza siempre con acompañante, en posición de rana o genupectoral y con máxima delicadeza.",
                ],
            },
            "guion": {
                "entrada": "Cerramos el bloque cuatro con ginecología infanto-juvenil. Aprenderás a interpretar la pubertad según Tanner, manejar vulvovaginitis sin agresiones innecesarias, detectar endometriosis adolescente y no pasar por alto coagulopatías ante sangrados abundantes.",
                "puentes": [
                    "Comencemos por la anatomía hipoestrogénica de la niña prepúber y la secuencia normal de Tanner con exploración respetuosa.",
                    "Pasemos a los extremos cronológicos: pubertad precoz central o periférica y pubertad retrasada.",
                    "Revisemos la vulvovaginitis infantil, las sinequias labiales y las banderas rojas obligatorias de cuerpo extraño y violencia sexual.",
                    "Entremos a la adolescencia con el ciclo menstrual como signo vital (ACOG 651) y la dismenorrea primaria frente a endometriosis.",
                    "Analicemos el sangrado menstrual abundante según ACOG 785 y el momento exacto para tamizar enfermedad de von Willebrand.",
                    "Cerremos con la entrevista confidencial, la prevención con vacuna de VPH y la coordinación interdisciplinaria.",
                ],
                "cierre": "Cada niña y adolescente merece respeto, escucha confidencial y ciencia sólida: reconoce las alertas tempranas, evita procedimientos invasivos innecesarios y protege desde hoy su salud reproductiva futura.",
            },
            "tarjetas": [
                card("¿Qué secuencia puberal normal sigue la mujer desde la telarquia hasta la menarquia?", "Telarquia (botón mamario, 8–13 años) -> pubarquia -> estirón máximo de crecimiento -> menarquia (~2 a 2.5 años después de la telarquia)."),
                card("¿Qué edad define pubertad precoz femenina y qué proporción aproximada corresponde al origen central?", "Aparición de caracteres sexuales secundarios antes de los ocho años; alrededor de 80 a 90 por ciento corresponde a pubertad precoz central (dependiente de GnRH)."),
                card("¿Qué tríada clínica caracteriza al síndrome de McCune-Albright como causa de pubertad precoz periférica?", "Pubertad precoz independiente de GnRH (gonadotropinas suprimidas), manchas cutáneas café con leche y displasia fibrosa poliostótica."),
                card("¿Qué dos edades definen clásicamente sospecha de pubertad retrasada femenina para iniciar estudio?", "Ausencia de telarquia a los 13 años o ausencia de menarquia a los 15 años (o más de cuatro años entre telarquia y menarquia)."),
                card("¿Qué factores locales explican que 70–80 % de las vulvovaginitis en niñas prepúberes sean inespecíficas?", "Epitelio vaginal fino hipoestrogénico, ausencia de glucógeno y lactobacilos, pH alcalino (6.5–7.5), escaso tejido labial protector e irritantes higiénicos."),
                card("¿Qué causa de cuerpo extraño vaginal infantil es más frecuente y qué síntoma cardinal produce?", "El papel higiénico retenido; suele presentarse con flujo vaginal crónico fétido, refractario a medidas higiénicas y frecuentemente sanguinolento."),
                card("¿Cómo se tratan las sinequias labiales sintomáticas con disuria y qué maniobra está contraindicada?", "Con aplicación fina de crema tópica de estrógeno (o betametasona) durante 2 a 6 semanas más emoliente; está contraindicada la separación manual brusca forzada."),
                card("Según ACOG CO 651, ¿qué duración de ciclo y de sangrado suelen ser normales en los dos primeros años posmenarquia?", "Intervalos entre 21 y 45 días y sangrado con duración de hasta siete días (siempre vigilando el ciclo como signo vital)."),
                card("Tras iniciar AINE y hormonales para dismenorrea adolescente (ACOG CO 760), ¿cuándo se sospecha causa secundaria?", "Cuando no hay mejoría clínica adecuada tras tres a seis meses de adherencia terapéutica, encabezada por endometriosis adolescente."),
                card("¿Cómo suelen verse las lesiones laparoscópicas de endometriosis en adolescentes frente a las adultas?", "En adolescentes predominan implantes claros, vesiculares o rojos sutiles, a diferencia de las típicas lesiones negras «en quemadura de pólvora» adultas."),
                card("¿Qué porcentaje aproximado de adolescentes con SMA (y hospitalizadas por SMA) presenta un trastorno de coagulación según ACOG CO 785?", "Aproximadamente 20 por ciento en consulta y hasta 33 por ciento en hospitalizadas, siendo la enfermedad de von Willebrand la más frecuente."),
                card("¿Por qué conviene extraer el panel de enfermedad de von Willebrand antes de administrar dosis altas de estrógenos?", "Porque los estrógenos agudos elevan transitoriamente el factor von Willebrand y el factor VIII, pudiendo enmascarar el diagnóstico con falsos negativos."),
            ],
            "preguntas": [
                preg(
                    1,
                    "Una niña de 5 años y 10 meses acude por desarrollo mamario bilateral Tanner II desde hace cuatro meses y aceleración en su curva de talla. Su edad ósea está adelantada dos años y la LH está elevada. ¿Cuál es el diagnóstico y manejo de elección?",
                    [
                        ("Telarquia prematura benigna; únicamente observar cada dos años sin estudios", False, "El estirón acelerado, la edad ósea avanzada y la LH elevada descartan telarquia aislada benigna."),
                        ("Pubertad precoz periférica; resección ovárica laparoscópica inmediata", False, "La LH elevada indica activación central dependiente de GnRH, no origen periférico."),
                        ("Pubertad precoz central; resonancia magnética cerebral y tratamiento supresor con análogo de GnRH", True, "Exacto: en niñas tan pequeñas (<6 años) la neuroimagen es obligatoria para descartar lesión central y los análogos de GnRH preservan talla final."),
                        ("Pubertad fisiológica normal que no requiere evaluación", False, "Antes de los ocho años siempre se define como pubertad precoz."),
                    ],
                ),
                preg(
                    2,
                    "Una niña prepúber de 5 años es llevada por flujo vaginal fétido, escaso sangrado persistente y fracaso tras dos semanas de baños tibios y ropa de algodón. ¿Cuál es la sospecha diagnóstica prioritaria y la conducta?",
                    [
                        ("Vulvovaginitis inespecífica leve; agregar jabón íntimo perfumado y esperar seis meses", False, "El sangrado y el flujo fétido persistente son banderas rojas que descartan cuadro inespecífico benigno."),
                        ("Cuerpo extraño vaginal (ej. papel higiénico retenido) y valoración obligatoria para descartar violencia sexual", True, "Correcto: ambas entidades deben investigarse con exploración gentil o vaginoscopía y activación de protección infantil si hay indicios de abuso."),
                        ("Candidiasis vaginal típica; prescribir fluconazol oral por un mes", False, "La candidiasis no produce sangrado fétido persistente y es infrecuente en prepúberes sanas."),
                        ("Menarquia fisiológica temprana normal por nutrición adecuada", False, "Un sangrado a los 5 años jamás es menarquia normal."),
                    ],
                ),
                preg(
                    3,
                    "Una madre acude preocupada porque su hija de 4 años tiene una fina adherencia central de labios menores de 1 cm que deja libre el meato uretral y permite orinar sin dificultad ni infecciones. ¿Cuál es la conducta recomendada?",
                    [
                        ("Tranquilizar a la madre, recomendar emoliente suave (vaselina) y vigilancia, evitando separación manual brusca", True, "Exacto: las sinequias asintomáticas son benignas y suelen resolverse espontáneamente; nunca se desgarran a la fuerza en consultorio."),
                        ("Separar manualmente los labios con gasa seca sin anestesia en ese instante", False, "Es doloroso, traumático y favorece reestenosis cicatricial aún más firme."),
                        ("Realizar plastia vulvar bajo anestesia general de urgencia", False, "Carece de indicación en sinequias asintomáticas sin obstrucción urinaria."),
                        ("Administrar estrógenos orales sistémicos durante un año", False, "Inapropiado en una niña prepúber por riesgo de pubertad precoz iatrogénica."),
                    ],
                ),
                preg(
                    4,
                    "Una adolescente de 14 años (ocho meses posmenarquia) consulta por cólicos menstruales intensos que la obligan a faltar a clases. Nunca ha tenido relaciones sexuales y su exploración abdominal es normal. Según ACOG 760, ¿qué haces primero?",
                    [
                        ("Programar laparoscopía diagnóstica antes de probar cualquier analgésico", False, "Ante sospecha típica de dismenorrea primaria se inicia tratamiento empírico sin invasión quirúrgica inicial."),
                        ("Iniciar tratamiento empírico con AINE y/o terapia hormonal (ej. AOC o progestágeno) y reevaluar en 3–6 meses", True, "Exacto: esa es la primera línea basada en evidencia; si fracasa tras 3–6 meses se investiga causa secundaria como endometriosis."),
                        ("Informarle que el dolor incapacitante es normal y no prescribir nada", False, "El dolor que genera ausentismo escolar siempre merece tratamiento y seguimiento."),
                        ("Practicar especuloscopía forzada en primera consulta", False, "Innecesaria y contraproducente en una adolescente sin vida sexual y cuadro típico."),
                    ],
                ),
                preg(
                    5,
                    "En una adolescente de 16 años con dismenorrea severa refractaria a seis meses de AINE y anticonceptivos combinados, el ultrasonido pélvico es normal. Si se realiza laparoscopía diagnóstica, ¿qué hallazgo es típico de la endometriosis en esta edad?",
                    [
                        ("Lesiones claras, vesiculares o rojas sutiles (fácilmente pasadas por alto)", True, "Correcto: ACOG 760 subraya que en adolescentes la endometriosis suele lucir atípica comparada con implantes negros adultos."),
                        ("Únicamente grandes calcificaciones óseas en el fondo de saco anterior", False, "No es un hallazgo típico de endometriosis."),
                        ("Exclusivamente cicatrices negras gruesas de más de 5 cm en todos los casos", False, "Ese aspecto es más frecuente en estadios avanzados de adultas."),
                        ("Imposibilidad absoluta de hallar endometriosis porque nunca ocurre antes de los 25 años", False, "Error clásico que retrasa el diagnóstico de endometriosis en adolescentes durante años."),
                    ],
                ),
                preg(
                    6,
                    "Una adolescente de 13 años acude estable por sangrado menstrual de diez días con cambio de toalla cada hora, hemoglobina de 8.9 g/dL y ferritina de 5 ng/mL. Según ACOG 785, ¿cuál es la segunda causa más frecuente que debes tamizar tras inmadurez anovulatoria?",
                    [
                        ("Carcinoma endometrial invasor tipo seroso", False, "Excepcionalmente raro en adolescentes de 13 años."),
                        ("Trastorno hereditario de la coagulación (especialmente enfermedad de von Willebrand)", True, "Exacto: afecta alrededor de 20 % de las adolescentes con SMA y hasta 33 % de las hospitalizadas por esta causa."),
                        ("Síndrome de Sheehan posparto", False, "Requiere antecedente obstétrico de hemorragia masiva."),
                        ("Hiperplasia prostática u obstructiva urinaria", False, "No guarda relación alguna con ginecología adolescente."),
                    ],
                ),
                preg(
                    7,
                    "¿Cuál es el error más grave al tratar un sangrado menstrual abundante agudo en una adolescente de 14 años hemodinámicamente estable?",
                    [
                        ("Solicitar prueba de embarazo, biometría hemática y ferritina", False, "Son exámenes básicos obligatorios en toda adolescente con SMA."),
                        ("Usar ácido tranexámico o anticonceptivos combinados en esquema escalonado y reponer hierro", False, "Constituyen pilares seguros del manejo médico conservador."),
                        ("Realizar legrado uterino instrumentado como primera línea antes de intentar tratamiento médico", True, "Correcto: el manejo inicial es médico; la cirugía invasiva se reserva solo para hemorragia refractaria con riesgo vital."),
                        ("Evaluar antecedentes familiares de sangrado o equimosis espontáneas", False, "Es esencial para detectar coagulopatías hereditarias."),
                    ],
                ),
                preg(
                    8,
                    "¿Cuál combinación define un patrón menstrual que amerita estudio en una adolescente según ACOG CO 651 (el ciclo como signo vital)?",
                    [
                        ("Ciclos de 32 días con cinco días de sangrado leve y tres toallas diarias", False, "Patrón completamente normal en la adolescencia."),
                        ("Ciclos de 24 días con cuatro días de sangrado durante el segundo año posmenarquia", False, "Dentro del rango esperado de 21 a 45 días."),
                        ("Flujo menstrual mayor a siete días, intervalos mayores a 90 días o necesidad de cambiar protección cada una a dos horas", True, "Exacto: estos datos salen de los parámetros normales e indican riesgo de anemia, coagulopatía o endocrinopatía."),
                        ("Primer año posmenarquia con un ciclo de 38 días sin anemia ni dolor incapacitante", False, "En el primer año posmenarquia es habitual observar ciclos entre 21 y 45 días."),
                    ],
                ),
            ],
            "caso": {
                "titulo": "Sangrado menstrual abundante en adolescente de 13 años",
                "inicio": "n1",
                "nodos": {
                    "n1": {
                        "texto": "Atiendes a una adolescente de 13 años (menarquia hace siete meses) por sangrado profuso de nueve días con coágulos, cambio de toalla cada hora y fatiga. Signos vitales estables (PA 108/68, FC 94 lpm). La madre comenta que ella misma siempre sangró mucho y tuvo epistaxis de niña. ¿Qué paso inicial es prioritario?",
                        "opciones": [
                            {"t": "Indicar legrado uterino instrumentado de inmediato antes de hacer análisis", "ok": False, "ir": "n1", "fb": "El manejo de primera línea en adolescentes es médico; el legrado se reserva solo para refractariedad con riesgo vital."},
                            {"t": "Realizar entrevista confidencial, descartar embarazo con hCG beta y extraer BH, ferritina, tiempos de coagulación y panel de enfermedad de von Willebrand antes de dar estrógenos", "ok": True, "ir": "n2", "fb": "Brillante criterio (ACOG 785): captas la historia familiar hemostática y tomas pruebas antes del sesgo estrogénico."},
                            {"t": "Explicar que es normal al inicio y citarla en un año sin estudios", "ok": False, "ir": "n1", "fb": "Nueve días cambiando toalla cada hora con fatiga nunca es normal; existe riesgo real de anemia grave y coagulopatía."},
                        ],
                    },
                    "n2": {
                        "texto": "La prueba de embarazo es negativa, hemoglobina de 8.6 g/dL y ferritina de 4 ng/mL; ya fueron enviados los estudios de coagulación y von Willebrand. ¿Cuál manejo médico agudo instauras?",
                        "opciones": [
                            {"t": "Esquema médico conservador con anticonceptivos combinados monofásicos en pauta escalonada (o progestágeno/ácido tranexámico según criterio), hierro para anemia y vigilancia estrecha", "ok": True, "ir": "n3", "fb": "Excelente manejo: controlas el sangrado agudo y corriges la ferropenia sin recurrir a cirugía invasiva."},
                            {"t": "Administrar ibuprofeno exclusivamente durante dos días sin terapia hemostática", "ok": False, "ir": "n2", "fb": "El AINE aislado es insuficiente ante hemoglobina de 8.6 g/dL y sangrado horario profuso."},
                            {"t": "Indicar ablación endometrial permanente para evitar sangrados futuros", "ok": False, "ir": "n2", "fb": "Totalmente contraindicada en una niña de 13 años con deseo reproductivo futuro."},
                        ],
                    },
                    "n3": {
                        "texto": "Una semana después cede la hemorragia. El panel de laboratorio confirma enfermedad de von Willebrand tipo 1. ¿Cuál plan a largo plazo aseguras?",
                        "opciones": [
                            {"t": "Retirar hierro y terapia hormonal en cuanto deje de sangrar este mes", "ok": False, "ir": "n3", "fb": "Sin mantenimiento hormonal ni reposición de depósitos de ferritina, el cuadro recurrirá en la siguiente menstruación."},
                            {"t": "Seguimiento conjunto con hematología, terapia de mantenimiento (hormonales continuos, DIU-LNG o ácido tranexámico), evitar AINE/antiagregantes que empeoren función plaquetaria y continuar hierro hasta normalizar ferritina", "ok": True, "ir": "fin", "fb": "Dominaste el tema: salvaste a la paciente de cirugía innecesaria y trataste la causa hemostática de fondo."},
                            {"t": "Recomendar histerectomía programada al cumplir 18 años", "ok": False, "ir": "n3", "fb": "La enfermedad de von Willebrand tipo 1 se controla eficazmente con manejo médico y coordinación hematológica."},
                        ],
                    },
                    "fin": {
                        "fin": True,
                        "texto": "Completaste la práctica de ginecología infanto-juvenil: pubertad normal y alterada, vulvovaginitis prepúber, dismenorrea adolescente (ACOG 760) y sangrado menstrual abundante con tamizaje hemostático (ACOG 785).",
                    },
                },
            },
            "guias": [
                {"nombre": "ACOG Committee Opinion No. 651 — Menstruation in Girls and Adolescents: Vital Sign", "anio": 2015, "url": "https://pubmed.ncbi.nlm.nih.gov/26595586/"},
                {"nombre": "ACOG Committee Opinion No. 760 — Dysmenorrhea and Endometriosis in the Adolescent", "anio": 2018, "url": "https://pubmed.ncbi.nlm.nih.gov/30461694/"},
                {"nombre": "ACOG Committee Opinion No. 785 — Bleeding Disorders in Adolescents With Heavy Menstrual Bleeding", "anio": 2019, "url": "https://pubmed.ncbi.nlm.nih.gov/31454727/"},
                {"nombre": "StatPearls — Vaginal Bleeding (Pediatric Differential)", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK534240/"},
                {"nombre": "StatPearls — Labial Adhesions", "anio": 2024, "url": "https://www.ncbi.nlm.nih.gov/books/NBK557551/"},
            ],
            "estado": "educativo",
            "aprobado": None,
        },
    ]


if __name__ == "__main__":
    build_svgs()
    save_gyo_block(4, build_lessons(), anio="R2")
